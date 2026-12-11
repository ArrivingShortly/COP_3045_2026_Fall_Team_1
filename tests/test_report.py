
"""Unit tests for the automotive PDF reporting module."""

from pathlib import Path

import pandas as pd
import pytest

from automotive_analysis.report import (
    validate_data,
    calculate_statistics,
    create_comparison,
    calculate_findings,
    generate_report,
)


@pytest.fixture
def sample_data() -> pd.DataFrame:
    """Create a sample automotive dataset with known values."""
    return pd.DataFrame({
        "Make": ["Toyota", "Toyota", "Honda"],
        "Model": ["Camry", "Corolla", "Civic"],
        "Year": [2020, 2022, 2024],
        "Mileage": [30000, 20000, 10000],
        "SellingPrice": [20000, 30000, 40000],
        "Condition": ["Fair", "Good", "Excellent"],
        "BodyType": ["Sedan", "Sedan", "Sedan"],
        "EngineSize": [2.5, 2.0, 1.5],
    })


# 1. Data validation tests

def test_validate_valid_data(sample_data: pd.DataFrame) -> None:
    """Verify that valid data passes validation."""
    assert validate_data(sample_data) is None


def test_validate_empty_data() -> None:
    """Verify that an empty dataset is rejected."""
    with pytest.raises(ValueError, match="empty dataset"):
        validate_data(pd.DataFrame())


def test_validate_missing_column(sample_data: pd.DataFrame) -> None:
    """Verify that missing required columns are detected."""
    invalid_data = sample_data.drop(columns=["SellingPrice"])

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_data(invalid_data)


def test_validate_non_numeric_price(sample_data: pd.DataFrame) -> None:
    """Verify that non-numeric prices are rejected."""
    sample_data["SellingPrice"] = ["invalid", "invalid", "invalid"]

    with pytest.raises(ValueError, match="numeric values"):
        validate_data(sample_data)


def test_validate_missing_price(sample_data: pd.DataFrame) -> None:
    """Verify that missing price values are rejected."""
    sample_data.loc[0, "SellingPrice"] = float("nan")

    with pytest.raises(ValueError, match="missing values"):
        validate_data(sample_data)


def test_validate_invalid_type() -> None:
    """Verify that non-DataFrame inputs are rejected."""
    with pytest.raises(TypeError, match="DataFrame"):
        validate_data(None)


# 2. Descriptive statistics tests

def test_calculate_statistics(sample_data: pd.DataFrame) -> None:
    """Verify descriptive statistics against known results."""
    statistics = dict(calculate_statistics(sample_data)[1:])

    assert statistics["Total vehicle records"] == "3"
    assert statistics["Unique manufacturers"] == "2"
    assert statistics["Average selling price"] == "$30,000.00"
    assert statistics["Median selling price"] == "$30,000.00"
    assert statistics["Minimum selling price"] == "$20,000.00"
    assert statistics["Maximum selling price"] == "$40,000.00"
    assert statistics["Average mileage"] == "20,000"
    assert statistics["Price standard deviation"] == "$10,000.00"


def test_statistics_single_record(sample_data: pd.DataFrame) -> None:
    """Verify statistics for the single-record boundary case."""
    single_record = sample_data.iloc[[0]]
    statistics = dict(calculate_statistics(single_record)[1:])

    assert statistics["Total vehicle records"] == "1"
    assert statistics["Average selling price"] == "$20,000.00"
    assert statistics["Median selling price"] == "$20,000.00"
    assert statistics["Price standard deviation"] == "N/A"


# 3. Categorical comparison tests

def test_create_comparison(sample_data: pd.DataFrame) -> None:
    """Verify grouped manufacturer counts and prices."""
    comparison = create_comparison(sample_data, "Make")

    assert comparison[0] == [
        "Make", "Count", "Average Price", "Median Price"
    ]

    assert comparison[1] == [
        "Honda", "1", "$40,000.00", "$40,000.00"
    ]

    assert comparison[2] == [
        "Toyota", "2", "$25,000.00", "$25,000.00"
    ]


def test_comparison_single_category(sample_data: pd.DataFrame) -> None:
    """Verify comparison results for a single body type."""
    comparison = create_comparison(sample_data, "BodyType")

    assert len(comparison) == 2
    assert comparison[1] == [
        "Sedan", "3", "$30,000.00", "$30,000.00"
    ]


def test_comparison_invalid_category(sample_data: pd.DataFrame) -> None:
    """Verify that a nonexistent category is rejected."""
    with pytest.raises(KeyError):
        create_comparison(sample_data, "InvalidColumn")


# 4. Analytical findings tests

def test_calculate_findings(sample_data: pd.DataFrame) -> None:
    """Verify that findings reflect actual dataset values."""
    findings = " ".join(calculate_findings(sample_data))

    assert "$30,000.00" in findings
    assert "Honda" in findings
    assert "-1.000" in findings


def test_findings_constant_mileage(sample_data: pd.DataFrame) -> None:
    """Verify handling of an undefined mileage correlation."""
    sample_data["Mileage"] = 20000

    findings = " ".join(calculate_findings(sample_data))

    assert "insufficient variation" in findings


# 5. PDF generation tests

def test_generate_report_missing_charts(
    sample_data: pd.DataFrame,
    tmp_path: Path,
) -> None:
    """Verify that missing visualization files are detected."""
    with pytest.raises(FileNotFoundError, match="visualization"):
        generate_report(
            data=sample_data,
            chart_dir=tmp_path,
            output_path=tmp_path / "report.pdf",
        )


def test_generate_report_success(
    sample_data: pd.DataFrame,
    tmp_path: Path,
) -> None:
    """Verify that the application produces a valid PDF file."""
    import matplotlib

    matplotlib.use("Agg")

    import matplotlib.pyplot as plt

    chart_names = [
        "viz1_selling_price.png",
        "viz2_correlation.png",
        "viz3_mileage_vs_price.png",
    ]

    for filename in chart_names:
        fig, ax = plt.subplots()
        ax.plot([1, 2, 3], [3, 2, 1])
        fig.savefig(tmp_path / filename)
        plt.close(fig)

    output_path = tmp_path / "report.pdf"

    result = generate_report(
        data=sample_data,
        chart_dir=tmp_path,
        output_path=output_path,
    )

    assert result == output_path
    assert output_path.is_file()
    assert output_path.read_bytes().startswith(b"%PDF")

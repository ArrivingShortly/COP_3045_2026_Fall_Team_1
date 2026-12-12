COP 3045 Fall Team 1 Data Analysis project



**### OVERVIEW ###**



The program is a simple data analysis tool where datasets are loaded, processed, then displayed as a couple of charts in a PDF document.



**-Input**: car\_sales.csv and vehicle\_specs.csv files, alongside several descriptive labels; which can be modified in the data\_configuration.py file

**-Output**: One PDF and three .png files

**-Limitations:** Only .csv files located in the folder pertaining to the program can be loaded, and only three types of datasets are ultimately displayed: a histogram, a heatmap and a plot graph. Furthermore, only a strict, limited number of variables can be utilized.



**### INSTALLATION ###**



Here all the all components required to run the program. It is recommended to install all the software first, then to set up with appropriate Python version, then to type in the needed commands into the VS Code terminal in order from beginning to end in the text.



**-Required Software:** Conda, Git and VSCode

**-Python Environment:** project-env

**-Python Version:** 3.14.6

**-Required Packages:** pathlib, pandas, matplotlib, seaborn

**-Necessary terminal commands:** "git clone https://github.com/ArrivingShortly/COP\_3045\_2026\_Fall\_Team\_1.git", "conda create -n project-env python=3.14.6", and "conda activate project-env"



**### USAGE ###**



To simply run the program, simply click on the play button IN the 'main.py' file. If you wish to use the terminal instead, simply type "python main.py" from the project root.



To modify the data that is targeted to be processed, replace the two .csv in the root folder. 



To change the labels, retype the parameters in the 'data\_configuration.py' file. 



All the data processed in the program should be displayed in the \\output folder.



**### PROJECT STRUCTURE ###**



COP3045-Team-1

&#x20;   \_\_\_pycache\_\_\_/                                               # Cache

&#x20;       data\_cleaner.cpython-314.pyc

&#x20;       data\_configuration.cpython-314.pyc

&#x20;       data\_loader.cpython-314.pyc

&#x20;   .vscode/

&#x20;       settings.json

&#x20;   automotive\_analysis/

&#x20;        \_\_\_pycache\_\_\_/

&#x20;            \_\_init\_\_.cpython-314.pyc                          

&#x20;            report.cpython-314.pyc

&#x20;       \_\_init\_\_.py

&#x20;       report.py                                                       # Used to create the PDF document itself

&#x20;   output/                                                              # Outputted PDF and image files

&#x20;       Automotive\_Data\_Analysis\_Report.pdf

&#x20;       viz1\_selling\_price.png

&#x20;       viz2\_correlation.png

&#x20;       viz3\_mileage\_vs\_price.png

&#x20;   car\_sales.csv                                                      # Database

&#x20;   data\_cleaner.py                                                  # Module that cleans the data

&#x20;   data\_configuration.py                                         # A class where parameters are set

&#x20;   data\_loader.py                                                   # Module that sets the data up to be processed

&#x20;   data\_visualization.py                                          # Module that creates the charts for the PDF and .png files

&#x20;   envoriment.py                                                     # Sets up the python environment for the program

&#x20;   generate\_report.py                                            

&#x20;   gitignore

&#x20;   main.py                                                              # The file where the program's operations are called

&#x20;   README.md                                                      # README file

&#x20;   test\_report.py                                                   # Used for tests

&#x20;   vehicle\_specs.csv                                                # Database



**### TESTING ###**



The test file is located in the root branch/package. The content of the test is located in the "test\_report.py" file. 



pytest is required to run the test.



If pytest has yet to be installed, type and run "python -m pip install pytest" in the terminal.



If pytest is already install, type and run "python -m pytest -v" in the terminal from the root.




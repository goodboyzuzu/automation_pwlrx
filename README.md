# tkinter-ctk-app

This project is a graphical user interface (GUI) application built using CustomTkinter, designed to provide a user-friendly experience for searching files based on a specified lot ID. The application features a tabbed interface with three tabs labeled "a", "b", and "c".

## Project Structure

```
tkinter-ctk-app
├── src
│   ├── main.py          # Entry point of the application
│   ├── app.py           # Main application class managing the tabs
│   ├── tabs
│   │   ├── a_tab.py     # Tab "a" with search functionality
│   │   ├── b_tab.py     # Tab "b" (placeholder for future functionality)
│   │   └── c_tab.py     # Tab "c" (placeholder for future functionality)
│   ├── utils
│   │   └── search.py     # Utility functions for searching files
│   └── __init__.py      # Marks the directory as a Python package
├── requirements.txt      # Lists project dependencies
├── pyproject.toml        # Project configuration file
└── README.md             # Documentation for the project
```

## Installation

To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd tkinter-ctk-app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command:

```
python src/main.py
```

Once the application is running, you can navigate to the "a" tab to enter a lot ID in the search input box and click the search button to retrieve files starting with the specified lot ID. The results will be displayed in the output text box.

## Contributing

Contributions are welcome! If you have suggestions for improvements or new features, please open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.
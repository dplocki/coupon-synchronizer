# 📁 File Manager Console Tool

A console/desktop tool that manages a collection of files stored in a single directory. Each file's name contains an amount (non-negative number, two decimal places) followed by a three-letter currency symbol. The pattern is loaded from a constant. Default project pattern: `[a-z0-9]+_[\d+\,\d\d]_PLN.pdf`.

## ⚙️ Requirements

* Python 3
* Linux

## 💻 Usage

```sh
python3 main.py
```

Place files to process in the input directory. Processed files are removed from input and recorded in the database.

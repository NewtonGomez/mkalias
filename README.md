# mkalias

A lightweight command-line tool for creating and managing ZSH directory aliases.

`mkalias` allows you to quickly create shortcuts to frequently used directories directly from the terminal. It automatically stores the aliases in your `.zshrc` file and includes optional metadata for organizing academic or project directories.

## Features

* Create ZSH aliases for the current directory.
* List aliases managed by `mkalias`.
* Delete existing aliases.
* Automatically detect OneDrive directories.
* Add optional semester and subject metadata.
* Filter aliases by subject.
* No external Python dependencies.

## Requirements

* Python 3.8 or newer
* ZSH
* macOS or Linux

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/mkalias.git
cd mkalias
```

Install the package locally:

```bash
pip install -e .
```

After installation, the `mkalias` command will be available from the terminal.

## Usage

### Create an alias

Navigate to the directory you want to save:

```bash
cd ~/Projects/my-project
```

Then create an alias:

```bash
mkalias myproject
```

This creates an entry in your `.zshrc` similar to:

```bash
alias myproject='cd "/path/to/my-project"'
```

Reload your shell configuration:

```bash
source ~/.zshrc
```

You can now navigate to the directory using:

```bash
myproject
```

## List aliases

```bash
mkalias --list
```

or:

```bash
mkalias -l
```

## Delete an alias

```bash
mkalias --delete myproject
```

or:

```bash
mkalias -d myproject
```

Reload the shell configuration afterward:

```bash
source ~/.zshrc
```

## Metadata

Optional metadata can be assigned when creating an alias:

```bash
mkalias neural-networks --semester "2026-1" --subject "Artificial Intelligence"
```

Aliases can then be filtered by subject:

```bash
mkalias --list --subject "Artificial Intelligence"
```

When working inside OneDrive directories, `mkalias` attempts to detect academic directory structures automatically.

## How It Works

`mkalias` manages its aliases inside a dedicated section of the user's `.zshrc` file:

```bash
# >>> mkalias start >>>

# managed aliases

# <<< mkalias end <<<
```

Existing aliases and other ZSH configuration remain untouched.

## Project Structure

```text
mkalias/
├── src/
│   └── mkalias/
│       ├── cli.py
│       ├── core.py
│       └── detector.py
├── tests/
├── examples/
├── docs/
├── pyproject.toml
├── requirements.txt
├── .gitignore
└── README.md
```

## Development

Install the project in editable mode:

```bash
pip install -e .
```

The project currently uses only the Python standard library.

## License

This project is intended to be distributed under the MIT License.

## Author

Developed by Enrique Anael Gómez Linares.

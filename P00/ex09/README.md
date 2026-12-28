# ft_package

`count_in_list(items, target)` returns the number of times `target` appears in
`items`. It returns `0` if the value is absent.

## Installation

Use Python 3.10 or later. From the root of the Python-for-Data-Science repository,
run the following commands in a macOS or Linux terminal:

```sh
cd P00/ex09
python3 --version
```

If you already have an active virtual environment, skip the next two commands.
Otherwise, create one next to the repository and activate it:

```sh
python3 -m venv ../../../.venv-ex09
source ../../../.venv-ex09/bin/activate
```

Build both archives from `P00/ex09`. This step creates the `dist/` directory and
may require internet access to download the build tools.

```sh
python3 -m pip install build
python3 -m build
```

Choose **one** installation method:

- **Wheel** (ready to install):

  ```sh
  python3 -m pip install ./dist/ft_package-0.0.1-py3-none-any.whl
  ```

- **Source archive** (pip builds the package before installing it):

  ```sh
  python3 -m pip install ./dist/ft_package-0.0.1.tar.gz
  ```

Check the installed version and location:

```sh
python3 -m pip show -v ft_package
```

## Usage

From `P00/ex09`, run this example in the parent directory. This avoids importing
the local `ft_package.py` instead of the installed copy. The parentheses keep
your terminal in `ex09` when the test finishes.

```sh
(cd .. && python3 - <<'PY'
from ft_package import count_in_list

items = ["toto", "tata", "toto"]
print(count_in_list(items, "toto"))
print(count_in_list(items, "tutu"))
PY
)
```

Expected output:

```text
2
0
```

## License

[MIT](LICENSE)

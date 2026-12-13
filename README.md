# Practice reports: Git, tests, and documentation

This repository contains the practical work for practices 1, 3, and 4.

## Practice 1: Git

The project is initialized as a local Git repository and contains the source,
tests, and generated PyDoctor documentation. Its remote repository link is
included in the submitted PDF report.

## Practice 3: tests

The tests cover a successful function result, a raised exception, and a
function's console output mocked with `unittest.mock`.

Run them from the repository root:

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Practice 4: documentation

The module `src/practice_report/documentation_api.py` contains three documented
functions, each with input validation and exceptions. Generate HTML
documentation with:

```sh
pydoctor --project-name="Practice Reports" \
  --project-url="https://github.com/captain-hse/practice-reports" \
  --make-html --html-output=docs/api \
  --docformat=restructuredtext src/practice_report
```

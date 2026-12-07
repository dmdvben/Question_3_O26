## Set up

1. `uv sync` creates the environment `.venv` from `pyproject.toml` and `uv.lock`.
2. The scripts read the key `BIKES_API_KEY` for `/bikes` from the file `.env` in this folder.
   The `.env` is not in the repository, so create it yourself.

## Run

`uv run weekly_bikes.py` gets the counts of weeks 49 and 50 and saves them in `data/bikes.csv`.

## Files

- `weekly_bikes.py`: the counts of all stations and weeks, saved as a CSV file
- `bikes_functions.py`: the request to the course API

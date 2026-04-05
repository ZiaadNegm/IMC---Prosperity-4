# Prosperity 4 - Trading Challenge

## What is this?

[Prosperity](https://prosperity.imc.com/) is an annual algorithmic trading challenge run by **IMC Trading**. In Prosperity 4, you write a Python trading bot (called a "Trader") that buys and sells products on a simulated exchange. Your bot receives market data (prices, orders, trades) and decides what to buy or sell to make as much profit as possible. Rounds are released over several weeks, each introducing new products and mechanics.

This repo contains our code and data for the challenge.

---

## Getting Started (Mac/Linux)

### 1. Install Python 3.12

Download and install Python **3.12** from [python.org/downloads](https://www.python.org/downloads/release/python-31210/).

After installing, open **Terminal** and verify it worked:

```bash
python3 --version
```

You should see something like `Python 3.12.10`. If you see an older version, you may need to use `python3.12` instead of `python3` in the commands below.

### 2. Clone or download this repo

If you have git installed:

```bash
git clone https://github.com/ZiaadNegm/IMC---Prosperity-4.git
cd IMC---Prosperity-4
```

Or just download the ZIP from GitHub and unzip it, then open Terminal and `cd` into the folder:

```bash
cd path/to/IMC---Prosperity-4
```

### 3. Create a virtual environment

A virtual environment keeps this project's packages separate from the rest of your system. Run this once:

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

**You need to do this every time you open a new terminal to work on this project:**

```bash
source .venv/bin/activate
```

You'll know it's active when you see `(.venv)` at the start of your terminal prompt.

### 5. Install pip (if needed) and the required packages

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This installs `numpy`, `pandas`, and `jsonpickle` which the code uses.

### 6. Open the project in VS Code

If you have [VS Code](https://code.visualstudio.com/) installed:

```bash
code .
```

This opens the current folder in VS Code. When VS Code asks you to select a Python interpreter, pick the one inside `.venv`.

---

## Project Structure

| File/Folder | What it is |
|---|---|
| `trader.py` | **Your trading bot** - this is the main file you edit. The `Trader` class has a `run()` method that gets called every tick with market data. |
| `datamodel.py` | Data classes used by the exchange (orders, trades, state). Provided by IMC - don't edit this. |
| `requirements.txt` | Python packages needed to run the code. |
| `data/` | Historical market data (prices and trades) for backtesting. |
| `notebooks/` | Jupyter notebooks for data analysis. |

---

## How It Works

1. You edit `trader.py` and write your trading logic inside the `run()` method.
2. Upload `trader.py` to the [Prosperity website](https://prosperity.imc.com/) to submit it.
3. The exchange simulator calls your `run()` method every tick, passing in a `TradingState` object with:
   - Current order book (buy/sell orders from other traders)
   - Your current positions
   - Recent trades
   - Any observations (market data specific to the round)
4. Your bot returns a dictionary of orders to place.

---

## Quick Reference

**Activate the virtual environment** (do this first every time):
```bash
source .venv/bin/activate
```

**Install a new package:**
```bash
pip install <package-name>
```
Then freeze it so others can install it too:
```bash
pip freeze > requirements.txt
```

**Deactivate the virtual environment** (when you're done):
```bash
deactivate
```

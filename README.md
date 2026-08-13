# Garden Python Exercises

This repository contains seven small Python exercises about object-oriented programming through a garden-management theme. Each exercise is standalone and can be run independently. The root `main.py` runner executes all of them and reports whether each one passed.

## Requirements

- Python 3.10 or newer
- No third-party packages

Check the installed Python version:

```bash
python3 --version
```

## Run All Exercises

From the project root, run:

```bash
python3 main.py
```

The runner starts every exercise in a separate Python process, prints its output, and returns exit status `0` when all exercises complete successfully. It returns exit status `1` if any exercise fails.

## Run One Exercise

Use Python followed by the path of the desired exercise:

```bash
python3 ex0/ft_garden_intro.py
```

Replace the path with any exercise listed below.

## Exercises

### ex0 - Garden Introduction

File: `ex0/ft_garden_intro.py`

Introduces a single rose plant using local variables for its name, height, and age. It demonstrates basic variables, formatted strings, and console output.

```bash
python3 ex0/ft_garden_intro.py
```

### ex1 - Garden Data

File: `ex1/ft_garden_data.py`

Defines a `Plant` class and builds a small plant registry. It demonstrates object creation, instance attributes, methods, lists, and iteration.

```bash
python3 ex1/ft_garden_data.py
```

### ex2 - Plant Growth

File: `ex2/ft_plant_growth.py`

Simulates one week of growth for several plants. It demonstrates mutable object state, methods that update height and age, loops, and growth calculations.

```bash
python3 ex2/ft_plant_growth.py
```

### ex3 - Plant Factory

File: `ex3/ft_plant_factory.py`

Creates several plant objects and counts how many were produced. It demonstrates class instantiation, collection processing, and a running total.

```bash
python3 ex3/ft_plant_factory.py
```

### ex4 - Garden Security

File: `ex4/ft_garden_security.py`

Defines `SecurePlant`, which protects height and age with private attributes. It demonstrates encapsulation, getter and setter methods, and validation that rejects negative values.

```bash
python3 ex4/ft_garden_security.py
```

### ex5 - Plant Types

File: `ex5/ft_plant_types.py`

Extends a base `Plant` class with `Flower`, `Tree`, and `Vegetable`. It demonstrates inheritance, method specialization, and polymorphism while processing different plant types through one list.

```bash
python3 ex5/ft_plant_types.py
```

### ex6 - Garden Analytics

File: `ex6/ft_garden_analytics.py`

Implements a larger garden management example with plant subclasses, a manager class, a nested statistics class, class methods, static methods, garden reports, and scoring.

```bash
python3 ex6/ft_garden_analytics.py
```
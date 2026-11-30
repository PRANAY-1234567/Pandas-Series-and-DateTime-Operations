# Pandas Series and DateTime Operations

## 1. Introduction

This program covers two important concepts in Pandas:

1. Creating Pandas Series using different data structures.
2. Working with DateTime data and extracting date and time components.

Import Pandas:

```python
import pandas as pd
```

---

## 2. Creating Pandas Series

A Pandas Series is a one-dimensional labelled array that can store different types of data.

### 2.1 Creating a Series Using a Tuple

```python
z = pd.Series((100, 200, 300, 400))
print(z)
```

- A tuple can be passed to `pd.Series()`.
- Pandas automatically assigns an index starting from 0.

### 2.2 Creating a Series Using a String

```python
z1 = pd.Series("Welcome")
print(z1)
```

- A string can also be passed to `pd.Series()`.
- It creates a Series containing a single value.

### 2.3 Creating a Series Using a List

```python
z2 = pd.Series([90, 66, 44, 54, 67, 78])
print(z2)
```

- A list is one of the most common ways to create a Series.
- Each element gets a default integer index.

### 2.4 Creating a Series Using a Set

```python
z3 = pd.Series({22, 55, 44, 66, 75, 44})
```

**Output:**
```python
TypeError: 'set' type is unordered
```

- A set is an unordered collection of unique elements.
- Pandas does not directly accept a set for Series creation.
- Convert the set into a list first.

Correct approach:

```python
z3 = pd.Series(list({22, 55, 44, 66, 75, 44}))
print(z3)
```

**Note:** Sets automatically remove duplicate values, and their element order is not guaranteed.

### 2.5 Creating a Series Using a Dictionary

```python
z4 = pd.Series({11: 12, 23: 32, 34: 54, 54: 32})
print(z4)
```

- Dictionary keys become Series indexes.
- Dictionary values become Series values.
- Original dictionary keys are preserved as indexes.

---

## 3. Pandas DateTime Operations

Pandas provides `pd.to_datetime()` to convert date and time values into a DateTime format.

### 3.1 Creating DateTime Data

```python
data = [
    "2026-11-30 5:50:24",
    "2025-10-29 3:45:10",
    "2024-09-02 7:30:12",
    "2023-8-10 10:10:10"
]

s = pd.DataFrame({"Date_Time": data})
```

Here:
- A list stores date and time values.
- `pd.DataFrame()` creates a DataFrame.
- `Date_Time` is the column name.

### 3.2 Converting String to DateTime

```python
s['Date_Time'] = pd.to_datetime(s["Date_Time"])
```

**Explanation:**

- Date and time values are initially stored as strings.
- `pd.to_datetime()` converts them into Pandas datetime values.
- This allows us to perform date and time operations.

### 3.3 Extracting Year

```python
s["Year"] = s["Date_Time"].dt.year
```

Extracts the year from each date.

### 3.4 Extracting Month

```python
s["MONTH"] = s["Date_Time"].dt.month
```

Extracts the month as a number (1–12).

### 3.5 Extracting Day

```python
s["DAY"] = s["Date_Time"].dt.day
```

Extracts the day of the month (1–31).

### 3.6 Extracting Hour

```python
s["HOUR"] = s["Date_Time"].dt.hour
```

Extracts the hour (0–23).

### 3.7 Extracting Minute

```python
s["MINUTE"] = s["Date_Time"].dt.minute
```

Extracts the minute (0–59).

### 3.8 Extracting Second

```python
s["Second"] = s["Date_Time"].dt.second
```

Extracts the second (0–59).

### 3.9 Extracting Day Name

```python
s["DAY_NAME"] = s["Date_Time"].dt.day_name()
```

Returns the weekday name.

Example:
- Monday
- Tuesday
- Wednesday
- Thursday
- Friday
- Saturday
- Sunday

### 3.10 Extracting Month Name

```python
s["MONTH_NAME"] = s["Date_Time"].dt.month_name()
```

Returns the full month name.

Example:
- January
- February
- March
- April
- November
- December

---

## 4. Understanding the `.dt` Accessor

The `.dt` accessor is used to access date and time properties of Pandas Series containing datetime values.

Some commonly used `.dt` attributes are:

| Attribute | Description |
|---|---|
| `.dt.year` | Extracts the year |
| `.dt.month` | Extracts the month number |
| `.dt.day` | Extracts the day |
| `.dt.hour` | Extracts the hour |
| `.dt.minute` | Extracts the minute |
| `.dt.second` | Extracts the second |
| `.dt.day_name()` | Returns the weekday name |
| `.dt.month_name()` | Returns the month name |
| `.dt.dayofweek` | Returns weekday number (Monday = 0) |
| `.dt.quarter` | Returns the quarter (1–4) |
| `.dt.days_in_month` | Returns the number of days in the month |
| `.dt.is_month_start` | Checks whether the date is the first day of the month |
| `.dt.is_month_end` | Checks whether the date is the last day of the month |
| `.dt.is_leap_year` | Checks whether the year is a leap year |

---

## 5. Complete DateTime Code

```python
import pandas as pd

data = [
    "2026-11-30 5:50:24",
    "2025-10-29 3:45:10",
    "2024-09-02 7:30:12",
    "2023-8-10 10:10:10"
]

s = pd.DataFrame({"Date_Time": data})

s["Date_Time"] = pd.to_datetime(s["Date_Time"])

s["Year"] = s["Date_Time"].dt.year
s["MONTH"] = s["Date_Time"].dt.month
s["DAY"] = s["Date_Time"].dt.day
s["HOUR"] = s["Date_Time"].dt.hour
s["MINUTE"] = s["Date_Time"].dt.minute
s["Second"] = s["Date_Time"].dt.second

s["DAY_NAME"] = s["Date_Time"].dt.day_name()
s["MONTH_NAME"] = s["Date_Time"].dt.month_name()

print(s)
```

---

## 6. Important Points to Remember

1. `pd.Series()` is used to create a Pandas Series.
2. Lists, tuples, strings and dictionaries can be used to create Series.
3. Sets cannot be directly passed to `pd.Series()`.
4. Dictionary keys become indexes, and values become Series data.
5. `pd.to_datetime()` converts date and time data into datetime format.
6. `.dt` is used to extract date and time components.
7. `day_name()` returns the weekday name.
8. `month_name()` returns the month name.

## 7. Practical Applications

DateTime operations are useful in Data Analysis for:

- Analyzing monthly and yearly sales.
- Finding the busiest days of a week.
- Analyzing employee attendance.
- Tracking customer orders.
- Analyzing website traffic.
- Finding trends based on dates.
- Calculating the time difference between events.

---

## 8. Conclusion

This program demonstrates how to create Pandas Series using different Python data structures and how to work with DateTime data.

These operations are useful for cleaning, transforming and analyzing real-world datasets.

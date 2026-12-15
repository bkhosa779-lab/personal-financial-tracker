# DataBAse Design
*****************************
# Users Table
column     type       Notes
----------------------------
id         int        pk
email      txt         unique
hashed_password     txt     never reveal
created_at      datetime    set auto

# Category Table
column      type        Notes
-------------------------------
grocery     int         - amount
transport   int         - amount
salary      int         + amount
outing      int         - amount/treated as "other"
investment  int         + amount

# Transaction Table
column      type        Notes
---------------------------------
income      int         + amount
expense     int         - amount
created_at  datetime    fk(from user_table)
user_id     int         fk(from user_table)

# Budget table
column      type        Notes
----------------------------------
rent        txt         show whether paid or unpaid
grocery     int         fk(from category table)
transport   int         fk(from category table)
investment  txt         fk(from category table)
actual amount int       income - expense
budgeted amount int     variable
status      txt         show status of every column
user_id     int         fk(from category table)
*****************************

# API Design
*******************************

# Auth API table
ACTION      HTTP_METHOD     ENDPOINT_URL
------------------------------------------
Register    POST            /auth/register
Login       POST            /auth/login

# Categories API table
ACTION              HTTP_METHOD     ENDPOINT_URL
-------------------------------------------
Create category     POST            /api/categories
Read category       GET             /api/categories
Update catergory    PUT             /api/categories{id}
DELETE              DELETE          /api/categories{id}

# Budgets API table
Action              HTTP_METHOD     ENDPOINT_URL
----------------------------------------------------
Create budget       POST            /api/budgets
Read budget         GET             /api/budget{id}
Update budget       PUT             /api/budget{id}
Delete budget       DELETE          /api/budget{id}

# Dashboard API table
Action          HTTP_METHOD         ENDPOINT_URL
----------------------------------------------------
Display Income  GET                 /api/dashboard{id}
Display Expense GET                 /api/dashboard{id}
Display Spending   GET              /api/dashboard{id}
Monthly Salary      POST            /api/dashboard{id}/month/year




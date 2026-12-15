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
COLUMN      TYPE        NOTES
---------------------------------
id          int         primary key
user_id     int         foreign key(user_table)
name        txt         shows the different categories

# Transaction Table
COLUMN          TYPE            Notes   
----------------------------------------------------------------
id              int             primary key
user_id         int             foreign key from user table
category_id     int             foreign key from catergory table
amount          int             use + for income and - for expense
                                this is to differenciate between the two
                                stored in cents, as ints not as floats for precision
date            date            when the transaction is made
created_at      datetime           when the row was added
description     txt             describe the types of transactions 

# Amount validation
~ the backend must validate the transaction amount against its category and transaction type to prevent incorrect signs.
#   Security concern
~ the backend must verify that a category_id belongs to the same user_id making the transaction

# Budget table
column              type        Notes
--------------------------------------
id                  int         primary key
user_id             int         foreign key(user table)
                                unique on (user_id, category_id, month, year).
category_id         int         foreign key(category table)
month               int       shows monthly budget
year                int        shows the year
limit_amount        int         determines the budget for a category
# unique constraints
~ a user can have one budget per catergory per month and year

# API Design
*******************************
# Auth API table
ACTION      HTTP_METHOD     ENDPOINT_URL    Status_code
--------------------------------------------------------
Register    POST            /api/register   201
Login       POST            /api/login      200

# Categories API table
ACTION              HTTP_METHOD     ENDPOINT_URL        Status_code
---------------------------------------------------------------------
Create category     POST            /api/categories         201
Read category       GET             /api/categories         200
Read category       GET             /api/categories/{id}    200
Update catergory    PUT             /api/categories/{id}    200
DELETE              DELETE          /api/categories/{id}    204

# Transaction API table
Action              HTTP_METHOD     ENDPOINT_URL        Status_code
-----------------------------------------------------------------
Create transaction  POST            /api/transaction        201
Read transaction    GET             /api/transaction        200
Read transaction    GET             /api/transaction/{id}   200
Read transaction    GET           /api/transaction?month=12&year=2026 200
Update transaction  PUT             /api/transaction/{id}   200
Delete transaction  DELETE          /api/transaction{id}    204


# Budgets API table
Action              HTTP_METHOD     ENDPOINT_URL        Status_code
-------------------------------------------------------------------
Create budget       POST            /api/budgets            201
Read budget         GET             /api/budgets            200
Read budget         GET             /api/budgets/{id}       200
Update budget       PUT             /api/budgets/{id}       200
Delete budget       DELETE          /api/budgets/{id}       204

# Dashboard API table
Action          HTTP_METHOD         ENDPOINT_URL        Status_code
-------------------------------------------------------------------------
SUMMARY         GET       /api/dashboard/summary?month=12&year=2026 200




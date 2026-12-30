# CBSE Question Paper Dataset
This repository contains scripts, tools and other utilities
that can be used to extract and collect questions and other information
from the question papers and marking scheme of CBSE


## Usage

Install `sqlite` binaries from the website or your package manager \
Then create a database and run some query on it to save to disk

```bash
sqlite3 ./database/data/dataset.db
```

```sql
CREATE TABLE test (
  id INTEGER PRIMARY KEY,
  test TEXT
);

.quit;
```

Copy `.env.example` to `.env` and change password and other values \
Then start the containers

```bash
docker compose up -d
```

Enter the password on [http://localhost:8001](http://localhost:8001) \
Add database connection > SQLite File \
Give any name and set `/db/dataset.db` as the path then connect \
You can now view and run SQL queries


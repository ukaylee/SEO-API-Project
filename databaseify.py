import requests
import pandas as pd
import sqlalchemy as db
import os

API_KEY = os.environ.get("NASA_API_KEY")
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None) #i want it to show all my columns instead of just saying ...

r1 = requests.get('https://api.nasa.gov/planetary/apod', params={"api_key": API_KEY, "count":7})

if r1.status_code != 200:
  print("API error:", r1.status_code)
  print(r1.text)
  #i keep getting a 503 error for some reason so i just added a guard
else:
  df = pd.DataFrame.from_dict(r1.json())

  engine = db.create_engine('sqlite:///nasa_apod.db')

  df.to_sql('apod', con=engine, if_exists='replace', index=False)

  with engine.connect() as connection:
    query_result = connection.execute(db.text("SELECT date, explanation, title FROM apod WHERE date > '2000-01-01';")).fetchall()
    print(pd.DataFrame(query_result)) #prints some apod pictures that are all after the year 2000
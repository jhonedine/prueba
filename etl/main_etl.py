import pandas as pd
import requests
from prophet import Prophet
from sqlalchemy import create_engine
from dotenv import load_dotenv
from scipy import stats
import numpy as np


def load_data():
    df = pd.read_csv('./data/ventas.csv')
    df['date'] = pd.to_datetime(df['date'])
    return df


def fetch_weather(df):
    start_date = df['date'].min().date()
    end_date = df['date'].max().date()
    url = (
        'https://api.open-meteo.com/v1/forecast?latitude=4.61&longitude=-74.08'
        '&daily=temperature_2m_max&timezone=auto'
        f'&start_date={start_date}&end_date={end_date}'
    )
    response = requests.get(url)
    response.raise_for_status()
    data_clima = response.json()['daily']
    df_clima = pd.DataFrame(data_clima)
    df_clima.rename(columns={'time': 'date', 'temperature_2m_max': 'temperature'}, inplace=True)
    df_clima['date'] = pd.to_datetime(df_clima['date'])
    return df_clima


def merge_data(df_ventas, df_clima):
    return df_ventas.merge(df_clima, on='date', how='left')


def remove_outliers(df):
    df_numeric = df[['price', 'sales', 'temperature']]
    z_scores = np.abs(stats.zscore(df_numeric))
    return df[(z_scores < 3).all(axis=1)]


def train_prophet_model(df):
    df_prophet = df[['date', 'sales']].rename(columns={'date': 'ds', 'sales': 'y'})
    model = Prophet()
    model.fit(df_prophet)
    future = model.make_future_dataframe(periods=0)
    forecast = model.predict(future)
    df = df.merge(forecast[['ds', 'yhat']], left_on='date', right_on='ds', how='left')
    df.rename(columns={'yhat': 'sales_prediction'}, inplace=True)
    df.drop(columns=['ds'], inplace=True)
    return df


def save_to_db(df):
    load_dotenv()
    DB_URI = os.getenv("DB_URI")
    engine = create_engine(DB_URI)
    df.to_sql('sales_predictions2', engine, if_exists='replace', index=False)


def main():
    try:
        df_ventas = load_data()
        df_clima = fetch_weather(df_ventas)
        df = merge_data(df_ventas, df_clima)
        df_clean = remove_outliers(df)
        df_final = train_prophet_model(df_clean)
        save_to_db(df_final)
        print("\u2705 ETL ejecutado correctamente.")
    except Exception as e:
        print(f"\u274C Error durante la ejecución del ETL: {e}")


if __name__ == "__main__":
    main()

from prophet import Prophet
import pandas as pd

def train_prophet_model(df: pd.DataFrame) -> Prophet:
    """
    Train a Prophet model to forecast DebtPctGDP based on DeficitPctGDP and ECBRate.
    
    Parameters:
        df (pd.DataFrame): Must include columns 'Year', 'DebtPctGDP', 'DeficitPctGDP', 'ECBRate'
    
    Returns:
        Prophet: A trained model
    """
    # Prepare DataFrame for Prophet
    df_prophet = df.copy()
    df_prophet["ds"] = pd.to_datetime(df_prophet["Year"], format="%Y")
    df_prophet["y"] = df_prophet["DebtPctGDP"]

    model = Prophet(yearly_seasonality=False, weekly_seasonality=False, daily_seasonality=False)
    model.add_regressor("DeficitPctGDP")
    model.add_regressor("ECBRate")

    model.fit(df_prophet[["ds", "y", "DeficitPctGDP", "ECBRate"]])
    return model


def forecast_with_model(model: Prophet, future_df: pd.DataFrame) -> pd.DataFrame:
    """
    Forecast DebtPctGDP using the trained model and a future scenario DataFrame.

    Parameters:
        model (Prophet): Trained Prophet model
        future_df (pd.DataFrame): Must include 'Year', 'DeficitPctGDP', 'ECBRate'

    Returns:
        pd.DataFrame: Forecast with columns ['ds', 'yhat', 'yhat_lower', 'yhat_upper']
    """
    df = future_df.copy()
    df["ds"] = pd.to_datetime(df["Year"], format="%Y")
    
    forecast = model.predict(df[["ds", "DeficitPctGDP", "ECBRate"]])
    return forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]]


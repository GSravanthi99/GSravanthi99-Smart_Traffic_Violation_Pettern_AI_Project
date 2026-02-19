
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def train_arima(data):
    model = ARIMA(data, order=(5,1,0))
    model_fit = model.fit()
    return model_fit

def forecast(model, steps=5):
    return model.forecast(steps=steps)

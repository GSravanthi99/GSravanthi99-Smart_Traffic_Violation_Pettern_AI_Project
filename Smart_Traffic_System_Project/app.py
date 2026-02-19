
from database.db_config import connect_db
from ml_models.forecast import train_arima, forecast
from reporting.auto_report import generate_excel, generate_pdf
from camera_integration.camera_api import fetch_camera_data

print("Smart Traffic Management System Initialized Successfully!")

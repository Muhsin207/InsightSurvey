import os

class Config:
    SECRET_KEY = "survey123"

    SQLALCHEMY_DATABASE_URI = "postgresql://insightuser:1AiE4yZFiyWTtS4AXmpLVqL06dRlLTOp@dpg-d99kp5a8qa3s73d6ou90-a.singapore-postgres.render.com/insightsurvey"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
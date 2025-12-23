import pandas as pd
from sklearn.model_selection import train_test_split  #to split data
from sklearn.ensemble import RandomForestRegressor #to create model
from sklearn.preprocessing import OneHotEncoder #to handle categorical variables
from sklearn.compose import ColumnTransformer #to apply transformations
from sklearn.pipeline import Pipeline #to create pipeline
import joblib #to save model

def train_model(df):
    """train a machine learning model using the provided dataframe"""

    #separate tips and rest of the features as x and y
    x = df.drop('tip',axis=1)
    y = df['tip']

    #identify categorical and numerical columns
    categorical_cols = x.select_dtypes(include=['category']).columns
    numerical_cols = x.select_dtypes(exclude=['category']).columns

    #one-hot encoder categorical variables
    preprocessor = ColumnTransformer(
        transformers=[
            ('num','passthrough',numerical_cols),
            ('cat',OneHotEncoder(), categorical_cols)
        ]

    )
    # create a pipeline with preprocess and model
    model = Pipeline(
        steps=[
            ('preprocessor',preprocessor),
             ('regressor', RandomForestRegressor(n_estimators=100,random_state=42))
        ]
    )
    #  spilt the data into training and testing sets
    x_train,x_test,y_train,y_test= train_test_split(x,y, test_size=0.2, random_state=42)

    #
    model.fit(x_train,y_train)

    return model
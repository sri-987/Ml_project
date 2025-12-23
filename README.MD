Create a MLPROJECT folder in pc/laptop
Create environment in that folder to create this  we use Python -m venv ml_ku_project(folder_name).
Activate the environment 
To activate we use ./folder_name/Scripts/activate
First we created frontend and backend folders and readme.md file
In backend folder we created load_data.py file under the data folder. And we cretaed train_model.py file under model folder. And requiremnts.txt ,app.py and pickle file train_save.py
In frontend folder,we create a app.py and requirements.txt

# Inside  data folder,we created a file load_data.py and inside model folder we created a file train_model.py

# After creating files we created train_save.py and loaded the requirements.txt
# To load libraries we use pip install -r requirements.txt
# After this we ran our train_save.py which created a pkl file.

# Run the app.py
# Start another terminal to use the files realted to frontend
# Again we have to activate the environment

In frontend we created requirements.txt and app.py
before  we run we will load the libraries which is required in the frontend folder
# after loading the libraries we ran app.py in frontend through streamlit
# to run streamlit we use streamlit run File_name.py

# Push to github
git init
git add backend/frontend/readme.md
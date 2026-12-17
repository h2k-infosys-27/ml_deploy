Machine prediction maintenance--ML deployment

A machine elarning application predicts whether an industraul machine requires servicing based on temp,noise,vibration and visible wear

Technologies used:
------------------

Python
Pandas
Scikitlearn
Logistic regression
joblib
FAstAPI
UVIcorn
Pydantic
Docker
git and github

Train the model
---------------
python src/train.py

Run the FASTAPI locally
-----------------------

uvicorn api.main:app --reload

Docker deployment:
------------------

Building the docker image:
-------------------------
docker build -t ml-deploy:v2 .

docker images

docker run -d --name ml-container -p 127.0.0.1:8000:8000 ml-deploy:v2


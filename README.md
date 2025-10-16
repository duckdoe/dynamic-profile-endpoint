## Dynamic profile endpoint

A dynamic profile endpoint that returns my profile information along with a dynamic cat fact fetched from an external api.

External api: http://catfact.ninja/fact

Stack: Python/Flask

To build this on your local machine, enter the following highlighted text into your terminal.

Clone this repository

``
git clone https://repo.clone
``


Create a virtual environment

``
python -m venv venv
``

Activate the virtual environment

``
bash: source venv/bin/activate
``

``
powershell: venv/Scripts/activate.ps1
``

Install packages:

``pip install flask requests``

To run the server

``python app.py``

To test the api run

``python test.py``
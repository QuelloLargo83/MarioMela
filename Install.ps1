$VenvPath="venv"

if (-Not (Test-Path -Path $VenvPath))
{
	python3.11 -m venv $VenvPath
		
}


#attivo il venv
.\$VenvPath\scripts\activate.ps1 


pip install -r requirements.txt


python game.py

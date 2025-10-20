@echo off
echo Starting Rasa Actions Server...
cd rasa
python -m rasa run actions --port 5055
pause
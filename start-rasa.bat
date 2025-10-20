@echo off
echo Starting Rasa Chatbot...
cd rasa
python -m rasa run --enable-api --cors "*" --port 5005
pause
ADK WEB
adk web

curl -X POST "http://127.0.0.1:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{
           "message": "Que horas são em Nova York?",
           "session_id": "teste_123",
           "user_id": "usuario_teste"
         }'
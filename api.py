from fastapi import APIRouter
from pydantic import BaseModel
from google.genai import types

# Use InMemoryRunner para facilitar, pois ele já configura serviços em memória
from google.adk.runners import InMemoryRunner
from root_agent.agent import root_agent


router = APIRouter()

runner = InMemoryRunner(agent=root_agent)

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default_session" # Adicionado session_id para manter contexto
    user_id: str = "default_user"


@router.post("/chat")
async def chat(req: ChatRequest):
    # Cria a mensagem no formato esperado pelo ADK
    new_message = types.UserContent(parts=[types.Part(text=req.message)])

    # Verifica s a sessão existe
    session = await runner.session_service.get_session(
        app_name=runner.app_name,
        user_id=req.user_id,
        session_id=req.session_id
    )
    if not session:
        await runner.session_service.create_session(
            app_name=runner.app_name,
            user_id=req.user_id,
            session_id=req.session_id
        )

    response_text = ""

    # Usa run_async para processar a mensagem
    # O run_async retorna um gerador assíncrono de eventos
    async for event in runner.run_async(
        user_id=req.user_id,
        session_id=req.session_id,
        new_message=new_message
    ):
        # Captura o texto da resposta do modelo
        # O evento pode conter várias coisas, aqui focamos no conteúdo de texto
        if event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    response_text += part.text

    return {
        "response": response_text
    }
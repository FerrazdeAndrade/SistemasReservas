from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routers import usuario_router, recurso_router, reserva_router

app = FastAPI(title="Sistema de Reservas Universitário", version="1.0.0")

# Registro global de Handlers de Erro para respostas padronizadas exigidas
@app.exception_handler(Exception)
def catch_all_exception_handler(request: Request, exc: Exception):
    # Imprime o erro real diretamente no terminal do Uvicorn para você ler
    print("🚨 ERRO REAL CAPTURADO:", repr(exc))  
    
    # Trata erros capturados do Pydantic @model_validator ou HTTPExceptions nativos
    if hasattr(exc, 'status_code') and hasattr(exc, 'detail'):
        return JSONResponse(status_code=exc.status_code, content=exc.detail)
    
    # Fallback para erros de validação puros que viram string
    if "Validação" in str(exc) or "validation" in str(exc).lower():
        return JSONResponse(
            status_code=400,
            content={"error": "VALIDATION_ERROR", "message": str(exc)}
        )
        
    return JSONResponse(
        status_code=500,
        content={"error": "INTERNAL_SERVER_ERROR", "message": "Ocorreu um erro interno no servidor."}
    )

app.include_router(usuario_router.router)
app.include_router(recurso_router.router)
app.include_router(reserva_router.router)
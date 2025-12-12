# Escolhe uma imagem oficial do Python enxuta
FROM python:3.12-slim

# Não gerar .pyc e enviar logs diretamente (melhora DX)
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Define a pasta de trabalho dentro do container
WORKDIR /app

# Copia só o requirements para instalar dependências (cache de build mais eficiente)
COPY requirements.txt .

# Instala o Django e demais libs do requirements
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o restante do projeto para dentro do container
COPY . .

# Comando padrão: rodar o servidor do Django ouvindo em todas as interfaces, porta 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

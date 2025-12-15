# Testes Automatizados

Estudos sobre automatização de testes unitários utilizando Django e Docker, aplicados a um sistema institucional, com foco em qualidade de software, confiabilidade e boas práticas de desenvolvimento.

O projeto segue majoritariamente o tutorial oficial do Django e foi adaptado para execução em ambiente conteinerizado, permitindo padronização do ambiente e facilidade de manutenção.

## Começando

Estas instruções permitem obter uma cópia do projeto em funcionamento na máquina local para fins de desenvolvimento, estudo e execução de testes automatizados.

## Pré-requisitos

Git instalado  
WSL2 com Ubuntu instalado  
Docker Desktop com integração ao WSL2 habilitada  
Visual Studio Code (opcional)

Não é necessário instalar Python ou Django localmente, pois todo o ambiente roda dentro do Docker.

Verificações no terminal:

git --version  
docker --version  
docker compose version  
wsl --list --verbose  

## Instalação

Clonar o repositório:

git clone <url-do-repositorio>

Acessar a pasta do projeto:

cd nome-do-projeto

Construir a imagem Docker:

docker compose build

Subir os containers:

docker compose up

Verificar se o container está rodando:

docker compose ps

Acessar o container da aplicação:

docker compose exec web bash

Criar migrações:

python manage.py makemigrations

Aplicar migrações:

python manage.py migrate

Criar superusuário (opcional):

python manage.py createsuperuser

Executar o servidor:

python manage.py runserver 0.0.0.0:8000

A aplicação estará disponível em:

http://localhost:8000

## Executando os testes

Executar todos os testes:

docker compose exec web python manage.py test

Executar testes do app core:

docker compose exec web python manage.py test core

Executar testes do app accounts:

docker compose exec web python manage.py test accounts

Os testes são executados em banco de dados temporário e de forma isolada.

## Implantação

Para implantação em ambiente ativo, recomenda-se o uso de servidor Linux com Docker, ajuste das variáveis de ambiente, configuração de banco de dados externo e execução das migrações antes da inicialização do serviço.

## Construído com

Django  
Docker  
Docker Compose  
Git  
WSL2  

## Colaborando

Siga boas práticas de versionamento, organização do código e escrita de testes automatizados ao contribuir com o projeto.

## Versão

O controle de versão do projeto é realizado utilizando GitLab.

## Autores

Sthefany Neri Silva – Desenvolvimento e testes unitários

## Licença

Projeto destinado a fins acadêmicos e educacionais.

Consulte o arquivo LICENSE.md para mais detalhes.

## Agradecimentos

Comunidade Django  
Documentação oficial do Django  
Professores e orientadores

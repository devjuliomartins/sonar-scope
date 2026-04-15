# Sonar Scope

Ferramenta criada para **automatizar a análise de qualidade de código entre diferentes versões de um repositório Git usando o SonarQube**.

## Como surgiu

Este projeto nasceu a partir de um exercício da faculdade. O professor solicitou a análise comparativa de **3 versões diferentes** de um mesmo repositório, coletando métricas no SonarQube e gerando um relatório.

O processo manual era repetitivo e demorado:
- Baixar cada versão do projeto
- Rodar o SonarScanner
- Acessar o SonarQube
- Anotar as métricas
- Comparar os resultados

Para evitar esse retrabalho, surgiu esta ferramenta.

## O que a aplicação faz

Basta informar:
- URL do repositório
- Versões, tags, branches ou commits

A aplicação:
1. Clona automaticamente cada versão
2. Executa o SonarScanner
3. Coleta as métricas no SonarQube
4. Organiza os dados para facilitar a comparação
5. Gera um relatório pronto para análise

## Métricas coletadas

- Bugs
- Vulnerabilidades
- Code Smells
- Cobertura de testes
- Duplicação de código
- Technical Debt
- Maintainability Rating
- Reliability Rating

## Stack

- Backend em Python com FastAPI
- Frontend em React
- SonarQube e SonarScanner
- Docker

## Objetivo

Transformar um processo manual e cansativo em algo automático, rápido e reproduzível, além de servir como projeto pessoal e acadêmico.
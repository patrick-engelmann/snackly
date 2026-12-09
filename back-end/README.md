# Backend 

Backend criado em camadas inspirado no architecture do Outsystems.

## Estruturas de pastas
-Foundation: Funcionalidades técnicas reutilizáveis, como a conexão com o banco e utilitários. 
-Core: Núcle do sistema, dividido em core-services e business-logic.
  -core-services: Entidades e operações de bancos, como criar, editar e deletar.
  -business-logic: Regras de negócios, que usa o core-services.
-end-user: Rotas e controllers da API, que chamam o business-logic.
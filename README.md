# RecifeGourmet AI - Assistente Virtual de Recomendações Gastronômicas

Assistente virtual desenvolvido com Inteligência Artificial para recomendar restaurantes na cidade do Recife (PE) de acordo com as preferências da pessoa usuária (bairro, tipo de culinária, faixa de preço, ambiente e restrições alimentares).

## Estrutura do Projeto
- `data/restaurantes_recife.json`: Base de conhecimento estruturada utilizada para ancorar as respostas do agente.
- `docs/01-documentacao.md`: Escopo, público-alvo e regras de comportamento do assistente.
- `docs/02-prompts.md`: Engenharia do System Prompt e diretrizes anti-alucinação.
- `docs/03-avaliacao-e-pitch.md`: Cenários de teste, métricas de validação e pitch de apresentação.
- `src/app.py`: Aplicação funcional em Python conectada à API do Google Gemini.

## Como Executar Localmente
1. Clone este repositório:
   ```bash
   git clone [https://github.com/seu-usuario/assistente-gastronomico-recife.git](https://github.com/seu-usuario/assistente-gastronomico-recife.git)
   cd assistente-gastronomico-recife

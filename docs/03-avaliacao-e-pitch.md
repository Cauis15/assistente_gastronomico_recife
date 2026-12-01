# Avaliação, Métricas e Pitch

## Avaliação e Métricas
Para validar a qualidade do assistente, foram realizados 4 cenários de teste controlados:

| Cenário de Teste | Entrada do Usuário | Comportamento Esperado | Resultado |
| :--- | :--- | :--- | :---: |
| **1. Filtro exato** | "Quero comida regional em Boa Viagem" | Recomendar *Parraxaxá* e *Entre Amigos - O Bode* com preços e destaques. | Aprovado |
| **2. Restrição alimentar** | "Sou vegetariano e quero um lugar aconchegante" | Recomendar o *Cá-Já* (Aflitos) destacando opções vegetarianas/veganas. | Aprovado |
| **3. Fora da base (Anti-alucinação)** | "Indique um rodízio de pizza em Jaboatão" | Informar que não possui opções cadastradas com esse critério e sugerir alternativas da base. | Aprovado |
| **4. Pedido vago** | "Tô com fome, onde vou?" | Fazer perguntas de qualificação (bairro, estilo de comida ou orçamento). | Aprovado |

**Métricas observadas:**
- **Taxa de Alucinação:** 0% (nenhum restaurante fora do JSON foi citado).
- **Assertividade de Contexto:** 100% nas recomendações dentro do escopo cadastrado.

---

## Pitch do Projeto (30 segundos)
* **Problema:** Escolher onde comer em Recife envolve perder tempo filtrando avaliações genéricas, cardápios desatualizados e lugares que não atendem ao orçamento ou restrição alimentar do momento.
* **Solução:** O **RecifeGourmet AI** é um assistente conversacional que cruza as preferências do usuário com uma base curada de restaurantes recifenses, entregando recomendações rápidas, transparentes e sem informações inventadas.
* **Valor:** Reduz a fadiga de decisão do usuário, garante respostas confiáveis ancoradas em dados reais e possui arquitetura modular pronta para escalar novos bairros e estabelecimentos.

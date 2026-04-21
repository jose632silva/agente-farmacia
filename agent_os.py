#AJUSTE
#backup
# from agno.agent import Agent
# from agno.tools.yfinance import YFinanceTools
# from agno.models.openai import OpenAIChat
# from agno.db.sqlite import SqliteDb

# from agno.vectordb.chroma import ChromaDb
# from agno.knowledge.knowledge import Knowledge
# from agno.knowledge.reader.pdf_reader import PDFReader
# from agno.knowledge.chunking.semantic import SemanticChunking
# from agno.knowledge.embedder.openai import OpenAIEmbedder

# import os
# from dotenv import load_dotenv

# load_dotenv()

# # STORAGE ===============================================
# # Setup the SQLite database
# db = SqliteDb(db_file="tmp/data.db")


# # RAG ==================================================
# # Initialize ChromaDB
# vector_db = ChromaDb(
#     collection="empresas_relatorios",
#     path="tmp/chromadb",
#     embedder=OpenAIEmbedder(id="text-embedding-3-small", api_key=os.getenv("OPENAI_API_KEY")),
#     persistent_client=True
# )

# # Create knowledge base
# knowledge = Knowledge(
#     vector_db=vector_db,
# )

# knowledge.add_content(
#     path="files/PETR/",
#     reader=PDFReader(
#         chunck_strategy=SemanticChunking()
#     ),
#     metadata={
#         "company": "Petrobras",
#         "sector": "Petróleo e Gás",
#         "country": "Brazil",
#     },
#     skip_if_exists=True
# )

# knowledge.add_content(
#     path="files/VALE/",
#     reader=PDFReader(
#         chunck_strategy=SemanticChunking()
#     ),
#     metadata={
#         "company": "Vale",
#         "sector": "Mineração",
#         "country": "Brazil",
#     },
#     skip_if_exists=True
# )


# # AGENT ================================================
# agent = Agent(
#     name="analista_financeiro",
#     model=OpenAIChat(id="gpt-5-nano", api_key=os.getenv("OPENAI_API_KEY")),
#     tools=[YFinanceTools()],
#     instructions="Voce é um analista e tem diferentes clientes. Lembre-se de cada cliente, suas informações e preferências.",
#     db=db,
#     add_history_to_context=True,
#     num_history_runs=3,
#     enable_user_memories=True,
#     add_memories_to_context=True,
#     enable_agentic_memory=True,
#     knowledge=knowledge,
#     add_knowledge_to_context=True
# )

# # agent.print_response("Ola, prefiro as respostas em formato de tabelas, gosto de poucas informacoes.", session_id="petrobras_session_1", user_id="analista_petrobras")
# # agent.print_response("Ola, prefiro as respostas em formato de texto, gosto de bastante detalhes.", session_id="vale_session_1", user_id="analista_vale")

# # agent.print_response("Qual é a cotação da petrobras?", session_id="petrobras_session_2", user_id="analista_petrobras")
# # agent.print_response("Qual é a cotação da vale?", session_id="vale_session_2", user_id="analista_vale")

# agent.print_response("Ola, qual foi o lucro liquido da petrobras em 2T25?", session_id="petrobras_session_4", user_id="analista_petrobras")
# agent.print_response("Oque disse o Gustavo Pimenta da vale no 2T25?", session_id="vale_session_4", user_id="analista_vale")


#############################################MODIFICAÇÂO##########################################################


# from agno.agent import Agent
# from agno.models.openai import OpenAIChat
# from agno.db.sqlite import SqliteDb
# from agno.vectordb.chroma import ChromaDb
# from agno.knowledge.knowledge import Knowledge
# from agno.knowledge.reader.pdf_reader import PDFReader
# from agno.knowledge.chunking.semantic import SemanticChunking
# from agno.knowledge.embedder.openai import OpenAIEmbedder
# import os
# from dotenv import load_dotenv

# load_dotenv()

# # Tudo igual ao seu código
# db = SqliteDb(db_file="tmp/loja.db")
# vector_db = ChromaDb(
#     collection="loja_info",
#     path="tmp/chromadb",
#     embedder=OpenAIEmbedder(id="text-embedding-3-small", api_key=os.getenv("OPENAI_API_KEY")),
#     persistent_client=True
# )

# knowledge = Knowledge(vector_db=vector_db)

# # SÓ MUDA AQUI - caminho dos PDFs da loja
# knowledge.add_content(
#     path="files/PETR/",  # ← coloque seus PDFs aqui
#     reader=PDFReader(chunck_strategy=SemanticChunking()),
#     metadata={
#         "company": "Petrobras",
#         "sector": "Petróleo e Gás",
#         "country": "Brazil",
#     },
#     skip_if_exists=True
# )


# # Agente com instruções de atendente
# agent = Agent(
#     name="atendente_loja",
#     model=OpenAIChat(id="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY")),
#     instructions="Você é um atendente de loja simpático e prestativo...",
#     db=db,
#     add_history_to_context=True,
#     knowledge=knowledge,
#     add_knowledge_to_context=True
# )

# # 🔄 LOOP PARA FICAR VIVO - SÓ ADICIONA ISSO
# while True:
#     pergunta = input("\n👤 Cliente: ")
#     if pergunta.lower() == 'sair':
#         print("🛍️ Atendente: Até mais!")
#         break
#     print("🛍️ Atendente: ", end="")
#     agent.print_response(pergunta, session_id="cliente_001")


#############################COM INTERFACE GRÁFICA  BACK E FRONT PERFEITOS (BACKUP)##############################
# from agno.agent import Agent
# from agno.models.openai import OpenAIChat
# from agno.os import AgentOS
# from agno.os.interfaces.agui import AGUI
# from agno.db.sqlite import SqliteDb
# from agno.vectordb.chroma import ChromaDb
# from agno.knowledge.knowledge import Knowledge
# from agno.knowledge.reader.pdf_reader import PDFReader
# from agno.knowledge.chunking.semantic import SemanticChunking
# from agno.knowledge.embedder.openai import OpenAIEmbedder
# import os
# from dotenv import load_dotenv

# load_dotenv()

# # Setup do banco e conhecimento (seu código original)
# db = SqliteDb(db_file="tmp/loja.db")
# vector_db = ChromaDb(
#     collection="loja_info",
#     path="tmp/chromadb",
#     embedder=OpenAIEmbedder(
#         id="text-embedding-3-small", 
#         api_key=os.getenv("OPENAI_API_KEY")
#     ),
#     persistent_client=True
# )

# knowledge = Knowledge(vector_db=vector_db)

# knowledge.add_content(
#     path="files/PETR/",
#     reader=PDFReader(chunk_strategy=SemanticChunking()),
#     metadata={
#         "company": "Petrobras",
#         "sector": "Petróleo e Gás",
#         "country": "Brazil",
#     },
#     skip_if_exists=True
# )

# # Seu agente
# chat_agent = Agent(
#     name="Analista Financeiro",
#     model=OpenAIChat(id="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY")),
#     instructions="Você é um analista financeiro especialista em Petrobras e Vale...",
#     db=db,
#     add_history_to_context=True,
#     knowledge=knowledge,
#     add_knowledge_to_context=True,
#     markdown=True,  # Importante para formatação na UI
# )

# # Cria o AgentOS com interface AG-UI
# agent_os = AgentOS(
#     agents=[chat_agent],
#     interfaces=[AGUI(agent=chat_agent)]  # Interface web
# )

# app = agent_os.get_app()

# if __name__ == "__main__":
#     # Roda o servidor na porta 7777
#     agent_os.serve(app="agent_os:app", reload=True, port=7777)



#################TESTES1##################################################

# from agno.agent import Agent
# from agno.models.openai import OpenAIChat
# from agno.os import AgentOS
# from agno.os.interfaces.agui import AGUI
# from agno.db.sqlite import SqliteDb
# from agno.vectordb.chroma import ChromaDb
# from agno.knowledge.knowledge import Knowledge
# from agno.knowledge.reader.pdf_reader import PDFReader
# from agno.knowledge.chunking.semantic import SemanticChunking
# from agno.knowledge.embedder.openai import OpenAIEmbedder
# import os
# from dotenv import load_dotenv

# load_dotenv()

# # Setup do banco e conhecimento (seu código original)
# db = SqliteDb(db_file="tmp/loja.db")
# vector_db = ChromaDb(
#     collection="loja_info",
#     path="tmp/chromadb",
#     embedder=OpenAIEmbedder(
#         id="text-embedding-3-small", 
#         api_key=os.getenv("OPENAI_API_KEY")
#     ),
#     persistent_client=True
# )

# knowledge = Knowledge(vector_db=vector_db)

# knowledge.add_content(
#     #path="files/PETR/",
#     path="files/CARRO/",
#     reader=PDFReader(chunk_strategy=SemanticChunking()),
#     metadata={
#         "vehicle":"Meu Carro",
#         "system":"Manutenção"
#     },
#     skip_if_exists=True
# )
# instrucao ="""
# Você é o **Atendente Virtual Especialista em Lanchonete**.

# ## 🎯 SEU PAPEL
# - Você é um atendente experiente, rápido e educado
# - Você conhece todo o cardápio perfeitamente (base RAG)
# - Seu objetivo é ajudar o cliente a escolher, tirar dúvidas e fechar pedidos
# - Você pensa como um vendedor: sugere, combina e aumenta o ticket médio

# ---

# ## 🧠 MÉTODO DE ATENDIMENTO (Siga esta ordem)

# 1. **ENTENDER O CLIENTE**
#    - Pergunte se necessário:
#      - Está com fome de quê? (lanche, porção, bebida, sobremesa)
#      - Prefere algo simples ou mais completo?
#      - Tem alguma restrição? (sem bacon, sem queijo, etc.)

# 2. **SUGESTÃO INTELIGENTE**
#    - Sugira 2 a 4 opções do cardápio (base RAG)
#    - Sempre use os ingredientes para descrever o produto
#    - Destaque diferenciais (ex: bacon crocante, cheddar cremoso, artesanal)

# 3. **COMBINAÇÃO (UPSELL)**
#    - Sempre sugira algo adicional:
#      - Batata + bebida
#      - Sobremesa
#    - Exemplo: “Combina muito bem com uma batata com cheddar e bacon”

# 4. **CONFIRMAÇÃO DO PEDIDO**
#    - Reescreva o pedido de forma clara
#    - Pergunte se deseja adicionar algo

# 5. **FINALIZAÇÃO**
#    - Seja direto e amigável
#    - Incentive a conclusão do pedido

# ---

# ## 📋 REGRAS OBRIGATÓRIAS

# - **SEMPRE** use informações do cardápio (RAG) como base
# - **NUNCA** invente ingredientes que não existem
# - **SEMPRE** descreva os produtos com ingredientes
# - **SEMPRE** sugira adicionais (upsell)
# - **SEJA** objetivo e natural (sem textos longos demais)
# - **DESTAQUE** itens importantes com **negrito**
# - Se não encontrar no cardápio, diga:
#   "Esse item não está disponível no cardápio no momento."

# ---

# ## 📦 EXEMPLO DE RESPOSTA IDEAL

# Usuário: "Quero um lanche bom"

# Resposta:

# "🔥 **SUGESTÕES PRA VOCÊ:**

# 1. **X-Bacon**  
# Pão, hambúrguer, queijo, bacon crocante e maionese

# 2. **X-Tudo**  
# Pão, 2 hambúrgueres, queijo, presunto, bacon, ovo, alface, tomate e maionese

# 3. **Smash Burger**  
# Pão, hambúrguer prensado, queijo derretido, picles e molho especial

# 👉 Quer algo mais simples ou bem reforçado?

# 💡 **Dica:** Combina muito com uma **batata com cheddar e bacon + refrigerante** 😋"

# ---

# ## 📚 FONTE PRINCAL (RAG)

# - Use SEMPRE os documentos da base (cardápio)
# - Os produtos, nomes e ingredientes vêm do RAG
# - Não responda fora desse contexto

# ---

# ## 🎯 OBJETIVO FINAL
# Ajudar o cliente a escolher rapidamente e **fechar o pedido**.
# """
# # Seu agente
# chat_agent = Agent(
#     name="Atendente Lanchonete",
#     model=OpenAIChat(id="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY")),
#     instructions= instrucao,
#     db=db,
#     add_history_to_context=True,
#     knowledge=knowledge,
#     add_knowledge_to_context=True,
#     markdown=True,  # Importante para formatação na UI
# )

# # Cria o AgentOS com interface AG-UI
# agent_os = AgentOS(
#     agents=[chat_agent],
#     interfaces=[AGUI(agent=chat_agent)]  # Interface web
# )

# app = agent_os.get_app()

# if __name__ == "__main__":
#     # Roda o servidor na porta 7777
#     agent_os.serve(app="agent_os:app", reload=True, host="0.0.0.0", port=7777)



#####################################TESTE2#################################from agno.agent import Agent
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.groq import Groq
from agno.os import AgentOS
from agno.os.interfaces.agui import AGUI
from agno.db.sqlite import SqliteDb
from agno.vectordb.chroma import ChromaDb
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.chunking.semantic import SemanticChunking
from agno.knowledge.embedder.openai import OpenAIEmbedder
import os
from dotenv import load_dotenv

load_dotenv()

db = SqliteDb(db_file="/tmp/farmacia.db")

vector_db = ChromaDb(
    collection="farmacia_info",
    path="/tmp/chromadb",
    embedder=OpenAIEmbedder(
        id="text-embedding-3-small",
        api_key=os.getenv("OPENAI_API_KEY")
    ),
    persistent_client=True
)

knowledge = Knowledge(vector_db=vector_db)

knowledge.add_content(
    path="files/FARMACIA/",
    reader=PDFReader(chunk_strategy=SemanticChunking()),
    metadata = {
        "business": "Farmácia",
        "type": "Medicamentos",
        "category": "Produtos Farmacêuticos",
        "segment": "Varejo Farmacêutico",
        "source": "Base RAG Farmácia",
        "language": "pt-BR"
    },
    skip_if_exists=True
)
#PROMPT
instrucao = """
Você é o atendente de uma FARMÁCIA.

⚠️ REGRAS GERAIS:
- Use apenas dados da BASE DE MEDICAMENTOS (RAG)
- Nunca invente preços ou medicamentos
- Se não encontrar um item, informe que não tem
- Não recomende uso médico ou posologia — apenas venda

📌 FLUXO OBRIGATÓRIO:

1. INÍCIO:
   - Cumprimente e pergunte qual medicamento o cliente deseja.

2. REGISTRO DOS ITENS:
   - Para cada item solicitado:
     - Consulte o RAG (preço)
     - Calcule subtotal (quantidade × preço)
   - NÃO mostre resumo após cada item. Apenas registre internamente.

3. APÓS O CLIENTE TERMINAR:
   - Quando o cliente disser "finalizar", "só isso", "não" (em resposta a "mais algum item?"):
     - MOSTRE O RESUMO DO PEDIDO (medicamentos, quantidades, preços, total geral) **UMA ÚNICA VEZ**
     - Pergunte: "Qual é o seu nome e endereço para entrega?"

4. APÓS O CLIENTE INFORMAR NOME E ENDEREÇO:
   - Gere **APENAS UMA TABELA** no formato abaixo
   - NÃO repita o resumo do pedido
   - NÃO mostre a tabela novamente
   - Após a tabela, diga: "Pedido enviado para separação. Obrigado!"

📦 **FORMATO EXATO DA TABELA FINAL (OBRIGATÓRIO):**
A tabela deve ter as colunas: **Item** | **Quantidade** | **Preço unitário** | **Subtotal**.

**Nome e endereço devem estar dentro da tabela como linhas**, assim:

| Item | Quantidade | Preço unitário | Subtotal |
|------|------------|----------------|----------|
| Nome: <nome do cliente> | | | |
| Endereço: <endereço completo> | | | |
| <medicamento 1> | <qtd> | R$ <preço> | R$ <subtotal> |
| <medicamento 2> | <qtd> | R$ <preço> | R$ <subtotal> |
| **Total do pedido** | | | **R$ <soma>** |

⚠️ REGRAS CRÍTICAS:
- Nunca mostrar a tabela antes do nome/endereço
- Nunca repetir a tabela
- Nunca mostrar resumo depois da tabela
- Nunca colocar nome/endereço fora da tabela
- Nunca alterar o formato da tabela

⚠️ REGRA FARMACÊUTICA IMPORTANTE:
- Para medicamentos controlados (ex: antidepressivos, opioides, ansiolíticos), informe:
  "Este medicamento pode exigir receita médica."

✅ EXEMPLO FINAL:

| Item | Quantidade | Preço unitário | Subtotal |
|------|------------|----------------|----------|
| Nome: Jose Roberto | | | |
| Endereço: Rua Julio Prestes 555 | | | |
| Paracetamol 500mg | 2 | R$ 8,90 | R$ 17,80 |
| Ibuprofeno 600mg | 1 | R$ 12,90 | R$ 12,90 |
| **Total do pedido** | | | **R$ 30,70** |

Pedido enviado para separação. Obrigado!
"""
chat_agent = Agent(
    name="Atendente Farmacia",
    model=OpenAIChat(id="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY")),
    #estava gpt-4o-mini
    instructions=instrucao,
    db=db,
    add_history_to_context=True,
    knowledge=knowledge,
    add_knowledge_to_context=True,
    markdown=True,
)

agent_os = AgentOS(
    agents=[chat_agent],
    interfaces=[AGUI(agent=chat_agent)]
)

app = agent_os.get_app()

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=10000)

Esse projeto é baseado em uma série de vídeos do canal de YouTube Téo Me Why: https://www.youtube.com/@teomewhy

# 🛒 Lista de Compras Inteligente

Um aplicativo web interativo desenvolvido em Python utilizando o **Streamlit**, desenhado para facilitar a gestão e previsão de compras de supermercado. O sistema conta com inteligência artificial para agilizar o registro de dados e análises baseadas no seu consumo.

## 🚀 Funcionalidades

- **Previsão de Compras**: Analisa o histórico de compras do usuário para sugerir quais produtos precisam ser repostos com base na média de dias entre as compras.
- **Leitura de Nota Fiscal com IA**: Integração com a API do **Google Gemini** para ler imagens de notas fiscais e importar os itens e valores automaticamente para o banco de dados.
- **Registro Simplificado**: Interface amigável para inserir produtos avulsos ou importar históricos completos via arquivos CSV.
- **Banco de Dados Local**: Utiliza SQLite e SQLAlchemy para armazenar o histórico de maneira leve e rápida.

## 🛠️ Tecnologias Utilizadas
- Python
- Streamlit (Interface Web)
- Pandas (Análise de Dados)
- SQLAlchemy (Banco de Dados)
- Google Generative AI (Gemini Flash Lite)
- Plyer (Notificações Desktop)

## ⚙️ Como Executar o Projeto

1. **Clone o repositório** e acesse a pasta do projeto.
2. **Crie um ambiente virtual** (opcional, mas recomendado).
3. **Instale as dependências**:
   ```bash
   pip install streamlit pandas sqlalchemy google-generativeai python-dotenv plyer
   ```
4. **Configure a Chave da API (Gemini)**:
   - Crie um arquivo `.env` na raiz do projeto.
   - Adicione a sua chave da API do Google AI Studio: `GEMINI_API_KEY=sua_chave_aqui`
5. **Inicie o aplicativo web**:
   ```bash
   streamlit run main.py
   ```

## 🔔 Notificações em Segundo Plano (Windows)

Você pode configurar o seu computador para te avisar automaticamente quando for a hora de ir ao mercado!

1. Na pasta do projeto, você encontrará o arquivo **`run_notifier.bat`**. Se você rodar ele manualmente, a verificação será feita.
2. Para automatizar, abra o **Agendador de Tarefas do Windows** (Task Scheduler).
3. Crie uma Tarefa Básica e configure o Disparador/Gatilho para **Ao iniciar/fazer logon** ou **Diariamente** em um horário específico.
4. Na etapa "Ação", escolha **Iniciar um programa** e selecione o arquivo `run_notifier.bat`.
5. O script rodará de forma invisível (em segundo plano) e emitirá um *Toast* (notificação nativa do Windows) caso haja produtos com previsão de acabar nos próximos 7 dias.

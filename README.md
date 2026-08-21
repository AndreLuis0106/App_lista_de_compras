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

import os
import sqlalchemy
import pandas as pd
from plyer import notification

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, 'compras.db')
    query_path = os.path.join(base_dir, 'query_inteligente.sql')
    
    # Se o banco de dados não existir, encerra silenciosamente
    if not os.path.exists(db_path):
        return

    try:
        engine = sqlalchemy.create_engine(f'sqlite:///{db_path}')
        with open(query_path, "r", encoding="utf-8") as query_file:
            query = query_file.read()
        
        df_stats = pd.read_sql(query, engine)
        
        if df_stats.empty:
            return

        # Número padrão de dias definido pelo usuário
        numero_dias_adiante = 7
        # Ensure columns are numeric to handle None values (converted to NaN)
        df_stats['avg_dias_entre_compras'] = pd.to_numeric(df_stats['avg_dias_entre_compras'], errors='coerce')
        df_stats['dias_desde_ultima_compra'] = pd.to_numeric(df_stats['dias_desde_ultima_compra'], errors='coerce')
        
        df_stats['comprar'] = df_stats['dias_desde_ultima_compra'] + numero_dias_adiante > df_stats['avg_dias_entre_compras']

        produtos_para_comprar = df_stats[df_stats['comprar']]['produto'].tolist()
        
        if produtos_para_comprar:
            mensagem = ", ".join(produtos_para_comprar)
            # Limite do windows para notificação
            if len(mensagem) > 200:
                mensagem = mensagem[:197] + "..."
                
            notification.notify(
                title='Faltam itens na despensa!',
                message=f'Você precisa comprar: {mensagem}',
                app_name='Lista Inteligente',
                timeout=10 
            )
            
    except Exception as e:
        # Erros (como tabela não criada ainda) serão silenciados no background
        pass

if __name__ == '__main__':
    main()

import pandas as pd
import numpy as np

def generate_monthly_dates(start_year=2023, end_year=2026):
    return pd.date_range(start=f'{start_year}-01-01', end=f'{end_year}-12-31', freq='MS')

# ==========================================
# 1. Qualificação Data
# ==========================================
def get_qualificacao_data():
    dates = generate_monthly_dates()
    n = len(dates)
    
    # Base trend going up slightly
    trend = np.linspace(1000, 1500, n)
    seasonality = np.sin(np.linspace(0, 8 * np.pi, n)) * 200
    
    inscricoes = np.maximum(500, (trend + seasonality + np.random.normal(0, 100, n)).astype(int))
    matriculados = (inscricoes * np.random.uniform(0.7, 0.9, n)).astype(int)
    certificados = (matriculados * np.random.uniform(0.6, 0.85, n)).astype(int)
    evasoes = matriculados - certificados
    
    df_serie = pd.DataFrame({
        'Data': dates,
        'Inscrições': inscricoes,
        'Matriculados': matriculados,
        'Certificados': certificados,
        'Evasões': evasoes
    })
    
    programas = ['Renova-DF', 'Qualifica-DF', 'Fábrica Social', 'Prospera', 'Jovem Candango']
    distribuicao_programa = pd.DataFrame({
        'Programa': programas,
        'Quantidade': [35000, 28000, 15000, 12000, 18000]
    })
    
    escolaridade = ['Ensino Fundamental Incompleto', 'Ensino Fundamental Completo', 'Ensino Médio Incompleto', 'Ensino Médio Completo', 'Ensino Superior']
    distribuicao_escolaridade = pd.DataFrame({
        'Escolaridade': escolaridade,
        'Quantidade': [5000, 12000, 18000, 45000, 8000]
    })
    
    return df_serie, distribuicao_programa, distribuicao_escolaridade

# ==========================================
# 2. Processo Emprego Data
# ==========================================
def get_emprego_data():
    dates = generate_monthly_dates()
    n = len(dates)
    
    vagas = np.maximum(800, (np.linspace(1200, 2200, n) + np.sin(np.linspace(0, 10 * np.pi, n)) * 300 + np.random.normal(0, 150, n)).astype(int))
    
    df_vagas_mensais = pd.DataFrame({
        'Data': dates,
        'Vagas Cadastradas': vagas
    })
    
    # Top 10 RA
    ras = ['Plano Piloto', 'Taguatinga', 'Ceilândia', 'Águas Claras', 'Samambaia', 
           'Gama', 'Sobradinho', 'Guará', 'Planaltina', 'Santa Maria']
    vagas_ra = [15000, 12500, 9800, 7500, 6200, 5800, 4900, 4100, 3800, 3200]
    df_ra = pd.DataFrame({'Região Administrativa': ras, 'Vagas': vagas_ra})
    
    # Top 10 CBO
    cbos = ['Assistente Administrativo', 'Vendedor de Comércio', 'Auxiliar de Limpeza', 
            'Atendente de Telemarketing', 'Motorista de Caminhão', 'Pedreiro', 
            'Operador de Caixa', 'Cozinheiro', 'Porteiro', 'Repositor de Mercadorias']
    vagas_cbo = [8500, 7200, 6100, 5800, 4900, 4500, 4200, 3800, 3500, 3100]
    df_cbo = pd.DataFrame({'CBO': cbos, 'Vagas': vagas_cbo})
    
    return df_vagas_mensais, df_ra, df_cbo

# ==========================================
# 3. Microcrédito Data
# ==========================================
def get_microcredito_data():
    dates = generate_monthly_dates()
    n = len(dates)
    
    solicitacoes = np.maximum(100, (np.linspace(200, 500, n) + np.random.normal(0, 50, n)).astype(int))
    aprovados = (solicitacoes * np.random.uniform(0.4, 0.6, n)).astype(int)
    pre_contratos = (solicitacoes * np.random.uniform(0.6, 0.8, n)).astype(int)
    nao_aprovados = solicitacoes - aprovados
    valor_aprovado = aprovados * np.random.uniform(5000, 15000, n)
    
    df_credito = pd.DataFrame({
        'Data': dates,
        'Solicitações': solicitacoes,
        'Aprovados': aprovados,
        'Pré-Contratos': pre_contratos,
        'Não Aprovados': nao_aprovados,
        'Valor Aprovado (R$)': valor_aprovado
    })
    
    return df_credito

# ==========================================
# 4. Benefícios do Trabalhador Data
# ==========================================
def get_beneficios_data():
    dates = generate_monthly_dates()
    n = len(dates)
    
    solicitacoes = np.maximum(200, (np.linspace(800, 1200, n) + np.random.normal(0, 100, n)).astype(int))
    deferidas = (solicitacoes * np.random.uniform(0.7, 0.85, n)).astype(int)
    homologadas = (deferidas * np.random.uniform(0.85, 0.95, n)).astype(int)
    entregues = (homologadas * np.random.uniform(0.9, 0.98, n)).astype(int)
    
    df_beneficios = pd.DataFrame({
        'Data': dates,
        'Solicitações': solicitacoes,
        'Deferidas': deferidas,
        'Homologadas': homologadas,
        'Entregues': entregues
    })
    
    return df_beneficios

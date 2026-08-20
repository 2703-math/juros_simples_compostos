import streamlit as st
import numpy as np
import plotly.graph_objects as go

# ============================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================
st.set_page_config(
    page_title="Matemática Financeira Visual",
    page_icon="💰",
    layout="wide"
)

# ============================================
# CSS PERSONALIZADO
# ============================================
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1a1a2e;
        text-align: center;
        margin-bottom: 0.3rem;
    }
    .subtitle {
        font-size: 1.05rem;
        color: #555;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .concept-card {
        background: #f8f9fa;
        border-radius: 12px;
        padding: 1.2rem;
        border-left: 4px solid;
        margin-bottom: 1rem;
    }
    .step-box {
        background: #fff8e1;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 4px solid #ffc107;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# FUNÇÕES DE PLOTAGEM (PLOTLY)
# ============================================
def plot_crescimento_barras(capital, taxa_perc, tempo, tipo="simples"):
    """Cria um gráfico de barras empilhadas mostrando Capital e Juros ao longo do tempo"""
    fig = go.Figure()
    
    i = taxa_perc / 100
    periodos = list(range(tempo + 1))
    
    capitais = [capital] * (tempo + 1)
    juros_acumulados = []
    
    for t in periodos:
        if tipo == "simples":
            j_t = capital * i * t
        else:
            m_t = capital * (1 + i)**t
            j_t = m_t - capital
        juros_acumulados.append(j_t)
        
    # Barra de Capital (Constante na visualização empilhada)
    fig.add_trace(go.Bar(
        x=periodos, y=capitais,
        name='Capital Inicial (C)',
        marker_color='#3498db',
        hovertemplate='Mês %{x}<br>Capital: R$ %{y:,.2f}<extra></extra>'
    ))
    
    # Barra de Juros (Crescente)
    fig.add_trace(go.Bar(
        x=periodos, y=juros_acumulados,
        name='Juros Acumulados (J)',
        marker_color='#f1c40f' if tipo == "simples" else '#2ecc71',
        hovertemplate='Mês %{x}<br>Juros: R$ %{y:,.2f}<extra></extra>'
    ))
    
    fig.update_layout(
        barmode='stack',
        xaxis_title="Tempo (Meses)",
        yaxis_title="Montante (R$)",
        plot_bgcolor='white',
        margin=dict(l=20, r=20, t=30, b=20),
        height=400,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#f0f0f0', tickmode='linear')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#f0f0f0')
    
    return fig

def plot_comparacao_linhas(capital, taxa_perc, tempo):
    """Cria um gráfico de linhas comparando o crescimento Simples vs Composto"""
    fig = go.Figure()
    
    i = taxa_perc / 100
    # Usamos np.linspace para ter uma curva suave, mostrando inclusive t < 1
    t_continuo = np.linspace(0, tempo, 100)
    
    m_simples = capital * (1 + i * t_continuo)
    m_composto = capital * (1 + i)**t_continuo
    
    # Linha Juros Simples
    fig.add_trace(go.Scatter(
        x=t_continuo, y=m_simples,
        mode='lines',
        name='Juros Simples (Linear)',
        line=dict(color='#f1c40f', width=3, dash='dash'),
        hovertemplate='Tempo: %{x:.1f}<br>Montante: R$ %{y:,.2f}<extra></extra>'
    ))
    
    # Linha Juros Compostos
    fig.add_trace(go.Scatter(
        x=t_continuo, y=m_composto,
        mode='lines',
        name='Juros Compostos (Exponencial)',
        line=dict(color='#2ecc71', width=3),
        hovertemplate='Tempo: %{x:.1f}<br>Montante: R$ %{y:,.2f}<extra></extra>'
    ))
    
    # Ponto de interseção no tempo t=1
    fig.add_trace(go.Scatter(
        x=[1], y=[capital * (1 + i)],
        mode='markers',
        name='Ponto de Interseção (t=1)',
        marker=dict(color='#e74c3c', size=10, symbol='circle-open', line=dict(width=2))
    ))
    
    fig.update_layout(
        xaxis_title="Tempo",
        yaxis_title="Montante (R$)",
        plot_bgcolor='white',
        margin=dict(l=20, r=20, t=30, b=20),
        height=450,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#f0f0f0')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#f0f0f0')
    
    return fig

# ============================================
# TÍTULO E MENU LATERAL
# ============================================
st.markdown('<div class="main-title">💰 Matemática Financeira Visual</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Entendendo a evolução do dinheiro no tempo de forma interativa</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Configurações")
    st.markdown("---")
    topico = st.radio(
        "📚 Escolha o cenário:",
        [
            "Juros Simples", 
            "Juros Compostos",
            "Comparação: Simples vs Compostos"
        ],
        index=0
    )
    st.markdown("---")
    
    st.subheader("Parâmetros do Empréstimo / Investimento")
    capital = st.number_input("Capital Inicial (R$)", min_value=100.0, max_value=100000.0, value=1000.0, step=100.0)
    taxa_perc = st.slider("Taxa de Juros ao mês (%)", 1.0, 20.0, 5.0, step=0.5)
    tempo = st.slider("Tempo (meses)", 1, 36, 12, step=1)
    
    i = taxa_perc / 100

# ============================================
# 1. JUROS SIMPLES
# ============================================
if topico == "Juros Simples":
    st.header("📈 Juros Simples")
    
    st.markdown("""
    <div class="concept-card" style="border-left-color: #f1c40f;">
        <b>Definição:</b> No regime de juros simples, a taxa de juros incide <b>apenas sobre o Capital Inicial</b>. 
        Isso significa que o valor dos juros cobrados (ou rendidos) é igual em todos os meses. O crescimento é <b>linear</b> (uma linha reta).
    </div>
    """, unsafe_allow_html=True)
    
    # Fórmulas
    st.markdown(r"$$ J = C \cdot i \cdot t \quad \text{e} \quad M = C + J $$")
    
    # Cálculos
    juros_total = capital * i * tempo
    montante = capital + juros_total
    
    col1, col2 = st.columns([3, 2])
    with col1:
        st.plotly_chart(plot_crescimento_barras(capital, taxa_perc, tempo, tipo="simples"), use_container_width=True)
    
    with col2:
        st.subheader("🧮 Passo a Passo")
        
        st.markdown(f"""
        <div style="font-size:1.1rem;line-height:2;">
        <b>1. Dados:</b><br>
        Capital (C) = R$ {capital:,.2f}<br>
        Taxa (i) = {taxa_perc}% = {i:.3f}<br>
        Tempo (t) = {tempo} meses
        <hr>
        <b>2. Rendimento Mensal Constante:</b><br>
        Juros de 1 mês = {capital:,.2f} &times; {i:.3f} = <b>R$ {(capital * i):,.2f}</b><br>
        <i>(Este valor se repete todos os meses!)</i>
        <hr>
        <b>3. Cálculo Total:</b><br>
        Juros Totais (J) = R$ {(capital * i):,.2f} &times; {tempo} = <b>R$ {juros_total:,.2f}</b><br>
        Montante Final (M) = {capital:,.2f} + {juros_total:,.2f} = <b style="color:#2c3e50;font-size:1.2rem;">R$ {montante:,.2f}</b>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# 2. JUROS COMPOSTOS
# ============================================
elif topico == "Juros Compostos":
    st.header("🚀 Juros Compostos")
    
    st.markdown("""
    <div class="concept-card" style="border-left-color: #2ecc71;">
        <b>Definição:</b> No regime de juros compostos (os famosos "juros sobre juros"), a taxa incide <b>sobre o montante do mês anterior</b>. 
        O crescimento é <b>exponencial</b>, o que faz com que o dinheiro se multiplique muito mais rápido ao longo do tempo.
    </div>
    """, unsafe_allow_html=True)
    
    # Fórmulas
    st.markdown(r"$$ M = C \cdot (1 + i)^t \quad \text{e} \quad J = M - C $$")
    
    # Cálculos
    montante = capital * (1 + i)**tempo
    juros_total = montante - capital
    
    col1, col2 = st.columns([3, 2])
    with col1:
        st.plotly_chart(plot_crescimento_barras(capital, taxa_perc, tempo, tipo="composto"), use_container_width=True)
    
    with col2:
        st.subheader("🧮 A Mágica dos Juros sobre Juros")
        
        j1 = capital * i
        m1 = capital + j1
        j2 = m1 * i
        m2 = m1 + j2
        
        st.markdown(f"""
        <div style="font-size:1.05rem;line-height:1.9;">
        <b>Mês 1:</b><br>
        Rende {taxa_perc}% sobre R$ {capital:,.2f} &rarr; Juros = R$ {j1:,.2f}<br>
        Novo saldo = R$ {m1:,.2f}
        <hr>
        <b>Mês 2:</b><br>
        Rende {taxa_perc}% sobre <b>R$ {m1:,.2f}</b> &rarr; Juros = R$ {j2:,.2f}<br>
        Novo saldo = R$ {m2:,.2f}<br>
        <span style="color:#777; font-size:0.9rem;"><i>Note que no Mês 2 o juros já foi maior (R$ {j2:,.2f} vs R$ {j1:,.2f})!</i></span>
        <hr>
        <b>... Após {tempo} meses:</b><br>
        Montante Final (M) = {capital:,.2f} &times; (1 + {i:.3f})<sup>{tempo}</sup><br>
        Montante Final = <b style="color:#27ae60;font-size:1.2rem;">R$ {montante:,.2f}</b><br>
        Juros Totais (J) = <b>R$ {juros_total:,.2f}</b>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# 3. COMPARAÇÃO
# ============================================
elif topico == "Comparação: Simples vs Compostos":
    st.header("⚖️ O Duelo: Simples vs Compostos")
    
    st.markdown("""
    <div class="concept-card" style="border-left-color: #e74c3c;">
        <b>Análise Visual:</b> A melhor forma de entender a diferença é sobrepondo os dois gráficos. 
        Observe que, a longo prazo, a curva dos juros compostos se distancia agressivamente da linha reta dos juros simples.
    </div>
    """, unsafe_allow_html=True)
    
    # Cálculos finais para a tabela
    m_simples = capital * (1 + i * tempo)
    m_composto = capital * (1 + i)**tempo
    diferenca = m_composto - m_simples
    
    col1, col2 = st.columns([3, 2])
    with col1:
        st.plotly_chart(plot_comparacao_linhas(capital, taxa_perc, tempo), use_container_width=True)
    
    with col2:
        st.subheader("📊 Resumo ao Final de " + str(tempo) + " Meses")
        
        st.markdown(f"""
        <div style="background:#f8f9fa; border-radius:10px; padding:1.2rem; border:1px solid #ddd;">
            <div style="margin-bottom:10px;">
                <span style="color:#f39c12; font-weight:bold; font-size:1.1rem;">■ Juros Simples:</span><br>
                <span style="font-size:1.4rem; font-weight:bold; color:#333;">R$ {m_simples:,.2f}</span>
            </div>
            <div style="margin-bottom:10px;">
                <span style="color:#2ecc71; font-weight:bold; font-size:1.1rem;">■ Juros Compostos:</span><br>
                <span style="font-size:1.4rem; font-weight:bold; color:#333;">R$ {m_composto:,.2f}</span>
            </div>
            <hr>
            <div>
                <span style="color:#e74c3c; font-weight:bold;">A diferença gerada pelo "juros sobre juros":</span><br>
                <span style="font-size:1.2rem; font-weight:bold; color:#e74c3c;">+ R$ {diferenca:,.2f}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="step-box">
            <b>💡 O Paradoxo do Tempo (t < 1)</b><br>
            Você sabia que em períodos fracionados (antes de completar 1 mês inteiro), o juros <b>simples</b> rende mais que o composto? Eles se igualam exatamente no mês 1 (ponto vermelho no gráfico), e a partir do mês 2, o composto domina para sempre!
        </div>
        """, unsafe_allow_html=True)

# Rodapé
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; font-size: 0.85rem; padding: 1rem;">
    💰 <b>Matemática Financeira Visual</b> — Ferramenta educacional para o ensino médio<br>
    Altere as configurações na barra lateral para interagir com o sistema.
</div>
""", unsafe_allow_html=True)
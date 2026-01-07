import streamlit as st
import sys
import os

# Adiciona o diretório raiz ao path para importar o core
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.inference import MotorInferencia

# Configuração da Página
st.set_page_config(page_title="Sistema Especialista de Livros", page_icon="📚")

st.title("📚 Recomendador de Leitura (SBC)")
st.markdown("Este sistema utiliza inferência lógica para sugerir sua próxima leitura.")

# --- 1. Coleta de Fatos (Input do Usuário) ---
st.sidebar.header("Perfil do Leitor")
genero = st.sidebar.selectbox("Qual gênero você prefere?", 
                              ["ficcao", "misterio", "filosofia", "romance"])
tempo = st.sidebar.selectbox("Quanto tempo você tem disponível?", 
                             ["curto", "medio", "longo"])
complexidade = st.sidebar.selectbox("Nível de complexidade desejado?", 
                                    ["baixa", "media", "alta"])

# Monta a Base de Fatos dinamicamente
fatos_usuario = {
    "genero": genero,
    "tempo": tempo,
    "complexidade": complexidade
}

# --- 2. Processo de Inferência ---
if st.button("Gerar Recomendação"):
    motor = MotorInferencia()
    resultados = motor.inferir(fatos_usuario)

    # --- 3. Exibição dos Resultados ---
    if resultados:
        melhor_opcao = resultados[0]
        st.success(f"Recomendação Principal: **{melhor_opcao['titulo']}**")
        st.info(f"Motivo: {melhor_opcao['motivo']}")
        st.write(f"Grau de Certeza: {melhor_opcao['confianca']:.1f}%")
        
        st.divider()
        st.write("Outras opções compatíveis:")
        for rec in resultados[1:]:
            st.text(f"- {rec['titulo']} ({rec['confianca']:.0f}% de compatibilidade)")
    else:
        st.warning("Nenhum livro na base de conhecimento corresponde exatamente aos seus fatos.")
import json
import os

class MotorInferencia:
    def __init__(self):
        # Carrega a base de conhecimento
        caminho_arquivo = os.path.join("data", "knowledge.json")
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            self.knowledge_base = json.load(f)

    def inferir(self, fatos_usuario):
        """
        Aplica as regras da base de conhecimento sobre os fatos do usuário.
        Retorna uma lista de recomendações ordenadas por relevância.
        """
        recomendacoes = []

        for livro in self.knowledge_base:
            pontos = 0
            total_regras = len(livro['regras'])
            
            # Verifica cada regra do livro contra o fato do usuário
            # Se o usuário não especificou (None), não penaliza
            match_details = []
            
            for criterio, valor_regra in livro['regras'].items():
                valor_usuario = fatos_usuario.get(criterio)
                
                if valor_usuario == valor_regra:
                    pontos += 1
                    match_details.append(criterio)
            
            # Calcula a confiança da inferência (em %)
            confianca = (pontos / total_regras) * 100
            
            # Só recomenda se tiver pelo menos alguma compatibilidade
            if confianca > 0:
                recomendacoes.append({
                    "titulo": livro['titulo'],
                    "confianca": confianca,
                    "motivo": livro['explicacao'],
                    "matchs": match_details
                })

        # Ordena por maior confiança
        recomendacoes.sort(key=lambda x: x['confianca'], reverse=True)
        return recomendacoes
# -*- coding: utf-8 -*-
"""
Calcula o embedding de cada indicador do glossario e grava na coluna
glossario.indicador.embedding. E o indice do RAG (etapa 3 em diante).

    python -m liga.indexar

Idempotente: so recalcula os que estao sem embedding (ou todos, com --tudo).
O texto embutido e "nome: definicao", para a busca casar com a pergunta.
"""
import sys

from liga.banco import conexao, V, R, F
from liga.llm import embutir


def main():
    tudo = "--tudo" in sys.argv
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("SELECT id, nome, definicao FROM glossario.indicador "
                    + ("" if tudo else "WHERE embedding IS NULL") + " ORDER BY id")
        linhas = cur.fetchall()
        if not linhas:
            print("  nada a indexar.")
            return 0
        # o nome entra com peso (repetido): a busca casa melhor com a pergunta
        textos = ["%s. %s. %s" % (nome, nome, definicao) for _, nome, definicao in linhas]
        vetores = embutir(textos)
        if len(vetores) != len(linhas) or not vetores[0]:
            print("%s❌ a IA local nao devolveu os embeddings esperados.%s" % (R, F))
            return 1
        for (ident, _, _), vetor in zip(linhas, vetores):
            cur.execute("UPDATE glossario.indicador SET embedding = %s WHERE id = %s",
                        (vetor, ident))
        print("%s✅ %d indicador(es) indexado(s).%s" % (V, len(linhas), F))
        return 0
    finally:
        con.close()


if __name__ == "__main__":
    raise SystemExit(main())

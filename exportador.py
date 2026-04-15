"""
Módulo de exportação de orçamento para CSV.
"""

import csv
import os
from datetime import datetime


class ExportadorOrcamento:
    """Responsável por exportar o orçamento para arquivo CSV."""

    @staticmethod
    def exportar_csv(orcamento: dict, nome_arquivo: str = None) -> str:
        """
        Gera um arquivo CSV com as 12 parcelas mensais do orçamento.
        Retorna o caminho do arquivo gerado.
        """
        if nome_arquivo is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nome_arquivo = f"orcamento_rm_{timestamp}.csv"

        aluguel = orcamento["aluguel_mensal"]
        parcelas = orcamento["parcelas_contrato"]
        valor_parcela = orcamento["valor_parcela_contrato"]

        with open(nome_arquivo, mode="w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["Mês", "Aluguel (R$)", "Parcela Contrato (R$)", "Total (R$)"])

            for mes in range(1, 13):
                parcela_mes = valor_parcela if mes <= parcelas else 0.00
                total = aluguel + parcela_mes
                writer.writerow([
                    f"Mês {mes:02d}",
                    f"{aluguel:.2f}".replace(".", ","),
                    f"{parcela_mes:.2f}".replace(".", ","),
                    f"{total:.2f}".replace(".", ","),
                ])

        return nome_arquivo


class Relatorio:
    """Exibe o resumo do orçamento no terminal."""

    @staticmethod
    def exibir(orcamento: dict):
        print("\n" + "=" * 50)
        print("   IMOBILIÁRIA R.M - ORÇAMENTO DE ALUGUEL")
        print("=" * 50)
        print(f"  Tipo de imóvel : {orcamento['tipo']}")
        print("-" * 50)
        print("  DETALHAMENTO:")
        for item in orcamento["itens"]:
            sinal = "+" if item["valor"] >= 0 else ""
            print(f"  {item['descricao']:<35} R$ {sinal}{item['valor']:.2f}")
        print("-" * 50)
        print(f"  ALUGUEL MENSAL              R$ {orcamento['aluguel_mensal']:.2f}")
        print(f"  Contrato ({orcamento['parcelas_contrato']}x)          "
              f"R$ {orcamento['valor_parcela_contrato']:.2f}/mês")
        print("-" * 50)
        print(f"  TOTAL 1º MÊS                R$ {orcamento['total_primeiro_mes']:.2f}")
        print("=" * 50)
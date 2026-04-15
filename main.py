"""
Imobiliária R.M - Sistema de Orçamento de Aluguel
Arquivo principal - interface via terminal
"""

from imovel import Apartamento, Casa, Estudio, Imovel
from exportador import ExportadorOrcamento, Relatorio


def solicitar_quartos() -> int:
    while True:
        print("\n  Número de quartos:")
        print("  [1] 1 Quarto")
        print("  [2] 2 Quartos")
        op = input("  Opção: ").strip()
        if op in ("1", "2"):
            return int(op)
        print("  Opção inválida. Digite 1 ou 2.")


def solicitar_sim_nao(pergunta: str) -> bool:
    while True:
        resp = input(f"  {pergunta} (s/n): ").strip().lower()
        if resp in ("s", "sim"):
            return True
        if resp in ("n", "nao", "não"):
            return False
        print("  Digite 's' para sim ou 'n' para não.")


def solicitar_parcelas() -> int:
    while True:
        print("\n  Parcelamento do contrato (R$ 2.000,00):")
        for i in range(1, 6):
            print(f"  [{i}] {i}x de R$ {2000/i:.2f}")
        op = input("  Opção: ").strip()
        if op in ("1", "2", "3", "4", "5"):
            return int(op)
        print("  Opção inválida.")


def criar_imovel() -> tuple:
    print("\n" + "=" * 50)
    print("   IMOBILIÁRIA R.M - GERADOR DE ORÇAMENTO")
    print("=" * 50)
    print("\n  Tipo de imóvel:")
    print("  [1] Apartamento  (R$ 700,00/quarto)")
    print("  [2] Casa         (R$ 900,00/quarto)")
    print("  [3] Estúdio      (R$ 1.200,00 fixo)")

    while True:
        op = input("\n  Opção: ").strip()
        if op == "1":
            quartos = solicitar_quartos()
            garagem = solicitar_sim_nao("Deseja vaga de garagem? (+R$ 300,00)")
            criancas = solicitar_sim_nao("Possui crianças?")
            return Apartamento(quartos=quartos, garagem=garagem, tem_criancas=criancas), "Apartamento"
        elif op == "2":
            quartos = solicitar_quartos()
            garagem = solicitar_sim_nao("Deseja vaga de garagem? (+R$ 300,00)")
            return Casa(quartos=quartos, garagem=garagem), "Casa"
        elif op == "3":
            vagas = 0
            if solicitar_sim_nao("Deseja vagas de estacionamento? (2 vagas por R$ 250,00)"):
                while True:
                    try:
                        extras = int(input("  Vagas adicionais além das 2 base (0 se não quiser): "))
                        if extras >= 0:
                            vagas = 2 + extras
                            break
                        print("  Valor deve ser 0 ou mais.")
                    except ValueError:
                        print("  Digite um número inteiro.")
            return Estudio(vagas_estacionamento=vagas), "Estúdio"
        else:
            print("  Opção inválida. Digite 1, 2 ou 3.")


def main():
    imovel, _ = criar_imovel()
    parcelas = solicitar_parcelas()
    orcamento = imovel.gerar_orcamento(parcelas)

    Relatorio.exibir(orcamento)

    if solicitar_sim_nao("\n  Deseja exportar o orçamento para CSV?"):
        arquivo = ExportadorOrcamento.exportar_csv(orcamento)
        print(f"\n  Arquivo gerado: {arquivo}")

    print("\n  Obrigado por usar a Imobiliária R.M!\n")


if __name__ == "__main__":
    main()
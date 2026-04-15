# imobiliaria-rm-python

Sistema de automação de orçamentos desenvolvido para a disciplina de prática de programação - UniFECAF.

## 🏠 Sistema de Orçamento Imobiliária R.M

Este projeto é uma aplicação desenvolvida em **Python** para automatizar a geração de orçamentos de aluguel para a **Imobiliária R.M**. [cite_start]O sistema permite calcular valores para apartamentos, casas e estúdios com base em regras de negócio específicas e exportar o resultado para um arquivo CSV[cite: 12, 30].

---

### 🚀 Funcionalidades

* **Cálculo Dinâmico:** Processa valores base e acréscimos por número de quartos e vagas de garagem[cite: 24, 25, 26].
* **Regras Específicas:** Aplica desconto de 5% para apartamentos sem crianças e lógica progressiva para vagas em estúdios[cite: 27, 28].
* **Gestão de Contrato:** Calcula o parcelamento do contrato imobiliário (R$ 2.000,00) em até 5 vezes[cite: 20, 29].
* **Exportação CSV:** Gera um relatório com a projeção das 12 parcelas mensais[cite: 30].

---

### 📂 Estrutura do Projeto

O código foi desenvolvido utilizando **Programação Orientada a Objetos (POO)** e está dividido nos seguintes módulos:

* **imovel.py**: Contém a classe base `Imovel` e as subclasses `Apartamento`, `Casa` e `Estudio` que utilizam herança e polimorfismo para os cálculos.
* **exportador.py**: Responsável pela geração do arquivo CSV e exibição do relatório formatado no terminal.
* **main.py**: Ponto de entrada da aplicação que gerencia a interface com o usuário e o fluxo de dados.

---

### 🛠️ Como Executar

* Certifique-se de ter o **Python 3** instalado em sua máquina.
* Clone este repositório ou baixe os arquivos fonte.
* No terminal, navegue até a pasta do projeto e execute:

```bash
python main.py

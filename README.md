<div align="center">
  <img width="1024" alt="Engenharia de Privacidade — StPresidio" src="data/image.png" />
</div>

<br>

-----

<div align="center">
  <strong>Uma apresentação interativa em Streamlit sobre Engenharia de Privacidade, LGPD, Microsoft Presidio e Dados Sintéticos.</strong>
</div>

<br>

<div align="center">
  <img src="https://img.shields.io/github/license/OfAndreS/StPresidio?style=for-the-badge" alt="Licença">
  <img src="https://img.shields.io/github/stars/OfAndreS/StPresidio?style=for-the-badge" alt="Stars">
  <img src="https://img.shields.io/github/forks/OfAndreS/StPresidio?style=for-the-badge" alt="Forks">
  <img src="https://img.shields.io/github/last-commit/OfAndreS/StPresidio?style=for-the-badge" alt="Último Commit">
</div>

<br>

<p align="center">
  <a href="#estrutura-do-projeto">Estrutura do Projeto</a> •
  <a href="#tecnologias">Tecnologias</a> •
  <a href="#como-executar">Como Executar</a>
</p>

-----

<br>

|**Sobre o Projeto**|
|-|
|O **StPresidio** é uma apresentação editorial interativa construída em Python com **Streamlit** e **stnotes**, dedicada à **Engenharia de Privacidade** e à atuação prática de equipes de TI na conformidade com a **Lei Geral de Proteção de Dados (LGPD — Lei nº 13.709/2018)**. O projeto combina fundamentação legal, panorama de ferramentas de mercado, demonstrações práticas unificadas com o **Microsoft Presidio** (texto, tabelas CSV, imagens médicas com OCR e benchmark interativo de modelos NER), **Dados Sintéticos** (`Faker` e `SDV`) e **4 cenários completos de arquitetura** ilustrados com diagramas SVG animados.|

<br>

-----

<br>

| **Funcionalidades** |
|---|
| <p align="justify"> Base Legal da LGPD para TI: <br> <br> - Contextualiza os artigos da LGPD diretamente ligados à engenharia de dados e software — registro das operações de tratamento (Art. 37), anonimização, pseudonimização e princípio da necessidade (Arts. 12, 13 § 4º e 6º, III). </p> |
| <p align="justify"> Descoberta e Classificação de Dados (Data Discovery): <br> <br> - Ilustra o cenário caótico de dados espalhados entre Drive, banco de dados e e-mail, apresenta um comparativo de ferramentas de mercado (Microsoft Presidio, OpenMetadata, Google Cloud SDP, Microsoft Purview e BigID) e sintetiza o objetivo com uma animação progressiva de classificação. </p> |
| <p align="justify"> Anonimização e Pseudonimização: <br> <br> - Demonstra visualmente as quatro principais técnicas de proteção sobre o mesmo registro: Censura Direta, Mascaramento Parcial, Criptografia Irreversível (Hash) e Pseudonimização. </p> |
| <p align="justify"> Microsoft Presidio na Prática: <br> <br> - Apresenta o fluxo de detecção, as categorias nativas de PII, os principais componentes (`AnalyzerEngine`, `PatternRecognizer` e `AnonymizerEngine`), exemplos por formato de dado (e-mail em PT-BR com regex de CPF/Cartão, varredura em CSV e ocultação em exame de Raio-X via OCR) e um benchmark interativo de modelos NER em Altair. </p> |
| <p align="justify"> Dados Sintéticos: <br> <br> - Aborda o dilema de ambientes de desenvolvimento e testes, mescla conceitos com mini-tutoriais em Python baseados em regras (`Faker`) e em estatística/IA (`SDV`), inclui um comparativo interativo (`compare_toggle`) e traz o panorama de ferramentas (`Neosync`, `Mostly AI / Gretel.ai`). </p> |
| <p align="justify"> Cenários Completos de Arquitetura: <br> <br> - Consolida todas as abordagens em quatro fluxos animados em SVG (Atendimento e IA/LLMs, Compartilhamento com Consultorias e Parceiros, Analytics/BI/Pesquisa e Observabilidade/Logs/Sentry/Jira) seguidos de um guia prático de decisão. </p> |
| <p align="justify"> Notebook de Experimentos: <br> <br> - Disponibiliza o notebook `src/notebook.ipynb` com execuções reais do Microsoft Presidio e dos reconhecedores customizados usados na apresentação. </p> |

<br>

-----

<br>

## **Estrutura do Projeto**

<br>

```bash
StPresidio/
├── .streamlit/
│   └── config.toml                          # Configuração do tema claro e paleta visual do Streamlit.
├── .vscode/
│   └── settings.json                        # Configuração do gerenciador de ambiente Python (Conda).
├── data/
│   ├── BigID.png                            # Captura de tela da plataforma BigID.
│   ├── Data Discovery And Anonymization.pdf # Material de referência em PDF.
│   ├── GoogleSDP.png                        # Captura de tela do Google Cloud SDP.
│   ├── OpenMetadata.png                     # Captura de tela da plataforma OpenMetadata.
│   ├── Purview.png                          # Captura de tela do Microsoft Purview.
│   ├── chaotic_data_sources.svg             # Diagrama animado de fontes de dados espalhadas.
│   ├── data_discovery_classification.svg    # Diagrama animado de classificação progressiva LGPD.
│   ├── detection_flow.gif                   # Animação do fluxo de detecção do Microsoft Presidio.
│   ├── image.png                            # Banner principal do projeto utilizado no README.
│   ├── inkey.svg                            # Ilustração de abertura do Microsoft Presidio.
│   ├── pulmao1.png                          # Exame de Raio-X original com dados expostos.
│   ├── pulmao2.png                          # Exame de Raio-X com verificação/anotação PII.
│   ├── pulmao3.png                          # Exame de Raio-X com ocultação visual aplicada.
│   ├── scenario_analytics_research.svg      # Fluxo animado: Analytics, BI e Pesquisa (Presidio + SDV).
│   ├── scenario_llm_privacy.svg             # Fluxo animado: Atendimento e Uso Seguro de IA (LLMs).
│   ├── scenario_observability_logs.svg      # Fluxo animado: Observabilidade e Logs (Sentry / Jira).
│   └── scenario_partner_sharing.svg         # Fluxo animado: Compartilhamento com Consultorias e Parceiros.
├── src/
│   ├── app.py                               # Aplicação principal da apresentação em Streamlit + stnotes.
│   └── notebook.ipynb                       # Notebook Jupyter com testes práticos do Microsoft Presidio.
├── README.md                                # Documentação do projeto.
└── requirements.txt                         # Dependências do projeto.
```

<br>

## **Tecnologias**

<br>

| Ferramenta | Descrição |
|-----------|----------------------------------------------------------------|
| **Python** | Linguagem principal utilizada para construir a apresentação, os gráficos e os exemplos práticos. |
| **Streamlit** | Framework web utilizado para renderizar a apresentação interativa e os componentes dinâmicos. |
| **stnotes (PyStSlides)** | Biblioteca de slides editoriais sobre Streamlit responsável pelo layout, destaques de texto, tabelas e blocos de código. |
| **Altair & Pandas** | Bibliotecas utilizadas para estruturar os dados e gerar o gráfico interativo de benchmark dos modelos NER. |
| **Microsoft Presidio** | SDK open-source de detecção e anonimização de PII abordado em profundidade na apresentação e no notebook. |
| **Faker & SDV** | Bibliotecas Python apresentadas nos mini-tutoriais de geração de dados sintéticos baseados em regras e estatística. |

<br>

## **Como Executar**

<br>

Para ter uma cópia local deste projeto e executar a apresentação, siga os passos abaixo.

<details>
  <summary><strong>Pré-requisitos</strong></summary>

  - Você vai precisar do **Python 3.10+** (ou Conda) instalado na sua máquina.
  - Você vai precisar do **Git** instalado na sua máquina para clonar o repositório.
  - É recomendável utilizar um ambiente virtual (`venv` ou `conda`) para isolar as dependências.

</details>

<details>
  <summary><strong>Rodando a Aplicação</strong></summary>

<br>

1 ) **Clone o repositório:**

```bash
git clone https://github.com/OfAndreS/StPresidio.git
```

2 ) **Navegue até o diretório do projeto:**

```bash
cd StPresidio
```

3 ) **Instale as dependências:**

```bash
pip install -r requirements.txt
pip install streamlit pandas altair
```

4 ) **Execute a apresentação com o Streamlit:**

```bash
streamlit run src/app.py
```

</details>

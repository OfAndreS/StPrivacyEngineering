"""Apresentação sobre Engenharia de Privacidade e conformidade com a LGPD construída com stnotes."""

from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from stnotes import (
    HighlightLevel,
    HighlightSpan,
    Presentation,
    PresentationTheme,
    get_editorial_assets_dir,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _highlight_terms(
    text: str,
    terms: tuple[tuple[str, str], ...],
    style: HighlightLevel | tuple[float, ...],
    *,
    high_threshold: float = 0.75,
) -> list[HighlightSpan]:
    """Localiza trechos em ordem no texto e constrói os `HighlightSpan` correspondentes."""
    spans: list[HighlightSpan] = []
    cursor = 0
    for idx, (term, label) in enumerate(terms):
        start = text.index(term, cursor)
        end = start + len(term)
        cursor = end
        if isinstance(style, HighlightLevel):
            spans.append(HighlightSpan(start, end, label, level=style))
        else:
            spans.append(
                HighlightSpan.from_score(
                    start,
                    end,
                    label,
                    style[idx],
                    high_threshold=high_threshold,
                )
            )
    return spans


# Configuração do tema visual da apresentação
custom_theme = PresentationTheme(
    divider_color="#000000",
)

# Inicialização da apresentação e definição das seções de slides
with Presentation(
    title="Engenharia de Privacidade",
    assets_dir=get_editorial_assets_dir(),
    auto_number=False,
    brand_label="Engenharia de Privacidade",
    show_toc=True,
    theme=custom_theme,
) as deck:
    # =========================================================================
    # Capa da apresentação
    # =========================================================================
    deck.divider()

    deck.split_slide(
        "Engenharia de Privacidade",
        "Descoberta, anonimização e dados sintéticos no ciclo de vida de sistemas de TI",
        media="classification_network.png",
        media_position="right",
        media_vertical_align="center",
        kicker="Engenharia de Privacidade",
    )

    deck.divider()

    # =========================================================================
    # Seção 01: Base Legal — LGPD e Mapa da Apresentação
    # =========================================================================
    deck.kicker("LGPD & Escopo")

    deck.topic("01 ) Onde a LGPD Impacta a TI")

    deck.split_slide(
        "(Art. 37)",
        (
            "DESCOBERTA E CLASSIFICAÇÃO DE DADOS: O controlador e o operador devem manter registro das operações de tratamento de dados pessoais. Para a equipe de TI, isso exige identificar onde os dados pessoais e sensíveis estão armazenados e como trafegam."
        ),
        media="observability_traces_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )
    deck.split_slide(
        "(Art. 12, Art. 13 § 4º e Art. 6º, III)",
        (
            "ANONIMIZAÇÃO, PSEUDONIMIZAÇÃO E DADOS SINTÉTICOS: Dados efetivamente anonimizados deixam de ser dados pessoais (Art. 12), enquanto dados pseudonimizados ainda exigem proteção da informação adicional de associação (Art. 13, § 4º). Em conjunto com o princípio da necessidade (Art. 6º, III), busca-se reduzir a exposição ao mínimo necessário em análises, integrações e testes."
        ),
        media="remediation_automation_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.divider()

    # =========================================================================
    # Seção 02: Descoberta e Classificação de Dados (Data Discovery)
    # =========================================================================
    deck.split_slide(
        "Descoberta e Classificação de Dados",
        "Não é possível proteger ou governar dados cuja localização e natureza são desconhecidas.",
        media="discovery_cover.png",
        media_position="left",
        media_vertical_align="center",
        kicker="Data Discovery",
    )

    deck.divider()

    deck.kicker("Data Discovery")

    deck.topic("02 ) O Cenário dos Dados Corporativos")
    deck.paragraph(
        "No dia a dia de uma organização, informações pessoais raramente permanecem "
        "concentradas em um único sistema controlado. Planilhas compartilhadas, anexos "
        "de e-mail, bancos de dados legados e diretórios em nuvem acumulam cópias "
        "desestruturadas que dificultam a governança e o atendimento à LGPD."
    )

    deck.split_slide(
        "Visibilidade Antes da Proteção",
        (
            "Como os registros de uma empresa raramente ficam em uma única base, a equipe de TI precisa de ferramentas para localizar e rotular automaticamente onde os dados pessoais estão."
        ),
        media="alert_incident_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.image(DATA_DIR / "chaotic_data_sources.svg", border="black")

    deck.topic("2.1 ) Principais Ferramentas")

    deck.split_slide(
        "Microsoft Presidio",
        (
            "É um SDK open-source (MIT) que detecta e anonimiza PII em textos e imagens via NLP e OCR. Ele se destaca por ser gratuito, rodar localmente sem expor dados a terceiros e aceitar regras customizadas para documentos brasileiros, sendo ideal para mascarar logs em tempo real e limpar bases de homologação. Por outro lado, exige desenvolvimento próprio de conectores para bancos de dados e ajustes nos modelos nativos em inglês."
        ),
        media=DATA_DIR / "inkey.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.split_slide(
        "OpenMetadata",
        (
            "É uma plataforma open-source (Apache 2.0) de catálogo e observabilidade que mapeia a linhagem e classifica colunas sensíveis com inteligência artificial. Seus pontos fortes incluem mais de 80 conectores nativos e zero custo de licença, tornando-o excelente para o inventário contínuo de bancos de dados e data lakes na LGPD. Contudo, demanda infraestrutura dedicada de DevOps e não cobre arquivos soltos em rede ou e-mails."
        ),
        media="database_cluster_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.image(DATA_DIR / "OpenMetadata.png", border="black")

    deck.split_slide(
        "Google Cloud SDP",
        (
            "É um serviço gerenciado corporativo (pay-as-you-go) que classifica e mascara dados sensíveis no GCP e em sistemas externos via API. Ele brilha pela alta precisão, escala automática e detectores nativos para CPF e CNPJ, sendo perfeito para varrer buckets de armazenamento ou validar dados sem manter servidores. Sua principal desvantagem é o custo variável por volume escaneado e o risco de dependência do fornecedor."
        ),
        media="cloud_nodes_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.image(DATA_DIR / "GoogleSDP.png", border="black")

    deck.split_slide(
        "Microsoft Purview",
        (
            "É uma plataforma corporativa SaaS de governança e conformidade que classifica e protege dados em nuvem, servidores locais e aplicativos de escritório. Seu grande diferencial é a integração profunda com o Microsoft 365 e o bloqueio ativo de vazamentos, sendo ideal para achar planilhas e e-mails com CPF em ambientes corporativos Microsoft. Em contrapartida, apresenta licenciamento caro, implantação complexa e custos extras para fontes externas."
        ),
        media="access_governance_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.image(DATA_DIR / "Purview.png", border="black")

    deck.split_slide(
        "BigID",
        (
            "É uma plataforma corporativa Enterprise que usa aprendizado de máquina para descobrir e correlacionar dados pessoais em ambientes híbridos e multi-nuvem. Ele se destaca por conectar-se a sistemas legados e agrupar todos os dados de um mesmo titular, sendo a escolha ideal para grandes empresas automatizarem direitos dos titulares (DSAR) e auditorias complexas. Entretanto, possui custo proibitivo para empresas menores e uma curva de aprendizado acentuada."
        ),
        media="classification_nodes_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.image(DATA_DIR / "BigID.png", border="black")

    deck.topic("2.2 ) O Objetivo da Descoberta")
    deck.split_slide(
        "Mapeamento Contínuo de Bases",
        (
            "O objetivo final da descoberta é analisar continuamente todas as bases "
            "da empresa — estruturadas ou não — para gerar um panorama claro de "
            "quais ambientes estão livres de exposição e quais exigem atenção sob a LGPD."
        ),
        media="discovery_analytics_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )
    deck.image(DATA_DIR / "data_discovery_classification.svg", border="black")

    deck.divider()

    # =========================================================================
    # Seção 03: Anonimização e Pseudonimização — Conceitos e técnicas (PII)
    # =========================================================================
    deck.split_slide(
        "Anonimização e Pseudonimização",
        "Reduzir o risco de exposição mantendo a utilidade operacional e analítica das informações.",
        media="remediation_analytics.png",
        media_position="right",
        media_vertical_align="center",
        kicker="Data Anonymization",
    )

    deck.divider()

    deck.kicker("Data Anonymization")

    deck.topic("03 ) Data Anonymization")
    deck.paragraph(
        "Após identificar os dados sensíveis, a anonimização transforma os "
        "trechos confidenciais para proteger a identidade dos titulares sem "
        "inviabilizar o uso operacional ou analítico do texto. Considere a "
        "frase original abaixo como exemplo de partida:"
    )
    frase_original = (
        "A paciente Maria da Silva pagou a consulta com o cartão final 1234."
    )
    deck.highlighted_text(
        frase_original,
        spans=_highlight_terms(
            frase_original,
            (("Maria da Silva", "PESSOA"), ("1234", "CARTÃO")),
            HighlightLevel.HIGH,
        ),
    )

    deck.topic("3.1 ) Técnicas de Anonimização")

    # 3.1.1 Censura Direta
    deck.split_slide(
        "Censura Direta",
        (
            "A ferramenta substitui a palavra sensível pelo nome da categoria "
            "correspondente. O nome do cliente desaparece e o espaço recebe apenas "
            "a etiqueta da entidade, bloqueando totalmente a leitura do dado."
        ),
        media="remediation_automation_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )
    texto_censura = "Texto tratado: A paciente [PESSOA] pagou a consulta com o cartão final [NUMERO]."
    deck.highlighted_text(
        texto_censura,
        spans=_highlight_terms(
            texto_censura,
            (("[PESSOA]", "CENSURA"), ("[NUMERO]", "CENSURA")),
            HighlightLevel.LOW,
        ),
    )

    # 3.1.2 Mascaramento Parcial
    deck.split_slide(
        "Mascaramento Parcial",
        (
            "O sistema oculta apenas parte da informação com caracteres especiais, "
            "preservando as primeiras letras ou dígitos e trocando o restante por "
            "asteriscos para permitir conferência sem expor o dado completo."
        ),
        media="coverage_workspace_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )
    texto_mascara = "Texto tratado: A paciente M**** da S**** pagou a consulta com o cartão final 1***."
    deck.highlighted_text(
        texto_mascara,
        spans=_highlight_terms(
            texto_mascara,
            (("M**** da S****", "MÁSCARA"), ("1***", "MÁSCARA")),
            HighlightLevel.LOW,
        ),
    )

    # 3.1.3 Criptografia Irreversível
    deck.split_slide(
        "Criptografia Irreversível",
        (
            "O programa aplica uma função matemática de hash para transformar dados "
            "legíveis em códigos irreversíveis. Como entradas iguais geram o mesmo "
            "código, é possível cruzar tabelas sem revelar a identidade real."
        ),
        media="lock_verification_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )
    texto_hash = (
        "Texto tratado: A paciente 8f2a1b pagou a consulta com o cartão final a7b9c1."
    )
    deck.highlighted_text(
        texto_hash,
        spans=_highlight_terms(
            texto_hash,
            (("8f2a1b", "HASH"), ("a7b9c1", "HASH")),
            HighlightLevel.LOW,
        ),
    )

    # 3.1.4 Pseudonimização
    deck.split_slide(
        "Pseudonimização",
        (
            "A informação verdadeira é substituída por um dado fictício gerado "
            "aleatoriamente no mesmo formato. O texto mantém leitura natural para "
            "testes e análises enquanto preserva integralmente a privacidade."
        ),
        media="ab_testing_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )
    texto_pseudonimo = "Texto tratado: A paciente Carla Mendes pagou a consulta com o cartão final 9876."
    deck.highlighted_text(
        texto_pseudonimo,
        spans=_highlight_terms(
            texto_pseudonimo,
            (("Carla Mendes", "PSEUDÔNIMO"), ("9876", "PSEUDÔNIMO")),
            HighlightLevel.HIGH,
        ),
    )

    deck.divider()

    # =========================================================================
    # Seção 04: Microsoft Presidio na Prática — Discovery + Anonimização
    # =========================================================================
    deck.split_slide(
        "Microsoft Presidio na Prática",
        "Unindo detecção de dados pessoais (Data Discovery) e proteção (Anonimização) em um fluxo único.",
        media=DATA_DIR / "inkey.svg",
        media_position="left",
        media_vertical_align="center",
        kicker="Microsoft Presidio",
    )

    deck.divider()

    deck.kicker("Microsoft Presidio")

    # 4.0 Funcionamento
    deck.topic("04 ) Funcionamento")

    # Diagrama de fluxo entre Analyzer e Anonymizer
    deck.image(DATA_DIR / "detection_flow.gif")

    # 4.1 Tipos de Dados Suportados (Rotulagem)
    deck.topic("4.1 ) Tipos de Dados Suportados")
    deck.paragraph(
        "Antes de escrever regras customizadas, o motor de análise do Microsoft "
        "Presidio já traz um conjunto nativo de entidades para classificar "
        "automaticamente dados pessoais, financeiros, técnicos e documentos."
    )

    # 4.1.1 Identidade e Contato
    deck.split_slide(
        "Identidade e Contato",
        (
            "Dados pessoais que identificam e permitem localizar ou entrar "
            "em contato direto com um indivíduo."
        ),
        media="access_desk.png",
        media_position="left",
        media_vertical_align="center",
    )
    deck.styled_table(
        {
            "Categoria": [
                "PERSON",
                "EMAIL_ADDRESS",
                "PHONE_NUMBER",
                "LOCATION",
                "NRP",
                "DATE_TIME",
            ],
            "Descrição": [
                "Nome completo de uma pessoa.",
                "Endereço de correio eletrônico.",
                "Número de telefone com suporte ajustável para vários países.",
                "Nomes de locais políticos ou geográficos como cidades e países.",
                "Nacionalidade ou afiliação religiosa e política de uma pessoa.",
                "Datas e tempos absolutos ou relativos (como data de nascimento).",
            ],
        }
    )

    # 4.1.2 Dados Financeiros
    deck.split_slide(
        "Dados Financeiros",
        (
            "Informações relacionadas a contas, transações, pagamentos, "
            "rendimentos e à situação econômica ou fiscal de uma pessoa."
        ),
        media="classification_nodes_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )
    deck.styled_table(
        {
            "Categoria": ["CREDIT_CARD", "CRYPTO", "IBAN_CODE"],
            "Descrição": [
                "Número de cartão de crédito de 12 a 19 dígitos.",
                "Endereço de carteira de criptomoeda (como Bitcoin).",
                "Número internacional de conta bancária para transações globais.",
            ],
        }
    )

    # 4.1.3 Redes e Dispositivos
    deck.split_slide(
        "Redes e Dispositivos",
        (
            "Registros técnicos gerados por conexões digitais e equipamentos "
            "eletrônicos utilizados durante o acesso a sistemas."
        ),
        media="coverage_laptop.png",
        media_position="left",
        media_vertical_align="center",
    )
    deck.styled_table(
        {
            "Categoria": ["IP_ADDRESS", "MAC_ADDRESS", "URL"],
            "Descrição": [
                "Endereço de protocolo de internet em formato IPv4 ou IPv6.",
                "Identificador único para interfaces de rede física.",
                "Endereço ou identificador único de recursos na internet.",
            ],
        }
    )

    # 4.1.4 Documentos Globais
    deck.split_slide(
        "Documentos Globais",
        (
            "Registros oficiais de identificação emitidos por autoridades "
            "para reconhecimento legal e trânsito em âmbito internacional."
        ),
        media="ai_shield_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )
    deck.styled_table(
        {
            "Categoria": ["PASSPORT"],
            "Descrição": [
                "Número de passaporte emitido para identificação e viagens internacionais.",
            ],
        }
    )

    # 4.1.5 Documentos Regionais
    deck.split_slide(
        "Documentos Regionais",
        (
            "Registros oficiais emitidos por órgãos governamentais locais "
            "para identificação civil e fiscal em território nacional."
        ),
        media="access_governance_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )
    deck.styled_table(
        {
            "Categoria": ["MEDICAL_LICENSE"],
            "Descrição": [
                "Números regionais de licenças e registros profissionais médicos.",
            ],
        }
    )

    # 4.2 Principais Funções
    deck.topic("4.2 ) Principais Funções")

    # 4.2.1 AnalyzerEngine — Detecção automática de entidades PII
    deck.split_slide(
        "AnalyzerEngine",
        (
            "Esse componente funciona como o inspetor do sistema. A função "
            "dele é ler o texto original e procurar informações confidenciais "
            "usando as técnicas que estudamos anteriormente. O resultado gerado "
            "é um mapa indicando a posição exata de cada palavra sensível."
        ),
        media="rag_search_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.code_block(
        code="""
            motor_analise = AnalyzerEngine()

            texto_exemplo = "My name is Jonh Lennon and my number is +1 305 555-1234"

            resultados = motor_analise.analyze(
                text=texto_exemplo,
                language="en",
            )

            print(resultados)
        """,
        output="""[
            \ntype: PERSON, start: 11, end: 22, score: 0.85, 
            \ntype: PHONE_NUMBER, start: 40, end: 55, score: 0.75
            \n]""",
        border="black",
        output_border="grey",
    )

    # 4.2.2 PatternRecognizer — Regras customizadas com expressões regulares
    deck.split_slide(
        "PatternRecognizer",
        (
            "A biblioteca original já reconhece várias entidades globais de "
            "forma automática. O desenvolvedor utiliza essa função específica "
            "para ensinar o sistema a encontrar formatos novos que existem "
            "apenas dentro da rotina da empresa."
        ),
        media="code_review_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.code_block(
        code=r"""
            analyzer_engine = AnalyzerEngine()

            ticket_pattern = Pattern(
                name="support_ticket_rule",
                regex="TICKET-[0-9]{4}",
                score=0.9
            )

            custom_recognizer = PatternRecognizer(
                supported_entity="SUPPORT_TICKET",
                patterns=[ticket_pattern],
                supported_language="en"
            )

            analyzer_engine.registry.add_recognizer(custom_recognizer)

            sample_text = "The customer reported an access failure in TICKET-4598 this morning."
            results = analyzer_engine.analyze(text=sample_text, language="en")

            print(results)
        """,
        output="[type: SUPPORT_TICKET, start: 43, end: 54, score: 0.9]",
        border="black",
        output_border="grey",
    )

    # 4.2.3 AnonymizerEngine — Aplicação de máscaras e ocultação de dados
    deck.split_slide(
        "AnonymizerEngine",
        (
            "Esse componente é o responsável pela edição final do arquivo. O "
            "sistema recebe as posições encontradas pelo motor de análise e "
            "aplica as técnicas de ocultação escolhidas pelo programador."
        ),
        media="remediation_automation_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.code_block(
        code=r"""
            analyzer_engine = AnalyzerEngine()
            anonymizer_engine = AnonymizerEngine()

            sample_text = "My phone number is +1 305 555-1234."
            results = analyzer_engine.analyze(text=sample_text, language="en")

            operators_config = {
                "PHONE_NUMBER": OperatorConfig(
                    "mask", {"chars_to_mask": 4, "masking_char": "*", "from_end": True}
                )
            }

            safe_text = anonymizer_engine.anonymize(
                text=sample_text,
                analyzer_results=results,
                operators=operators_config
            )

            print(safe_text.text)
        """,
        output="My phone number is +1 305 555-****.",
        border="black",
        output_border="grey",
    )

    # 4.3 Exemplos por Tipo de Dado
    deck.topic("4.3 ) Exemplos por Tipo de Dado")
    deck.paragraph(
        "Para consolidar o funcionamento do Microsoft Presidio na prática, "
        "a seguir estão três cenários aplicados a formatos distintos: "
        "texto livre (e-mail), dados estruturados (tabela CSV) e imagem (raio-X)."
    )

    # 4.3.1 Texto — E-mail com dados pessoais (CPF + Cartão de crédito)
    deck.split_slide(
        "Análise de E-mail (CPF e Cartão)",
        (
            "Em canais de suporte por e-mail, clientes enviam informações "
            "pessoais para agilizar o atendimento. Além das entidades nativas "
            "do idioma, adicionamos regras de regex para capturar formatos "
            "brasileiros de CPF e cartão de crédito."
        ),
        media="event_bus_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.code_block(
        code=r"""
            from presidio_analyzer import Pattern, PatternRecognizer

            molde_cpf = r"\d{3}\.\d{3}\.\d{3}\s?\d{2}"
            reconhecedor_cpf = PatternRecognizer(
                supported_entity="CPF",
                patterns=[Pattern(name="padrao_cpf", regex=molde_cpf, score=0.9)],
                supported_language="pt",
            )
            analisador.registry.add_recognizer(reconhecedor_cpf)

            molde_cartao = r"\d{4}\s\d{4}\s\d{4}\s\d{4}"
            reconhecedor_cartao = PatternRecognizer(
                supported_entity="CREDIT_CARD",
                patterns=[Pattern(name="padrao_cartao", regex=molde_cartao, score=0.9)],
                supported_language="pt",
            )
            analisador.registry.add_recognizer(reconhecedor_cartao)

            resultados = analisador.analyze(text=texto_email, language="pt")
        """,
        border="black",
    )

    email_exemplo = (
        "Assunto: Ficha de cadastro para exame admissional\n\n"
        "Olá equipe de recursos humanos. Escrevo para enviar as informações da ficha de saúde.\n\n"
        "O meu nome completo é Eduardo Pereira Silva. Eu moro na cidade de Curitiba.\n"
        "Vocês podem falar comigo pelo celular (41) 98765 1234 ou pelo e-mail "
        "carlos.pereira@exemplo.com.br.\n"
        "O documento vinculado ao contrato é o CPF 123.456.789 10. "
        "\nO cartão de crédito é 4095 2609 9393 4932.\n\n"
        "Atenciosamente, Eduardo."
    )
    deck.highlighted_text(
        email_exemplo,
        spans=_highlight_terms(
            email_exemplo,
            (
                ("Eduardo Pereira Silva", "PERSON"),
                ("Curitiba", "LOCATION"),
                ("carlos.pereira@exemplo.com.br", "EMAIL_ADDRESS"),
                ("123.456.789 10", "CPF"),
                ("4095 2609 9393 4932", "CREDIT_CARD"),
                ("Eduardo", "PERSON"),
            ),
            (0.85, 0.85, 1.00, 0.90, 0.90, 0.85),
        ),
    )

    # 4.3.2 Tabela — Varredura em dados estruturados (CSV)
    deck.split_slide(
        "Dados Tabulares com BatchAnalyzerEngine",
        (
            "Planilhas e relatórios exportados em CSV costumam reunir colunas "
            "cadastrais e campos de texto livre com comentários. O analisador "
            "em lote percorre cada coluna do dicionário e mapeia onde há "
            "dados pessoais expostos antes do compartilhamento."
        ),
        media="database_cluster_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.code_block(
        code=r"""
            import pandas as pd
            from presidio_analyzer import BatchAnalyzerEngine

            df_csv = pd.read_csv("raw_test.csv")
            batch_analyzer = BatchAnalyzerEngine(analyzer_engine=analisador)

            dados_dict = df_csv.to_dict(orient="list")
            resultados_tabela = list(
                batch_analyzer.analyze_dict(dados_dict, language="en")
            )
        """,
        border="black",
    )

    tabela_csv = {
        "id": ["1", "2", "3"],
        "name": ["John", "Jill", "Jack"],
        "city": ["New York", "Los Angeles", "Chicago"],
        "comments": [
            "called him yesterday to confirm he requested to call back in 2 days",
            "accepted the offer license number AC432223",
            "need to call him at phone number 212-555-5555",
        ],
    }
    destaques_tabela = {
        ("name", 0): [HighlightSpan.from_score(0, 4, "PERSON", 0.85)],
        ("name", 1): [HighlightSpan.from_score(0, 4, "PERSON", 0.85)],
        ("name", 2): [HighlightSpan.from_score(0, 4, "PERSON", 0.85)],
        ("city", 0): [HighlightSpan.from_score(0, 8, "LOCATION", 0.85)],
        ("city", 1): [HighlightSpan.from_score(0, 11, "LOCATION", 0.85)],
        ("city", 2): [HighlightSpan.from_score(0, 7, "LOCATION", 0.85)],
        ("comments", 0): _highlight_terms(
            tabela_csv["comments"][0],
            (("yesterday", "DATE_TIME"), ("2 days", "DATE_TIME")),
            (0.85, 0.85),
        ),
        ("comments", 2): _highlight_terms(
            tabela_csv["comments"][2],
            (("212-555-5555", "PHONE_NUMBER"),),
            (0.75,),
        ),
    }
    deck.styled_table(tabela_csv, highlights=destaques_tabela)

    # 4.3.3 Imagem — Detecção em exame de Raio-X
    deck.split_slide(
        "Data Discovery em Imagens Médicas",
        (
            "Parte das informações sensíveis permanece oculta em arquivos "
            "não estruturados, como documentos digitalizados e exames médicos. "
            "Combinando OCR e análise contextual, o módulo de imagem detecta "
            "e oculta identificadores gravados diretamente sobre o exame."
        ),
        media="ai_shield_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.code_block(
        code=r"""
            from PIL import Image
            from presidio_image_redactor import ImagePiiVerifyEngine

            imagem = Image.open("pulmao1.png")
            verify_engine = ImagePiiVerifyEngine()

            # Destaca as entidades detectadas com os respectivos rótulos
            imagem_rotulada = verify_engine.verify(
                imagem, display_image=True, show_text_annotation=True
            )

            # Aplica apenas a ocultação visual sobre os trechos sensíveis
            imagem_protegida = verify_engine.verify(
                imagem, display_image=True, show_text_annotation=False
            )
        """,
        border="black",
    )

    deck.image_gallery(
        [
            (DATA_DIR / "pulmao1.png", "Original — Exame com dados expostos"),
            (DATA_DIR / "pulmao2.png", "Verificação — show_text_annotation=True"),
            (DATA_DIR / "pulmao3.png", "Ocultação — show_text_annotation=False"),
        ],
        bordered=True,
    )

    # 4.4 Benchmark de Modelos NER — Qualidade (F2-score) vs. Tempo de Execução
    deck.topic("4.4 ) Benchmark de Modelos NER")
    deck.split_slide(
        "Desempenho vs. Custo Computacional",
        (
            "O Microsoft Presidio permite escolher o motor de reconhecimento de "
            "entidades (NER) conforme o cenário de uso. A métrica F2 dá peso "
            "maior à revocação (recall), priorizando não deixar dados sensíveis "
            "passarem despercebidos, enquanto os tempos de treino e inferência "
            "orientam a escolha entre precisão máxima e baixa latência."
        ),
        media="ml_training_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    ordem_modelos = [
        "Flair Emb + GloVe",
        "Flair+BERT",
        "spaCy+FastText",
        "spaCy fine-tuned",
        "spaCy 2.2.0",
        "spaCy 2.1.0",
        "CRF",
    ]
    ordem_metricas = [
        "Localização (F2)",
        "Organização (F2)",
        "Pessoa (F2)",
        "PII Geral (F2)",
    ]
    dados_f2 = pd.DataFrame(
        [
            {"Modelo": "Flair Emb + GloVe", "Métrica": "Localização (F2)", "F2": 88.7},
            {"Modelo": "Flair Emb + GloVe", "Métrica": "Organização (F2)", "F2": 86.1},
            {"Modelo": "Flair Emb + GloVe", "Métrica": "Pessoa (F2)", "F2": 95.0},
            {"Modelo": "Flair Emb + GloVe", "Métrica": "PII Geral (F2)", "F2": 92.3},
            {"Modelo": "Flair+BERT", "Métrica": "Localização (F2)", "F2": 88.8},
            {"Modelo": "Flair+BERT", "Métrica": "Organização (F2)", "F2": 95.0},
            {"Modelo": "Flair+BERT", "Métrica": "Pessoa (F2)", "F2": 96.3},
            {"Modelo": "Flair+BERT", "Métrica": "PII Geral (F2)", "F2": 91.4},
            {"Modelo": "spaCy+FastText", "Métrica": "Localização (F2)", "F2": 77.1},
            {"Modelo": "spaCy+FastText", "Métrica": "Organização (F2)", "F2": 65.2},
            {"Modelo": "spaCy+FastText", "Métrica": "Pessoa (F2)", "F2": 80.7},
            {"Modelo": "spaCy+FastText", "Métrica": "PII Geral (F2)", "F2": 84.9},
            {"Modelo": "spaCy fine-tuned", "Métrica": "Localização (F2)", "F2": 77.5},
            {"Modelo": "spaCy fine-tuned", "Métrica": "Organização (F2)", "F2": 58.2},
            {"Modelo": "spaCy fine-tuned", "Métrica": "Pessoa (F2)", "F2": 80.5},
            {"Modelo": "spaCy fine-tuned", "Métrica": "PII Geral (F2)", "F2": 85.5},
            {"Modelo": "spaCy 2.2.0", "Métrica": "Localização (F2)", "F2": 82.8},
            {"Modelo": "spaCy 2.2.0", "Métrica": "Organização (F2)", "F2": 58.3},
            {"Modelo": "spaCy 2.2.0", "Métrica": "Pessoa (F2)", "F2": 83.1},
            {"Modelo": "spaCy 2.2.0", "Métrica": "PII Geral (F2)", "F2": 85.4},
            {"Modelo": "spaCy 2.1.0", "Métrica": "Localização (F2)", "F2": 81.1},
            {"Modelo": "spaCy 2.1.0", "Métrica": "Organização (F2)", "F2": 57.5},
            {"Modelo": "spaCy 2.1.0", "Métrica": "Pessoa (F2)", "F2": 81.5},
            {"Modelo": "spaCy 2.1.0", "Métrica": "PII Geral (F2)", "F2": 84.3},
            {"Modelo": "CRF", "Métrica": "Localização (F2)", "F2": 79.0},
            {"Modelo": "CRF", "Métrica": "Organização (F2)", "F2": 57.4},
            {"Modelo": "CRF", "Métrica": "Pessoa (F2)", "F2": 76.3},
            {"Modelo": "CRF", "Métrica": "PII Geral (F2)", "F2": 78.9},
        ]
    )

    selecao_metrica = alt.selection_point(fields=["Métrica"], bind="legend")
    grafico_f2 = (
        alt.Chart(dados_f2)
        .mark_bar(cornerRadiusTopRight=4, cornerRadiusBottomRight=4)
        .encode(
            x=alt.X(
                "F2:Q",
                title="Pontuação F2 (%)",
                scale=alt.Scale(domain=[0, 100]),
                axis=alt.Axis(
                    values=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
                    labelExpr="datum.value + '%'",
                    gridColor="#e5e7eb",
                    domainColor="#000000",
                    tickColor="#000000",
                ),
            ),
            y=alt.Y(
                "Modelo:N",
                sort=ordem_modelos,
                title=None,
                scale=alt.Scale(paddingInner=0.22, paddingOuter=0.12),
                axis=alt.Axis(
                    labelLimit=180,
                    domain=False,
                    ticks=False,
                    labelPadding=12,
                ),
            ),
            yOffset=alt.YOffset(
                "Métrica:N",
                sort=ordem_metricas,
                scale=alt.Scale(paddingInner=0.12),
            ),
            color=alt.Color(
                "Métrica:N",
                sort=ordem_metricas,
                scale=alt.Scale(
                    domain=ordem_metricas,
                    range=["#579568", "#3f7bde", "#e19b4d", "#000000"],
                ),
                legend=alt.Legend(
                    title=None,
                    orient="bottom",
                    direction="horizontal",
                    symbolType="square",
                    symbolSize=120,
                    labelFontSize=13,
                    padding=14,
                ),
            ),
            opacity=alt.condition(selecao_metrica, alt.value(1.0), alt.value(0.18)),
            tooltip=[
                alt.Tooltip("Modelo:N", title="Modelo"),
                alt.Tooltip("Métrica:N", title="Métrica"),
                alt.Tooltip("F2:Q", title="F2-score (%)", format=".1f"),
            ],
        )
        .add_params(selecao_metrica)
        .properties(
            title=alt.TitleParams(
                text="Pontuação F2 para Diferentes Modelos",
                subtitle="Clique na legenda para destacar uma métrica • Passe o cursor sobre as barras para ver os valores",
                anchor="start",
                font="DM Sans",
                fontSize=20,
                fontWeight=500,
                color="#000000",
                subtitleFont="DM Sans",
                subtitleFontSize=13,
                subtitleColor="#52525b",
                offset=16,
            ),
            height=480,
        )
        .configure(
            background="#ffffff",
            font="DM Sans",
            padding={"left": 12, "right": 20, "top": 14, "bottom": 10},
        )
        .configure_view(stroke=None)
        .configure_axis(
            labelFont="DM Sans",
            labelFontSize=13,
            labelColor="#18181b",
            titleFont="DM Sans",
            titleFontSize=13,
            titleFontWeight=500,
            titleColor="#52525b",
            titlePadding=10,
        )
        .configure_legend(
            labelFont="DM Sans",
            labelColor="#18181b",
        )
    )

    with deck.output_container(border="black"):
        st.altair_chart(grafico_f2, use_container_width=True, theme=None)

    tabela_tempos = {
        "Modelo": ["Flair", "spaCy", "CRF"],
        "Tempo de Resposta na Inferência (ms)": ["111,11 ms", "9,62 ms", "0,45 ms"],
        "Tempo de Treino (horas)": ["~120 h", "~18 h", "~0,5 h"],
    }
    destaques_tempos = {
        ("Tempo de Resposta na Inferência (ms)", 0): [
            HighlightSpan(0, 9, "MAIS LENTO", level=HighlightLevel.LOW)
        ],
        ("Tempo de Resposta na Inferência (ms)", 1): [
            HighlightSpan(0, 7, "EQUILIBRADO", level=HighlightLevel.MEDIUM)
        ],
        ("Tempo de Resposta na Inferência (ms)", 2): [
            HighlightSpan(0, 7, "MAIS RÁPIDO", level=HighlightLevel.HIGH)
        ],
        ("Tempo de Treino (horas)", 0): [
            HighlightSpan(0, 6, "ALTO CUSTO", level=HighlightLevel.LOW)
        ],
        ("Tempo de Treino (horas)", 1): [
            HighlightSpan(0, 5, "MODERADO", level=HighlightLevel.MEDIUM)
        ],
        ("Tempo de Treino (horas)", 2): [
            HighlightSpan(0, 6, "BAIXO CUSTO", level=HighlightLevel.HIGH)
        ],
    }
    deck.styled_table(tabela_tempos, highlights=destaques_tempos)

    deck.callout(
        "Medições realizadas em 1 instância NC6 na Azure: 6 vCPU, 56 GiB de "
        "memória RAM e meia GPU NVIDIA Tesla K80 (12 GiB de memória de GPU).",
        title="Ambiente do Benchmark (Azure NC6)",
        variant="info",
        border="grey",
    )

    deck.divider()

    # =========================================================================
    # Seção 05: Dados Sintéticos — Conceito, abordagens, prática e ferramentas
    # =========================================================================
    deck.split_slide(
        "Dados Sintéticos",
        "Gerando bases realistas sem expor titulares reais em ambientes de desenvolvimento, testes e analytics.",
        media="cloud_architecture.png",
        media_position="right",
        media_vertical_align="center",
        kicker="Synthetic Data",
    )

    deck.divider()

    deck.kicker("Synthetic Data")

    # 5.0 O Dilema do Ambiente de Testes
    deck.topic("05 ) O Dilema do Ambiente de Testes")
    deck.split_slide(
        "Da Produção para a Máquina do Desenvolvedor",
        (
            "Um desenvolvedor precisa testar uma nova funcionalidade ou migration de "
            "banco na sua máquina local antes de subir o código para produção. "
            "Copiar o banco real expõe titulares sem necessidade (Art. 6º, III); "
            "já mascarar o dump ainda faz dados reais saírem da produção, sujeitos "
            "a colunas esquecidas ou reidentificação. Com dados sintéticos, o "
            "ambiente de testes nasce 100% artificial desde a origem."
        ),
        media="coverage_laptop.png",
        media_position="left",
        media_vertical_align="center",
    )

    # 5.1 Baseados em Regras (Faker) — Conceito + Mini-tutorial
    deck.topic("5.1 ) Baseados em Regras")
    deck.split_slide(
        "Geração por Regras com Faker",
        (
            "Ideal para desenvolvimento, testes automatizados e homologação (QA). "
            "A ferramenta gera registros fictícios respeitando formatos reais "
            "(nomes, CPFs, e-mails e cidades brasileiras) sem precisar acessar "
            "nenhum dado da produção — bastam poucas linhas para popular um banco local."
        ),
        media="code_review_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.code_block(
        code=r"""
            from faker import Faker

            fake = Faker("pt_BR")
            Faker.seed(42)

            clientes_dev = [
                {
                    "nome": fake.name(),
                    "cpf": fake.cpf(),
                    "email": fake.email(),
                    "cidade": fake.city(),
                }
                for _ in range(3)
            ]
        """,
        border="black",
    )

    deck.styled_table(
        {
            "nome": ["Mariana Costa", "Lucas Ferreira", "Beatriz Almeida"],
            "cpf": ["418.920.315-04", "702.184.659-11", "295.641.803-27"],
            "email": [
                "mariana.costa@exemplo.org",
                "lferreira@exemplo.net",
                "beatriz.a@exemplo.com",
            ],
            "cidade": ["Curitiba", "Belo Horizonte", "Recife"],
        }
    )

    # 5.2 Baseados em Estatística e IA (SDV) — Conceito + Mini-tutorial
    deck.topic("5.2 ) Baseados em Estatística e IA")
    deck.split_slide(
        "Preservando Correlações com SDV",
        (
            "Para dashboards de BI e modelos de Machine Learning, gerar campos "
            "isolados não basta: é preciso preservar relações entre colunas "
            "(como cargo, tempo de casa e faixa salarial). Bibliotecas como o "
            "SDV (Synthetic Data Vault) aprendem a distribuição estatística da "
            "tabela real e sintetizam novos registros sem copiar nenhum titular."
        ),
        media="ml_training_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.code_block(
        code=r"""
            from sdv.metadata import Metadata
            from sdv.single_table import GaussianCopulaSynthesizer

            # Mapeia o esquema e aprende padrões estatísticos da base real
            metadata = Metadata.detect_from_dataframe(df_producao)
            sintetizador = GaussianCopulaSynthesizer(metadata)
            sintetizador.fit(df_producao)

            # Gera novos registros artificiais mantendo as correlações
            df_sintetico = sintetizador.sample(num_rows=1000)
        """,
        border="black",
    )

    tabela_faker_incoerente = {
        "cargo": ["Estagiário", "Sênior", "Pleno"],
        "tempo_casa": ["11 anos", "4 meses", "14 anos"],
        "salario": ["R$ 18.400", "R$ 1.950", "R$ 3.200"],
    }
    tabela_sdv_coerente = {
        "cargo": ["Estagiário", "Pleno", "Sênior"],
        "tempo_casa": ["8 meses", "4 anos", "9 anos"],
        "salario": ["R$ 2.100", "R$ 7.800", "R$ 15.200"],
    }

    deck.compare_toggle(
        "Aleatório (Regras / Faker)",
        lambda: deck.styled_table(tabela_faker_incoerente),
        "Estatístico (SDV)",
        lambda: deck.styled_table(tabela_sdv_coerente),
        title="Formato Válido vs. Correlação Realista",
        kicker="Comparativo",
        key="synth_compare",
    )

    # 5.3 Principais Ferramentas de Dados Sintéticos
    deck.topic("5.3 ) Principais Ferramentas")

    deck.split_slide(
        "Faker",
        (
            "Biblioteca open-source (MIT) disponível em Python e diversas linguagens "
            "para geração rápida de dados fictícios com suporte nativo ao português "
            "(pt_BR). Brilha em testes unitários, seeds de banco local e protótipos "
            "sem dependência de produção. Sua limitação é gerar colunas de forma "
            "independente, sem preservar correlações estatísticas."
        ),
        media="cache_speed_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.split_slide(
        "SDV (Synthetic Data Vault)",
        (
            "Ecossistema open-source em Python voltado à geração de dados sintéticos "
            "tabulares e relacionais usando modelos estatísticos e deep learning. "
            "Excelente para times de Data Science e Analytics que precisam preservar "
            "distribuições reais sem expor titulares. Exige uma amostra inicial "
            "para treino e validação da qualidade estatística."
        ),
        media="metrics_dashboard_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.split_slide(
        "Neosync",
        (
            "Plataforma open-source (Apache 2.0) criada especificamente para "
            "sincronizar bancos de produção com ambientes de desenvolvimento e "
            "homologação de forma segura, combinando geração sintética e mascaramento "
            "em pipelines de CI/CD. Em contrapartida, requer configuração de "
            "infraestrutura e conectores para cada banco."
        ),
        media="ci_cd_pipeline_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )

    deck.split_slide(
        "Mostly AI / Gretel.ai",
        (
            "Plataformas corporativas baseadas em IA generativa que criam datasets "
            "sintéticos em larga escala com relatórios automáticos de privacidade e "
            "fidelidade estatística. Ideais para grandes empresas com demandas "
            "rigorosas de auditoria e compartilhamento de dados, porém com custo "
            "de licenciamento elevado para equipes menores."
        ),
        media="container_pods_animated.svg",
        media_position="left",
        media_vertical_align="center",
    )

    deck.divider()

    # =========================================================================
    # Seção 06: Cenários Completos na Prática — Integrando as abordagens
    # =========================================================================
    deck.split_slide(
        "Cenários Completos na Prática",
        "Como combinar descoberta, anonimização e dados sintéticos em arquiteturas reais de TI.",
        media="roadmap_planning.png",
        media_position="right",
        media_vertical_align="center",
        kicker="Arquitetura",
    )

    deck.divider()

    deck.kicker("Arquitetura")

    deck.topic("06 ) Aplicações Integradas")

    # Cenário 1 — Atendimento e Uso Seguro de IA (LLMs)
    deck.split_slide(
        "Atendimento e Uso Seguro de IA (LLMs)",
        (
            "Clientes e colaboradores frequentemente colam CPFs, prontuários ou "
            "números de cartão em chats e tickets integrados a APIs de IA e "
            "sistemas de log. Com o Microsoft Presidio atuando como interceptor "
            "em tempo real, os dados sensíveis são detectados e mascarados antes "
            "de sair para o modelo externo ou serem gravados em disco."
        ),
        media="ai_pipeline.png",
        media_position="left",
        media_vertical_align="center",
    )
    deck.image(DATA_DIR / "scenario_llm_privacy.svg", border="black")

    # Cenário 2 — Compartilhamento Seguro com Consultorias e Parceiros (B2B)
    deck.split_slide(
        "Compartilhamento com Consultorias e Parceiros",
        (
            "Quando a empresa contrata uma consultoria, auditoria ou fornecedor "
            "externo, frequentemente precisa enviar uma amostra da base de "
            "clientes para fora do perímetro corporativo. Com Data Discovery na "
            "saída e anonimização (Presidio) ou geração sintética (SDV), o "
            "parceiro recebe os dados úteis para o projeto sem jamais ter acesso "
            "a titulares reais."
        ),
        media="team_collaboration.png",
        media_position="right",
        media_vertical_align="center",
    )
    deck.image(DATA_DIR / "scenario_partner_sharing.svg", border="black")

    # Cenário 3 — Analytics, BI e Pesquisa
    deck.split_slide(
        "Analytics, BI e Pesquisa",
        (
            "Ao liberar dados clínicos ou financeiros para BI, pesquisa ou treino "
            "de Machine Learning (Arts. 12 e 13 da LGPD), duas frentes atuam em "
            "conjunto: o Presidio remove identificadores em textos e imagens "
            "médicas, enquanto o SDV sintetiza tabelas preservando correlações "
            "estatísticas sem expor titulares reais."
        ),
        media="performance_growth.png",
        media_position="left",
        media_vertical_align="center",
    )
    deck.image(DATA_DIR / "scenario_analytics_research.svg", border="black")

    # Cenário 4 — Observabilidade e Depuração de Erros (Logs / Sentry / Jira)
    deck.split_slide(
        "Observabilidade e Depuração de Erros",
        (
            "Quando uma API falha em produção, o payload completo da requisição "
            "(com CPF, e-mail ou endereço) pode acabar gravado em ferramentas de "
            "monitoramento como Sentry, Datadog ou anexado em chamados do Jira. "
            "Com o Microsoft Presidio atuando como middleware de logs, os dados "
            "pessoais são mascarados automaticamente — o time mantém o stack trace "
            "para corrigir o bug sem expor clientes reais."
        ),
        media="observability_traces_animated.svg",
        media_position="right",
        media_vertical_align="center",
    )
    deck.image(DATA_DIR / "scenario_observability_logs.svg", border="black")

    # 6.1 Guia Prático de Decisão
    deck.topic("6.1 ) Qual Abordagem Escolher?")
    deck.split_slide(
        "Guia Prático de Decisão",
        (
            "Cada técnica resolve uma etapa específica do ciclo de vida dos "
            "dados. Combinar descoberta contínua, anonimização sob demanda e "
            "geração sintética reduz a superfície de risco e simplifica a "
            "conformidade com a LGPD."
        ),
        media="security_audit.png",
        media_position="left",
        media_vertical_align="center",
    )

    deck.styled_table(
        {
            "Situação na Empresa": [
                "Não sabe onde os dados pessoais estão espalhados",
                "Precisa usar registros reais protegendo a identidade do titular",
                "Precisa de bases para Dev, QA, BI ou treino de IA sem titulares reais",
            ],
            "Abordagem": [
                "Data Discovery & Classificação",
                "Anonimização / Pseudonimização",
                "Dados Sintéticos",
            ],
            "Ferramentas de Referência": [
                "Microsoft Presidio, OpenMetadata, Google SDP, Purview, BigID",
                "Microsoft Presidio (Analyzer + Anonymizer + Image Redactor)",
                "Faker (regras), SDV (estatística), Neosync, Mostly AI",
            ],
        }
    )

    deck.divider()

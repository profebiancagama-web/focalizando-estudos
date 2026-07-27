from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'chave_secreta_para_gcm_itajai'

# Banco de dados completo com as 20 questões preparatórias
questoes_gcm = [
    {
        "id": 1,
        "enunciado": "De acordo com a Lei Federal nº 13.022/2014 (Estatuto Geral das Guardas Municipais), são princípios mínimos de atuação dessas instituições, EXCETO:",
        "alternativas": {
            "A": "Proteção dos direitos humanos fundamentais e do exercício da cidadania.",
            "B": "Preservação da via, redução do sofrimento e diminuição das perdas.",
            "C": "Patrulhamento preventivo e compromisso com a evolução social da comunidade.",
            "D": "Uso da força de forma isolada, secreta e com subordinação às forças militares estaduais."
        },
        "correta": "D",
        "explicacao": "O Estatuto Geral preconiza o uso progressivo da força, o controle social e a natureza estritamente civil da corporação, proibindo qualquer estrutura ou subordinação de caráter puramente militar."
    },
    {
        "id": 2,
        "enunciado": "A Lei Orgânica do Município de Itajaí estabelece que a soberania popular manifestar-se-á quando a legislação estipular, mediante:",
        "alternativas": {
            "A": "Apenas por meio de decretos do Poder Executivo.",
            "B": "Sufrágio universal e pelo voto direto e secreto, com valor igual para todos.",
            "C": "Indicação direta de líderes de bairro pela Câmara de Vereadores.",
            "D": "Consulta pública exclusiva em ambiente virtual regulamentado."
        },
        "correta": "B",
        "explicacao": "A base da soberania popular expressa na Lei Orgânica reflete a Constituição Federal, garantindo o sufrágio universal e o voto direto e secreto como pilares da democracia local."
    },
    {
        "id": 3,
        "enunciado": "Com base na Constituição Federal, o artigo 144 dispõe sobre a segurança pública. O parágrafo 8º deste artigo estabelece que os Municípios poderão constituir guardas municipais destinadas à:",
        "alternativas": {
            "A": "Apuração de infrações penais contra a ordem política e social.",
            "B": "Proteção de seus bens, serviços e instalações, conforme dispuser a lei.",
            "C": "Realização exclusiva de policiamento rodoviário e fiscalização de fronteiras.",
            "D": "Execução de atividades típicas de polícia judiciária e repressiva estadual."
        },
        "correta": "B",
        "explicacao": "O texto constitucional do art. 144, § 8º delimita a competência das Guardas Municipais à proteção dos bens, serviços e instalações do próprio município."
    },
    {
        "id": 4,
        "enunciado": "Na estrutura administrativa e nos planos estratégicos de segurança do município de Itajaí (GMI), o patrulhamento preventivo é classificado como:",
        "alternativas": {
            "A": "Uma activity puramente reativa após a ocorrência do crime.",
            "B": "Um princípio mínimo de atuação que visa dissuadir a prática de ilícitos nos espaços públicos.",
            "C": "Uma atribuição delegada e exclusiva do Poder Judiciário catarinense.",
            "D": "Uma medida administrativa temporária aplicada apenas em períodos festivos."
        },
        "correta": "B",
        "explicacao": "O patrulhamento preventivo é a essência operacional da GCM, focando na presença ostensiva para evitar que o crime aconteça nos logradouros públicos."
    },
    {
        "id": 5,
        "enunciado": "Segundo o Estatuto Geral das Guardas Municipais, a estrutura hierárquica da Guarda Municipal não poderá, sob hipótese alguma:",
        "alternativas": {
            "A": "Possuir corregedoria ou ouvidoria própria.",
            "B": "Utilizar denominações, postos, graduações, uniformes e divisas idênticos aos das forças militares.",
            "C": "Ter um comando exercido por um profissional de carreira da própria instituição.",
            "D": "Firmar convênios de cooperação com a Polícia Civil ou com o trânsito local."
        },
        "correta": "B",
        "explicacao": "O artigo 19 da Lei nº 13.022/2014 proíbe expressamente o uso de postos e divisas idênticos aos militares, reforçando a identidade civil da guarda."
    },
    {
        "id": 6,
        "enunciado": "A competência geral das guardas municipais é a proteção de bens, serviços, logradouros públicos municipais e instalações do Município. Consideram-se bens municipais, conforme a legislação:",
        "alternativas": {
            "A": "Os de uso comum do povo, os de uso especial e os dominicais.",
            "B": "Apenas as sedes dos poderes Executivo e Legislativo, excluindo praças.",
            "C": "Propriedades privadas subutilizadas localizadas em perímetros urbanos.",
            "D": "Exclusivamente os recursos financeiros em caixa e contas bancárias oficiais."
        },
        "correta": "A",
        "explicacao": "O Código Civil e a legislação administrativa dividem os bens públicos em três categorias tradicionais: uso comum (praças, ruas), uso especial (prédios administrativos) e dominicais (patrimônio disponível)."
    },
    {
        "id": 7,
        "enunciado": "Dentre as competências específicas da Guarda Municipal previstas na Lei nº 13.022/2014, destaca-se a atuação conjunta com órgãos de trânsito. Essa atuação permite:",
        "alternativas": {
            "A": "Fiscalizar o trânsito e aplicar sanções nas vias municipais, nos termos da lei.",
            "B": "Substituir integralmente os agentes de trânsito nas rodovias federais (BR-101).",
            "C": "Alterar o Código de Trânsito Brasileiro por meio de portarias internas.",
            "D": "Realizar perícias de acidentes com vítimas fatais de forma privativa."
        },
        "correta": "A",
        "explicacao": "O trânsito é competência comum quando delegada ou conveniada, permitindo à GCM fiscalizar e autuar infrações dentro dos limites municipais."
    },
    {
        "id": 8,
        "enunciado": "No âmbito das relações institucionais, a Guarda Municipal de Itajaí pode colaborar com órgãos de segurança pública da União e do Estado. Essa cooperação baseia-se no princípio de:",
        "alternativas": {
            "A": "Subordinação direta do Comandante da Guarda ao Secretário de Segurança do Estado.",
            "B": "Atuação integrada e sistêmica, visando à otimização dos recursos e ações preventivas.",
            "C": "Fusão completa das corporações em um único comando unificado e regional.",
            "D": "Indiferença operacional, atuando cada órgão estritamente de forma isolada."
        },
        "correta": "B",
        "explicacao": "A segurança pública contemporânea exige integração sistêmica (SUSP) entre as forças federais, estaduais e municipais, mantendo a autonomia de cada instituição."
    },
    {
        "id": 9,
        "enunciado": "O controle interno das atividades da Guarda Municipal, com foco na apuração de infrações disciplinares atribuídas aos seus integrantes, é exercido por meio da:",
        "alternativas": {
            "A": "Ouvidoria, que possui caráter punitivo e julgador imediato.",
            "B": "Corregedoria, nas guardas com efetivo superior a 50 integrantes ou que utilizem arma de fogo.",
            "C": "Secretaria de Finanças do Município, por meio de auditorias anuais.",
            "D": "Assembleia Geral dos servidores públicos da administração direta."
        },
        "correta": "B",
        "explicacao": "A corregedoria atua no âmbito correicional interno para investigar condutas e infrações disciplinares dos servidores da corporação."
    },
    {
        "id": 10,
        "enunciado": "Considerando o Estatuto das Guardas Municipais, a Ouvidoria atua como um órgão de controle externo, competindo-lhe:",
        "alternativas": {
            "A": "Aplicar penalidades de demissão e suspensão diretamente aos guardas.",
            "B": "Receber, examinar e encaminhar reclamações, sugestões e elogios sobre a conduct da guarda.",
            "C": "Comandar as operações de patrulhamento tático e policiamento em eventos.",
            "D": "Autorizar o porte de arma institucional ou particular dos integrantes."
        },
        "correta": "B",
        "explicacao": "A Ouvidoria serve de ponte para a sociedade civil, recebendo elogios e denúncias externas, garantindo a transparência e retidão da instituição."
    },
    {
        "id": 11,
        "enunciado": "A Lei Federal nº 13.022/2014 garante aos guardas municipais o direito ao uso de uniforme e equipamentos específicos. Sobre o uso dessas vestimentas, assinale a alternativa correta:",
        "alternativas": {
            "A": "O uso do uniforme é opcional durante o horário regular de serviço.",
            "B": "O uniforme deve preferencialmente utilizar a cor azul-marinho, conforme padrão nacional.",
            "C": "A Guarda Municipal pode adotar uniformes idênticos aos das Forças Armadas Brasileiras.",
            "D": "Não há previsão legal que restrinja o uso de insígnias de caráter estritamente militar."
        },
        "correta": "B",
        "explicacao": "A lei nacional padronizou preferencialmente a cor azul-marinho para facilitar a identificação visual das Guardas Municipais em todo o território nacional."
    },
    {
        "id": 12,
        "enunciado": "A Lei Orgânica de Itajaí prevê que os serviços públicos devem obedecer a princípios fundamentais. O princípio que exige que a Guarda Municipal atue com foco em resultados reais e otimização dos recursos públicos é o da:",
        "alternativas": {
            "A": "Impessoalidade.",
            "B": "Eficiência.",
            "C": "Publicidade.",
            "D": "Moralidade."
        },
        "correta": "B",
        "explicacao": "O princípio da eficiência exige produtividade, celeridade e otimização do dinheiro público na administração direta."
    },
    {
        "id": 13,
        "enunciado": "No exercício de suas funções protetivas e de patrulhamento preventivo, o guarda municipal de Itajaí deve priorizar o uso progressivo da força. Esse conceito define que:",
        "alternativas": {
            "A": "A força física máxima deve ser empregada imediatamente para resolver qualquer conflito.",
            "B": "O nível de força deve ser proporcional à resistência oferecida, iniciando-se pela presença física e verbalização.",
            "C": "O uso de armas letais é obrigatório em abordagens rotineiras de trânsito.",
            "D": "A resposta tática deve sempre superar o limite legal para garantir a submissão rápida do cidadão."
        },
        "correta": "B",
        "explicacao": "O uso progressivo dita que a resposta do agente deve escalar de forma estritamente proporcional à ameaça, resguardando sempre a vida em primeiro lugar."
    },
    {
        "id": 14,
        "enunciado": "Qual das seguintes alternativas representa uma competência específica da Guarda Municipal no que tange à proteção escolar?",
        "alternativas": {
            "A": "Elaborar a matriz curricular pedagógica das escolas municipais de Itajaí.",
            "B": "Garantir a segurança no entorno e no interior das escolas municipais, prevenindo a violência.",
            "C": "Substituir os inspetores e professores em caso de greve ou faltas funcionais.",
            "D": "Cobrar taxas de segurança dos pais dos alunos para a manutenção das viaturas."
        },
        "correta": "B",
        "explicacao": "Garantir a tranquilidade nos estabelecimentos de ensino do município é competência específica essencial, combatendo a violência urbana no ambiente escolar."
    },
    {
        "id": 15,
        "enunciado": "De acordo com o Estatuto das Guardas Municipais, a capacitação dos integrantes da corporação deve seguir:",
        "alternativas": {
            "A": "A matriz curricular nacional para formação em segurança pública, editada pela Secretaria Nacional de Segurança Pública.",
            "B": "Manuais e regulamentos internos das polícias militares estaduais exclusivamente.",
            "C": "Cursos livres de vigilância patrimonial oferecidos por empresas privadas de segurança.",
            "D": "Critérios livres estabelecidos individualmente por cada guarda municipal de Santa Catarina."
        },
        "correta": "A",
        "explicacao": "A SENASP edita a Matriz Curricular Nacional das Guardas Municipais, unificando os conteúdos de direitos humanos, técnicas operacionais e legislação."
    },
    {
        "id": 16,
        "enunciado": "O artigo 5º da Lei Federal nº 13.022/2014 elenca as competências específicas. Entre elas está a proteção do patrimônio ecológico e cultural do município. Nessa área, a Guarda Municipal pode:",
        "alternativas": {
            "A": "Vender licenças para desmatamento ou pesca em áreas de preservação ambiental.",
            "B": "Colaborar com os órgãos de proteção ambiental, participando de ações de fiscalização e conscientização.",
            "C": "Desconsiderar as regras estaduais e federais de proteção ao patrimônio histórico.",
            "D": "Prender em flagrante apenas cidadãos estrangeiros que cometam crimes ambientais."
        },
        "correta": "B",
        "explicacao": "A atuação em crimes ou danos ambientais locais ocorre de maneira integrada com as fundações municipais, estaduais e federais de meio ambiente."
    },
    {
        "id": 17,
        "enunciado": "No que diz respeito à restrição ao porte de arma por integrantes das Guardas Municipais, o Estatuto Geral determina que o direito ao porte:",
        "alternativas": {
            "A": "Pode ser suspenso em razão de restrição médica, decisão judicial ou justificativa da corregedoria.",
            "B": "É absoluto e vitalício, não podendo ser cassado por nenhuma autoridade administrativa.",
            "C": "Depende de autorização mensal emitida pela Assembleia Legislativa do Estado.",
            "D": "Fica restrito estritamente aos momentos em que o guarda estiver dentro do quartel."
        },
        "correta": "A",
        "explicacao": "O porte institucional está atrelado à aptidão técnica e psicológica do servidor, podendo sofrer restrições preventivas da corregedoria ou por ordem judicial."
    },
    {
        "id": 18,
        "enunciado": "A cooperação entre a Guarda Municipal de Itajaí e a Defesa Civil do município visa principalmente a:",
        "alternativas": {
            "A": "Substituir o corpo de bombeiros em salvamentos de alta complexidade em alto mar.",
            "B": "Atuar em situações de calamidade pública ou desastres, auxiliando no salvamento e orientação da população.",
            "C": "Executar obras de engenharia civil para contenção de encostas e dragagem do rio.",
            "D": "Cobrar multas residenciais em áreas classificadas como de risco geológico severo."
        },
        "correta": "B",
        "explicacao": "Em Itajaí, a integração operacional imediata entre a GCM e a Defesa Civil em eventos climáticos salva vidas."
    },
    {
        "id": 19,
        "enunciado": "O cargo de comando da Guarda Municipal de Itajaí, conforme as diretrizes nacionais da Lei nº 13.022/2014, deverá ser provido por:",
        "alternativas": {
            "A": "Membro ativo das forças armadas indicado pelo Ministério da Defesa.",
            "B": "Servidor de carreira da instituição, atendidos os requisitos previstos na legislação municipal.",
            "C": "Qualquer cidadão que comprove experiência em segurança privada de eventos.",
            "D": "Um vereador eleito licenciado para assumir a função de confiança."
        },
        "correta": "B",
        "explicacao": "A lei federal garante que os cargos de comando sejam ocupados por oficiais de carreira formados na própria estrutura interna da Guarda."
    },
    {
        "id": 20,
        "enunciado": "Assinale a alternativa que reflete o espírito de atuação cidadã e comunitária esperado de uma Guarda Municipal moderna:",
        "alternativas": {
            "A": "Atuação focada no isolamento da corporação em relação aos moradores dos bairros.",
            "B": "Priorização de táticas eminentemente repressivas, sem diálogo ou mediação de conflitos.",
            "C": "Promoção de ações preventivas urbanas, mediação comunitária de conflitos e respeito aos direitos fundamentais.",
            "D": "Uso desproporcional da força como principal e primeiro recurso de pacificação social."
        },
        "correta": "C",
        "explicacao": "O papel contemporâneo da GCM baseia-se na polícia comunitária, proximidade social e resolução pacífica de contendas."
    }
]

@app.route('/', methods=['GET', 'POST'])
def home():
    erro = None
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        senha = request.form.get('senha')
        if usuario == 'admin' and senha == 'gcm123':
            session['logado'] = True
        else:
            erro = "Código de acesso inválido!"
            
    return render_template('index.html', questoes=questoes_gcm, erro=erro)

@app.route('/logout')
def logout():
    session.pop('logado', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    # Configuração correta para servidores de internet (Render)
    app.run(host='0.0.0.0', port=5000)
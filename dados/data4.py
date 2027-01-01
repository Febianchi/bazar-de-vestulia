# Itens mágicos: poções e pergaminhos (aba Bazar) e, na aba Empório do Ithelos, itens mágicos
# específicos e modificações corporais.
# Artefatos ficam de fora: não têm preço nem podem ser fabricados.
#
#  P (preço):        (nome, fonte, preço, descrição)
#  I (item mágico):  (nome, fonte, preço, efeito resumido, descrição literal do livro)
#
# Os itens de quadros avulsos, fora dos capítulos de itens mágicos, trazem na descrição as regras
# completas em texto próprio, e não o texto do livro.
#
# Itens específicos são agrupados pela categoria (menor, médio, maior), que define a CD do teste
# de Ofício para fabricá-los (LB334). Itens litúrgicos (Deuses de Arton) levam o deus depois do "~".
# Itens que o livro chama de acessório mas que contam como esotérico (pilão conspurcado, fragmento
# de filactério, varinha da generosidade) ficam na tabela de esotéricos.

from data3 import T, tab

# ---------------------------------------------------------------- POÇÕES E PERGAMINHOS (LB341)
BEBER = ("Ativação. Para ativar uma poção você deve bebê-la (a poção afeta quem ingeri-la). Isso exige uma "
         "ação padrão. Também é possível dar uma poção a uma criatura inconsciente como uma ação completa ou "
         "forçar uma criatura a beber uma poção fazendo a manobra agarrar e então vencendo mais um teste de manobra.")
OLEO = ("Poções que afetam objetos também são chamadas de óleos. Ativar um óleo exige uma ação padrão para "
        "aplicá-lo no objeto que será afetado.")
GRANADA = ("Poções que geram efeito em área também são chamadas de granadas. Ativar uma granada exige uma ação "
           "padrão para arremessá-la em qualquer ponto em alcance curto (o centro do efeito da magia é o ponto "
           "onde a granada foi arremessada).")


def pocao(nome, preco, magia, ativacao=BEBER):
    return (nome, "LB341", preco, f"Contém a magia {magia}.\n\n{ativacao}")


PERGAMINHO = ("Um pergaminho mágico é uma folha grossa feita de papel, papiro, couro ou outros materiais. "
              "Pergaminhos podem conter qualquer magia. Quando as palavras escritas nele são pronunciadas, a magia "
              "é ativada e o pergaminho se desfaz em cinzas.\n\n"
              "Ativação. Para ativar um pergaminho você deve lê-lo em voz alta. Isso exige uma ação padrão ou a ação "
              "necessária para lançar a magia, o que for maior. Para ler um pergaminho, você deve conhecer a magia "
              "escrita nele ou passar em um teste de Misticismo (CD 20 + custo em PM da magia).\n\n"
              "Quando ativa um pergaminho, você toma quaisquer decisões exigidas pela magia, como se a tivesse "
              "lançado, e aplica efeitos que se aplicariam às suas próprias magias. Caso conheça a magia, pode aplicar "
              "aprimoramentos nela, pagando o custo em pontos de mana deles (você paga apenas o custo dos "
              "aprimoramentos, não o custo básico da magia).")


def pergaminho(circulo, pm, preco):
    return (f"Pergaminho de {circulo}º círculo", "LB341", preco,
            f"Contém uma magia de {circulo}º círculo ({pm} PM). O preço é T$ 30 x o custo em PM da magia ao "
            f"quadrado (Tormenta20, p. 333); pergaminhos não recebem aprimoramentos na fabricação.\n\n{PERGAMINHO}")


tab("pocoes", "P", [
    ("Poções", [  # ordem da Tabela 8-12
        pocao("Abençoar Alimentos~óleo", "T$ 30", "Abençoar Alimentos", OLEO),
        pocao("Área Escorregadia~granada", "T$ 30", "Área Escorregadia", GRANADA),
        pocao("Arma Mágica~óleo", "T$ 30", "Arma Mágica", OLEO),
        pocao("Compreensão", "T$ 30", "Compreensão"),
        pocao("Curar Ferimentos (2d8+2 PV)", "T$ 30", "Curar Ferimentos (2d8+2 PV)"),
        pocao("Disfarce Ilusório", "T$ 30", "Disfarce Ilusório"),
        pocao("Escuridão~óleo", "T$ 30", "Escuridão", OLEO),
        pocao("Luz~óleo", "T$ 30", "Luz", OLEO),
        pocao("Névoa~granada", "T$ 30", "Névoa", GRANADA),
        pocao("Primor Atlético", "T$ 30", "Primor Atlético"),
        pocao("Proteção Divina", "T$ 30", "Proteção Divina"),
        pocao("Resistência a Energia", "T$ 30", "Resistência a Energia"),
        pocao("Sono", "T$ 30", "Sono"),
        pocao("Suporte Ambiental", "T$ 30", "Suporte Ambiental"),
        pocao("Tranca Arcana~óleo", "T$ 30", "Tranca Arcana", OLEO),
        pocao("Visão Mística", "T$ 30", "Visão Mística"),
        pocao("Vitalidade Fantasma", "T$ 30", "Vitalidade Fantasma"),
        pocao("Escudo da Fé (duração cena)", "T$ 120", "Escudo da Fé (aprimoramento para duração cena)"),
        pocao("Alterar Tamanho", "T$ 270", "Alterar Tamanho"),
        pocao("Aparência Perfeita", "T$ 270", "Aparência Perfeita"),
        pocao("Armamento da Natureza~óleo", "T$ 270", "Armamento da Natureza", OLEO),
        pocao("Bola de Fogo~granada", "T$ 270", "Bola de Fogo", GRANADA),
        pocao("Camuflagem Ilusória", "T$ 270", "Camuflagem Ilusória"),
        pocao("Concentração de Combate (duração cena)", "T$ 270", "Concentração de Combate (aprimoramento para duração cena)"),
        pocao("Curar Ferimentos (4d8+4 PV)", "T$ 270", "Curar Ferimentos (4d8+4 PV)"),
        pocao("Físico Divino", "T$ 270", "Físico Divino"),
        pocao("Mente Divina", "T$ 270", "Mente Divina"),
        pocao("Metamorfose", "T$ 270", "Metamorfose"),
        pocao("Purificação", "T$ 270", "Purificação"),
        pocao("Velocidade", "T$ 270", "Velocidade"),
        pocao("Vestimenta da Fé~óleo", "T$ 270", "Vestimenta da Fé", OLEO),
        pocao("Voz Divina", "T$ 270", "Voz Divina"),
        pocao("Arma Mágica (bônus +3)~óleo", "T$ 750", "Arma Mágica (aprimoramento para bônus +3)", OLEO),
        pocao("Curar Ferimentos (7d8+7 PV)", "T$ 1.080", "Curar Ferimentos (7d8+7 PV)"),
        pocao("Físico Divino (três atributos)", "T$ 1.080", "Físico Divino (aprimoramento para três atributos)"),
        pocao("Invisibilidade (duração cena)", "T$ 1.080", "Invisibilidade (aprimoramento para duração cena)"),
        pocao("Bola de Fogo (10d6 de dano)~granada", "T$ 1.470", "Bola de Fogo (aprimoramento para 10d6 de dano)", GRANADA),
        pocao("Curar Ferimentos (11d8+11 PV)", "T$ 3.000", "Curar Ferimentos (11d8+11 PV)"),
    ]),
    ("Pergaminhos", [  # custo básico de cada círculo: 1, 3, 6, 10 e 15 PM
        pergaminho(1, 1, "T$ 30"),
        pergaminho(2, 3, "T$ 270"),
        pergaminho(3, 6, "T$ 1.080"),
        pergaminho(4, 10, "T$ 3.000"),
        pergaminho(5, 15, "T$ 6.750"),
    ]),
    ("Outros Itens de Uso Único", [  # quadros avulsos: itens mágicos que se gastam ao usar
        ("Pena de Fênix~ressuscita uma criatura", "BE78", "T$ 5.000",
         "Com a pena empunhada, gaste uma ação completa para consumi-la e ressuscitar uma criatura que esteja tocando, "
         "como no poder Dom da Ressurreição (Tormenta20, p. 133).\n\n"
         "Raríssima: só dá para arrancá-la no instante em que uma fênix se sacrifica, antes que o fogo consuma o corpo, "
         "a não ser que a própria fênix a ofereça. O preço pode chegar a T$ 5.000, e vendê-la é sacrilégio para os "
         "devotos de Thyatis."),
        ("Semente Rubra~cura 10d8+10 PV", "AM59", "T$ 3.600",
         "Alimento mágico: uma baga que só se acha em áreas de Tormenta. Quem a come cura 10d8+10 PV e deixa de estar "
         "enjoado, envenenado, exausto, fatigado e fraco, mas fica debilitado até o fim do seu próximo turno.\n\n"
         "Quase nunca está à venda, e o preço pode chegar a T$ 3.600."),
    ]),
], sort=False)

# ---------------------------------------------------------------- ITENS MÁGICOS ESPECÍFICOS
MEN, MED, MAI = "Itens Menores — CD 30", "Itens Médios — CD 40", "Itens Maiores — CD 50"
CATS = (MEN, MED, MAI)
ITENS = {t: {c: [] for c in CATS} for t in ("mag-armas", "mag-armaduras", "mag-esotericos", "mag-acessorios")}


def add(tabela, cat, *rows):
    ITENS[tabela][cat].extend(rows)


# ======================== LIVRO BÁSICO (p. 336–345)
# "Todas as armas e armaduras específicas deste livro são itens maiores" (LB334).
add("mag-armas", MAI,
    ("Arco do Poder", "LB336", "T$ 90.000", "Arco longo formidável que cria flechas de energia",
     "O arco do poder conta como um arco longo formidável, mas parece apenas o corpo de um arco — não tem corda e não aceita flechas. Contudo, quando você o empunha e faz o gesto de puxar a corda inexistente, o arco cria uma corda e uma flecha de energia dourada. O arco do poder é capaz de ler suas intenções, produzindo diferentes tipos de flechas energéticas a sua escolha.\n\n"
     "• Flecha Normal. 3d8 pontos de dano de essência.\n\n"
     "• Flecha Piedosa. 4d8 pontos de dano de essência não letal.\n\n"
     "• Flecha Explosiva. 3d6 pontos de dano de fogo no alvo e em todas as criaturas adjacentes a ele. Essas têm direito a um teste de Reflexos (CD Des) para reduzir o dano à metade.\n\n"
     "• Flecha-Rede. Não causa dano, mas deixa a vítima agarrada por uma rede de energia. A criatura pode se soltar passando em um teste de Força ou Acrobacia (CD 25). A rede se dissipa quando a criatura se solta ou no fim da cena."),
    ("Avalanche", "LB337", "T$ 140.000", "Tempestade de gelo; redução de fogo 10",
     "Este machado de guerra de gelo eterno congelante formidável fornece redução de fogo 10. Você pode gastar uma ação padrão e 6 PM para brandi-lo acima de sua cabeça e invocar uma tempestade de gelo que afeta alcance curto ao seu redor. Criaturas na área recebem camuflagem leve e sofrem 3d6 pontos de dano de impacto e 3d6 pontos de frio por rodada. Você não sofre os efeitos nocivos da tempestade (o dano e a chance de falha pela camuflagem) e pode gastar 1 PM no início de cada um de seus turnos para mantê-la."),
    ("Azagaia dos Relâmpagos", "LB337", "T$ 30.000", "Vira um Relâmpago de 8d6 ao ser arremessada",
     "Quando arremessada, esta azagaia se transforma em um Relâmpago (8d6 de dano de eletricidade numa linha com alcance médio; CD For ou Des a sua escolha). Quando atinge o fim do alcance ela volta a ser uma azagaia e volta para você no fim do turno."),
    ("Besta Explosiva", "LB337", "T$ 100.000", "Transforma o virote em Bola de Fogo",
     "Esta besta pesada formidável é feita de madeira escurecida, similar a carvão. Quando usa uma besta explosiva, você pode gastar 3 PM para transformar o virote disparado por ela em uma Bola de Fogo. Você pode mirar esta Bola de Fogo em uma criatura ou em um ponto em alcance médio.\n\n"
     "No primeiro caso, faça um ataque contra o alvo. Se acertar, ele sofre o dano do disparo mais 6d6 de fogo. Além disso, todas as criaturas a até 6m do alvo sofrem 6d6 pontos de dano de fogo (Ref CD Des reduz à metade). Porém, se o ataque errar, o virote se desfaz em uma nuvem de cinzas inofensivas.\n\n"
     "No segundo caso, ela funciona como a magia de mesmo nome. Nenhum teste de ataque é necessário e todas as criaturas a 6m do ponto escolhido sofrem 6d6 pontos de dano de fogo (Ref reduz à metade)."),
    ("Cajado da Destruição", "LB337", "T$ 60.000", "Cajado arcano; magias de dano +1 por dado",
     "Este bordão formidável escuro e reforçado com ponteiras de metal é procurado por conjuradores de batalha. Conta como um cajado arcano. Além dos benefícios desse esotérico, quando você lança uma magia de dano, ela causa +1 ponto de dano por dado."),
    ("Cajado da Vida", "LB337", "T$ 60.000", "Cajado para magias divinas; cura +2 por dado",
     "Este bordão formidável branco com runas prateadas é valorizado por curandeiros. Conta como um cajado arcano, mas afeta magias divinas. Além disso, quando você lança uma magia de cura, ela cura +2 pontos de vida por dado."),
    ("Cajado do Poder", "LB337", "T$ 180.000", "Magias arcanas –1 PM e CD +3",
     "Este bordão defensor magnífico tem cabo reto e liso, com uma joia cintilante na ponta. Conta como um cajado arcano. Além dos benefícios desse esotérico, o custo de suas magias arcanas diminui em –1 PM (cumulativo com Mestre em Escola) e a CD para resistir a elas aumenta em +2 (para um aumento total de +3)."),
    ("Espada Baronial", "LB337", "T$ 30.000", "Ataque e dano de +1 a +4",
     "Esta espada longa de guarda reta fornece +1 em testes de ataque e rolagens de dano. Este bônus aumenta em +1 se você possuir um código de conduta (de honra, do herói...), for devoto de Khalmyr ou for treinado em Nobreza. Os bônus são cumulativos — um personagem com um código de conduta, devoto de Khalmyr e treinado em Nobreza recebe +4 em ataque e dano."),
    ("Espada Sortuda", "LB337", "T$ 110.000", "+2 em resistências; rola testes de novo",
     "Esta espada curta formidável é cravejada de brilhantes. Você recebe +2 nos testes de resistência e, quando faz um teste, pode gastar 3 PM para rolá-lo novamente. Se possuir o poder Sortudo, em vez disso seu custo diminui em –1 PM."),
    ("Florete Fugaz", "LB337", "T$ 50.000", "Ataque adicional após um crítico",
     "Este florete formidável tem o cabo e a guarda trabalhados com prata e pedrarias. Quando usa a ação agredir, você pode gastar 1 PM. Se fizer isso e acertar um crítico no turno, pode fazer um ataque adicional contra a mesma criatura."),
    ("Lâmina da Luz", "LB338", "T$ 45.000", "Luz que ofusca inimigos",
     "De lâmina prateada e reluzente, esta espada bastarda formidável é concedida a cavaleiros da Luz de honra e virtude comprovadas. Você pode gastar uma ação de movimento e 2 PM para erguer a lâmina da luz acima de sua cabeça. Se fizer isso, ela irradia luz brilhante em alcance médio até o fim da cena. Todos os inimigos dentro da luz ficam ofuscados."),
    ("Lança Animalesca", "LB338", "T$ 45.000", "Bônus vale nas armas naturais",
     "Espinhos e folhas vivas brotam desta lança formidável. Se você usar a habilidade Forma Selvagem, aplica o bônus de +2 em ataque e dano da lança animalesca em suas armas naturais."),
    ("Língua do Deserto", "LB338", "T$ 90.000", "Lâmina de chamas; deixa inimigos desprevenidos",
     "Esta cimitarra formidável é originária do Deserto da Perdição. Você pode gastar uma ação de movimento e 1 PM para transformar a lâmina dela em chamas até o fim da cena. Nessa condição, o dano da arma aumenta em um passo e passa a ser do tipo fogo. Você pode gastar uma ação de movimento e 2 PM para fazer as chamas brilharem com muita força. Isso deixa os inimigos em alcance curto desprevenidos por uma rodada."),
    ("Maça do Terror", "LB338", "T$ 45.000", "Lança Amedrontar",
     "Esta maça formidável é feita com um osso e um crânio e permite que você lance a magia Amedrontar (CD For ou Car a sua escolha). Caso já conheça a magia, o custo para lançá-la diminui em –1 PM."),
    ("Machado Silvestre", "LB338", "T$ 70.000", "+1d8 de dano e Trespassar nos ermos",
     "O cabo e a lâmina deste machado de batalha formidável são cobertos de gravuras representando plantas e animais selvagens. Quando você usa o machado silvestre em um ambiente ermo e ao ar livre, causa +1d8 de dano e recebe o poder Trespassar. Caso já possua este poder, pode utilizá-lo sem pagar pontos de mana."),
    ("Martelo de Doherimm", "LB338", "T$ 70.000", "Nas mãos de um anão: arremesso e +1d8",
     "Este martelo de guerra formidável é feito de pedra e aço. Quando empunhado por um anão, adquire o encanto arremesso e aumenta seu dano em +1d8 (ou +2d8 se usado contra criaturas Grandes ou maiores)."),
    ("Punhal Sszzaazita", "LB338", "T$ 100.000", "Disfarça-se de objeto inofensivo",
     "Esta adaga assassina formidável venenosa tem lâmina negra e ondulada. Você pode gastar uma ação padrão e 2 PM para transformar o punhal sszzaazita em um objeto inofensivo de tamanho similar, como uma colher ou pena. Nenhuma magia é capaz de detectar essa transformação. Transformar o punhal em arma é uma ação livre."),
    ("Vingadora Sagrada", "LB338", "T$ 200.000", "Paladino: ataque e dano +5",
     "Esta espada longa formidável revela todo o seu poder apenas quando empunhada por um paladino. Se você for um paladino, recebe +5 em testes de ataque e rolagens de dano, o custo de seu Golpe Divino é reduzido em –1 PM e você e seus aliados em alcance curto recebem resistência a magia +5."),
)

add("mag-armaduras", MAI,
    ("Armadura da Luz", "LB340", "T$ 150.000", "Redução de dano igual ao Carisma",
     "Esta armadura completa banhada a ouro reforçada guardiã zelosa possui o símbolo de Khalmyr gravado no peitoral. Se você possuir um código de conduta (de honra, do herói...) ou for devoto de uma divindade que canaliza apenas energia positiva, recebe redução de dano igual ao seu Carisma."),
    ("Baluarte Anão", "LB340", "T$ 50.000", "RD 10 se não se deslocar",
     "Esta armadura completa reforçada defensora de adamante fornece proteção sem igual. Se você não se deslocar em seu turno, a RD que ela fornece aumenta para 10 até seu próximo turno."),
    ("Carapaça Demoníaca", "LB340", "T$ 63.000", "+1d8 de trevas em ataques corpo a corpo",
     "Esta armadura completa macabra reforçada guardiã é forjada para fazer com que o usuário pareça um demônio — o elmo tem o formato de uma cabeça demoníaca com chifres e o usuário enxerga através da boca aberta e repleta de dentes. Se você for devoto de uma divindade que canaliza apenas energia negativa, os seus ataques corpo a corpo causam +1d8 de dano de trevas."),
    ("Cota Élfica", "LB340", "T$ 30.000", "Aplica Destreza na Defesa",
     "Composta de anéis finíssimos, esta cota de malha defensora de mitral parece ser feita de seda. Ela permite que você aplique sua Destreza na Defesa como se fosse uma armadura leve."),
    ("Couraça do Comando", "LB340", "T$ 45.000", "+1 em Carisma; Comandar fornece +2",
     "Esta couraça banhada a ouro sob medida defensora irradia uma aura de autoridade. Você recebe +1 em Carisma. Se usar o poder Comandar, o bônus fornecido aumenta para +2."),
    ("Couro de Monstro", "LB340", "T$ 36.000", "+2d6 de dano em Ataque Poderoso e investida",
     "Usado por chefes bárbaros das Montanhas Sanguinárias, este gibão de peles defensor é feito do couro de monstros, como basiliscos e serpes. Se você usar o poder Ataque Poderoso ou fizer uma investida, recebe um bônus de +2d6 nas rolagens de dano."),
    ("Loriga do Centurião", "LB340", "T$ 45.000", "+2d6 de fogo ao liderar",
     "Esta loriga segmentada defensora é dourada com detalhes em vermelho e possui o símbolo de Tauron, antigo Deus da Força, gravado no peitoral. Se estiver liderando uma ou mais criaturas (em termos de jogo, se estiver usando o poder Comandar ou similar), seus ataques corpo a corpo causam +2d6 de fogo."),
    ("Manto da Noite", "LB340", "T$ 45.000", "Furtividade sem penalidade ao se mover",
     "Este couro batido ajustado defensor sombrio é negro com partes metálicas foscas. Quando usa esta armadura, você não sofre penalidade em testes de Furtividade por se mover em seu deslocamento normal e a penalidade que você sofre em testes de Furtividade por atacar diminui para –10."),
    ("Escudo de Azgher", "LB340", "T$ 140.000", "Cone de luz: Visão da Verdade e 6d6 de fogo",
     "Este escudo pesado guardião é forjado na forma de um sol estilizado. Você pode gastar uma ação padrão e 10 PM para fazê-lo emitir uma luz brilhante e quente num cone com alcance curto. A luz gera os efeitos da magia Visão da Verdade e causa 6d6 pontos de dano de fogo em todos os seus inimigos (mortos-vivos e criaturas vulneráveis a luz solar sofrem 6d8 pontos de dano). Você pode gastar 1 PM no início de cada um de seus turnos para manter a luz."),
    ("Escudo do Conjurador", "LB340", "T$ 45.000", "Guarda uma magia para ler como pergaminho",
     "Este escudo leve defensor tem uma pequena tira de couro na parte interna, sobre a qual um conjurador pode lançar uma magia. A magia não surte efeito na hora; em vez disso, fica inscrita na tira. A tira pode então ser lida como um pergaminho, descarregando a magia em seus alvos/área. Uma vez que a magia seja descarregada, outra pode ser armazenada."),
    ("Escudo do Eclipse", "LB340", "T$ 70.000", "Redução de trevas 10; lança Escuridão",
     "Este escudo pesado defensor é completamente negro e parece absorver a luz. Ele fornece redução de trevas 10 e causa +1d8 de dano de trevas num ataque. Além disso, você pode gastar uma ação de movimento e 2 PM para lançar Escuridão."),
    ("Escudo Espinhoso", "LB340", "T$ 50.000", "Dispara espinhos (1d10+2)",
     "Este escudo pesado defensor é coberto de espinhos. Você pode gastar uma ação de movimento e 2 PM para disparar um espinho em um alvo em alcance curto. O espinho acerta automaticamente e causa 1d10+2 pontos de dano de perfuração."),
    ("Escudo do Leão", "LB340", "T$ 50.000", "Morde uma criatura adjacente (2d6+2)",
     "Este escudo pesado defensor é forjado como uma cabeça de leão rugindo. Uma vez por rodada, você pode gastar 2 PM para fazer a cabeça criar vida e morder uma criatura adjacente. A mordida acerta automaticamente e causa 2d6+2 pontos de dano de perfuração."),
)

add("mag-acessorios", MEN,  # Tabela 8-13
    ("Anel do Sustento", "LB342", "T$ 3.000", "Dispensa comida e quase todo o sono",
     "Você não precisa comer ou beber e precisa dormir apenas duas horas por noite para descansar. Os efeitos do anel só se ativam após uma semana de uso."),
    ("Bainha Mágica", "LB342", "T$ 3.000", "Arma Mágica sem custo",
     "Esta bainha de couro curtido e prata muda de tamanho para acomodar qualquer arma corpo a corpo. Você pode lançar Arma Mágica em qualquer arma na bainha sem pagar seu custo em PM."),
    ("Corda da Escalada", "LB343", "T$ 3.000", "Move-se e se prende sob comando",
     "Esta corda de 15m é bastante fina, mas forte o suficiente para suportar até seis criaturas Médias (ou 120 espaços). Com um comando (uma ação de movimento), a corda se move em qualquer direção (incluindo para cima) a 3m por rodada, fixando-se firmemente onde você quiser. Ela pode se desamarrar e voltar da mesma forma."),
    ("Ferraduras da Velocidade", "LB344", "T$ 3.000", "Montaria com +3m de deslocamento",
     "Este conjunto de ferraduras pode ser fixado nos cascos de um cavalo (ou outro parceiro montaria, a critério do mestre) para aumentar seu deslocamento em +3m."),
    ("Garrafa da Fumaça Eterna", "LB344", "T$ 3.000", "Névoa sem custo",
     "Você pode abrir a tampa desta ânfora de metal para lançar a magia Névoa sem pagar seu custo em PM. A fumaça persiste até a garrafa ser tampada. Após isso, dissipa-se no fim da cena (ou após 4 rodadas, sob vento forte, ou 1 rodada, sob um vendaval)."),
    ("Gema da Luminosidade", "LB344", "T$ 3.000", "Luz de tocha ou raio que cega",
     "Este cristal tem a aparência de um longo prisma. Com um comando, emite luz equivalente a uma tocha ou então um raio brilhante, que deixa uma criatura em alcance curto cega por 1d4 rodadas (Fort CD Car evita)."),
    ("Manto Élfico", "LB345", "T$ 3.000", "+5 em Furtividade",
     "Indistinguível de um manto cinza comum. Entretanto, quando usado com o capuz cobrindo o rosto, fornece +5 em Furtividade."),
    ("Mochila de Carga", "LB345", "T$ 3.000", "+10 espaços de carga",
     "Este item, que parece uma simples mochila de pano, está na verdade ligado a um espaço interdimensional — fazendo com que seja maior por dentro do que por fora. A mochila de carga aumenta sua capacidade de carga em 10 espaços (ela própria não gasta um espaço). Se a mochila for rasgada, os objetos em seu interior são destruídos. Criaturas vivas colocadas no interior da mochila podem sobreviver até 10 minutos, mas depois disso ficarão sem ar."),
    ("Brincos da Sagacidade", "LB342", "T$ 4.500", "+1 em Inteligência",
     "Este par de brincos de safira aguça o raciocínio. Você recebe +1 em Inteligência (somente após um dia de uso)."),
    ("Luvas da Delicadeza", "LB344", "T$ 4.500", "+1 em Destreza",
     "Estas luvas de tecido fino permitem manipulação delicada. Você recebe +1 em Destreza (somente após um dia de uso)."),
    ("Manoplas da Força do Ogro", "LB344", "T$ 4.500", "+1 em Força",
     "Este par de luvas é feito de couro grosso com rebites de ferro. Você recebe +1 em Força (somente após um dia de uso)."),
    ("Manto da Resistência", "LB344", "T$ 4.500", "+2 em testes de resistência",
     "Este manto de tecido grosso e pesado protege seu usuário. Você recebe +2 em testes de resistência."),
    ("Manto do Fascínio", "LB344", "T$ 4.500", "+1 em Carisma",
     "Este manto de veludo possui bordados de ouro. Você recebe +1 em Carisma (somente após um dia de uso)."),
    ("Pingente da Sensatez", "LB345", "T$ 4.500", "+1 em Sabedoria",
     "Esta pequena pérola com uma corrente leve é usada como um colar. Você recebe +1 em Sabedoria (somente após um dia de uso)."),
    ("Torque do Vigor", "LB345", "T$ 4.500", "+1 em Constituição",
     "O acabamento deste colar ou bracelete remete a um animal poderoso, como um urso ou lobo. Você recebe +1 em Constituição (somente após um dia de uso)."),
    ("Chapéu do Disfarce", "LB343", "T$ 6.000", "Disfarce Ilusório sem custo",
     "Você pode lançar Disfarce Ilusório (CD Car), com o aprimoramento que inclui odores e sensações e muda o bônus em Enganação para disfarces para +20, sem pagar seu custo em PM. Você não pode usar outros aprimoramentos. Como parte do disfarce, o chapéu pode mudar para um elmo, faixa, tiara, gorro, touca e assim por diante."),
    ("Flauta Fantasma", "LB344", "T$ 6.000", "Esculpir Sons sem custo",
     "Se for treinado em Atuação, você pode lançar Esculpir Sons (CD Car) sem pagar seu custo em PM."),
    ("Lanterna da Revelação", "LB344", "T$ 6.000", "Revela criaturas e objetos invisíveis",
     "Este item funciona como um lampião normal, mas sua luz revela todas as criaturas e objetos invisíveis no alcance."),
    ("Anel da Proteção", "LB342", "T$ 9.000", "+2 na Defesa",
     "Este anel desvia ataques contra seu usuário. Você recebe +2 de Defesa."),
    ("Anel do Escudo Mental", "LB342", "T$ 9.000", "Imunidade a adivinhação",
     "Você recebe imunidade a magias de adivinhação."),
    ("Pingente da Saúde", "LB345", "T$ 9.000", "Imunidade a doenças e venenos",
     "O usuário desta joia verde em um cordão de prata recebe imunidade a doenças e venenos. Os efeitos só se ativam após uma semana de uso."),
)

add("mag-acessorios", MED,  # Tabela 8-14
    ("Anel de Telecinesia", "LB342", "T$ 10.500", "Lança Telecinesia",
     "Você pode lançar Telecinesia (CD Int). Caso já conheça a magia, o custo para lançá-la diminui em –1 PM."),
    ("Bola de Cristal", "LB342", "T$ 10.500", "Vidência",
     "Esta pequena esfera revela pessoas e lugares distantes. Olhar através dela é uma ação completa e gera a magia Vidência (CD Sab)."),
    ("Caveira Maldita", "LB343", "T$ 10.500", "Efeito de Profanar",
     "Esta pedra esculpida em formato de crânio gera o efeito da magia Profanar, com o crânio como ponto de origem. Mortos-vivos e devotos de deuses que canalizam apenas energia negativa na área de efeito recebem +2 em testes e Defesa."),
    ("Botas Aladas", "LB342", "T$ 15.000", "Voo 12m",
     "Você pode gastar 2 PM para fazer asas brotarem dos calcanhares destas botas e receber deslocamento de voo 12m por uma rodada. Você pode gastar 1 PM no início de cada um de seus turnos para manter esse efeito."),
    ("Braceletes de Bronze", "LB342", "T$ 16.500", "+4 na Defesa (não com armadura)",
     "Estes braceletes geram um campo de força invisível, porém tangível. Você recebe +4 na Defesa, cumulativo com outros itens mágicos, mas não com armaduras."),
    ("Anel da Energia", "LB342", "T$ 21.000", "+5 PM",
     "Você recebe +5 PM (somente após um dia de uso)."),
    ("Anel da Vitalidade", "LB342", "T$ 21.000", "+10 PV",
     "Você recebe +10 PV (somente após um dia de uso)."),
    ("Anel de Invisibilidade", "LB342", "T$ 21.000", "Invisibilidade",
     "Ao colocar este anel de prata, você fica sob efeito de Invisibilidade. O efeito termina se você fizer um ataque ou lançar uma magia ofensiva, mas você pode tirar e recolocar o anel (uma ação padrão) para que ele volte a funcionar."),
    ("Braçadeiras do Arqueiro", "LB342", "T$ 21.000", "+2 no dano à distância",
     "Você recebe +2 em rolagens de dano com armas de ataque à distância (cumulativo com outros itens)."),
    ("Brincos de Marah", "LB343", "T$ 21.000", "O primeiro atacante da cena perde a ação",
     "Este par de brincos brancos é abençoado pela Deusa da Paz. A primeira criatura que o atacar em uma cena deve fazer um teste de Vontade (CD Car). Se falhar, perderá a ação. Se você atacar uma criatura, o efeito dos brincos é cancelado por um dia. Se você possuir Aparência Inofensiva (ou um poder similar) os efeitos acumulam, afetando as duas primeiras criaturas que o atacarem em uma cena."),
    ("Faixas do Pugilista", "LB344", "T$ 21.000", "+2 em ataque e dano desarmado",
     "Estas faixas surradas são amarradas nos punhos, nos braços ou na testa. Você recebe +2 em testes de ataque e rolagens de dano com ataques desarmados (cumulativo com outros itens)."),
    ("Manto da Aranha", "LB344", "T$ 21.000", "Escalada, imunidade a teias e Teia",
     "Este manto é feito de seda negra com fios de prata bordados. Você recebe deslocamento de escalada igual ao seu deslocamento terrestre, +5 em testes de resistência contra venenos e imunidade a teias mundanas ou mágicas. Além disso, pode lançar Teia (CD Des). Caso já conheça a magia, o custo para lançá-la diminui em –1 PM."),
    ("Vassoura Voadora", "LB345", "T$ 21.000", "Voo para duas pessoas",
     "Como um tapete voador, mas pode carregar duas pessoas (ou 40 espaços)."),
    ("Símbolo Abençoado", "LB345", "T$ 21.000", "Magias divinas –1 PM",
     "Conta como um símbolo sagrado. Se você for devoto do deus, o custo de suas magias divinas diminui em –1 PM (cumulativo com o poder Símbolo Sagrado Energizado). Apenas devotos desse deus podem fabricar um símbolo abençoado."),
    ("Amuleto da Robustez", "LB342", "T$ 25.500", "+2 em Constituição",
     "Este disco com corrente de ouro é usado como um colar. Você recebe +2 em Constituição (somente após um dia de uso)."),
    ("Botas Velozes", "LB342", "T$ 25.500", "+3m de deslocamento e Velocidade",
     "Você recebe +3m em seu deslocamento e pode lançar Velocidade (apenas sobre você mesmo)."),
    ("Cinto da Força do Gigante", "LB343", "T$ 25.500", "+2 em Força",
     "Este cinto largo é feito de couro com rebites de ferro. Você recebe +2 em Força (somente após um dia de uso)."),
    ("Coroa Majestosa", "LB344", "T$ 25.500", "+2 em Carisma",
     "Esta coroa de ouro possui dezenas de pedras preciosas. Você recebe +2 em Carisma (somente após um dia de uso)."),
    ("Estola da Serenidade", "LB344", "T$ 25.500", "+2 em Sabedoria",
     "Esta faixa de pano com inscrições mágicas é usada sobre a nuca, com as duas extremidades caindo na frente do corpo. Você recebe +2 em Sabedoria (somente após um dia de uso)."),
    ("Manto do Morcego", "LB344", "T$ 25.500", "+5 em Furtividade; vira morcego",
     "Este manto marrom escuro ou negro fornece +5 em Furtividade e permite que você fique pendurado de ponta-cabeça no teto, como um morcego. Além disso, você pode gastar uma ação padrão para segurar as pontas do manto e se transformar em um morcego. Seu tamanho muda para Minúsculo e você recebe deslocamento de voo 12m e uma arma natural de mordida (dano 1d4, perfuração). Em outros aspectos, isso funciona como a Forma Selvagem do druida. Você só pode se transformar em morcego à noite ou em ambientes escuros."),
    ("Pulseiras da Celeridade", "LB345", "T$ 25.500", "+2 em Destreza",
     "Esta pulseira de platina aguça todos os seus movimentos. Você recebe +2 em Destreza (somente após um dia de uso)."),
    ("Tiara da Sapiência", "LB345", "T$ 25.500", "+2 em Inteligência",
     "Esta tiara delicada possui uma gema que descansa sobre a testa. Você recebe +2 em Inteligência (somente após um dia de uso)."),
)

add("mag-acessorios", MAI,  # Tabela 8-15
    ("Elmo do Teletransporte", "LB344", "T$ 30.000", "Salto Dimensional e Teletransporte",
     "Você pode lançar Salto Dimensional e Teletransporte, mas apenas em você mesmo. Caso já conheça as magias, o custo para lançá-las diminui em –1 PM."),
    ("Gema da Telepatia", "LB344", "T$ 30.000", "Compreensão e Enfeitiçar sem custo",
     "Você pode lançar Compreensão e Enfeitiçar (CD Car) sem pagar seu custo em PM."),
    ("Gema Elemental", "LB344", "T$ 30.000", "Conjurar Elemental sem custo",
     "Você pode lançar Conjurar Elemental sem pagar seu custo em PM."),
    ("Manual da Saúde Corporal", "LB345", "T$ 30.000", "+1 permanente em Constituição",
     "Este tomo volumoso contém exercícios de resistência e dietas saudáveis, mas suas palavras trazem um poderoso efeito mágico. Funciona como um Manual do Bom Exercício, mas fornece +1 de Constituição."),
    ("Manual do Bom Exercício", "LB345", "T$ 30.000", "+1 permanente em Força",
     "Este tomo volumoso contém exercícios de musculação, mas escondido entre as palavras há um poderoso efeito mágico. Ler o livro leva uma semana e aumenta seu valor de Força em +1 permanentemente (o atributo só pode ser aumentado uma vez com um Manual). Assim que o livro é lido, a magia desaparece de suas páginas e ele se torna um item mundano."),
    ("Manual dos Movimentos Precisos", "LB345", "T$ 30.000", "+1 permanente em Destreza",
     "Este tomo volumoso descreve exercícios de coordenação e equilíbrio, mas mesclado às palavras há um poderoso efeito mágico. Funciona como um Manual do Bom Exercício, mas fornece +1 de Destreza."),
    ("Medalhão de Lena", "LB345", "T$ 30.000", "Cura 100 PV ao cair a 0 PV",
     "Quando você é reduzido a 0 ou menos PV, esta joia emite uma explosão de energia positiva que cura 100 PV (antes que você caia). Este poder só se ativa uma vez por dia."),
    ("Tomo da Compreensão", "LB345", "T$ 30.000", "+1 permanente em Sabedoria",
     "Este livro volumoso contém ensinamentos para tornar o leitor mais centrado e aguçar sua percepção, mas também possui um poderoso efeito mágico. Funciona como um Manual do Bom Exercício, mas fornece +1 de Sabedoria."),
    ("Tomo da Liderança e Influência", "LB345", "T$ 30.000", "+1 permanente em Carisma",
     "Este livro de encadernação luxuosa contém instruções detalhadas para convencer e inspirar os demais, mas as páginas escondem um poderoso efeito mágico. Funciona como um Manual do Bom Exercício, mas fornece +1 de Carisma."),
    ("Tomo dos Grandes Pensamentos", "LB345", "T$ 30.000", "+1 permanente em Inteligência",
     "Este livro pesado contém exercícios para aprimorar o raciocínio e a memória, mas mesclado às palavras há um poderoso efeito mágico. Funciona como um Manual do Bom Exercício, mas fornece +1 de Inteligência."),
    ("Anel Refletor", "LB342", "T$ 51.000", "Reflete magias",
     "Este aro de platina é poderoso contra conjuradores. Uma vez por rodada, quando você é alvo de uma magia, pode gastar PM igual ao custo dela para refleti-la de volta ao seu conjurador. As características da magia (efeitos, CD...) se mantêm, mas você toma qualquer decisão exigida por ela."),
    ("Cinto do Campeão", "LB343", "T$ 51.000", "+1 em Força e a habilidade Briga",
     "Este cinturão de ouro é cravejado de joias e possui gravuras de gladiadores e pugilistas minotauros. Você recebe +1 em Força e a habilidade Briga (veja a página 76; somente após um dia de uso). Caso já a possua, seu dano desarmado será calculado como se você possuísse quatro níveis de lutador a mais (máximo 2d12). Por fim, caso possua o poder Torcida, o bônus que você recebe por ele aumenta para +3. Estes cintos eram dados aos vencedores dos jogos gladiatoriais do Império de Tauron. A cada ano, diversos combatentes de Arton viajavam a Tiberus para competir e ter uma chance de ganhar um destes itens."),
    ("Colar Guardião", "LB343", "T$ 51.000", "+5 na Defesa",
     "Este diamante lapidado preso em uma corrente de platina deflete ataques contra seu usuário. Você recebe +5 na Defesa."),
    ("Estatueta Animista", "LB344", "T$ 51.000", "Vira um parceiro veterano",
     "Esta estatueta de pedra é esculpida na forma de um animal. Quando é atirada no chão e a palavra de comando é proferida, transforma-se no animal correspondente. O animal fornece os benefícios de um parceiro veterano até o fim da cena, quando então volta à sua forma de estatueta. O tipo de parceiro é definido pelo animal: raposa (ajudante; perícias definidas na fabricação do item), onça (assassino), águia (atirador), lobo (combatente), leão (fortão) ou urso (guardião)."),
    ("Anel da Liberdade", "LB342", "T$ 60.000", "Libertação permanente",
     "Forjado em ouro, este anel é uma relíquia da Igreja de Valkaria. Você fica permanentemente sob efeito de Libertação."),
    ("Tapete Voador", "LB345", "T$ 60.000", "Voo 12m para seis criaturas",
     "Com um comando, este tapete flutua, fornecendo deslocamento de voo 12m. O tapete tem 3m x 3m e pode carregar seis criaturas Médias (ou 120 espaços). Se você estiver em alcance longo do tapete, pode comandar o voo dele."),
    ("Braceletes de Ouro", "LB342", "T$ 64.500", "+8 na Defesa (não com armadura)",
     "Como braceletes de bronze, mas fornece +8 na Defesa, não cumulativo com braceletes de bronze."),
    ("Espelho da Oposição", "LB344", "T$ 75.000", "Cria uma cópia hostil de quem se olha",
     "Este item lembra um espelho normal com cerca de 1m de comprimento e 1,5m de altura. Pode ser fixado em qualquer superfície e ativado (ou desativado) com um comando. Quando uma criatura observa seu reflexo, o espelho cria uma cópia sua, com as mesmas habilidades e equipamento. A duplicata ataca a criatura original; quando um dos dois é derrotado, a duplicata e seus itens desaparecem."),
    ("Robe do Arquimago", "LB345", "T$ 90.000", "Defesa e resistências para conjuradores arcanos",
     "Este traje pesado alinha-se com as energias arcanas emitidas por seu usuário para gerar um campo protetor. Se você for um conjurador arcano, recebe um bônus na Defesa igual a 5 + o círculo de magia mais alto que puder lançar e um bônus em testes de resistência igual à metade do bônus na Defesa. Assim, um arcanista de 9º nível (capaz de lançar magias de 3º círculo) recebe +8 na Defesa e +4 em testes de resistência."),
    ("Orbe das Tempestades", "LB345", "T$ 97.500", "Controlar o Clima e Fúria do Panteão",
     "Esta esfera de vidro com 20cm de diâmetro contém fumaça e raios em seu interior. Você pode lançar Controlar o Clima e Fúria do Panteão (CD Sab). Caso já conheça as magias, o custo para lançá-las diminui em –1 PM. Além disso, você e todos os seus aliados adjacentes ficam sob efeito de Suporte Ambiental."),
    ("Anel da Regeneração", "LB342", "T$ 150.000", "Cura Acelerada 5",
     "Você recebe Cura Acelerada 5 (somente após um dia de uso)."),
    ("Espelho do Aprisionamento", "LB344", "T$ 150.000", "Aprisiona quem vê o próprio reflexo",
     "Este item de cristal, com 1,5m de altura e moldura de metal, pode ser fixado em qualquer superfície e ativado (ou desativado) com um comando. Qualquer criatura que se aproxime a alcance curto do espelho do aprisionamento e enxergue seu próprio reflexo deve passar em um teste de Reflexos (CD Int) ou será transportada magicamente para um espaço extradimensional dentro do espelho, ficando presa ali. O tamanho da criatura não importa — mas construtos, mortos-vivos e objetos não podem ser transportados. Com um comando, é possível conversar com uma criatura presa no espelho ou libertá-la. Se o espelho for quebrado, todas as criaturas dentro dele são libertadas."),
)

# ======================== HERÓIS DE ARTON (p. 257–268; categorias das Tabelas 3-9 a 3-12)
add("mag-armas", MED,
    ("Adaga da Bruma", "HA257", "T$ 27.000", "Fica invisível por 1 rodada ao acertar",
     "Esta lâmina fina, que parece estar sempre envolta em névoa suave, é uma adaga formidável. Se acertar um ataque com esta arma, você pode gastar 2 PM para se tornar invisível por 1 rodada."),
    ("Arco das Sombras", "HA257", "T$ 27.000", "Cega o alvo",
     "Feito de madeira negra e fosca, que dizem provir do Reino de Tenebra, este arco curto sombrio parece absorver a luz ao redor. Quando ataca com esta arma, você pode gastar 2 PM. Se fizer isso e acertar o ataque, o alvo fica cego por 1 rodada (Fort CD Des evita)."),
    ("Arco do Crepúsculo", "HA257", "T$ 22.500", "Ofusca o alvo",
     "Um arco longo formidável que muda de cor conforme o sol se põe. Quando ataca com esta arma, você pode gastar 1 PM. Se fizer isso e acertar o ataque, o alvo fica ofuscado por 1d4 rodadas."),
    ("Florete do Vendaval", "HA258", "T$ 27.000", "Voo 12m por 2 rodadas",
     "Um florete leve formidável de mitral, ornamentado com penas e linhas suaves. Você pode gastar 3 PM para ganhar deslocamento de voo 12m por 2 rodadas. Durante esse tempo, você recebe +5 na Defesa contra ataques à distância."),
    ("Machado da Natureza", "HA258", "T$ 22.500", "Recupera 1d12+1 PV no crítico",
     "Este machado de batalha preciso formidável tem aparência rústica, coberto por musgos e vinhas. Sempre que você faz um acerto crítico com ele, recupera 1d12+1 PV."),
    ("Martelo do Titã", "HA258", "T$ 22.500", "Empurra o alvo 6m no crítico",
     "Este martelo de guerra formidável, feito de rochas negras e pesadas, tem aparência robusta. Sempre que você faz um acerto crítico com ele, pode gastar 2 PM para empurrar o alvo 6m para trás."),
)
add("mag-armas", MAI,
    ("Azagaia Fantasma", "HA257", "T$ 30.000", "Ignora RD e volta para você",
     "Esta azagaia caçadora é feita de um material transparente como cristal. Quando a arremessa, você pode gastar 1 PM para que ela ignore a RD do alvo. Ela volta para você no fim do turno."),
    ("Besta Estelar", "HA257", "T$ 30.000", "Projétil que fascina em área",
     "Incrustada com gemas que brilham como estrelas, esta é uma besta leve cravejada de gemas formidável. Você pode gastar 3 PM para disparar um projétil mágico que não causa dano, mas emite luzes coloridas, deixando inimigos em um raio de 9m do ponto de impacto fascinados por 1d4 rodadas (Von CD Des evita)."),
    ("Clava de Lava", "HA257", "T$ 45.000", "Dano de fogo aumenta para +3d6",
     "Esta clava de madeira escura apresenta fendas que emitem calor e luz alaranjada. É uma clava maciça flamejante formidável; quando acerta um ataque com ela, você pode gastar 1 PM para aumentar o dano de fogo para +3d6."),
    ("Espada da Tempestade", "HA257", "T$ 45.000", "Atordoamento em área no crítico",
     "Esta espada longa precisa formidável trovejante possui uma lâmina azulada, gravada com runas que brilham raivosas durante tempestades. Quando faz um acerto crítico, você pode gastar 2 PM para estender o efeito de atordoamento do encanto trovejante a todas as criaturas a sua escolha em alcance curto."),
    ("Espada do Guardião", "HA257", "T$ 54.000", "RD 10 para você e aliados próximos",
     "Uma espada longa defensora formidável com um cabo robusto e inscrições rúnicas protetoras. Uma vez por rodada, você pode gastar 3 PM para criar uma barreira que fornece RD 10 a você e todos os aliados em um raio de 6m por 1 rodada."),
    ("Espada Solar", "HA257", "T$ 45.000", "Clarão que cega inimigos",
     "Esta espada bastarda magnífica emite uma luz dourada que aquece o entorno. Você pode gastar 3 PM para fazer a espada emitir um clarão que cega todos os inimigos em alcance curto por 1 rodada (Ref CD For ou Des evita)."),
    ("Lança da Fênix", "HA258", "T$ 100.000", "Renasce como uma fênix",
     "Esta lança flamejante magnífica tem a ponta forjada no formato de uma chama. Sempre que reduz um inimigo a 0 PV, você recupera 10 PV. Além disso, uma vez por cena, caso você seja reduzido a 0 PV, pode gastar 5 PM para renascer como uma fênix. Se fizer isso, você é reerguido com metade de seus PV totais e gera uma explosão que causa 10d6 pontos de dano de fogo em todas as demais criaturas em um raio de 9m."),
    ("Machado do Abismo", "HA258", "T$ 36.000", "Onda de 4d8 de essência que abala",
     "Este machado de lâmina dupla é feito de metal negro e emite um leve brilho púrpura. É um machado de batalha macabro formidável. Você pode gastar uma ação de movimento e 3 PM para invocar uma onda de energia abissal. Quando faz isso, criaturas a sua escolha em um raio de 9m sofrem 4d8 pontos de dano de essência e ficam abaladas por 1 rodada (Vontade CD For ou Des reduz o dano à metade e evita a condição)."),
    ("Machado do Vulcão", "HA258", "T$ 54.000", "Detonação de 3d10 de fogo",
     "Este machado de guerra maciço flamejante formidável tem textura vítrea, com magma rodopiando em seu interior. Você pode gastar uma ação de movimento e 3 PM para causar uma detonação vulcânica em um quadrado de 3m em alcance médio. Criaturas nessa área sofrem 3d10 pontos de dano de fogo e ficam em chamas (Ref CD For ou Des reduz à metade e evita a condição)."),
    ("Martelo da Terra", "HA258", "T$ 33.000", "Rachadura que derruba em linha",
     "Este martelo de guerra cravejado de gemas formidável de adamante é adornado com cristais brilhantes e gravuras de montanhas. Você pode gastar uma ação de movimento e 3 PM para invocar uma rachadura no solo, que percorre uma linha de 18m. Criaturas nessa área são tragadas pela rachadura de 1,5m de profundidade (Ref CD For ou Des evita). Uma criatura tragada fica caída e vulnerável até sair da rachadura, o que requer uma ação completa."),
    ("Punhal das Profundezas", "HA258", "T$ 36.000", "+3d6 de dano de ácido",
     "Uma adaga formidável curva feita de um material escuro e úmido, com cheiro de sal. Quando ataca com este punhal, você pode gastar 1 PM para causar +3d6 pontos de dano de ácido."),
)

add("mag-armaduras", MED,
    ("Cota da Serpente Marinha", "HA259", "T$ 27.000", "Natação 12m; Sopro das Uivantes",
     "Esta cota de malha ajustada guardiã azul-esverdeada é feita com escamas de monstros marinhos. Você recebe deslocamento de natação 12m e pode lançar Sopro das Uivantes (CD Sab). Caso já conheça essa magia, o custo para lançá-la diminui em –1 PM."),
    ("Escudo da Luz Estelar", "HA260", "T$ 27.000", "+5 em Percepção; lança Luz",
     "Este escudo leve defensor parece feito de cristal e brilha com a luz das estrelas. Você recebe +5 em Percepção. Além disso, pode lançar Luz e usar seus aprimoramentos como se tivesse acesso aos mesmos círculos de magia que um arcanista de seu nível (CD Int). Caso já conheça essa magia, o custo para lançá-la diminui em –1 PM."),
    ("Escudo da Natureza Viva", "HA260", "T$ 27.000", "+2 em Fortitude; Curar Ferimentos",
     "Este escudo leve defensor de madeira Tollon é feito de madeira viva e constantemente floresce com plantas. Você recebe +2 em Fortitude e pode lançar Curar Ferimentos (CD Sab). Caso já conheça essa magia, o custo para lançá-la diminui em –1 PM."),
    ("Escudo do Grifo", "HA260", "T$ 27.000", "RD 10 à distância; Sopro das Uivantes",
     "Este escudo pesado defensor é forjado no formato de uma asa gigante. Você recebe redução de dano 10 contra ataques à distância e pode lançar Sopro das Uivantes (CD Sab). Caso já conheça essa magia, o custo para lançá-la diminui em –1 PM."),
)
add("mag-armaduras", MAI,
    ("Armadura das Sombras Profundas", "HA259", "T$ 40.500", "Redução de luz 10; Invisibilidade",
     "Esta cota de malha sob medida defensora sombria negra e translúcida parece feita de pura escuridão. Você recebe redução de luz 10 e pode lançar Invisibilidade. Caso já conheça essa magia, o custo para lançá-la diminui em –1 PM."),
    ("Armadura do Dragão Ancião", "HA259", "T$ 100.000", "Redução de eletricidade, fogo e frio 10",
     "Esta armadura completa guardiã invulnerável feita de escamas douradas iridescentes é incrivelmente resistente. Você recebe redução de eletricidade, fogo e frio 10. Além disso, enquanto estiver com menos da metade dos seus pontos de vida, você pode emitir um rugido dracônico idêntico ao efeito de um item assustador (Tormenta20, p. 338)."),
    ("Armadura do Inverno Perene", "HA259", "T$ 40.500", "Gélido com 20 PV; Área Escorregadia",
     "Esta couraça defensora gélida de gelo eterno é coberta por névoa gelada. Quando você usa a habilidade ativada do encanto gélido, recebe 20 PV (em vez de 10). Além disso, pode lançar Área Escorregadia (CD Sab) como uma ação de movimento — o efeito assume a forma de uma fina camada de gelo escorregadio. Caso já conheça essa magia, o custo para lançá-la diminui em –1 PM."),
    ("Couraça do Guardião Celeste", "HA259", "T$ 54.000", "+1 em Carisma; cura de luz +1 por dado",
     "Esta couraça banhada a ouro defensora protetora é adornada com asas douradas no peitoral e nas ombreiras. Você recebe +1 em Carisma (somente após um dia de uso) e seus efeitos de cura de luz curam +1 PV por dado de cura."),
    ("Escudo da Ira Vulcânica", "HA260", "T$ 54.000", "Redução de fogo 10; Explosão de Chamas",
     "Feito de rocha vulcânica e gravado com runas de magma, este escudo pesado guardião fornece redução de fogo 10 e permite que você lance Explosão de Chamas como uma ação de movimento (Ref CD Car; se já puder lançar essa magia, sua área é dobrada)."),
    ("Escudo do Trovão", "HA260", "T$ 54.000", "Empurra adjacentes ao sofrer dano",
     "Este escudo pesado guardião de mitral é decorado com raios em alto-relevo. Sempre que você sofre dano de um ataque corpo a corpo, pode gastar 2 PM para liberar um estrondo sônico que empurra inimigos adjacentes 3m para trás (Fort CD Car evita)."),
)

add("mag-esotericos", MED,
    ("Cajado das Marés", "HA262", "T$ 27.000", "Natação 9m; redemoinho que empurra",
     "Este cajado arcano glacial é feito de coral azul e conchas. Você recebe deslocamento de natação 9m (se já possui deslocamento de natação, ele aumenta em +3m). Além disso, você pode gastar uma ação de movimento e 2 PM para conjurar um redemoinho que empurra todos os inimigos adjacentes 4,5m para longe de você (Ref CD Int evita)."),
)
add("mag-esotericos", MAI,
    ("Cálice Sagrado", "HA262", "T$ 150.000", "Magias divinas –2 PM e +1 por dado",
     "Este cálice pode ser luxuoso ou humilde — de ouro e adornado com gemas, ou de barro e feitio rústico —, conforme a divindade à qual foi consagrado. O custo de suas magias divinas diminui em –2 PM e todos os efeitos variáveis delas aumentam em +1 por dado."),
    ("Relógio do Arcanista", "HA262", "T$ 60.000", "Magia arcana como ação livre",
     "Este relógio de bolso com corpo de prata possui símbolos arcanos no lugar de números em seu mostrador, e permite manipular o tempo necessário para lançar magias arcanas. Quando lança uma magia arcana com execução de movimento, padrão ou completa, você pode gastar +4 PM para lançá-la como uma ação livre. Se você possuir o poder Magia Acelerada, em vez disso o custo para usá-lo diminui em –2 PM."),
    ("Varinha Milenar", "HA262", "T$ 200.000", "Magias arcanas com CD +4 e dano +1 passo",
     "Um esotérico ancestral, que já foi usado por diversos arquimagos ao longo da história artoniana… e absorveu um pouco do poder de cada um deles. A varinha milenar conta como uma varinha arcana, mas aumenta a CD para resistir a suas magias arcanas em +4 e aumenta todos os dados de dano de suas magias arcanas em um passo. É um item poderoso, mas exigente: se um inimigo passar em um teste de resistência contra uma magia sua, você perde 1 PV por PM gasto na magia."),
)

add("mag-acessorios", MEN,
    ("Algibeira Mordedora", "HA263", "T$ 1.000", "Morde quem tenta furtá-la (6d6)",
     "Possivelmente concebida por algum arcanista cansado de ser furtado por punguistas, esta bolsa transforma sua abertura em uma bocarra de dentes atrozes, travando mandíbulas poderosas na mão do infeliz que tenta acessar seu conteúdo sem permissão. Quando uma criatura faz um teste de Ladinagem para punga contra você, sofre 6d6 pontos de dano de corte e fica agarrada pela algibeira. Para se soltar, a criatura precisa gastar uma ação padrão e passar em um teste de Acrobacia (CD do item) — você pode liberar a criatura proferindo uma palavra de comando (uma ação livre)."),
    ("Algibeira Provedora", "HA263", "T$ 6.000", "Tira da bolsa um item mundano",
     "Esta bolsa de couro parece normal à primeira vista, mas tem uma conexão planar com o Reino de Nimb. Você pode gastar uma ação completa para enfiar sua mão na algibeira e procurar por um item mundano não superior que ocupe até 1 espaço. Role 1d20. Se rolar 6 ou mais, você encontra o item. Ele dura até se afastar a mais de 9m de você ou até você procurar outro item. Se rolar 5 ou menos, você sai de mãos vazias e a algibeira perde seus poderes por 1 dia. Se rolar 1 natural, a algibeira cria dentes, lhe dá uma mordida (causando 4d6 pontos de dano de corte) e desaparece em uma nuvem de purpurina!"),
    ("Amuleto da Visão Etérea", "HA263", "T$ 3.000", "Resistência a ilusões +5; Visão Mística",
     "Este amuleto de cristal translúcido é preso a uma corrente de prata e brilha quando exposto à luz. Você recebe resistência a ilusões +5 e pode lançar Visão Mística. Caso já conheça essa magia, pode lançá-la como uma ação livre."),
    ("Anel da Proteção Mental", "HA263", "T$ 9.000", "Resistência a efeitos mentais +5",
     "Este anel de platina contém uma pequena pedra lunar que brilha suavemente. Você recebe resistência a efeitos mentais +5."),
    ("Berço das Fadas", "HA263", "T$ 9.000", "Descanso confortável em qualquer lugar",
     "Este saco de dormir mágico é feito de tecido macio e aveludado, em um tom de azul profundo que lembra o céu noturno. Mesmo ao relento e sem um acampamento, oferece condição de descanso confortável. Além disso, enquanto está no saco de dormir, você é considerado sob efeito da magia Suporte Ambiental."),
    ("Chapéu dos Truques Infinitos", "HA264", "T$ 9.000", "Lança versões truque de magias de 1º círculo",
     "Esta cartola ornamentada com estrelas e luas permite conjurar uma variedade de efeitos mágicos menores. Você pode lançar livremente qualquer versão truque de qualquer magia de 1º círculo que ofereça esse aprimoramento, mesmo que não a conheça."),
    ("Cinto da Leveza Graciosa", "HA264", "T$ 9.000", "+5 em Acrobacia; Queda Suave",
     "Este cinto mágico reduz o peso do usuário, tornando-o mais ágil e permitindo saltos mais altos e movimentos mais suaves. Você recebe +5 em Acrobacia e está sempre sob o efeito básico de Queda Suave."),
    ("Cinturão do Trobo", "HA264", "T$ 3.000", "+5 para erguer peso; +5 espaços",
     "Este cinto de couro resistente aumenta a força do usuário para erguer peso. Você recebe +5 em testes de Atletismo para erguer peso e sua capacidade de carga aumenta em 5 espaços."),
    ("Corda da Resignação", "HA266", "T$ 7.500", "Amarra com +20 na CD para escapar",
     "Esta corda feita de fibras mágicas possui um feitiço de aprisionamento. Quando é usada para amarrar alguém, a CD do teste de Acrobacia para escapar aumenta em +20. Além disso, uma vítima amarrada tem sua força de vontade drenada, e fica alquebrada e esmorecida."),
    ("Cristal da Voz Silenciosa", "HA266", "T$ 9.000", "Fala só para quem escolher",
     "Usado como pingente junto à garganta, este cristal permite ao usuário falar com uma voz mágica, audível apenas para as pessoas que ele selecionar, em alcance curto. Além de muito útil para comunicações secretas, o cristal também permite lançar magias sem necessidade de falar."),
    ("Cristal do Tempo Célere", "HA266", "T$ 9.000", "Intervalo entre aventuras em 1 dia",
     "Este cristal azulado contém em seu interior uma pequena porção de gás mágico que afeta a passagem do tempo. Quando o cristal é quebrado, pode acelerar o tempo dentro de um aposento. Em termos de jogo, gastar o cristal permite um intervalo entre aventuras no tempo de 1 dia."),
    ("Elixir da Eternidade", "HA266", "T$ 3.000", "Evita envelhecer até o fim da aventura",
     "Este elixir dourado, guardado em uma ampola de vidro de alta qualidade, é capaz de preservar a vitalidade de uma criatura viva por um longo período. Quando ingerido, evita que o usuário envelheça. Até o fim da aventura, você recebe resistência a trevas +5, torna-se imune a efeitos mágicos de envelhecimento e, se estiver usando a regra opcional de idades variadas (p. 288), ignora todas as suas complicações de idade."),
    ("Elixir da Mente Dividida", "HA266", "T$ 1.500", "Ações adicionais na cena, com penalidades",
     "Este elixir de cor verde esmeralda permite ao usuário dividir sua consciência em duas partes. Quando ingerido, permite executar uma ação de movimento e uma ação padrão adicionais por rodada (esse efeito não se acumula com outros efeitos mágicos que concedem ações adicionais) até o fim da cena. Contudo, enquanto sua mente está dividida, você perde a capacidade de se focar plenamente em qualquer tarefa: sofre uma penalidade de –5 em testes de perícia (exceto testes feitos como reação) e é considerado em condição ruim para lançar magias (Tormenta20, p. 170). Além disso, quando o efeito acaba, você fica fatigado por 1 dia."),
    ("Gaiola dos Arcanos", "HA267", "T$ 6.000", "Suga PM de quem usa magia por perto",
     "Este item é uma gaiola de prata pequena e robusta, com um pequeno cristal pulsante em seu interior. Quando uma criatura usa uma habilidade mágica em um raio de 9m da gaiola, o cristal suga 1 PM por círculo da magia lançada, ou 2 PM no caso de outras habilidades mágicas, dessa criatura. Os efeitos de várias gaiolas no mesmo aposento são cumulativos."),
    ("Lâmpada da Ilusão Impecável", "HA267", "T$ 6.000", "Criar Ilusão visual com CD +5",
     "Esta lâmpada de cristal contém uma chama dourada que nunca apaga. Quando sua cobertura é removida, ela projeta ilusões perfeitamente detalhadas de qualquer coisa que o usuário deseje — você pode lançar a magia Criar Ilusão, mas apenas para efeitos visuais (CD Int; se já puder lançar essa magia, recebe 2 PM para gastar em aprimoramentos dela). Contudo, a perfeição absoluta das imagens aumenta a CD para resistir à magia em +5."),
    ("Monóculo da Franqueza", "HA267", "T$ 4.500", "+10 em Intuição para perceber mentiras",
     "Esta lente emoldurada em prata revela intenções e pensamentos ocultos. Observando alguém em alcance curto através do monóculo, o usuário recebe uma leitura superficial de sua mente, discernindo mentiras ou intenções escusas. Você recebe +10 em testes de Intuição para perceber mentiras."),
    ("Ocarina da Melodia Distante", "HA267", "T$ 9.000", "+2 em Atuação (+5 para bardos)",
     "Este instrumento musical feito de porcelana fornece +2 em Atuação. Contudo, seu verdadeiro potencial só é revelado quando é tocado por um bardo — o bônus em Atuação aumenta para +5 e o alcance de suas Músicas de bardo aumenta em um passo (de curto para médio e de médio para longo)."),
    ("Olhos do Corvo", "HA267", "T$ 9.000", "Enxerga normalmente no escuro",
     "Esta tira de tecido deve ser amarrada sobre os olhos como uma venda, cobrindo-os com desenhos que imitam olhos de ave. Enquanto usa o item, você fica cego em ambientes iluminados, mas em ambientes escuros (escuridão leve ou total, mundana ou mágica) enxerga normalmente e fica imune às condições cego e ofuscado."),
    ("Papiro das Estrelas", "HA268", "T$ 1.500", "+5 para se orientar e rastrear nos ermos",
     "Um pergaminho preto que parece conter constelações em sua superfície. Desenrolado, projeta um mapa celeste mágico que revela localizações ocultas, caminhos seguros ou perigos iminentes. Fornece +5 em testes de Sobrevivência para orientar-se e rastrear, e em testes de Percepção para evitar ser surpreendido por inimigos nos ermos."),
    ("Pena da Criação", "HA268", "T$ 6.000", "Desenha monstros que ganham vida",
     "Esta pena, que brilha em tom roxo escuro, pertencia a um malafex — tipo de corvo mágico sagrado de Nimb. Conta como instrumentos de Ofício (escriba) aprimorado. Uma vez por cena, você pode gastar uma ação completa para desenhar um monstro em um pergaminho ou outra superfície que aceite tinta. Faça um teste de Ofício (escriba) com CD 10. Se passar, você lança o efeito básico de Conjurar Monstro sem gastar PM. Para cada 5 pontos pelos quais o resultado do teste exceder a CD, você recebe +1 PM para gastar em aprimoramentos. Você pode usar esse efeito mesmo sem ser treinado no Ofício apropriado (mas talvez o monstro invocado seja um pouco… esquisito)."),
    ("Pergaminho da Verdade Cósmica", "HA268", "T$ 9.000", "Intervenção Divina, se a mente resistir",
     "Este perigoso pergaminho contém uma revelação divina tão poderosa e terrível que pode destruir a mente do leitor (avisos a esse respeito estão gravados no estojo externo). Abrir e olhar o pergaminho exige fazer um teste de Vontade (CD 40). Nenhum tipo de habilidade ou efeito que conceda sucessos automáticos ou permita escolher 10 funciona para esse teste. Em caso de falha, sua mente se despedaça — você sofre o efeito debilidade de Rogar Maldição, em sua versão permanente. Contudo, em caso de sucesso, você pode imediatamente lançar Intervenção Divina, para qualquer divindade que deseje, sem precisar gastar ou sacrificar PM, independente do efeito que peça. Uma vez utilizado, o pergaminho se desfaz em cinzas; o mesmo acontece com a verdade revelada, sendo impossível uma mente mortal contê-la."),
    ("Pérola da Nulificação Mágica", "HA268", "T$ 3.000", "Campo Antimagia por uma cena (uso único)",
     "Quando é ativada (uma ação de movimento), esta pequena pérola multicolorida produz o efeito básico da magia Campo Antimagia ao redor de seu portador, com duração de cena (em vez de sustentada). Contudo, o item tem apenas uma utilização; quando o efeito termina, a pérola adquire tom acinzentado, perdendo seu poder."),
    ("Saco dos Ventos Silenciosos", "HA268", "T$ 3.000", "Criar Elementos (ar), Queda Suave e Suporte Ambiental",
     "Este saco de algodão cru parece conter uma brisa constante. Quando aberto, libera um vento silencioso que pode ser usado para purificar ambientes, suavizar quedas ou aliviar calor extremo. Você pode lançar Criar Elementos (apenas ar), Queda Suave e Suporte Ambiental (apenas contra calor). Se já puder lançar qualquer dessas magias, seu custo diminui em –1 PM."),
)
add("mag-acessorios", MED,
    ("Ampulheta da Harmonia Temporal", "HA263", "T$ 10.500", "Tarefa de até 1 hora numa ação completa",
     "Uma ampulheta dourada com areia prateada que parece flutuar em ciclos irregulares. Quando invertida, permite que você manipule levemente o fluxo do tempo ao redor, desacelerando ou acelerando pequenos eventos. Uma vez por dia, você pode realizar uma tarefa que normalmente consome de 1 minuto a 1 hora como uma ação completa."),
    ("Amuleto do Amparo", "HA263", "T$ 10.500", "+2 no bônus de ajudar",
     "Este medalhão forjado em prata traz a figura de uma mão aberta. Quando você faz um teste para ajudar, o bônus que fornece aumenta em +2."),
    ("Anel da Beleza Ilusória", "HA263", "T$ 21.000", "+5 em perícias de Carisma; Enfeitiçar",
     "Este anel de ouro contém uma gema que reflete a luz de maneira incomum. Enquanto estiver vestindo este anel, você aparenta ser mais belo — não apenas conforme os padrões estéticos de seu povo ou raça, mas também de acordo com as preferências de cada observador. Você recebe +5 em testes de perícias baseadas em Carisma, exceto Intimidação, e pode lançar Enfeitiçar. Se já puder lançar essa magia, seu custo diminui em –1 PM."),
    ("Anel do Pacto Oneroso", "HA263", "T$ 15.000", "Magia divina de até 4º círculo sem custo, com penitência",
     "Este anel de platina contém inscrições sobre um acordo com uma entidade poderosa — talvez um espírito ancestral, um Dragão-Real ou mesmo um deus do Panteão. O anel permite lançar uma magia divina de até 4º círculo a sua escolha, sem custo em PM. Contudo, para cada utilização, você deve realizar uma penitência ou busca determinada pelo mestre. Você não pode lançar uma nova magia até que a penitência pela magia anterior tenha sido cumprida."),
    ("Bastão da Grande Harmonia", "HA263", "T$ 25.500", "Pulso que desarma e pasma; Guardião Divino",
     "Este bastão de madeira de carvalho é gravado com símbolos antigos e irregulares que irradiam uma energia suave. Você pode gastar uma ação padrão e 3 PM para gerar um pulso de energia tranquilizante em um raio de 9m. Outras criaturas nessa área devem fazer um teste de Vontade (CD Sab); aquelas que falharem largam quaisquer armas que estejam empunhando e ficam pasmas por 1 rodada (apenas uma vez por cena). Além disso, você pode lançar Guardião Divino. Se já puder lançar essa magia, seu custo diminui em –1 PM."),
    ("Bastão do Sonhador", "HA263", "T$ 21.000", "Lança Sonho",
     "Este bastão longo e esquelético possui uma gema cintilante na ponta e permite que você entre nos sonhos de uma pessoa adormecida. Em termos de jogo, você pode lançar Sonho. Se já puder lançar essa magia, uma vez por mês pode entregar um item para a pessoa ou roubar um item de posse dela. No primeiro caso, quando a pessoa acordar, estará com o item na vida real. No segundo, você precisa fazer um teste de Vontade oposto contra a pessoa. Se você vencer, quando sair do sonho estará com o item dela."),
    ("Botas do Andarilho das Sombras", "HA263", "T$ 15.000", "+5 em Furtividade; Salto Dimensional",
     "Estas botas de couro escuro são incrivelmente silenciosas, permitindo ao usuário se mover sem emitir sons. Você recebe +5 em testes de Furtividade realizados em ambientes urbanos ou escuros. Além disso, uma vez por dia, você pode lançar Salto Dimensional — mas apenas se existir no destino uma sombra de tamanho suficiente para sua passagem."),
    ("Bracelete do Coração Vivaz", "HA264", "T$ 27.000", "+10 PV; cura ao cair a 0 PV",
     "Este bracelete de ouro adornado com um coração fornece +10 PV (somente após um dia de uso). Além disso, quando você é reduzido a 0 PV ou menos, pode gastar 2 PM para curar 2d8+2 PV por luz."),
    ("Caixa dos Ecos Perdidos", "HA264", "T$ 10.500", "+10 em teste de Inteligência sobre o passado",
     "Esta caixa de madeira pequena e simples não aparenta nada especial, sem adereços ou ornamentos. No entanto, quando é aberta, liberta ecos do passado: seus muitos compartimentos contêm partes de memórias antigas, diálogos e fatos históricos. Você pode gastar 3 PM para receber um bônus de +10 em um teste de perícia baseada em Inteligência que, a critério do mestre, se relacione a um evento passado."),
    ("Cálice das Marés", "HA264", "T$ 15.000", "Lança Controlar Água",
     "Este cálice de prata oferece ao portador o poder de comandar as águas. Você pode lançar Controlar Água (se já puder lançar essa magia, seu custo diminui em –1 PM)."),
    ("Capa Nebulosa", "HA264", "T$ 16.500", "Camuflagem leve vira total",
     "Feita com finos fios de névoa mágica, esta capa permite ao usuário desaparecer em nevoeiros ou escuridão, como se fizesse parte da névoa ou das trevas. Sempre que você estiver sob camuflagem leve por escuridão ou neblina, essa camuflagem se torna total."),
    ("Cinto dos Caminhos Cruzados", "HA264", "T$ 15.000", "Troca de lugar com um aliado",
     "Este cinto de couro possui fivelas de metal intrincadas que brilham com energia mágica. Uma vez por cena, você pode gastar uma ação de movimento e 3 PM para trocar de lugar com um aliado em alcance curto — vocês dois se teletransportam para onde o outro está."),
    ("Colar da Fúria Monstruosa", "HA264", "T$ 21.000", "Fúria do bárbaro",
     "Este colar rústico, feito com ossos e presas de monstros variados, invoca a fúria primeva de Megalokk. Você adquire a habilidade Fúria do bárbaro; caso já possua essa habilidade, seus bônus em testes de ataque e rolagens de dano aumentam em +1."),
    ("Colar da Perseverança", "HA264", "T$ 10.500", "+5 em Vontade; +2 em testes estendidos",
     "Este colar de âmbar proporciona ao usuário um aumento considerável em sua determinação. Você recebe +5 em Vontade e +2 em todos os testes estendidos."),
    ("Colar do Tirano", "HA266", "T$ 10.500", "Controla escravos encoleirados",
     "Este item cruel é fabricado por abissais e usado por escravagistas. Cada colar tem conexão planar com uma ou mais coleiras (tipicamente 1d8) destinadas a prisioneiros escravizados. Uma vez por rodada, o usuário do colar do tirano pode causar 2d8+2 pontos de dano de eletricidade a um escravo encoleirado. Tentativas mundanas de remover a coleira causam o mesmo dano — apenas efeitos como Dissipar Magia permitem destrancá-las. Além disso, qualquer dano ou efeito nocivo causado ao usuário do colar também afeta todos os escravos encoleirados."),
    ("Colar das Bolas de Fogo", "HA266", "T$ 12.000", "Redução de fogo 10; Bola de Fogo",
     "Este colar de ouro possui cinco pequenos rubis incrustados (ou 1d4+1 rubis, se for encontrado num tesouro). Você recebe redução de fogo 10 e pode lançar Bola de Fogo (CD Int ou Car; se já puder lançar essa magia, você recebe 2 PM para gastar em aprimoramentos dela). Quando lança Bola de Fogo, você pode gastar uma ação de movimento para arrancar e quebrar um dos rubis. Se fizer isso, aumenta a CD para resistir a magia em +2 e todos os dados de dano dela em um passo (ambos os efeitos são cumulativos com bônus de outros itens). Se quebrar todos os rubis, o colar perde seus poderes."),
    ("Coroa da Floresta Sussurrante", "HA266", "T$ 21.000", "Voz Divina, Acalmar Animal e Controlar Plantas",
     "Esta tiara feita de galhos e folhas sempre verdes tem pequenas flores que se abrem ao toque. Ao vesti-la, você é considerado sob efeito da magia Voz Divina e pode lançar Acalmar Animal e Controlar Plantas (CD Sab; se já puder lançar uma dessas magias, pode lançá-la como uma ação de movimento)."),
    ("Coroa da Majestade Distorcida", "HA266", "T$ 25.500", "+1 em Carisma; Comando com CD +2",
     "Esta coroa de prata escura é adornada com pedras de obsidiana. Usada por alguns monarcas, permite exercer uma aura de autoridade inquestionável. Você recebe +1 de Carisma (somente após um dia de uso) e pode lançar Comando (CD Car) como uma ação de movimento e com um bônus de +2 na CD. Contudo, aqueles que passam em seu teste de resistência uma única vez não podem mais ser afetados — talvez explicando algumas prisões ou banimentos sem motivo aparente..."),
    ("Espelho da Verdade", "HA266", "T$ 21.000", "Revela a forma verdadeira do reflexo",
     "Este grande espelho é emoldurado em ferro e adornado com figuras de celestiais combatendo abissais. A imagem de qualquer criatura ou objeto refletida no espelho revela sua forma verdadeira, como a magia Visão da Verdade — sendo assim um item muitas vezes encontrado em locais de alta segurança. O espelho também pode ser utilizado por um conjurador como a superfície reflexiva para lançar Vidência, aumentando a CD dessa magia em +5 e estendendo seu efeito de Visão da Verdade ao alvo observado."),
    ("Espelho do Outro Lado", "HA266", "T$ 18.000", "Conversa com a própria alma: bônus ou penalidade",
     "Este pequeno espelho de bronze polido reflete não apenas a imagem física, mas a alma do indivíduo que o encara. Uma vez por aventura, você pode encarar o espelho para conversar por alguns minutos com sua contraparte espiritual. O resultado da interação é imprevisível, pois o reflexo pode se manifestar como um aliado solícito que oferece conselhos ou como um crítico severo que diminui sua autoconfiança. Em termos de regras, role 1d10–3. Se você rolar um número positivo, recebe esse número em d6 de auxílio — até o fim da aventura, quando faz um teste de perícia, pode gastar até 2d6 e adicionar o resultado como bônus no teste (cumulativo com bônus de outros itens). Se você rolar um número negativo, o mestre recebe esse número em d6. Até o fim da aventura, quando você faz um teste de perícia, o mestre pode gastar qualquer quantidade desses dados e impor o resultado como uma penalidade no teste, representando inseguranças incutidas em você por sua própria alma!"),
    ("Frigideira do Chef Anão", "HA267", "T$ 24.000", "+5 em Ofício (cozinheiro); maça e escudo",
     "Esta enorme frigideira de adamante, gravada com runas dos anões, é amplamente utilizada pelos maiores chefs de Doherimm. É um instrumento de Ofício (cozinheiro) que fornece +5 nessa perícia. Também pode ser usada como uma maça maciça formidável de adamante ou, em situações de emergência, como um escudo pesado defensor de adamante que, por não ter suportes próprios, exige as duas mãos."),
    ("Gema da Purificação", "HA267", "T$ 18.000", "Lança Purificação",
     "Esta gema preciosa foi abençoada por Lena, Marah, Thyatis ou outra divindade piedosa. Você pode lançar a magia Purificação. Caso seja devoto de uma divindade que canaliza energia positiva e/ou já conheça essa magia, seu custo diminui em –1 PM (essas reduções são cumulativas entre si)."),
    ("Gema da Santificação", "HA267", "T$ 24.000", "Efeito de Consagrar em alcance curto",
     "Esta gema preciosa foi abençoada por uma ou mais divindades benignas do Panteão, tipicamente Azgher, Khalmyr, Lena e outras que canalizam energia positiva. Toda a área em alcance curto da gema é considerada sob efeito da magia Consagrar. Se for devoto de uma dessas divindades, você pode também pagar PM para ativar seus aprimoramentos por uma cena."),
    ("Instrumentos da Celeridade", "HA267", "T$ 22.500", "Fabrica dois itens ao mesmo tempo",
     "Existe uma versão destas ferramentas mágicas para cada perícia de Ofício. Conta como instrumentos do Ofício em questão aprimorado e permite fabricar um item adicional da mesma categoria e que tenha o mesmo tempo de fabricação ao mesmo tempo. Você precisa pagar o custo e fazer o teste de cada item."),
    ("Máscara da Raposa", "HA267", "T$ 18.000", "Lança Imagem Espelhada",
     "Esta máscara de marfim ornada com linhas em vermelho vivo é muitas vezes vista em representações recentes de Hyninn. Usando-a, você parece estar em vários lugares, e em nenhum. Você pode lançar Imagem Espelhada (se já puder lançar essa magia, pode lançá-la como uma ação de movimento e seu custo diminui em –1 PM)."),
    ("Máscara do Predador", "HA267", "T$ 22.500", "+5 para procurar e rastrear; Marca da Presa",
     "Esta máscara metálica rústica amplifica os sentidos do caçador, facilitando o rastreio de sua presa. Você recebe +5 em testes de Investigação para procurar e em testes de Sobrevivência para rastrear. Você também recebe a habilidade Marca da Presa do caçador. Se já a possui, o custo para usá-la diminui em –1 PM (essa redução não conta para suas habilidades baseadas no total de PM gastos em Marca da Presa)."),
    ("Óculos da Revelação", "HA267", "T$ 10.500", "Lança Lendas e Histórias",
     "Quando invoca o poder destas lentes, você pode lançar a magia Lendas e Histórias."),
    ("Pedra da Passagem", "HA268", "T$ 15.000", "Abre passagem em portas e paredes",
     "Uma pequena pedra dourada que emite uma leve pulsação de luz. Você pode gastar uma ação padrão e 3 PM para segurá-la contra uma superfície sólida e produzir uma abertura de tamanho Médio. Afeta apenas superfícies não mágicas com RD 8 ou menos. Não abre buracos em seres vivos. Não abre buracos em golens ou osteon. Não abre buracos em armadilhas ou evita perigos complexos, mesmo que você ache as palavras “porta” ou “parede” em algum lugar da descrição. Não abre buracos em nada exceto portas e paredes. Francamente...!"),
    ("Pingente da Dor Partilhada", "HA268", "T$ 15.000", "Recebe o dano no lugar de um aliado",
     "Esta joia delicada, feita de prata escurecida, é ornamentada com um pequeno rubi em formato de lágrima, pulsando suavemente no ritmo do coração de seu portador. Quando um aliado em alcance curto se fere, você pode gastar 2 PM. Se fizer isso, o aliado não sofre o dano, mas você perde PV em quantidade igual ao dano que ele teria sofrido (após quaisquer efeitos que reduzam dano que seu aliado possua ou use, como RD ou Durão)."),
    ("Sandálias de Valkaria", "HA268", "T$ 12.000", "Ignora terreno difícil; anda sobre líquidos",
     "Estas sandálias leves permitem andar sobre qualquer superfície, incluindo água e neve. Você ignora terrenos difíceis, pode caminhar sobre líquidos (como o aprimoramento da magia Libertação) e recebe +5 em testes de Acrobacia para atravessar terreno escorregadio e em testes Atletismo para escalar."),
)
add("mag-acessorios", MAI,
    ("Anel da Chama Dançante", "HA263", "T$ 30.000", "Elemental parceiro; Controlar Fogo",
     "Um anel de ouro com uma pequena chama mágica viva que nunca se apaga. A chama mágica — na verdade um pequeno elemental — atua como um parceiro vigilante veterano e permite que você lance Controlar Fogo (se já puder lançar essa magia, seu custo diminui em –1 PM)."),
    ("Braçadeiras da Força do Colosso", "HA264", "T$ 120.000", "+4 em Força (+8 por 1 rodada)",
     "Estas braçadeiras de ferro negro são incrivelmente pesadas, mas fornecem um aumento massivo na força física do portador. Você recebe +4 em Força (somente após um dia de uso). Além disso, uma vez por cena, pode gastar 5 PM para aumentar esse bônus para +8 por 1 rodada."),
    ("Braceletes da Amizade Intensa", "HA264", "T$ 36.000", "Ligação telepática entre dois usuários",
     "Estes dois braceletes de prata são gravados com símbolos antigos de união e lealdade. Quando colocados (cada um numa pessoa diferente), estabelecem uma ligação poderosa entre seus usuários. Em alcance médio, ambos podem se comunicar por telepatia — podendo ver, ouvir e sentir tudo que o outro vê, ouve e sente. Também podem sempre sentir em que direção e distância o outro está. Por fim, quando um usuário recebe cura mágica ou outro efeito mágico benéfico, o outro também é afetado se estiver em alcance curto. O preço do item é pelo par!"),
    ("Chapéu Pensador", "HA264", "T$ 30.000", "Engenhosidade",
     "Este estranhíssimo “chapéu” na verdade tem o formato triangular de um telhado, com uma chaminé no topo, onde está alojado um ninho de pássaros ruidosos — que dizem ser raros animais planares sagrados de Tanna-Toh. Você recebe a habilidade Engenhosidade (Tormenta20, p. 68); caso já possua essa habilidade, o bônus fornecido por ela aumenta em +2."),
    ("Chave dos Planos", "HA264", "T$ 60.000", "Teletransporte ou Viagem Planar por portas",
     "Esta pequena chave de metal parece comum à primeira vista, mas é capaz de abrir portas para lugares distantes. Inserida na fechadura de uma porta comum, permite que você lance Teletransporte ou Viagem Planar, sem necessidade de componente material, desde que também exista uma porta de qualquer tipo no local de chegada."),
    ("Cinto da Desmaterialização", "HA264", "T$ 60.000", "Forma Etérea em você mesmo",
     "Este cinto feito de couro e metal possui um fecho especial que permite ao usuário desmaterializar seu corpo por um curto período. Você pode lançar Forma Etérea, mas apenas em você mesmo."),
    ("Cinto da Flecha Veloz", "HA264", "T$ 30.000", "Ataque Extra com armas de disparo",
     "Este cinto de couro ajustável permite ao usuário acelerar seus movimentos com arcos e bestas. Você recebe a habilidade Ataque Extra (Tormenta20, p. 66), mas só pode usá-la com armas de disparo. Se já a possui, em vez disso o custo para usá-la com armas de disparo diminui em –1 PM."),
    ("Coração do Inverno", "HA266", "T$ 45.000", "Lança Raio Polar",
     "Este cristal azul claro é muito frio ao toque, parecendo emitir uma aura gélida. Se estiver empunhando o cristal, você pode lançar Raio Polar (CD Int ou Car; se já puder lançar essa magia, seus dados de dano aumentam em um passo). Deixado em um aposento fechado e pequeno (equivalente a no máximo uma área de 9m de raio), faz com que seu interior se torne muito frio (abaixo de –10ºC)."),
    ("Gema da Profanação", "HA267", "T$ 30.000", "Habilidades de trevas –2 PM",
     "Esta gema preciosa foi abençoada por uma ou mais divindades malignas do Panteão, tipicamente Aharadak, Arsenal, Kallyadranoch e outras que canalizam energia negativa. O custo de suas habilidades mágicas que causam dano de trevas diminui em –2 PM."),
    ("Tomo da Técnica Definitiva", "HA268", "T$ 30.000", "Golpe Pessoal com +2 PM de efeitos",
     "Destinado a guerreiros que desenvolveram seu próprio Golpe Pessoal, este manual permite aprimorar ainda mais sua técnica. Estudar o tomo exige uma ação entre aventuras. Uma vez que você tenha feito isso, seu Golpe Pessoal recebe novos efeitos num total de até 2 PM, que não contam no limite para construí-lo e que não aumentam seu custo em PM. Quando sobe de nível e reconstrói seu golpe, você pode alterá-los. Se você possuir mais de um Golpe Pessoal, esse efeito se aplica apenas a um deles."),
    ("Tomo dos Companheiros", "HA268", "T$ 45.000", "Convoca um parceiro veterano",
     "Diz-se que este livro volumoso veio da própria Biblioteca de Tanna-Toh, em seu reino divino. De tão poderosas suas histórias, os personagens às vezes escapam para a vida real. Você pode gastar uma ação completa e 3 PM para ler um trecho do livro e convocar um parceiro veterano de um tipo a sua escolha, que surge em um espaço desocupado adjacente. O parceiro dura até o fim do dia ou até você conjurar outro parceiro com o tomo."),
)

# ======================== DEUSES DE ARTON — itens litúrgicos (p. 55–59)
add("mag-armas", MEN,
    ("Cajado das Matas~Allihanna", "DA55", "T$ 27.000", "Bordão formidável; +2 na Defesa ao ar livre",
     "Este bordão é feito com galhos retorcidos e trançados com couro. Se você for devoto de Allihanna, ele se torna um bordão formidável e, enquanto você estiver ao ar livre e pisando sobre terra, fornece +2 na Defesa (cumulativo com outros bônus de itens). Se for um devoto de patamar campeão ou superior, a arma se torna um bordão magnífico."),
    ("Machado da Bravura~Arsenal", "DA55", "T$ 25.000", "PM temporários em investidas",
     "Este machado de batalha certeiro e cruel tem cabo de madeira marrom escura com um reforço de metal nas laterais e lâmina única, feita de aço com muitos entalhes representando batalhas e monstros. Se você for um devoto de Arsenal, ele se torna um machado de batalha certeiro cruel formidável. Sempre que você fizer uma investida, recebe 1 PM temporário cumulativo. Você pode ganhar um número máximo de PM temporários por dia igual a sua Sabedoria."),
    ("Adaga Sorrateira~Hyninn", "DA56", "T$ 22.500", "+5 após passar em Enganação ou Furtividade",
     "Esta adaga é feita do que parece ser metal enferrujado. Se você for um devoto de Hyninn, ela se torna uma adaga formidável. Além disso, na primeira vez em que você passar em um teste de Enganação ou Furtividade em cada cena, você recebe +5 em um teste ou rolagem a sua escolha até o fim da cena (cumulativo com outros bônus de itens). Se você for de patamar campeão ou superior, a arma se torna uma adaga magnífica."),
    ("Maça Monstruosa~Megalokk", "DA58", "T$ 27.000", "Formidável; dano +2 passos",
     "Esta maça atroz é feita de rocha vulcânica pontiaguda e afiada. Se você for um devoto de Megalokk, ela se torna uma arma formidável e seu dano aumenta em dois passos. Se você for de patamar campeão ou superior, seu dano aumenta em mais dois passos (para um total de quatro)."),
    ("Machado Lamnoriano~Thwor", "DA59", "T$ 22.500", "Formidável; dano +1 passo em fúria",
     "Este machado de guerra atroz possui cabo feito da madeira de árvores milenares, que nascem apenas no continente sul, e lâmina de aço regado pelo sangue dos incontáveis massacres que já ocorreram nessa terra bestial. Se você for um devoto de Thwor, ele se torna um machado de guerra atroz formidável. Sempre que você entrar em fúria, o machado lamnoriano se retorce e cresce, energizado pela sua raiva, e seu dano aumenta em um passo. Se você for de patamar campeão ou superior, o dano aumenta em mais um passo (dois passos ao todo)."),
)
add("mag-armas", MED,
    ("Alfange Dourado~Azgher", "DA56", "T$ 36.000", "Dano 2d6; bônus ao sacrificar ouro",
     "A lâmina deste alfange maciço é feita de ouro alquimicamente tratado para ser duro como aço. Isso o torna muito pesado (–2 em testes de ataque), mas muda seu dano base para 2d6. Se você for um devoto de Azgher, pode gastar uma ação completa para entoar palavras sagradas e encostar ouro (itens ou tibares) na lâmina do alfange dourado. Se fizer isso, o ouro derrete e a arma brilha com energia mágica. Até o fim do dia, o alfange dourado perde sua penalidade em testes de ataque e recebe um bônus em testes de ataque e rolagens de dano de acordo com o sacrifício: bônus de +2 para T$ 10, +3 para T$ 100, +4 para T$ 500 e +5 para T$ 1.000."),
    ("Cimitarra Solar~Azgher", "DA56", "T$ 54.000", "Pungente flamejante formidável",
     "Esta cimitarra pungente tem cabo de marfim e lâmina de aço reluzente. Quando reflete a luz do sol, o aço tem um brilho dourado. Se você for um devoto de Azgher, a arma se torna uma cimitarra pungente flamejante formidável. Sob a luz do sol, a cimitarra reluz mais forte, com um brilho dourado, e aumenta o dano da bola de fogo que dispara (pelo encanto flamejante) para 12d6. Se você for de patamar campeão ou superior, a arma se torna uma cimitarra precisa flamejante magnífica."),
    ("Lança da Dominação~Kallyadranoch", "DA56", "T$ 45.000", "Bônus cresce com o nível; +1d10 de energia",
     "Esta lança maciça é feita de uma única haste de metal cinza escuro, e tem um tênue brilho alaranjado. Se você for um devoto de Kallyadranoch, torna-se uma lança maciça que fornece +1 em testes de ataque e rolagens de dano e, a cada acerto, causa +1d10 pontos de dano de ácido, eletricidade, fogo ou frio (a escolha do usuário a cada golpe). Cada vez que você sobe de nível enquanto estiver com a lança, os bônus que ela fornece em ataque e dano aumentam em +1 (até um máximo de +6). Entretanto, a cada mês que você passar separado da lança da dominação, os bônus dela diminuem em –1 (até um mínimo de +1)."),
    ("Espada Monástica~Khalmyr", "DA57", "T$ 54.000", "Teste de Religião a torna formidável ou magnífica",
     "Esta espada longa certeira possui lâmina de aço reluzente e cabo de ouro com orações ao Deus da Justiça inscritas. Se você for um devoto de Khalmyr e estiver empunhando a espada monástica, pode gastar uma ação de movimento para ler um dos versículos inscritos nela e fazer um teste de Religião (CD 20). Se passar, a arma se torna formidável. Se passar por 10 ou mais, ela gera o efeito básico de Oração. Se passar por 20 ou mais, a arma se torna magnífica. Estes efeitos duram até o fim da cena."),
    ("Alabarda da Coragem~Lin-Wu", "DA57", "T$ 36.000", "+5 em Iniciativa; PM ao agir primeiro",
     "Esta alabarda certeira precisa possui fitas decorativas que dançam como a cauda de um dragão quando ela é usada em batalha. Se você for um devoto de Lin-Wu, ela se torna uma alabarda certeira precisa formidável que fornece +5 em Iniciativa. Sempre que você for o primeiro a agir em um combate, recebe 2 PM temporários por nível, que duram até o fim da cena."),
    ("Katana da Determinação~Lin-Wu", "DA57", "T$ 54.000", "Precisa pungente formidável contra lefeu",
     "Esta katana precisa e pungente é feita de aço tamuraniano e tem cabo coberto de tiras de couro trançadas. A lâmina tem coloração avermelhada, sinal de Lin-Wu para que seus devotos nunca se esqueçam da tragédia que se abateu sobre seu povo. Se você for um devoto de Lin-Wu, a arma se torna uma katana precisa pungente formidável que ignora a imunidade a acertos críticos de lefeu. Sempre que você derrotar um lefeu com a katana, cura 2d8+2 PV e recebe +2 nas rolagens de dano (cumulativo com esse efeito e de outros itens) até o fim da cena. Se você for um devoto de patamar campeão ou superior, ela se torna uma katana precisa pungente magnífica."),
    ("Alguma Coisa de Nimb...~Nimb", "DA58", "T$ 54.000", "Qualquer objeto vira arma de 3d8",
     "Uma frigideira. Um salame. Uma pluma de avestruz prateada. Todos esses objetos, e quaisquer outros, podem ser itens litúrgicos de Nimb. Esse itens só aparecem para devotos do Caos e sempre em momentos inesperados. O devoto sabe instintivamente que a adaga na bota do guarda, a espiga de milho caída no campo ou a panela do cozinheiro goblin é um item sagrado de seu deus. Nas mãos de um devoto de Nimb, o item funciona como uma arma corpo a corpo simples de uma mão formidável veloz. Independente da forma do item, causa 3d8 pontos de dano (se necessário, role 1d3 para cada ataque, sendo 1 = corte, 2 = impacto e 3 = perfuração), com crítico x2. Quando faz um ataque com o item litúrgico, você pode gastar 1 PM. Se fizer isso e acertar, para cada resultado ímpar que rolar em um dado de dano, rola um dado extra de dano do mesmo tipo, repetindo o processo a cada resultado ímpar."),
    ("Tridente Aquoso~Oceano", "DA58", "T$ 54.000", "Pungente congelante formidável",
     "Este tridente pungente é feito de coral azulado, e suas três pontas emanam uma tênue névoa gelada. Se você for um devoto do Oceano, ele se torna um tridente pungente congelante formidável. Se o tridente aquoso for mergulhado em água (exige uma ação de movimento e um reservatório de água grande o suficiente, como uma tina, cocho, banheira, rio…), torna-se magnífico até o fim da cena."),
    ("Adaga Ofídica~Sszzaas", "DA58", "T$ 36.000", "Veneno que ignora resistência",
     "Esta adaga cruel é feita da presa de uma serpente gigantesca. Possui um compartimento oco no cabo com veneno (peçonha concentrada) que é magicamente reposto a cada golpe. Se você for um devoto de Sszzaas, ela se torna uma adaga cruel formidável que ignora qualquer resistência ou imunidade a veneno de uma criatura atingida. Se você for de patamar campeão ou superior, o veneno vira peçonha potente."),
    ("Espada Imaculada~Thyatis", "DA59", "T$ 45.000", "Lâmina de plasma: ataque +4 e dano +2 passos",
     "Esta espada longa precisa tem cabo de aço tingido de vermelho vivo, com asas de pássaro servindo de guarda-mão. Se você for um devoto de Thyatis, ela se torna uma espada longa precisa formidável e você pode gastar 2 PM para fazer a lâmina dela se tornar plasma vermelho até o fim da cena. Nesse estado, o bônus de ataque da espada muda para +4 e seu dano aumenta em dois passos, muda para fogo não letal e ignora 20 pontos de redução de dano."),
    ("Mangual Aventureiro~Valkaria", "DA59", "T$ 40.000", "Dançarino formidável; dano +2 passos em lugar novo",
     "Este mangual certeiro e cruel tem o cabo e a cabeça feitos de aço, interligados por uma corrente folheada a ouro. Se você for um devoto de Valkaria, ele se torna um mangual dançarino formidável. Se você estiver lutando em um lugar no qual nunca esteve antes, o dano do mangual aventureiro aumenta em dois passos."),
)
add("mag-armas", MAI,
    ("Bordão Sabichão~Tanna-Toh", "DA58", "T$ 72.000", "Soma Sabedoria a testes de perícia",
     "Este bordão maciço é feito de metal e cravejado de gemas, todas da mesma cor (cada cajado individual tem sua cor). Se você for um devoto de Tanna-Toh, ele se torna um bordão maciço formidável piedoso. Além disso, sempre que você faz um teste de perícia, pode gastar 2 PM. Nesse caso, o item sussurra um conselho ou lembrete, permitindo que você some sua Sabedoria ao teste."),
)
add("mag-armaduras", MED,
    ("Armadura do Julgamento~Khalmyr", "DA57", "T$ 54.000", "Deixa o atacante pasmo e frustrado",
     "Esta armadura completa polida reforçada é feita de aço reluzente quase tão reflexivo quanto um espelho. Se você for um devoto de Khalmyr, ela se torna uma armadura completa polida reforçada defensora. Sempre que uma criatura atacá-lo, você pode gastar 2 PM para fazê-la ver seus pecados refletidos na armadura. A criatura fica pasma por 1 rodada (apenas uma vez por cena) e frustrada (Von CD Sab reduz para apenas frustrada). Note que a penalidade em testes mentais imposta pela frustração pode tornar mais fácil convencer a criatura a abandonar a luta através de Diplomacia ou outros efeitos que exijam testes de Vontade — um caminho digno para devotos do Deus da Justiça que queiram julgar seus inimigos em vez de apenas executá-los sumariamente! Se você for um devoto de patamar campeão ou superior, a armadura se torna uma armadura completa polida reforçada guardiã."),
)
add("mag-esotericos", MED,
    ("Varinha da Generosidade~Wynna", "DA59", "T$ 30.000", "RD 5; passa PM a um aliado ao lançar magias",
     "Esta varinha arcana poderosa de madeira Tollon tem várias runas que emanam um brilho púrpura quando encontram a luz da lua. Se você for um devoto de Wynna, a varinha gera um campo de força que fornece redução de dano 5. Além disso, sempre que você lança uma magia, a mana usada na conjuração flui através da varinha para um aliado em alcance curto a sua escolha. Esse aliado recebe 1 PM temporário por círculo da magia lançada (limitado pelo total de PM gastos na magia). Cada aliado só pode receber mana de uma varinha da generosidade uma vez por dia."),
)
add("mag-acessorios", MEN,
    ("Coroa de Flores~Allihanna", "DA55", "T$ 9.000", "+1 em Sabedoria; magias +1 por dado",
     "Este adereço é feito com ramos verdejantes e flores brancas, rosas, amarelas e lilases e, abençoado pela magia da natureza, permanece sempre vistoso. Se você for um devoto de Allihanna e vestir a coroa de flores, recebe +1 em Sabedoria (apenas após 1 dia de uso) e suas magias com efeitos numéricos variáveis recebem um bônus de +1 por dado (por exemplo, Curar Ferimentos lançada para curar 4d8+4 PV irá curar 4d8+8 PV)."),
    ("Jarro das Profundezas~Oceano", "DA58", "T$ 9.000", "Água salgada, onda e elemental da água",
     "Este vaso de madrepérola é coberto de imagens de animais marítimos. Se você for um devoto do Oceano e estiver empunhando o jarro das profundezas, pode gastar uma ação padrão e PM para gerar alguns efeitos. Por 1 PM, cria 2 litros de água salgada. Essa água não pode ser bebida pela maioria dos seres, mas serve para cumprir suas Obrigações & Restrições de se manter em contato com o mar. Também por 1 PM, dispara uma onda de água que se derrama em um cone de 6m à sua frente e derruba quaisquer criaturas na área (Ref CD Sab evita). Por fim, por 2 PM você invoca um elemental da água que atua como um parceiro destruidor (dano de frio) ou guardião veterano até o fim da cena."),
    ("Escrivaninha Consagrada~Tanna-Toh", "DA58", "T$ 9.000", "Dobra o treinamento numa perícia por 1 dia",
     "Esta caixa de madeira repleta de dobradiças possui o símbolo de Tanna-Toh pintado na tampa. Ela pode ser aberta e desdobrada para virar uma escrivaninha portátil, útil para aventureiros que querem ter um espaço para ler e escrever mesmo nos ermos. Se você for um devoto da Deusa do Conhecimento e usar a escrivaninha consagrada para estudar por 1 hora, dobra seu bônus de treinamento em uma perícia baseada em Int ou Sab a sua escolha por 1 dia. Além disso, caso possa fabricar pergaminhos, uma vez por aventura recebe 1d3 pergaminhos que poderia ter criado. Considere que você escreveu esses pergaminhos durante seu tempo livre. A escrivaninha consagrada ocupa 2 espaços."),
)
add("mag-acessorios", MED,
    ("Cubo Armadilha~Hyninn", "DA56", "T$ 25.000", "Armadilha invisível de 10d8",
     "Este pequeno cubo de metal possui diversos botões em sua superfície, mas se você apertá-los nada acontece… Exceto se você for um devoto de Hyninn. Um devoto da Trapaça pode gastar uma ação padrão para apertar os botões e escolher um espaço desocupado em alcance curto. O cubo então flutua até esse espaço e desaparece, ficando invisível e intangível. O primeiro inimigo que entrar nesse espaço é atingido por diversas serras e lâminas que surgem do nada, sofrendo 10d8 pontos de dano de corte (Ref CD Int reduz à metade). Para cada dado de dano que rolar um resultado mínimo ou máximo (ou seja, “1” ou “8”), role 1d8 extra, repetindo o processo a cada resultado mínimo ou máximo. O cubo então reaparece e flutua para seu dono (se ele estiver até alcance longo) ou fica parado no chão (se ele estiver mais longe do que isso).\n\n"
     "Uma criatura que veja o cubo armadilha sendo ativado pode simplesmente evitar o espaço para onde ele foi, de modo que este item funciona melhor quando usado com preparação. Além disso, uma criatura que procure por armadilhas tem direito a um teste de Investigação (CD 30 + Int do usuário). Se passar, percebe a forma etérea do cubo e pode passar por ele sem ativá-lo (embora não consiga desarmá-lo ou pegá-lo). Se passar e for devota de Hyninn, o cubo reaparece e flutua para ela, adotando-a como nova dona!"),
    ("Caldeirão da Vida~Lena", "DA57", "T$ 25.000", "Refeição: +2 em resistência por um dia",
     "Esta grande panela de ferro é abençoada com o poder de Lena, e permite preparar refeições únicas. Para isso, você precisa gastar 1 hora, T$ 5 e fazer um teste de Ofício (cozinheiro) contra CD 15. Se você passar, faz comida suficiente para até 5 criaturas Médias ou Pequenas (uma criatura Minúscula come o equivalente à metade de uma criatura Média, uma criatura Grande ou Enorme come o dobro e uma criatura Colossal come o quádruplo). Todos que se alimentarem dela recebem +2 nos testes de resistência por um dia e, se forem devotos de Lena, recebem também 10 PV temporários. Também é possível preparar um prato especial no caldeirão. Nesse caso, faça um único teste de Ofício (cozinheiro) com a CD do prato especial +5 e some o custo da comida do caldeirão ao do prato especial. Se você passar, os benefícios do prato se acumulam com os da comida do caldeirão."),
    ("Instrumento da Alegria~Marah", "DA57", "T$ 10.500", "+2 em perícias para o grupo",
     "Um instrumento musical comum, como um bandolim, flauta ou tambor, aprimorado (+1 em Atuação). Se você for treinado em Atuação e estiver empunhando o instrumento da alegria, pode gastar uma ação padrão e 1 PM para tocar uma música envolvente, que fornece +2 em testes de perícia para você e seus aliados em alcance médio até o fim da cena (cumulativo com outros bônus de itens). Se você for devoto de Marah e usar um poder de Música, pode ativar o efeito do item com uma ação livre."),
    ("Véu Diáfano~Marah", "DA57", "T$ 13.500", "+1 em Carisma e +2 na Defesa",
     "Esta roupa leve e semitransparente conta como uma veste de seda aprimorada. Se você for um devoto de Marah, o véu diáfano torna sua aparência misteriosa e sedutora, fornecendo +1 em Carisma (apenas após 1 dia de uso) e +2 na Defesa (cumulativo com outros bônus de itens)."),
    ("Colar de Presas~Megalokk", "DA57", "T$ 21.000", "+2 em ataque e dano com armas naturais",
     "Este adereço é feito com dentes e garras de monstros unidos por tendões. Se for vestido, fornece +2 em Intimidação, mas impõe –2 em Diplomacia. Mais do que isso, carrega em seu âmago o instinto brutal das feras e, se você for um devoto de Megalokk, fornece também +2 em testes de ataque e rolagens de dano com armas naturais."),
    ("Vestido Noturno~Tenebra", "DA58", "T$ 21.000", "+2 em Enganação e Reflexos; invisibilidade",
     "Este vestido negro possui pequenos diamantes costurados em seu tecido, que cintilam como as estrelas do céu noturno. Conta como uma veste de seda aprimorada cravejada de gemas, fornecendo +2 em Enganação e Reflexos. Se você for um devoto de Tenebra e vestir este item, pode gastar uma ação padrão e 5 PM para ficar invisível até o fim da cena (recebe camuflagem total e +10 em testes de Furtividade contra ouvir, e criaturas que não possam vê-lo ficam desprevenidas contra seus ataques). Esse efeito termina se você fizer uma ação hostil direta contra uma criatura (para mais detalhes, veja a magia Invisibilidade)."),
    ("Pira Póstera~Thyatis", "DA59", "T$ 15.000", "+1 em Sabedoria; rola de novo um teste",
     "Esta pequena bacia de cerâmica negra possui linhas rajadas vermelhas. Se você for um devoto de Thyatis e estiver em posse da pira póstera, recebe +1 em Sabedoria (apenas após 1 dia de posse). Além disso, uma vez por dia pode enchê-la de água e olhar dentro dela para ter visões de possíveis perigos futuros. Uma vez até o fim do dia, quando faz um teste de Iniciativa, Percepção ou de resistência, você pode rolar novamente esse teste."),
    ("Botas Inquietas~Valkaria", "DA59", "T$ 15.000", "+1 em Constituição; PM em investidas",
     "Esse par de botas reforçadas é bastante surrado, com marcas dos diversos terrenos pelos quais já passou: carrapichos de florestas, manchas das águas escuras de pântanos, pequenos rasgos das pedras afiadas de montanhas… Se você for um devoto de Valkaria e vestir as botas inquietas, sente um grande desejo de viajar e desbravar o mundo — e a disposição para tal empreitada! Você recebe +1 em Constituição (apenas após 1 dia de uso) e +5 em testes de Fortitude para marcha forçada. Além disso, sempre que realizar uma investida durante um combate, recebe 1 PM temporário cumulativo (até um máximo de 3 PM por patamar por dia)."),
    ("Argolas Místicas~Wynna", "DA59", "T$ 25.500", "+2 PM para aprimoramentos",
     "Esta peculiar peça de vestuário consiste de tiras de couro cru conectadas por pequenas argolas metálicas. O conjunto é costurado, tratado com óleos alquímicos e abençoado por louvores a Wynna. Teria sido criada por arcanistas élficos da antiga Lenórienn inspirados por visões da própria Deusa da Magia, que usaria uma indumentária parecida. Seja qual for sua origem, as argolas místicas geram um efeito espantoso. Quando um devoto de Wynna lança uma magia, a energia flui pelas tiras (que funcionam como canais) em direção às argolas (que funcionam como um tipo de ímã místico), acumulando-se nelas. Normalmente, quando um arcanista conjura um feitiço, quantidades residuais da mana canalizada se dissipam na natureza. As argolas impedem isso, potencializando o esforço do conjurador.\n\n"
     "Em termos de regras, se você estiver vestindo as argolas místicas, for um devoto de Wynna e lançar uma magia, recebe +2 PM para gastar em aprimoramentos. Esses PM podem ultrapassar o limite de gasto de mana do devoto. As argolas podem ser usadas sobre outras roupas (respeitando-se o limite de quatro itens vestidos), mas sabe-se de pelo menos uma famosa arquimaga élfica que vestia apenas elas. Na época, ninguém acreditava quando a elfa explicava a função da peça, mas talvez ela estivesse falando a verdade o tempo inteiro."),
)
add("mag-acessorios", MAI,
    ("Cilício Vivo~Aharadak", "DA55", "T$ 37.000", "+1 em todos os testes; –1 PV por nível",
     "Esta cinta de couro possui anzóis enferrujados e afiados. Para usar o cilício vivo, você deve amarrá-lo em sua coxa ou braço (ele conta como um item vestido), de forma a cravar os anzóis em sua carne. O cilício então bebe de seu sangue, adquirindo uma consistência úmida e pulsante. Isso reduz seus PV máximos em 1 por nível. Porém, a dor constante o mantém vigilante, fornecendo um bônus de +1 em todos os seus testes (cumulativo com outros bônus de itens). Se você for um devoto de Aharadak, o bônus aumenta para +2. Se for um devoto de Aharadak de patamar campeão ou superior, o cilício vivo também aumenta seus PM máximos em +1 por nível."),
    ("Coração Corrompido~Aharadak", "DA55", "T$ 45.000", "Absorve até 100 de dano e três condições",
     "Este pequeno baú de madeira esconde um coração cinzento e ressequido. Se um devoto de Aharadak matar uma criatura inteligente e derramar um pouco do sangue dela no coração, ele volta à “vida”, ficando vermelho e pulsante. Enquanto o coração corrompido estiver vivo, qualquer dano ou condição causado ao devoto será absorvido pelo item. O coração pode absorver até 100 pontos de dano e três condições. Quando isso acontecer, volta ao seu estado “morto”... até um novo sacrifício ser feito. O devoto não precisa estar em posse do coração para o efeito funcionar, apenas saber onde ele está. Isso significa que o devoto pode deixar o item escondido, mas, claro, quanto mais longe ele estiver, mais difícil será “revivê-lo” se necessário."),
    ("Tapeçaria da Guerra~Arsenal", "DA55", "T$ 35.000", "+2 em Guerra; estende o bônus ao grupo",
     "Esta tapeçaria velha e manchada de sangue mostra um campo de batalha, com imagens representando terreno, tropas e objetivos. Analisar a tapeçaria aguça a sua percepção estratégica — ela funciona como uma ferramenta aprimorada, fornecendo +2 em Guerra. Se você for um devoto de Arsenal, estiver em combate e gastar uma ação completa para analisar a tapeçaria, a magia do item se revela, com as imagens se movendo para representar a batalha na qual você está. Como parte da ação completa, você faz um teste de Guerra (CD 20). Se você passar, o bônus em Guerra se estende para todos os testes de perícia, seus e de seus aliados em alcance curto, até o fim da cena. Se passar por 20 ou mais (ou seja, se somar 40 ou mais no teste de Guerra), você e seus aliados em alcance curto recebem uma ação padrão adicional, cada um em seu próximo turno (apenas uma vez por cena). Analisar a tapeçaria requer as duas mãos."),
    ("Ossos Dracônicos~Kallyadranoch", "DA56", "T$ 90.000", "+2 em Força, Carisma e na CD das habilidades",
     "Este item possui a forma de um acessório — como um colar, máscara, colete ou par de brincos — feito de ossos especialmente densos e duros. Qualquer um que toque nos ossos dracônicos sente que eles emanam uma tênue energia — calor, frio, estática ou outra, conforme a natureza do dragão a partir do qual foram feitos. A energia é desconfortável, mas não a ponto de causar dano ou impor qualquer penalidade. Se forem vestidos, os ossos dracônicos fornecem +4 em Intimidação e –2 em Diplomacia. Se forem vestidos por um devoto de Kallyadranoch, emprestam o poder armazenado neles, fornecendo também +2 em Força, +2 em Carisma e +2 na CD de todas as habilidades do devoto."),
)

# Quadro avulso, junto da ficha dos muhir. O livro a chama de armadura específica maior.
add("mag-armaduras", MAI,
    ("Armadura dos Neladriel", "DA282", "T$ 65.000", "Meia armadura de mitral que conta como leve",
     "Meia armadura reforçada guardiã de mitral, de placas levíssimas. Conta como armadura leve para somar sua Destreza à Defesa e para usar habilidades que uma armadura pesada impede, como Escaramuça e Evasão.\n\n"
     "Só os muhir têm uma, além dos heróis que a ganharam de presente dos celestiais."),
)

# ======================== AMEAÇAS DE ARTON — novos itens mágicos (p. 402–403; artefatos ficam de fora)
add("mag-armas", MED,
    ("Pistola Demoníaca", "AM403", "T$ 72.250", "Sempre carregada; impulso homicida",
     "Esta pistola ameaçadora formidável e profana não pode ser fabricada por nenhum meio conhecido por mortais e só pode ser obtida através de um pacto com um demônio da pólvora (veja p. 255). Uma pistola demoníaca está sempre carregada e não precisa de munição. Uma vez por dia, em um momento escolhido pelo mestre (ou na primeira ocasião em que houver outras pessoas próximas), o portador da arma é atingido pelo impulso homicida de disparar contra uma criatura inteligente aleatória à vista (incluindo aliados). O portador pode resistir a esse impulso por este dia passando em um teste de Vontade (CD 25). Qualquer medida para evitar acidentes (manter a pistola guardada, descarregada ou mesmo trancada e fora de alcance) fracassa automaticamente; quando o portador cede ao impulso assassino, a arma surge magicamente em suas mãos. Caso o portador da pistola seja morto, a arma desaparece."),
    ("Uyzrrak Da’ukthra", "AM403", "T$ 78.050", "Duyshidakk: +2d8 de dano e encanto extra",
     "Este machado de guerra magnífico aumentado atroz de adamante é marcado com escrita goblinoide em sua lâmina e aparenta já ter visto inúmeras batalhas. Quando empunhado por um duyshidakk, causa +2d8 pontos de dano contra qualquer criatura não duyshidakk e recebe um encanto adicional, conforme o elemento do círculo intermediário do Akzath mais próximo do portador: Luz, Sagrado; Nós, Piedoso; Dentro, Defensor; Estagnação, Excruciante; Trevas, Profano; Fora, Arremesso; Eles, Dilacerante; Movimento, Energético. A critério do mestre, se o portador do machado se tornar mais próximo de outro elemento, o encanto muda de acordo."),
)
add("mag-armaduras", MEN,
    ("Grilhão de Descrença", "AM402", "T$ 24.000", "Armadura amaldiçoada que não sai do corpo",
     "Esta armadura completa reforçada e selada contém uma forte maldição divina: uma vez vestida, não pode ser retirada. Qualquer criatura que chegue a 0 PV vestindo esta armadura não pode ser ressuscitada e se torna um guerreiro perpétuo (veja p. 139). Se de alguma forma a maldição for removida (como por dissipar o item ou quebrar a maldição), ela se transforma numa armadura completa reforçada e selada com um encanto aleatório (veja Tormenta20, p. 338). Uma armadura grilhão de descrença não pode ser fabricada e é encontrada apenas em guerreiros perpétuos."),
)
add("mag-esotericos", MED,
    ("Pilão Conspurcado", "AM403", "T$ 21.000", "Costela de lich; encantamento e necromancia –1 PM",
     "Este pequeno pilão de madeira de aparência sinistra é decorado com símbolos místicos entalhados e fragmentos de ossos encravados. Conta como uma costela de lich. Além dos benefícios desse esotérico, o custo de suas magias de encantamento e necromancia lançadas pela varinha diminui em –1 PM e a CD para resistir a elas aumenta em +2."),
)
add("mag-esotericos", MAI,
    ("Fragmento de Filactério", "AM402", "T$ 90.000", "Costela de lich poderosa; +20 PM",
     "Mesmo após a destruição do filactério de um lich, uma parte do poder mágico da criatura pode permanecer, geralmente em seu maior fragmento. Um fragmento de filactério conta como uma costela de lich poderosa que fornece +20 PM (somente após um dia de uso). Um fragmento só pode ser obtido de um filactério estilhaçado e não pode ser fabricado."),
)
add("mag-acessorios", MAI,
    ("Chifre de Unicórnio", "AM402", "T$ 120.000", "Curar Ferimentos e Purificação; espada curta formidável",
     "Um chifre de unicórnio é um poderoso item mágico de cura. Se estiver empunhando o chifre, você pode lançar Curar Ferimentos e Purificação; caso já conheça essas magias, seu custo diminui em –1 PM, cumulativo com outras reduções. Ele também pode ser usado para lançar a magia Segunda Chance, mas perde todos os poderes após isso. Por fim, ele pode ser empunhado como uma espada curta formidável.\n\n"
     "Mesmo sem seus poderes, o chifre pode ser transformado em 12 doses de pó de chifre, um poderoso ingrediente para preparados e poções. Misturar uma dose desse pó aos ingredientes de um preparado ou poção aumenta cada dado de cura do efeito do item em dois passos (até um máximo de d12).\n\n"
     "Ainda que o simples ato de portar um chifre de unicórnio não seja necessariamente maligno, muitos devotos, sobretudo de Allihanna e Marah, poderão questionar a origem do chifre. Chifres de unicórnio não podem ser fabricados, e são obtidos apenas de um unicórnio morto."),
)

# ======================== BESTIÁRIO DE ARTON — quadro avulso, junto da ficha de Judara
add("mag-acessorios", MAI,
    ("Amuleto de Neruíte", "BE147", "—", "Protege o sono; redução de dano psíquico 20",
     "Pingente nascido da ascensão de Neruíte, a Deusa Menor do Sono. Não pode ser fabricado, e o livro não dá preço a ele.\n\n"
     "Vestido, protege com magia seu sono e seus sonhos: ao descansar em condições normais ou melhores, sua recuperação de PM aumenta em um passo. Você também recebe redução de dano psíquico 20 e, diante de um efeito em que um teste de Vontade reduz a perda de PM à metade, não perde nada se passar e só perde a metade se falhar."),
)

for tabela, grupos in ITENS.items():
    tab(tabela, "I", [(cat, grupos[cat]) for cat in CATS if grupos[cat]])

# ---------------------------------------------------------------- MODIFICAÇÕES CORPORAIS
# O que se compra para pôr no próprio corpo. Não são itens mágicos específicos nem têm categoria.
# As regras comuns a todos os implantes, ou a todos os simbiontes, vão no fim de cada descrição.
IMPLANTE = ("Implante. Conta como poder. Cada um impõe –2 em Adestramento, Diplomacia e Fortitude. O máximo é um por "
            "ponto de Constituição (mínimo 1). O preço inclui a cirurgia na clínica do Grêmio dos Médicos Monstros e "
            "cai pela metade se você levar a parte da criatura.\n\n"
            "Cirurgia. Leva um dia. A recuperação é um teste estendido de Fortitude (CD 25, 3 sucessos), com um "
            "teste por dia. Na falha total, o corpo rejeita o implante: ou ele é retirado, e se perde, ou o paciente "
            "morre.")
SIMBIONTE = ("Simbionte. Ocupa o espaço de um item vestido e conta como dois poderes da Tormenta. Ao recebê-lo, faça um "
             "teste de Constituição (CD 10, +1 por outro poder da Tormenta que já tenha). Se falhar, ele não funciona, "
             "mas ocupa o espaço mesmo assim e custa 1 ponto de Carisma. Não há como removê-lo, e é raro achar um à "
             "venda.")


def implante(nome, preco, efeito, descricao):
    return (nome, "HA150", preco, efeito, f"{descricao}\n\n{IMPLANTE}")


def simbionte(nome, preco, efeito, descricao):
    return (nome, "AM61", preco, efeito, f"{descricao}\n\n{SIMBIONTE}")


tab("mag-corpo", "I", [
    ("Implantes dos Médicos Monstros", [
        implante("Asas", "T$ 20.000", "Voo igual ao deslocamento base; vulnerável no ar",
                 "Você voa com deslocamento igual ao seu deslocamento base, mas fica vulnerável enquanto voa."),
        implante("Braço de Ogro", "T$ 36.000", "+2 em Força; alcance natural +1,5m",
                 "Toma o lugar de um dos seus braços. Você recebe +2 em Força, e seu alcance natural com esse braço "
                 "aumenta em +1,5m."),
        implante("Cauda com Ferrão", "T$ 27.000", "Ferrão (1d6) como ataque extra e com veneno",
                 "Arma natural de ferrão (1d6, x2, perfuração). Uma vez por rodada, ao agredir com outra arma, você "
                 "pode gastar 1 PM para um ataque corpo a corpo extra com ele. Ao causar dano com o ferrão, pode "
                 "gastar 1 PM para envenenar a vítima, que perde 1d12 PV."),
        implante("Escamas", "T$ 12.000", "+2 na Defesa (+5 com o segundo implante)",
                 "+2 na Defesa. Você pode receber este implante uma segunda vez, e o bônus passa a +5."),
        implante("Garras", "T$ 27.000", "Garras (1d6) como ataque extra",
                 "Suas mãos viram armas naturais de garra (1d6 cada, x2, corte). Uma vez por rodada, ao agredir com uma "
                 "arma, você pode gastar 1 PM para um ataque corpo a corpo extra com uma garra que esteja livre e ainda "
                 "não tenha atacado no turno. Se tiver habilidades que pedem uma arma secundária, como Estilo de Duas "
                 "Armas, pode usá-las com as garras em vez disso."),
        implante("Olho Anulador", "T$ 30.000", "Dissipar Magia num cone de 9m",
                 "Olho de tirano ocular, posto no peito. Você pode lançar Dissipar Magia, mas só num cone de 9m e com "
                 "Vontade no lugar do teste de Misticismo."),
        implante("Olho Desintegrador", "T$ 50.000", "Lança Desintegrar",
                 "Olho de tirano ocular na ponta de uma haste, em geral nas costas. Você pode lançar Desintegrar "
                 "(atributo-chave Constituição)."),
        implante("Olho Petrificante", "T$ 18.000", "Habilidade Olhar Atordoante",
                 "Olho de basilisco. Você recebe a habilidade Olhar Atordoante (Tormenta20, p. 29). Se já a tem, a CD "
                 "para resistir a ela aumenta em +2."),
        implante("Patas de Aranha", "T$ 12.000", "Escalada igual ao deslocamento base",
                 "Dois pares de patas de aranha gigante, postos no tronco. Não atacam, mas dão deslocamento de escalada "
                 "igual ao seu deslocamento base. Se você já tem um, ele aumenta em +6m."),
        implante("Tentáculo com Garras", "T$ 27.000", "Tentáculo (1d4) como ataque extra; alcance +1,5m",
                 "Arma natural de tentáculo (1d4, x2, impacto), com a qual seu alcance natural aumenta em +1,5m. Uma "
                 "vez por rodada, ao agredir com outra arma, você pode gastar 1 PM para um ataque corpo a corpo extra "
                 "com ele."),
    ]),
    ("Simbiontes do Devorador", [
        simbionte("Armadura do Devorador", "T$ 54.000", "Armadura completa de matéria vermelha que sai do corpo",
                  "Com uma ação livre, carapaças cobrem seu corpo e funcionam como uma armadura completa espinhosa "
                  "selada sob medida de matéria vermelha, que não exige proficiência. Enquanto ela dura, você não "
                  "precisa respirar. Desativá-la é outra ação livre.\n\n"
                  "Quando você sofre dano, ela se ativa sozinha, como reação, a menos que você passe num teste de "
                  "Vontade (CD 10 + o dano sofrido). Cada ativação custa 1d4 PV e destrói qualquer outra armadura que "
                  "você esteja vestindo."),
        simbionte("Asas do Devorador", "T$ 27.000", "Voo por 2 PM, sustentado",
                  "Gaste 2 PM para abrir as asas e receber deslocamento de voo igual ao seu deslocamento em terra, com "
                  "duração sustentada."),
        simbionte("Flagelo do Devorador", "T$ 33.000", "Escudo leve de matéria vermelha; Jato Corrosivo",
                  "Preso ao antebraço, conta como um escudo leve de matéria vermelha. Você também pode lançar Jato "
                  "Corrosivo com uma ação de movimento. Se aprender essa magia, ela custa –1 PM."),
        simbionte("Mente do Devorador", "T$ 34.000", "+1 em Inteligência e Sabedoria; uma magia de encantamento",
                  "+1 em Inteligência e Sabedoria, cumulativo com outros itens. Ao receber o simbionte, escolha uma "
                  "magia arcana de encantamento de 1º círculo: você pode lançá-la (atributo-chave Inteligência ou "
                  "Sabedoria). Se aprender essa magia, ela custa –1 PM."),
        simbionte("Olhos do Devorador", "T$ 34.000", "+5 em Percepção; vê no escuro; Visão da Verdade",
                  "Tomam o lugar dos seus olhos. Você recebe +5 em Percepção, enxerga no escuro, inclusive na escuridão "
                  "mágica, e não pode ser flanqueado. Também pode lançar Visão da Verdade. Se aprender essa magia, ela "
                  "custa –1 PM."),
    ]),
    ("Tatuagens", [
        ("Tatuagem Mística", "AT479", "T$ 1.000", "+1 na Defesa, resistência a magia +2 ou uma magia",
         "Arte dos tatuadores tamalus de Khubar, feita com Ofício (tatuador). Escolha um benefício: +1 na Defesa, "
         "resistência a magia +2 ou lançar uma magia de 1º círculo (atributo-chave Sabedoria).\n\n"
         "Só funciona à vista e, enquanto está exposta, ocupa o espaço de um item vestido. A primeira custa T$ 1.000, a "
         "segunda T$ 2.000, e assim por diante."),
    ]),
])

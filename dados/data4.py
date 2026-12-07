# Itens mágicos do Livro Básico (Edição Jogo do Ano), com resumos para consulta.
# E (efeito): (nome, fonte, preço, espaços, efeito resumido, descrição)

from data3 import T, tab

tab("magicos", "E", [
    ("Acessórios mágicos", [
        ("Anel da Proteção", "LB342", "T$ 9.000", "1", "+2 na Defesa",
         "Enquanto você usa o anel, sua Defesa aumenta em 2."),
        ("Anel de Invisibilidade", "LB342", "T$ 21.000", "1", "Concede Invisibilidade",
         "O anel torna você invisível. Atacar ou lançar uma magia ofensiva encerra o efeito. Use uma ação padrão para tirar e recolocar o anel e reativá-lo."),
        ("Bainha Mágica", "LB342", "T$ 3.000", "1", "Arma Mágica sem gasto de PM",
         "A bainha se ajusta a qualquer arma de corpo a corpo. Você pode lançar Arma Mágica sem gastar PM na arma guardada nela."),
        ("Botas Velozes", "LB342", "T$ 25.500", "1", "+3 m no deslocamento e Velocidade",
         "Aumentam seu deslocamento em 3 m e permitem lançar Velocidade sobre si."),
        ("Chapéu do Disfarce", "LB343", "T$ 6.000", "1", "Disfarce Ilusório sem gasto de PM",
         "Permite lançar Disfarce Ilusório com CD baseada em Carisma e +20 em Enganação para disfarces. A ilusão abrange cheiro e tato, e não aceita outros aprimoramentos."),
        ("Corda da Escalada", "LB343", "T$ 3.000", "1", "Move-se e se fixa sob comando",
         "Corda de 15 m que suporta até 120 espaços ou seis criaturas Médias. Com uma ação de movimento, ordene que ela se desloque a 3 m por rodada para se prender, se soltar ou retornar."),
    ]),
    ("Armas mágicas", [
        ("Arco do Poder", "LB336", "T$ 90.000", "2", "Cria flechas de energia",
         "Arco longo formidável que produz corda e flecha de energia ao ser empunhado e puxado. Consulte a página de referência para os efeitos de cada tipo de flecha."),
    ]),
    ("Armaduras e escudos mágicos", [
        ("Armadura da Luz", "LB340", "T$ 150.000", "5", "Resistência a dano igual ao Carisma",
         "Armadura completa reforçada, guardiã e zelosa, banhada a ouro. A resistência se aplica a quem segue um código de conduta ou é devoto de uma divindade do Bem."),
        ("Cota Élfica", "LB340", "T$ 30.000", "5", "Aplica Destreza à Defesa",
         "Cota de malha defensora de mitral. Você soma a Destreza à Defesa como faria com uma armadura leve."),
        ("Escudo do Eclipse", "LB340", "T$ 70.000", "2", "Resistência a trevas 10 e Escuridão",
         "Escudo pesado defensor. Concede resistência a trevas 10 e acrescenta 1d8 de trevas aos ataques feitos com o escudo. Lançar Escuridão custa 2 PM e uma ação de movimento."),
    ]),
])

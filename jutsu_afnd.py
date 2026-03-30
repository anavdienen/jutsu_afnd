class AFND:
    def __init__(self, transicoes, estado_inicial, estados_finais):
        self.transicoes = transicoes
        self.estado_inicial = estado_inicial
        self.estados_finais = estados_finais

    def processar(self, entrada):
        estados_atuais = {self.estado_inicial}

        for simbolo in entrada:
            novos_estados = set()

            for estado in estados_atuais:
                chave = (estado, simbolo)
                if chave in self.transicoes:
                    novos_estados.update(self.transicoes[chave])

            estados_atuais = novos_estados

        return estados_atuais

transicoes = {
    ("q0", "tigre"): ["q1_katon"],
    ("q1_katon", "cobra"): ["q2_katon"],
    ("q2_katon", "macaco"): ["q3_katon"],
    ("q3_katon", "javali"): ["q4_katon"],
    ("q4_katon", "cavalo"): ["q5_katon"],
    ("q5_katon", "tigre"): ["qf_katon"],

    ("q0", "boi"): ["q1_chidori"],
    ("q1_chidori", "coelho"): ["q2_chidori"],
    ("q2_chidori", "macaco"): ["qf_chidori"],

    ("q0", "cachorro"): ["q1_raiton"],
    ("q1_raiton", "tigre"): ["q2_raiton"],
    ("q2_raiton", "macaco"): ["qf_raiton"],

    ("q0", "serpente"): ["q1_suiton"],
    ("q1_suiton", "tigre"): ["q2_suiton"],
    ("q2_suiton", "dragao"): ["qf_suiton"],

    ("q0", "passaro"): ["q1_fuuton"],
    ("q1_fuuton", "rato"): ["q2_fuuton"],
    ("q2_fuuton", "tigre"): ["qf_fuuton"],
}

estados_finais = {
    "qf_katon": "Katon: Goukakyuu no Jutsu",
    "qf_chidori": "Chidori",
    "qf_raiton": "Raiton: Jutsu Elétrico",
    "qf_suiton": "Suiton: Jutsu de Água",
    "qf_fuuton": "Fuuton: Jutsu de Vento"
}

def main():
    print("= Identificador de Jutsu (AFND) =")
    print("Digite os selos separados por espaço:")
    print("Exemplo: tigre cobra macaco javali cavalo tigre\n")

    entrada = input("Selos: ").lower().split()

    afnd = AFND(transicoes, "q0", estados_finais)
    resultado = afnd.processar(entrada)

    jutsus_detectados = [
        estados_finais[estado]
        for estado in resultado
        if estado in estados_finais
    ]

    if jutsus_detectados:
        print("\n Jutsu identificado:")
        for jutsu in jutsus_detectados:
            print("-", jutsu)
    else:
        print("\n Nenhum jutsu reconhecido.")


if __name__ == "__main__":
    main()
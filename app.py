import customtkinter as ctk
from tkinter import messagebox

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Orçamento de Aluguel")
        self.geometry("817x500")

        # Variáveis
        self.tipo_var = ctk.StringVar(value="Apartamento")
        self.quartos_extra_var = ctk.BooleanVar(value=False)
        self.garagem_var = ctk.BooleanVar(value=False)
        self.vagas_estacionamento_var = ctk.IntVar(value=2)
        self.vagas_extra_var = ctk.IntVar(value=0)
        self.sem_criancas_var = ctk.BooleanVar(value=False)

        # Widgets
        self.label_tipo = ctk.CTkLabel(self, text="Tipo de Imóvel:")
        self.label_tipo.pack(pady=10)
        self.option_tipo = ctk.CTkOptionMenu(self, values=["Apartamento", "Casa", "Estúdio"], variable=self.tipo_var, command=self.atualizar_opcoes)
        self.option_tipo.pack()

        # Frame para opções de Apartamento/Casa
        self.frame_apto_casa = ctk.CTkFrame(self)
        self.frame_apto_casa.pack(pady=10)

        self.check_quartos_extra = ctk.CTkCheckBox(self.frame_apto_casa, text="2 Quartos", variable=self.quartos_extra_var)
        self.check_quartos_extra.pack(anchor="w")
        self.check_garagem = ctk.CTkCheckBox(self.frame_apto_casa, text="Vaga de Garagem (+R$300)", variable=self.garagem_var)
        self.check_garagem.pack(anchor="w")
        self.check_sem_criancas = ctk.CTkCheckBox(self.frame_apto_casa, text="Sem Crianças (5% desconto em Apartamentos)", variable=self.sem_criancas_var)
        self.check_sem_criancas.pack(anchor="w")

        # Frame para opções de Estúdio
        self.frame_estudio = ctk.CTkFrame(self)
        self.frame_estudio.pack(pady=10)

        self.label_vagas = ctk.CTkLabel(self.frame_estudio, text="Vagas de Estacionamento (base 2 por R$250):")
        self.label_vagas.pack(anchor="w")
        self.entry_vagas_extra = ctk.CTkEntry(self.frame_estudio, textvariable=self.vagas_extra_var, placeholder_text="Vagas extras (+R$60 cada)")
        self.entry_vagas_extra.pack()

        # Botão Calcular
        self.btn_calcular = ctk.CTkButton(self, text="Calcular Orçamento", command=self.calcular)
        self.btn_calcular.pack(pady=20)

        # Área de resultado
        self.label_resultado = ctk.CTkLabel(self, text="")
        self.label_resultado.pack(pady=10)

        # Botão Gerar CSV
        self.btn_csv = ctk.CTkButton(self, text="Gerar CSV", command=self.gerar_csv, state="disabled")
        self.btn_csv.pack(pady=10)

        self.atualizar_opcoes(self.tipo_var.get())

        # Variáveis para resultados
        self.valor_mensal = 0
        self.valor_contrato_parcela = 0

    def atualizar_opcoes(self, tipo):
        if tipo == "Estúdio":
            self.frame_apto_casa.pack_forget()
            self.frame_estudio.pack(pady=10)
            self.check_sem_criancas.configure(state="disabled")
        else:
            self.frame_estudio.pack_forget()
            self.frame_apto_casa.pack(pady=10)
            if tipo == "Apartamento":
                self.check_sem_criancas.configure(state="normal")
            else:
                self.check_sem_criancas.configure(state="disabled")
                self.sem_criancas_var.set(False)

    def calcular(self):
        tipo = self.tipo_var.get()
        if tipo == "Apartamento":
            base = 700
            if self.quartos_extra_var.get():
                base += 200
            if self.garagem_var.get():
                base += 300
            if self.sem_criancas_var.get():
                base *= 0.95
        elif tipo == "Casa":
            base = 900
            if self.quartos_extra_var.get():
                base += 250
            if self.garagem_var.get():
                base += 300
        elif tipo == "Estúdio":
            base = 1200
            vagas_extra = self.vagas_extra_var.get()
            base += 250  # base 2 vagas
            base += vagas_extra * 60

        self.valor_mensal = base
        contrato = 2000
        self.valor_contrato_parcela = contrato / 5

        resultado = f"Valor Mensal do Aluguel: R${self.valor_mensal:.2f}\nValor do Contrato (5x): R${self.valor_contrato_parcela:.2f} cada"
        self.label_resultado.configure(text=resultado)
        self.btn_csv.configure(state="normal")

    def gerar_csv(self):
        import csv
        with open("orcamento.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Parcela", "Valor"])
            for i in range(1, 13):
                writer.writerow([i, self.valor_mensal])
        messagebox.showinfo("Sucesso", "Arquivo orcamento.csv gerado com sucesso!")

if __name__ == "__main__":
    app = App()
    app.mainloop()
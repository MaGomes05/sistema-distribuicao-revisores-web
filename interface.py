import customtkinter as ctk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from PIL import Image
from datetime import datetime

from banco import (
    cadastrar_posse,
    obter_juizes_atuais,
    excluir_posse
)

from revisores import calcular_revisores


# ---------------- CONFIGURAÇÕES ----------------

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ---------------- JANELA ----------------

        self.title("Sistema de Distribuição de Revisores")
        self.geometry("1450x820")
        self.minsize(1300, 750)

        self.configure(fg_color="#ECEFF3")

        # ---------------- GRID PRINCIPAL ----------------

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # cria as áreas da tela
        self.criar_header()
        self.criar_corpo()

        self.criar_formulario()
        self.criar_tabela()

        self.atualizar()

    # ==========================================================
    # HEADER
    # ==========================================================

    def criar_header(self):

        self.header = ctk.CTkFrame(
            self,
            height=75,
            fg_color="#0D3B66",
            corner_radius=0
        )

        self.header.grid(
            row=0,
            column=0,
            sticky="ew"
        )

        self.header.grid_columnconfigure(1, weight=1)

        # ---------- LOGO ----------

        try:

            logo = ctk.CTkImage(
                light_image=Image.open("imagens/logo_tre.png"),
                dark_image=Image.open("imagens/logo_tre.png"),
                size=(50, 50)
            )

            self.logo = logo

            ctk.CTkLabel(
                self.header,
                image=self.logo,
                text=""
            ).grid(
                row=0,
                column=0,
                padx=20,
                pady=10
            )

        except:

            # Caso o logo ainda não exista
            ctk.CTkLabel(
                self.header,
                text="🏛",
                font=("Arial", 30),
                text_color="white"
            ).grid(
                row=0,
                column=0,
                padx=20
            )

        # ---------- TÍTULO ----------

        titulo = ctk.CTkFrame(
            self.header,
            fg_color="transparent"
        )

        titulo.grid(
            row=0,
            column=1,
            sticky="w"
        )

        ctk.CTkLabel(
            titulo,
            text="Sistema de Distribuição de Revisores",
            font=("Segoe UI", 24, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            titulo,
            text="Tribunal Regional Eleitoral da Paraíba",
            font=("Segoe UI", 13),
            text_color="#DCE8F4"
        ).pack(anchor="w")

    # ==========================================================
    # CORPO
    # ==========================================================

    def criar_corpo(self):

        self.body = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.body.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=20,
            pady=20
        )

        self.body.grid_rowconfigure(0, weight=1)

        self.body.grid_columnconfigure(0, weight=0)
        self.body.grid_columnconfigure(1, weight=1)

        self.criar_sidebar()

        # ESTE FRAME RECEBERÁ O FORMULÁRIO E A TABELA
        # (será usado na Parte 2)

        self.center = ctk.CTkFrame(
            self.body,
            fg_color="transparent"
        )

        self.center.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(20, 0)
        )


    # ==========================================================
    # SIDEBAR
    # ==========================================================

    def criar_sidebar(self):

        self.sidebar = ctk.CTkScrollableFrame(
            self.body,
            width=270,
            fg_color="white",
            corner_radius=15
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        # =====================================================
        # TÍTULO
        # =====================================================

        ctk.CTkLabel(
            self.sidebar,
            text="🏛",
            font=("Segoe UI Emoji", 48)
        ).pack(pady=(25, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="Sistema de\nDistribuição de Revisores",
            font=("Segoe UI", 18, "bold"),
            justify="center"
        ).pack()

        ctk.CTkLabel(
            self.sidebar,
            text="Tribunal Regional Eleitoral\n da Paraíba",
            font=("Segoe UI", 12),
            text_color="gray50",
            justify="center"
        ).pack(pady=(5, 20))

        # =====================================================
        # REGRAS
        # =====================================================

        regras = ctk.CTkFrame(
            self.sidebar,
            fg_color="#F4F6F8",
            corner_radius=10
        )

        regras.pack(fill="x", padx=15, pady=5)

        ctk.CTkLabel(
            regras,
            text="📋 Regras da Distribuição",
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", padx=12, pady=(10, 8))

        texto = (
            "📌 CONTEXTO\n\n"
            "✅ Ações Penais Originárias\n"
            "✅ Revisão Criminal\n"
            "❌ Embargos de Declaração\n\n"

            "⚖️ REGRAS\n\n"
            "• A ordem dos gabinetes é definida pela data de posse.\n\n"
            "• O revisor é o gabinete imediatamente seguinte na ordem de antiguidade.\n\n"
            "• O gabinete do juiz mais recente revisa o gabinete mais antigo, formando um ciclo.\n\n"
            "• Toda alteração de posse atualiza automaticamente a distribuição dos revisores."
        )

        ctk.CTkLabel(
            regras,
            text=texto,
            justify="left",
            wraplength=220,
            font=("Segoe UI", 11)
        ).pack(anchor="w", padx=12, pady=(0, 12))

        # =====================================================
        # STATUS
        # =====================================================

        status = ctk.CTkFrame(
            self.sidebar,
            fg_color="#F4F6F8",
            corner_radius=10
        )

        status.pack(fill="x", padx=15, pady=10)

        ctk.CTkLabel(
            status,
            text="📊 Situação Atual",
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", padx=12, pady=(10, 8))

        self.lbl_total = ctk.CTkLabel(
            status,
            text="0",
            font=("Segoe UI", 36, "bold"),
            text_color="#0D3B66"
        )

        self.lbl_total.pack()

        ctk.CTkLabel(
            status,
            text="Gabinetes cadastrados",
            font=("Segoe UI", 11)
        ).pack(pady=(0, 10))

        # =====================================================
        # RODAPÉ
        # =====================================================

        rodape = ctk.CTkFrame(
            self.sidebar,
            fg_color="#F4F6F8",
            corner_radius=10
        )

        rodape.pack(fill="x", padx=15, pady=(10, 15))

        ctk.CTkLabel(
            rodape,
            text="💡 Dica",
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=12, pady=(10, 5))

        ctk.CTkLabel(
            rodape,
            text="Selecione um registro na tabela para editar ou excluir um gabinete.",
            wraplength=220,
            justify="left",
            font=("Segoe UI", 11)
        ).pack(anchor="w", padx=12, pady=(0, 12))

        # Desenvolvedor

        ctk.CTkLabel(
            self.sidebar,
            text="Versão 1.0\nDesenvolvido por\nMaria Antonia de Paula Gomes - SEAPE",
            justify="center",
            text_color="gray50",
            font=("Segoe UI", 10)
        ).pack(side="bottom", pady=15)

    # ==========================================================
    # FORMULÁRIO
    # ==========================================================

    def criar_formulario(self):

        # CARD PRINCIPAL
        self.card_form = ctk.CTkFrame(
            self.center,
            fg_color="white",
            corner_radius=15
        )

        self.card_form.pack(
            fill="x",
            pady=(0, 20)
        )

        # --------------------------------------------------

        ctk.CTkLabel(
            self.card_form,
            text="Registrar / Editar Posse",
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=25, pady=(20, 15))

        # --------------------------------------------------

        form = ctk.CTkFrame(
            self.card_form,
            fg_color="transparent"
        )

        form.pack(
            fill="x",
            padx=25,
            pady=(0, 20)
        )

        form.grid_columnconfigure(1, weight=1)

        # ===============================
        # GABINETE
        # ===============================

        ctk.CTkLabel(
            form,
            text="Gabinete",
            font=("Segoe UI", 13)
        ).grid(row=0, column=0, sticky="w", pady=10)

        self.gabinete_entry = ctk.CTkComboBox(
            form,
            values=["1", "2", "3", "4", "5", "6"],
            width=120
        )

        self.gabinete_entry.grid(
            row=0,
            column=1,
            sticky="w"
        )

        # ===============================
        # JUIZ
        # ===============================

        ctk.CTkLabel(
            form,
            text="Relator",
            font=("Segoe UI", 13)
        ).grid(row=1, column=0, sticky="w", pady=10)

        self.juiz_entry = ctk.CTkEntry(
            form,
            width=400,
            placeholder_text="Nome do juiz"
        )

        self.juiz_entry.grid(
            row=1,
            column=1,
            sticky="ew"
        )

        # ===============================
        # DATA
        # ===============================

        ctk.CTkLabel(
            form,
            text="Data da Posse",
            font=("Segoe UI", 13)
        ).grid(row=2, column=0, sticky="w", pady=10)

        self.data_entry = DateEntry(
            form,
            width=18,
            date_pattern="dd/MM/yyyy",
            locale="pt_BR"
        )

        self.data_entry.grid(
            row=2,
            column=1,
            sticky="w"
        )

        # ===============================
        # BOTÕES
        # ===============================

        botoes = ctk.CTkFrame(
            self.card_form,
            fg_color="transparent"
        )

        botoes.pack(
            fill="x",
            padx=25,
            pady=(0, 20)
        )

        # ---------------- SALVAR ----------------

        self.btn_salvar = ctk.CTkButton(
            botoes,
            text="💾 Salvar",
            width=140,
            height=38,
            command=self.registrar
        )

        self.btn_salvar.pack(
            side="left",
            padx=(0, 10)
        )

        # ---------------- LIMPAR ----------------

        self.btn_limpar = ctk.CTkButton(
            botoes,
            text="🧹 Limpar",
            width=140,
            height=38,
            fg_color="#6C757D",
            hover_color="#5A6268",
            command=self.limpar_campos
        )

        self.btn_limpar.pack(
            side="left",
            padx=10
        )

        # ---------------- EXCLUIR ----------------

        self.btn_excluir = ctk.CTkButton(
            botoes,
            text="🗑 Excluir",
            width=140,
            height=38,
            fg_color="#C62828",
            hover_color="#B71C1C",
            command=self.excluir
        )

        self.btn_excluir.pack(
            side="left",
            padx=10
        )


    def limpar_campos(self):

        self.gabinete_entry.set("1")

        self.juiz_entry.delete(0, "end")

        self.data_entry.set_date(datetime.now())

    
    # ==========================================================
    # TABELA
    # ==========================================================

    def criar_tabela(self):

        # CARD
        self.card_tabela = ctk.CTkFrame(
            self.center,
            fg_color="white",
            corner_radius=15
        )

        self.card_tabela.pack(
            fill="both",
            expand=True
        )

        # ------------------------------------------

        ctk.CTkLabel(
            self.card_tabela,
            text="Distribuição Atual dos Revisores",
            font=("Segoe UI", 20, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 15)
        )

        # ------------------------------------------

        tabela_frame = ctk.CTkFrame(
            self.card_tabela,
            fg_color="transparent"
        )

        tabela_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        # ==========================================
        # ESTILO
        # ==========================================

        style = ttk.Style()

        style.theme_use("default")

        style.configure(
            "Treeview",
            font=("Segoe UI", 11),
            rowheight=34,
            background="white",
            fieldbackground="white",
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#D9E8FF")],
            foreground=[("selected", "black")]
        )

        # ==========================================
        # SCROLL
        # ==========================================

        scrollbar = ttk.Scrollbar(
            tabela_frame,
            orient="vertical"
        )

        # ==========================================
        # TREEVIEW
        # ==========================================

        self.table = ttk.Treeview(
            tabela_frame,
            columns=(
                "gab",
                "juiz",
                "data",
                "rev_gab",
                "rev_nome"
            ),
            show="headings",
            height=18,
            yscrollcommand=scrollbar.set,
            selectmode="browse"
        )

        scrollbar.config(command=self.table.yview)

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.table.pack(
            fill="both",
            expand=True
        )

        # ==========================================
        # CABEÇALHOS
        # ==========================================

        self.table.heading(
            "gab",
            text="Gab."
        )

        self.table.heading(
            "juiz",
            text="Relator"
        )

        self.table.heading(
            "data",
            text="Posse"
        )

        self.table.heading(
            "rev_gab",
            text="Gab. Revisor"
        )

        self.table.heading(
            "rev_nome",
            text="Revisor"
        )

        # ==========================================
        # LARGURA DAS COLUNAS
        # ==========================================

        self.table.column(
            "gab",
            width=70,
            anchor="center"
        )

        self.table.column(
            "juiz",
            width=250
        )

        self.table.column(
            "data",
            width=120,
            anchor="center"
        )

        self.table.column(
            "rev_gab",
            width=120,
            anchor="center"
        )

        self.table.column(
            "rev_nome",
            width=250
        )

        # ==========================================
        # CLIQUE NA LINHA
        # ==========================================

        self.table.bind(
            "<<TreeviewSelect>>",
            self.selecionar_linha
        )

    # ==========================================================
    # SELEÇÃO DA TABELA
    # ==========================================================

    def selecionar_linha(self, event):

        selecionado = self.table.selection()

        if not selecionado:
            return

        valores = self.table.item(selecionado[0])["values"]

        gabinete = valores[0]
        juiz = valores[1]
        data = valores[2]

        self.gabinete_entry.set(str(gabinete))

        self.juiz_entry.delete(0, "end")
        self.juiz_entry.insert(0, juiz)

        self.data_entry.set_date(
            datetime.strptime(data, "%d/%m/%Y")
        )

    
    def registrar(self):

        try:

            gabinete = int(self.gabinete_entry.get())
            juiz = self.juiz_entry.get().strip()

            data = datetime.strptime(
                self.data_entry.get(),
                "%d/%m/%Y"
            ).strftime("%Y-%m-%d")

            if juiz == "":
                messagebox.showwarning(
                    "Aviso",
                    "Informe o nome do relator."
                )
                return

            cadastrar_posse(
                gabinete,
                juiz,
                data
            )

            messagebox.showinfo(
                "Sucesso",
                "Posse registrada com sucesso!"
            )

            self.atualizar()

            self.limpar_campos()

        except Exception as erro:

            messagebox.showerror(
                "Erro",
                str(erro)
            )

    def excluir(self):

        selecionado = self.table.selection()

        if not selecionado:

            messagebox.showwarning(
                "Aviso",
                "Selecione um gabinete."
            )

            return

        valores = self.table.item(
            selecionado[0]
        )["values"]

        gabinete = valores[0]
        juiz = valores[1]

        confirmar = messagebox.askyesno(
            "Excluir",
            f"Deseja excluir o gabinete {gabinete} ({juiz})?"
        )

        if not confirmar:
            return

        excluir_posse(gabinete)

        self.atualizar()

        self.limpar_campos()

    def atualizar(self):

        for item in self.table.get_children():
            self.table.delete(item)

        dados = obter_juizes_atuais()

        revisores = calcular_revisores(dados)

        for gabinete, juiz, data in dados:

            rev = revisores[gabinete]

            data_formatada = datetime.strptime(
                data,
                "%Y-%m-%d"
            ).strftime("%d/%m/%Y")

            self.table.insert(
                "",
                "end",
                values=(
                    gabinete,
                    juiz,
                    data_formatada,
                    rev["gabinete_revisor"],
                    rev["juiz_revisor"]
                )
            )

        self.lbl_total.configure(
            text=str(len(dados))
        )

    def limpar_campos(self):

        self.gabinete_entry.set("1")

        self.juiz_entry.delete(
            0,
            "end"
        )

        self.data_entry.set_date(
            datetime.today()
        )
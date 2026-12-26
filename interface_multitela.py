import customtkinter as ctk

# --- CONFIGURAÇÕES GERAIS ---
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# --- FUNÇÕES DE NAVEGAÇÃO ---
def esconder_todas_telas():
    frame_inicio.pack_forget()
    frame_controles.pack_forget()
    frame_ajustes.pack_forget()

def ir_para_menu_principal():
    esconder_todas_telas()
    frame_inicio.pack(fill="both", expand=True)

def ir_para_controles():
    esconder_todas_telas()
    frame_controles.pack(fill="both", expand=True)

def ir_para_ajustes():
    esconder_todas_telas()
    frame_ajustes.pack(fill="both", expand=True)

# --- FUNÇÕES DE ATUALIZAÇÃO DOS SLIDERS ---
def att_fluxo(v):
    lbl_fluxo_val.configure(text=f"{int(v)}")

def att_voltagem(v):
    lbl_volt_val.configure(text=f"{int(v)}")

def att_pressao(v):
    lbl_pres_val.configure(text=f"{int(v)}")

# --- JANELA PRINCIPAL ---
janela = ctk.CTk()
janela.title("H2 Control System")
janela.geometry("500x700")
janela.configure(fg_color="#121212")

# ==========================================================
# TELA 1: MENU PRINCIPAL
# ==========================================================
frame_inicio = ctk.CTkFrame(janela, fg_color="transparent")
frame_inicio.pack(fill="both", expand=True)

ctk.CTkLabel(frame_inicio, text="BANCADA H2", font=("Segoe UI", 32, "bold")).pack(pady=(80, 40))

ctk.CTkButton(frame_inicio, text="CONTROLE DE VÁLVULAS", width=300, height=55, corner_radius=12,
              font=("Segoe UI", 16, "bold"), command=ir_para_controles).pack(pady=10)

ctk.CTkButton(frame_inicio, text="AJUSTE DE COMPONENTES", width=300, height=55, corner_radius=12,
              font=("Segoe UI", 16, "bold"), fg_color="#6C5CE7", hover_color="#5849C4", 
              command=ir_para_ajustes).pack(pady=10)

# ==========================================================
# TELA 2: CONTROLE DE VÁLVULAS
# ==========================================================
frame_controles = ctk.CTkFrame(janela, fg_color="transparent")

ctk.CTkLabel(frame_controles, text="VÁLVULAS", font=("Segoe UI", 24, "bold"), text_color="#AAAAAA").pack(pady=(50, 30))

ctk.CTkButton(frame_controles, text="Abrir Válvula H2", width=300, height=60, corner_radius=10,
              fg_color="#27ae60", font=("Segoe UI", 16, "bold"), command=lambda: print("Válvula Aberta")).pack(pady=12)

ctk.CTkButton(frame_controles, text="Fechar Válvula", width=300, height=60, corner_radius=10,
              fg_color="transparent", border_width=2, border_color="#e74c3c", 
              text_color="#e74c3c", font=("Segoe UI", 16, "bold"), command=lambda: print("Válvula Fechada")).pack(pady=12)

ctk.CTkButton(frame_controles, text="← Voltar", fg_color="transparent", text_color="#777777", command=ir_para_menu_principal).pack(pady=30)

# TELA 3: AJUSTE DE COMPONENTES

frame_ajustes = ctk.CTkFrame(janela, fg_color="transparent")

ctk.CTkLabel(frame_ajustes, text="PAINEL DE CONTROLE", font=("Segoe UI", 24, "bold"), text_color="#AAAAAA").pack(pady=(40, 30))

# AJUSTE 1: FLUXO DE ÁGUA
ctk.CTkLabel(frame_ajustes, text="Fluxo de Água (L/min)", font=("Segoe UI", 14)).pack()
lbl_fluxo_val = ctk.CTkLabel(frame_ajustes, text="0", font=("Segoe UI", 20, "bold"), text_color="#6C5CE7")
lbl_fluxo_val.pack()
slider_fluxo = ctk.CTkSlider(frame_ajustes, from_=0, to=10, orientation="horizontal", width=250, command=att_fluxo)
slider_fluxo.set(0)
slider_fluxo.pack(pady=(0, 25))

# --- AJUSTE 2: VOLTAGEM DA CÉLULA ---
ctk.CTkLabel(frame_ajustes, text="Voltagem da Célula (V)", font=("Segoe UI", 14)).pack()
lbl_volt_val = ctk.CTkLabel(frame_ajustes, text="0", font=("Segoe UI", 20, "bold"), text_color="#6C5CE7")
lbl_volt_val.pack()
slider_volt = ctk.CTkSlider(frame_ajustes, from_=0, to=24, orientation="horizontal", width=250, command=att_voltagem)
slider_volt.set(0)
slider_volt.pack(pady=(0, 25))

# --- AJUSTE 3: PRESSÃO DE SAÍDA ---
ctk.CTkLabel(frame_ajustes, text="Pressão de Saída (bar)", font=("Segoe UI", 14)).pack()
lbl_pres_val = ctk.CTkLabel(frame_ajustes, text="0", font=("Segoe UI", 20, "bold"), text_color="#6C5CE7")
lbl_pres_val.pack()
slider_pres = ctk.CTkSlider(frame_ajustes, from_=0, to=100, orientation="horizontal", width=250, command=att_pressao)
slider_pres.set(0)
slider_pres.pack(pady=(0, 25))

ctk.CTkButton(frame_ajustes, text="← Voltar", fg_color="transparent", text_color="#777777", command=ir_para_menu_principal).pack(pady=20)

janela.mainloop()
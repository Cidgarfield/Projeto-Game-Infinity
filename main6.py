from peewee import *
from conexao import *
from models import *
import flet
import threading
from flet_toast import flet_toast

db.connect()
db.create_tables([Registro, Personagem, Atributo], safe=True)

def main(page: flet.Page):
    
##### FUNÇÃO PARA O LOGIN REDUZIR JUNTO COM A PÁGINA
    def on_resize(e):
        containerLogin.width = page.width * 0.3
        page.update()
        
##### FUNÇÃO PARA ERROS

    def mensagemErro(msg):
        print(f'Erro: {msg}')
        flet_toast.error(
            page= page,
            message = msg,
            position='BOTTOM_LEFT',
            duration=0.1)
 
##### FUNÇÃO PARA O TÍTULO PULSAR       
    def animar_brilho(titulo):
        def pulsar():
            if titulo.opacity < 1.0:
                titulo.opacity = 1.0
            else:
                titulo.opacity = 0.5
            titulo.update()
            threading.Timer(0.6, pulsar).start()
        pulsar()
         

    current_screen = 'Login'
    page.client_storage.set(current_screen, 'login')        
    page.horizontal_alignment = flet.CrossAxisAlignment.CENTER
    page.vertical_alignment = flet.MainAxisAlignment.CENTER
    page.on_resized = on_resize
    page.fonts = {'Royalty': 'RoyaltyCriminals.ttf'}
 
##### FUNÇÃO PARA ATUALIZAR TELA   
    def atualizar_tela():
        telas = {
            'login': [img_login, containerLogin],
            'registro': [img_registro, containerRegistro],
            'personagem':[img_personagem, containerPersonagem],
            'atributos': [img_personagem3, containerAtributo],
            'pronto': [img_personagem2, containerPersonagemPronto]
        }
        for nome, controles in telas.items():
            visivel = (nome == page.client_storage.get('current_screen'))
            for controle in controles:
                controle.visible = visivel
        page.update()

##### FUNÇÃO TROCAR TELA        
    def trocar_tela(nova_tela):
        page.client_storage.set('current_screen', nova_tela)
        atualizar_tela()
        
# ***** FUNÇÕES REGISTRO

    def enviar_registro(e):
        if senhaUsuario.value != confirmacaoSenha.value:
            mensagemErro(msg='Senhas não coincidem!')
            return
        elif Registro.select().where(Registro.nome == nomeUsuario.value).exists():
            mensagemErro(msg='Nome de Usuário já existente.')
        else:
            Registro.create(nome=nomeUsuario.value,
                            email=emailUsuario.value,
                            nascimento=nascimentoUsuario.value,
                            _senha=senhaUsuario.value)
            nomeUsuario.value = ''
            emailUsuario.value = ''
            nascimentoUsuario.value =''
            senhaUsuario.value = ''
            confirmacaoSenha.value = ''
            trocar_tela('login')
            registro.text = 'Registre-se'
            page.update()
        
    def voltar_login(e):
        trocar_tela('login')
        nomeUsuario.value = ''
        emailUsuario.value = ''
        nascimentoUsuario.value =''
        senhaUsuario.value = ''
        confirmacaoSenha.value = ''
        page.update()
        
# ***** FUNÇÕES PERSONAGEM

    def mostrar_atributos(e):
        registro = Registro.get(Registro.nome == usuarioLogin.value)
        Personagem.create(id_usuario_fk= registro,
                          nomePersonagem= nomePersonagem.value,
                          cor_pele= dropdownCorPele.value,
                          cor_cabelo= dropdownCorCabelo.value,
                          classe= dropdownClassePersonagem.value,
                          raça= dropdownRacaPersonagem.value)
        trocar_tela('atributos')
        page.update()

        
    def desistir(e):
        trocar_tela('login')
        usuarioLogin.value = ''
        usuarioSenha.value = ''
        nomePersonagem.value = ''
        dropdownCorPele.value = ''
        dropdownCorCabelo.value = ''
        dropdownClassePersonagem.value = ''
        dropdownRacaPersonagem.value = ''
        page.update()
        

# ***** FUNÇÕES PERSONAGEM CRIADO

    def iniciar_jogo(e):
       trocar_tela('login')
       usuarioLogin.value = ''
       usuarioSenha.value = ''
       page.update()
    
    def inicio(e):
        trocar_tela('login')
        usuarioLogin.value = ''
        usuarioSenha.value = ''
        page.update()

# ***** FUNÇÕES ATRIBUTOS

    def atualizar_pontos(e):
        total = sum(slider.value for slider in atributos.values())
        if total > 100:
            textoRestante.value = 'Total de pontos excedido!'
            botaoFinalizar.visible = False
        else:
            restante = 100 - total 
            textoRestante.value = f'Pontos restantes: {restante}'
            botaoFinalizar.visible = True
        page.update()
            
    atributos = {
        'Força': flet.Slider(min=0, max=100, divisions=100, value=0, active_color='red'),
        'Inteligência': flet.Slider(min=0, max=100, divisions=100, value=0, active_color='purple'),
        'Agilidade': flet.Slider(min=0, max=100, divisions=100, value=0, active_color='green'),
        'Defesa': flet.Slider(min=0, max=100, divisions=100, value=0, active_color='orange'),
        'Vida':  flet.Slider(min=0, max=100, divisions=100, value=0, active_color='blue')}
    emojis = {
        "Força": "💪",
        "Inteligência": "🧠",
        "Agilidade": "🤸",
        "Defesa": "🛡️",
        "Vida": "❤️"}
        
    for s in atributos.values():
        s.on_change = atualizar_pontos
        
    def salvar_atributos(e):
        registro = Registro.get(Registro.nome == usuarioLogin.value)
        personagem = Personagem.get(Personagem.id_usuario_fk == registro.id_usuario)
        Atributo.create(id_personagem_fk= personagem,
                        forca= atributos['Força'].value,
                        inteligencia= atributos['Inteligência'].value,
                        agilidade= atributos['Agilidade'].value,
                        defesa= atributos['Defesa'].value,
                        vida= atributos['Vida'].value)
        trocar_tela('pronto')
        animar_brilho(tituloPersonagemCriado)
        usuarioLogin.value = ''
        usuarioSenha.value = ''
        page.update()
            
# ***** FUNÇÕES LOGIN

    def abrir_registro(e):
        trocar_tela('registro')
        page.update()
        
    def enviar_login(e):
        try:
            usuarioLogado = Registro.get(Registro.nome == usuarioLogin.value)
        except Registro.DoesNotExist:
            mensagemErro(msg='Usuário não encotrado, tente novamente.')
            usuarioLogin.value = ''
            usuarioSenha.value = ''
            page.update()
            return
            
        if usuarioSenha.value != usuarioLogado._senha:
            mensagemErro(msg='Senha incorreta.')
            usuarioSenha.value = ''
            page.update()
            return
        
        elif Personagem.select().where(Personagem.id_usuario_fk == usuarioLogado.id_usuario).exists():
            trocar_tela('pronto')
            animar_brilho(tituloPersonagemCriado)
            
        else:
            trocar_tela('personagem')
            
    usuarioLogado = None

###### TELA LOGIN

    img_login = flet.Container(content=flet.Image(
        src='WhatsApp Image 2025-07-27 at 22.53.00.jpeg',
        fit = flet.ImageFit.COVER), expand=True, visible=True, alignment=flet.alignment.center)
    
    usuarioLogin = flet.TextField(label='Usuario')
    usuarioSenha = flet.TextField(label='Senha', password=True, can_reveal_password=True)
    
    registro = flet.TextButton('Registre-se', on_click=abrir_registro)
    botaoEnviar = flet.ElevatedButton(text='Login', on_click=enviar_login)
    linhaLogin = flet.Row(controls=[botaoEnviar, registro], spacing=15)

    containerLogin = flet.Container(content=flet.Column([usuarioLogin,usuarioSenha,linhaLogin], alignment=flet.alignment.center),
                                padding=20,
                                border_radius=10,
                                width=400,
                                blur= 30,
                                bgcolor=flet.Colors.with_opacity(0.5, '#ffffffcc'),
                                alignment=flet.alignment.center,
                                visible= True)

###### TELA REGISTRO
   
    img_registro = flet.Container(content=flet.Image(
    src='WhatsApp Image 2025-07-27 at 22.49.25.jpeg',
    fit=flet.ImageFit.COVER), expand=True, visible=False, alignment=flet.alignment.center)
    
    nomeUsuario = flet.TextField(label='Nome')
    emailUsuario = flet.TextField(label='email')
    nascimentoUsuario = flet.TextField(label='Nascimento')
    senhaUsuario = flet.TextField(label='Senha', password=True, can_reveal_password=True)
    confirmacaoSenha = flet.TextField(label='Confirmação', password=True, can_reveal_password=True)
    
    botaoConfirmacao = flet.ElevatedButton(text='Enviar', on_click=enviar_registro, color="#000000")
    botaoVoltarLogin = flet.ElevatedButton(text='Voltar', on_click=voltar_login, color="#000000")
    linhaVoltarLogin = flet.Row(controls=[botaoConfirmacao, botaoVoltarLogin], spacing= 230)
    
    containerRegistro = flet.Container(content=flet.Column([nomeUsuario,emailUsuario,nascimentoUsuario,
                                                        senhaUsuario,confirmacaoSenha,linhaVoltarLogin]),
                                                        padding=20,
                                                        border_radius=10,
                                                        width=400,
                                                        visible=False,
                                                        bgcolor=flet.Colors.with_opacity(0.5, '#ffffffcc'))

##### TELA PERSONAGEM

    img_personagem = flet.Container(content=flet.Image(
        src='WhatsApp Image 2025-07-27 at 22.59.10.jpeg',
        fit=flet.ImageFit.COVER),expand=True, visible=False, alignment=flet.alignment.center)
    
    nomePersonagem = flet.TextField(label='Nome')
    
    iconePele = flet.Icon(name=flet.Icons.ACCESSIBILITY_NEW, color='brown')
    dropdownCorPele = flet.Dropdown(
        label='Cor da Pele',
        options=[
            flet.dropdown.Option('Bege'),
            flet.dropdown.Option('Branca'),
            flet.dropdown.Option('Negra'),
            flet.dropdown.Option('Verde'),])
    corPele = flet.Row(controls=[iconePele, dropdownCorPele])
    
    iconeCabelo = flet.Icon(name=flet.Icons.FACE_4)
    dropdownCorCabelo = flet.Dropdown(
        label='Cor de Cabelo',
        options=[
            flet.dropdown.Option('Preto'),
            flet.dropdown.Option('Loiro'),
            flet.dropdown.Option('Castanho'),
            flet.dropdown.Option('Vermelho'),
            flet.dropdown.Option('Verde'),
            flet.dropdown.Option('Azul'),])
    corCabelo = flet.Row(controls=[iconeCabelo, dropdownCorCabelo])
    
    iconeClasse = flet.Icon(name=flet.Icons.MILITARY_TECH)
    dropdownClassePersonagem = flet.Dropdown(
        label='Classe',
        options= [
            flet.dropdown.Option('Guerreiro'),
            flet.dropdown.Option('Arqueiro'),
            flet.dropdown.Option('Mago'),])
    classePersonagem = flet.Row(controls=[iconeClasse, dropdownClassePersonagem])
    
    iconeRaca = flet.Icon(name=flet.Icons.TRAVEL_EXPLORE)
    dropdownRacaPersonagem = flet.Dropdown(
        label='Espécie',
        options= [
            flet.dropdown.Option('Humano'),
            flet.dropdown.Option('Elfo'),
            flet.dropdown.Option('Robô'),
            flet.dropdown.Option('Alien'),])
    racaPersonagem = flet.Row(controls=[iconeRaca, dropdownRacaPersonagem])
    
    botaoProximo = flet.ElevatedButton(text='Proximo', on_click=mostrar_atributos)
    botaoDesistir = flet.ElevatedButton(text='Voltar', on_click=desistir)
    linhaPersonagem = flet.Row(controls=[botaoProximo, botaoDesistir], spacing= 230)
    
    containerPersonagem = flet.Container(content=flet.Column([nomePersonagem,corPele,corCabelo,
                                                              classePersonagem,racaPersonagem,linhaPersonagem]),
                                        padding=20,
                                        border_radius=10,
                                        width=400,
                                        visible=False,
                                        bgcolor=flet.Colors.with_opacity(0.5, '#ffffffcc'))
    
##### TELA PERSONAGEM CRIADO

    img_personagem2 = flet.Container(content=flet.Image(
        src='WhatsApp Image 2025-07-27 at 22.59.10.jpeg',
        fit=flet.ImageFit.COVER),expand=True, visible=False, alignment=flet.alignment.center)
    
    tituloPersonagemCriado = flet.Container(
        content=flet.Text(value='Bem-Vindo à sua Jornada',
                          size=40, color="#131111",
                          text_align=flet.TextAlign.CENTER,
                          weight=flet.FontWeight.BOLD,
                          font_family='Royalty',
                          animate_opacity=300, opacity=1.0),
        padding=10,
        shadow=flet.BoxShadow(blur_radius=25, color='#f8e473', spread_radius=5, offset=flet.Offset(0,0)))
    
    botaoComecar = flet.ElevatedButton(text= 'Iniciar Jogo', on_click=iniciar_jogo)
    botaoVoltarInicio = flet.ElevatedButton(text='Voltar', on_click=inicio)
    linhaPersonagemCriado = flet.Row(controls=[botaoComecar, botaoVoltarInicio], spacing= 200)
    
    containerPersonagemPronto = flet.Container(
        content=flet.Column([tituloPersonagemCriado, linhaPersonagemCriado], alignment=flet.alignment.center),
        alignment=flet.alignment.center,
        padding= 20, border_radius= 10, width= 400,
        bgcolor= flet.Colors.with_opacity(0.5, "#000000cc"))

##### TELA ATRIBUTOS

    img_personagem3 = flet.Container(content=flet.Image(
        src='WhatsApp Image 2025-07-27 at 22.59.10.jpeg',
        fit=flet.ImageFit.COVER),expand=True, alignment=flet.alignment.center)
    
    colunaAtributos = flet.Column([
        flet.Row([flet.Text(f"{emojis[nome]} {nome}", size=16), atributos[nome]],
                 alignment=flet.MainAxisAlignment.SPACE_BETWEEN)
        for nome in atributos])
    textoRestante = flet.Text(value='Pontos restantes: 100')
    
    botaoFinalizar = flet.ElevatedButton(text='Finalizar', on_click=atualizar_pontos)
    botaoFinalizar.on_click = salvar_atributos

    containerAtributo = flet.Container(content=flet.Column([colunaAtributos, textoRestante, botaoFinalizar]),
        padding=20, border_radius=10, width=400, visible=False,
        bgcolor=flet.Colors.with_opacity(0.5, '#ffffffcc'))

    page.add(flet.Stack(controls=[img_login,containerLogin], alignment=flet.alignment.center),
             flet.Stack(controls=[img_registro,containerRegistro], alignment=flet.alignment.center),
             flet.Stack(controls=[img_personagem,containerPersonagem], alignment=flet.alignment.center),
             flet.Stack(controls=[img_personagem2,containerPersonagemPronto], alignment=flet.alignment.center),
             flet.Stack(controls=[img_personagem3,containerAtributo], alignment=flet.alignment.center))
    
flet.app(target=main)


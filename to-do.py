import flet as ft

def main(page: ft.Page): #define a função 'main', que recebe um objeto 'page' / page = janela do app
    page.bgcolor = "#141e2c" 
    def add_clicked(e): #funcao chamada quando o botao é clicado / o 'e' recebe um valor quando a função é chamada
        tasks_view.controls.append(ft.Checkbox(label=new_task.value)) #add novo widget na interface
        new_task.value = "" #limpa o campo de texto
        view.update() #atualiza a interface

    new_task = ft.TextField(hint_text="O que precisa ser feito?", expand=True) #campo de entrada de texto / hint_text = texto dentro do campo / expand = texto ocupa todo espaço possivel
    tasks_view = ft.Column()  #cria uma columa que vai armazenar as checkboxes                      
    view=ft.Column(
        width=600,
        controls=[
            ft.Row(
                controls=[ #controls lista oq o container vais mostrar / [] é uma lista de widgets
                    new_task,
                    ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=add_clicked),
                    #
                    #new_task -> campo de texto
                    #FloatingActionButton -> botão com '+'
                    #on_click=add_clicked -> faz o botão executar a função 'add_clicked'
                    #
                ],
            ),
            tasks_view,
        ],
    )

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER # bota tudo em gorizontal
    page.add(view) #adiciona a variavel view a pagina principal


ft.app(target=main, view=ft.AppView.WEB_BROWSER)
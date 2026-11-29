import time
import pyttsx3
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule

console = Console()


console.print("🗣 [bold]Texto Para Voz[/bold]\n")

engine = pyttsx3.init()
console.print("[green]>>> Sistema iniciado.[/green]\n")
time.sleep(2)


print("\033c", end="")

console.print("🗣 [bold]Texto Para Fala[/bold]\n")

console.print("[italic]Leia palavras, frases, livros e tudo mais.[italic]\n")


def mostrar_titulo():
    console.print("🗣 [bold]Texto Para Voz[/bold]\n")


def linguagem_ingles():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Inglês[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "en")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_portugues():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Português[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "pt")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_espanhol():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Espanhol[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "es")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_frances():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Francês[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "fr")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_chines():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Chinês[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "zh")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_italiano():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Italiano[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "it")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_sueco():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Sueco[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "sv")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_japones():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Japonês[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "ja")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_polones():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Polonês[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "pl")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_arabe():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Árabe[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "ar")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_russo():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Russo[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "ru")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_holandes():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Holandês[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "ru")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


def linguagem_turco():
    mostrar_titulo()
    console.print(f"[bold]Linguagem selecionada: [yellow]Turco[/yellow][/bold]")
    console.print("Dicas: digite [red]'q'[/red] para sair...\n")
    engine.setProperty("voice", "tr")
    while True:
        print("\n")

        traduzir = input("Cole um texto/digite uma palavra: ")

        print("\n")

        with console.status(f"Falando: [yellow]'{traduzir}'[/yellow]..."):
            engine.say(traduzir)
            engine.runAndWait()
            time.sleep(1)

        if traduzir == "q":
            console.print("[red]>>> Saindo...[/red]")
            time.sleep(1)
            print("\033c", end="")

            mostrar_titulo()
            console.print(
                "[italic]Leia palavras, frases, livros e tudo mais.[italic]\n"
            )

            break

        elif traduzir == "":
            console.print("[red]>>> Campo vazio...[/red]")

        else:
            console.print("[green]>>> Feito com sucesso.[/green]\n")


while True:
    print("Escolha uma voz/idioma: ")
    print("\n")

    console.print(
        Panel(
            f"1. Português \n2. Inglês \n3. Espanhol\n4. Francês\n"
            f"5. Italiano\n6. Chinês\n7. Japonês\n8. Árabe\n"
            f"9. Russo\n10. Holandês\n11. Polonês\n12. Turco\n"
            f"13. Sueco\n"
        )
    )

    console.print("Digite [red]'exit'[/red] para interromper execução. \n")
    escolha = input(">>> ")
    print("\n")
    console.rule("")
    print("\033c", end="")
    print("\n")

    if escolha == "1":
        # print("\033c", end="")
        linguagem_portugues()

    elif escolha == "2":
        linguagem_ingles()

    elif escolha == "3":
        linguagem_espanhol()

    elif escolha == "4":
        linguagem_frances()

    elif escolha == "5":
        linguagem_italiano()

    elif escolha == "6":
        linguagem_chines()

    elif escolha == "7":
        linguagem_japones()

    elif escolha == "8":
        linguagem_arabe()

    elif escolha == "9":
        linguagem_russo()

    elif escolha == "10":
        linguagem_holandes()

    elif escolha == "11":
        linguagem_polones()

    elif escolha == "12":
        linguagem_sueco()

    elif escolha == "13":
        linguagem_sueco()

    elif escolha == "exit":
        break

    else:
        mostrar_titulo()
        console.print("[italic]Leia palavras, frases, livros e tudo mais.[italic]\n")

        console.print("[red]>>> Comando não definido. [/red]")

from playwright.sync_api import sync_playwright
import random
import time
import os

palavras = [
    "história", "física quântica", "administração pública", "neuroeconomia",
    "matemática", "filosofia", "mercado financeiro", "computação",
    "astronomia", "psicologia social", "receitas de bolo", "clima quente",
    "futebol resultados", "tecnologia 2025", "viagem para marte"
]

num_pesquisas = 25


caminho_perfil = os.path.abspath("./sessao_bing")


with sync_playwright() as p:
    print(f"Iniciando navegador com perfil salvo em: {caminho_perfil}")
    
    navegador = p.chromium.launch_persistent_context(
        user_data_dir=caminho_perfil,
        headless=False,
        slow_mo=500,
        channel="chrome", # Tenta usar o Chrome instalado (opcional, pode remover se der erro)
        args=["--start-maximized"] # Abre maximizado
    )

    if len(navegador.pages) > 0:
        pagina = navegador.pages[0]
    else:
        pagina = navegador.new_page()

    pagina.goto("https://www.bing.com", wait_until="domcontentloaded")

    print("\n" + "="*50)
    print("ATENÇÃO: O navegador está aberto.")
    print("1. Se não estiver logado, faça o login manualmente agora.")
    print("2. Se já estiver logado, apenas verifique se está tudo certo.")
    print("3. Pressione ENTER aqui no terminal para começar as pesquisas.")
    print("="*50 + "\n")
    input("Aguardando você pressionar ENTER...")

    def tentar_buscar(termo):
        try:
            if "search" in pagina.url:
                pagina.goto("https://www.bing.com", wait_until="domcontentloaded")
            try:
                pagina.locator("#bnp_btn_accept").click(timeout=1000)
            except:
                pass

            search_box = pagina.locator("textarea[name='q'], input[name='q']").first
            
            if search_box.count() == 0:
                pagina.click("#b_logo", timeout=2000)
                time.sleep(1)
                search_box = pagina.locator("textarea[name='q'], input[name='q']").first

            if search_box.count() > 0:
                search_box.click()
                search_box.fill("") # Limpa
                search_box.type(termo, delay=100) 
                pagina.keyboard.press("Enter")

                try:
                    pagina.wait_for_selector("#b_results", timeout=10000)
                    return True
                except:
                    return True
            
            return False

        except Exception as e:
            print(f"Erro leve: {e}")
            return False

    for i in range(num_pesquisas):
        termo = random.choice(palavras)
        print(f"[{i+1}/{num_pesquisas}] Pesquisando: {termo}...")
        
        sucesso = tentar_buscar(termo)

        if not sucesso:
            print(f"Falha ao tentar pesquisar '{termo}'. Tentando recarregar...")
            pagina.reload()
            time.sleep(3)

        tempo_espera = random.uniform(4, 8)
        print(f"Aguardando {tempo_espera:.1f}s...\n")
        time.sleep(tempo_espera)

    print("Ciclo finalizado. Fechando em 5 segundos...")
    time.sleep(5)

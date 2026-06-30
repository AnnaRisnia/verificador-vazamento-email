import requests
import json
from datetime import datetime


API_BASE = "https://haveibeenpwned.com/api/v3"
HEADERS = {
    "User-Agent": "EmailLeakChecker-PortfolioProject",
    "hibp-api-key": "SUA_CHAVE_AQUI"
}


def verificar_email(email):
    url = f"{API_BASE}/breachedaccount/{email}?truncateResponse=false"
    try:
        resposta = requests.get(url, headers=HEADERS, timeout=10)
        if resposta.status_code == 200:
            return resposta.json()
        if resposta.status_code == 404:
            return []
        if resposta.status_code == 401:
            print("Erro: chave de API inválida. Obtenha em haveibeenpwned.com/API/Key")
            return None
        if resposta.status_code == 429:
            print("Erro: muitas requisições. Aguarde e tente novamente.")
            return None
        print(f"Erro inesperado: status {resposta.status_code}")
        return None
    except requests.exceptions.ConnectionError:
        print("Erro: sem conexão com a internet.")
        return None
    except requests.exceptions.Timeout:
        print("Erro: requisição demorou demais. Tente novamente.")
        return None


def formatar_data(data_str):
    try:
        data = datetime.strptime(data_str[:10], "%Y-%m-%d")
        return data.strftime("%d/%m/%Y")
    except Exception:
        return data_str


def gerar_relatorio(email, brechas, arquivo_saida):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    linhas = []
    linhas.append("=" * 55)
    linhas.append("   RELATÓRIO DE VERIFICAÇÃO DE VAZAMENTO")
    linhas.append(f"   Gerado em: {agora}")
    linhas.append("=" * 55)
    linhas.append(f"\nE-mail verificado: {email}\n")

    if brechas is None:
        linhas.append("Não foi possível concluir a verificação.")
    elif len(brechas) == 0:
        linhas.append("✅ BOM SINAL: e-mail NÃO encontrado em nenhuma brecha.")
        linhas.append("\nRecomendações:")
        linhas.append("  - Use senhas fortes e únicas")
        linhas.append("  - Ative autenticação em dois fatores (2FA)")
        linhas.append("  - Verifique periodicamente em haveibeenpwned.com")
    else:
        linhas.append(f"⚠️  ATENÇÃO: e-mail encontrado em {len(brechas)} brecha(s)!\n")
        linhas.append("-" * 55)
        linhas.append("BRECHAS ENCONTRADAS")
        linhas.append("-" * 55)
        for i, brecha in enumerate(brechas, 1):
            linhas.append(f"\n{i}. {brecha.get('Name', 'Desconhecido')}")
            linhas.append(f"   Data: {formatar_data(brecha.get('BreachDate', ''))}")
            linhas.append(f"   Contas afetadas: {brecha.get('PwnCount', 0):,}".replace(",", "."))
            tipos = brecha.get("DataClasses", [])
            if tipos:
                linhas.append(f"   Dados expostos: {', '.join(tipos)}")
        linhas.append("\n" + "-" * 55)
        linhas.append("RECOMENDAÇÕES URGENTES")
        linhas.append("-" * 55)
        linhas.append("  1. Troque IMEDIATAMENTE a senha deste e-mail")
        linhas.append("  2. Troque a senha em todos os sites onde usou a mesma senha")
        linhas.append("  3. Ative autenticação em dois fatores (2FA)")
        linhas.append("  4. Use um gerenciador de senhas (ex: Bitwarden)")

    linhas.append("\n" + "=" * 55)
    linhas.append("Fonte: Have I Been Pwned (haveibeenpwned.com)")
    linhas.append("=" * 55)

    with open(arquivo_saida, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))

    print("\n".join(linhas))
    print(f"\nRelatório salvo em: {arquivo_saida}")


def main():
    print("=" * 55)
    print("   VERIFICADOR DE VAZAMENTO DE E-MAIL")
    print("   Powered by Have I Been Pwned API")
    print("=" * 55)
    print()

    email = input("Digite o e-mail para verificar: ").strip()

    if "@" not in email or "." not in email:
        print("Erro: e-mail inválido.")
        return

    print(f"\nVerificando {email}...")
    brechas = verificar_email(email)
    nome_arquivo = "relatorio_" + email.replace("@", "_").replace(".", "_") + ".txt"
    gerar_relatorio(email, brechas, nome_arquivo)


if __name__ == "__main__":
    main()

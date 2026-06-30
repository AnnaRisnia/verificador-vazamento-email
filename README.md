# 🛡️ Verificador de Vazamento de E-mail

Script Python que consulta a API do **Have I Been Pwned** para verificar se um e-mail foi exposto em alguma brecha de dados — gerando relatório completo com recomendações de segurança.

## Contexto e objetivo

Brechas de dados expõem e-mails, senhas e dados pessoais de milhões de pessoas. A base do Have I Been Pwned reúne mais de **14 bilhões de credenciais vazadas** de centenas de brechas conhecidas.

Este script automatiza a verificação e entrega um relatório acionável — o tipo de ferramenta que analistas de segurança usam no dia a dia para triagem de incidentes.

## Exemplo de saída

```
=======================================================
   RELATÓRIO DE VERIFICAÇÃO DE VAZAMENTO
   Gerado em: 01/03/2024 14:30
=======================================================

E-mail verificado: exemplo@email.com

⚠️  ATENÇÃO: e-mail encontrado em 3 brecha(s)!

-------------------------------------------------------
BRECHAS ENCONTRADAS
-------------------------------------------------------

1. Adobe (04/10/2013)
   Contas afetadas: 152.445.165
   Dados expostos: Email addresses, Password hints, Passwords

2. LinkedIn (05/05/2016)
   Contas afetadas: 164.611.595
   Dados expostos: Email addresses, Passwords

-------------------------------------------------------
RECOMENDAÇÕES URGENTES
-------------------------------------------------------
  1. Troque IMEDIATAMENTE a senha deste e-mail
  2. Troque a senha em todos os sites onde usou a mesma senha
  3. Ative autenticação em dois fatores (2FA)
  4. Use um gerenciador de senhas (ex: Bitwarden)
```

## Como usar

### 1. Obtenha uma chave de API gratuita
Acesse [haveibeenpwned.com/API/Key](https://haveibeenpwned.com/API/Key) e cadastre seu e-mail.

### 2. Configure o script
Abra `verificador_vazamento.py` e substitua:
```python
"hibp-api-key": "SUA_CHAVE_AQUI"
```

### 3. Instale a dependência
```bash
pip install requests
```

### 4. Execute
```bash
python verificador_vazamento.py
```

O relatório é salvo automaticamente como `.txt` na mesma pasta.

## Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)

## Conceitos aplicados

| Conceito | Onde foi usado |
|---|---|
| Requisição HTTP GET | Consulta à API REST do HIBP |
| Status codes (200/404/401/429) | Tratamento de respostas da API |
| Try/except | Tratamento de erros de conexão e timeout |
| Manipulação de JSON | Leitura dos dados retornados |
| Geração de arquivo .txt | Relatório de saída formatado |

## Conceitos de segurança abordados

- O que são brechas de dados e como são exploradas
- Como funcionam APIs de threat intelligence
- Boas práticas: senhas únicas, 2FA, gerenciadores de senha

## Referências

- [Have I Been Pwned](https://haveibeenpwned.com)
- [Documentação da API HIBP v3](https://haveibeenpwned.com/API/v3)

# Guia passo a passo (para você, Elias)

## 1. Abrir o projeto
1. Extraia o `market-risk-b3.zip` na sua pasta de projetos (fica uma pasta `market-risk-b3`).
2. No VS Code: **File > Open Folder > market-risk-b3** (a pasta do projeto, não a pasta Projetos).
3. Abra o terminal: **Terminal > New Terminal**.

## 2. Ambiente
```
python -m venv .venv
```
```
.venv\Scripts\activate
```
```
pip install -r requirements.txt
```

## 3. Rodar
```
python -m src.pipeline
```
Baixa as cotações e o CDI da internet (leva uns segundos) e monta as 3 camadas.
```
python -m src.analisar
```
Calcula o risco. O backtest leva cerca de 1 minuto, porque recalcula o VaR para
cada dia desde 2016. No final, o README é atualizado sozinho com os resultados.

## 4. Publicar no GitHub
1. Crie o repositório **`market-risk-b3`** em https://github.com/new
   (público, **sem** README, sem .gitignore, sem licença).
2. No terminal:
```
git init
git add .
git status
```
Confira que **não** aparecem `.venv` nem `data/lake`. Se estiver certo:
```
git commit -m "Projeto de risco de mercado: pipeline, VaR, backtest e estresse"
git branch -M main
git remote add origin https://github.com/EliasASilva/market-risk-b3.git
git push -u origin main
```

## 5. Ligar a automação (GitHub Actions)
1. No GitHub, abra o repositório e clique na aba **Actions**.
2. Clique em **Atualizar dados de risco** (na lateral esquerda) e depois em **Run workflow** > **Run workflow**.
3. Espere uns 3 minutos e atualize a página: deve aparecer um ✅ verde.
4. Volte para a página inicial do repositório: o README terá um commit novo
   ("Atualização automática dos dados"). A partir de agora, isso acontece sozinho
   todo dia útil às 19h.

Se aparecer um ❌ vermelho, clique nele, abra a etapa que falhou e me mande o print.

> Depois de a automação rodar, antes de alterar qualquer coisa no seu computador,
> rode `git pull`. Isso traz as atualizações que o GitHub Actions fez, e evita conflito
> na hora do próximo `git push`.

## 6. Power BI
Siga o `POWERBI.md`.

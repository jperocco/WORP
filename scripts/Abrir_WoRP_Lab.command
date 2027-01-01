#!/bin/bash
# Abre a versão mais recente do WoRP Lab, sem apagar nada da pasta local.
REPO="$HOME/Downloads/worp/worp_lab_v0_2_1"
CLEAN="$HOME/.worp_lab/app"

cd "$REPO" || { echo "Pasta não encontrada: $REPO"; read -r -p "Enter para fechar."; exit 1; }

echo "Atualizando..."
if git fetch origin +refs/heads/main:refs/remotes/origin/main; then
  if [ "$(git branch --show-current)" = "main" ]; then
    git merge --ff-only origin/main || true
  fi
  # Se a pasta não conseguiu atualizar, abre uma cópia limpa do GitHub.
  if ! git merge-base --is-ancestor origin/main HEAD; then
    echo "A pasta tem mudanças locais. Elas ficam intactas; abrindo uma cópia limpa do GitHub."
    rm -rf "$CLEAN.new"
    mkdir -p "$CLEAN.new"
    if (set -o pipefail; git archive origin/main | tar -x -C "$CLEAN.new"); then
      rm -rf "$CLEAN"
      mv "$CLEAN.new" "$CLEAN"
      cd "$CLEAN" || exit 1
    else
      echo "AVISO: a cópia limpa falhou. Abrindo a versão desta pasta, que pode ser antiga."
    fi
  fi
else
  echo "AVISO: não consegui acessar o GitHub. Abrindo a versão que já está no computador."
fi

APP=$(ls app_v0_*.py 2>/dev/null | sort -V | tail -1)
[ -n "$APP" ] || { echo "Nenhum app encontrado em $PWD"; read -r -p "Enter para fechar."; exit 1; }

PY=python3
command -v python3.12 >/dev/null 2>&1 && PY=python3.12
echo "Abrindo WoRP Lab: $APP"
"$PY" -m streamlit run "$APP" || read -r -p "O app fechou com erro (veja acima). Enter para fechar."

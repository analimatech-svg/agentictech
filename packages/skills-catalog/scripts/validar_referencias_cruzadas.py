#!/usr/bin/env python3
"""
Validador determinístico do grafo de referências cruzadas do catálogo de skills.

O que este script faz
----------------------
Cada SKILL.md do catálogo aponta para outras skills em dois lugares: no campo
`description` do frontmatter ("NÃO use para X, isso é doc-Y") e no corpo do
documento (seção "Quando NÃO usar", tabelas de Input, seção Objetivo etc.,
via crase: `doc-user-story`). Esse conjunto de menções forma um grafo de
referências implícito. Se uma skill for renomeada, tiver seu slug corrigido,
ou se alguém digitar um slug errado, essa referência quebra silenciosamente:
não há erro de import, não há teste que falhe. O sintoma só aparece na hora
em que o Judge tenta localizar a skill referenciada no registro (ver
`judge/SKILL.md`, STEP 1) e não encontra.

Este script não interpreta linguagem natural de forma genérica. Ele ancora a
extração em dois mecanismos que cobrem, por levantamento manual, 100% dos
idiomas de referência cruzada observados no catálogo:

  A) Frases-gatilho em português que introduzem uma referência a outra skill:
     "isso é X", "isso é a skill X", "isso é papel da skill X",
     "que é X", "que é escopo de X", "(use X)".
  B) Qualquer slug entre crases (`doc-X`, `sdlc/architecture`, `security`),
     que é a convenção do catálogo para citar uma skill por nome (inclusive
     fora da seção "Quando NÃO usar", ex: tabelas de Input citando um
     pré-requisito).

Por que não escanear o texto inteiro por qualquer palavra igual a um slug
---------------------------------------------------------------------------
Vários slugs do catálogo são palavras comuns do português/inglês técnico
("design", "security", "deploy", "monitor"). Escanear o corpo inteiro por
essas palavras geraria uma enxurrada de falsos positivos (ex: "design
funcional" não é uma referência à skill `design`). Por isso a extração só
considera um token candidato quando ele aparece logo após uma frase-gatilho
explícita (mecanismo A) ou entre crases (mecanismo B) — as duas formas que,
por convenção observada no catálogo, o próprio texto já usa para dizer
"isto aqui é o nome de uma skill".

Por que extrair o token inteiro em vez de buscar por slug conhecido
----------------------------------------------------------------------
Buscar cada slug conhecido isoladamente (ex: `\\bdeploy\\b`) tem um problema:
"deploy" é um match válido de `\\b...\\b` dentro de "doc-deploy-plan", porque
hífen não é caractere de palavra em regex. Isso geraria uma referência falsa
a `sdlc/deploy` sempre que o texto realmente citasse `doc-deploy-plan`, um
skill completamente diferente. A correção é extrair primeiro o token kebab-
case MÁXIMO (a sequência contígua mais longa de letras/números/hífens), e só
then verificar esse token inteiro contra o registro. Dessa forma
"doc-deploy-plan" nunca é fatiado em "deploy" + resto.

Uso
---
    python3 scripts/validar_referencias_cruzadas.py

Saída: relatório em texto no stdout, determinístico (mesma entrada produz
sempre a mesma saída, sem chamada a LLM).
"""

import difflib
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def list_skill_files() -> list[Path]:
    """Lista todos os SKILL.md do catálogo, incluindo judge/SKILL.md.

    Usado tanto por build_registry quanto pela varredura de arestas em
    main(), para as duas listas nunca divergirem. Antes desta função existir,
    build_registry() incluía judge/SKILL.md manualmente mas a varredura de
    arestas em main() só olhava skills/*/*/SKILL.md, então uma referência
    quebrada dentro do próprio judge/SKILL.md nunca era reportada.
    """
    files = sorted((REPO_ROOT / "skills").glob("*/*/SKILL.md"))
    judge_file = REPO_ROOT / "judge" / "SKILL.md"
    if judge_file.exists():
        files.append(judge_file)
    return files

# Slugs do catálogo que não têm hífen (sdlc/*, quality/security, judge).
# Servem de filtro: um token sem hífen só é tratado como candidato a
# referência de skill se estiver nesta lista. Isso evita que qualquer
# palavra comum de uma frase-gatilho (ex: "isso é escopo de infraestrutura")
# vire falso positivo só por ter o formato léxico de um slug.
BARE_SINGLE_WORD_SLUGS = {
    "architecture", "builder", "deploy", "design", "discovery",
    "monitor", "planning", "validator", "security", "judge",
}

SLUG_TOKEN = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*"
CATEGORY_PREFIXED_TOKEN = rf"(?:(?:docs|sdlc|quality)/)?{SLUG_TOKEN}"

TRIGGER_RE = re.compile(
    r"(?:isso é (?:a skill |papel da skill |escopo de )?"
    r"|que é (?:escopo de )?"
    r"|\(use )"
    rf"`?({CATEGORY_PREFIXED_TOKEN})`?",
)

BACKTICK_RE = re.compile(r"`([a-zA-Z0-9_./-]+)`")


def build_registry() -> dict[str, Path]:
    """Mapeia slug (frontmatter name:) -> caminho do SKILL.md."""
    registry: dict[str, Path] = {}
    mismatches: list[str] = []
    files = list_skill_files()
    judge_file = REPO_ROOT / "judge" / "SKILL.md"

    for f in files:
        text = f.read_text(encoding="utf-8")
        m = re.search(r"^name:\s*(\S+)", text, re.M)
        slug = m.group(1) if m else None
        if not slug:
            mismatches.append(f"SEM frontmatter 'name:' em {f}")
            continue
        dirname = f.parent.name
        if f != judge_file and slug != dirname:
            mismatches.append(
                f"NOME DIVERGENTE: {f} -> frontmatter name='{slug}' mas diretório='{dirname}'"
            )
        registry[slug] = f
    return registry, mismatches


def resolve_candidate(raw_token: str) -> str:
    """Remove prefixo de categoria (docs/, sdlc/, quality/) do token, se houver."""
    if "/" in raw_token:
        return raw_token.rsplit("/", 1)[-1]
    return raw_token


# Slugs hifenizados que não seguem o padrão "doc-*". São os únicos dois
# casos no catálogo hoje; qualquer outro token hifenizado que não comece
# com "doc-" quase sempre é um valor de enum entre crases (ex: `web-api`,
# `event-driven`, `background-job`) ou um identificador de exemplo dentro
# de um "Exemplo prático" (ex: `pix-service`), não uma referência a skill.
HYPHENATED_NON_DOC_SLUGS = {"best-practices", "code-review"}


def is_plausible_slug(token: str) -> bool:
    """Só é candidato real a slug se seguir o padrão doc-* (a família mais
    numerosa e a que concentra os typos possíveis), for um dos dois slugs
    hifenizados fora do padrão doc-* que de fato existem no catálogo, ou for
    uma das palavras únicas que de fato são slugs (sdlc/*, security, judge).

    Um token hifenizado qualquer (ex: `web-api`, `pix-service`) tem o mesmo
    formato léxico de um slug, mas normalmente é um valor de enum de campo
    de input ou um identificador de exemplo dentro de um caso prático, não
    uma referência cruzada a outra skill. Restringir a `doc-*` + a lista
    fechada dos dois hifenizados reais elimina esse ruído sem reintroduzir
    o problema original (fatiar "doc-deploy-plan" em "deploy"), porque a
    checagem continua sendo feita sobre o token inteiro, nunca por
    substring.
    """
    if token.startswith("doc-"):
        return True
    if token in HYPHENATED_NON_DOC_SLUGS:
        return True
    return token in BARE_SINGLE_WORD_SLUGS


def looks_like_slug_typo(token: str, known_slugs: set[str]) -> bool:
    """Detecta um provável typo de um slug real do registro.

    is_plausible_slug() é um filtro léxico fechado (doc-*, os dois
    hifenizados conhecidos, as palavras únicas conhecidas): qualquer token
    fora desse formato é descartado antes mesmo de checar o registro. Isso
    evita ruído (ex: "infraestrutura" numa frase-gatilho não vira candidato),
    mas também tem o efeito colateral de esconder erros de digitação reais,
    porque um typo como "deployy" ou "best-practice" (faltando o 's' de
    "best-practices") também cai fora do formato esperado e é descartado do
    mesmo jeito, silenciando exatamente o tipo de referência quebrada que
    este script existe para pegar.

    Este fallback usa distância de edição (difflib) contra os slugs reais do
    registro: só vira candidato um token que é MUITO parecido com um slug
    existente mas não é exatamente ele. Um token que não lembra nenhum slug
    real (ex: "infraestrutura") continua sendo ignorado.

    Escopo deliberadamente restrito: só é chamado (ver extract_candidates)
    para tokens vindos de frase-gatilho (mecanismo A, ex: "isso é X") ou de
    crase com prefixo de categoria (`docs/`, `sdlc/`, `quality/`), nunca
    para token de crase "nua". Um valor de tabela de Input em crase, como
    `changelog` (nome de campo, não referência a skill), tem exatamente o
    mesmo formato léxico de um typo de slug real ("changelog" está a uma
    distância de edição pequena de "doc-changelog"), e sem essa restrição de
    escopo o fallback reintroduziria falso positivo nesse tipo de tabela.
    """
    if token in known_slugs:
        return False
    return bool(difflib.get_close_matches(token, known_slugs, n=1, cutoff=0.8))


def extract_candidates(text: str, known_slugs: set[str]) -> set[str]:
    candidates: set[str] = set()

    for m in TRIGGER_RE.finditer(text):
        token = resolve_candidate(m.group(1))
        if is_plausible_slug(token) or looks_like_slug_typo(token, known_slugs):
            candidates.add(token)

    for m in BACKTICK_RE.finditer(text):
        raw = m.group(1)
        if raw.endswith(".md"):
            continue  # caminho de arquivo, ex: `docs/existing-architecture.md`
        if "_" in raw:
            continue  # nome de campo/variável, ex: `wireframe_aprovado`
        if "." in raw:
            continue  # outro tipo de caminho/arquivo
        token = resolve_candidate(raw)
        if not re.fullmatch(SLUG_TOKEN, token):
            continue
        has_category_prefix = raw.startswith(("docs/", "sdlc/", "quality/"))
        if is_plausible_slug(token) or (
            has_category_prefix and looks_like_slug_typo(token, known_slugs)
        ):
            candidates.add(token)

    return candidates


def main() -> int:
    registry, mismatches = build_registry()
    all_files = list_skill_files()
    known_slugs = set(registry)

    broken: list[tuple[str, str]] = []  # (arquivo, token não resolvido)
    valid_edges = 0
    self_refs: list[tuple[str, str]] = []

    for f in all_files:
        text = f.read_text(encoding="utf-8")
        name_match = re.search(r"^name:\s*(\S+)", text, re.M)
        own_slug = name_match.group(1) if name_match else f.parent.name

        for token in sorted(extract_candidates(text, known_slugs)):
            if token == own_slug:
                self_refs.append((str(f.relative_to(REPO_ROOT)), token))
                continue
            if token in registry:
                valid_edges += 1
            else:
                broken.append((str(f.relative_to(REPO_ROOT)), token))

    print("=" * 78)
    print("VALIDAÇÃO DO GRAFO DE REFERÊNCIAS CRUZADAS — skills-catalog")
    print("=" * 78)
    print()
    print(
        f"Resumo em linguagem simples: o script leu {len(all_files)} arquivos SKILL.md, "
        f"registrou {len(registry)} skills pelo campo 'name' do frontmatter, e conferiu "
        f"cada menção a outra skill (via frases como 'isso é X' ou via crase `X`) contra "
        f"esse registro. Encontrou {valid_edges} referências válidas, "
        f"{len(broken)} referências que não resolvem para nenhuma skill registrada, e "
        f"{len(mismatches)} inconsistência(s) de nome/diretório."
    )
    print()

    print("-" * 78)
    print(f"1. Nome do frontmatter vs. diretório ({len(mismatches)} problema(s))")
    print("-" * 78)
    if mismatches:
        for m in mismatches:
            print(f"  ❌ {m}")
    else:
        print("  Nenhuma divergência encontrada. Todas as skills são localizáveis")
        print("  pelo mecanismo de registro do Judge (docs/sdlc/quality/[skill-name]).")
    print()

    print("-" * 78)
    print(f"2. Referências que não resolvem para nenhuma skill ({len(broken)} candidato(s))")
    print("-" * 78)
    if broken:
        for path, token in broken:
            print(f"  ❌ {path} -> referencia '{token}', não encontrado no registro")
    else:
        print("  Nenhuma referência quebrada encontrada.")
    print()

    print("-" * 78)
    print(f"3. Auto-referências detectadas ({len(self_refs)}) — informativo, não é erro")
    print("-" * 78)
    if self_refs:
        for path, token in self_refs:
            print(f"  ℹ️  {path} menciona seu próprio slug '{token}'")
    else:
        print("  Nenhuma.")
    print()

    print("-" * 78)
    print(f"4. Registro completo ({len(registry)} skills)")
    print("-" * 78)
    for slug in sorted(registry):
        print(f"  {slug}")

    return 1 if (mismatches or broken) else 0


if __name__ == "__main__":
    sys.exit(main())

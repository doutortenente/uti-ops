"""Teste de fumaça: o pacote instala, importa e declara a mesma versão do pyproject.toml."""

import tomllib
from pathlib import Path

import uti_ops

RAIZ = Path(__file__).resolve().parents[1]


def test_versao_do_pacote_bate_com_o_pyproject():
    projeto = tomllib.loads((RAIZ / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert uti_ops.__version__ == projeto["version"]

"""Contrato de dados de áudio — Nível 3 (`03-speech-commands-dsp`).

Responsabilidade
----------------
Validar metadados, taxa de amostragem, canais, duração, rótulos e disjunção de
falantes (`speaker_id`) entre splits de *Speech Commands*.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Diretório/manifesto dos clipes em `data/raw/` (ou `ML_DATA_DIR`).

Saídas esperadas (a implementar):
    - Relatório de clipes inválidos, corrompidos, silenciosos ou fora da taxa
      de amostragem esperada.
    - Verificação explícita de que nenhum `speaker_id` aparece em mais de um split.
"""

# TODO: Validar taxa de amostragem, número de canais e duração esperada (~1 s).
# TODO: Validar conjunto de rótulos e ausência de arquivos vazios ou com NaN/Inf.
# TODO: Verificar disjunção estrita de speaker_id entre treino, validação e teste.

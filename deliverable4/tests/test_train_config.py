"""La regex de target_modules (PEFT la aplica con re.fullmatch al nombre completo del módulo)."""
import json
import re
from pathlib import Path

CFG = json.loads((Path(__file__).resolve().parents[1] / 'train' / 'config.json').read_text(encoding='utf-8'))
# Nombres reales de Mistral3ForConditionalGeneration (transformers 5.16.1, modelo en device meta).
LM = [f'model.language_model.layers.{i}.{m}' for i in (0, 25) for m in (
    'self_attn.q_proj', 'self_attn.k_proj', 'self_attn.v_proj', 'self_attn.o_proj',
    'mlp.gate_proj', 'mlp.up_proj', 'mlp.down_proj')]
NOT_LM = ['model.vision_tower.transformer.layers.0.feed_forward.gate_proj',
          'model.vision_tower.transformer.layers.0.attention.q_proj',
          'model.multi_modal_projector.linear_1', 'lm_head']


def test_target_modules_match_every_language_model_projection():
    rx = CFG['lora']['target_modules']
    assert all(re.fullmatch(rx, n) for n in LM)


def test_target_modules_skip_vision_projector_and_head():
    rx = CFG['lora']['target_modules']
    assert not any(re.fullmatch(rx, n) for n in NOT_LM)

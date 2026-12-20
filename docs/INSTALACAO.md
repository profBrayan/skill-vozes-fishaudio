# Instalação (Windows, Mac, Linux)

## 1. Python 3.10+
Baixe em https://www.python.org/downloads (Windows: marque "Add Python to PATH").

## 2. ffmpeg
- Windows: `winget install Gyan.FFmpeg`
- Mac: `brew install ffmpeg`
- Linux: `sudo apt install ffmpeg`

Teste: `ffmpeg -version` e `ffprobe -version`.

## 3. Dependências Python (use ambiente virtual)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate     Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```
O PyTorch (usado pelo Demucs) é grande. Sem placa de vídeo NVIDIA funciona, só mais lento.

## 4. Token do Hugging Face (só para detectar personagens)
1. Crie conta em https://huggingface.co.
2. Aceite os termos de https://huggingface.co/pyannote/speaker-diarization-3.1 e
   https://huggingface.co/pyannote/segmentation-3.0.
3. Em Settings → Access Tokens, crie um token de **leitura**.
4. Coloque no `.env`: `HF_TOKEN=...`

Sem token? Use `cortar --manual "ini-fim,ini-fim"`.

## 5. Segredos
```bash
cp .env.example .env     # Windows: copy .env.example .env
```
Edite `.env` e preencha. Não compartilhe esse arquivo.

## Problemas comuns
| Sintoma | Solução |
|---|---|
| `ffmpeg não encontrado` | Reinstale e reabra o terminal |
| Demucs muito lento | Normal sem GPU; use vídeos curtos |
| `401` da Fish Audio | Chave errada/sem créditos |
| Erro 403 no pyannote | Termos do modelo não aceitos no Hugging Face |

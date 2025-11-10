# Claude + DITA Product Description Generator

This local app uses Anthropic Claude API to generate concise, technical product descriptions 
from DITA topic files — formatted inside <description>...</description> tags.

## Quick Start

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
bash run_local.sh
```

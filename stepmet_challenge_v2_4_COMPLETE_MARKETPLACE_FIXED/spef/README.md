# SteP-met Prompt Engineering Framework (SPEF)

SteP-met Prompt Engineering Framework (SPEF) is a lightweight Python framework
designed by Christian Cahannes to orchestrate prompt-based AI workflows on
Azure OpenAI ("Azure Codex" style, i.e. code-oriented and system-development-oriented prompts).

SPEF implements three core ideas drawn from SteP-met:

1. **Scaffolding** – build solutions in didactic, well-structured steps.
2. **Growth Mindset** – treat errors as learning opportunities and encourage iterative refinement.
3. **Style Control** – enforce a consistent, clear response style (e.g. technical, didactic, neutral).

The framework can be used for:
- Educational systems (DaZ, ABU, media pedagogy, etc.).
- System and software development (architecture, TRL roadmaps, Azure deployment planning).
- Any project where structured, reliable prompt workflows are needed.

---

## 1. Project Structure

```text
spef/
├─ core/
│   ├─ scaffolding.py      # Scaffolding helpers (levels, step plans)
│   ├─ mindset.py          # Growth mindset helpers
│   ├─ stylecontrol.py     # Response style templates
│   └─ learningpaths.py    # Domain-specific learning / development paths
├─ api/
│   └─ azure_client.py     # Thin Azure OpenAI client wrapper
├─ prompts/
│   ├─ base_prompt.txt                 # Global system prompt (SPEF core)
│   └─ engineering_trl_prompt.txt      # Prompt template for TRL / system development
├─ utils/
│   ├─ text_cleaner.py      # Normalisation & small helpers
│   └─ evaluation.py        # Simple output evaluation helpers
├─ examples/
│   └─ example_system_dev.py # Example: system development TRL roadmap
└─ main.py                  # High-level orchestration (stepmet_pipeline)
```

---

## 2. Installation

Create a virtual environment and install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

The framework expects the **Azure OpenAI** Python SDK to be available and configured
via environment variables:

- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_KEY`
- `AZURE_OPENAI_DEPLOYMENT`  (e.g. a gpt-4o or gpt-4.1 deployment name)

---

## 3. Basic Usage (System Development / TRL)

The central entry point is `stepmet_pipeline` in `main.py`.

Example (see also `examples/example_system_dev.py`):

```python
from main import stepmet_pipeline

result = stepmet_pipeline(
    domain="system_dev",
    level="advanced",
    style="technical",
    user_task="""
Wir entwickeln ein KI-gestütztes Lernsystem für Berufslernende.
Erstelle eine TRL-Roadmap von TRL 4 auf TRL 7 (Azure-Deployment-fähig),
inklusive Architekturvorschlag und Azure-Ressourcen.
""",
)

print(result)
```

The pipeline will:

1. Build a scaffolding frame based on `domain` and `level`.
2. Apply growth-mindset framing to encourage iterative improvement.
3. Enforce the requested style (e.g. technical, didactic, neutral).
4. Combine all elements into a single, clean prompt.
5. Send the prompt to Azure OpenAI using `api.azure_client.run_chat_completion`.

---

## 4. Example: Using SPEF for DaZ / ABU (Education)

Although this ZIP focuses on the *engineering* flavour, you can easily define
your own domain-specific learning paths. For example:

```python
from main import stepmet_pipeline

text = stepmet_pipeline(
    domain="daz_a2",
    level="A2",
    style="schuelerfreundlich",
    user_task="""
Erstelle einen einfachen Dialog zum Thema „Einkaufen im Supermarkt“
für DaZ-Lernende auf Niveau A2, mit 8–10 Sprechblasen und
verständlichen, alltagsnahen Sätzen.
""",
)
print(text)
```

By defining additional patterns in `learningpaths.py` and style presets in
`stylecontrol.py`, you can adapt SPEF to any subject.

---

## 5. Licensing

The framework skeleton in this ZIP is provided as an example implementation
for the private SteP-met ecosystem.

If you plan to publish or license this framework commercially, make sure to:

- Adapt the LICENSE file to your needs.
- Add proper copyright information.
- Clarify ownership of the brand **SteP-met** (registered trademark).

---

## 6. Roadmap / TRL

The SPEF concept is suitable for supporting TRL upgrades:

- **TRL 4–5**: Local prototypes, experimentation with prompt flows.
- **TRL 6**: Validation in a relevant environment (e.g. FHGR lab, ibW test class).
- **TRL 6–7 (Azure-Deployment-fähig)**: Deployed as an Azure Web App / Function / API with monitoring.

The included TRL prompt template (`prompts/engineering_trl_prompt.txt`)
can be used to generate project plans and checklists for these steps.

---

## 7. Author

- **Author / Concept:** Christian Cahannes – SteP-met  
- **Focus:** Educational technology, DaZ/ABU, AI-supported learning and system development.  

This repository is a **reference ZIP** for use in proposals (e.g. Microsoft, FHGR, Innosuisse)
and as a starting point for real implementations on Azure.

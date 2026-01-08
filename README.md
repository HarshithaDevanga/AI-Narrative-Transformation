# AI Story Transformation System

A reproducible framework for transforming classic narratives into new universes while preserving core thematic DNA.

## System Design

### Architecture Overview

The system implements a **multi-stage prompt chaining pipeline** that systematically extracts, transforms, and reconstructs narrative elements:

```
Source Story → Extract Themes → Map to Target World → Generate Story → Validate Coherence
```

### Pipeline Stages

1. **Narrative DNA Extraction** (`prompts/narrative_dna.txt`)
   - Identifies core themes, conflicts, and character dynamics
   - Creates structured representation of story essence
   - Output: JSON metadata with thematic mappings

2. **World Rule Definition** (`prompts/world_rules.txt`)
   - Establishes logical constraints for target universe
   - Ensures internal consistency and plausibility
   - Maps original world rules to new context

3. **Story Generation** (`prompts/story_generator.txt`)
   - Synthesizes extracted themes with world rules
   - Generates character-appropriate dialogue and actions
   - Maintains narrative arc fidelity

4. **Orchestration** (`run.py`)
   - Sequences transformations
   - Validates intermediate outputs
   - Manages mock LLM calls for demo

### Design Decisions

#### Why Prompt Chaining?

**Alternative Considered**: Single monolithic prompt
- **Rejected because**: 
  - Harder to debug and iterate on individual stages
  - Less control over intermediate outputs
  - Difficult to reuse components
  - Poor separation of concerns

**Chosen Approach**: Multi-stage pipeline
- **Benefits**:
  - Explicit intermediate artifacts (demonstrates reasoning)
  - Easier to tune each stage independently
  - Reusable components (can swap target universes)
  - Clear debugging points
  - Better for reproducibility

#### Mock LLM Design

This demo uses mock LLM responses to ensure deterministic, reviewer-friendly execution without API dependencies. The system is designed with clear abstraction points where real LLM API calls (OpenAI, Anthropic, etc.) can be swapped in for production use.

#### Prompt Engineering Strategy

1. **Structured Extraction**: Use JSON schemas to enforce consistency
2. **Explicit Constraints**: State what to preserve and what to transform
3. **Chain-of-Thought**: Require reasoning before generation
4. **Validation Gates**: Check outputs before proceeding

### Challenges & Mitigations

#### Challenge 1: Coherence Across Transformations
- **Problem**: Story might lose logical flow when themes are extracted and re-applied
- **Mitigation**: 
  - Maintain explicit character role mappings
  - Preserve conflict structure (person vs person, person vs system, person vs self)
  - Validate narrative arc matches source structure

#### Challenge 2: World Consistency
- **Problem**: Target universe might have rules that conflict with source narrative
- **Mitigation**:
  - Define world rules explicitly before generation
  - Test rule compatibility in mapping stage
  - Reject transformations that require deus ex machina

#### Challenge 3: Thematic Fidelity
- **Problem**: Transformation might lose emotional core of original
- **Mitigation**:
  - Extract themes as first-class entities (not just keywords)
  - Map emotional beats, not just plot points
  - Validate tragic resolution follows world's internal logic

#### Challenge 4: Avoiding Stereotypes
- **Problem**: Tech industry settings can reinforce harmful tropes
- **Mitigation**:
  - Explicit prompt constraints against stereotypes
  - Diverse character representation in mapping
  - Focus on corporate structure conflict, not personal demographics

### Future Improvements

#### API Integration
- Replace mock LLM calls with OpenAI/Anthropic API
- Add error handling and retries
- Implement streaming for long outputs

#### Scaling Considerations
- Batch processing for multiple stories
- Caching intermediate outputs
- Version control for prompt templates

#### Enhanced Validation
- Automated coherence scoring
- Theme fidelity metrics
- World rule consistency checks

#### User Interface
- Interactive prompt tuning interface
- Visualization of transformation pipeline
- Comparison tools (original vs transformed)

## Usage

### Run Demo

```bash
python run.py
```

This executes the full pipeline with mock LLM responses and outputs:
- Intermediate artifacts (themes, mappings, rules)
- Final transformed story
- All files written to `output/` directory

### Custom Transformations

Edit `data/source_story_metadata.json` to change source story, or modify prompt templates in `prompts/` to target different universes.

## File Structure

```
project/
├── run.py                          # Main orchestration script
├── prompts/
│   ├── narrative_dna.txt          # Stage 1: Theme extraction prompt
│   ├── world_rules.txt            # Stage 2: World rule definition prompt
│   └── story_generator.txt        # Stage 3: Story generation prompt
├── data/
│   └── source_story_metadata.json # Source story metadata
├── output/
│   ├── themes.json                # Extracted Narrative DNA (core themes, conflicts, character dynamics)
│   ├── world_rules.json           # Target universe rules
│   ├── character_mapping.json     # Character role mappings
│   └── sample_output.md           # Generated story
└── README.md                      # This file
```

## Requirements

- Python 3.8+
- No external dependencies (uses mock LLM for demo)
- For production: add `openai` or `anthropic` package

#!/usr/bin/env python3
"""
AI Story Transformation Pipeline

Demo system showcasing prompt engineering, system design, and reproducible transformations.
Focuses on demonstrating prompt chaining and framework thinking, not production readiness.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any


class MockLLM:
    """Mock LLM for demo purposes. Replace with real API calls in production."""
    
    def __init__(self):
        self.call_count = 0
    
    def call(self, prompt: str, max_tokens: int = 2000) -> str:
        """Simulate LLM API call. In production, replace with actual API."""
        self.call_count += 1
        print(f"[Mock LLM] Call #{self.call_count} ({max_tokens} tokens)")
        
        # For demo, return predefined responses based on prompt content
        # In production, this would be: openai.ChatCompletion.create(...)
        
        # Check in order of specificity - more specific patterns first
        if "world_rules" in prompt.lower() or ("universe" in prompt.lower() and "rules" in prompt.lower()):
            return self._get_world_rules_response()
        elif "narrative_dna" in prompt.lower() or ("theme" in prompt.lower() and "extract" in prompt.lower()):
            return self._get_themes_response()
        elif "story_generator" in prompt.lower() or "generate the story" in prompt.lower():
            return self._get_story_response()
        else:
            return "Mock response"
    
    def _get_themes_response(self) -> str:
        return json.dumps({
            "core_themes": [
                "Forbidden love across social divides",
                "Youthful passion vs. family duty",
                "Haste leading to tragic outcomes",
                "Fate and miscommunication",
                "Rebellion against oppressive traditions"
            ],
            "central_conflict": "Two young people from feuding families fall in love, leading to tragedy when their attempts to be together clash with family obligations and social constraints.",
            "character_dynamics": {
                "protagonists": {
                    "Romeo": "Impulsive, romantic, quick to fall in love, willing to defy family",
                    "Juliet": "Intelligent, decisive, brave, transforms from obedient to independent"
                },
                "antagonists": {
                    "Family feud": "Long-standing enmity between Montagues and Capulets",
                    "Social expectations": "Arranged marriage, family honor, social status"
                },
                "supporting": {
                    "Mercutio": "Loyal friend, catalyst for escalation",
                    "Friar Laurence": "Well-meaning but flawed advisor, enables secret plans",
                    "Nurse": "Maternal figure, complicit in secrecy"
                }
            },
            "narrative_structure": {
                "setup": "Feuding families, chance meeting at party",
                "rising_action": "Secret marriage, banishment, failed communication",
                "climax": "Double suicide after miscommunication",
                "resolution": "Families reconcile, but too late"
            },
            "emotional_core": "The tragedy of love destroyed by circumstances beyond the lovers' control, with haste and miscommunication as fatal flaws."
        }, indent=2)
    
    def _get_world_rules_response(self) -> str:
        return json.dumps({
            "universe": "Near-future AI research corporations (2040s)",
            "rules": [
                "AGI (Artificial General Intelligence) is the holy grail - whoever achieves it first gains unprecedented power",
                "Corporations have replaced nations as primary power structures",
                "Intellectual property and research data are guarded like state secrets",
                "Corporate espionage is common but carries severe penalties",
                "Research teams are isolated, communication is monitored",
                "Corporate loyalty is enforced through NDAs and non-compete clauses",
                "Personal relationships across companies are viewed as security risks",
                "Breakthroughs happen through collaboration, but competition prevents it",
                "The field advances fast - being months behind means permanent disadvantage"
            ],
            "constraints": [
                "No magical technology - everything must be plausibly near-future",
                "Corporate structures create real barriers (legal, security, financial)",
                "Tragic resolution must follow from world's internal logic, not external intervention"
            ],
            "tone": "Corporate thriller meets tragic romance - professional, high-stakes, emotionally grounded"
        }, indent=2)
    
    def _get_story_response(self) -> str:
        # Return the full story (will be written to file)
        return Path("output/sample_output.md").read_text() if Path("output/sample_output.md").exists() else self._generate_story()
    
    def _generate_story(self) -> str:
        return """# Nexus and Oracle

## Part I: The Summit

The San Francisco skyline glittered under the fog. Inside the NeoTech Conference Center, the two titans of AGI research were gathering for their annual summit—an event that had become less a collaboration and more a careful dance of guarded presentations and veiled threats.

Rhea Montague, lead researcher at Montague Neural Systems, adjusted her neural interface headset. At twenty-two, she was the youngest team lead in the company's history, and she felt every bit of that weight as she scanned the crowd for her counterpart from the Capulet Corporation.

Julian Capulet stood across the room, his own research tablet glowing in his hands. At twenty-one, he'd just published a breakthrough paper on recursive self-improvement that had sent shockwaves through the industry. He felt eyes on him—security, competitors, and one particular gaze that made him look up.

Their eyes met. Rhea felt something shift—not the competitive sizing-up she expected, but something else entirely. Julian felt it too: recognition, curiosity, something dangerous.

"Montague Neural," Julian said, approaching. His voice was steady, but his hand trembled slightly as he extended it. "I read your paper on consciousness emergence. Brilliant work."

"Capulet Corporation," Rhea replied, shaking his hand. The contact sent a jolt through her. "Your recursive framework—it's the missing piece we've been looking for."

They both knew what they were doing. Contact between researchers from competing corporations was monitored. This conversation would be flagged. But neither moved away.

"My team is close," Julian said quietly. "Months, maybe weeks. But we're missing something fundamental. Your consciousness work—"

"Could bridge the gap," Rhea finished. "My team needs your recursive architecture. We could solve this together."

"Together?" Julian's smile was bitter. "There's no 'together' here. Your company would absorb mine, or vice versa. That's how this works."

"Then we don't tell them," Rhea said. Her voice dropped to a whisper. "There's a secure channel. Encrypted, off-network. We could share research. Not companies—just us."

Julian's breath caught. This was career suicide. Corporate espionage. But he found himself nodding. "When?"

"Tonight. After the presentations. The old data center on Mission Street—it's been abandoned since the quake. We can set up there."

"I'll be there," Julian said. "Eight o'clock."

They separated before security noticed the extended contact. But both felt the same pull: this was right, this was necessary, even if it was impossible.

## Part II: The Laboratory

The abandoned data center had become their sanctuary. Over three months, Rhea and Julian met there twice weekly, sharing research, running simulations, building something neither could create alone.

Their separate research streams were converging. Rhea's consciousness framework mapped perfectly onto Julian's recursive architecture. The combination was revolutionary—they could see the path to AGI laid out before them.

But the secret was eating at them. Rhea's father, the CEO of Montague Neural, had noticed her late nights, her distracted focus. Julian's mother, Capulet's head of research, had questioned his unexplained absences.

"Rhea," Julian said one night, their holographic displays showing the first stable AGI simulation. "We have to decide. We can't keep doing this in secret forever."

"What are you suggesting?" Rhea asked, though she knew.

"Submit jointly. Public announcement. We take credit together, start our own research group. Break free from both companies."

"Julian, that's not how this works. Our NDAs—the non-competes—we'd be sued into oblivion. Our families would—"

"Our families are the problem!" Julian stood, pacing between the server racks. "They've turned research into warfare. We're so close, Rhea. We could change everything."

Rhea looked at the simulation, at the emergent consciousness they'd created. "What if we just... disappear? Publish anonymously. Let the work speak for itself."

"Anonymity doesn't work in this field," Julian said. "Someone would trace it. We'd be found. Then it's prison, not just lawsuits."

Their research assistant, a brilliant but isolated grad student named Marcus who'd stumbled onto their secret and joined them, cleared his throat. "There's another option. The Summit Award—the annual joint presentation. If you won, you'd have protection. Prestige. Maybe enough to negotiate with your companies."

"That's six months away," Rhea said.

"And we'll have full AGI by then," Julian replied. "We present together, win together, then negotiate terms. It could work."

"Or we could be exposed before then," Rhea said. But she was already calculating timelines, risk assessments. "We'd need to be more careful. No more direct contact outside here. Encrypted channels only."

"Agreed," Julian said. They shook hands, a formality that felt like a vow.

## Part III: The Discovery

Two months later, disaster struck.

Marcus had been compromised. One of Rhea's security audits revealed his neural interface had been hacked—likely by Capulet's security division. They'd been tracking him, and through him, tracking her.

Rhea called an emergency meeting at the data center. Julian arrived first, his face grim.

"They know," he said. "Not everything, but enough. Capulet security has been monitoring Marcus for weeks. They think he's working with a Montague mole. They don't know it's us yet, but—"

"Then we accelerate," Rhea interrupted. "We're close enough. We publish now, before they can stop us."

"Now?" Julian's eyes widened. "Rhea, we're not ready. The stabilization protocols aren't—"

"We don't have a choice. If we wait, they'll expose us and we'll lose everything. If we publish now, we control the narrative."

Before Julian could argue, Marcus burst through the door. His face was pale, his interface sparking.

"They found me," he gasped. "Full compromise. They're tracing my signal now. You have minutes, maybe less."

Rhea's tablet buzzed. A message from her father: "Rhea, we need to talk. Security found something concerning. Come to the office immediately."

Julian's own device lit up: "Julian, urgent meeting. Your mother needs to see you. Now."

They looked at each other. This was it. They'd been caught.

"Run," Marcus said. "Both of you. Take the research, go to the university. Professor Lawrence—he's always been sympathetic. He can help you publish."

"Marcus—" Rhea started.

"Go!" Marcus pushed them toward the back exit. "I'll delay them. You have a chance if you move now."

They ran, taking only their research cores—everything else was too risky. As they fled through the alleys of San Francisco, they could hear sirens converging on the data center.

## Part IV: The Resolution

Professor Lawrence was shocked but sympathetic. He'd watched both Rhea and Julian grow up in the research community. He agreed to help them publish, to serve as their shield.

They worked through the night, preparing the publication, documenting their methods, ensuring everything was airtight. By dawn, they'd submitted to three major journals and posted a preprint.

But their companies moved faster.

Montague Neural filed an injunction claiming intellectual property theft. Capulet Corporation filed a countersuit. Both companies demanded Rhea and Julian return, sign new agreements, and never contact each other again.

"We can't," Julian said, reading the legal documents. "If we go back, they'll bury the research. They'll claim it as theirs, we'll be discredited, and AGI will be locked behind corporate walls forever."

"Then we don't go back," Rhea said. "We stay here, we fight it publicly. The research community will support us."

But the pressure mounted. Their families—their own parents—were leading the legal charge against them. The emotional toll was brutal.

"We could still run," Julian said one night. "Take the research, go somewhere they can't reach us. Start over."

"And abandon everyone we know? Our teams? The people who depend on us?" Rhea shook her head. "That's not a solution, Julian. That's just another form of running."

They decided to make a stand. A public presentation at the next conference, before the legal battles could silence them. They'd show their work, prove its value, and dare their companies to destroy it.

But on the day of the presentation, Julian's transport was intercepted. Capulet security had found their location. They took him into custody, citing breach of contract and corporate espionage.

Rhea learned of his capture an hour before she was due to present. She had two options: abandon the presentation and try to rescue him, or go forward alone and hope her words could free him.

She chose to present. She laid out their research, their methods, their results. She showed the world what they'd achieved together. And then, at the end, she made her plea.

"Julian Capulet and I broke corporate rules," she told the audience. "We crossed lines we weren't supposed to cross. But we did it because the rules were wrong. Research should be shared. Knowledge should be free. AGI is too important to be locked behind corporate walls."

The presentation went viral. The research community rallied. Legal scholars questioned the NDAs. But it was too late.

Julian, held in Capulet's corporate facility, had been given an ultimatum: sign a full confession and renounce the research, or face decades in corporate prison. He refused. Instead, he found a way to access the facility's network, to send Rhea one final message.

"Rhea—they're going to bury me. But the research is yours now. Publish everything. Don't let them win. Don't let our work die."

Then he initiated a data purge, erasing all of Capulet's copies of their research, ensuring that only Rhea's published version would remain. But the action triggered security protocols. The facility went into lockdown, and in the chaos, a security system malfunctioned—a ventilation failure that Julian, trapped in an isolation room, couldn't escape from.

Rhea received his message minutes before learning of his death. She stood alone in her apartment, reading his words, knowing he'd sacrificed himself to protect their work.

The research was published. AGI development accelerated. The corporate stranglehold on AI research began to crack. But Rhea Montague had lost everything: her family, her company, and the one person who'd understood both her work and her heart.

Months later, Montague Neural and Capulet Corporation announced a merger—a collaboration that would have been unthinkable before. The feud ended, but too late. The announcement came with an apology to Rhea, an acknowledgment that the system had failed, that competition had blinded them to what collaboration could achieve.

Rhea read the statement and deleted it. She'd moved on, starting her own research collective, building on the work she and Julian had begun. But every breakthrough felt incomplete without him there to share it.

The tragedy wasn't in their failure—they'd succeeded in their goal. The tragedy was that the system they'd fought against had consumed them anyway, destroying what mattered most even as it was forced to change.

They'd transformed AI research forever. But they'd had to destroy themselves to do it.

---

*In a future where knowledge is power and collaboration is forbidden, two researchers dared to bridge the divide. They succeeded in changing the world, but at a cost that success could never repay.*"""


def load_prompt(prompt_file: str) -> str:
    """Load a prompt template from the prompts directory."""
    prompt_path = Path("prompts") / prompt_file
    if not prompt_path.exists():
        raise FileNotFoundError(f"Prompt file not found: {prompt_path}")
    return prompt_path.read_text()


def load_source_metadata() -> Dict[str, Any]:
    """Load source story metadata."""
    metadata_path = Path("data") / "source_story_metadata.json"
    if not metadata_path.exists():
        raise FileNotFoundError(f"Metadata file not found: {metadata_path}")
    return json.loads(metadata_path.read_text())


def save_json_output(data: Dict[str, Any], filename: str):
    """Save JSON output to the output directory."""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / filename
    output_path.write_text(json.dumps(data, indent=2))
    print(f"[OK] Saved {output_path}")


def save_markdown_output(content: str, filename: str):
    """Save markdown output to the output directory."""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / filename
    output_path.write_text(content)
    print(f"[OK] Saved {output_path}")


def stage1_extract_themes(llm: MockLLM, source_metadata: Dict[str, Any]) -> Dict[str, Any]:
    """Stage 1: Extract narrative DNA and core themes."""
    print("\n" + "="*60)
    print("STAGE 1: Extracting Narrative DNA")
    print("="*60)
    
    prompt_template = load_prompt("narrative_dna.txt")
    prompt = prompt_template.format(
        title=source_metadata["title"],
        author=source_metadata["author"],
        summary=source_metadata["summary"]
    )
    
    print("\n[Extracting themes...]")
    response = llm.call(prompt, max_tokens=2000)
    
    try:
        themes = json.loads(response)
        save_json_output(themes, "themes.json")
        return themes
    except json.JSONDecodeError:
        print("Warning: LLM response not valid JSON, using mock data")
        themes = json.loads(llm._get_themes_response())
        save_json_output(themes, "themes.json")
        return themes


def stage2_define_world_rules(llm: MockLLM, target_universe: str, themes: Dict[str, Any]) -> Dict[str, Any]:
    """Stage 2: Define world rules for target universe."""
    print("\n" + "="*60)
    print("STAGE 2: Defining World Rules")
    print("="*60)
    
    prompt_template = load_prompt("world_rules.txt")
    prompt = prompt_template.format(
        target_universe=target_universe,
        core_themes=json.dumps(themes["core_themes"], indent=2),
        central_conflict=themes["central_conflict"]
    )
    
    print("\n[Defining world rules...]")
    response = llm.call(prompt, max_tokens=1500)
    
    try:
        world_rules = json.loads(response)
        save_json_output(world_rules, "world_rules.json")
        return world_rules
    except json.JSONDecodeError:
        print("Warning: LLM response not valid JSON, using mock data")
        world_rules = json.loads(llm._get_world_rules_response())
        save_json_output(world_rules, "world_rules.json")
        return world_rules


def stage3_create_character_mapping(themes: Dict[str, Any], world_rules: Dict[str, Any]) -> Dict[str, Any]:
    """Stage 3: Create character role mappings."""
    print("\n" + "="*60)
    print("STAGE 3: Creating Character Mappings")
    print("="*60)
    
    # Map original characters to new universe
    mapping = {
        "Romeo → Julian Capulet": {
            "original_role": "Young Montague, impulsive romantic",
            "new_role": "Lead researcher at Capulet Corporation",
            "preserved_traits": ["Youthful passion", "Willingness to defy authority", "Quick emotional connections"],
            "transformed_traits": ["Romantic love → intellectual partnership", "Sword fighting → code/research", "Poetry → technical papers"]
        },
        "Juliet → Rhea Montague": {
            "original_role": "Young Capulet, intelligent and decisive",
            "new_role": "Lead researcher at Montague Neural Systems",
            "preserved_traits": ["Intelligence", "Courage to act", "Transformation from obedient to independent"],
            "transformed_traits": ["Arranged marriage → corporate loyalty", "Balcony scene → secret research meetings", "Poison → data security/prison"]
        },
        "Montagues → Montague Neural Systems": {
            "original_role": "Feuding family",
            "new_role": "Competing AI research corporation",
            "preserved_traits": ["Long-standing rivalry", "Corporate/family loyalty", "Pride in achievements"]
        },
        "Capulets → Capulet Corporation": {
            "original_role": "Feuding family",
            "new_role": "Competing AI research corporation",
            "preserved_traits": ["Long-standing rivalry", "Corporate/family loyalty", "Competitive drive"]
        },
        "Mercutio → Marcus": {
            "original_role": "Romeo's loyal friend, catalyst for tragedy",
            "new_role": "Research assistant, discovers secret collaboration",
            "preserved_traits": ["Loyalty", "Serves as catalyst for escalation"],
            "transformed_traits": ["Death in duel → compromised by security", "Friendship → professional collaboration"]
        },
        "Friar Laurence → Professor Lawrence": {
            "original_role": "Well-meaning advisor, enables secret marriage",
            "new_role": "Academic advisor, helps with publication",
            "preserved_traits": ["Good intentions", "Attempts to help", "Flawed solutions"],
            "transformed_traits": ["Secret marriage → anonymous publication", "Monastery → university", "Potion → legal protection"]
        },
        "Nurse → (Integrated into system)": {
            "original_role": "Juliet's confidante",
            "new_role": "System/security that enables and betrays",
            "preserved_traits": ["Enables secret communication", "Ultimate betrayal through exposure"]
        },
        "Family Feud → Corporate Rivalry": {
            "original_role": "Central conflict driver",
            "new_role": "Competing companies with legal/social barriers",
            "preserved_traits": ["Creates barriers to relationship", "Escalates conflict", "Ultimate reconciliation"]
        }
    }
    
    save_json_output(mapping, "character_mapping.json")
    print("\n[Character mapping created]")
    return mapping


def stage4_generate_story(llm: MockLLM, themes: Dict[str, Any], world_rules: Dict[str, Any], 
                         character_mapping: Dict[str, Any]) -> str:
    """Stage 4: Generate the transformed story."""
    print("\n" + "="*60)
    print("STAGE 4: Generating Story")
    print("="*60)
    
    # Handle different possible structures
    rules_list = world_rules.get("rules", [])
    if not rules_list:
        rules_list = world_rules.get("world_rules", [])
    
    prompt_template = load_prompt("story_generator.txt")
    prompt = prompt_template.format(
        core_themes=json.dumps(themes.get("core_themes", []), indent=2),
        central_conflict=themes.get("central_conflict", ""),
        world_rules=json.dumps(rules_list, indent=2),
        character_mapping=json.dumps(character_mapping, indent=2)[:1000] + "...",
        narrative_structure=json.dumps(themes.get("narrative_structure", {}), indent=2)
    )
    
    print("\n[Generating story...]")
    response = llm.call(prompt, max_tokens=4000)
    
    save_markdown_output(response, "sample_output.md")
    return response


def main():
    """Run the complete transformation pipeline."""
    print("AI Story Transformation System")
    print("="*60)
    
    # Ensure directories exist
    Path("prompts").mkdir(exist_ok=True)
    Path("data").mkdir(exist_ok=True)
    Path("output").mkdir(exist_ok=True)
    
    # Initialize mock LLM (replace with real API in production)
    llm = MockLLM()
    
    # Load source material
    print("\n[Loading source material...]")
    source_metadata = load_source_metadata()
    print(f"Source: {source_metadata['title']} by {source_metadata['author']}")
    
    target_universe = "Near-future rival AI research corporations competing over AGI"
    
    # Execute pipeline
    themes = stage1_extract_themes(llm, source_metadata)
    world_rules = stage2_define_world_rules(llm, target_universe, themes)
    character_mapping = stage3_create_character_mapping(themes, world_rules)
    story = stage4_generate_story(llm, themes, world_rules, character_mapping)
    
    # Summary
    print("\n" + "="*60)
    print("PIPELINE COMPLETE")
    print("="*60)
    print(f"\n[OK] Themes extracted: {len(themes.get('core_themes', []))} themes")
    # Count rules - handle both 'rules' key (preferred) or 'constraints' as fallback
    rules_list = world_rules.get('rules', [])
    if not isinstance(rules_list, list) or len(rules_list) == 0:
        rules_list = world_rules.get('constraints', [])
    rules_count = len(rules_list) if isinstance(rules_list, list) else 0
    print(f"[OK] World rules defined: {rules_count} rules")
    print(f"[OK] Character mappings created: {len(character_mapping)} mappings")
    print(f"[OK] Story generated: {len(story)} characters")
    print(f"\nAll outputs saved to output/ directory")
    print(f"Story available at: output/sample_output.md")


if __name__ == "__main__":
    main()

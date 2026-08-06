# AI Portfolio

## Task 1: Cursor Setup

### Tools Installed

- Cursor IDE
- Git for Windows
- Claude Code extension
- Codex extension

### Steps Completed

1. Installed Cursor IDE.
2. Installed the Claude Code extension and signed in with a Claude Pro subscription.
3. Installed the Codex extension and signed in with my ChatGPT account.
4. Created a public repository named `ai-portfolio`.
5. Installed Git for Windows and configured Git with my username and email.
6. Cloned the GitHub repository to my local machine and opened it in Cursor.
7. Created this `README.md` to document the setup process.
8. Staged and committed the completed `README.md` using a descriptive Git commit message.
9. Authenticated with GitHub, pushed the commit to the remote GitHub repository and verified that the changes were published successfully.



### Issues Encountered and Solutions

**Git was not installed:** Cursor could not clone the GitHub repository because Git was not installed on my system.

**Solution:** Installed Git for Windows, configured Git with my username and email, then successfully cloned the repository.

---



## Task 2: Research Project



### Topic

**Cold Outreach Pipeline for B2B SaaS**

### Objective

The objective of this research project was to identify leading practitioners in B2B SaaS cold outreach and build a structured knowledge repository by collecting their recent LinkedIn content, YouTube transcripts, and supporting resources. The goal was not simply to archive content, but to organize actionable insights that can later be transformed into a practical outbound playbook.

### What the Repository Contains

- A curated list of industry experts with source links and personalized research annotations.
- LinkedIn posts converted into structured markdown summaries for easy reference and comparison.
- YouTube transcripts collected from each expert's most relevant recent videos.
- Python scripts for automated YouTube metadata collection, transcript retrieval, and relevance ranking.



### Experts Researched

The project includes research from practitioners actively building and teaching modern outbound systems. Each expert was selected for a specific area of expertise within the cold outreach pipeline.

- **Jason Bay** – Selected for his expertise in cold calling, outbound messaging, and sales prospecting frameworks.
- **Morgan J. Ingram** – Chosen for his insights into enterprise outbound sales, SDR development, and multichannel prospecting.
- **Armand Farrokh** – Selected for his practical frameworks on sales execution, discovery, qualification, and pipeline management.
- **John Barrows** – Chosen for his extensive experience in B2B sales training, prospecting, objection handling, and sales methodologies.
- **Donald Kelly** – Selected for his content on consistent prospecting habits, outbound sales fundamentals, and pipeline generation.
- **Connor Murray** – Chosen for his modern outbound strategies, AI-assisted prospecting, and scalable cold outreach systems.
- **Michael Humblet** – Selected for his thought leadership on credibility, buyer trust, and relationship-driven B2B sales.
- **TK Kader** – Chosen for his founder-led perspective on GTM strategy, demand generation, and predictable pipeline growth for SaaS companies.
- **Taylor Haren** – Selected for his expertise in cold email, LinkedIn outreach, personalization, and outbound messaging.
- **Alex Berman** – Chosen for his deep expertise in cold email systems, deliverability, outbound automation, and scalable lead generation.



### What the Scripts Do

The Python scripts automate the collection and organization of YouTube research data.

They are responsible for:

- Fetching videos from an expert's YouTube channel within a specified date range.
- Ranking videos based on relevance to the research topic using predefined outbound sales keywords.
- Selecting the highest-value videos for transcript collection.
- Retrieving transcripts using the Supadata API, with the YouTube Transcript API available as a fallback.
- Saving transcripts and metadata into a consistent folder structure for further analysis.



### Possible Further Steps

The collected repository is designed to serve as a structured knowledge base rather than a final deliverable. A natural next step would be to use a Large Language Model (LLM) to analyze the accumulated LinkedIn posts and YouTube transcripts, identify recurring themes, compare strategies across experts, and synthesize the findings into a comprehensive **Cold Outreach Pipeline for B2B SaaS**.

The accumulated research can be used to generate:

- A step-by-step outbound playbook derived from the combined expertise of all researchers.
- Best practices for prospecting, messaging, follow-up, objection handling, and pipeline generation.
- Common patterns and areas of agreement or disagreement between experts.
- Actionable frameworks and checklists for SDRs, Account Executives, and founders.
- A searchable knowledge base or AI assistant capable of answering questions using the collected research.

> **Status:** ✅ Completed

---



## Task 3: Playbook Generation and Editorial Review



### Objective

Following completion of the research repository, the next objective was to transform the collected knowledge into a practical and repeatable **B2B SaaS Cold Outreach Playbook**. Rather than relying solely on AI-generated summaries, the goal was to build a reproducible synthesis pipeline followed by a comprehensive manual editorial review to ensure the final playbook reflected the strongest methodologies across all experts.

---



### Knowledge Extraction and Structured Processing

Before generating the individual expert playbooks, an intermediate knowledge extraction pipeline was developed to convert the collected research into a structured format suitable for downstream synthesis.

The workflow included:

- Loading YouTube transcripts and LinkedIn summaries for each expert.
- Developing and iteratively refining dedicated prompt templates for knowledge extraction.
- Storing all Gemini prompts as separate `.txt` files to improve maintainability, reproducibility, and prompt version control.
- Processing YouTube transcripts and LinkedIn research in smaller batches to improve prompt reliability and output consistency.
- Sending the structured prompts to the Gemini API to extract actionable recommendations, frameworks, best practices, common mistakes, key insights, and other structured knowledge from each source.
- Saving the extracted information as standardized JSON files for every expert.
- Combining the generated JSON outputs into a consolidated knowledge base for each expert.

This intermediate extraction stage separated knowledge processing from document generation, resulting in a more structured, reproducible, and consistent pipeline while making it easier to validate extracted insights before synthesizing the final playbooks.

---



### Individual Expert Playbook Generation

Once the structured knowledge extraction was complete, a second Python pipeline was developed to generate standardized expert playbooks.

The workflow included:

- Loading the consolidated JSON knowledge base for each expert.
- Using a dedicated playbook generation prompt stored as a separate `.txt` file.
- Sending the prompt and structured knowledge to the Gemini API to generate a complete markdown playbook for each expert.
- Saving every expert playbook as a separate markdown document.
- Maintaining a consistent structure, formatting, and section hierarchy across all expert playbooks to enable downstream comparison and synthesis.

During development, individual processing blocks, prompt variations, and API workflows were tested independently before being integrated into the final pipeline to ensure consistent output quality, modularity, and reliability.

---



### Master Playbook Synthesis

Once all individual expert playbooks had been completed, a third synthesis pipeline was developed.

This pipeline:

- Loaded all editorially reviewed expert playbooks.
- Loaded a dedicated master synthesis prompt stored as a separate `.txt` file.
- Sent the prompt and consolidated expert playbooks to the Gemini API to generate an AI-produced master playbook.
- Saved the generated output separately as `research/ai_generated_playbook.md`.
- Preserved the AI-generated version as an intermediate artifact before manual review.

This separation ensured the original AI synthesis remained available while allowing independent human editorial refinement.

---



### Manual Editorial Review

The AI-generated master playbook underwent a complete manual editorial review.

This process included:

- Removing duplicated recommendations.
- Reorganizing related concepts into a logical sequence.
- Improving readability and consistency.
- Standardizing terminology across all sections.
- Verifying recommendations against the underlying expert playbooks.
- Rewriting sections where necessary to improve clarity while preserving the original intent.
- Adding structured source attribution throughout the document.

The result was a coherent operational playbook rather than a direct aggregation of AI-generated content.

---



### Playbook Analysis

Following completion of the final playbook, a companion analytical document (`playbook_analysis.md`) was created to document the editorial reasoning behind the synthesis process. Rather than serving as a summary of the playbook, this document critically evaluates the decisions made while transforming multiple expert methodologies into a single operational framework.

The analysis includes:

- Comparison of different methodologies recommended by multiple experts and justification for the methodology adopted in the final playbook.
- Identification of valuable concepts that were intentionally excluded from the final playbook, along with the editorial reasoning behind those decisions.
- Development of original ideas that extend beyond the source material while remaining consistent with the objective of the playbook.
- Critical evaluation of the final playbook's limitations and opportunities for further improvement.
- Assessment of experts whose methodologies were considered less suitable for the specific objective of building a repeatable B2B SaaS cold outreach pipeline.

Rather than documenting what the playbook contains, the analysis explains **why** specific editorial decisions were made and demonstrates the critical evaluation process used throughout the project.

---



### Final Deliverables

The final repository includes:

- Ten individual expert playbooks.
- An AI-generated master playbook.
- A manually reviewed and editorially refined final **B2B SaaS Cold Outreach Playbook**.
- A companion **Playbook Analysis** documenting editorial decisions, methodology comparisons, rejected concepts, original contributions, identified weaknesses, and critical evaluation of the final playbook.
- Supporting Python scripts, prompt templates, and structured JSON files used throughout the research and synthesis pipeline.

---


### Practical Application: 100Hires Sample Playbook

To demonstrate the practical application of the developed methodology, an additional sample playbook was created specifically for **100Hires**.

Rather than producing another generic outbound guide, the playbook adapts the synthesized B2B SaaS Cold Outreach methodology to 100Hires' business model as an AI-powered Applicant Tracking System (ATS). The resulting document illustrates how the same outbound principles can be tailored to a specific product, market, and Ideal Customer Profile (ICP).

The playbook covers:

- Strategic market segmentation and Ideal Customer Profile (ICP) definition.
- Prospect research focused on hiring activity and recruitment intelligence.
- Personalized messaging centered around hiring challenges and business outcomes.
- Multi-channel outbound sequences tailored for selling recruitment software.
- Discovery and qualification conversations for identifying recruitment pain points.
- Competitive positioning and objection handling against existing ATS solutions.
- AI-assisted sales workflows to improve productivity and personalization.
- Continuous optimization of outbound sales performance through data-driven improvements.

This additional deliverable demonstrates the ability to adapt a generalized outbound sales methodology into a company-specific sales playbook while preserving the core principles of structured B2B SaaS cold outreach.


> **Final Status:** ✅ All project objectives completed successfully.


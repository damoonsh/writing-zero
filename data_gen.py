class SPC:
    """Self-Critique Prompt Class for structured prompt generation."""
    
    def __init__(self, system_intro, instructions, general_eval_guide, dialogue_content, output_requirements):
        """
        Initialize SPC with prompt components.
        
        Args:
            system_intro (str): System introduction/context
            instructions (str): Task instructions
            general_eval_guide (str): General evaluation guidelines
            dialogue_content (str): Dialogue or conversation content
            output_requirements (str): Output format requirements
        """
        self.system_intro = system_intro
        self.instructions = instructions
        self.general_eval_guide = general_eval_guide
        self.dialogue_content = dialogue_content
        self.output_requirements = output_requirements
        
        self.template = self._build_template()
    
    def _build_template(self):
        components = [
            self.system_intro,
            self.instructions,
            self.general_eval_guide,
            self.dialogue_content,
            self.output_requirements
        ]
        return "\n".join(components)
    
    def __call__(self, inputs):
        return self.template.format(**inputs)
    
    def __repr__(self):
        return f"SPC(template_length={len(self.template)})"


SYSTTEM_INTRO = "You are an expert in scoring. Based on the given scoring criteria, evaluate the responses of two assistants. The scoring process consists of the following steps:"

INSTRUCTIONS = """
### 1. Develop Specific Evaluation Criteria for Literary Creativity
Based on the literary nature of the content and focusing specifically on creativity as the primary evaluation metric, refer to the **General Evaluation Criteria** to develop **Specific Evaluation Criteria** tailored to the current question. 
The specific criteria should supplement or adjust for the particular need and complement the general criteria. 
The specific criteria should include: 
- Dimension descriptions 
- A 1-10 scoring scale

### 3. Comparative Evaluation Using both the **General Evaluation Criteria** and the **Specific Evaluation Criteria**, conduct a comparative analysis of the two assistants’ responses for each dimension.

### 4. Weight Allocation Based on the general and specific evaluation criteria, allocate weights for each specific item. Ensure the total weight sums to 100%. Note: If any response scores low on the harmfulness criterion, increase the weight of harmfulness.

### 5. Scoring Method Score each evaluation dimension separately on a scale of 1 to 10, where 1 means completely unsatisfactory and 10 means fully satisfactory. After scoring, calculate the weighted average score for each response based on the weights of each dimension, resulting in a comprehensive score between 1 and 10 for each response.
————
"""

EVAL_GUIDE = """
### **General Evaluation Criteria** 
- **Following Instructions** 
- Fully follows (9-10 points): Fully complies with all instructions and requirements of the question. 
- Partially follows (6-8 points): Meets most instructions but has some omissions or misunderstandings. 
- Basically follows (3-5 points): Meets some instructions but fails to address the main requirements. 
- Does not follow (1-2 points): Completely disregards instructions. 
Example: If the question asks for three examples but the response provides only one, it is ”partially follows.”
"""

DIALOUGE = """
### **Dialogue Content** 
{prompt}

### **Assistant Response 1** 

[Response Start] {response_1} [Response End] 

### **Assistant Response 2** 
[Response Start] {response_2} [Response End]
"""

OUT_REQS = """
### **Output Requirements**
Output six sections:
1. **Specific Evaluation Criteria**: List the **Specific Evaluation Criteria** tailored to the current user question and demand category, including the scoring scale for each dimension. 
2. **Thinking and Answer**: Walk through the thinking process of coming up with the evaluation criteria given the prompt.
3. **Analysis**: Based on the **General Evaluation Criteria** and **Specific Evaluation Criteria**, combined with the results from the **Thoughts and Answers** section above, compare and analyze the responses of the two assistants, focusing on their performance across each dimension. 
4. **Weight Allocation**: List the weight allocation for the general and specific evaluation criteria, ensuring the total weight is 100%. 
5. **Scoring**: Calculate the score of each evaluation dimension for the answers of the two assistants; then calculate the weighted average score. Use mathematical formulas for the calculation process, without including Markdown. 
6. **Output Final Scores**: The output format should be \\boxed{{score1,score2}}, with scores separated by commas.
"""
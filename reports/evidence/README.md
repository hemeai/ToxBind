# Reading claims about conservation and protection

[Open the Excel workbook](outcomes.xlsx) · [Browse the CSV](outcomes.csv) · [Read the India review](../Snakebite%20antivenom%20evidence%20in%20India.md)

**What does “broad protection” mean in this paper?** Start by naming the outcome, who or what was assessed, and how long the observation lasted. A statement about similarity between proteins answers a different question from a statement about recovery in patients.

## Five claims that need different evidence

| Claim | What it describes | What remains unknown |
| --- | --- | --- |
| Sequence conservation | How much of the amino acid sequence is shared among the examples compared | Whether those examples represent the wider population or have the same three-dimensional shape |
| Structural conservation | Whether proteins share a three-dimensional arrangement | Whether they interact with the same molecules or perform the same function |
| Binding | An observed physical interaction under stated conditions | Whether the interaction changes a harmful effect |
| Cross-neutralization | Reduction of a specified harmful effect across multiple tested samples | Whether the result extends to untested samples, other outcomes or people |
| Clinical benefit | A difference in a patient outcome such as survival, pain or daily function | Whether the benefit extends to other populations and care settings |

Proteins with very different sequences can share a fold, and a common fold can support multiple functions. See the EMBL-EBI introductions to [sequence and structure](https://www.ebi.ac.uk/training/online/courses/proteins-domains/methods-for-identifying-and-classifying-protein-domains/structure-based-domain-identification-methods/) and [protein folds](https://www.ebi.ac.uk/training/online/courses/proteins-domains/domains-motifs-and-regions/common-protein-folds-and-architectures/).

## Three ways to read the workbook

1. **Filter Study to Vázquez Torres.** The authors report cell protection, survival in small groups of mice and an inconclusive skin injury pilot. Collapsing those rows into a single success rate would hide the uncertainty about injury. [Nature, 2025](https://doi.org/10.1038/s41586-024-08393-x)
2. **Filter Study to Ahmadi.** The 17 of 18 result counts samples for which every mouse survived. It gives neither an individual survival probability nor a percentage of patients protected. The 7 of 11 result came from a different comparison. Subtracting those percentages would not estimate a treatment effect. [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12629983/)
3. **Compare Geography with Evidence.** “Indian samples” describes material in an animal study. “India and US” identifies pooled clinical populations. BRAVO and BRAVIO studied a different intervention, so their results cannot resolve the clinical value of the proteins in the original project paper. [Samanta](https://pubmed.ncbi.nlm.nih.gov/42715346/), [BRAVO](https://pmc.ncbi.nlm.nih.gov/articles/PMC11499837/) and [BRAVIO](https://pmc.ncbi.nlm.nih.gov/articles/PMC13614639/)

## Scope and maintenance

This is a selection from the December 2026 [research notes](../../research_notes/Snakebite%20antivenom%20evidence%20in%20India/). Year means publication year or first online publication. Geography identifies the study population or sample origin where reported. “Preclinical panel” leaves geography unspecified. CI means confidence interval. Amber cells mark entries reviewed only from an abstract.

Each row records a finding. Multiple rows can share participants, and reviews can include studies listed elsewhere. Count distinct publications by study and year. Never add the denominators across rows. The workbook contains no ranking or pooled estimate of its own.

To update the workbook, edit [outcomes.csv](outcomes.csv), keeping one finding per row and a direct source URL. From the repository root, run the following command with Python and openpyxl 3.1.5 installed.

```sh
python3 reports/evidence/export.py
```

The [exporter](export.py) recreates the workbook and checks the saved values and links against the CSV. Manual Excel edits will be overwritten. Source interpretation still requires review against the publication.

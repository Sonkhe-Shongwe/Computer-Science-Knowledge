# Y3-10 | Artificial Intelligence and Machine Learning

Status: V2 QA accepted; V1 preserved. Approved RC2; D14 routine production; D15 freeze preserved.

## Coverage
17 slides justified by the breadth of the master-index scope (classical AI, learning, evaluation, neural networks, LLMs, vision and responsibility); within the 20-slide ceiling. Foundations (1), state-space search and strategies (2–3), knowledge representation/reasoning (4), planning and agents (5), supervised/unsupervised learning and prediction tasks (6–7), splits and evaluation (8–10), leakage and overfitting (11), neural networks and training (12–13), LLMs (14), vision (15), responsible AI (16), executable classification metrics (17). Diagrams conceptual; counts synthetic. The displayed Python metric example and path-cost arithmetic are asserted in CI. Positive class is explicit; denominators nonzero in the fixture. No trained model, deployment or benchmark.

## Reference basis
- Russell and Norvig, Artificial Intelligence: A Modern Approach, 4th edition (search, knowledge, inference, planning, agents).
- Hastie, Tibshirani and Friedman, The Elements of Statistical Learning, 2nd edition (supervised learning, regularisation, evaluation).
- scikit-learn user guide: https://scikit-learn.org/stable/user_guide.html (metrics, model selection and preprocessing).
- Goodfellow, Bengio and Courville, Deep Learning (2016): https://www.deeplearningbook.org/
- Vaswani et al., Attention Is All You Need (2017): https://arxiv.org/abs/1706.03762
- Szeliski, Computer Vision: Algorithms and Applications, 2nd edition: https://szeliski.org/Book/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework

Source: [build.py](build.py). Simplified quick-reference examples, not exhaustive coverage or a safety/compliance certification. Native Windows rendering untested.

## V1 QA and V2 correction
[PDF](Artificial-Intelligence-and-Machine-Learning.pdf) | [PowerPoint](Artificial-Intelligence-and-Machine-Learning.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). Run 46520785796; publication cb873ef3cae6d11cbc5f4f1e5fdddaa8a833fc3e. 17 slides, 485 editable shapes; 19/19 independent hashes matched; 17/17 renders inspected. V1 QA 94/100 but revision required under D12 for search diagram connector-label clearance. V2 source [build_v2.py](build_v2.py) relocates both labels and clarifies A* and gradient descent wording. Original V1 preserved; acceptance pending.

## Accepted V2
[PDF](Artificial-Intelligence-and-Machine-Learning-v2.pdf) | [PowerPoint](Artificial-Intelligence-and-Machine-Learning-v2.pptx) | [Build evidence](build-evidence-v2.json) | [Visual review](visual-review-v2.json). Run 46521585742; publication c9001981a14149332e4c199d8e6329e2ed6dc18c. 17 slides, 485 editable shapes; 19/19 independent hashes matched; three revised renders inspected and fourteen hash-identical V1 reviews reused. QA 97/100 under D14; not explicitly owner-approved. V1 remains preserved.

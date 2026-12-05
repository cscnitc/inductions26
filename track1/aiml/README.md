# Adversarial Robustness of Image Classifiers

## Problem statement

Image classifiers can be highly accurate on normal images, yet fail when someone adds tiny changes that humans barely notice. **How reliable is an image classifier when someone deliberately tries to fool it?**

Build a simple, reproducible framework that attacks image classification models using FGSM and PGD, measures how accuracy changes with attack strength, and compares which models resist better.

We would highly suggest to go through this resource https://adversarial-ml-tutorial.org/ 

## Tasks

### Core (mandatory)

1. **Train models.** Train one CNN on MNIST. Train or fine-tune two different architectures on CIFAR-10, for example a small CNN and ResNet-18. Report clean accuracy.
2. **Implement attacks.** Write FGSM and PGD yourself. You may use a library only to verify your results.
3. **Evaluate.** Measure accuracy under both attacks at every strength listed below.
4. **Compare.** Plot accuracy against attack strength and show original and adversarial images with their predictions.
5. **Explain.** State which model is more resistant, how FGSM and PGD differ, and what weaknesses you observed.

### Bonus (optional)

- Defend a model with adversarial training and measure what it costs in clean accuracy
- Compare against a pretrained robust model from [RobustBench](https://github.com/RobustBench/robustbench)
- Test whether adversarial images made for one model also fool another

## Attack settings

ε is the maximum change allowed to any pixel (L∞ norm), with pixel values scaled to 0–1.

| Setting | MNIST | CIFAR-10 |
| --- | --- | --- |
| ε values | 0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3 | 0, 1/255, 2/255, 4/255, 8/255 |
| PGD steps | 40 | 20 |
| PGD step size | 2.5 × ε / steps | 2.5 × ε / steps |
| PGD start | Random point within ε | Random point within ε |
| Evaluation data | Full test set | Full test set |

## Deliverables

- A GitHub repository with code, a README and a requirements file
- One command or notebook that reproduces your results
- A results table: model, attack, ε, accuracy
- Accuracy vs ε plots and sample adversarial images
- A report of at most 4 pages with your analysis

## Judging criteria

| Criterion | Weightage |
| --- | --- |
| Correct implementation of FGSM and PGD | 35 |
| Model comparison and analysis | 30 |
| Reproducibility and code quality | 20 |
| Report and explanation | 15 |
| Bonus tasks | up to 15 extra |

You should be able to explain every part of your code. Cite any code or material you reuse.

## Additional Resources

| Resource | Use it for |
| --- | --- |
| [PyTorch: Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | Getting started with PyTorch |
| [PyTorch FGSM tutorial](https://docs.pytorch.org/tutorials/beginner/fgsm_tutorial.html) | Understanding your first attack |
| [Adversarial Robustness: Theory and Practice](https://adversarial-ml-tutorial.org/) | FGSM, PGD and adversarial training explained |
| [FGSM paper](https://arxiv.org/abs/1412.6572) | Original FGSM method |
| [PGD paper](https://arxiv.org/abs/1706.06083) | PGD and adversarial training |
| [Torchattacks](https://github.com/Harry24k/adversarial-attacks-pytorch) | Verifying your attacks |
| [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html) and [MNIST](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.MNIST.html) | Datasets |

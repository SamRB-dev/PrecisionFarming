# Utilities

We use these helper scripts to build datasets, inspect annotations, compare masks, and calculate inter annotator agreement.

## Directory contents

| Path | Purpose |
|---|---|
| `build_dataset_zip.py` | Builds the project dataset archive. |
| `compare_annotations.py` | Creates visual comparisons of two annotators' segmentation masks against the original image. |
| `evaluate_annotations.py` | Calculates class wise Intersection over Union and ignore statistics. |
| `requirements.txt` | Python dependencies for the utility scripts. |

## Requirements

Install dependencies from the repository root:

```bash
python -m pip install -r utils/requirements.txt
```

## Run annotation comparison

From the repository root:

```bash
python utils/compare_annotations.py
```

To compare one image ID:

```bash
python utils/compare_annotations.py --image-id DJI_0000
```

## Run quantitative inter annotator evaluation

From the repository root:

```bash
python utils/evaluate_annotations.py
```

To evaluate one image pair:

```bash
python utils/evaluate_annotations.py --image-id DJI_0000
```

The evaluator matches ZIP exports by filename stem in the two annotation directories. It supports single channel and indexed masks containing IDs `0`, `1`, `2`, and `255`, plus RGB masks using the configured project palette.

## Inputs and outputs

| Path | Role |
|---|---|
| `data/initial_inspection_samples/` | Original images matched by filename stem. |
| `data/mutual_annotated_samples/annot_list_1/` | First annotation set. |
| `data/mutual_annotated_samples/annot_list_2/` | Second annotation set. |
| `experiments/annotation_comparisons/` | Generated visual comparison images. |
| `experiments/annotation_evaluation/` | Per image IoU, aggregate IoU, ignore statistics, and skipped image reports. |

For quantitative evaluation, the evaluator uses the agreed project palette strictly. If either mask in an image pair contains an unknown RGB colour, an invalid class ID, or mismatched dimensions, the evaluator skips the entire pair. It does not resize masks.

## Metric

For each class:

```
IoU = intersection / union
```

Pixels are excluded from all class calculations if either annotator marks the pixel as `255`. The excluded fraction is reported separately. Intersections and unions are pooled across matched images before aggregate IoU is calculated. A zero union is reported as `N/A`.

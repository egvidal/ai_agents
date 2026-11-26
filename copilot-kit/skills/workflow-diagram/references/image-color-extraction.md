# Connector color extraction from a reference image

Use only when reproducing an existing workflow image and the connector colors cannot be read reliably by eye.

1. Identify each node's bounding box in the image and list the expected connectors from the workflow source.
2. Sample pixels only in connector gaps and branch lanes, away from node borders, labels and arrowheads.
3. Record one dominant non-background RGB value per connector, checking several points along its path.
4. Confirm the opposing semantic colors do not appear on the sampled path.
5. Map each connector to green (on success), red (on failure) or blue (always); keep the declaration order in the spec so each `linkStyle` index stays traceable.
6. After rendering, verify the SVG contains the same colors on the same connectors.

Use local tooling such as Python with Pillow/NumPy. If no image-analysis tooling is available, record the limitation and ask the user for the color mapping instead of guessing.

Record every resolved connector (source, target, color, semantic) in `docs/workflows.md`, and any visually ambiguous route as unresolved.

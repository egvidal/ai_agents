# Failure Decision Tree

- Request incomplete or contradictory: classify as `input-design-defect`
- Topology unrealistic or incompatible with the target runtime: classify as `input-design-defect`
- External package, image, network, DNS, or host dependency unavailable: classify as `dependency-platform-defect`
- Provisioning logic fails despite valid inputs and available dependencies: classify as `provisioning-execution-defect`
- Provisioning succeeds but readiness checks fail: classify as `validation-defect`

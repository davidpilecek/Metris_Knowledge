# Metris platform overview

## What is established here

Metris is the platform scope for this repository. Display Studio is the first documented application. The retained Display Studio material demonstrates an environment that includes display artifacts, graphical and dynamic objects, controller/application/block faceplate identities, and direct OPC UA bindings in at least one historical sample.

## What is not yet established

The repository does not currently have evidence for:

- a complete inventory of Metris applications;
- ownership and dependency boundaries between applications;
- shared authentication, authorization or runtime-context contracts;
- shared deployment, packaging or versioning rules;
- a canonical cross-application data model;
- public or internal APIs common to the whole platform.

Do not infer those details from Display Studio alone. As new applications are captured, promote a fact into `docs/platform/` only when sources show that it is cross-application.

## Platform-level documentation goals

Future evidence should make it possible to document:

1. application inventory and purpose;
2. artifact formats and storage locations;
3. integration boundaries and data flows;
4. identity, roles and runtime context;
5. OPC, PLC and other external-system conventions;
6. deployment and version compatibility;
7. safe creation, modification and validation workflows;
8. reusable tools, parsers and test fixtures.

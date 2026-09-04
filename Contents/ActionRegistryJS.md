registering certain patterns with actions

- = Registry ID + Pattern prototype + inner `ActionJS` + Great-pattern marker (default false)
- weak-typed constructor `ActionRegistryJS.of(...)`: args in any order among pattern / id (string or `ResourceLocation`) / action / isGreat, missing ones auto-filled (id from pattern signature, fresh `ActionJS`, `false`); only the pattern is required
- transparent proxy of inner `ActionJS`: operate setters (`setOperate` & variants), `mediaCost` and `preCheckMedia` are callable directly on the registry object
- great spells are auto-tagged with per-world / enlightenment tags

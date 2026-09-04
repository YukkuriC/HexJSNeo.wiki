taking an arbitrary pattern and retrieving its meanings

- registers a JS `tryMatch(pattern, env)` factory consulted for every drawn pattern:
    - null / undefined: no match, falls through to later matches
    - a `SpecialHandler`: as a match result, executed afterwards
- `SpecialHandlerJS.create(action, name)` to help build a `SpecialHandler`, in which `action` could be another specially created `ActionJS`
- chain setter `setTryMatch` for KJS-ish usage

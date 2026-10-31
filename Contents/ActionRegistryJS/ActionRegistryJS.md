registering certain patterns with actions

- = Registry ID + Pattern prototype + inner `ActionJS` + Great-pattern marker (default false)
- weak-typed constructor `ActionRegistryJS.of(...)`: args in any order among pattern / id (string or `ResourceLocation`) / action / isGreat, missing ones auto-filled (id from pattern signature, fresh `ActionJS`, `false`); only the pattern is required
    - string args matching `[direction,]angleString` or `angleString,direction` (e.g. `'WEST,assassass'` / `'assassass,WEST'`, direction optional & case-insensitive, default `east`) are patterns regardless of position; other strings are ids
- transparent proxy of inner `ActionJS`: operate setters (`setOperate` & variants), `mediaCost` and `preCheckMedia` are callable directly on the registry object
- great spells are auto-tagged with per-world / enlightenment tags

# Examples

<details open>

```js
let { ActionJS, ActionRegistryJS } = HexJS
let { HexPattern } = HexJS.APIFlat

// the way of least sugar
let action = new ActionJS()
/* omitted code preparing it */
let pattern = HexPattern.fromAngleString('deaqqwww', 'south_east', false)
let registrySugar0 = new ActionRegistryJS(pattern, 'some_namespace:some_id', action, false) // last bool for "isGreat"

// the way of more sugar
// inner action created automatically, and its methods piped out
let registrySugar1 = ActionRegistryJS.of(
    // we don't care orders anymore
    'some_namespace:some_id',
    pattern,
    true,
)
    .setOperateMutableStack((stack, env) => {
        registrySugar1.preCheckMedia(env, 114514)
    })
    .setOperateInParens((env, image, cont, thisIota) => {
        // and these methods pipe between themselves, too
    })

// string as pattern + auto-gen registry ID
let registrySugar2 = ActionRegistryJS.of(
    'WEST,assassass', // shortcut for pattern constructor
    // generated ID using pattern angles signature: hexjsneo:assassass
)
```
</details>

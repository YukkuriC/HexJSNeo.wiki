highly customizable mishap types

- declaring the type using `MishapJS.type()` first, quite similar to `IotaJS`
- calling `type.create()` or `type.create(data)` for a mishap of this type
- KJS-ish piped methods to override all behaviors of created mishaps

# Examples

<details open>

```js
let {
    ActionRegistry,
    MishapJS,
    APIFlat: { HexPattern },
} = HexJS

// declaring a mishap type with custom message & execution logic, everything else default
let MishapSus = MishapJS.type()
    .setConstErrorMessage(Text.red('SUS'))
    .setExecute((mishap, env, ctx, stack) => {
        env.castingEntity.kill()
    })
this.MishapSus = MishapSus

// a familiar action throwing this new mishap
// pattern credit: HexTweaks
let actionSus = ActionRegistry.of(
    HexPattern.fromAngleString('dewdeqwwedaqedwadweqewwd', 'west', false),
    'yc:sus',
    true,
).setOperate(() => MishapSus.create())
```

</details>

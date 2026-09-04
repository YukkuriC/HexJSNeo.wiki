basis for all executables

- customizable `operate` & `operateInParens`, with high degree-of-freedom return value handling:
    - an `OperationResult` like vanilla: directly accepted
    - a `Mishap`: throws it no matter it's returned or thrown
    - a list of things among:
        - `Iota`: append to current stack
        - number, bool, entity, `Vec3`, null, undefined...: auto converted to iota
        - `SideEffect`: append to side-effect list
        - `SpellContinuation` and/or `EvalSound`: overrides default
- additional helper methods for creating `operate` varieties:
    - `setOperateMutableStack`: converts current stack to a mutable iota list, and modifies it freely
    - `setOperateArgsSplit`: auto-extracts first X iotas on stack top as `ArgsJS` object like most of vanilla spells
- assigning `mediaCost` to auto-attach media-cost side effect on operate, with `preCheckMedia` methods to help check & mishap before logics
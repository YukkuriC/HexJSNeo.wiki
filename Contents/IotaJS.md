highly customizable iota types

- NBT-backed custom iotas: `IotaJS.type(id)` creates the type, iota data is a plain `CompoundTag` with codec / streamCodec auto-derived
- overriding common iota interfaces (display, color, size, etc.) with either callbacks or constants
- optional executability via `setOperate`: toggles custom execution outside / inside parens and passes an inner `IotaAction` (yet another `ActionJS`) to set operate methods on; reading `action.iota` for the calling iota, or directly `action.data` for its content

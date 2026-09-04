vanilla but in JS, with more convenient Key creation

- each component takes a key string as the first constructor arg, from which the `Key` is auto-created & cached (`setKey` to change it later)
- available components (functionality same as vanilla): `ExtractMedia` (`Pre` / `Post`), `PostCast`, `PostExecution`, `IsVecInRange`, `HasEditPermissionsAt`

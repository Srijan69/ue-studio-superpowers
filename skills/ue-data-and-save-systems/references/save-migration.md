# Migrating a progress slot from v1 to v2

A v1 save has `SaveVersion` (Integer) and `Coins` (Integer). Version 2 introduces `Charges` (Integer). Give legacy players three charges exactly once. Keep the serialized fields and their types stable. Explicitly initialize new games to version 2 with three charges. Never assume an absent version field means the latest version.

## Blueprint

On a loaded working copy of the SaveGame object, implement a custom event `UpgradeV1`.

1. Get SaveVersion → Equal (Integer) with 1 → Branch.
2. True → Set Charges to 3 → Set SaveVersion to 2.
3. False → leave the object unchanged. In the caller, proceed only when SaveVersion now equals 2. Reject unsupported versions without writing. Validate that both counts are nonnegative.

## C++

In the equivalent `USaveGame` subclass use reflected integer fields. The helper below returns whether the resulting version is supported.

```cpp
bool UpgradeProgress(int32& SaveVersion, int32& Charges)
{
    if (SaveVersion == 1)
    {
        Charges = 3;
        SaveVersion = 2;
    }
    return SaveVersion == 2;
}
```

Pass the working copy's fields by reference. Reject failed loads, failed casts, unsupported versions and invalid counts before applying state. Write a separate slot asynchronously, wait for success, then reload and verify before promoting it. Preserve the original on any failure.

## Regression cases

| Input (version, coins, charges) | Expected |
|---|---|
| 1, 42, absent | 2, 42, 3 |
| 2, 42, 0 after spending | Unchanged. Upgrading again must never refill inventory. |
| 3, 42, 7 | Unsupported and unchanged |
| Missing or unreadable | Offer recovery or a new slot without overwriting the old one |


On UE 5.8.4 Win64, the sample wrote a v1 Blueprint save with 42 coins before the Charges property existed. After a rebuild, the graph and C++ helper agreed on all three version cases above, including repeated calls. The v2 slot reloaded with 42 coins and three charges. Test asynchronous failure handling and recovery separately in the target project.

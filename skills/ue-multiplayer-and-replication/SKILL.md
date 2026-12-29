---
name: ue-multiplayer-and-replication
description: Use for UE networking, RPC ownership, RepNotify and latency testing. Skip local-only behavior.
---

# UE5 Multiplayer and Replication

Networking cannot be bolted on at the end. Server authority, ownership, and replication shape **every** class, component, and UI flow from day one.

## 1. The mental model (never violate)

- **The server is the source of truth** for gameplay state (health, inventory, hits, win/lose, spawns, currency).
- **Clients send intents, never outcomes:** *"I pressed Fire targeting here"* → Server validates cooldown, ammo, range, and line-of-sight → Server applies damage → Server replicates result.
- **Cosmetics run locally or via cues/unreliable effects:** sounds, particles, camera shake, UI animations.
- Know the roles:
  - `ROLE_Authority` (server; check `HasAuthority()`)
  - `ROLE_AutonomousProxy` (owning player's client pawn)
  - `ROLE_SimulatedProxy` (other players' pawns / server actors seen on clients)
- Know where classes exist:
  - `GameMode`: **server ONLY** (never exists on clients!).
  - `GameState` & `PlayerState`: replicated to everyone.
  - `PlayerController`: server + owning client only (NOT other clients).
  - `HUD` / `Widgets`: **local owning client only** (never on dedicated server!).

## 2. Replicated properties vs RPCs

| Need | Use | Why |
|---|---|---|
| Persistent state that late-joiners & everyone must stay synced on (health, door open, ammo, phase) | **Replicated Property** (`UPROPERTY(Replicated)` or `ReplicatedUsing=OnRep_...`) | Automatically handles late join, relevancy, and dropped packets |
| One-shot client → server intent (request fire, interact, equip) | **`Server` RPC** (validate everything on server!) | Needs owning client connection |
| One-shot server → owning client feedback (show error toast, open trade UI) | **`Client` RPC** | Sent only to that player |
| Brief cosmetic event visible to nearby clients (muzzle flash, explosion SFX) | **`NetMulticast` Unreliable** | **Never** use for persistent state (late joiners & out-of-range clients miss it!) |

## 3. Critical UE5 C++ vs Blueprint replication gotchas

- **C++ `OnRep_` does NOT fire automatically on the server!** In Blueprint, `Set w/ Notify` calls `OnRep_` on both server and clients. In C++, setting a replicated variable only triggers `OnRep_` on **clients** — call `OnRep_MyVar();` explicitly on the server when the server also needs that reaction!
- **Register every replicated C++ property** in `GetLifetimeReplicatedProps` using `DOREPLIFETIME(AMyClass, MyProp);` (or `DOREPLIFETIME_CONDITION(..., COND_OwnerOnly)` to save bandwidth!). Don't forget `#include "Net/UnrealNetwork.h"`.
- **Enable replication on the actor/component:** `bReplicates = true;` (Actor), `SetIsReplicatedByDefault(true);` (Component).
- **RPC ownership rule:** a `Server` RPC only executes if the calling client **owns** the Actor's chain (e.g., their `PlayerController`, possessed `Pawn`, or owned component). Calling a `Server` RPC on a world door actor fails silently! Route through the PlayerController/Pawn component instead.
- **Reliable RPC discipline:** avoid spamming `Reliable` RPCs every frame (can overflow the reliable channel buffer and disconnect the client!). Use `Unreliable` for high-frequency/cosmetic traffic; reserve `Reliable` for critical discrete state changes.
- **Keep `_Validate()` strictly for anti-cheat / malformed input:** returning `false` from `_Validate()` **immediately disconnects the client!** Check impossible/tampered values (e.g., NaN, absurd array length, invalid protocol bounds) inside `_Validate()`. Check normal gameplay rejections (range, cooldown, stamina, death races under latency) inside `_Implementation()` so honest laggy players are never kicked.
- **Bandwidth & relevancy:** use `COND_OwnerOnly`, `COND_SkipOwner`, `COND_InitialOnly`, lower `NetUpdateFrequency` for slow actors, and consider `NetDormancy` for static doors/pickups.

### Minimal C++ replication pattern

```cpp
// Public section of AMyDoor in MyDoor.h
// Set bReplicates = true in the actor constructor.
void SetDoorOpen_Server(bool bNewOpen);

UPROPERTY(ReplicatedUsing=OnRep_DoorOpen)
bool bIsDoorOpen = false;

UFUNCTION()
void OnRep_DoorOpen(); // Optional: void OnRep_DoorOpen(bool bOldIsDoorOpen)

// In MyDoor.cpp
#include "Net/UnrealNetwork.h"

void AMyDoor::GetLifetimeReplicatedProps(TArray<FLifetimeProperty>& OutLifetimeProps) const
{
    Super::GetLifetimeReplicatedProps(OutLifetimeProps);
    DOREPLIFETIME(AMyDoor, bIsDoorOpen);
}

void AMyDoor::SetDoorOpen_Server(bool bNewOpen)
{
    if (!HasAuthority() || bIsDoorOpen == bNewOpen)
    {
        return;
    }
    bIsDoorOpen = bNewOpen;
    OnRep_DoorOpen(); // C++ does NOT auto-call OnRep_ on the server!
}
```

Implement `OnRep_DoorOpen` to apply the current state idempotently. `SetDoorOpen_Server` is an authority-only helper, not a client RPC. Route requests through the owning controller or pawn and validate range and permissions there. For a dormant door, wake it or flush dormancy before changing replicated state.

## 4. Testing multiplayer (mandatory)

A local host can mask authority and ownership errors. Test with the following configurations.
- **Play Mode:** `Play As Client` (Dedicated Server) **and** `Play As Listen Server`, with `Number of Players >= 2`.
- **Network Emulation** (Editor Preferences → Play → Multiplayer Options): test with realistic latency (80–150 ms) and packet loss (1–5%).
- Test **late-join**, **client disconnect/reconnect**, **simultaneous actions** (two players grabbing the same pickup!), and **non-host client** (listen server host has `HasAuthority() == true` and masks authority bugs!).

## 5. Red flags

- Testing only on Listen Server Host and declaring multiplayer done.
- Reading `GameMode` inside a client widget or Pawn `BeginPlay`.
- Calling `Server` RPC directly on an unowned world pickup/door.
- Using `NetMulticast` to open a permanent door instead of a replicated `bIsOpen` property.
- Forgetting to call `OnRep_` manually on the server in C++.
- Replicating `Tick`-updated floats every frame without throttling or client smoothing.

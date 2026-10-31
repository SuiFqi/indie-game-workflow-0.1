# Godot technical topics

Load only the topic needed by the current Godot task. This index supplements godot-4.md and godot-production.md; it does not replace the project's actual version/edition, architecture or source. Apply the relevant locally bundled method; confirm unknown API details using matching local engine help or a bounded actual check. Do not add native code, shaders, a new language or architectural layers just because an index entry exists.

| Task | Official reference | Concrete scoped check |
| --- | --- | --- |
| GDScript types and asynchronous behavior | GDScript | Parse/load changed scripts with the actual engine; exercise cancellation/reentry when relevant |
| C# and .NET | C# basics | Verify .NET edition and SDK, compile the actual project; a GDScript parse check covers no C# code |
| Signals and scene interfaces | Signals | Exercise the event once, repeated, after reload and after a receiver is freed when applicable |
| Reusable data and instance state | Resources | Change one intended tunable and check whether shared/local state follows the accepted semantics |
| UI focus and input | Navigation | Restore focus/control after popup/pause; use interaction-checks.md |
| Character movement and collision | Physics | Exercise actual contacts, retry and relevant timing under the project's physics settings |
| Camera and animation | SpringArm3D, AnimationTree | Check obstruction, respawn/control restoration or competing playback only when used |
| Shaders and rendering | Shaders | Verify actual renderer/platform, imports and visible result; measure before claiming performance |
| Native integration | GDExtension | Establish a measured need, version/binding compatibility, actual build/load and target packaging |
| Multiplayer | High-level multiplayer | Real peers or declared simulated latency, relevant authority/reconnect; local single-player cannot prove network feel |
| Profiling | Profiler | Record device, configuration and before/after measurement against project budgets, never a universal 2ms limit |

The relevant methods are bundled in the Godot owner and applicable task entries. They are scoped practical methods, not an exhaustive API manual or a claim that all APIs were tested. Preserve UID/import identity and the editable scene contract in godot-4.md. Other engines remain under game-implementation with their actual official docs; this revision does not claim equivalent Unity/Unreal specialization.


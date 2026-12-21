# Copperwild Expanded Kit

Open **Copperwild - Expanded Kit.blend** in Blender 5.2. It contains 15 main characters, five villains, five locations, and four motion clips. All materials and asset thumbnails live in the Blender file.

## Characters

| Founders | Expedition | Artisans |
| --- | --- | --- |
| Nori · mapmaker | Vale · ridge scout | Tavi · sun scholar |
| Brin · builder | Cora · river pilot | Ada · archive diver |
| Iona · herbalist | Soren · bell runner | Rumi · machinewright |
| Kade · lantern keeper | Mira · cave surveyor | Fenn · orchard keeper |
| Pip · moss golem | Jun · pack fox | Luma · weather reader |

The five villains are **Vesper** the prism thief, **Cinder Regent** the ember lord, **Rime Warden** the ice sentinel, **Mire Broker** the marsh trickster, and **Null** the clockwork collector.

## Locations

| Set | Features |
| --- | --- |
| Copperbank Village | Cottages, gardens, a timber bridge, and a turning mill wheel |
| Glassroot Cavern | A crystal pool, lit boardwalk, and a prospector’s dock |
| Cinderwatch Ridge | A lava gorge, stone crossing, checkpoint, and beacon tower |
| Frostbell Station | Snowy peaks, a frozen creek, a chalet, and a moving cable car |
| Sunken Archive | A sandstone causeway, flooded galleries, and a luminous index hall |

## Stage a shot

1. Switch scenes using Blender’s scene selector. Every location includes an **overview**, **story**, and **portrait** camera, as well as **Entry** and **Destination** actor marks. Use **1080 × 1920** with the portrait camera for a vertical shot.
2. Drag a cast collection from the **Current File** Asset Browser into a location. For independent posing, select the instance and choose **Object → Apply → Make Instances Real**. Enable **Parent** and **Keep Hierarchy** in the operator options. You can also append the character’s named collection into another Blender file and place its rig object.
3. In Pose Mode, pose **Root**, **Torso**, **Head**, **Arm.L/R**, and **Leg.L/R**. Hand props have their own meshes and follow their rig.
4. In **Dope Sheet → Action Editor**, select a rig and choose **Copperwild · Idle**, **Walk**, **Run**, or **Jump**. Select the **Copperwild Rig** action slot if needed. Walk and Run cycle in place. Keyframe the rig object’s position for travel. Idle, Walk, and Run repeat with their first and last poses matched. Jump is a single takeoff and landing.
5. Select **CTRL | Mill wheel** or **CTRL | Cable car** in the Outliner. Under **Object Properties → Custom Properties**, keyframe **Rotation** in degrees or **Travel** from 0 to 1.

To reuse a complete lit location in a different Blender project, append the named **Scene**. To bring in the set geometry and controls, append its named **Collection**.

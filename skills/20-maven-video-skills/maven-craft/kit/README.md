# Copperwild

Copperwild is an original Minecraft-inspired voxel story kit for Blender 5.2. The Blender file contains five poseable characters and three lit locations. It uses procedural materials and needs no external textures or add-ons.

## Cast

| Character | Role | Details |
| --- | --- | --- |
| Nori | Mapmaker | Ochre coat, green scarf, satchel and a marked trail map |
| Brin | Builder | Work helmet, goggles, blue overalls and a block hammer |
| Iona | Herbalist | Green jacket, cream apron, flower pin and a potted seedling |
| Kade | Lantern keeper | Violet hood, shoulder cape and an amber lantern |
| Pip | Moss golem | Mossy stone, a head sprout and a glowing heart |

## Locations

| Scene | Location | Set features |
| --- | --- | --- |
| 01 | Copperbank Village | Two cottages, kitchen gardens, a winding river and a timber bridge |
| 02 | Glassroot Cavern | A blue underground pool, luminous crystal clusters and a lantern-lit boardwalk |
| 03 | Cinderwatch Ridge | A lava gorge, stone crossing, terraced cliffs and a copper-topped watchtower |

## Use the kit

1. Open **Copperwild - Voxel Story Kit.blend** and use Blender’s scene selector to switch from **00 Cast** to a location. Each location has an overview camera and a closer story camera. Select a story camera and press **Ctrl+Numpad 0** to make it active.
2. To place a character in a location, drag its collection from an **Asset Browser** set to **Current File** into the scene. To pose that copy independently, select the instance and choose **Object → Apply → Make Instances Real**, with **Parent** and **Keep Hierarchy** enabled in the operator options. You can also append the named collection from the kit into a separate Blender file. Appended characters start at their lineup positions. Select the character’s rig and move it to the desired place.
3. Select the object named **[Character] | Rig** and enter **Pose Mode**. Rotate **Head**, **Torso**, **Arm.L/R** and **Leg.L/R** to pose the rigid blocks. **Root** moves the whole rig. The named hand prop follows its arm and can be hidden as a separate mesh.
4. To reuse a location with its cameras and lighting, append the corresponding **Scene**. Appending or instancing only its named **Collection** brings in the set geometry and materials. Set the output resolution to **1080 × 1920** and reframe the camera for a vertical reel.

The preview sheet shows the full cast and the three overview cameras. The individual renders are in the **previews** folder.

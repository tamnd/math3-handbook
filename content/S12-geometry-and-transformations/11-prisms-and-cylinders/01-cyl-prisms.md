---
title: Prisms and cross-sections
---

A pencil, a bar of chocolate with a triangle at each end, and a room are prisms. In this section you recall the parts of a prism from S7, and you cut prisms with flat planes.

## The base and the height

In S7, Chapter 11, a [[prism]] has two ends that are the same polygon, and a rectangle for each side of an end. In this chapter we call either end the base of the prism. We write $B$ for the area of the base. The height $h$ of the prism is the distance between the two ends.

Look at @fig:cyl-parts. The first prism stands on one end, so its base is at the bottom and at the top. The second prism has the shape of a house and lies on its side. Its base is the end of the house, a pentagon, and not the rectangle on the floor. Its height is the length of the house.

::: figure fig:cyl-parts {fig=s12-cyl-parts width=0.8}
(a) An upright prism with a triangle at each end. The top end is a base $B$, and $h$ is the height. (b) A prism with the shape of a house that lies on its side. Its base $B$ is the pentagon at the front, and its height $h$ is its length.
:::

To find the base of a prism, look for two faces that are the same polygon and lie opposite each other. If the prism has more than one such pair, as a box has, you can choose any pair. A box has three pairs of equal rectangles, so each face of a box can be its base.

The side faces of the prisms in S7 are rectangles. These prisms are upright: the side edges are at a right angle to the ends. Later in this chapter we also push the top end of a prism sideways. Then the side faces become parallelograms, and the prism leans. We call such a prism a slanted prism. Its height is still the distance between the planes of its two ends, measured at a right angle to them.

## Cutting a solid

Cut a loaf of bread, a cucumber or a bar of chocolate with a knife. The flat face that you see is the shape of the cut.

::: definition def:cyl-cross-section (Cross-section)
A **cross-section** of a solid is the flat shape where a plane cuts the solid.
:::

A solid has many cross-sections, one for each plane that cuts it. For a prism the most useful planes are parallel to the base. @fig:cyl-cross-section shows a prism with a regular pentagon at each end, and a cylinder. A plane parallel to the base cuts each solid in a shape that is a copy of the base.

::: figure fig:cyl-cross-section {fig=s12-cyl-cross-section width=0.8}
Solids cut by a plane parallel to the base (dashed). (a) The cross-section of a prism with a pentagon at each end is a pentagon equal to the ends. (b) The cross-section of a cylinder is a circle equal to the ends.
:::

::: proposition prop:cyl-same-section (Cross-sections of a prism)
Every cross-section of a prism by a plane parallel to its base has the same shape and size as the base. So every such cross-section has the area $B$. This is true for upright prisms and for slanted prisms.
:::

::: proof
The top end of the prism is the base moved by one [[translation|slide]]. Each side edge joins a corner $P$ of the base to the corner $P'$ of the top, and all the side edges are parallel and have the same length. A plane parallel to the base, at the height $t$ above it, meets each side edge at the same fraction $\frac{t}{h}$ of its length. So each corner of the cross-section is a corner of the base, moved by the same slide: the fraction $\frac{t}{h}$ of the slide from the base to the top. The sides of the cross-section lie on the side faces, and each one joins two moved corners. So the cross-section is the base moved by one slide. A slide keeps all lengths and all angles, as the slides of the plane do in @sec:mov-slides. So the cross-section is a copy of the base, and its area is $B$.
:::

The proof works because the side edges are parallel. A solid with edges that come together, such as a pyramid, has cross-sections that get smaller toward the top. A pyramid is not a prism.

::: example ex:cyl-which-prisms (Prism or not?)
- A new pencil with six flat sides is a prism. Its base is a hexagon.
- A brick is a prism. Each of its faces can be the base.
- A can of soup is not a prism, because its ends are circles and its side is curved. It is a cylinder.
- A square pyramid is not a prism. A cut parallel to its base is a square, but the square gets smaller as the cut goes up.
:::

::: pitfall pit:cyl-floor-base (The face on the floor)
Tom says that the base of the house in @fig:cyl-parts (b) is the rectangle on the floor. But the cuts parallel to the floor are rectangles of different widths, as the roof gets narrow. The base must be a face whose copies fill the solid: here the pentagon at the front.
:::

Other cuts of a prism can have other shapes. Cut a cube through three of its corners, and the cross-section is a triangle. Cut it through the middle with a slanted knife, and the cross-section can be a hexagon. In this chapter we use only the cuts parallel to the base.

::: check chk:cyl-prisms
1. A bar of chocolate has a triangle at each end and is 20 cm long. What is its base, and what is its height?
2. A box is 5 cm by 4 cm by 3 cm. Name the three pairs of faces that can be its base, and give the height for each one.
3. A cube with edges of 4 cm is cut by a plane parallel to its bottom face, 1 cm above it. What is the shape of the cross-section, and what is its area?
:::

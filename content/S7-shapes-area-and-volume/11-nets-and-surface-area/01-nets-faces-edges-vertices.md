---
title: Faces, edges and vertices
---

A box, a die and a tent have flat faces. In this section you learn names for the lines and the corners of these solids, and you count them.

## The parts of a solid

Look at the cube in @fig:nets-parts. Each face is a square. Two faces meet along a line. This line is an **edge** of the solid. Three edges meet at a corner of the cube. A corner of a solid is a **vertex**. When there is more than one, we say vertices.

::: figure fig:nets-parts {fig=s7-nets-parts width=0.45}
A cube with one face shaded, one edge drawn thick and one vertex marked with a dot. The dashed lines are the edges at the back, which you cannot see.
:::

In a drawing of a solid, we cannot see the back of it. We draw the edges at the back with dashed lines, so that we can count them.

::: example ex:nets-count-cube (Count the parts of a cube)
A cube has 6 faces: top, bottom, front, back, left and right. It has 4 vertices at the top and 4 at the bottom, so it has 8 vertices. It has 4 edges round the top, 4 round the bottom and 4 that go up the sides, so it has 12 edges.
:::

A box has the same parts as a cube. Its faces are rectangles, and they need not all be squares. A box also has 6 faces, 8 vertices and 12 edges.

::: pitfall pit:nets-count-twice (Do not count an edge twice)
Ben counts the edges of the cube face by face. Each face has 4 edges, and $6 \times 4 = 24$. But each edge is on two faces, so he counts each edge two times. The right number is $24 \div 2 = 12$. To count the edges, go round the top, then round the bottom, then up the sides.
:::

## Prisms and pyramids

@fig:nets-solids shows more solids with flat faces. Look at the first two. Each one has two faces that are the same polygon, one at each end. The other faces are rectangles that join the two ends. A solid like this is a **prism**. A box is a prism with rectangles at its ends. A tent and a bar of chocolate with a triangle at each end are triangular prisms.

Now look at the last two. Each one has one face at the bottom, and all its other faces are triangles that meet at one vertex at the top. A solid like this is a **pyramid**. The pyramids in Egypt have a square at the bottom, so each of them is a square pyramid.

::: figure fig:nets-solids {fig=s7-nets-solids width=1}
Four solids with flat faces. (a) A triangular prism. (b) A hexagonal prism, with a hexagon at each end. (c) A square pyramid. (d) A triangular pyramid.
:::

We name a prism or a pyramid by the shape of its end, or of its bottom: a triangular prism, a hexagonal prism, a square pyramid. A cylinder is not a prism and a cone is not a pyramid, because they have a curved surface.

## A table of counts

Count the faces, vertices and edges of the solids in @fig:nets-solids. Use the dashed edges too. The table gives the counts.

| Solid | Faces | Vertices | Edges |
| --- | --- | --- | --- |
| cube | 6 | 8 | 12 |
| triangular prism | 5 | 6 | 9 |
| hexagonal prism | 8 | 12 | 18 |
| square pyramid | 5 | 5 | 8 |
| triangular pyramid | 4 | 4 | 6 |

For a prism there is a quick way to count. Let the end of the prism be a polygon with $n$ sides.

::: proposition prop:nets-prism (The parts of a prism)
A prism whose ends have $n$ sides has $n + 2$ faces, $2 \times n$ vertices and $3 \times n$ edges.
:::

::: proof (Why it works)
There is one rectangle for each side of the end, so there are $n$ rectangles. With the two ends, there are $n + 2$ faces. Each end has $n$ vertices, and the prism has no other vertices, so it has $2 \times n$ of them. Each end has $n$ edges. There is also one edge from each vertex of the front end to the vertex behind it, so $n$ more. That makes $n + n + n = 3 \times n$ edges.
:::

For the hexagonal prism, $n = 6$. It has $6 + 2 = 8$ faces, 12 vertices and 18 edges, as in the table. In the same way, a pyramid with $n$ sides at the bottom has $n + 1$ faces, $n + 1$ vertices and $2 \times n$ edges. The proof is in the exercises.

## A pattern to look for

Take the number of faces in a row of the table. Add the number of vertices, and take away the number of edges. For the cube, $6 + 8 - 12 = 2$. For the square pyramid, $5 + 5 - 8 = 2$. Try the other rows. You get 2 every time.

This is true for every solid with flat faces and no holes. The mathematician Leonhard Euler wrote about it in 1750, and it is called Euler's formula [@richeson2008]. We do not prove it in this book, but you can use it to check a count. If you count the parts of a solid and the answer is not 2, count again.

::: check chk:nets-parts
1. How many faces, vertices and edges does a triangular prism have? Check your answer with Euler's formula.
2. A prism has ends with 5 sides. How many faces, vertices and edges does it have?
3. A pyramid has a bottom with 8 sides. How many faces does it have?
4. Kim says that a box has 6 faces, 8 vertices and 14 edges. Use Euler's formula to show that she is wrong.
:::

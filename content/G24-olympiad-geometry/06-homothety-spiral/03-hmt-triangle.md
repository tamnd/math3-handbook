---
title: Homotheties in a triangle
---

We use the names of Chapter 5. $O$, $G$, $H$ and $R$ are the circumcentre, the centroid, the orthocentre and the circumradius, and $\Gamma$ is the circumcircle. $M_a$, $M_b$, $M_c$ are the midpoints of the sides, and $N$ is the centre of the nine-point circle (@thm:tcc-nine-point).

## The circumcircle and the nine-point circle

::: proposition prop:hmt-euler-nine (The two homotheties of the nine-point circle) {lean="none: G24 writes no Lean; the proof is a computation with position vectors"}
(a) The homothety with the centre $G$ and the factor $-\tfrac12$ takes $A$, $B$, $C$ to $M_a$, $M_b$, $M_c$, takes $H$ to $O$ and $O$ to $N$, and takes $\Gamma$ to the nine-point circle.

(b) The homothety with the centre $H$ and the factor $\tfrac12$ takes $O$ to $N$ and $\Gamma$ to the nine-point circle.
:::

::: proof
Take $O$ as the origin. By @prop:tcc-ah-om, $H = A + B + C = 3G$, and $N = \tfrac12 H$.

(a) The image of $X$ is $G - \tfrac12 (X - G) = \tfrac12 (3G - X)$. For $X = A$ this is $\tfrac12 (B + C) = M_a$, and in the same way for $B$ and $C$. For $X = H = 3G$ it is $O$, and for $X = O$ it is $\tfrac32 G = N$. By @prop:hmt-image (c), the image of $\Gamma$ is the circle with the centre $N$ and the radius $\tfrac12 R$, which is the nine-point circle.

(b) The image of $X$ is $\tfrac12 (H + X)$, so $O$ goes to $N$, and @prop:hmt-image (c) gives the circle with the centre $N$ and the radius $\tfrac12 R$.
:::

Part (a) gives the Euler line of S16 (@thm:ctr-euler-line) once more: the image of $H$ is $O$, so $O - G = -\tfrac12 (H - G)$, and $G$ divides $HO$ in the ratio $2 : 1$. The radii $R$ and $\tfrac12 R$ differ, so by @prop:hmt-two-circles, $G$ and $H$ are the inner and the outer centre of similitude of the two circles.

@fig:hmt-euler shows a triangle with all its angles acute.

::: figure fig:hmt-euler {fig=g24-hmt-euler width=0.55}
The circumcircle $\Gamma$ and the nine-point circle. The homothety with the centre $G$ and the factor $-\tfrac12$ takes $ABC$ to the medial triangle $M_a M_b M_c$ and $H$ to $O$. The points $O$, $G$, $N$, $H$ lie on the Euler line.
:::

## The incircle and an excircle

Let the incircle, with the centre $I$ and the radius $r$, touch $BC$ at $D$, and let $D^*$ be the other end of the diameter of the incircle through $D$. Let the excircle opposite $A$ touch $BC$ at $D'$ (@def:tcc-excircle).

::: proposition prop:hmt-diameter (The diameter of the incircle) {lean="none: G24 writes no Lean; the proof is one homothety and one area formula"}
(a) The homothety with the centre $A$ and the factor $s/(s - a)$ takes the incircle to the excircle opposite $A$ and $D^*$ to $D'$. So $A$, $D^*$, $D'$ lie on one line, and $D^*$ lies between $A$ and $D'$.

(b) $M_a - I = \tfrac12 (D' - D^*)$. So the line $IM_a$ is parallel to $AD'$, or equal to it when $b = c$.
:::

::: proof
(a) Let $h$ be the homothety and $k = s/(s - a) > 1$. By @prop:tcc-exradius (a) and (c), $I - A = (I_a - A)/k$ and $r = r_a / k$, so $h(I) = I_a$, and $h$ takes the incircle to the excircle (@prop:hmt-image (c)). Let $g(X)$ be the signed distance from $X$ to $BC$, positive on the side of $A$. Then $g(A)$ is the altitude $2K/a = 2rs/a$, with $K = rs$ from @prop:tcc-exradius (c). As $ID \perp BC$, $g(D^*) = 2r$. So
$$ g(h(D^*)) = (1 - k)\,g(A) + k \cdot 2r = \frac{-a \cdot 2rs/a + s \cdot 2r}{s - a} = 0 . $$
So $h(D^*)$ is a point of $BC$ on the excircle, and $BC$ touches the excircle only at $D'$. Thus $D' = A + k(D^* - A)$ with $k > 1$.

(b) By @prop:tcc-touch-points, $M_a = \tfrac12 (D + D')$, and $I = \tfrac12 (D + D^*)$. Subtract. As $I$ is not on $BC$, $I \ne M_a$, and the lines are equal exactly when $M_a = D'$, that is, when $b = c$ (@prop:tcc-touch-points).
:::

## The Nagel line

The Nagel point is the common point of the lines $AD'$, $BE'$, $CF'$ (@def:tcc-nagel). We call it $N_a$ here.

::: theorem thm:hmt-nagel-line (The Nagel line) {lean="none: G24 writes no Lean; the proof uses the homothety at G"}
The homothety with the centre $G$ and the factor $-\tfrac12$ takes the Nagel point $N_a$ to $I$. So $N_a - G = -2(I - G)$. If the triangle is not equilateral, then $I$, $G$, $N_a$ are three different points of one line. If it is equilateral, they are one point.
:::

::: proof
Let $h$ be the homothety. It takes $A$ to $M_a$ (@prop:hmt-euler-nine (a)), so it takes the line $AD'$ to the line through $M_a$ parallel to $AD'$ or equal to it (@prop:hmt-image (b)). By @prop:hmt-diameter (b), this line passes through $I$. The same holds at $B$ and $C$. The three lines $AD'$, $BE'$, $CF'$ are different, since $D'$ is an inner point of $BC$, and they meet only at $N_a$. So their images are three different lines through $I$, and they meet only at $h(N_a)$. Thus $h(N_a) = I$, that is, $I - G = -\tfrac12 (N_a - G)$.

If $I = G$, the bisector from $A$ is the median, so it meets $BC$ at $M_a$, and the angle bisector theorem (@thm:smr-angle-bisector) gives $c/b = 1$. In the same way $a = c$, so the triangle is equilateral. In an equilateral triangle each bisector is a median, so $I = G$. If $I \ne G$, the formula gives three different points of the line $IG$; if $I = G$, then $N_a = G$ too.
:::

The line of $I$, $G$ and $N_a$ is the *Nagel line*. On it, $G$ divides $IN_a$ in the ratio $1 : 2$, as $G$ divides $OH$ on the Euler line. @fig:hmt-nagel shows both steps.

::: figure fig:hmt-nagel {fig=g24-hmt-nagel width=0.95}
(a) The incircle, its diameter $DD^*$, and the excircle opposite $A$. The line $AD^*$ passes through $D'$, and the dashed line $IM_a$ is parallel to it. (b) The lines $AD'$, $BE'$, $CF'$ meet at the Nagel point $N_a$. The points $I$, $G$, $N_a$ lie on one line, with $\lvert GN_a \rvert = 2 \lvert GI \rvert$.
:::

::: check chk:hmt-triangle
1. Let $A = (0, 0)$, $B = (6, 0)$ and $C = (0, 8)$. Find $O$, $G$ and $H$, and check that the homothety with the centre $G$ and the factor $-\tfrac12$ takes $O$ to the midpoint of $OH$.
2. For the triangle with $a = 14$, $b = 15$, $c = 13$, find the factor of the homothety at $A$ in @prop:hmt-diameter, and check it with $r = 4$ and $r_a = 12$.
3. Why is $D^*$ never on the line $BC$?
:::

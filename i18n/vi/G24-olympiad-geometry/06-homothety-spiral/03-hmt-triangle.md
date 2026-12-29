---
title: "Các phép vị tự trong một tam giác"
source: content/G24-olympiad-geometry/06-homothety-spiral/03-hmt-triangle.md
source_hash: "c9b2c9bf"
translator: agent
reviewed_by: ""
---

Ta dùng các tên gọi của Chương 5. $O$, $G$, $H$ và $R$ lần lượt là tâm đường tròn ngoại tiếp, trọng tâm, trực tâm và bán kính đường tròn ngoại tiếp, còn $\Gamma$ là đường tròn ngoại tiếp. $M_a$, $M_b$, $M_c$ là trung điểm của các cạnh, và $N$ là tâm của đường tròn chín điểm (@thm:tcc-nine-point).

## Đường tròn ngoại tiếp và đường tròn chín điểm

::: proposition prop:hmt-euler-nine (Hai phép vị tự của đường tròn chín điểm) {lean="none: G24 không viết Lean; chứng minh là một phép tính với vectơ vị trí"}
(a) Phép vị tự có tâm $G$ và tỉ số $-\tfrac12$ biến $A$, $B$, $C$ lần lượt thành $M_a$, $M_b$, $M_c$. Nó biến $H$ thành $O$, biến $O$ thành $N$, và biến $\Gamma$ thành đường tròn chín điểm.

(b) Phép vị tự có tâm $H$ và tỉ số $\tfrac12$ biến $O$ thành $N$ và biến $\Gamma$ thành đường tròn chín điểm.
:::

::: proof
Lấy $O$ làm gốc tọa độ. Theo @prop:tcc-ah-om, $H = A + B + C = 3G$, và $N = \tfrac12 H$.

(a) Ảnh của $X$ là $G - \tfrac12 (X - G) = \tfrac12 (3G - X)$. Với $X = A$, ảnh này là $\tfrac12 (B + C) = M_a$, và tương tự với $B$ và $C$. Với $X = H = 3G$, ảnh là $O$, và với $X = O$, ảnh là $\tfrac32 G = N$. Theo @prop:hmt-image (c), ảnh của $\Gamma$ là đường tròn có tâm $N$ và bán kính $\tfrac12 R$, đó chính là đường tròn chín điểm.

(b) Ảnh của $X$ là $\tfrac12 (H + X)$, nên $O$ biến thành $N$, và @prop:hmt-image (c) cho đường tròn có tâm $N$ và bán kính $\tfrac12 R$.
:::

Hai bán kính $R$ và $\tfrac12 R$ khác nhau, nên theo @prop:hmt-two-circles, $G$ là tâm vị tự trong và $H$ là tâm vị tự ngoài của hai đường tròn.

## Đường tròn nội tiếp và một đường tròn bàng tiếp

Đường tròn nội tiếp có tâm $I$ và bán kính $r$. Gọi $D$ là tiếp điểm của nó với $BC$, và gọi $D^*$ là đầu kia của đường kính đi qua $D$ của đường tròn này. Gọi $D'$ là tiếp điểm của đường tròn bàng tiếp góc $A$ với $BC$ (@def:tcc-excircle). Trong mục này, $I$ là tâm đường tròn nội tiếp, không phải là một tâm vị tự trong. Như trong Chương 5, $s$ là nửa chu vi, $K$ là diện tích, còn $I_a$ và $r_a$ là tâm và bán kính của đường tròn bàng tiếp góc $A$.

::: proposition prop:hmt-diameter (Đường kính của đường tròn nội tiếp) {lean="none: G24 không viết Lean; chứng minh dùng một phép vị tự và một công thức diện tích"}
(a) Phép vị tự có tâm $A$ và tỉ số $s/(s - a)$ biến đường tròn nội tiếp thành đường tròn bàng tiếp góc $A$ và biến $D^*$ thành $D'$. Vậy $A$, $D^*$, $D'$ cùng nằm trên một đường thẳng, và $D^*$ nằm giữa $A$ và $D'$.

(b) $M_a - I = \tfrac12 (D' - D^*)$. Vậy đường thẳng $IM_a$ song song với $AD'$, hoặc trùng với $AD'$ khi $b = c$.
:::

::: proof
(a) Gọi $h$ là phép vị tự này và đặt $k = s/(s - a) > 1$. Theo @prop:tcc-exradius (a) và (c), $I - A = (I_a - A)/k$ và $r = r_a / k$. Vì vậy $h(I) = I_a$, và $h$ biến đường tròn nội tiếp thành đường tròn bàng tiếp (@prop:hmt-image (c)). Gọi $g(X)$ là khoảng cách đại số từ $X$ đến $BC$, dương ở phía chứa $A$. Khi đó $g(A)$ là chiều cao $2K/a = 2rs/a$, với $K = rs$ theo @prop:tcc-exradius (c). Vì $ID \perp BC$ nên $g(D^*) = 2r$. Do đó
$$ g(h(D^*)) = (1 - k)\,g(A) + k \cdot 2r = \frac{-a \cdot 2rs/a + s \cdot 2r}{s - a} = 0 . $$
Vậy $h(D^*)$ là một điểm của $BC$ nằm trên đường tròn bàng tiếp, mà $BC$ chỉ có một điểm chung với đường tròn bàng tiếp là $D'$. Do đó $D' = A + k(D^* - A)$ với $k > 1$.

(b) Theo @prop:tcc-touch-points, $M_a = \tfrac12 (D + D')$, và ta cũng có $I = \tfrac12 (D + D^*)$. Trừ hai đẳng thức cho nhau, ta được công thức cần chứng minh. Vì $I$ không nằm trên $BC$ nên $I \ne M_a$, và hai đường thẳng trùng nhau khi và chỉ khi $M_a = D'$, tức là khi $b = c$ (@prop:tcc-touch-points).
:::

## Đường thẳng Nagel

Điểm Nagel là điểm chung của các đường thẳng $AD'$, $BE'$, $CF'$ (@def:tcc-nagel). Ở đây ta gọi nó là $N_a$.

::: theorem thm:hmt-nagel-line (Đường thẳng Nagel) {lean="none: G24 không viết Lean; chứng minh dùng phép vị tự có tâm G"}
Phép vị tự có tâm $G$ và tỉ số $-\tfrac12$ biến điểm Nagel $N_a$ thành $I$. Vậy $N_a - G = -2(I - G)$. Nếu tam giác không đều thì $I$, $G$, $N_a$ là ba điểm khác nhau của một đường thẳng. Nếu tam giác đều thì ba điểm này trùng nhau.
:::

::: proof
Gọi $h$ là phép vị tự này. Nó biến $A$ thành $M_a$ (@prop:hmt-euler-nine (a)), nên nó biến đường thẳng $AD'$ thành đường thẳng đi qua $M_a$ và song song hoặc trùng với $AD'$ (@prop:hmt-image (b)). Theo @prop:hmt-diameter (b), đường thẳng này đi qua $I$. Tại $B$ và $C$ cũng vậy. Ba đường thẳng $AD'$, $BE'$, $CF'$ đôi một khác nhau. Thật vậy, $D'$ là một điểm nằm bên trong cạnh $BC$, nên đường thẳng $AD'$ không chứa $B$ và cũng không chứa $C$; với hai đường thẳng kia cũng vậy. Ba đường thẳng này chỉ cắt nhau tại $N_a$. Do đó ảnh của chúng là ba đường thẳng khác nhau đi qua $I$, và ba ảnh này chỉ cắt nhau tại $h(N_a)$. Vậy $h(N_a) = I$, tức là $I - G = -\tfrac12 (N_a - G)$.

Nếu $I = G$ thì đường phân giác kẻ từ $A$ là đường trung tuyến, nên nó cắt $BC$ tại $M_a$, và định lý đường phân giác (@thm:smr-angle-bisector) cho $c/b = 1$. Theo cùng cách đó, $a = c$, nên tam giác đều. Trong một tam giác đều, mỗi đường phân giác là một đường trung tuyến, nên $I = G$. Nếu $I \ne G$ thì công thức cho ba điểm khác nhau của đường thẳng $IG$; nếu $I = G$ thì $N_a = G$.
:::

Đường thẳng chứa $I$, $G$ và $N_a$ được gọi là *đường thẳng Nagel*. @fig:hmt-nagel minh họa cả hai bước.

::: figure fig:hmt-nagel {fig=g24-hmt-nagel width=0.95}
(a) Đường tròn nội tiếp, đường kính $DD^*$ của nó, và đường tròn bàng tiếp góc $A$. Đường thẳng $AD^*$ đi qua $D'$, và đường thẳng $IM_a$, vẽ nét đứt, song song với $AD^*$. (b) Các đường thẳng $AD'$, $BE'$, $CF'$ cắt nhau tại điểm Nagel $N_a$. Các điểm $I$, $G$, $N_a$ cùng nằm trên một đường thẳng, với $\lvert GN_a \rvert = 2 \lvert GI \rvert$.
:::

::: check chk:hmt-triangle
1. Cho $A = (0, 0)$, $B = (6, 0)$ và $C = (0, 8)$. Tìm $O$, $G$ và $H$, và kiểm tra rằng phép vị tự có tâm $G$ và tỉ số $-\tfrac12$ biến $O$ thành trung điểm của $OH$.
2. Với tam giác có $a = 14$, $b = 15$, $c = 13$, tìm tỉ số của phép vị tự có tâm $A$ trong @prop:hmt-diameter, và kiểm tra tỉ số này với $r = 4$ và $r_a = 12$.
3. Vì sao $D^*$ không bao giờ nằm trên đường thẳng $BC$?
:::

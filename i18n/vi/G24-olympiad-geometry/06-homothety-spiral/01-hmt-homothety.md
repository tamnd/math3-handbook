---
title: "Phép vị tự"
source: content/G24-olympiad-geometry/06-homothety-spiral/01-hmt-homothety.md
source_hash: "51ea4cef"
translator: agent
reviewed_by: ""
---

S12 phóng to một hình từ một tâm $O$ với một hệ số phóng dương $k$ (@def:simf-enlargement). Theo @prop:simf-any-centre, ảnh của $X$ là $O + k(X - O)$, trong đó các điểm được xem là các vectơ vị trí (@def:coord-position-vector). Công thức này cũng có nghĩa khi $k$ âm. Khi đó $X$ chuyển sang tia đối của tia $OX$.

## Định nghĩa

::: definition def:hmt-homothety (Phép vị tự) {lean="none: G24 không viết Lean; Mathlib có AffineMap.homothety trong Mathlib/LinearAlgebra/AffineSpace/AffineMap.lean"}
Cho $O$ là một điểm và $k \ne 0$ là một số thực. *Phép vị tự* có tâm $O$ và tỉ số $k$ biến mỗi điểm $X$ thành điểm
$$ X' = O + k(X - O) . $$
:::

G2 cũng gọi phép biến hình này là phép vị tự (@def:ipl-dilation). Với $k > 0$, nó là phép vị tự của S12; với $k = 1$, nó là phép đồng nhất; và với $k = -1$, nó là phép quay nửa vòng $X \mapsto 2O - X$. Phép vị tự giữ nguyên tâm. Nếu $k \ne 1$ thì nó không giữ nguyên điểm nào khác, vì $X' = X$ có nghĩa là $(k - 1)(X - O) = 0$. Phép vị tự có tâm $O$ và tỉ số $1/k$ biến $X'$ trở lại thành $X$. Ta loại tỉ số $0$, vì khi đó mọi điểm đều biến thành $O$. @fig:hmt-homothety (a) cho thấy ảnh của một tam giác với $k = 2$ và $k = -\tfrac12$.

::: figure fig:hmt-homothety {fig=g24-hmt-homothety width=0.95}
(a) Các ảnh $A'B'C'$ và $A''B''C''$ của tam giác $ABC$ qua hai phép vị tự có tâm $O$ và tỉ số lần lượt là $2$ và $-\tfrac12$. (b) Hai tam giác có các cạnh song song. Các đường thẳng $AA'$, $BB'$, $CC'$ cắt nhau tại tâm $O$ của phép vị tự biến tam giác này thành tam giác kia.
:::

## Ảnh của đường thẳng và đường tròn

::: proposition prop:hmt-image (Ảnh qua một phép vị tự) {lean="none: G24 không viết Lean; mỗi phần là một phép tính với vectơ"}
Cho $h$ là phép vị tự có tâm $O$ và tỉ số $k$, và gọi $X'$ là ảnh của $X$.

(a) $Y' - X' = k(Y - X)$ với mọi điểm $X$ và $Y$, nên $\lvert X'Y' \rvert = \lvert k \rvert \, \lvert XY \rvert$.

(b) Ảnh của một đường thẳng $\ell$ là một đường thẳng song song hoặc trùng với $\ell$. Nếu $O$ nằm trên $\ell$ thì ảnh là chính $\ell$, và $\overline{OX'} = k\,\overline{OX}$ với mỗi điểm $X$ của $\ell$. Nếu $k \ne 1$ và $O$ không nằm trên $\ell$ thì ảnh khác $\ell$.

(c) Ảnh của đường tròn có tâm $P$ và bán kính $\rho$ là đường tròn có tâm $P'$ và bán kính $\lvert k \rvert \rho$.

(d) Nếu $X$, $Y$, $Z$ không thẳng hàng thì $X'$, $Y'$, $Z'$ không thẳng hàng và chạy cùng chiều với $X$, $Y$, $Z$. Ngoài ra $\measuredangle X'Y'Z' \equiv \measuredangle XYZ$ và $\angle X'Y'Z' = \angle XYZ$.
:::

::: proof
(a) Trừ hai công thức cho nhau.

(b) Giả sử $\ell$ là đường thẳng gồm các điểm $Q + sw$, với $w$ là một vectơ đơn vị (@lem:dan-direction (a)). Như trong chứng minh của @lem:cev-area-ratio, $s$ là một cái thước trên $\ell$, và $Y - X = \overline{XY}\,w$. Theo (a), ảnh của $Q + sw$ là $Q' + ksw$, nên ảnh của $\ell$ là đường thẳng đi qua $Q'$ theo phương $w$. Nếu $O$ nằm trên $\ell$, ta lấy $Q = O = Q'$; khi đó $X' - O = k\,\overline{OX}\,w$. Nếu $k \ne 1$ và ảnh là $\ell$ thì $Q' - Q = (k - 1)(Q - O)$ là một bội của $w$, và $O = Q - (Q' - Q)/(k - 1)$ nằm trên $\ell$.

(c) Theo (a), $\lvert P'X' \rvert = \lvert k \rvert \rho$ khi và chỉ khi $\lvert PX \rvert = \rho$, và mọi điểm đều là ảnh của một điểm.

(d) Gọi $[U, V] = U_x V_y - U_y V_x$ là biểu thức ngoặc trong chứng minh của @lem:dan-orientation. Theo (a), $[Y' - X', Z' - X'] = k^2 [Y - X, Z - X]$, và $k^2 > 0$. Theo (b), các đường thẳng $Y'X'$ và $Y'Z'$ lần lượt song song hoặc trùng với $YX$ và $YZ$, nên chúng có cùng góc nghiêng (@prop:dan-laws (iii)). Các cạnh tỉ lệ theo (a), nên @thm:smr-sss cho hai góc bằng nhau.
:::

## Hai phép vị tự liên tiếp

Phép tịnh tiến theo vectơ $v$ biến mỗi điểm $X$ thành $X + v$. Nó cũng giữ nguyên phương của mọi đường thẳng.

::: proposition prop:hmt-composition (Hai phép vị tự liên tiếp) {lean="none: G24 không viết Lean; chứng minh là một phép tính"}
Cho $h_1$ và $h_2$ là hai phép vị tự có tâm lần lượt là $O_1$, $O_2$ và tỉ số lần lượt là $k_1$, $k_2$, và đặt $f(X) = h_2(h_1(X))$.

(a) Nếu $k_1 k_2 \ne 1$ thì $f$ là phép vị tự có tỉ số $k_1 k_2$ và tâm
$$ O = \frac{k_2 (1 - k_1)\,O_1 + (1 - k_2)\,O_2}{1 - k_1 k_2} . $$ {#eq:hmt-centre}
Tâm này nằm trên đường thẳng $O_1 O_2$ nếu $O_1 \ne O_2$, và $O = O_1$ nếu $O_1 = O_2$.

(b) Nếu $k_1 k_2 = 1$ thì $f$ là phép tịnh tiến theo vectơ $(1 - k_2)(O_2 - O_1)$. Nó là phép đồng nhất khi và chỉ khi $k_1 = 1$ hoặc $O_1 = O_2$.
:::

::: proof
Khai triển, ta có $f(X) = O_2 + k_2\big(O_1 + k_1(X - O_1) - O_2\big) = k_1 k_2 X + k_2(1 - k_1)\,O_1 + (1 - k_2)\,O_2$.

(a) Hai hệ số của $O_1$ và $O_2$ trên tử của @eq:hmt-centre có tổng bằng $1 - k_1 k_2$, nên $f(X) = O + k_1 k_2 (X - O)$. Ngoài ra $O - O_1 = (1 - k_2)(O_2 - O_1)/(1 - k_1 k_2)$, và theo @lem:dan-direction (a), $O$ nằm trên đường thẳng $O_1 O_2$.

(b) Bây giờ $k_2(1 - k_1) = k_2 - 1$, nên $f(X) = X + (1 - k_2)(O_2 - O_1)$, và $k_2 = 1$ khi và chỉ khi $k_1 = 1$.
:::

@exr:hmt-monge-again dùng (a) cho ba đường tròn.

## Hai tam giác có các cạnh song song

Một phép vị tự hoặc một phép tịnh tiến biến một tam giác thành một tam giác có các đường thẳng chứa cạnh song song hoặc trùng với các đường thẳng chứa cạnh của tam giác ban đầu.

::: theorem thm:hmt-parallel-triangles (Hai tam giác có các cạnh song song) {lean="none: G24 không viết Lean; chứng minh là đại số tuyến tính trong mặt phẳng"}
Cho $ABC$ và $A'B'C'$ là hai tam giác có các đường thẳng chứa cạnh $A'B'$, $B'C'$, $C'A'$ lần lượt song song hoặc trùng với các đường thẳng chứa cạnh $AB$, $BC$, $CA$. Khi đó có một số $k \ne 0$ sao cho
$$ B' - A' = k(B - A), \qquad C' - B' = k(C - B), \qquad A' - C' = k(A - C) , $$
và có đúng một phép vị tự hoặc phép tịnh tiến $f$ biến $A$, $B$, $C$ lần lượt thành $A'$, $B'$, $C'$.

(a) Nếu $k = 1$ thì $f$ là phép tịnh tiến theo vectơ $A' - A$.

(b) Nếu $k \ne 1$ thì $f$ là phép vị tự có tỉ số $k$ và tâm $O = (A' - kA)/(1 - k)$. Nếu $A \ne A'$ thì đường thẳng $AA'$ đi qua $O$; nếu $A = A'$ thì $A = O$. Với $B$ và $C$ cũng vậy.
:::

::: proof
Hai đường thẳng song song hoặc trùng nhau có cùng góc nghiêng (@prop:dan-laws (iii)), nên theo @lem:dan-direction (a), $B' - A' = \lambda (B - A)$, $C' - B' = \mu (C - B)$ và $A' - C' = \nu (A - C)$, với $\lambda$, $\mu$, $\nu$ khác $0$. Cộng ba đẳng thức và đặt $u = B - A$, $v = C - A$, ta có
$$ 0 = \lambda u + \mu (v - u) - \nu v = (\lambda - \mu)\,u + (\mu - \nu)\,v . $$
Vì $ABC$ là một tam giác nên $u$ và $v$ không song song. Vậy $\lambda = \mu = \nu = k$.

Đặt $f(X) = A' + k(X - A)$. Khi đó $f(A) = A'$, $f(B) = B'$ và $f(C) = A' - (A' - C') = C'$. Với $k = 1$, đây là (a). Với $k \ne 1$, $(1 - k)O + kX = f(X)$, nên $f$ là phép vị tự trong (b), và $X' - O = k(X - O)$ cho thấy $O$ nằm trên đường thẳng $XX'$. Mỗi phép vị tự hoặc phép tịnh tiến đều có dạng $X \mapsto kX + c$; ảnh của $A$ và $B$ xác định $k$, rồi xác định $c = A' - kA$. Vậy $f$ là duy nhất.
:::

::: check chk:hmt-homothety
1. Phép vị tự có tâm $(1, 0)$ và tỉ số $-2$ biến $(2, 3)$ thành điểm nào?
2. Thực hiện phép quay nửa vòng quanh $O_1$ trước, rồi đến phép vị tự có tâm $O_2$ và tỉ số $2$. Tìm phép biến hình thu được.
3. Cho $A'B'C'$ là tam giác trung bình của $ABC$ (@def:tcc-medial), với $A'$ là trung điểm của $BC$. Tìm $k$ và tâm trong @thm:hmt-parallel-triangles.
:::

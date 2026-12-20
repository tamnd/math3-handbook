---
title: Lời giải
source: content/A6-modules/13-central-simple-algebras/solutions.md
source_hash: "605daaca"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:csa-quaternions
1. $(i + j)^2 = i^2 + ij + ji + j^2 = 2 + 3 = 5$, vì $ji = -ij$. Theo @eq:csa-norm, $N(1 + i + j) = 1 - 2 - 3 = -4$.
2. $N(2 + ij) = 4 + 1 = 5$, nên $(2 + ij)^{-1} = \frac{1}{5}(2 - ij)$.
3. Không. Chuẩn là $x_0^2 + x_1^2 - x_2^2 - x_3^2$, và $N(1 + j) = 0$. Vậy $(-1, 1)_{\mathbb{Q}} \cong M_2(\mathbb{Q})$ theo @prop:csa-quaternion-simple.
:::

::: answer chk:csa-central-simple
1. Không. Tâm của nó là $k$, nhưng các ma trận tam giác trên chặt lập thành một iđêan, nên nó không đơn.
2. Số chiều là $4 \cdot 4 = 16$. Nó là đại số đơn tâm theo @thm:csa-tensor.
3. $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{H} \cong \mathbb{H} \otimes_{\mathbb{R}} \mathbb{C}$, và @thm:csa-tensor với $A = \mathbb{H}$ và đại số đơn $B = \mathbb{C}$ cho thấy nó đơn.
:::

::: answer chk:csa-skolem-noether
1. $u = 1 + ij$. Ở đây $ui = i + (ij)i = i + j$ và $ju = j + j(ij) = j + i$, nên $ui = ju$ và $uiu^{-1} = j$. Đó là phép quay góc $\pi/2$ quanh trục $ij$.
2. Không. Nó đảo ngược tích: $(E_{12}E_{21})^{\mathsf{T}} = E_{11}$, nhưng $E_{12}^{\mathsf{T}}E_{21}^{\mathsf{T}} = E_{21}E_{12} = E_{22}$. Nó là một đẳng cấu $M_2(k) \to M_2(k)^{\mathrm{op}}$.
3. $j = \cos(\pi/2) + \sin(\pi/2)\, j$, nên $c_j$ là phép quay góc $\pi$ quanh trục $j$. Nó biến $i \mapsto -i$, $j \mapsto j$ và $ij \mapsto -ij$.
:::

::: answer chk:csa-centralizer
1. Một ma trận giao hoán với $E_{11}$, $E_{22}$ và $E_{33}$ thì là ma trận chéo, nên tâm hóa tử chính là đại số đó. Nó là $\mathbb{Q}^3$, không đơn. Ở đây đẳng thức $3 \cdot 3 = 9$ vẫn đúng, dù định lý không áp dụng được.
2. Bậc $3$, theo @prop:csa-maximal-subfield.
3. Theo chứng minh của @prop:csa-quaternion-simple, $jx - xj = -2x_1\, ij + 2x_3\, i$ khi $a = b = -1$. Vậy $C_{\mathbb{H}}(j) = \mathbb{R} + \mathbb{R}j$.
:::

::: answer chk:csa-brauer
1. $[\mathbb{H}]^3 = [\mathbb{H}]$. Đại số đó là $M_4(\mathbb{R}) \otimes \mathbb{H} \cong M_4(\mathbb{H})$, có số chiều $64$.
2. Tâm của $\mathbb{C}$ là $\mathbb{C}$, nên $\mathbb{C}$ không là đại số đơn tâm trên $\mathbb{R}$.
3. Không. Cả hai đều có số chiều $16$, nhưng $M_2(\mathbb{H})$ có đại số chia $\mathbb{H}$ còn $M_4(\mathbb{R})$ có $\mathbb{R}$, và các đại số chia này là duy nhất theo @thm:artw-wedderburn.
:::

::: answer chk:csa-little-wedderburn
1. $\Phi_4(t) = t^2 + 1$, vì các nghiệm của nó là $\pm\mathrm{i}$. Vậy $\Phi_4(3) = 10$.
2. Ở đây $q = 3$ và $n = 4$, nên mỗi $d_i = 2$ và phương trình có dạng $80 = 2 + 10m$. Nhưng $78$ không là bội của $10$.
3. $x = 0$, $y = 1$: $0 - 2 = -2 = 3$ trong $\mathbb{F}_5$.
:::

::: answer chk:csa-splitting
1. $\mathbb{Q}(\sqrt{-1})$. Đó là trường con $\mathbb{Q} + \mathbb{Q}i$ bậc $2$, nên nó phân rã $(-1, -1)_{\mathbb{Q}}$ theo @prop:csa-subfield-splits.
2. Có. $(2, 3)_{\mathbb{Q}} \otimes \mathbb{R} \cong (2, 3)_{\mathbb{R}}$, và ở đó $(\sqrt 2 + i)(\sqrt 2 - i) = 2 - 2 = 0$, nên nó là $M_2(\mathbb{R})$.
3. $1 + I + J + IJ = \begin{bmatrix} 1 + \mathrm{i} & 1 + \mathrm{i} \\ -1 + \mathrm{i} & 1 - \mathrm{i} \end{bmatrix}$.
:::

## Bài tập

::: solution exr:csa-arith
1. Với $a = 2$ và $b = -3$: $(1 + i)(j + ij) = j + ij + ij + i(ij) = j + 2ij + 2j = 3j + 2ij$. Còn $(j + ij)(1 + i) = j + ji + ij + (ij)i = j - ij + ij - 2j = -j$.
2. $N(1 + i) = 1 - 2 = -1$ và $N(j + ij) = 3 - 6 = -3$, với tích là $3$. Ngoài ra $N(3j + 2ij) = 27 - 24 = 3$ và $N(-j) = 3$.
3. $N(1 + j) = 1 + 3 = 4$, nên $(1 + j)^{-1} = \frac{1}{4}(1 - j)$. Kiểm tra: $(1 + j)(1 - j) = 1 - j^2 = 4$.
:::

::: solution exr:csa-square-minus-one
1. Viết $x = x_0 + v$ với $v$ thuần ảo. Khi đó $x^2 = x_0^2 - N(v) + 2x_0v$. Vậy $x^2 = -1$ buộc $x_0v = 0$ và $x_0^2 - N(v) = -1$. Nếu $v = 0$ thì $x_0^2 = -1$, điều không thể. Vậy $x_0 = 0$ và $N(v) = 1$: các nghiệm là các quaternion thuần ảo có độ dài $1$, cả một mặt cầu.
2. Chặn trên số nghiệm dùng $t^2 + 1 = (t - x)(t + x)$, điều này cần $x$ giao hoán với $t$. Trong $\mathbb{H}$, giá trị của tích hai đa thức không bằng tích các giá trị.
:::

::: solution exr:csa-which-division
Theo @prop:csa-quaternion-norm và @eq:csa-norm. Với $(-1, 2)_{\mathbb{Q}}$, $N = x_0^2 + x_1^2 - 2x_2^2 - 2x_3^2$, và $N(1 + i + j) = 0$, nên nó không là vành chia. Với $(-1, -3)_{\mathbb{Q}}$, $N = x_0^2 + x_1^2 + 3x_2^2 + 3x_3^2 > 0$ với $x \neq 0$, nên nó là vành chia. Với $(3, -3)_{\mathbb{Q}}$, $N = x_0^2 - 3x_1^2 + 3x_2^2 - 9x_3^2$, và $N(i + j) = 0$.
:::

::: solution exr:csa-compose-rotations
Theo @prop:csa-rotations, $r_1 = c_{u_1}$ và $r_2 = c_{u_2}$ với $u_1 = \frac{1}{\sqrt 2}(1 + i)$ và $u_2 = \frac{1}{\sqrt 2}(1 + j)$. Khi đó $r_2 \circ r_1 = c_{u_2u_1}$ và
$$ u_2u_1 = \tfrac{1}{2}(1 + i + j + ji) = \tfrac{1}{2}(1 + i + j - ij) . $$
Vậy $\cos(\theta/2) = \frac{1}{2}$, $\theta = 2\pi/3$, và trục là $\frac{1}{\sqrt 3}(i + j - ij)$. Kiểm tra: $r_1$ biến $i, j, ij$ thành $i, ij, -j$, và $r_2$ biến chúng thành $-ij, j, i$. Vậy $r_2 r_1$ biến $i \mapsto -ij$, $j \mapsto i$ và $ij \mapsto -j$. Nó giữ cố định $i + j - ij$, và vết của nó là $0 = 1 + 2\cos\theta$.
:::

::: solution exr:csa-iso-rules
Trong mỗi trường hợp, hai phần tử $u$, $w$ của $(a, b)_k$ thỏa mãn các quy tắc của đại số kia, nên @lem:csa-quaternion-maps cho một đồng cấu vào $(a, b)_k$. Nó là đơn ánh vì miền xác định của nó đơn (@prop:csa-quaternion-simple), và cả hai vế đều có số chiều $4$.

1. $u = j$, $w = i$: $u^2 = b$, $w^2 = a$, $wu = -uw$.
2. $u = i$, $w = ij$: $w^2 = -ab$ và $i(ij) = aj = -(ij)i$.
3. $u = ci$, $w = j$: $u^2 = ac^2$.
4. $N(1 + i + j) = 1 - a - (1 - a) = 0$, nên $(a, 1 - a)_k \cong M_2(k)$ theo @prop:csa-quaternion-simple.
:::

::: solution exr:csa-det-norm
1. Với $I$, $J$, $IJ$ của @eq:csa-fp-matrices, $\varphi(x)$ là
$$ \begin{bmatrix} x_0 + (x_2x - x_3y) & -x_1 + (x_2y + x_3x) \\ x_1 + (x_2y + x_3x) & x_0 - (x_2x - x_3y) \end{bmatrix} . $$
Định thức của nó là $x_0^2 + x_1^2 - (x_2x - x_3y)^2 - (x_2y + x_3x)^2 = x_0^2 + x_1^2 - (x_2^2 + x_3^2)(x^2 + y^2)$. Vì $x^2 + y^2 = -1$, đây chính là $N(x)$.
2. Vậy các phần tử có chuẩn $0$ tương ứng với các ma trận không khả nghịch. $M_2(\mathbb{F}_3)$ có $81$ ma trận, và $|\mathrm{GL}_2(\mathbb{F}_3)| = (9 - 1)(9 - 3) = 48$. Vậy có $81 - 48 = 33$ phần tử có chuẩn $0$, kể cả $0$.
:::

::: solution exr:csa-real-quaternions
Nếu $a > 0$ thì $a = c^2$ và $(a, b)_{\mathbb{R}} \cong (1, b)_{\mathbb{R}} \cong M_2(\mathbb{R})$ theo @exr:csa-iso-rules và @ex:csa-one-b. Nếu $b > 0$, trước hết hoán đổi $a$ và $b$. Nếu $a, b < 0$ thì $u = i/\sqrt{-a}$ và $w = j/\sqrt{-b}$ thỏa mãn $u^2 = w^2 = -1$ và $wu = -uw$. Vậy $(-1, -1)_{\mathbb{R}} \cong (a, b)_{\mathbb{R}}$, và đại số này là $\mathbb{H}$.
:::

::: solution exr:csa-conjugate-fields
Ma trận $U$ phải biến $e_1 \mapsto e_1$ và $Ae_1 = e_2 \mapsto Be_1 = e_1 + e_2$. Vậy $U = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$. Kiểm tra: $UA = \begin{bmatrix} 1 & 2 \\ 1 & 0 \end{bmatrix} = BU$. Lý do: $UA^re_1 = B^rUe_1$ với $r = 0, 1$, và $e_1, Ae_1$ là một cơ sở.
:::

::: solution exr:csa-no-embedding
1. Một ma trận khối $\begin{bmatrix} P & Q \\ R & S \end{bmatrix}$ giao hoán với $\operatorname{diag}(X, X)$ với mọi $X$ đúng khi $P, Q, R, S$ giao hoán với mọi $X$, tức là các khối đó là vô hướng. Vậy $C(B) = \{ \begin{bmatrix} pI & qI \\ rI & sI \end{bmatrix} \} \cong M_2(k)$, và $4 \cdot 4 = 16$. Theo phần 3 của định lý, $M_4(k) \cong M_2(k) \otimes M_2(k)$.
2. $M_2(k)$ đơn và có số chiều $4$. Theo @thm:csa-double-centralizer, $4$ sẽ phải chia hết $9$.
3. Trong $M_2(\mathbb{R})$, tâm hóa tử sẽ có số chiều $1$, nên nó sẽ là $\mathbb{R}$, và phần 2 sẽ cho $\mathbb{H} = C(\mathbb{R}) = M_2(\mathbb{R})$. Điều này sai, vì $\mathbb{H}$ là một vành chia. Trong $M_4(\mathbb{R}) = \operatorname{End}_{\mathbb{R}}(\mathbb{H})$, các ánh xạ $x \mapsto px$ lập thành một bản sao của $\mathbb{H}$.
:::

::: solution exr:csa-simple-needed
1. Cả hai ánh xạ đều bảo toàn tổng, tích và $1$. Nếu $g = ufu^{-1}$ thì $1 = g(1, 0) = uE_{11}u^{-1}$, nhưng vế phải có hạng $1$. Đại số $k \times k$ không đơn.
2. Một ma trận giao hoán với mọi $\operatorname{diag}(x, x, y)$ đúng khi nó giao hoán với $E_{33}$, tức là khi nó chéo khối với các khối cỡ $2$ và $1$. Vậy $C(B) \cong M_2(k) \times k$ có số chiều $5$, và $2 \cdot 5 = 10 \neq 9$.
:::

::: solution exr:csa-quadratic-subfields
1. $C_c = \begin{bmatrix} 0 & c \\ 1 & 0 \end{bmatrix}$ có $C_c^2 = c$, nên $K = \mathbb{Q} + \mathbb{Q}C_c \cong \mathbb{Q}(\sqrt c)$. Nó có bậc $2$, nên $C(K) = K$ theo @prop:csa-maximal-subfield. Các trường $\mathbb{Q}(\sqrt 2)$ và $\mathbb{Q}(\sqrt 3)$ không đẳng cấu, vì $3$ không là số chính phương trong $\mathbb{Q}(\sqrt 2)$.
2. Ảnh của $\sqrt c$ là một $x$ nào đó với $x^2 = c$ và $x \notin \mathbb{Q}$. Như trong @exr:csa-square-minus-one, $x$ thuần ảo và $c = x^2 = -N(x) < 0$. Với $c = -1, -2, -3$, lấy $x = i$, $i + j$ và $i + j + ij$.
:::

::: solution exr:csa-count-zeros
Cho $p \equiv 1 \pmod 4$, khi đó $-1 = s^2$ với một $s$ nào đó. Ánh xạ $(x, y) \mapsto (u, v) = (x + sy, x - sy)$ là một song ánh của $\mathbb{F}_p^2$, vì $2s \neq 0$. Phương trình trở thành $uv = -1$, với $p - 1$ nghiệm $(u, -u^{-1})$.

Cho $p \equiv 3 \pmod 4$. Khi đó $-1$ không là số chính phương. Lấy một nghiệm $(x_0, y_0)$, nghiệm này tồn tại theo @sec:csa-little-wedderburn; $y_0 \neq 0$, vì $x_0^2 = -1$ vô nghiệm. Đường thẳng $(x_0 + \lambda, y_0 + t\lambda)$ cắt đường cong tại những điểm có $\lambda\bigl((1 + t^2)\lambda + 2(x_0 + ty_0)\bigr) = 0$. Vì $1 + t^2 \neq 0$, mỗi hệ số góc trong $p$ hệ số góc $t$ cho thêm một điểm, điểm này lại là $(x_0, y_0)$ chỉ với hệ số góc tiếp tuyến duy nhất có $x_0 + ty_0 = 0$. Đường thẳng $x = x_0$ thêm điểm $(x_0, -y_0)$. Mỗi điểm khác nằm trên đúng một trong các đường thẳng này, nên có $1 + (p - 1) + 1 = p + 1$ điểm.
:::

::: solution exr:csa-degree-two
Nếu $A$ không là vành chia thì $A \cong M_2(k) \cong (1, 1)_k$ theo @eq:csa-dim-mnd và @ex:csa-one-b. Cho $A$ là một vành chia và $x \notin k$. Khi đó $k[x]$ là một trường, có bậc $2$ theo @prop:csa-maximal-subfield. Đa thức tối tiểu của nó là $t^2 + \beta t + \gamma$, và $i = x + \beta/2$ có $i^2 = a = \beta^2/4 - \gamma \in k$.

Ánh xạ $i \mapsto -i$ là một tự đẳng cấu của $K = k(i)$. Theo @thm:csa-skolem-noether, có một phần tử khả nghịch $j$ với $jij^{-1} = -i$. Khi đó $j^2$ giao hoán với $i$, nên $j^2 \in C(K) = K$, chẳng hạn $j^2 = \alpha + \beta' i$. Hơn nữa $j^2$ giao hoán với $j$, trong khi $j(\alpha + \beta' i)j^{-1} = \alpha - \beta' i$. Vậy $\beta' = 0$, và $b = j^2 \in k$ khác không. Lúc này @lem:csa-quaternion-maps cho $(a, b)_k \to A$. Ánh xạ này là đơn ánh vì $(a, b)_k$ đơn, và cả hai vế đều có số chiều $4$.
:::

::: solution exr:csa-tensor-quaternions
1. $(i \otimes 1)^2 = a$, $(j \otimes j')^2 = bb'$, và $(j \otimes j')(i \otimes 1) = ji \otimes j' = -(i \otimes 1)(j \otimes j')$. Vậy @lem:csa-quaternion-maps cho $(a, bb')_k \to A \otimes A'$, là đơn ánh vì miền xác định của nó đơn.
2. $(1 \otimes j')^2 = b'$ và $(i \otimes i')^2 = a^2$, và chúng phản giao hoán. Vậy $B' \cong (b', a^2)_k \cong (b', 1)_k \cong M_2(k)$ theo @exr:csa-iso-rules và @ex:csa-one-b. Cả hai phần tử sinh đều giao hoán với $i \otimes 1$. Với $j \otimes j'$: $(1 \otimes j')(j \otimes j') = j \otimes b' = (j \otimes j')(1 \otimes j')$, và $(i \otimes i')(j \otimes j') = ij \otimes i'j' = ji \otimes j'i' = (j \otimes j')(i \otimes i')$.
3. $A \otimes A'$ là đại số đơn tâm có số chiều $16$. Theo @thm:csa-double-centralizer, $C(B)$ có số chiều $4$. Nó chứa $B'$, vốn có số chiều $4$, nên $C(B) = B'$. Phần 3 của định lý cho $A \otimes A' \cong B \otimes B'$.
:::

::: solution exr:csa-brauer1929
1. Mỗi môđun trên một vành chia đều tự do, giống như một không gian vectơ. Ở đây $\dim_k V = nm$ và $\dim_k D = n^2$, nên $V \cong D^r$ với $nm = rn^2$. Do đó $n \mid m$.
2. Lúc này $r = 1$, nên $V \cong D$. Tác động của $D$ trên $V$ là $K$-tuyến tính, nên $c \in K$ tác động trên $V$ bởi một ánh xạ $D$-tuyến tính, và $c \mapsto (v \mapsto cv)$ là một đồng cấu đơn ánh $K \to \operatorname{End}_D(V) \cong \operatorname{End}_D(D) \cong D^{\mathrm{op}}$. Ảnh của nó là một vành con giao hoán, nên cũng là một trường con của $D$. Trường con này có bậc $n$, nên nó tối đại theo @prop:csa-maximal-subfield.
:::

::: solution exr:csa-cartan-brauer-hua
1. Các phần tử $a_1$ và $a_2$ nằm trong $K$. Từ $(1 + b)a = a_2(1 + b)$ và $ba = a_1b$ ta được $a + a_1b = a_2 + a_2b$, nên $a - a_2 = (a_2 - a_1)b$. Nếu $a_2 \neq a_1$ thì $b = (a_2 - a_1)^{-1}(a - a_2) \in K$, điều này sai. Vậy $a_1 = a_2$, và khi đó $a = a_2 = a_1 = bab^{-1}$.
2. Cho $K \neq D$, lấy $c \notin K$, và cho $a, b \in K$. Khi đó $c \notin K$ và $c + b \notin K$, nên $a$ giao hoán với cả hai theo phần 1, do đó giao hoán với $b$. Mỗi phần tử của $D$ hoặc nằm trong $K$ hoặc nằm ngoài nó, nên $a$ nằm trong tâm.
3. Theo phần 2, đó là $\mathbb{H}$ và các trường con của tâm $\mathbb{R}$, chẳng hạn $\mathbb{Q}$ và $\mathbb{R}$. Ví dụ, $\mathbb{R} + \mathbb{R}w$ không ổn định, vì một phép quay đưa $w$ ra khỏi đường thẳng của nó.
:::

::: solution exr:csa-compute-split
Lần chạy `Split` cho kết quả sau, với $I = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ và $J = \begin{bmatrix} x & y \\ y & -x \end{bmatrix}$:

| $p$ | $3$ | $5$ | $7$ | $11$ | $13$ | $17$ | $19$ | $23$ | $29$ | $31$ | $37$ | $41$ | $43$ | $47$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $x$ | $1$ | $0$ | $2$ | $1$ | $0$ | $0$ | $1$ | $2$ | $0$ | $4$ | $0$ | $0$ | $1$ | $2$ |
| $y$ | $1$ | $2$ | $3$ | $3$ | $5$ | $4$ | $6$ | $8$ | $12$ | $13$ | $6$ | $9$ | $16$ | $18$ |

Phép kiểm tra thành công với mọi $p$. Giá trị $x = 0$ xuất hiện đúng khi $p \equiv 1 \pmod 4$: khi đó $y^2 = -1$ có nghiệm, còn với $p \equiv 3 \pmod 4$ số $-1$ không là số chính phương.
:::

::: solution exr:csa-lean
Thể hiện `littleWedderburn` làm `D` thành một trường, và `mul_comm` áp dụng được.

```lean
example (D : Type*) [DivisionRing D] [Finite D] (a b : D) : a * b = b * a :=
  mul_comm a b
```
:::

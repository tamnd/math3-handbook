---
title: Bài tập
source: content/A6-modules/13-central-simple-algebras/exercises.md
source_hash: "3f287994"
translator: agent
reviewed_by: ""
---

::: exercise exr:csa-arith {level=1}
Làm việc trong $(2, -3)_{\mathbb{Q}}$.

1. Tính $(1 + i)(j + ij)$ và $(j + ij)(1 + i)$.
2. Tính $N(1 + i)$, $N(j + ij)$ và chuẩn của hai tích, và kiểm tra $N(xy) = N(x)N(y)$.
3. Tìm nghịch đảo của $1 + j$.
:::

::: exercise exr:csa-square-minus-one {level=1}
1. Tìm mọi $x \in \mathbb{H}$ với $x^2 = -1$.
2. Đa thức $t^2 + 1$ có nhiều nhất hai nghiệm trong một trường. Vì sao phần 1 không mâu thuẫn với điều này?
:::

::: exercise exr:csa-which-division {level=1}
Xác định xem đại số nào trong $(-1, 2)_{\mathbb{Q}}$, $(-1, -3)_{\mathbb{Q}}$ và $(3, -3)_{\mathbb{Q}}$ là vành chia. Với mỗi đại số không phải vành chia, hãy chỉ ra một phần tử khác không có chuẩn $0$.
:::

::: exercise exr:csa-compose-rotations {level=2}
Cho $r_1$ là phép quay một góc $\pi/2$ quanh $i$, và $r_2$ là phép quay một góc $\pi/2$ quanh $j$, như trong @prop:csa-rotations. Tìm trục và góc của $r_2 \circ r_1$ bằng một tích của hai quaternion. Kiểm tra câu trả lời bằng các ma trận $3 \times 3$ của $r_1$ và $r_2$.
:::

::: exercise exr:csa-iso-rules {level=2}
Cho $a, b, c \in k$ khác không, với $1 + 1 \neq 0$ trong $k$. Chứng minh các đẳng cấu sau bằng @lem:csa-quaternion-maps.

1. $(a, b)_k \cong (b, a)_k$.
2. $(a, b)_k \cong (a, -ab)_k$.
3. $(a, b)_k \cong (ac^2, b)_k$.
4. $(a, 1 - a)_k \cong M_2(k)$ với $a \neq 1$.
:::

::: exercise exr:csa-det-norm {level=2}
Cho $\varphi : (-1, -1)_{\mathbb{F}_p} \to M_2(\mathbb{F}_p)$ là đẳng cấu cho bởi @eq:csa-fp-matrices.

1. Chứng minh rằng $\det \varphi(x) = N(x)$ với mọi $x$.
2. Suy ra rằng $(-1, -1)_{\mathbb{F}_3}$ có đúng $33$ phần tử có chuẩn $0$.
:::

::: exercise exr:csa-real-quaternions {level=2}
Cho $a, b \in \mathbb{R}$ khác không. Chứng minh rằng $(a, b)_{\mathbb{R}} \cong \mathbb{H}$ khi $a < 0$ và $b < 0$, và $(a, b)_{\mathbb{R}} \cong M_2(\mathbb{R})$ trong các trường hợp còn lại.
:::

::: exercise exr:csa-conjugate-fields {level=2}
Cho
$$ A = \begin{bmatrix} 0 & 2 \\ 1 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} $$
trong $M_2(\mathbb{Q})$. Bình phương của cả hai đều bằng $2$, nên $\sqrt 2 \mapsto A$ và $\sqrt 2 \mapsto B$ là hai ánh xạ $\mathbb{Q}(\sqrt 2) \to M_2(\mathbb{Q})$. Tìm một ma trận khả nghịch $U$ với $UAU^{-1} = B$, như @thm:csa-skolem-noether bảo đảm. (Gợi ý: so sánh các cơ sở $e_1, Ae_1$ và $e_1, Be_1$ của $\mathbb{Q}^2$.)
:::

::: exercise exr:csa-no-embedding {level=2}
1. Cho $B \subseteq M_4(k)$ là tập các ma trận $\begin{bmatrix} X & 0 \\ 0 & X \end{bmatrix}$ với $X \in M_2(k)$. Tìm $C_{M_4(k)}(B)$ và kiểm tra @thm:csa-double-centralizer.
2. Chứng minh rằng $M_2(k)$ không đẳng cấu với một đại số con nào của $M_3(k)$.
3. Chứng minh rằng $\mathbb{H}$ không đẳng cấu với một đại số con nào của $M_2(\mathbb{R})$, và nó đẳng cấu với một đại số con của $M_4(\mathbb{R})$.
:::

::: exercise exr:csa-simple-needed {level=2}
1. Cho $f, g : k \times k \to M_2(k)$ là $f(x, y) = \operatorname{diag}(x, y)$ và $g(x, y) = x \cdot 1$. Chứng minh rằng cả hai đều là đồng cấu đại số và không có phần tử khả nghịch $u$ nào cho $g = ufu^{-1}$. Giả thiết nào của @thm:csa-skolem-noether không thỏa mãn?
2. Cho $B = \{ \operatorname{diag}(x, x, y) \}$ trong $M_3(k)$. Tìm $C_{M_3(k)}(B)$, và chứng minh rằng công thức số chiều của @thm:csa-double-centralizer không đúng.
:::

::: exercise exr:csa-quadratic-subfields {level=2}
1. Cho $c \in \mathbb{Q}$ không chính phương. Chứng minh rằng $\mathbb{Q}(\sqrt c)$ đẳng cấu với một trường con $K$ của $M_2(\mathbb{Q})$ với $C(K) = K$. Suy ra rằng $M_2(\mathbb{Q})$ có các trường con bậc $2$ không đẳng cấu với nhau.
2. Chứng minh rằng $\mathbb{Q}(\sqrt c)$ đẳng cấu với một trường con của $(-1, -1)_{\mathbb{Q}}$ chỉ khi $c < 0$, và tìm các trường con như vậy với $c = -1, -2, -3$.
:::

::: exercise exr:csa-count-zeros {level=3}
Cho $p$ là một số nguyên tố lẻ. Chứng minh rằng $x^2 + y^2 + 1 = 0$ có $p - 1$ nghiệm trong $\mathbb{F}_p^2$ khi $p \equiv 1 \pmod 4$, và $p + 1$ nghiệm khi $p \equiv 3 \pmod 4$. (Gợi ý: trong trường hợp thứ nhất $-1 = s^2$, và $x^2 + y^2 = (x + sy)(x - sy)$. Trong trường hợp thứ hai, lấy một nghiệm và vẽ các đường thẳng đi qua nó.)
:::

::: exercise exr:csa-degree-two {level=3}
Cho $1 + 1 \neq 0$ trong $k$, và cho $A$ là một đại số đơn tâm trên $k$ có số chiều $4$. Chứng minh rằng $A \cong (a, b)_k$ với $a, b$ nào đó. (Gợi ý: nếu $A$ là một vành chia, lấy $x \notin k$, hoàn thành bình phương trong đa thức tối tiểu của nó để được $i$ với $i^2 = a$, và áp dụng @thm:csa-skolem-noether cho $i \mapsto -i$.)
:::

::: exercise exr:csa-tensor-quaternions {level=3}
Cho $A = (a, b)_k$ với cơ sở $1, i, j, ij$, và $A' = (a, b')_k$ với cơ sở $1, i', j', i'j'$.

1. Chứng minh rằng $i \otimes 1$ và $j \otimes j'$ sinh ra một đại số con $B \cong (a, bb')_k$ của $A \otimes A'$.
2. Chứng minh rằng $1 \otimes j'$ và $i \otimes i'$ sinh ra một đại số con $B' \cong M_2(k)$ giao hoán với $B$.
3. Suy ra $A \otimes A' \cong (a, bb')_k \otimes M_2(k)$, nên $[(a, b)_k][(a, b')_k] = [(a, bb')_k]$ trong $\operatorname{Br}(k)$.
:::

::: exercise exr:csa-brauer1929 {level=4 source=brauer1929}
Đây là một kết quả trong bài báo năm 1929 của Brauer. Cho $D$ là một đại số chia tâm trên $k$ có bậc $n$, và cho $K \supseteq k$ là một trường với $[K : k] = m$ hữu hạn phân rã $D$.

1. Đẳng cấu $D \otimes K \cong M_n(K)$ làm $V = K^n$ thành một $D$-môđun trái. Chứng minh rằng $V$ là một $D$-môđun tự do, và suy ra rằng $n$ chia hết $m$.
2. Cho $m = n$. Chứng minh rằng $V \cong D$ như các $D$-môđun trái. Dùng tác động của $K$ lên $V$ và $\operatorname{End}_D(D) \cong D^{\mathrm{op}}$ để chứng minh rằng $K$ đẳng cấu với một trường con tối đại của $D$.
:::

::: exercise exr:csa-cartan-brauer-hua {level=4}
Cho $D$ là một vành chia, và cho $K \subseteq D$ là một vành chia con với $uKu^{-1} \subseteq K$ với mọi phần tử khả nghịch $u$ của $D$.

1. Cho $a \in K$ và $b \notin K$. Đặt $a_1 = bab^{-1}$ và $a_2 = (1 + b)a(1 + b)^{-1}$. Chứng minh rằng $a - a_2 = (a_2 - a_1)b$, và suy ra $ab = ba$.
2. Suy ra rằng $K = D$ hoặc $K$ nằm trong tâm của $D$.
3. Tìm các vành chia con của $\mathbb{H}$ có tính chất này.
:::

::: exercise exr:csa-compute-split {level=2 compute=true}
Với mỗi số nguyên tố lẻ $p < 50$, tìm không điểm $(x, y)$ của $x^2 + y^2 + 1$ trong $\mathbb{F}_p^2$ có $x$ nhỏ nhất, và với $x$ đó thì có $y$ nhỏ nhất. Viết ra ma trận $J$ của @eq:csa-fp-matrices, và kiểm tra bằng một chương trình, chẳng hạn `Split` của `examples/A6/quaternion`, rằng $i \mapsto I$, $j \mapsto J$ là nhân tính. Với những $p$ nào thì $x = 0$, và vì sao?
:::

::: exercise exr:csa-lean {level=2 lean=true}
Trong Mathlib, thể hiện `littleWedderburn` làm cho một vành chia hữu hạn thành một trường. Chứng minh rằng hai phần tử của một vành chia hữu hạn giao hoán với nhau.

```lean
example (D : Type*) [DivisionRing D] [Finite D] (a b : D) : a * b = b * a := by
  sorry
```
:::

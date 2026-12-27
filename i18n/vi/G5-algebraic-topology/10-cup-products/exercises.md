---
title: "Bài tập"
source: content/G5-algebraic-topology/10-cup-products/exercises.md
source_hash: "dc69a40f"
translator: agent
reviewed_by: ""
---

::: exercise exr:cup-torus-table {level=1}
Hãy lấy phức Delta của mặt xuyến trong @prop:cup-torus.

1. Hãy tính chín đối xích $x^* \smile y^*$ với $x, y \in \{ a, b, c \}$.
2. Hãy thu lại các tích của @eq:cup-torus từ chúng nhờ tính song tuyến tính.
3. Hãy chứng tỏ rằng $c^* \smile c^*$ bằng $0$ mặc dù $c^*$ không phải là một đối chu trình.
:::

::: exercise exr:cup-s2xs2 {level=1}
Cho $u$ sinh ra $H^2(S^2)$, và cho $x = u \times 1$ và $y = 1 \times u$ trong $H^*(S^2 \times S^2)$.

1. Hãy dùng @thm:cup-kunneth để tìm một cơ sở của mỗi nhóm, và chứng tỏ $x^2 = y^2 = 0$ và $x y = y x = u \times u$.
2. Hãy chứng tỏ rằng $(x + y)^2 = 2 \, u \times u$.
3. Hãy chứng tỏ rằng $S^2 \times S^2$ và $S^2 \vee S^2 \vee S^4$ có cùng các nhóm nhưng không tương đương đồng luân.
:::

::: exercise exr:cup-odd-square {level=1}
Cho $p$ và $q$ lẻ, và cho $a \in H^p(X)$ và $b \in H^q(X)$.

1. Hãy chứng tỏ rằng $(a + b)^2 = a^2 + b^2$ và $(a b)^2 = - a^2 b^2$.
2. Hãy chứng tỏ rằng $2 a^k = 0$ với mỗi $k \ge 2$, dùng $2 a^2 = 0$ từ Mục 10.2.
3. Hãy chứng tỏ rằng $\alpha \smile \alpha = 0$ với mỗi $\alpha \in H^1(T^n)$, dùng việc $H^2(T^n)$ là tự do hoặc dùng @prop:cup-tn.
:::

::: exercise exr:cup-h0 {level=1}
Cho $X$ liên thông đường.

1. Hãy chứng tỏ rằng $H^0(X; R) \cong R$, được sinh bởi lớp $1$ của đối xích hằng.
2. Hãy chứng tỏ rằng $r \smile a = r a$ với $r \in R = H^0(X; R)$ và mỗi lớp $a$.
3. Cho $X$ có hai thành phần liên thông đường $X_1$ và $X_2$, và cho $e_i \in H^0(X)$ bằng $1$ trên $X_i$ và bằng $0$ trên thành phần còn lại. Hãy chứng tỏ rằng $e_1 + e_2 = 1$, $e_i^2 = e_i$ và $e_1 e_2 = 0$.
:::

::: exercise exr:cup-klein {level=2}
Hãy dùng @ex:cup-klein.

1. Hãy tìm mọi $x \in H^1(K; \mathbb{Z}/2)$ với $x \smile x \ne 0$.
2. Hãy chứng tỏ rằng $H^*(K; \mathbb{Z}/2)$ và $H^*(T^2; \mathbb{Z}/2)$ không đẳng cấu như các vành, mặc dù chúng có cùng các nhóm.
3. Hãy chứng tỏ rằng $x \mapsto x \smile x$ là một đồng cấu $H^1(K; \mathbb{Z}/2) \to H^2(K; \mathbb{Z}/2)$, và tìm hạt nhân của nó.
:::

::: exercise exr:cup-genus {level=2}
Hãy dùng @prop:cup-surfaces.

1. Hãy chứng tỏ rằng với mỗi $x \ne 0$ trong $H^1(M_g)$ có $y \in H^1(M_g)$ với $x \smile y \ne 0$.
2. Cho $g \ge 1$. Hãy chứng tỏ rằng $M_g$ không tương đương đồng luân với một tổng nêm $X \vee Y$ của hai phức CW với $\tilde{H}^*(X) \ne 0$ và $\tilde{H}^*(Y) \ne 0$.
3. Hãy tìm hạng của $x \mapsto (y \mapsto x \smile y)$ từ $H^1(M_g)$ vào $\operatorname{Hom}(H^1(M_g), H^2(M_g))$.
:::

::: exercise exr:cup-cpn-maps {level=2}
1. Hãy chứng tỏ rằng $\mathbb{C}P^3$ và $S^2 \times S^4$ có cùng các nhóm nhưng có các vành khác nhau.
2. Hãy chứng tỏ rằng mỗi ánh xạ $S^4 \to \mathbb{C}P^2$ cảm sinh $0$ trên $H^4$.
3. Cho $q \colon \mathbb{C}P^2 \to \mathbb{C}P^2 / \mathbb{C}P^1 \cong S^4$ là ánh xạ thương. Hãy chứng tỏ rằng không có ánh xạ $s \colon S^4 \to \mathbb{C}P^2$ nào với $q s \simeq 1$.
:::

::: exercise exr:cup-s1xs2 {level=2}
1. Hãy dùng @thm:cup-kunneth để tìm vành $H^*(S^1 \times S^2)$.
2. Hãy chứng tỏ rằng $S^1 \times S^2$ và $S^1 \vee S^2 \vee S^3$ có cùng các nhóm.
3. Hãy chứng tỏ rằng các vành của chúng khác nhau, và các nhóm cơ bản của chúng không phân biệt được chúng.
:::

::: exercise exr:cup-torus-degree {level=2}
Cho $f \colon T^2 \to T^2$ là một ánh xạ, và cho $f^* \alpha = k \alpha + l \beta$ và $f^* \beta = m \alpha + n \beta$ trong cơ sở của @prop:cup-torus.

1. Hãy chứng tỏ rằng $f^* \gamma = (k n - l m) \gamma$.
2. Hãy suy ra rằng một ánh xạ của mặt xuyến là ánh xạ đồng nhất trên $H^1$ thì cũng là ánh xạ đồng nhất trên $H^2$.
3. Hãy tìm một ánh xạ với $f^* \gamma = 5 \gamma$.
:::

::: exercise exr:cup-compute {level=2 compute=true}
Hãy dùng các hàm `FromFacets`, `Cup`, `Coboundary` và `Table` của `examples/G5/cup/cup.go`.

1. Hãy kiểm tra @eq:cup-leibniz và tính kết hợp trên các đối xích ngẫu nhiên của mặt xuyến với $7$ đỉnh.
2. Hãy tính ma trận của @alg:cup-table cho mặt xuyến và $M_2$ theo môđun $2$ và $3$, và cho $\mathbb{R}P^2$ với $6$ đỉnh và chai Klein theo môđun $2$. Hãy so sánh với Mục 10.3, và giải thích vì sao `Table` thất bại với hai không gian sau cùng theo môđun $3$.
3. Hãy dùng `Polygon` để tính ma trận theo môđun $2$ cho mặt $N_3$ của từ $a a b b c c$. Hãy giải thích kết quả bằng một ánh xạ thương $N_3 \to \mathbb{R}P^2 \vee \mathbb{R}P^2 \vee \mathbb{R}P^2$, như trong chứng minh của @prop:cup-surfaces.
:::

::: exercise exr:cup-lean-square {level=2 lean=true}
Trong đại số ngoài trên $\mathbb{Z}$, bình phương của một lớp bậc $1$ bằng $0$. Hãy chứng minh điều này bằng `ExteriorAlgebra.ι_sq_zero`, rồi chứng minh rằng hai lớp bậc $1$ phản giao hoán, như trong @prop:cup-tn.

```lean
import Mathlib.LinearAlgebra.ExteriorAlgebra.Basic

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ x = 0 := by
  sorry

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x y : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ y =
      -(ExteriorAlgebra.ι ℤ y * ExteriorAlgebra.ι ℤ x) := by
  sorry
```
:::

::: lean exr:cup-lean-square
:::

::: exercise exr:cup-commutative-proof {level=3}
Bài tập này hoàn tất @thm:cup-commutative.

1. Hãy kiểm tra rằng $\varepsilon_n = (-1)^n \varepsilon_{n-1}$, và hoàn tất Bước 1 của chứng minh.
2. Hãy kiểm tra $(p+q)(p+q+1)/2 = p(p+1)/2 + q(q+1)/2 + p q$, và các mặt của đơn hình đảo ngược được dùng ở Bước 3.
3. Hãy chứng tỏ rằng các ánh xạ $D$ của Bước 2 gửi $C_\bullet(A)$ vào $C_\bullet(A)$, và suy ra định lý cho $H^*(X, A; R)$.
:::

::: exercise exr:cup-rpn-proof {level=3}
Bài tập này hoàn tất @thm:cup-projective bằng cách chứng minh phần 1.

1. Hãy chứng tỏ rằng ánh xạ hạn chế $H^k(\mathbb{R}P^n; \mathbb{Z}/2) \to H^k(\mathbb{R}P^{n-1}; \mathbb{Z}/2)$ là một đẳng cấu với $k \le n - 1$.
2. Với $1 \le i \le n - 1$, hãy định nghĩa $P \cong \mathbb{R}P^i$, $Q \cong \mathbb{R}P^{n-i}$, $A$, $B$ và $U \cong \mathbb{R}^n$ như trong Mục 10.5, và viết sơ đồ @eq:cup-projective-diagram.
3. Hãy chứng tỏ rằng các ánh xạ dọc là các đẳng cấu, dùng @lem:cup-local với hệ số $\mathbb{Z}/2$, và hoàn tất chứng minh.
:::

::: exercise exr:cup-borsuk-ulam-proof {level=3}
Bài tập này hoàn tất @thm:cup-borsuk-ulam với các dạng khác của nó.

1. Hãy chứng tỏ rằng phần 2 kéo theo phần 1, nên hai phần là tương đương.
2. Hãy chứng tỏ rằng nếu $S^n$ là hợp của các tập đóng $F_1, \ldots, F_{n+1}$, thì một $F_i$ nào đó chứa một cặp $x$, $-x$. Hãy dùng $f(x) = (d(x, F_1), \ldots, d(x, F_n))$.
3. Hãy chứng tỏ rằng mỗi ánh xạ lẻ $g \colon S^n \to \mathbb{R}^n$ có một không điểm.
:::

::: exercise exr:cup-ham-sandwich {level=3}
Bài tập này hoàn tất @cor:cup-ham-sandwich.

1. Hãy chứng tỏ rằng $|f_i(u) - f_i(v)| \le \operatorname{vol}(A_i \cap (S_u \triangle S_v))$, trong đó $\triangle$ là hiệu đối xứng.
2. Cho $A_i$ nằm trong quả cầu bán kính $r$. Hãy chứng tỏ rằng $\operatorname{vol}(A_i \cap (S_u \triangle S_v)) \to 0$ khi $v \to u$, cả với $u' \ne 0$ lẫn với $u = (\pm 1, 0)$, và suy ra rằng $f$ liên tục.
3. Cho hai tập hữu hạn điểm trong mặt phẳng. Hãy chứng tỏ rằng có một đường thẳng chia mỗi tập thành hai nửa, trong đó các điểm nằm trên đường thẳng có thể được tính vào phía nào cũng được.
:::

::: exercise exr:cup-tn-cover {level=3}
Một tập mở $U \subseteq X$ là co rút được trong $X$ nếu phép nhúng $U \to X$ đồng luân với một ánh xạ hằng.

1. Hãy chứng tỏ rằng $\alpha_1 \alpha_2 \cdots \alpha_n \ne 0$ trong $H^n(T^n)$, và mỗi tích của $n + 1$ lớp bậc dương trong $H^*(T^n)$ đều bằng $0$.
2. Cho $U \subseteq X$ mở và co rút được trong $X$, và cho $a \in H^k(X; R)$ với $k \ge 1$. Hãy chứng tỏ rằng $a$ là ảnh của một lớp của $H^k(X, U; R)$.
3. Cho $X = U_1 \cup \cdots \cup U_m$ với mỗi $U_i$ mở và co rút được trong $X$. Hãy chứng tỏ rằng mỗi tích của $m$ lớp bậc dương đều bằng $0$. Hãy suy ra rằng $T^n$ không phải là hợp của $n$ tập như vậy.
:::

::: exercise exr:cup-whitney1938b {level=4 source=whitney1938b}
Whitney đã định nghĩa tích của các đối xích trên một phức đơn hình có các đỉnh được sắp thứ tự, bằng các mặt trước và các mặt sau.

1. Hãy cho hai thứ tự các đỉnh của biên một tứ diện, và hai đối xích bậc $1$ có các tích khác nhau với hai thứ tự đó.
2. Hãy chứng tỏ bằng phần 3 của @thm:cup-properties rằng hai tích trùng nhau trong đối đồng điều.
3. Whitney cũng đã định nghĩa tích của một đối xích và một xích. Hãy định nghĩa $\varphi \frown \sigma = \varphi(\sigma | [v_0, \ldots, v_p]) \, \sigma | [v_p, \ldots, v_n]$, và chứng tỏ rằng $\psi(\varphi \frown \sigma) = (\varphi \smile \psi)(\sigma)$.
:::

::: exercise exr:cup-hopf1931 {level=4 source=hopf1931}
Hopf đã định nghĩa bất biến của ông bằng các số móc nối của các nghịch ảnh của hai điểm.

1. Hãy chứng tỏ rằng $h^{-1}([1 : 0])$ và $h^{-1}([0 : 1])$ là các đường tròn $C_1 = \{ (\lambda, 0) \}$ và $C_2 = \{ (0, \lambda) \}$ trong $S^3$.
2. Phép chiếu nổi từ $(0, -1) \in \mathbb{C}^2$ gửi $C_2$ bỏ đi điểm đó thành một đường thẳng, và gửi $C_1$ thành một đường tròn. Hãy chứng tỏ rằng đường thẳng cắt một đĩa có biên là đường tròn đó tại một điểm.
3. Hãy chứng tỏ rằng $S^3 \setminus C_1$ co rút biến dạng lên $C_2$, và suy ra rằng $C_2$ không thể co về một điểm trong phần bù của $C_1$.
:::

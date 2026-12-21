---
title: "Lời giải"
source: content/G5-algebraic-topology/10-cup-products/solutions.md
source_hash: "4d7738fd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cup-examples
1. Với $T^2$ và $W$, phức là $\mathbb{Z} \xleftarrow{0} \mathbb{Z}^2 \xleftarrow{0} \mathbb{Z}$.
2. Theo @prop:cell-surfaces, $M_2$ có $H_0 \cong \mathbb{Z}$, $H_1 \cong \mathbb{Z}^4$ và $H_2 \cong \mathbb{Z}$. Theo @eq:exc-wedge, tổng nêm của bốn đường tròn và một mặt cầu có cùng các nhóm đó.
3. Một đơn hình $0$ chiều là một điểm $x$, và mặt trước và mặt sau $0$ chiều của nó đều là $x$. Vậy tích là $\varphi(x) \psi(x)$.
:::

::: answer chk:cup-product
1. $(\varphi \smile \psi)(\sigma) = \varphi(\sigma | [v_0, v_1]) \, \psi(\sigma | [v_1, v_2])$ và $(\psi \smile \varphi)(\sigma) = \psi(\sigma | [v_0, v_1]) \, \varphi(\sigma | [v_1, v_2])$. Cho $\sigma$ là đơn hình afin $[0, e_1, e_1 + e_2]$ trong $\mathbb{R}^2$. Cho $\varphi$ bằng $1$ trên cạnh $\sigma | [v_0, v_1]$ và bằng $0$ trên mọi đơn hình $1$ chiều khác, và $\psi$ chỉ bằng $1$ trên $\sigma | [v_1, v_2]$. Khi đó các giá trị là $1$ và $0$.
2. Cho $\sigma$ đi từ $x_0$ tới $x_1$. Khi đó $\delta(\varphi \psi)(\sigma) = \varphi(x_1) \psi(x_1) - \varphi(x_0) \psi(x_0)$. Vế phải của @eq:cup-leibniz là $(\varphi(x_1) - \varphi(x_0)) \psi(x_1) + \varphi(x_0) (\psi(x_1) - \psi(x_0))$, cũng bằng như vậy.
3. $\varepsilon_0, \ldots, \varepsilon_4 = 1, -1, -1, 1, 1$. Với $p = q = 1$: $\varepsilon_2 = -1 = (-1)^1 \varepsilon_1 \varepsilon_1$.
:::

::: answer chk:cup-computations
1. $(\alpha + \beta)(\alpha - \beta) = \alpha^2 - \alpha \beta + \beta \alpha - \beta^2 = - 2 \gamma$, và $(\alpha + \beta)^2 = \alpha \beta + \beta \alpha = 0$.
2. Trên $\sigma$ các thừa số đọc $c$ và $b$, và trên $\tau$ chúng đọc $b$ và $a$. Vì $\varphi(b) = 0$, cả hai giá trị đều bằng $0$.
3. $H^*(S^1 \vee S^2)$ có cơ sở $1$, $x$, $y$ ở các bậc $0$, $1$, $2$. Theo @prop:cup-wedge, $x y = 0$, và $x^2 = r^*(u^2) = 0$ vì $H^2(S^1) = 0$. Vậy mọi tích của $x$ và $y$ đều bằng $0$.
:::

::: answer chk:cup-kunneth
1. Cơ sở là $1$, $x = u \times 1$, $y = 1 \times v$ và $x y = u \times v$ ở các bậc $0$, $2$, $4$, $6$, với $x^2 = 0$ và $y^2 = 0$. Mặt cầu $S^6$ không có lớp nào ở các bậc $2$ và $4$.
2. Hai thừa số đầu cho $\alpha_1 \alpha_2 + \alpha_1 \alpha_3 + \alpha_2 \alpha_3$. Nhân với $\alpha_1 + \alpha_3$ còn lại $\alpha_1 \alpha_2 \alpha_3 + \alpha_2 \alpha_3 \alpha_1 = 2 \alpha_1 \alpha_2 \alpha_3$.
3. Trên trường $\mathbb{Z}/2$, định lý áp dụng được. Vành là $\mathbb{Z}/2[a, b] / (a^3, b^3)$, với các số chiều $1, 2, 3, 2, 1$ ở các bậc $0$ tới $4$.
:::

::: answer chk:cup-projective
1. $\alpha^k \ne 0$ với $0 \le k \le 5$. $H^k(\mathbb{C}P^3) \ne 0$ với $k = 0, 2, 4, 6$.
2. $P = \{ z_2 = 0 \}$, $Q = \{ z_0 = 0 \}$, $\Pi = \{ z_1 = 0 \}$ và $x = [0 : 1 : 0]$.
3. $H^2(\mathbb{C}P^2) = \mathbb{Z} \alpha$, nên $f^* \alpha = d \alpha$, và $f^*(\alpha^2) = (f^* \alpha)^2 = d^2 \alpha^2$.
:::

::: answer chk:cup-borsuk-ulam
1. $x^2 + y = x^2 - y$ cho $y = 0$, nên các điểm là $(\pm 1, 0)$.
2. Phép nhúng $S^{n-1}$ làm đường xích đạo của $S^n$. Định lý chỉ cấm các ánh xạ lẻ vào một mặt cầu có số chiều thấp hơn.
3. Có, phép nhúng. Với ba phép đo, chẳng hạn nhiệt độ, áp suất và độ ẩm, định lý không cho cặp điểm nào.
:::

::: answer chk:cup-hopf
1. Với $n = 1$, các ô có số chiều $n$ và $2 n$ đứng kề nhau. Khi đó $C_f = S^1 \cup_d e^2$ có $H^2 \cong \mathbb{Z}/|d|$ với $d \ne 0$, không có phần tử sinh $b$, và với $d = 2$ nó là $\mathbb{R}P^2$.
2. $h(\lambda, 0) = [\lambda : 0] = [1 : 0]$, và $h(z_1, z_2) = [1 : 0]$ buộc $z_2 = 0$ và $|z_1| = 1$. Thớ đi qua $(0, 1)$ là $\{ (0, \lambda) : |\lambda| = 1 \}$.
3. Ở đây $n = 3$ lẻ, nên phần 1 áp dụng được.
:::

## Bài tập

::: solution exr:cup-torus-table
1. $(x^* \smile y^*)(\sigma) = x^*(a) y^*(b)$ và $(x^* \smile y^*)(\tau) = x^*(b) y^*(a)$. Vậy $a^* \smile b^* = \sigma^*$, $b^* \smile a^* = \tau^*$, và bảy tích còn lại bằng $0$.
2. $(a^* + c^*) \smile (b^* + c^*) = a^* \smile b^* = \sigma^*$, và tương tự $(b^* + c^*) \smile (a^* + c^*) = \tau^*$, còn cả hai bình phương đều bằng $0$.
3. Không có cạnh trước hay cạnh sau nào của một tam giác bằng $c$. Vậy mỗi tích với $c^*$ đều bằng $0$, mặc dù $\delta c^* = - \sigma^* - \tau^*$.
:::

::: solution exr:cup-s2xs2
1. Cơ sở là $1$, $x$, $y$, $u \times u$, ở các bậc $0$, $2$, $2$, $4$. Theo @prop:cup-cross-ring, $x^2 = u^2 \times 1 = 0$, $y^2 = 0$ và $x y = u \times u$, và $y x = x y$ vì các bậc là chẵn.
2. $(x + y)^2 = x^2 + x y + y x + y^2 = 2 \, u \times u$.
3. Cả hai đều có $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ ở các bậc $0$, $2$, $4$. Trong tổng nêm, mỗi tích của hai lớp bậc $2$ đều bằng $0$, theo @prop:cup-wedge và $H^4(S^2) = 0$. Trong $S^2 \times S^2$ thì $x y \ne 0$.
:::

::: solution exr:cup-odd-square
1. Theo @thm:cup-commutative, $b a = (-1)^{p q} a b = - a b$. Vậy $(a + b)^2 = a^2 + a b + b a + b^2 = a^2 + b^2$, và $(a b)^2 = a (b a) b = - a^2 b^2$.
2. $2 a^k = (2 a^2) a^{k-2} = 0$.
3. $2 \alpha^2 = 0$, và $H^2(T^n) \cong \mathbb{Z}^{\binom{n}{2}}$ là tự do, nên $\alpha^2 = 0$. Tính trực tiếp, $(\sum c_i \alpha_i)^2 = \sum_{i < j} c_i c_j (\alpha_i \alpha_j + \alpha_j \alpha_i) = 0$.
:::

::: solution exr:cup-h0
1. Một đối chu trình bậc $0$, gọi là $\varphi$, có $\varphi(x_1) = \varphi(x_0)$ với mỗi đường đi từ $x_0$ tới $x_1$, nên nó là hằng. Không có đối biên nào ở bậc $0$.
2. Lớp $r$ là đối xích hằng $r$, và $(r \smile \varphi)(\sigma) = r \varphi(\sigma)$.
3. Các đối chu trình là các hàm hằng trên mỗi thành phần. Các đồng nhất thức đúng tại từng điểm.
:::

::: solution exr:cup-klein
1. Với $x = s \alpha + t \beta$, $x^2 = s t (\alpha \beta + \beta \alpha) + t^2 \beta^2 = t [\sigma^*]$, vì $[\sigma^*] = [\tau^*]$ và $2 = 0$. Vậy $x^2 \ne 0$ đúng khi $x = \beta$ và $x = \alpha + \beta$.
2. Trên mặt xuyến $x^2 = 0$ với mỗi $x \in H^1(T^2; \mathbb{Z}/2)$ (@ex:cup-klein). Một đẳng cấu vành sẽ bảo toàn các bình phương.
3. $(x + y)^2 = x^2 + y^2 + x y + y x$, và $x y + y x = 0$ theo @thm:cup-commutative. Hạt nhân là $\{ 0, \alpha \}$.
:::

::: solution exr:cup-genus
1. Viết $x = \sum (s_i \alpha_i + t_i \beta_i)$. Nếu $s_i \ne 0$, lấy $y = \beta_i$, với $x y = s_i \gamma$. Nếu $t_i \ne 0$, lấy $y = \alpha_i$, với $x y = - t_i \gamma$.
2. Giả sử $M_g \simeq X \vee Y$. Theo @prop:cup-wedge, $H^*(M_g)$ ở các bậc dương là $H^*(X) \oplus H^*(Y)$, và các tích giữa hai phần triệt tiêu. Vì $H^2 \cong \mathbb{Z}$, một trong hai nhóm $H^2(X)$, $H^2(Y)$ bằng $0$, chẳng hạn $H^2(Y) = 0$. Khi đó $\tilde{H}^*(Y) = H^1(Y)$, và một lớp $x \ne 0$ ở đó có $x \smile y \in H^2(Y) = 0$ với $y$ từ $Y$, và $x \smile y = 0$ với $y$ từ $X$. Điều này mâu thuẫn với phần 1.
3. Ánh xạ có ma trận của @prop:cup-surfaces, ma trận này có định thức $1$. Vậy hạng là $2 g$.
:::

::: solution exr:cup-cpn-maps
1. Cả hai đều có $\mathbb{Z}$ ở các bậc $0, 2, 4, 6$. Trong $S^2 \times S^4$, lớp $x = u \times 1$ bậc $2$ có $x^2 = 0$, nhưng $\alpha^2 \ne 0$ trong $\mathbb{C}P^3$.
2. $f^* \alpha \in H^2(S^4) = 0$, nên $f^*(\alpha^2) = (f^* \alpha)^2 = 0$, và $\alpha^2$ sinh ra $H^4$.
3. Cặp $(\mathbb{C}P^2, \mathbb{C}P^1)$ là cặp tốt và $H^3(\mathbb{C}P^1) = H^4(\mathbb{C}P^1) = 0$, nên $q^*$ là một đẳng cấu trên $H^4$, như trong Mục 10.5. Nếu $q s \simeq 1$ thì $s^* q^* = 1$ trên $H^4(S^4) \cong \mathbb{Z}$. Nhưng $s^* = 0$ trên $H^4$ theo phần 2.
:::

::: solution exr:cup-s1xs2
1. Cơ sở là $1$, $x = u \times 1$, $y = 1 \times v$ và $x y = u \times v$, ở các bậc $0, 1, 2, 3$, với $x^2 = y^2 = 0$.
2. Cả hai đều có $\mathbb{Z}$ ở mỗi bậc từ $0$ tới $3$, theo @thm:cup-kunneth và @eq:exc-wedge.
3. Trong tổng nêm, tích của các lớp bậc $1$ và $2$ bằng $0$ theo @prop:cup-wedge. Cả hai nhóm cơ bản đều là $\mathbb{Z}$, theo @prop:fgrp-product, @prop:svk-wedge và @prop:fgrp-sphere.
:::

::: solution exr:cup-torus-degree
1. $f^* \gamma = f^* \alpha \smile f^* \beta = k n \, \alpha \beta + l m \, \beta \alpha = (k n - l m) \gamma$, dùng $\alpha^2 = \beta^2 = 0$.
2. Khi đó $k = n = 1$ và $l = m = 0$.
3. Ánh xạ $(z, w) \mapsto (z^5, w)$ có $f^* \alpha = 5 \alpha$ và $f^* \beta = \beta$.
:::

::: solution exr:cup-compute
1. Phép kiểm thử `TestLeibniz` và `TestAssociativeUnit` trong `cup_test.go` kiểm tra hai đồng nhất thức trên các đối xích ngẫu nhiên của mọi phức dùng xuyên suốt, với $m = 0$, $2$ và $5$.
2. Với mặt xuyến, các phép kiểm thử tìm ra ma trận phản đối xứng hạng $2$, và với $M_2$ là ma trận khối của @prop:cup-surfaces, theo modulo $2$ và $3$. Theo modulo $2$, chúng tìm ra ma trận $(1)$ cho $\mathbb{R}P^2$ và một ma trận hạng $2$ có một phần tử đường chéo khác không cho chai Klein. Các cơ sở khác với Mục 10.3, nên các ma trận tương đẳng với các ma trận trong bài. Theo modulo $3$, cả hai không gian đều có $H^2 = 0$ theo @thm:coh-uct, vì $H_2 = 0$ và $\operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}/3) = 0$, nên `Table` không tìm thấy phần tử sinh nào của $H^2$ và trả về một lỗi.
3. Ma trận có hạng $3$. Ánh xạ thương co hai đường chéo của lục giác lại gửi $N_3$ lên một tổng nêm của ba bản sao của $\mathbb{R}P^2$. Như với $M_g$, cơ sở đối ngẫu $x_1, x_2, x_3$ có $x_i^2$ là phần tử sinh và $x_i x_j = 0$ với $i \ne j$, nên ma trận là ma trận đơn vị.
:::

::: solution exr:cup-lean-square
Khẳng định thứ nhất là `ExteriorAlgebra.ι_sq_zero`. Với khẳng định thứ hai, khai triển $(x + y)^2 = 0$ và bỏ các bình phương. Điều này còn lại $x y + y x = 0$.

```lean
import Mathlib.LinearAlgebra.ExteriorAlgebra.Basic

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ x = 0 := by
  exact ExteriorAlgebra.ι_sq_zero x

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x y : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ y =
      -(ExteriorAlgebra.ι ℤ y * ExteriorAlgebra.ι ℤ x) := by
  have h := ExteriorAlgebra.ι_sq_zero (R := ℤ) (x + y)
  simp only [map_add, add_mul, mul_add, ExteriorAlgebra.ι_sq_zero, zero_add, add_zero] at h
  exact eq_neg_of_add_eq_zero_right h
```
:::

::: solution exr:cup-commutative-proof
1. $n(n+1)/2 - (n-1)n/2 = n$. Với $j = n - i$, số hạng $i$ của $\partial \kappa \sigma$ có dấu $\varepsilon_n (-1)^i$, và số hạng $j$ của $\kappa \partial \sigma$ có dấu $\varepsilon_{n-1} (-1)^{n-i}$. Hai dấu này bằng nhau vì $(-1)^i = (-1)^{n} (-1)^{n-i}$ và $\varepsilon_n = (-1)^n \varepsilon_{n-1}$.
2. Khai triển: $(p+q)(p+q+1) = p(p+1) + q(q+1) + 2 p q$. Đơn hình đảo ngược có các đỉnh $v_{p+q}, \ldots, v_0$. Các đỉnh $q + 1$ đầu tiên của nó là $v_{p+q}, \ldots, v_p$ và $p + 1$ đỉnh cuối là $v_p, \ldots, v_0$.
3. $D \sigma = \sigma_\sharp b$ là một xích trên ảnh của $\sigma$, nên nó nằm trong $A$ khi $\sigma$ cũng nằm trong đó. Khi đó $\kappa$, $D$ và ánh xạ đồng nhất tác động trên $C_\bullet(X) / C_\bullet(A)$, và các đối xích tương đối là đối ngẫu của thương này. Các bước 3 và 4 đúng nguyên văn.
:::

::: solution exr:cup-rpn-proof
1. $\mathbb{R}P^n / \mathbb{R}P^{n-1} \cong S^n$ theo @prop:cw-projective, nên $H^k(\mathbb{R}P^n, \mathbb{R}P^{n-1}; \mathbb{Z}/2) = 0$ với $k < n$. Với $k < n - 1$, dãy của cặp cho khẳng định. Với $k = n - 1$ nó cho một đơn ánh giữa các nhóm $\mathbb{Z}/2$ (@prop:coh-rpn), do đó là một song ánh. Như với $\mathbb{C}P^n$, chỉ cần chứng tỏ rằng một tích các phần tử sinh ở các bậc $i$ và $n - i$ là phần tử sinh ở bậc $n$.
2. Với tọa độ thực, $P = \{ x_{i+1} = \cdots = x_n = 0 \}$ và $Q = \{ x_0 = \cdots = x_{i-1} = 0 \}$ gặp nhau tại $x = [e_i]$. Cho $A = X \setminus Q$, $B = X \setminus P$, $U = \{ x_i \ne 0 \} \cong \mathbb{R}^i \times \mathbb{R}^{n-i}$. Biểu đồ là @eq:cup-projective-diagram với các bậc $i$, $n - i$, $n$ và hệ số trong $\mathbb{Z}/2$.
3. Các phép co rút bằng co giãn vẫn đúng như trước, với $A \simeq \mathbb{R}P^{i-1}$, $B \simeq \mathbb{R}P^{n-i-1}$ và $X \setminus x \simeq \mathbb{R}P^{n-1}$, mà đối đồng điều $\mathbb{Z}/2$ của chúng triệt tiêu ở trên số chiều của chúng. Vậy các ánh xạ dọc là đẳng cấu theo cùng các lập luận. Chứng minh của @lem:cup-local đúng với hệ số trong $\mathbb{Z}/2$, vì @thm:cup-kunneth đúng trên trường $\mathbb{Z}/2$. Vậy $\alpha^i \alpha^{n-i}$ sinh ra $H^n$.
:::

::: solution exr:cup-borsuk-ulam-proof
1. Một ánh xạ lẻ $g \colon S^n \to S^{n-1} \subseteq \mathbb{R}^n$ sẽ có một điểm với $g(x) = g(-x) = -g(x)$, nên $g(x) = 0$, điểm này không nằm trên mặt cầu.
2. Phần 2 cho $x$ với $f(x) = f(-x)$. Nếu $d(x, F_i) = 0$ với một $i \le n$ nào đó, thì $x$ và $-x$ đều nằm trong tập đóng $F_i$. Nếu không thì cả hai đều không nằm trong $F_1, \ldots, F_n$, nên cả hai nằm trong $F_{n+1}$.
3. Phần 2 cho $g(x) = g(-x) = -g(x)$, nên $g(x) = 0$.
:::

::: solution exr:cup-ham-sandwich
1. Các tập $A_i \cap S_u$ và $A_i \cap S_v$ sai khác nhau một tập con của $A_i \cap (S_u \triangle S_v)$.
2. Cho $u' \ne 0$. Với $|x| \le r$, giá trị $v' \cdot x - v_0$ tiến đều tới $u' \cdot x - u_0$, nên hiệu đối xứng nằm trong một dải $|u' \cdot x - u_0| \le \eta$ với $v$ gần $u$, trong đó $\eta \to 0$. Dải này cắt quả cầu theo một thể tích tiến tới $0$. Với $u = (1, 0)$, quả cầu nằm trong $S_v$ khi $|v'| r < v_0$, điều này đúng gần $u$, nên $f(v) = f(u)$. Trường hợp $(-1, 0)$ cũng vậy, với các tập rỗng.
3. Đặt một đĩa bán kính $\varepsilon$ quanh mỗi điểm và áp dụng định lý với $n = 2$. Khi $\varepsilon \to 0$, một dãy con của các đường thẳng hội tụ, vì các đường thẳng cắt một đĩa cố định. Một điểm có khoảng cách dương tới đường thẳng giới hạn nằm về một phía khi $\varepsilon$ nhỏ. Vậy mỗi phía mở chứa nhiều nhất một nửa số điểm của mỗi tập, và các điểm trên đường thẳng có thể được phân về hai phía để được hai nửa.
:::

::: solution exr:cup-tn-cover
1. Theo @prop:cup-tn, $\alpha_1 \cdots \alpha_n$ là phần tử cơ sở $\alpha_S$ của $H^n(T^n) \cong \mathbb{Z}$ với $S = \{ 1, \ldots, n \}$, nên nó khác $0$. Một tích của $n + 1$ lớp có bậc dương có bậc ít nhất là $n + 1$, và $H^k(T^n) = 0$ với $k > n$.
2. Cho $i \colon U \to X$ là phép nhúng và $c$ là một ánh xạ hằng đồng luân với nó. Theo phần 2 của @thm:cup-properties, $i^* = c^*$, ánh xạ này phân tích qua đối đồng điều của một điểm, bằng $0$ ở bậc $k \ge 1$. Vậy $i^* a = 0$, và dãy khớp $H^k(X, U) \to H^k(X) \to H^k(U)$ của @thm:coh-cohomology-axioms cho lớp cần tìm.
3. Cho $a_1, \ldots, a_m$ có bậc dương, và nâng mỗi $a_i$ lên $b_i \in H^*(X, U_i; R)$ theo phần 2. Theo @eq:cup-relative áp dụng $m - 1$ lần, $b_1 \cdots b_m$ nằm trong $H^*(X, U_1 \cup \cdots \cup U_m; R) = H^*(X, X; R) = 0$. Tích tương đối trùng với tích tuyệt đối sau các ánh xạ $j^*$, nên $a_1 \cdots a_m = 0$. Với $T^n$, tích $\alpha_1 \cdots \alpha_n$ của $n$ lớp khác $0$, theo phần 1.
:::

::: solution exr:cup-whitney1938b
1. Lấy các thứ tự $0 < 1 < 2 < 3$ và $3 < 2 < 1 < 0$, và cho $\varphi = \{ 0, 1 \}^*$ và $\psi = \{ 1, 2 \}^*$. Với thứ tự thứ nhất, $(\varphi \smile \psi)(\{ 0, 1, 2 \}) = 1$. Với thứ tự thứ hai, tam giác là $[2, 1, 0]$ với cạnh trước $\{ 1, 2 \}$ và cạnh sau $\{ 0, 1 \}$, và giá trị là $0$.
2. Các thứ tự cho các phức Delta $X_1$ và $X_2$ có cùng các đơn hình. Một đơn hình $s$ là $[w_0, \ldots, w_n]$ trong $X_1$ và $[w_{\pi(0)}, \ldots, w_{\pi(n)}]$ trong $X_2$, với một hoán vị $\pi = \pi_s$. Ánh xạ $c(s) = \operatorname{sgn}(\pi_s) \, s$ là một đẳng cấu xích $C_\bullet(X_2) \to C_\bullet(X_1)$, vì cả hai phức đều là các xích định hướng của cùng một phức đơn hình. Vậy $c^\sharp$ đồng nhất các nhóm đối xích, với các dấu $\operatorname{sgn}(\pi_s)$. Các ánh xạ xích $\theta_2$ và $\theta_1 c$ vào các xích kỳ dị trùng nhau ở bậc $0$ và gửi $s$ tới các xích trên $s$. Như trong Bước 2 của @thm:cup-commutative, chúng đồng luân xích với nhau, nên $\theta_2^* = c^* \theta_1^*$. Theo phần 3 của @thm:cup-properties, mỗi $\theta_i^*$ chuyển tích kỳ dị thành tích theo thứ tự của nó, nên $c^*$ chuyển tích thứ nhất thành tích thứ hai trên đối đồng điều.
3. $\psi(\varphi \frown \sigma) = \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_n])$, chính là @eq:cup-cup.
:::

::: solution exr:cup-hopf1931
1. $h(z_1, z_2) = [1 : 0]$ nghĩa là $z_2 = 0$, nên $|z_1| = 1$. Tương tự với $[0 : 1]$.
2. Với $z_1 = x_1 + i x_2$ và $z_2 = x_3 + i x_4$, phép chiếu từ $(0, 0, -1, 0)$ là $(x_1, x_2, x_4) / (1 + x_3)$. Nó gửi $C_1$ tới đường tròn đơn vị trong mặt phẳng của hai tọa độ đầu, và gửi $C_2$ tới trục thứ ba. Trục này chỉ cắt đĩa đơn vị tại tâm của đĩa.
3. Trên $S^3 \setminus C_1$ thì $z_2 \ne 0$. Các ánh xạ $(z_1, z_2) \mapsto ((1 - t) z_1, z_2) / | \cdot |$ co rút biến dạng nó lên $C_2$. Vậy $\pi_1(S^3 \setminus C_1) \cong \mathbb{Z}$, sinh bởi $C_2$, và $C_2$ không đồng luân không trong đó. Bất biến của Hopf cho $h$ là số móc nối $1$ của hai đường tròn, và nó trùng với $H(h) = \pm 1$ của @thm:cup-hopf-map.
:::

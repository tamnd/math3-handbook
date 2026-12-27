---
title: "Bài tập"
source: content/G5-algebraic-topology/08-cellular-homology/exercises.md
source_hash: "666b8468"
translator: agent
reviewed_by: ""
---

::: exercise exr:cell-power-map {level=1}
Cho $f_k(z) = z^k$ trên $S^1 \subseteq \mathbb{C}$, với một số nguyên $k$.

1. Với $k \ge 1$, hãy tìm $\deg f_k$ bằng @lem:cell-local-sum, như trong @fig:cell-local-degree.
2. Với $k \le -1$, hãy viết $f_k = f_{-k} \circ r$ với phép đối xứng $r(z) = \bar{z}$, và tìm $\deg f_k$ bằng @thm:cell-degree-properties.
3. Hãy tìm $\deg f_0$, và bậc của phép treo $S f_k$ trên $S^2$.
:::

::: exercise exr:cell-platonic {level=1}
Một khối đa diện đều có các mặt là các đa giác đều $p$ cạnh, với $q$ mặt tại mỗi đỉnh, trong đó $p, q \ge 3$.

1. Hãy chứng tỏ rằng $2 E = p F = q V$.
2. Hãy dùng công thức Euler (@cor:cell-euler-polyhedra) để chứng tỏ rằng $\frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{E}$.
3. Hãy tìm mọi cặp $(p, q)$, và kiểm tra các số của @fig:cell-polyhedra.
:::

::: exercise exr:cell-s2-s1 {level=1}
Cho $S^2 \times S^1$ cấu trúc tích với một ô trong mỗi số chiều $0$, $1$, $2$ và $3$.

1. Hãy giải thích vì sao $d_1 = 0$ và $d_2 = 0$.
2. Hãy chứng tỏ rằng $d_3 = 0$ bằng lập luận phép đối xứng của @sec:cell-computations.
3. Hãy viết ra $H_k(S^2 \times S^1)$ và $\chi(S^2 \times S^1)$.
:::

::: exercise exr:cell-moore {level=1}
Cho $k \ge 1$, và cho $X_k$ là đường tròn với một ô $2$ chiều được dán bởi ánh xạ $z \mapsto z^k$.

1. Hãy tìm phức tế bào của $X_k$ và đồng điều của nó.
2. Với $k$ nào thì $X_k$ đồng phôi với $\mathbb{R}P^2$? Với $k$ nào thì nó co rút được?
3. Hãy tìm $\chi(X_k)$, và chứng tỏ rằng $X_k$ và $X_l$ có cùng đồng điều chỉ khi $k = l$.
:::

::: exercise exr:cell-rp3 {level=2}
1. Hãy tính $H_*(\mathbb{R}P^3)$ từ @prop:cell-rpn, và tính lại từ các không gian thấu kính với $m = 2$.
2. Hãy chứng tỏ rằng ánh xạ thương $p \colon S^3 \to \mathbb{R}P^3$ có bậc $\pm 2$, với các phần tử sinh của hai nhóm $H_3 \cong \mathbb{Z}$. Hãy dùng @lem:cell-local-sum cho một phép co $\mathbb{R}P^3$ về $\mathbb{R}P^3 / \mathbb{R}P^2 \cong S^3$, và @eq:cell-symmetric.
3. Hãy giải thích vì sao cùng lập luận đó cho $0$ đối với $S^2 \to \mathbb{R}P^2$ hợp với phép co về $\mathbb{R}P^2 / \mathbb{R}P^1$.
:::

::: exercise exr:cell-cpn-euler {level=2}
1. Hãy chứng tỏ rằng $\chi(\mathbb{C}P^n) = n + 1$ từ các ô và từ các số Betti.
2. Hãy chứng tỏ rằng $c_k \ge b_k$ với mọi cấu trúc CW trên một không gian, và suy ra rằng mọi cấu trúc CW trên $\mathbb{C}P^n$ có ít nhất $n + 1$ ô.
3. Hãy chứng tỏ rằng mọi cấu trúc CW trên $\mathbb{R}P^n$ có ít nhất hai ô với $n \ge 1$. Một cấu trúc trên $\mathbb{R}P^2$ có thể có đúng hai ô không?
:::

::: exercise exr:cell-even-sphere-fields {level=2}
Cho $n$ chẵn.

1. Hãy chứng tỏ rằng mọi ánh xạ $f \colon S^n \to S^n$ có một điểm $x$ với $f(x) = x$ hoặc $f(x) = -x$. Hãy dùng @prop:cell-antipodal.
2. Hãy suy ra rằng $S^n$ không có trường tiếp xúc liên tục nào không có không điểm, như trong @prop:cell-hairy-ball.
3. Hãy tìm một ánh xạ $S^n \to S^n$ không có điểm bất động, và một ánh xạ không có điểm $x$ nào sao cho $f(x) = -x$.
:::

::: exercise exr:cell-covering-euler {level=2}
1. Hãy kiểm tra @prop:cell-covering-euler cho phép phủ $S^{2n} \to \mathbb{R}P^{2n}$. Hãy chứng tỏ rằng nếu $\mathbb{R}P^{2n}$ là một phủ $k$ lá của một phức CW hữu hạn thì $k = 1$.
2. Cho $M_g$ phủ $N_h$ với $k$ lá. Hãy chứng tỏ rằng $2 - 2 g = k (2 - h)$, và suy ra rằng $g = h - 1$ nếu $k = 2$. Công thức cho phép điều gì với $h = 2$?
3. Hãy tìm hạng của một nhóm con có chỉ số $3$ trong nhóm tự do $F_2$, và vẽ một đồ thị Schreier thực hiện nó.
:::

::: exercise exr:cell-surface-degree {level=2}
Cho $T^2 = S^1 \times S^1$ có cấu trúc tích với một đỉnh, hai cạnh và một ô $2$ chiều, và cho $f(z, w) = (z^k, w^l)$ với các số nguyên $k$ và $l$.

1. Hãy chứng tỏ rằng $f$ là ánh xạ tế bào.
2. Hãy chứng tỏ rằng $f$ có bậc $k l$, với phần tử sinh $[T^2]$ của @prop:cell-surfaces ở cả hai phía. Hãy dùng ánh xạ xích $f_2$ và các bậc địa phương trên ô $2$ chiều mở.
3. Hãy suy ra rằng mặt xuyến có một tự ánh xạ với mỗi bậc, trong khi mọi ánh xạ $S^2 \to T^2$ có bậc $0$.
:::

::: exercise exr:cell-lean-rank-nullity {level=2 lean=true}
Chứng minh của @thm:cell-euler-invariance dùng $c_k = z_k + r_k$ ở mỗi bậc. Hãy chứng minh định lý hạng và số khuyết trên $\mathbb{Q}$ trong Lean, rồi chứng minh dạng trong đó các số chiều là số nguyên và có mặt thương theo ảnh.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] (f : V →ₗ[ℚ] W) :
    finrank ℚ (LinearMap.range f) + finrank ℚ (LinearMap.ker f) = finrank ℚ V := by
  sorry

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] [FiniteDimensional ℚ W] (f : V →ₗ[ℚ] W) :
    (finrank ℚ W : ℤ) - finrank ℚ V =
      (finrank ℚ (W ⧸ LinearMap.range f) : ℤ) - finrank ℚ (LinearMap.ker f) := by
  sorry
```
:::

::: lean exr:cell-lean-rank-nullity
:::

::: exercise exr:cell-compute-projective {level=2 compute=true}
Hãy dùng các hàm `RPn`, `CPn`, `Homology`, `EulerCells` và `EulerBetti` của `examples/G5/cellular/cellular.go`.

1. Hãy in ra các ma trận biên và đồng điều của $\mathbb{R}P^n$ và $\mathbb{C}P^n$ với $n \le 10$, và kiểm tra @prop:cell-rpn và @prop:cell-cpn.
2. Hãy kiểm tra bằng cả hai hàm rằng $\chi(\mathbb{R}P^n)$ bằng $1$ với $n$ chẵn và bằng $0$ với $n$ lẻ.
3. Hãy dùng `Product` để tính $H_*(\mathbb{R}P^2 \times \mathbb{R}P^2)$. Hãy giải thích vì sao các số Betti của nó là các số Betti của một điểm, và vì sao $\chi = 1 = \chi(\mathbb{R}P^2)^2$.
:::

::: exercise exr:cell-compute-polytopes {level=2 compute=true}
Hãy viết một hàm nhận các số mặt $f_0, \ldots, f_{d-1}$ của một đa diện lồi và trả về tổng đan dấu của @eq:cell-euler-poincare.

1. Hãy kiểm tra nó trên năm khối Platon, đơn hình $d$ chiều, hình lập phương $d$ chiều và đa diện chéo $d$ chiều với $d \le 8$. Hình lập phương $d$ chiều có $f_k = 2^{d-k} \binom{d}{k}$, và đơn hình $d$ chiều có $f_k = \binom{d+1}{k+1}$.
2. Hãy kiểm tra nó trên các đa diện đều có số chiều $4$, với các số mặt $(24, 96, 96, 24)$, $(120, 720, 1200, 600)$ và $(600, 1200, 720, 120)$.
3. Hãy chứng minh công thức cho hình lập phương $d$ chiều và đơn hình $d$ chiều bằng định lý nhị thức.
:::

::: exercise exr:cell-cellular-proof {level=3}
Bài tập này hoàn tất @thm:cell-cellular-singular.

1. Cho $f \colon X \to Y$ là một ánh xạ tế bào. Hãy chứng tỏ rằng đẳng cấu $H^{\mathrm{CW}}_n \cong H_n$ giao hoán với các ánh xạ mà $f$ cảm sinh. Hãy kiểm tra từng đẳng cấu trong bốn đẳng cấu của chứng minh, với $X$ có số chiều bất kỳ, dùng phần 3 của @lem:cell-skeleta cho $H_n(X^{n+1}) \cong H_n(X)$.
2. Hãy chứng tỏ rằng phức tế bào của một phức Delta, với các ô là các đơn hình của nó, chính là phức xích đơn hình của nó trong Chương 6, sai khác dấu của các phần tử sinh.
:::

::: exercise exr:cell-antipodal-proof {level=3}
Bài tập này chứng minh phần 1 của @prop:cell-antipodal bằng các ô, quy nạp theo $n$. Cho $S^n$ cấu trúc với hai ô $e^k_+$ và $e^k_-$ trong mỗi số chiều $k \le n$, là các nửa mặt cầu trên và dưới mở của $S^k \subseteq S^n$. Đặt $\Phi_\pm(y) = (y, \pm \sqrt{1 - |y|^2})$ trên $D^k$.

1. Hãy chứng tỏ rằng cả hai ô có số chiều $k$ đều được dán bởi ánh xạ đồng nhất của $S^{k-1}$, nên $d(e^k_+) = d(e^k_-)$. Hãy chứng tỏ rằng $z_k = e^k_+ - e^k_-$ sinh ra các chu trình ở bậc $k$ với $k \ge 1$.
2. Hãy chứng tỏ rằng ánh xạ xuyên tâm đối $a$ là ánh xạ tế bào, và rằng $a \circ \Phi_+ = \Phi_- \circ (-\mathrm{id}_{D^k})$.
3. Hãy dùng giả thiết quy nạp $\deg a = (-1)^k$ trên $S^{k-1}$ để chứng tỏ rằng $a_k(e^k_+) = (-1)^k e^k_-$ và $a_k(e^k_-) = (-1)^k e^k_+$.
4. Hãy suy ra rằng $a$ tác động lên $z_n$ bằng $(-1)^{n+1}$, và kết luận.
:::

::: exercise exr:cell-lens {level=3}
Cho $L$ là không gian thấu kính của @prop:cw-lens, có số chiều $2 n - 1$.

1. Hãy dùng phần 3 của @prop:cw-lens để chứng tỏ rằng $d_{2k-1} = 0$ với $2 \le k \le n$. Hai nửa mặt cầu $u \le 0$ và $u \ge 0$ ánh xạ lên ô $(2k - 2)$ chiều, một trong hai sau phép quay $\rho$, và phép đối xứng $u \mapsto -u$ đổi chỗ chúng.
2. Hãy viết đồng điều của $L(m, r)$, và của không gian thấu kính có số chiều $5$ với $m = 3$.
3. Hãy chứng tỏ rằng $L(m, r)$ và $\mathbb{R}P^3$ có cùng đồng điều chỉ khi $m = 2$, và rằng $L(m, r)$ không bao giờ tương đương đồng luân với $S^3$.
:::

::: exercise exr:cell-free-action {level=3}
Cho $G$ là một nhóm tác động tự do lên $S^{2n}$ bằng các phép đồng phôi, tức là $g(x) \neq x$ với mọi $g \neq 1$ và mọi $x$.

1. Hãy chứng tỏ rằng $g \mapsto \deg g$ là một đồng cấu $G \to \{ \pm 1 \}$.
2. Hãy dùng phần 2 của @prop:cell-antipodal để chứng tỏ rằng đồng cấu này là đơn ánh. Hãy suy ra rằng $G$ có cấp $1$ hoặc $2$.
3. Nếu $G$ hữu hạn, tác động là một tác động không gian phủ và không gian quỹ đạo là một phức CW hữu hạn, hãy chứng tỏ lại rằng $|G| \le 2$ bằng @prop:cell-covering-euler và không gian quỹ đạo $S^{2n}/G$.
4. Hãy chứng tỏ rằng mọi nhóm cyclic hữu hạn tác động tự do lên $S^{2n-1}$.
:::

::: exercise exr:cell-hopf1927 {level=4 source=hopf1927}
Bài báo năm 1927 của Hopf mở rộng tổng chỉ số cho các trường vectơ trên các đa tạp có số chiều bất kỳ. Bài tập này kiểm tra một trường. Cho $n \ge 2$, và cho $\sigma \colon S^n \setminus \{ N \} \to \mathbb{R}^n$ là phép chiếu nổi từ cực bắc $N$.

1. Cho $e$ là một vectơ đơn vị của $\mathbb{R}^n$. Hãy chứng tỏ rằng trường $v = (d \sigma)^{-1} e$ trên $S^n \setminus \{ N \}$ mở rộng liên tục lên $S^n$ bằng $v(N) = 0$, và rằng $N$ là không điểm duy nhất của nó.
2. Gần $N$, hãy dùng bản đồ $w = x / |x|^2$, trong đó $x = \sigma(p)$. Hãy chứng tỏ rằng ở đó trường hướng theo phương của $e - 2 (u \cdot e) u$ tại điểm $w = t u$, với $u \in S^{n-1}$ và $t > 0$ nhỏ.
3. Đặt $g(u) = e - 2 (u \cdot e) u$ trên $S^{n-1}$. Hãy chứng tỏ rằng $g(u) = g(-u)$, rằng $-e$ có đúng hai nghịch ảnh $\pm e$, và rằng $g$ có bậc $\pm (1 + (-1)^n)$. Hãy dùng @eq:cell-symmetric và @prop:cell-antipodal.
4. Hãy kết luận rằng không điểm của $v$ có chỉ số $\pm \chi(S^n)$, phù hợp với định lý của Hopf, và so sánh với @fig:cell-hairy-ball khi $n = 2$.
:::

::: exercise exr:cell-whitehead1949 {level=4 source=whitehead1949}
Whitehead đặt tên cho các phức CW theo hai điều kiện trên một không gian được chia thành các ô. Bao đóng của mỗi ô chỉ gặp hữu hạn ô, đó là *tính hữu hạn bao đóng*. Một tập là đóng khi nó cắt mỗi ô đóng theo một tập đóng, đó là *tôpô yếu*.

1. Hãy chứng tỏ rằng một phức CW theo nghĩa của @def:cw-complex có cả hai tính chất. Hãy dùng @thm:cw-compact-finite và phần 3 của @lem:cw-topology.
2. Cho $Y$ là hợp của các đoạn thẳng từ $0$ đến các điểm $(1, 1/m)$ của $\mathbb{R}^2$ với $m \ge 1$, với tôpô con của $\mathbb{R}^2$. Hãy chia nó thành đỉnh $0$, các điểm đầu mút và các đoạn mở. Hãy chứng tỏ rằng nó hữu hạn bao đóng. Cho $B$ chứa điểm của đoạn thứ $m$ ở khoảng cách $1/m$ từ $0$, với mỗi $m$. Hãy chứng tỏ rằng $B$ cắt mỗi ô đóng theo một tập đóng, nhưng $B$ không đóng trong $Y$.
3. Hãy chia đĩa $D^2$ thành đĩa mở và các điểm của $S^1$, mỗi điểm là một ô $0$ chiều. Hãy chứng tỏ rằng tôpô yếu được thỏa mãn còn tính hữu hạn bao đóng thì không. Hãy chứng tỏ rằng $H_0$ của hợp các ô $0$ chiều là $\mathbb{Z}$, nên @lem:cell-skeleta không đúng với cách chia này.
:::

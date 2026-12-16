---
title: Lời giải
source: content/N3-real-analysis/08-contractions/solutions.md
source_hash: "def0c353"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmap-banach
1. Có, với $L = \tfrac12$, vì $|f(x) - f(y)| = \tfrac12 |x - y|$. Điểm bất động là $2$, và $f^n(0) = 2 - 2^{1-n}$.
2. Trên $[0, \tfrac13]$, ánh xạ có giá trị trong $[0, \tfrac19]$, và $|x^2 - y^2| = (x + y) |x - y| \le \tfrac23 |x - y|$. Vậy nó là một ánh xạ co với $L = \tfrac23$. Trên $[0, 1]$ thì không, vì nó có hai điểm bất động $0$ và $1$.
3. Theo @eq:cmap-distance-bound, khoảng cách không quá $10^{-3}/(1 - \tfrac12) = 2 \cdot 10^{-3}$.
:::

::: answer chk:cmap-linear
1. Ở đây $T^2 = 0$, nên chuỗi là $I + T$, với các hàng $(1, a)$ và $(0, 1)$. Nó hội tụ với mỗi $a$, và $(I - T)(I + T) = I - T^2 = I$.
2. Có: trong mỗi hàng, phần tử đường chéo $3$ lớn hơn tổng $2$ của các phần tử còn lại. Hằng số là $L = \tfrac23$.
3. Hiệu là $\sum_{k \ge 2} T^k$, với chuẩn không quá $\sum_{k \ge 2} 2^{-k} = \tfrac12$.
:::

::: answer chk:cmap-integral-equations
1. Ở đây $\lambda = \tfrac12$ và $|k| \le 1$ trên $[0, 1]^2$. Vậy $\lVert \lambda K \rVert \le \tfrac12$, và ánh xạ $f \mapsto x + \lambda K f$ là một ánh xạ co của không gian Banach $C[0, 1]$ với hằng số $\tfrac12$.
2. Các bước lặp là $f_1 = 1 + t$ và $f_2 = 1 + t + t^2/2$. Chúng là các tổng riêng của chuỗi hàm mũ, và nghiệm là $e^t$.
3. Bằng quy nạp, $V^n 1 = t^n/n!$, nên $\lVert V^n \rVert \ge 1/n!$. Cận @eq:cmap-volterra-bound với $M = 1$ cho $\lVert V^n \rVert \le 1/n!$, nên $\lVert V^n \rVert = 1/n!$.
:::

::: answer chk:cmap-picard
1. Vì $|\partial f/\partial y| = |t \cos y| \le 2$, định lý giá trị trung bình cho $L = 2$. Hàm $f$ liên tục, nên @thm:cmap-picard-lindelof cho đúng một nghiệm trên $[0, 2]$.
2. Với chuẩn max, nó không phải là ánh xạ co: với $y = 1$ và $z = 0$, $\Phi y - \Phi z = t$, có chuẩn bằng $3$. Với $\lVert \cdot \rVert_2$, nó là một ánh xạ co với hằng số $\tfrac12$, vì $K = 2 = 2L$.
3. Với $y = e^t$ trên $[0, 1]$, $e^{-t} y(t) = 1$, nên $\lVert y \rVert_1 = 1$. Với $y = t$ trên $[0, 2]$, giá trị lớn nhất của $t e^{-t}$ đạt tại $t = 1$, nên $\lVert y \rVert_1 = 1/e$.
:::

::: answer chk:cmap-parameters
1. Ánh xạ $f(x, \mu) = \tfrac12 \cos x + \mu$ là một ánh xạ co theo $x$ với $L = \tfrac12$, và $|f(x, \mu) - f(x, \nu)| = |\mu - \nu|$. Theo @prop:cmap-parameter với $M = 1$, $p$ là hàm Lipschitz với hằng số $1/(1 - \tfrac12) = 2$.
2. Ở đây $f = g$, nên $\varepsilon = 0$, và $L = 1$ vì $|\cos| \le 1$. @thm:cmap-dependence cho $|y(t) - z(t)| \le 10^{-3} e^5 \approx 0.148$.
3. Điều kiện 1 không thỏa mãn, vì không có $L < 1$ nào dùng được cho mọi $\mu$: với $\mu = 1$, ánh xạ là ánh xạ đồng nhất. Điểm bất động là $0$ khi $\mu < 1$, trong khi mỗi điểm đều bất động khi $\mu = 1$.
:::

::: answer chk:cmap-fractals
1. Điểm $1$ cách $\{ 0 \}$ một khoảng $1$, nên $d_H(\{ 0 \}, [0, 1]) = 1$. Tương tự, điểm $2$ cho $d_H([0, 1], [0, 2]) = 1$.
2. Đoạn $[0, 1]$, vì $[0, \tfrac12] \cup [\tfrac12, 1] = [0, 1]$ và tập hút là duy nhất.
3. Ánh xạ $\tfrac12 (x + v_i)$ giữ cố định đỉnh $v_i$. Cho $x \in F$. Khi đó $f_i^n(x) \in F$ với mỗi $n$, và $f_i^n(x) \to v_i$ theo @thm:cmap-banach. Vì $F$ đóng, $v_i \in F$.
:::

::: answer chk:cmap-beyond
1. Điều kiện thỏa mãn, vì $|f'(x)| = x/\sqrt{x^2 + 1} < 1$. Nhưng $f(10) = \sqrt{101} > 10$, nên $f$ không biến $[0, 10]$ vào chính nó.
2. Cho $f(x) = 4x^3 - 6x^2 + 3x$. Khi đó $f'(x) = 3(2x - 1)^2 \ge 0$, $f(0) = 0$ và $f(1) = 1$, nên $f$ biến $[0, 1]$ vào chính nó. Các điểm bất động của nó là các nghiệm của $2x(2x - 1)(x - 1)$, tức là $0$, $\tfrac12$ và $1$.
3. Không. Một phép quay đường tròn một góc không phải là bội của $2\pi$ không có điểm bất động.
:::

## Bài tập

::: solution exr:cmap-constants
1. Một ánh xạ co với $L = \tfrac12$, vì $|\sin x - \sin y| \le |x - y|$. Điểm bất động là $p \approx 1.4987$.
2. Trên $[0, \infty)$, $|f(x) - f(y)| = |x - y|/((1 + x)(1 + y))$, và tỉ số tiến tới $1$ khi $x, y \to 0$, nên không có $L < 1$ nào dùng được. Ánh xạ biến $[\tfrac12, 1]$ vào $[\tfrac12, \tfrac23]$, và ở đó tỉ số không quá $\tfrac49$. Điểm bất động là $(\sqrt5 - 1)/2 \approx 0.618$.
3. Một ánh xạ co với $L = \tfrac12$, vì $|f(x, y) - f(x', y')| = \max(|y - y'|/2, \, |x - x'|/3)$. Điểm bất động là nghiệm của $x = y/2$ và $y = x/3 + 1$, nên nó là $(\tfrac35, \tfrac65)$.
4. Trên $[1, \infty)$, $|\sqrt x - \sqrt y| = |x - y|/(\sqrt x + \sqrt y) \le \tfrac12 |x - y|$, và điểm bất động là $1$. Trên $[0, 1]$, ánh xạ có hai điểm bất động $0$ và $1$, nên nó không phải là ánh xạ co.
:::

::: solution exr:cmap-cosine
1. Các giá trị là $x_1 = 1$, $x_2 = 0.5403$, $x_3 = 0.8576$, $x_4 = 0.6543$ và $x_5 = 0.7935$.
2. Ở đây $d(x_0, x_1) = 1$ và $L = \sin 1 \approx 0.8415$. Cận $L^n/(1 - L) \le 10^{-6}$ cần $n \ge 90.7$, nên $n = 91$.
3. Cận $L \, |x_{n-1} - x_n|/(1 - L) \le 10^{-6}$ đúng lần đầu tiên với $n = 40$, với $x_{40} = 0.7390851$. Cận hậu nghiệm cần chưa đến một nửa số bước.
:::

::: solution exr:cmap-neumann-matrix
1. Với $k = 1$ đây là $T$. Nếu nó đúng với $k$, thì $T^{k+1} = T^k T$ có phần tử ở góc trên bên phải là $a^k b + k a^{k-1} b \, a = (k + 1) a^k b$.
2. Các tổng là $\sum a^k = 1/(1 - a)$ và $\sum k a^{k-1} b = b/(1 - a)^2$. Vậy tổng có các hàng $(1/(1 - a), \, b/(1 - a)^2)$ và $(0, 1/(1 - a))$. Tích của nó với $I - T$, ma trận có các hàng $(1 - a, -b)$ và $(0, 1 - a)$, là $I$.
3. Chuẩn ứng với chuẩn max là tổng hàng lớn nhất, $\tfrac12 + 4 > 1$. Nhưng $\lVert T^k \rVert = 2^{-k} + 8k \, 2^{-k}$, và chuỗi này hội tụ. Vậy giả thiết thứ nhất $\sum \lVert T^k \rVert < \infty$ thỏa mãn, và $(I - T)^{-1}$ có các hàng $(2, 16)$ và $(0, 2)$.
:::

::: solution exr:cmap-jacobi-practice
1. Tổng các phần tử còn lại của mỗi hàng, chia cho phần tử đường chéo, là $\tfrac24$, $\tfrac35$ và $\tfrac36$, nên $L = \tfrac35$.
2. Các bước cho $x_1 = (1.5, 1.6, 1.5)$, $x_2 = (0.725, 0.7, 0.7167)$ và $x_3 = (1.1458, 1.1683, 1.1458)$. Cận tiên nghiệm là $L^3 \cdot 1.6/(1 - L) = 0.864$, cận hậu nghiệm là $1.5 \cdot 0.4683 = 0.702$, và sai số thực là $0.168$.
3. Các bước cho $(1.5, 1.3, 0.8167)$, $(0.9708, 1.0792, 0.9785)$ và $(0.9856, 1.0115, 0.9986)$, với sai số $0.0144$.
4. Cho bước lặp biến $x$ thành $u$ và $x'$ thành $u'$, và đặt $e = x - x'$ và $e' = u - u'$. Khi đó $a_{ii} e'_i = -\sum_{j < i} a_{ij} e'_j - \sum_{j > i} a_{ij} e_j$. Giả sử $|e'_j| \le L \lVert e \rVert$ với $j < i$. Vì $L < 1$, mỗi số hạng không quá $|a_{ij}| \, \lVert e \rVert$, nên $|e'_i| \le \lVert e \rVert \sum_{j \ne i} |a_{ij}|/|a_{ii}| \le L \lVert e \rVert$. Bằng quy nạp theo $i$, $\lVert e' \rVert \le L \lVert e \rVert$.
:::

::: solution exr:cmap-a-posteriori
1. Theo bất đẳng thức tam giác, $d(x_n, x_{n+1}) \le d(x_n, p) + d(p, f(x_n)) \le (1 + L) \, d(x_n, p)$.
2. Bằng quy nạp, $d(x_{n-1}, x_n) \le L^{n-1} d(x_0, x_1)$. Nhân với $L/(1 - L)$.
3. Ở đây $p = 0$ và $d(x_n, p) = L^n$. Cận tiên nghiệm là $L^n (1 - L)/(1 - L) = L^n$, và cận hậu nghiệm là $L (L^{n-1} - L^n)/(1 - L) = L^n$. Cả hai đều chính xác. Cận dưới của phần 1 là $L^n (1 - L)/(1 + L)$, nhỏ hơn.
:::

::: solution exr:cmap-volterra-sine
1. Đặt $V f(t) = \int_0^t (t - s) f(s) \, ds$. Với $f(s) = s^k$, $V f(t) = t^{k+2}/((k + 1)(k + 2))$. Vậy $f_1 = t$, $f_2 = t - t^3/6$ và $f_3 = t - t^3/6 + t^5/120$.
2. Các bước lặp là các tổng riêng của chuỗi của $\sin t$. Tích phân từng phần cho $\int_0^t (t - s) \sin s \, ds = t - \sin t$, nên $f = \sin$ là nghiệm của phương trình. Theo @thm:cmap-volterra, đó là nghiệm duy nhất.
3. Đạo hàm của $\int_0^t (t - s) f(s) \, ds$ là $\int_0^t f(s) \, ds$, theo @thm:ftc-first. Vậy một nghiệm thỏa mãn $f(0) = 0$, $f'(t) = 1 - \int_0^t f$ và $f'' = -f$. Ngược lại, nếu $f'' = -f$ với các giá trị ban đầu này, thì $f' = 1 - \int_0^t f$, và lấy tích phân thêm một lần nữa, với phép tích phân từng phần ở trên, cho phương trình.
:::

::: solution exr:cmap-segment-square
1. Mỗi điểm của $S$ nằm trong $Q$, và điểm $(x, 1)$ cách $S$ một khoảng $1$, nên $d_H(S, Q) = 1$. Các đỉnh $(0, 1)$ và $(1, 1)$ cách $S$ một khoảng $1$, và mỗi điểm của $S$ cách một đỉnh không quá $\tfrac12$, nên $d_H(S, V) = 1$. Tâm của $Q$ cách $V$ một khoảng $\sqrt2/2$, và không điểm nào của $Q$ ở xa hơn, nên $d_H(V, Q) = \sqrt2/2$.
2. Tâm cách biên một khoảng $\tfrac12$, và không điểm nào ở xa hơn. Vậy khoảng cách là $\tfrac12$.
3. Đặt $\delta = d_H(A, B)$. Khi đó $d(a, B) \le \delta$ với mỗi $a \in A$, nên $A \subseteq B_\delta$, và tương tự $B \subseteq A_\delta$. Nếu $A \subseteq B_\varepsilon$ và $B \subseteq A_\varepsilon$, thì mỗi $d(a, B)$ và mỗi $d(b, A)$ không quá $\varepsilon$, nên $\delta \le \varepsilon$.
:::

::: solution exr:cmap-no-fixed-point
1. Với $x \ge 1$, $f(x) > x \ge 1$. Ngoài ra $f(x) - f(y) = (x - y)(1 - 1/(xy))$. Với $x \ne y$ trong $X$, $xy > 1$, nên thừa số nằm trong $(0, 1)$.
2. Một điểm bất động phải thỏa mãn $1/x = 0$. Tỉ số $1 - 1/(xy)$ tiến tới $1$ khi $x, y \to \infty$, nên $f$ không có hằng số co $L < 1$ như @thm:cmap-banach đòi hỏi. Không gian $X$ đầy đủ nhưng không compact, nên @prop:cmap-edelstein cũng không áp dụng được.
3. Ở đây $x_{n+1}^2 = x_n^2 + 2 + 1/x_n^2 \ge x_n^2 + 2$, và $x_0^2 = 1$. Bằng quy nạp, $x_n^2 \ge 2n + 1$.
:::

::: solution exr:cmap-grid-constant
1. Đặt $c = e^{K t_{j-1}}$ và $u = Kh$. Công thức hình thang cho $\tfrac{h}{2} c (1 + e^u)$, và tích phân là $c (e^u - 1)/K$. Tỉ số là $\tfrac{u}{2} (e^u + 1)/(e^u - 1) = \tfrac{u}{2} \coth(\tfrac{u}{2})$, và $u/2 = Lh$.
2. Đặt $\delta = \lVert y - y' \rVert_K$, nên $|y_j - y'_j| \le \delta e^{K(t_j - a)}$. Theo @eq:cmap-lipschitz,
$$ |z_i - z'_i| \le L \delta \sum_{j=1}^{i} \tfrac{h}{2} \big( e^{K(t_{j-1} - a)} + e^{K(t_j - a)} \big) = L \delta \, Lh \coth(Lh) \, \frac{e^{K(t_i - a)} - 1}{K} , $$
theo phần 1 trên mỗi ô. Nhân với $e^{-K(t_i - a)}$ và dùng $L/K = \tfrac12$.
3. Khi $x \to 0$, $x \coth x = x \cosh x/\sinh x \to 1$, nên $q \to \tfrac12$. Hàm $x \coth x$ tăng trên $(0, \infty)$, và $\tfrac12 \coth \tfrac12 \approx 1.082$. Vậy $q \le 0.541$ khi $Lh \le \tfrac12$.
:::

::: solution exr:cmap-ode-dependence
1. Tập $[a, b] \times P$ compact, và ánh xạ $(t, \mu) \mapsto f(t, y(t), \mu)$ liên tục trên nó, nên nó liên tục đều. Vậy với $\varepsilon > 0$ có một $\delta > 0$ với $|f(t, y(t), \mu) - f(t, y(t), \nu)| \le \varepsilon$ với mọi $t$ khi $d(\mu, \nu) < \delta$. Khi đó $\lVert \Phi_\mu y - \Phi_\nu y \rVert_\infty \le (b - a) \varepsilon$.
2. Cho $X = C([a, b], \mathbb{R}^n)$ với chuẩn $\lVert \cdot \rVert_K$, $K = 2L$. Theo chứng minh của @thm:cmap-picard-lindelof, mỗi $\Phi_\mu$ là một ánh xạ co với hằng số $\tfrac12$. Vì $\lVert \cdot \rVert_K \le \lVert \cdot \rVert_\infty$, phần 1 cho điều kiện 2 của @prop:cmap-parameter. Vậy $\mu \mapsto y_\mu$ liên tục theo $\lVert \cdot \rVert_K$, và theo @eq:cmap-weighted-equivalent cũng liên tục theo chuẩn max.
3. Hiệu $f(t, x, \mu) - f(t, x, \nu) = (\mu - \nu) x$ không bị chặn theo $x$, nên không có $\varepsilon$ nào. Các nghiệm là $e^{\mu t}$, và theo định lý giá trị trung bình theo $\mu$, $|e^{\mu t} - e^{\nu t}| \le |\mu - \nu| \, t e^t$.
:::

::: solution exr:cmap-ifs-compute
1. Gói `examples/N3/ifs` chứa cả hai thuật toán, với tam giác Sierpiński và cây dương xỉ Barnsley.
2. Từ cả lưới $2^k \times 2^k$ điểm ảnh, phép lặp dừng tại $3^k$ điểm ảnh: $27$ sau $4$ bước với $k = 3$, $729$ sau $7$ bước với $k = 6$ và $6561$ sau $9$ bước với $k = 8$. Từ một điểm ảnh ở một góc, trên lưới với $k = 6$, nó kết thúc tại cùng $729$ điểm ảnh đó.
3. Với $100000$ điểm của trò chơi hỗn loạn, trong đó $20$ điểm đầu tiên bị bỏ đi, các điểm đánh dấu $8521$ điểm ảnh. Phép lặp trên các tập từ các điểm ảnh này dừng sau $17$ bước tại $8980$ điểm ảnh. Trò chơi hỗn loạn hiếm khi ghé qua các phần mảnh của cây dương xỉ, và phép lặp trên các tập lấp đầy chúng.
:::

::: solution exr:cmap-lean
Các biến khai báo một không gian mêtric đầy đủ không rỗng $X$.

```lean
open Function

variable {X : Type*} [MetricSpace X] [CompleteSpace X] [Nonempty X]
  {K : NNReal} {f : X → X}

example (hf : ContractingWith K f) : IsFixedPt f (ContractingWith.fixedPoint f hf) :=
  hf.fixedPoint_isFixedPt

example (hf : ContractingWith K f) {x : X} (hx : IsFixedPt f x) :
    x = ContractingWith.fixedPoint f hf :=
  hf.fixedPoint_unique hx

example (hf : ContractingWith K f) (x : X) (n : ℕ) :
    dist (f^[n] x) (ContractingWith.fixedPoint f hf) ≤ dist x (f x) * (K : ℝ) ^ n / (1 - K) :=
  hf.apriori_dist_iterate_fixedPoint_le x n

example [CompleteSpace (Set.Icc (0 : ℝ) 1)] [Nonempty (Set.Icc (0 : ℝ) 1)]
    (g : Set.Icc (0 : ℝ) 1 → Set.Icc (0 : ℝ) 1) (hg : ∀ x, (g x : ℝ) = Real.cos x)
    (hc : ContractingWith K g) :
    ∃! p : Set.Icc (0 : ℝ) 1, Real.cos p = p := by
  refine ⟨ContractingWith.fixedPoint g hc, ?_, fun q hq => ?_⟩
  · rw [← hg]
    exact congrArg Subtype.val hc.fixedPoint_isFixedPt
  · exact hc.fixedPoint_unique (Subtype.ext ((hg q).trans hq))

example {R : Type*} [NormedRing R] [CompleteSpace R] (x : R) (h : ‖x‖ < 1) :
    (1 - x) * ∑' k : ℕ, x ^ k = 1 :=
  mul_neg_geom_series x h
```

Tập $[0, 1]$ đóng trong $\mathbb{R}$, nên kiểu con là đầy đủ, và nó không rỗng. Ví dụ nhận hai sự kiện này như các đối số instance, và `isClosed_Icc.completeSpace_coe` chứng minh sự kiện thứ nhất. Hằng số $K = \sin 1$ đến từ định lý giá trị trung bình, như trong @exr:cmap-cosine.
:::

::: solution exr:cmap-power-contraction
1. Đặt $g = f^m$ và cho $p$ là điểm bất động của nó. Khi đó $g(f(p)) = f(g(p)) = f(p)$, nên $f(p)$ là một điểm bất động của $g$, và $f(p) = p$. Mỗi điểm bất động của $f$ là một điểm bất động của $g$, nên $p$ là điểm bất động duy nhất.
2. Với $r = 0, \dots, m - 1$, dãy $f^{km + r}(x_0) = g^k(f^r(x_0))$ tiến tới $p$ khi $k \to \infty$. $m$ dãy này gộp lại chứa mọi bước lặp, nên $f^n(x_0) \to p$.
3. Bằng quy nạp theo $k$, $|\Phi^k y(t) - \Phi^k z(t)| \le \dfrac{L^k (t - a)^k}{k!} \lVert y - z \rVert_\infty$. Bước từ $k$ sang $k + 1$ đưa cận này vào @eq:cmap-picard-difference rồi lấy tích phân. Vì $c^m/m! \to 0$, ánh xạ $\Phi^m$ là một ánh xạ co với một $m$ nào đó, và phần 1 và 2 cho định lý.
:::

::: solution exr:cmap-attractor-points
1. Hợp thành của $k$ ánh xạ với các hằng số $L_i \le L$ có hằng số $L^k$. Ánh xạ $f_w$ biến $F$ vào $F$, và $F$ đầy đủ, nên $f_w$ có một điểm bất động trong $F$. Theo tính duy nhất, đó là điểm bất động $p_w$ trong $X$.
2. Vì $F = H^k(F)$, $F$ là hợp của các tập $f_w(F)$ theo các từ có độ dài $k$. Mỗi $f_w$ nhân khoảng cách với một số không quá $L^k$.
3. Mọi $p_w$ nằm trong tập đóng $F$, nên bao đóng của chúng nằm trong $F$. Cho $x \in F$ và $k \ge 1$. Theo phần 2, $x \in f_w(F)$ với một từ $w$ có độ dài $k$. Ngoài ra $p_w = f_w(p_w) \in f_w(F)$, nên $d(x, p_w) \le L^k \operatorname{diam} F$. Số này tiến tới $0$.
4. Với từ $d_1 \cdots d_k$ gồm các chữ số $0$ và $1$, $f_w(x) = 0.d_1 \cdots d_k + 2^{-k} x$ trong cơ số $2$. Vậy $p_w$ là số có các chữ số nhị phân lặp lại $d_1 \cdots d_k$ mãi mãi. Các số này trù mật trong tập hút $[0, 1]$.
:::

::: solution exr:cmap-cantor-ifs
1. Ánh xạ $f_1$ dời các chữ số tam phân sang phải một vị trí và đặt $0$ ở đầu, còn $f_2$ đặt $2$ ở đầu. Vậy $f_1(C) \cup f_2(C)$ là tập các số có mọi chữ số bằng $0$ hoặc $2$, chính là $C$ theo @prop:cpt-cantor-digits. Vì tập hút là duy nhất, nó là $C$.
2. Bước @eq:cpt-cantor-step nói rằng $C_{n+1} = H(C_n)$, và $C_0 = [0, 1]$. @thm:cmap-hutchinson cho $d_H(C_n, C) \le 3^{-n} d_H([0, 1], C)$, và $d_H([0, 1], C) = \tfrac16$. Điều này cho $\tfrac16 3^{-n}$, tốt hơn cận $\tfrac12 3^{-n}$ của @ex:cmap-hausdorff-cantor.
3. Tập hút là tập các số $\sum_k a_k 4^{-k}$ với mỗi $a_k \in \{ 0, 3 \}$, như trong phần 1. Đó là tập $D$ của @exr:cpt-box-dimension, vì bước từ $D_n$ sang $D_{n+1}$ là toán tử $H$ của hệ này.
:::

::: solution exr:cmap-edelstein-iterates
1. Nếu $x_n \ne p$, thì $d(x_{n+1}, p) = d(f(x_n), f(p)) < d(x_n, p)$. Nếu $x_n = p$, mọi số hạng về sau bằng $0$.
2. Không gian compact, nên một dãy con $x_{n_k}$ hội tụ về một $q$ nào đó. Khi đó $d(q, p) = \lim d(x_{n_k}, p) = r$. Ánh xạ $f$ liên tục, nên $x_{n_k + 1} \to f(q)$, và $d(f(q), p) = \lim d(x_{n_k + 1}, p) = r$.
3. Nếu $r > 0$, thì $q \ne p$, và $d(f(q), p) = d(f(q), f(p)) < d(q, p) = r$. Điều này mâu thuẫn với phần 2, nên $r = 0$.
4. Theo định lý giá trị trung bình, $(\sin x - \sin y)/(x - y) = \cos \xi$ với một $\xi$ nằm giữa $x$ và $y$. Khi $x, y \to 0$, tỉ số này tiến tới $1$.
:::

::: solution exr:cmap-bielecki
1. Cho $|f| \le R$. Hàm $k$ liên tục đều trên tập compact $\Delta \times [-R, R]$. Với $t < t'$,
$$ Ff(t') - Ff(t) = g(t') - g(t) + \int_a^t \big( k(t', s, f(s)) - k(t, s, f(s)) \big) ds + \int_t^{t'} k(t', s, f(s)) \, ds , $$
và mỗi số hạng nhỏ khi $t' - t$ nhỏ.
2. Đặt $\delta = \lVert f - h \rVert_K$. Khi đó
$$ |Ff(t) - Fh(t)| \le L \int_a^t |f(s) - h(s)| \, ds \le L \delta \int_a^t e^{K(s - a)} \, ds \le \frac{L}{K} \delta e^{K(t - a)} . $$
Vậy $\lVert Ff - Fh \rVert_K \le \tfrac12 \delta$. Không gian $C[a, b]$ với $\lVert \cdot \rVert_K$ là đầy đủ, và @thm:cmap-banach cho đúng một nghiệm.
3. Ở đây $k(t, s, u) = e^{s - t} \arctan u$ và $g(t) = t$. Vì $|\arctan u - \arctan v| \le |u - v|$ và $e^{s - t} \le 1$ trên $\Delta$, phần 2 áp dụng được với $L = 1$.
4. Lấy $g = y_0$ và $k(t, s, u) = f(s, u)$, không phụ thuộc vào $t$. Khi đó phương trình là @eq:cmap-ivp-integral.
:::

::: solution exr:cmap-self-similar
1. Hàm $\varphi(s) = \sum r_i^s$ liên tục và giảm ngặt trên $[0, \infty)$, với $\varphi(0) = m \ge 1$ và $\varphi(s) \to 0$. Vậy nó nhận giá trị $1$ tại đúng một điểm.
2. Với tập Cantor, $2 \cdot 3^{-s} = 1$ cho $s = \log 2/\log 3 \approx 0.631$. Với tam giác Sierpiński, $3 \cdot 2^{-s} = 1$ cho $s = \log 3/\log 2 \approx 1.585$. Với đường cong Koch, $s = \log 4/\log 3 \approx 1.262$. Với các tỉ số $\tfrac12$ và $\tfrac14$, đặt $u = 2^{-s}$. Khi đó $u + u^2 = 1$, nên $u = (\sqrt5 - 1)/2$ và $s = \log((1 + \sqrt5)/2)/\log 2 \approx 0.694$.
3. $3^k$ tam giác $f_w(T)$ theo các từ có độ dài $k$ phủ $F$, trong đó $T$ là tam giác có ba đỉnh đã cho. Mỗi tam giác nằm trong một hình vuông cạnh $2^{-k}$, nên $N(2^{-k}) \le 3^k$. $3^k$ điểm $f_w(0)$ nằm trong $F$ và là các điểm phân biệt của lưới các bội của $2^{-k}$. Một hình vuông cạnh $2^{-k}$ chứa không quá $4$ điểm của lưới này, nên $N(2^{-k}) \ge 3^k/4$. Khi đó $\log N(2^{-k})/\log 2^k \to \log 3/\log 2$, và lập luận của @exr:cpt-box-dimension mở rộng điều này cho mọi $s \to 0$.
4. Ở đây $3 \cdot 2^{-s} = 1$, nên $s = \log 3/\log 2 > 1$. Tập hút là $[0, 1]$, vì $H([0, 1]) = [0, \tfrac12] \cup [\tfrac14, \tfrac34] \cup [\tfrac12, 1] = [0, 1]$, và số chiều đếm hộp của nó bằng $1$. Các ảnh chồng lên nhau, nên các bản sao đếm một số điểm nhiều hơn một lần. Hutchinson đã chứng minh rằng hai số chiều trùng nhau khi có một tập mở $U$ mà các ảnh $f_i(U)$ rời nhau và nằm trong $U$ [@hutchinson1981].
:::

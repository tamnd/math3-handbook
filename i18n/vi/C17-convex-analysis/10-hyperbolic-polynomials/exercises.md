---
title: "Bài tập"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/exercises.md
source_hash: "c6078a1b"
translator: agent
reviewed_by: ""
---

::: exercise exr:hpbl-quadratic {level=1}
Cho $Q \in \mathbb{S}^n$, $q(x) = x^{\mathsf T} Q x$ và $q(e) > 0$. Chứng minh rằng $q$ hyperbolic theo hướng $e$ khi và chỉ khi $(x^{\mathsf T} Q e)^2 \ge q(x) \, q(e)$ với mọi $x \in \mathbb{R}^n$. Tìm hai trị riêng của $x$.
:::

::: exercise exr:hpbl-eigen {level=1}
Cho $x = (3, 1, 0)$. Tìm các trị riêng của $x$ với $e_3$, $e_2$ và $e_1$ trên $\mathbb{R}^3$ theo hướng $\mathbf{1}$, và kiểm tra tính xen kẽ của @prop:hpbl-derivative.
:::

::: exercise exr:hpbl-intersection {level=1}
Cho $p$ và $q$ hyperbolic theo hướng $e$ trên $\mathbb{R}^n$, cả hai đều có bậc $\ge 1$. Chứng minh rằng $p q$ hyperbolic theo hướng $e$, và $\Lambda_+(p q, e) = \Lambda_+(p, e) \cap \Lambda_+(q, e)$.
:::

::: exercise exr:hpbl-curves {level=1}
Những đa thức nào sau đây trên $\mathbb{R}^3$ hyperbolic theo hướng đã cho? Vẽ tập không điểm trong mặt phẳng $x = 1$ với hai đa thức đầu và trong mặt phẳng $y + z = 2$ với đa thức thứ ba.

1. $x (x^2 - y^2 - z^2)$ theo hướng $(1, 0, 0)$.
2. $x^2 - 2 y^2 + z^2$ theo hướng $(1, 0, 0)$.
3. $y z - x^2$ theo hướng $(0, 1, 1)$.
:::

::: exercise exr:hpbl-signature {level=2}
Cho $Q \in \mathbb{S}^n$, $q(x) = x^{\mathsf T} Q x$ và $q(e) > 0$. Chứng minh rằng $q$ hyperbolic theo hướng $e$ khi và chỉ khi $Q$ có đúng một trị riêng dương. Gợi ý: dùng @exr:hpbl-quadratic, và so sánh số chiều của các không gian con mà trên đó $q > 0$ và $q \le 0$.
:::

::: exercise exr:hpbl-product {level=2}
Cho $p$ hyperbolic theo hướng $e$ trên $\mathbb{R}^n$ và $q$ hyperbolic theo hướng $f$ trên $\mathbb{R}^k$. Chứng minh rằng $r(x, y) = p(x) q(y)$ hyperbolic theo hướng $(e, f)$ trên $\mathbb{R}^{n+k}$, rằng $\lambda(x, y)$ gồm các thành phần của $\lambda(x)$ và $\lambda(y)$, và rằng $\Lambda_+(r, (e, f)) = \Lambda_+(p, e) \times \Lambda_+(q, f)$.
:::

::: exercise exr:hpbl-monotone {level=2}
Cho $p$ hyperbolic theo hướng $e$, bậc $m$, và cho $y \in \Lambda_+$. Chứng minh rằng $\sigma_k(x + y) \ge \sigma_k(x)$ với mọi $x$ và $1 \le k \le m$. Gợi ý: một hàm lồi $g$ với $g(s x) = s g(x)$ khi $s \ge 0$ thỏa mãn $g(x) \le g(x + y) + g(-y)$.
:::

::: exercise exr:hpbl-newton {level=2}
Cho $u \in \mathbb{R}^m$ và $\varepsilon_k = E_k(u) / \binom{m}{k}$. Chứng minh các bất đẳng thức Newton $\varepsilon_k^2 \ge \varepsilon_{k-1} \varepsilon_{k+1}$ với $1 \le k \le m - 1$. Gợi ý: đa thức $g(t) = \prod_i (t + u_i)$ chỉ có nghiệm thực; lấy đạo hàm $m - k - 1$ lần, đảo ngược thứ tự các hệ số, rồi lấy đạo hàm thêm $k - 1$ lần.
:::

::: exercise exr:hpbl-sturm {level=2 compute=true}
Với một đa thức thực $f$, *dãy Sturm* là $f_0 = f$, $f_1 = f'$ và $f_{i+1} = -(\text{phần dư của } f_{i-1} \text{ chia cho } f_i)$, cho tới khi phần dư bằng không. Định lý Sturm nói rằng số nghiệm thực phân biệt của $f$ là $V(-\infty) - V(+\infty)$, trong đó $V$ đếm số lần đổi dấu trong dãy.

1. Bằng tay, đếm theo cách này số nghiệm thực của $t^4 - 1$ và của $e_2((1, 2, 3) - t \mathbf{1})$.
2. Với các chương trình trong `examples/C17/hyperbolic/`, kiểm tra rằng $t \mapsto e_3(x - t \mathbf{1})$ có ba nghiệm thực, tính cả bội, tại 1000 điểm nguyên ngẫu nhiên $x \in \mathbb{Z}^5$.
3. Kiểm tra rằng $t \mapsto q(x - t (0, 0, 1))$ có ít hơn bốn nghiệm thực tại $x = (1, 0, 0)$ với $q = x_3^4 - x_1^4 - x_2^4$.
:::

::: exercise exr:hpbl-minkowski {level=2}
Cho $X \succ 0$ và $Y \succeq 0$ trong $\mathbb{S}^d$. Chứng minh rằng $\det(X + Y)^{1/d} = \det(X)^{1/d} + \det(Y)^{1/d}$ khi và chỉ khi $Y = c X$ với một $c \ge 0$ nào đó.
:::

::: exercise exr:hpbl-rank-one {level=2}
Chứng minh rằng $\det(D + u v^{\mathsf T}) = \det(D) (1 + v^{\mathsf T} D^{-1} u)$ với $D$ khả nghịch và các vectơ $u, v$. Dùng nó để chứng minh lại @prop:hpbl-elementary-determinant khi mọi $x_i \ne 0$, rồi với mọi $x$.
:::

::: exercise exr:hpbl-lineality {level=3 source=garding1959}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$, và cho $L = \{ v : \lambda(v) = 0 \}$. Chứng minh rằng $v \in L$ khi và chỉ khi $p(x + s v) = p(x)$ với mọi $x \in \mathbb{R}^n$ và $s \in \mathbb{R}$. Suy ra $L$ là một không gian con tuyến tính và $\Lambda_+ + L = \Lambda_+$. Gợi ý: với $x \in \Lambda_{++}$, dùng @eq:hpbl-line và @rem:hpbl-lines theo hướng $x$.
:::

::: exercise exr:hpbl-derivative-sdp {level=3}
Cho $p = \det$ trên $\mathbb{S}^3$ và $e = I$. Chứng minh rằng $\Lambda_+(D_I p, I) = \{ X : \operatorname{tr} X \ge \lVert X \rVert_F \}$, trong đó $\lVert X \rVert_F^2 = \operatorname{tr}(X^2)$. Vậy nón đạo hàm này là một nón Lorentz. Hãy đưa ra một điểm của nó nằm ngoài $\mathbb{S}^3_+$.
:::

::: exercise exr:hpbl-permanent {level=3 source=gurvits2008}
Cho $A$ là một ma trận ngẫu nhiên kép cỡ $3 \times 3$ có các phần tử dương, và $p(x) = \prod_{i=1}^3 (a_{i1} x_1 + a_{i2} x_2 + a_{i3} x_3)$. Đi theo chứng minh của Gurvits cho cận van der Waerden $\operatorname{per} A \ge 3!/3^3 = \frac29$ trong trường hợp này.

1. Chứng minh rằng $\operatorname{per} A = \partial_1 \partial_2 \partial_3 p$ và $p(x) \ge x_1 x_2 x_3$ với $x \in \mathbb{R}^3_+$. Gợi ý: $\log$ là hàm lõm.
2. Cho $b_i > 0$, $a_i \ge 0$ và $R(t) = \prod_{i=1}^3 (b_i + a_i t) \ge c t$ với mọi $t > 0$. Chứng minh rằng $R'(0) \ge \frac49 c$. Gợi ý: so sánh $R$ với $R(0) (1 + s t / 3)^3$, trong đó $s = R'(0)/R(0)$.
3. Cho $r = \partial_3 p$. Chứng minh rằng $r$ hyperbolic theo hướng $\mathbf{1}$. Gợi ý: $(0, 0, 1) \in \Lambda_{++}(p, \mathbf{1})$; dùng @prop:hpbl-derivative, @prop:hpbl-nested và @thm:hpbl-garding.
4. Cho $q(x_1, x_2) = r(x_1, x_2, 0) = \alpha x_1^2 + \beta x_1 x_2 + \gamma x_2^2$. Chứng minh rằng $\beta = \operatorname{per} A$, rằng $\beta^2 \ge 4 \alpha \gamma$ theo @exr:hpbl-signature, và rằng $q(x_1, x_2) \ge \frac49 x_1 x_2$ với $x_1, x_2 > 0$. Kết luận.
:::

::: exercise exr:hpbl-mixed {level=3 source=garding1959}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. *Dạng phân cực* của nó là $P(x^1, \dots, x^m) = \frac{1}{m!} \partial_{s_1} \cdots \partial_{s_m} p(s_1 x^1 + \dots + s_m x^m)$. Chứng minh bất đẳng thức Gårding: với $x^1, \dots, x^m \in \Lambda_{++}$,
$$ P(x^1, \dots, x^m) \ge p(x^1)^{1/m} \cdots p(x^m)^{1/m} . $$
Gợi ý: chứng minh $\frac1m D_a p(y) \ge p(a)^{1/m} p(y)^{(m-1)/m}$ với $a, y \in \Lambda_{++}$, và dùng quy nạp theo $m$ với $q = \frac1m D_{x^1} p$.
:::

::: exercise exr:hpbl-branden {level=4 source=branden2011}
Bài tập này chứng minh khẳng định thứ hai của @thm:hpbl-branden. Cho $M$ là một matroid hạng $r$ trên $\{ 1, \dots, n \}$ với hàm hạng $r_M$ và đa thức sinh theo cơ sở $h_M(x) = \sum_B \prod_{i \in B} x_i$. Viết $\mathbf{1}_S = \sum_{i \in S} \delta_i$ và $\mathbf{1} = (1, \dots, 1)$.

1. Cho $G \succ 0$ và $B \succeq 0$ là các ma trận Hermite cỡ $d \times d$. Chứng minh rằng $t \mapsto \det(G + t B)$ có bậc $\operatorname{rank} B$.
2. Chứng minh rằng $t \mapsto h_M(\mathbf{1} + t \mathbf{1}_S)$ có bậc $r_M(S)$.
3. Giả sử $h_M^N = \det(\sum_i x_i B_i)$ với các ma trận Hermite $B_i \succeq 0$ và $\sum_i B_i \succ 0$. Chứng minh rằng $N r_M(S) = \dim \sum_{i \in S} \operatorname{range} B_i$ với mọi $S$.
4. Chứng minh bất đẳng thức Ingleton cho các không gian con $A, B, C, D$ của một không gian vectơ, trong đó $\dim(A + B)$ được viết là $d(AB)$, và tương tự:
$$ d(A) + d(B) + d(ABC) + d(ABD) + d(CD) \le d(AB) + d(AC) + d(AD) + d(BC) + d(BD) . $$
5. Cho $f^N = \det(I + \sum_i x_i A_i)$ với các ma trận Hermite $A_i$, trong đó $f$ là đa thức của @thm:hpbl-branden. Chứng minh rằng $A_i \succeq 0$, rằng $\sum_i A_i$ là một phép chiếu trực giao có hạng $4 N$, và rằng $h_{V_8}^N$ có một biểu diễn như trong phần 3. Gợi ý: đặt $x = t \delta_i$ và $x = t \mathbf{1}$.
6. Trong matroid Vámos $V_8$ hạng 4, các cặp $S_1 = \{ 5, 6 \}$, $S_2 = \{ 7, 8 \}$, $S_3 = \{ 1, 4 \}$, $S_4 = \{ 2, 3 \}$ có hạng 2. Các hợp $S_1 \cup S_2$ và $S_i \cup S_j \cup S_k$ có hạng 4, và các hợp khác của hai cặp có hạng 3. Kết luận. Gợi ý: trong phần 4, cho $A, B, C, D$ ứng với $S_3, S_4, S_1, S_2$, theo thứ tự này.
:::

::: exercise exr:hpbl-lean {level=2 lean=true}
Trong Lean với Mathlib, một ma trận đối xứng thực là `X : Matrix n n ℝ` với `X.IsHermitian`, và `X.charpoly` là $\det(t I - X)$. Chứng minh rằng mọi nghiệm phức của đa thức đặc trưng đều là thực, nên $\det$ hyperbolic theo hướng $I$. Gợi ý: `Matrix.IsHermitian.charpoly_eq`.
```lean
theorem hpbl_det_hyperbolic {n : Type*} [Fintype n] [DecidableEq n]
    (X : Matrix n n ℝ) (hX : X.IsHermitian) (z : ℂ)
    (hz : (X.charpoly.map (algebraMap ℝ ℂ)).IsRoot z) : z.im = 0
```
:::

## Cùng trao đổi

- Một đa thức là hyperbolic khi mỗi đường thẳng theo một hướng cắt tập không điểm của nó tại đủ số điểm. Những sự kiện nào khác trong chương này là các phát biểu về đường thẳng?
- Định lý Gårding thu được tính lồi từ một phép đếm nghiệm. Ở đâu khác việc đếm nghiệm trong một nửa mặt phẳng cho ta hình học?
- Hàm chắn $-\log p$ có tham số $m$, bằng bậc. Vì sao một đa thức bậc nhỏ hơn cho cùng một nón có thể cho một phương pháp nhanh hơn?
- Giả thuyết Lax tổng quát hỏi liệu các quy hoạch hyperbolic có phải là các quy hoạch nửa xác định trá hình hay không. Điều gì sẽ thay đổi trong thực tế nếu câu trả lời là có, và nếu là không?

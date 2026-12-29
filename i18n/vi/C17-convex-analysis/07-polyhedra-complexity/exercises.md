---
title: "Bài tập"
source: content/C17-convex-analysis/07-polyhedra-complexity/exercises.md
source_hash: "328525bc"
translator: agent
reviewed_by: ""
---

::: exercise exr:lpcx-triangle-faces {level=1}
Cho $T$ là tam giác cho bởi các hàng $-x_1 \le 0$, $-x_2 \le 0$ và $x_1 + x_2 \le 1$.

1. Liệt kê các mặt của $T$. Với mỗi mặt khác rỗng $F$, tìm một vectơ $c$ có tập các điểm cực tiểu trên $T$ là $F$, và tìm $I(F)$.
2. Kiểm tra phần (3) của @prop:lpcx-faces cho mỗi mặt khác rỗng.
3. Tìm mọi $c$ sao cho $0$ là điểm cực tiểu duy nhất của $c^{\mathsf T} x$ trên $T$.
:::

::: exercise exr:lpcx-partition {level=1}
Cực đại hóa $x_1$ trên tập của @ex:lpcx-volume-program, với các biến bù $w$ và các giá $p$ của ví dụ đó.

1. Tìm mọi điểm tối ưu $x$ và mọi giá tối ưu $p$.
2. Tìm phân hoạch tối ưu $B$, $N$ của năm biến $x_1, x_2, w_1, w_2, w_3$.
3. Tìm một cặp bù chặt, và một cặp tối ưu không phải là cặp bù chặt.
:::

::: exercise exr:lpcx-size {level=1}
Lấy hệ $x_1 - 2 x_2 \le 3$ và $\frac12 x_1 + x_2 \le 0$.

1. Tính $\operatorname{size}(A)$, $\operatorname{size}(b)$, $L$ và $L_0$.
2. Tìm đỉnh của hệ, và so sánh các số của nó với cận của @lem:lpcx-vertex-bits.
:::

::: exercise exr:lpcx-polygon {level=1}
Cho $P$ là một đa giác trong $\mathbb{R}^2$ có $n \ge 3$ cạnh.

1. Chứng minh rằng $G(P)$ là một chu trình có $n$ nút, và $\delta(P) = \lfloor n/2 \rfloor$.
2. Với những $n$ nào thì $\delta(P) = n - 2$? So sánh với @thm:lpcx-diameter.
:::

::: exercise exr:lpcx-product {level=1}
Cho $P \subseteq \mathbb{R}^p$ và $Q \subseteq \mathbb{R}^q$ là các đa diện lồi.

1. Chứng minh rằng các mặt của $P \times Q$ là các tập $F \times G$ với các mặt $F$ của $P$ và $G$ của $Q$, và $\dim (F \times G) = \dim F + \dim G$ nếu cả hai đều khác rỗng.
2. Chứng minh rằng $(u, v)$ và $(u', v')$ kề nhau trong $P \times Q$ khi và chỉ khi $u = u'$ và $v, v'$ kề nhau, hoặc $v = v'$ và $u, u'$ kề nhau.
3. Chứng minh rằng $\delta(P \times Q) = \delta(P) + \delta(Q)$. Nếu $P$ và $Q$ có số chiều $p$ và $q$ và có $n_P$ và $n_Q$ mặt tối đa, chứng minh rằng $P \times Q$ có $n_P + n_Q$ mặt tối đa.
:::

::: exercise exr:lpcx-hoffman-box {level=2}
Cho $l \le u$ trong $\mathbb{R}^n$, và cho $P = \{ x : l \le x \le u \}$ với $2n$ hàng $x_i \le u_i$ và $-x_i \le -l_i$.

1. Chứng minh rằng $H(A) = 1$.
2. Chứng minh rằng $d(x, P) = \lVert (A x - b)_+ \rVert$ với mỗi $x$, nên dấu bằng xảy ra trong @thm:lpcx-hoffman.
:::

::: exercise exr:lpcx-farkas-infeasible {level=2}
Cho $A x \le b$ không có nghiệm. Khi đó $c^{\mathsf T} x \le \delta$ đúng trên tập nghiệm của nó với mọi $c$ và $\delta$.

1. Chứng minh rằng có $y \ge 0$ với $A^{\mathsf T} y = c$ và $b^{\mathsf T} y \le \delta$ khi và chỉ khi $c = A^{\mathsf T} y$ với một $y \ge 0$ nào đó. Với những $c$ nào thì sự tương đương của @thm:lpcx-affine-farkas đúng?
2. Hãy đưa ra một hệ trong $\mathbb{R}^2$ không có nghiệm sao cho sự tương đương đúng với mọi $c$ và $\delta$.
:::

::: exercise exr:lpcx-strict-pair {level=2}
Lấy $\min \, -x_1 - x_2$ với $x_1 + x_2 + w = 1$ và $x_1, x_2, w \ge 0$.

1. Tìm các đỉnh tối ưu, $y$ tối ưu của bài toán đối ngẫu và phần bù $s$ của nó.
2. Chứng minh rằng không đỉnh tối ưu nào thuộc một cặp bù chặt, nhưng trung điểm của hai đỉnh tối ưu thì thuộc một cặp như vậy.
3. Lấy một bài toán quy hoạch ở dạng chuẩn sao cho nó và bài toán đối ngẫu của nó đều chấp nhận được. Chứng minh rằng một $x$ tối ưu thuộc một cặp bù chặt khi và chỉ khi $x_j > 0$ với mỗi $j \in B$.
:::

::: exercise exr:lpcx-small-delta {level=2}
1. Tìm $\Delta(2, n)$ với $2 \le n \le 6$, cùng một tập đa diện đạt giá trị đó với $n = 5$.
2. Chứng minh rằng $\Delta(3, 4) = 1$ và $\Delta(3, 5) = 2$.
3. Chứng minh rằng $3 \le \Delta(3, 6) \le 5$.
:::

::: exercise exr:lpcx-half-ball {level=2}
Cho $n \ge 2$, cho $B$ là hình cầu đơn vị của $\mathbb{R}^n$, và cho $B^+ = \{ x \in B : x_1 \ge 0 \}$.

1. Tính $E(z', Q')$ của @lem:lpcx-half-ellipsoid với $E = B$ và $c = -e_1$. Tìm tâm và các bán trục của nó.
2. Lấy các ellipsoid có tâm $z e_1$, $0 \le z < \frac12$, có các trục $e_1, \dots, e_n$, và có biên chứa $e_1$ và mặt cầu $\{ x : x_1 = 0, \ \lVert x \rVert = 1 \}$. Chứng minh rằng thể tích của một ellipsoid như vậy bằng một hằng số nhân với $(1 - z)^n (1 - 2z)^{-(n - 1)/2}$.
3. Chứng minh rằng thể tích này nhỏ nhất khi $z = 1/(n + 1)$, và ellipsoid này là ellipsoid của phần (1).
:::

::: exercise exr:lpcx-random-walks {level=2 compute=true}
Dùng gói `examples/C17/polyhedra`. Tạo $20$ đa diện lồi ngẫu nhiên trong $\mathbb{R}^3$: lấy hộp $\lvert x_j \rvert \le 20$ và thêm $14$ hàng $a^{\mathsf T} x \le 10$, với các phần tử của $a$ là các số nguyên ngẫu nhiên trong $[-5, 5]$.

1. Với mỗi đa diện lồi, tính số đỉnh bằng `Walk`, số mặt tối đa bằng `Facets`, và đường kính bằng `Graph` và `Diameter`.
2. So sánh mỗi đường kính với $n - 3$.
3. `Diameter` tìm các khoảng cách như thế nào? Đếm số phép toán của nó với một đồ thị có $V$ nút và $E$ cạnh.
:::

::: exercise exr:lpcx-transportation {level=2}
Cho $1 \le k \le n - 1$. Đa diện vận tải $T$ là tập các ma trận $x \ge 0$ cỡ $2 \times n$ có các tổng cột $x_{1 j} + x_{2 j} = 1$ và các tổng hàng $\sum_j x_{1 j} = k$ và $\sum_j x_{2 j} = n - k$.

1. Chứng minh rằng $x \mapsto (x_{1 1}, \dots, x_{1 n})$ biến $T$ lên $S = \{ y \in [0, 1]^n : \sum_j y_j = k \}$ bằng một song ánh afin.
2. Chứng minh rằng các đỉnh của $S$ là các vectơ $y_U$ có giá trị $1$ trên một tập $U$ gồm $k$ tọa độ và $0$ ở các tọa độ khác.
3. Chứng minh rằng $y_U$ và $y_{U'}$ kề nhau khi và chỉ khi $\lvert U \setminus U' \rvert = 1$.
4. Chứng minh rằng $\delta(y_U, y_{U'}) = \lvert U \setminus U' \rvert$ và $\delta(T) = \min(k, n - k)$.
:::

::: exercise exr:lpcx-hoffman-rate {level=2}
Cho $P = \{ x : A x \le b \}$ khác rỗng, với $\lVert a_i \rVert = 1$ với mỗi hàng. Từ $x_k \notin P$, chọn một hàng $i$ có $r = a_i^{\mathsf T} x_k - b_i > 0$ lớn nhất, và đặt $x_{k + 1} = x_k - r a_i$.

1. Chứng minh rằng $\lVert x_{k + 1} - p \rVert^2 \le \lVert x_k - p \rVert^2 - r^2$ với mỗi $p \in P$.
2. Chứng minh rằng $d(x_{k + 1}, P)^2 \le (1 - 1/(m H(A)^2)) \, d(x_k, P)^2$, và $H(A) \ge 1$.
:::

::: exercise exr:lpcx-kalai-kleitman {level=3}
Dùng @lem:lpcx-recursion và $\Delta(1, n) \le 1$ để chứng minh rằng $\Delta(d, n) \le n^{\log_2 d + 2}$ với $1 \le d \le n$.
:::

::: exercise exr:lpcx-three-spindle {level=3}
Cho $P$ là một đa diện con thoi số chiều $3$ với các đỉnh mút $u$ và $v$.

1. Chứng minh rằng mỗi đỉnh $x \notin \{ u, v \}$ kề với $u$ hoặc với $v$.
2. Chứng minh rằng độ dài của $P$ nhiều nhất là $3$.
3. Ở bước nào lập luận của phần (1) không còn đúng với một đa diện con thoi số chiều $4$?
:::

::: exercise exr:lpcx-common-facet {level=3}
Cho $P \subseteq \mathbb{R}^d$ là một tập đa diện số chiều $d$ có một đỉnh và $n$ mặt tối đa, với $n - d < d$.

1. Chứng minh rằng hai đỉnh bất kỳ của $P$ cùng nằm trong một mặt tối đa.
2. Chứng minh rằng $\Delta(d, n) \le \Delta(n - d, 2n - 2d)$ với $d < n < 2d$.
3. Chứng tỏ bằng một ví dụ rằng phần (1) không còn đúng với $n = 2d$.
:::

::: exercise exr:lpcx-decision {level=3}
Giả sử có một thủ tục quyết định được trong thời gian đa thức một hệ hữu tỉ có nghiệm hay không. Cho $P = \{ x : A x \le b \}$ là một đa diện lồi khác rỗng với dữ liệu hữu tỉ, và cho $c \in \mathbb{Q}^n$. Đặt $K = L_0 + \operatorname{size}(c)$.

1. Chứng minh rằng giá trị lớn nhất $w^*$ của $c^{\mathsf T} x$ trên $P$ thỏa mãn $\lvert w^* \rvert < 2^K$, và mỗi giá trị $c^{\mathsf T} v$ tại một đỉnh $v$ là một phân số có mẫu số trong $[1, 2^K)$.
2. Dùng phép chia đôi theo $t$, với các phép thử trên $A x \le b$, $c^{\mathsf T} x \ge t$, để tìm $t_1 \le w^*$ sao cho $c^{\mathsf T} v < t_1$ với mỗi đỉnh $v$ có $c^{\mathsf T} v < w^*$.
3. Tìm một đỉnh tối ưu bằng thêm $m$ phép thử và phép khử Gauss. Chứng minh rằng số phép thử và độ dài bit của chúng là đa thức theo $L + \operatorname{size}(c)$.
:::

::: exercise exr:lpcx-klee-walkup {level=4 source=stephenyusun2015}
Stephen và Yusun viết tập đa diện của Klee và Walkup bằng các hàng
$$ \begin{aligned} 6 x_1 + 3 x_2 - x_4 &\le 1 , & 3 x_1 + 6 x_2 - x_3 &\le 1 , \\ 35 x_1 + 45 x_2 - 6 x_3 - 3 x_4 &\le 8 , & 45 x_1 + 35 x_2 - 3 x_3 - 6 x_4 &\le 8 \end{aligned} $$
và $x \ge 0$ [@stephenyusun2015]. Chứng minh rằng nó có số chiều $4$, có $8$ mặt tối đa và một đỉnh, nó không bị chặn, và các đỉnh $0$ và $(1, 1, 8, 8)$ cách nhau một khoảng $5$. Vì sao điều này không mâu thuẫn với @thm:lpcx-diameter?
:::

::: exercise exr:lpcx-lean-duality {level=2 lean=true}
Mathlib viết `A *ᵥ x` cho tích của một ma trận và một vectơ, `Aᵀ` cho ma trận chuyển vị, và `v ⬝ᵥ w` cho tích vô hướng. Chứng minh đối ngẫu yếu cho $\min \{ c^{\mathsf T} x : A x = b, \ x \ge 0 \}$ và một điểm đối ngẫu $y$ với $A^{\mathsf T} y \le c$. Sau đó chứng minh rằng hai giá trị bằng nhau buộc $x_j = 0$ hoặc $s_j = 0$ với mỗi $j$, trong đó $s = c - A^{\mathsf T} y$. Đây là điều kiện làm cơ sở cho phân hoạch tối ưu. Trước hết chứng minh $(c - A^{\mathsf T} y)^{\mathsf T} x = c^{\mathsf T} x - b^{\mathsf T} y$.

```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem lpcx_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  sorry

theorem lpcx_weak_duality (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) : b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  sorry

theorem lpcx_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) (heq : c ⬝ᵥ x = b ⬝ᵥ y) (j : n) :
    x j = 0 ∨ (c - Aᵀ *ᵥ y) j = 0 := by
  sorry
```
:::

## Cùng trao đổi

- Giả thuyết Hirsch đã là một bài toán mở trong hơn $50$ năm, và phản ví dụ đầu tiên có số chiều $43$. Điều đó có thay đổi cách người ta dùng phương pháp đơn hình không? Giả thuyết Hirsch dạng đa thức còn để mở câu hỏi nào?
- Phương pháp ellipsoid là đa thức, còn phương pháp đơn hình với quy tắc Dantzig thì không. Hãy thảo luận xem một cận theo $L$ đo cái gì, và @thm:lpcx-smoothed thêm gì vào một cận cho trường hợp xấu nhất.
- `TestSantos` kiểm tra $48$ mặt tối đa và độ dài $6$ của một đa diện con thoi. Người đọc phải tin vào điều gì để chấp nhận @cor:lpcx-hirsch-fails, và người đọc có thể kiểm tra nó như thế nào mà không cần chương trình?
- Hai bản thảo tháng 11 năm 2026 tuyên bố đã trả lời các câu hỏi cũ. Người đọc nên dùng một tuyên bố chưa được người bình duyệt nào kiểm tra như thế nào?

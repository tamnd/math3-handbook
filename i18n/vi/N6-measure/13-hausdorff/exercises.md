---
title: Bài tập
source: content/N6-measure/13-hausdorff/exercises.md
source_hash: "6f0f6490"
translator: agent
reviewed_by: ""
---

::: exercise exr:haus-middle-half {level=1}
Tập Cantor bỏ nửa giữa là tập hút của $x/4$ và $x/4 + \frac34$. Tìm số chiều đồng dạng và số chiều Hausdorff của nó.
:::

::: exercise exr:haus-finite {level=1}
Cho $E$ là một tập gồm $k$ điểm trong một không gian mêtric. Tìm $\mathcal{H}^0(E)$, $\mathcal{H}^s(E)$ với $s > 0$, và $\dim_H E$.
:::

::: exercise exr:haus-delta-not-metric {level=1}
Chứng minh rằng $\mathcal{H}^0_1$ không phải là một độ đo ngoài mêtric trên $\mathbb{R}$. Dùng $A = \{0\}$ và $B = \{\frac12\}$.
:::

::: exercise exr:haus-heuristic {level=2}
Cho $F$ là tập hút của các phép đồng dạng $f_1, \dots, f_q$ của $\mathbb{R}^n$ với các tỉ số $r_i \in (0, 1)$. Giả sử các tập $f_i(F)$ rời nhau và $0 < \mathcal{H}^t(F) < \infty$ với một $t$ nào đó. Chứng minh rằng $t$ là số chiều đồng dạng.
:::

::: exercise exr:haus-even-digits {level=2}
Cho $E$ là tập các số $\sum_{k \ge 1} a_k 10^{-k}$ với mọi $a_k \in \{0, 2, 4, 6, 8\}$. Chứng minh rằng $E$ là tập tự đồng dạng, và tìm $\dim_H E$.
:::

::: exercise exr:haus-carpet {level=2}
Cắt hình vuông đơn vị thành $9$ hình vuông có cạnh $\frac13$ và bỏ hình vuông mở ở giữa. Lặp lại việc này trong mỗi hình vuông còn lại. Phần còn lại là thảm Sierpiński. Chứng minh rằng số chiều Hausdorff của nó là $\log 8/\log 3$.
:::

::: exercise exr:haus-one-over-n {level=2}
Cho $E = \{1/n : n \ge 1\}$. Chứng minh rằng $\dim_H E = 0$ và $\lfloor \delta^{-1/2} \rfloor \le N_\delta(E) \le 2 \delta^{-1/2} + 1$ với $0 < \delta < 1$, nên $\dim_B E = \frac12$.
:::

::: exercise exr:haus-cantor-box {level=2}
Chứng minh rằng $2^k \le N_{3^{-k}}(C) \le 2^{k+1}$ với tập Cantor $C$, và suy ra $\dim_B C = \log 2/\log 3$.
:::

::: exercise exr:haus-unequal {level=2}
Cho $F$ là tập hút của $x/2$ và $x/4 + \frac34$ trên $\mathbb{R}$. Chứng minh rằng $\dim_H F = \log\frac{1 + \sqrt5}{2} / \log 2$.
:::

::: exercise exr:haus-graph {level=2}
Cho $f : [0, 1] \to \mathbb{R}$ là Lipschitz với hằng số $L$, và cho $G = \{ (x, f(x)) : 0 \le x \le 1 \}$. Chứng minh rằng $1 \le \mathcal{H}^1(G) \le \sqrt{1 + L^2}$, nên $\dim_H G = 1$.
:::

::: exercise exr:haus-metric-converse {level=3}
Cho $\mu^*$ là một độ đo ngoài trên một không gian mêtric $X$ mà với nó mọi tập đóng đều đo được. Chứng minh rằng $\mu^*$ là một độ đo ngoài mêtric.
:::

::: exercise exr:haus-content {level=3}
Cho $\mathcal{H}^s_\infty(E)$ là cận dưới đúng của $\sum_j (\operatorname{diam} U_j)^s$ trên mọi phủ đếm được của $E$, không có ràng buộc nào về các đường kính. Chứng minh rằng $\mathcal{H}^s(E) = 0$ khi và chỉ khi $\mathcal{H}^s_\infty(E) = 0$.
:::

::: exercise exr:haus-hausdorff {level=4 source=hausdorff1918}
Bài báo của Hausdorff [@hausdorff1918] chứng tỏ rằng tập Cantor có một độ đo bậc $s = \log 2/\log 3$ dương và hữu hạn. Chứng minh rằng $\mathcal{H}^s(C) = 1$ theo các bước sau.

1. Chứng minh rằng $c(y) - c(x) \le (y - x)^s$ với các đầu mút $x \le y$ của các khoảng của $C_k$, bằng quy nạp theo $k$. Với $x \le \frac13$ và $y \ge \frac23$, đặt $u = \frac13 - x$ và $v = y - \frac23$, và dùng việc $t^s$ lõm và $2^{1/s} = 3$.
2. Mở rộng điều này cho mọi $0 \le x \le y \le 1$, và kết thúc bằng @thm:haus-mass-distribution.
:::

::: exercise exr:haus-hutchinson {level=4 source=hutchinson1981}
Bài báo của Hutchinson [@hutchinson1981] chứng minh phần (2) của @thm:haus-self-similar dưới điều kiện tập mở. Chứng tỏ rằng điều kiện này là cần: với $x/2$, $x/2 + \frac14$ và $x/2 + \frac12$ trên $\mathbb{R}$, tìm số chiều đồng dạng $s$, tập hút và số chiều của nó. Sau đó chứng minh trực tiếp rằng điều kiện tập mở không được thỏa.
:::

::: exercise exr:haus-compute {level=2 compute=true}
Với @alg:haus-box-count, chơi trò chơi hỗn loạn cho $x/2$ và $x/4 + \frac34$ với $10^6$ điểm, và khớp hệ số góc với $\delta = 2^{-k}$, $k = 4, \dots, 14$. So sánh nó với @exr:haus-unequal. Các số đếm $N_\delta$ là những số nào?
:::

::: exercise exr:haus-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng tập các số hữu tỉ trong $\mathbb{R}$ có số chiều Hausdorff $0$: `dimH (Set.range ((↑) : ℚ → ℝ)) = 0`. Dùng `Set.Countable.dimH_zero`.
:::

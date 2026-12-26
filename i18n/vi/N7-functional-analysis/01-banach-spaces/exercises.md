---
title: Bài tập
source: content/N7-functional-analysis/01-banach-spaces/exercises.md
source_hash: "e4d26e22"
translator: agent
reviewed_by: ""
---

::: exercise exr:bsp-harmonic {level=1}
Cho $x = (1, \frac12, \frac13, \ldots)$. Tìm $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$. Giải thích vì sao $x \notin \ell^1$. Với những $p$ nào thì $x \in \ell^p$?
:::

::: exercise exr:bsp-pnorm-limit {level=1}
Dùng các cận $1 \le s \le n$ của @alg:bsp-pnorm để chứng minh rằng $\lVert x \rVert_\infty \le \lVert x \rVert_p \le n^{1/p} \lVert x \rVert_\infty$ với $x \in \mathbb{R}^n$. Suy ra rằng $\lVert x \rVert_p \to \lVert x \rVert_\infty$ khi $p \to \infty$. Tìm $\lVert (3, 4) \rVert_p$ với $p = 1, 2, 4$.
:::

::: exercise exr:bsp-faber-parabola {level=1}
Tìm các hệ số Faber-Schauder của $f(x) = x (1 - x)$ ở các mức $0$ và $1$, và các giá trị $f(0)$ và $f(1) - f(0)$. Hãy đoán các hệ số ở mức $j$.
:::

::: exercise exr:bsp-quotient-axis {level=1}
Trong mặt phẳng với chuẩn max, cho $M$ là trục thứ nhất. Tìm chuẩn thương của lớp của $(1, 2)$. Làm tương tự với chuẩn $\lVert \cdot \rVert_1$.
:::

::: exercise exr:bsp-l1-dense-l2 {level=2}
Chứng minh rằng $\ell^1$ là một không gian con trù mật của $\ell^2$ nhưng không đóng. Suy ra rằng $\lVert \cdot \rVert_1$ và $\lVert \cdot \rVert_2$ không phải là các chuẩn tương đương trên $\ell^1$. Cho các dãy $x$ với $\lVert x \rVert_1 / \lVert x \rVert_2$ lớn tùy ý.
:::

::: exercise exr:bsp-c1-norm {level=2}
Trên $C^1[0, 1]$, đặt $N(f) = |f(0)| + \lVert f' \rVert_\infty$.

1. Chứng minh rằng $N$ là một chuẩn, tương đương với chuẩn $\lVert \cdot \rVert_{C^1}$ của @prop:nsp-derivative-limit.
2. Trang bị cho $\mathbb{R} \times C[0, 1]$ chuẩn $|a| + \lVert g \rVert_\infty$. Chứng minh rằng $f \mapsto (f(0), f')$ là một đẳng cấu đẳng cự từ $C^1[0, 1]$ với chuẩn $N$ lên không gian này. Từ đó suy ra một lần nữa rằng $C^1[0, 1]$ đầy đủ.
:::

::: exercise exr:bsp-basis-c {level=2}
Chứng minh rằng $\mathbf{1} = (1, 1, \ldots)$ theo sau là $e_1, e_2, \ldots$ là một cơ sở Schauder của $c$. Tìm các hệ số của $x \in c$.
:::

::: exercise exr:bsp-c-c0-norms {level=2}
Cho $T \colon c \to c_0$ là đẳng cấu trong chứng minh của @prop:bsp-c-c0.

1. Với $a > 0$ cho $T_a x = (a L, x_1 - L, x_2 - L, \ldots)$, với $L = \lim x_n$, vậy $T_1 = T$. Chứng minh rằng $T_a$ là một đẳng cấu từ $c$ lên $c_0$ với $\lVert T_a \rVert = \max(a, 2)$ và $\lVert T_a^{-1} \rVert = 1 + 1/a$.
2. Chứng minh rằng $\lVert T_a \rVert \, \lVert T_a^{-1} \rVert \ge 3$, với đẳng thức khi $a = 2$. Suy ra $d(c, c_0) \le 3$.
3. Cho $S$ là một đẳng cấu bất kỳ từ $c$ lên $c_0$. Chứng minh rằng $\lVert S \rVert \, \lVert S^{-1} \rVert > 1$.
:::

::: exercise exr:bsp-dist-c0 {level=2}
Chứng minh rằng khoảng cách trong $\ell^\infty$ từ $x$ đến $c_0$ bằng $\limsup_n |x_n|$. Vậy đây là chuẩn thương của $[x]$ trong $\ell^\infty / c_0$.
:::

::: exercise exr:bsp-quotient-open {level=2}
Cho $M$ là một không gian con đóng của một không gian định chuẩn $X$. Chứng minh rằng ánh xạ thương $\pi$ biến hình cầu đơn vị mở của $X$ lên hình cầu đơn vị mở của $X/M$. Suy ra rằng $\pi$ biến tập mở thành tập mở.
:::

::: exercise exr:bsp-completion-proof {level=3}
Chứng minh @thm:bsp-completion.

1. Trên các lớp dãy Cauchy của $X$, chứng minh rằng tổng, bội và chuẩn $\lim \lVert x_n \rVert$ không phụ thuộc vào cách chọn đại diện trong một lớp.
2. Chứng minh rằng $\widehat{X}$ là một không gian định chuẩn, đầy đủ theo @thm:cmpl-completion-exists, và rằng $\iota x$, lớp của dãy hằng, bảo toàn chuẩn.
3. Chứng minh rằng ánh xạ $\varphi$ của @thm:cmpl-completion-exists tuyến tính.
:::

::: exercise exr:bsp-quotient-proof {level=3}
Chứng minh @thm:bsp-quotient-banach. Hãy điền các bước sau phát biểu: cách chọn các $x_k$, sự hội tụ của $\sum x_k$, và giới hạn $\sum \xi_k = \pi x$.
:::

::: exercise exr:bsp-faber-rates {level=3}
Cho $f \in C[0, 1]$ và cho $a_{j,k}$ là các hệ số Faber-Schauder của nó.

1. Nếu $|f(s) - f(t)| \le L |s - t|$ với mọi $s, t$, chứng minh rằng $|a_{j,k}| \le L 2^{-j-1}$ và $\lVert f - L_n f \rVert_\infty \le L 2^{-n-1}$.
2. Nếu $f$ có đạo hàm cấp hai liên tục, chứng minh rằng $\lVert f - L_n f \rVert_\infty \le \lVert f'' \rVert_\infty 4^{-n} / 8$, với dấu bằng khi $f(x) = x^2$.
:::

::: exercise exr:bsp-l1-nearest {level=3}
Trong mặt phẳng với $\lVert \cdot \rVert_1$, tìm mọi điểm của đường thẳng đi qua $(1, 1)$ gần $(1, 0)$ nhất. Giải thích vì sao có nhiều điểm như vậy, và vì sao @thm:bsp-nearest-point không áp dụng được. Tìm các điểm gần nhất với $\lVert \cdot \rVert_2$ và $\lVert \cdot \rVert_\infty$.
:::

::: exercise exr:bsp-banach-1922 {level=4 source=banach1922}
Luận án của Banach [@banach1922] lấy làm tiên đề các quy tắc của một không gian vectơ thực, một chuẩn, và tính đầy đủ. Sau đó luận án nghiên cứu các phép toán cộng tính và liên tục. Cho $X$ và $Y$ là các không gian định chuẩn và $F \colon X \to Y$ với $F(x + y) = F(x) + F(y)$ với mọi $x, y$.

1. Chứng minh rằng $F(r x) = r F(x)$ với mỗi số hữu tỉ $r$.
2. Nếu $\lVert F(x) \rVert \le B$ với $\lVert x \rVert \le 1$, chứng minh rằng $F$ liên tục.
3. Nếu $F$ liên tục, chứng minh rằng $F$ tuyến tính. Suy ra một ánh xạ cộng tính bị chặn trên hình cầu đơn vị là một ánh xạ tuyến tính bị chặn.
:::

::: exercise exr:bsp-clarkson-1936 {level=4 source=clarkson1936}
Clarkson [@clarkson1936] định nghĩa các không gian lồi đều và chứng minh rằng $L^p$ là một không gian như vậy với $1 < p < \infty$. Bài tập này chỉ ra rằng điều kiện đó mạnh hơn tính lồi ngặt.

1. Chứng minh rằng một không gian định chuẩn lồi ngặt hữu hạn chiều là lồi đều.
2. Trên $\ell^1$, đặt $N(x) = \lVert x \rVert_1 + \lVert x \rVert_2$. Chứng minh rằng $N$ là một chuẩn tương đương với $\lVert \cdot \rVert_1$, và rằng nó lồi ngặt.
3. Chứng minh rằng $\ell^1$ với $N$ không lồi đều. Dùng $x = \frac1n (e_1 + \dots + e_n)$ và $y = \frac1n (e_{n+1} + \dots + e_{2n})$.
:::

::: exercise exr:bsp-compute {level=2 compute=true}
Với gói của @alg:bsp-faber, tìm các hệ số Faber-Schauder của $x^2$ và của $e^x$ đến mức $12$. Với mỗi mức $n \le 12$, tìm $\lVert f - L_n f \rVert_\infty$ và tỉ số của hai sai số ở hai mức kề nhau. So sánh với @exr:bsp-faber-rates.
:::

::: exercise exr:bsp-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `p : ℝ≥0∞` với `[Fact (1 ≤ p)]`. Chứng minh `CompleteSpace (lp (fun _ : ℕ => ℝ) p)`, trường hợp các dãy thực trong @thm:bsp-ellp-complete.
:::

::: lean exr:bsp-lean
:::

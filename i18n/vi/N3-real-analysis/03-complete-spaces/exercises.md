---
title: Bài tập
source: content/N3-real-analysis/03-complete-spaces/exercises.md
source_hash: "6eeb6da6"
translator: agent
reviewed_by: ""
---

::: exercise exr:cmpl-cauchy-practice {level=1}
Hãy xác định mỗi dãy sau có phải là một dãy Cauchy trong không gian đã cho hay không, và dãy đó có hội tụ trong không gian đó hay không.

1. $x_n = 1/n$ trong $\mathbb{R}$, trong $(0, 1]$ và trong $\mathbb{R}$ với mêtric rời rạc.
2. $x_n = (1 + 1/n)^n$ trong $\mathbb{Q}$ và trong $\mathbb{R}$.
3. $x_n = \sum_{k=1}^n 1/k^2$ trong $\mathbb{R}$.
4. $x_n = (-1)^n$ trong $\mathbb{R}$, và $x_n = 3^n$ trong $\mathbb{Q}$ với khoảng cách 3-adic.
:::

::: exercise exr:cmpl-complete-subsets {level=1}
Hãy xác định những tập nào trong các tập con sau của $\mathbb{R}$ là đầy đủ với khoảng cách thông thường: $[0, \infty)$, $\mathbb{Q} \cap [0, 1]$, $\{ 1/n : n \ge 1 \}$, $\{0\} \cup \{ 1/n : n \ge 1 \}$, $\mathbb{Z}$, $(0, 1)$ và $\{ \sqrt n : n \ge 1 \}$.
:::

::: exercise exr:cmpl-ramps-distance {level=1}
Gọi $f_n$ là các hàm dốc của @prop:cmpl-l1-incomplete.

1. Với $m > n$, tính $d_1(f_n, f_m)$ và $d_\infty(f_n, f_m)$.
2. Chứng minh rằng $(f_n)$ không phải là một dãy Cauchy đối với $d_\infty$.
3. Tính $d_1(f_n, h)$ với hàm bậc thang $h$ bằng $0$ trên $[0, \tfrac12]$ và bằng $1$ trên $(\tfrac12, 1]$, dùng tích phân của N1.
:::

::: exercise exr:cmpl-open-interval {level=2}
Đặt $\varphi(x) = \tan\big(\pi (x - \tfrac12)\big)$ với $0 < x < 1$, và đặt $d'(x, y) = |\varphi(x) - \varphi(y)|$ trên $(0, 1)$.

1. Chứng minh rằng $(0, 1)$ không đầy đủ với mêtric thông thường.
2. Chứng minh rằng $d'$ là một mêtric trên $(0, 1)$, và $(0, 1)$ đầy đủ đối với $d'$.
3. Chứng minh rằng $d'$ tương đương với mêtric thông thường. Dùng tính chất $\varphi$ và hàm ngược của nó liên tục.
:::

::: exercise exr:cmpl-l1-complete {level=2}
Chứng minh rằng $\ell^1$ đầy đủ, theo cách chứng minh của @prop:cmpl-l2-complete.
:::

::: exercise exr:cmpl-nested-intervals {level=2}
1. Từ @thm:cmpl-cantor-intersection, hãy suy ra rằng các khoảng đóng bị chặn $[a_n, b_n]$ với $[a_{n+1}, b_{n+1}] \subseteq [a_n, b_n]$ và $b_n - a_n \to 0$ có đúng một điểm chung.
2. Cho $F$ là một trường sắp thứ tự có tính chất Archimedes, trong đó mỗi dãy Cauchy đều hội tụ. Cho $A \subseteq F$ khác rỗng và bị chặn trên. Chia đôi một khoảng $[a, b]$, với $a$ không phải là cận trên của $A$ và $b$ là một cận trên, lặp đi lặp lại, và chứng minh rằng $A$ có cận trên đúng trong $F$.
:::

::: exercise exr:cmpl-c0-closed {level=2}
Gọi $c_0$ là tập các dãy thực tiến tới $0$, và gọi $c_{00}$ là tập các dãy chỉ có hữu hạn số hạng khác không. Cả hai đều là tập con của $\ell^\infty$.

1. Chứng minh rằng $c_0$ là một tập đóng của $\ell^\infty$, do đó nó đầy đủ.
2. Chứng minh rằng $c_{00}$ không đầy đủ, và bổ sung đầy đủ của nó là $c_0$.
:::

::: exercise exr:cmpl-cauchy-metric-dependence {level=2}
Trên $\mathbb{N} = \{1, 2, 3, \dots\}$, đặt $d(m, n) = |1/m - 1/n|$.

1. Chứng minh rằng $d$ là một mêtric có các tập mở là mọi tập con của $\mathbb{N}$, giống như đối với mêtric rời rạc.
2. Chứng minh rằng $(n)$ là một dãy Cauchy đối với $d$ không có giới hạn, trong khi mêtric rời rạc làm cho $\mathbb{N}$ đầy đủ.
3. Tìm một bổ sung đầy đủ của $(\mathbb{N}, d)$.
:::

::: exercise exr:cmpl-closed-lean {level=2 lean=true}
Trong Mathlib, `CompleteSpace X` nói rằng mỗi dãy Cauchy của `X` đều hội tụ, và `IsComplete s` nói điều tương tự cho một tập `s`. Hãy chứng minh trong Lean rằng một tập đóng `s` của một không gian mêtric đầy đủ là đầy đủ, bằng `IsClosed.isComplete`, và kiểu con của `s` là một không gian đầy đủ, bằng `IsClosed.completeSpace_coe`. Sau đó chứng minh rằng `Set.Icc (0 : ℝ) 1` đầy đủ.
:::

::: lean exr:cmpl-closed-lean
:::

::: exercise exr:cmpl-hensel-compute {level=2 compute=true}
1. Viết một chương trình cho @alg:cmpl-hensel, và tính 20 chữ số đầu tiên trong cơ số 5 của cả hai căn bậc hai của $-1$ trong $\mathbb{Q}_5$.
2. Kiểm tra rằng hai dãy chữ số cộng lại, từng chữ số một có nhớ, bằng $0$ modulo $5^{20}$.
3. Tính 15 chữ số đầu tiên trong cơ số 7 của các căn bậc hai của $2$ trong $\mathbb{Q}_7$, bắt đầu từ $3^2 = 9 \equiv 2 \pmod 7$.
:::

::: exercise exr:cmpl-completion-details {level=3}
Hãy hoàn thành các chi tiết của phép dựng trong @sec:cmpl-completion.

1. Chứng minh rằng $\sim$ có tính bắc cầu, và $\widehat{d}$ thỏa mãn bất đẳng thức tam giác.
2. Chứng minh rằng $\widehat{d}([x_n], [y_n]) = 0$ chỉ khi $(x_n) \sim (y_n)$.
3. Chứng minh rằng $\iota$ là toàn ánh khi và chỉ khi $X$ đầy đủ.
4. Chứng minh rằng bổ sung đầy đủ của $\widehat{X}$ là chính $\widehat{X}$, với ánh xạ đồng nhất.
:::

::: exercise exr:cmpl-nested-converse {level=3}
Cho $X$ là một không gian mêtric trong đó mỗi dãy $F_1 \supseteq F_2 \supseteq \cdots$ gồm các tập đóng khác rỗng với $\operatorname{diam} F_n \to 0$ đều có một điểm chung. Chứng minh rằng $X$ đầy đủ. Dùng bao đóng của các phần đuôi $\{ x_m : m \ge n \}$ của một dãy Cauchy.
:::

::: exercise exr:cmpl-squares-qp {level=3}
1. Chứng minh rằng $-1$ không có căn bậc hai trong $\mathbb{Q}_3$. Dùng nhận xét rằng một căn bậc hai $\xi$ sẽ thỏa mãn $|\xi|_3 = 1$ và một số nguyên gần $\xi$ sẽ là nghiệm của $x^2 + 1 \equiv 0 \pmod 3$.
2. Chứng minh rằng $6$ có căn bậc hai trong $\mathbb{Q}_5$, và tính ba chữ số đầu tiên của căn bậc hai đó.
3. Chứng minh rằng $x^2 + 1$ có đúng hai nghiệm trong $\mathbb{Q}_5$.
4. Cho $p$ là một số nguyên tố lẻ. Chứng minh rằng $1 - p$ có căn bậc hai trong $\mathbb{Q}_p$, bằng phương pháp của @prop:cmpl-hensel-five, và suy ra $\mathbb{Q}_p$ không phải là một trường sắp thứ tự.
:::

::: exercise exr:cmpl-qp-field {level=3}
Cho $p$ là một số nguyên tố, và gọi $\mathbb{Q}_p$ là bổ sung đầy đủ của $\mathbb{Q}$ đối với khoảng cách $p$-adic.

1. Chứng minh rằng tổng và tích của các dãy Cauchy là các dãy Cauchy, và lớp của tổng và của tích chỉ phụ thuộc vào lớp của các số hạng.
2. Chứng minh rằng $|\xi|_p = \lim |x_n|_p$ với $\xi = [x_n]$, và dãy $|x_n|_p$ là dãy hằng kể từ một chỉ số nào đó trở đi khi $\xi \ne 0$.
3. Chứng minh rằng mỗi $\xi \ne 0$ có một phần tử nghịch đảo, là lớp của $(1/x_n)$ khi bỏ đi các số hạng $x_n = 0$.
4. Suy ra $\mathbb{Q}_p$ là một trường với $|\xi \eta|_p = |\xi|_p |\eta|_p$.
:::

::: exercise exr:cmpl-completion-examples {level=3}
1. Chứng minh rằng bổ sung đầy đủ của $\mathbb{Z}$ với khoảng cách 2-adic là $\mathbb{Z}_2$, và mỗi phần tử của $\mathbb{Z}_2$ là tổng của đúng một chuỗi $\sum_{k \ge 0} c_k 2^k$ với các chữ số $c_k \in \{0, 1\}$.
2. Tìm các chữ số 2-adic của $\tfrac13$, và chứng minh rằng $\tfrac13$ thuộc $\mathbb{Z}_2$.
3. Chứng minh rằng bổ sung đầy đủ của $\mathbb{Q} \cap [0, 1]$ là $[0, 1]$, và bổ sung đầy đủ của tập các đa thức trên $[0, 1]$ với hệ số hữu tỉ, với khoảng cách đều, là $C[0, 1]$.
:::

::: exercise exr:cmpl-kuratowski-embedding {level=4 source=kuratowski1935}
Cho $(X, d)$ là một không gian mêtric khác rỗng, và cố định một điểm $a \in X$. Với $x \in X$, đặt $f_x(y) = d(x, y) - d(a, y)$.

1. Chứng minh rằng $f_x$ là một hàm bị chặn trên $X$, và $d_\infty(f_x, f_{x'}) = d(x, x')$.
2. Suy ra $x \mapsto f_x$ là một phép nhúng đẳng cự của $X$ vào $B(X)$.
3. Chứng minh rằng bao đóng của tập $\{ f_x : x \in X \}$ trong $B(X)$ là một bổ sung đầy đủ của $X$. Điều này cho bổ sung đầy đủ mà không cần đến các lớp dãy.
:::

::: exercise exr:cmpl-hensel-lemma {level=4 source=koblitz1984}
Cho $P$ là một đa thức với hệ số nguyên, $p$ là một số nguyên tố, và $x_1$ là một số nguyên với $P(x_1) \equiv 0 \pmod p$ và $P'(x_1) \not\equiv 0 \pmod p$.

1. Chứng minh rằng $P(x + t p^k) \equiv P(x) + t p^k P'(x) \pmod{p^{k+1}}$ với các số nguyên $x$ và $t$ và $k \ge 1$.
2. Chứng minh rằng có các số nguyên $x_k$ với $P(x_k) \equiv 0 \pmod{p^k}$ và $x_{k+1} \equiv x_k \pmod{p^k}$, và giới hạn $\xi \in \mathbb{Z}_p$ của chúng là một nghiệm của $P$.
3. Chứng minh rằng $\xi$ là nghiệm duy nhất của $P$ trong $\mathbb{Z}_p$ với $\xi \equiv x_1 \pmod p$.
4. Áp dụng điều này cho $P(x) = x^{p-1} - 1$, và kết luận rằng $\mathbb{Z}_p$ chứa $p - 1$ căn đơn vị có cấp chia hết $p - 1$.
:::

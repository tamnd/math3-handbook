---
title: Bài tập
source: content/N3-real-analysis/02-open-closed/exercises.md
source_hash: "42081b8c"
translator: agent
reviewed_by: ""
---

::: exercise exr:mtop-open-closed-practice {level=1}
Hãy xác định mỗi tập sau là mở, đóng, vừa mở vừa đóng, hay không mở cũng không đóng trong không gian đã cho.

1. $(0, 1]$, $\mathbb{Z}$, $\{1/n : n \ge 1\}$ và $\mathbb{R} \setminus \mathbb{Q}$ trong $\mathbb{R}$.
2. $\{ (x, y) : xy > 1 \}$, $\{ (x, y) : x^2 + y^2 \le 1, \ x \ne 0 \}$ và $\mathbb{Q} \times \mathbb{Q}$ trong $\mathbb{R}^2$.
3. $\{ x : x_1 > 0 \}$ và $\{ x : x_k > 0 \text{ với mọi } k \}$ trong $\ell^\infty$.
:::

::: exercise exr:mtop-linf-limits {level=1}
Hãy xác định mỗi dãy sau có hội tụ trong $\ell^\infty$ hay không, và tìm giới hạn khi dãy hội tụ.

1. $x_n = (\tfrac1n, \tfrac1n, \tfrac1n, \dots)$.
2. $x_n = (1, \tfrac12, \tfrac13, \dots, \tfrac1n, 0, 0, \dots)$.
3. $x_n = e^{(1)} + e^{(2)} + \dots + e^{(n)} = (1, \dots, 1, 0, 0, \dots)$, với $n$ số 1.
4. Trả lời câu hỏi tương tự cho dãy ở phần 2 trong $\ell^1$.
:::

::: exercise exr:mtop-closure-practice {level=1}
Tìm phần trong, bao đóng và biên của mỗi tập sau.

1. $\mathbb{Q} \cap [0, 1]$ trong $\mathbb{R}$.
2. $\{ (x, y) : y < x^2 \}$ trong $\mathbb{R}^2$.
3. $\{ \tfrac1m + \tfrac1n : m, n \ge 1 \}$ trong $\mathbb{R}$.
4. Một tập $A$ của một không gian rời rạc.
:::

::: exercise exr:mtop-boundary-closed {level=2}
Cho $A \subseteq X$.

1. Chứng minh rằng $\partial A = \overline{A} \cap \overline{X \setminus A}$, và suy ra $\partial A$ là tập đóng và $\partial A = \partial (X \setminus A)$.
2. Chứng minh rằng $\partial A = \emptyset$ khi và chỉ khi $A$ vừa mở vừa đóng.
3. Chứng minh rằng $\operatorname{int} A$, $\partial A$ và $\operatorname{int} (X \setminus A)$ rời nhau từng đôi và có hợp là $X$.
4. Tìm một tập $A$ của $\mathbb{R}$ với $\partial(\partial A) \ne \partial A$.
:::

::: exercise exr:mtop-derived-closed {level=2}
Với $A \subseteq X$, gọi $A'$ là tập các điểm giới hạn của $A$, tức là tập dẫn xuất của Cantor.

1. Chứng minh rằng một tập hữu hạn không có điểm giới hạn nào, và suy ra nó là tập đóng.
2. Chứng minh rằng $A'$ là tập đóng. Nếu $x$ là một điểm giới hạn của $A'$, hãy chứng minh rằng mỗi hình cầu tâm $x$ chứa vô hạn điểm của $A$.
3. Chứng minh rằng $\overline{A} = A \cup A'$ và $(A \cup B)' = A' \cup B'$.
:::

::: exercise exr:mtop-normed-ball-closure {level=2}
1. Trong $\mathbb{R}^n$ với $d_2$, trong $\ell^\infty$ và trong $C[a, b]$ với $d_\infty$, chứng minh rằng bao đóng của $B(x, r)$ là $\overline{B}(x, r)$ và phần trong của $\overline{B}(x, r)$ là $B(x, r)$.
2. Trong $\mathbb{Q}$ với khoảng cách 2-adic, chứng minh rằng $B(0, 1) = \overline{B}(0, \tfrac12)$, do đó hình cầu $B(0, 1)$ là tập đóng. Chứng minh rằng $1 \in \overline{B}(0, 1)$, và suy ra bao đóng của $B(0, 1)$ không phải là $\overline{B}(0, 1)$.
3. Chứng minh rằng trong mỗi không gian siêu mêtric, mỗi hình cầu mở là tập đóng.
:::

::: exercise exr:mtop-integers-open {level=2}
1. Chứng minh rằng mỗi tập con của $\mathbb{Z}$ vừa mở vừa đóng trong $\mathbb{Z}$, và một dãy trong $\mathbb{Z}$ hội tụ khi và chỉ khi nó là dãy hằng kể từ một chỉ số nào đó trở đi.
2. Trên tập các số nguyên dương, đặt $d(m, n) = |\tfrac1m - \tfrac1n|$. Chứng minh rằng $d$ là một mêtric tương đương với mêtric rời rạc, và không có bất đẳng thức $\delta \le b\, d$ nào đúng, trong đó $\delta$ là mêtric rời rạc.
3. Cho $Y = [0, 1) \cup \{2\}$ với khoảng cách của $\mathbb{R}$. Chứng minh rằng $\{2\}$ và $[0, 1)$ đều vừa mở vừa đóng trong $Y$.
:::

::: exercise exr:mtop-arctan-metric {level=2}
Đặt $d(x, y) = |\arctan x - \arctan y|$ với các số thực $x$ và $y$.

1. Chứng minh rằng $d$ là một mêtric trên $\mathbb{R}$ tương đương với mêtric thông thường.
2. Chứng minh rằng $\mathbb{R}$ bị chặn đối với $d$, và $d$ không so sánh được với mêtric thông thường.
3. Chứng minh rằng đối với $d$, dãy $x_n = n$ có các số hạng xích lại gần nhau, $d(x_m, x_n) \to 0$ khi $m, n \to \infty$, và dãy này không có giới hạn trong $\mathbb{R}$.
:::

::: exercise exr:mtop-closed-lean {level=2 lean=true}
Trong Mathlib, `IsClosed s` nói rằng một tập `s` của một không gian mêtric là tập đóng, và `Filter.Tendsto x Filter.atTop (nhds a)` nói rằng dãy `x` hội tụ tới `a`. Hãy chứng minh trong Lean rằng `Metric.closedBall a r` là tập đóng, và nếu `x n ∈ s` với mọi `n` và `x` hội tụ tới `a`, với `s` đóng, thì `a ∈ s`.
:::

::: lean exr:mtop-closed-lean
:::

::: exercise exr:mtop-binary-compute {level=2 compute=true}
1. Với $n \le 12$, liệt kê $2^n$ từ của $\{0, 1\}^n$, và kiểm tra rằng hai từ khác nhau bất kỳ có khoảng cách $d_\infty$ bằng 1.
2. Cho một danh sách $w_1, \dots, w_n$ gồm các từ độ dài $n$, gọi $v$ là từ có chữ cái thứ $k$ khác chữ cái thứ $k$ của $w_k$. Kiểm tra trên nhiều danh sách ngẫu nhiên rằng $d_\infty(v, w_k) = 1$ với mọi $k$.
3. Giải thích tại sao phần 2 cho thấy không có dãy điểm nào của $\ell^\infty$ gặp mọi hình cầu $B(s, \tfrac12)$ với $s \in \{0, 1\}^{\mathbb{N}}$.
:::

::: exercise exr:mtop-countable-base {level=3}
Cho $X$ là một không gian mêtric.

1. Cho $D$ là một tập con trù mật đếm được của $X$. Chứng minh rằng mỗi tập mở của $X$ là một hợp của các hình cầu $B(a, 1/m)$ với $a \in D$ và $m \ge 1$, do đó $X$ có một họ đếm được các tập mở với tính chất này, gọi là một cơ sở đếm được.
2. Ngược lại, chứng minh rằng một không gian mêtric có cơ sở đếm được là khả li.
3. Suy ra mỗi không gian con của một không gian mêtric khả li là khả li.
4. Tìm một tập con trù mật của $\mathbb{R}^2$ không chứa điểm nào của không gian con $\{ (x, 0) : x \in \mathbb{R} \}$, và giải thích tại sao phần 3 cần một chứng minh.
:::

::: exercise exr:mtop-open-sets-of-r {level=3}
Cho $U$ là một tập mở của $\mathbb{R}$.

1. Với $x \in U$, gọi $I_x$ là hợp của tất cả các khoảng mở chứa $x$ và nằm trong $U$. Chứng minh rằng $I_x$ là một khoảng mở, có thể không bị chặn, và hai khoảng như vậy hoặc bằng nhau hoặc rời nhau.
2. Chứng minh rằng mỗi khoảng $I_x$ chứa một số hữu tỉ, và suy ra $U$ là hợp của một họ đếm được các khoảng mở rời nhau.
3. Điều tương tự có đúng với các tập mở của $\mathbb{R}^2$, với các hình tròn mở thay cho các khoảng, hay không?
:::

::: exercise exr:mtop-sequences-c0 {level=3}
Gọi $c_0$ là tập các dãy thực hội tụ tới 0.

1. Chứng minh rằng $c_0$ là một tập con đóng của $\ell^\infty$.
2. Chứng minh rằng $c_0$ khả li.
3. Với một tập vô hạn $X$, chứng minh rằng không gian $B(X)$ các hàm bị chặn với khoảng cách đều không khả li.
:::

::: exercise exr:mtop-cantor-set {level=3}
Cho $C_0 = [0, 1]$, và gọi $C_{n+1}$ là tập còn lại khi bỏ đi khoảng mở một phần ba ở giữa của mỗi khoảng của $C_n$. Tập Cantor là $C = \bigcap_n C_n$.

1. Chứng minh rằng $C$ là tập đóng và có phần trong rỗng.
2. Chứng minh rằng $C$ không có điểm cô lập nào.
3. Chứng minh rằng $C$ là tập các số $\sum_{k \ge 1} a_k 3^{-k}$ với mỗi $a_k \in \{0, 2\}$, và suy ra $C$ không đếm được.
:::

::: exercise exr:mtop-derived-sets {level=3}
Gọi $A'$ là tập dẫn xuất của $A$, như trong @exr:mtop-derived-closed, và đặt $A^{(2)} = (A')'$, và cứ tiếp tục như vậy.

1. Với $A = \{ \tfrac1m + \tfrac1n : m, n \ge 1 \}$, tìm $A'$, $A^{(2)}$ và $A^{(3)}$.
2. Với mỗi $k \ge 1$, tìm một tập $A$ của $\mathbb{R}$ với $A^{(k)} = \{0\}$.
3. Tìm một tập $A$ của $\mathbb{R}$ với $A^{(k)} \ne \emptyset$ với mọi $k$ và $\bigcap_k A^{(k)} = \emptyset$.
:::

::: exercise exr:mtop-cantor-bendixson {level=4 source=cantor1884}
Một tập $P$ là hoàn hảo khi nó là tập đóng và không có điểm cô lập. Một điểm $x$ là một điểm ngưng tụ của $A \subseteq \mathbb{R}$ khi mỗi hình cầu tâm $x$ chứa không đếm được điểm của $A$. Cho $F$ là một tập đóng của $\mathbb{R}$, và gọi $P$ là tập các điểm ngưng tụ của $F$.

1. Chứng minh rằng $F \setminus P$ đếm được. Mỗi điểm của nó nằm trong một khoảng có hai đầu mút hữu tỉ mà giao với $F$ là một tập đếm được.
2. Chứng minh rằng $P \subseteq F$ và $P$ là tập hoàn hảo.
3. Suy ra mỗi tập đóng của $\mathbb{R}$ là hợp của một tập hoàn hảo và một tập đếm được.
:::

::: exercise exr:mtop-perfect-uncountable {level=4 source=kechris1995}
Cho $P$ là một tập hoàn hảo khác rỗng của $\mathbb{R}$, như trong @exr:mtop-cantor-bendixson.

1. Với mỗi từ hữu hạn $s$ gồm các chữ số 0 và 1, gán một khoảng đóng $I_s$ có độ dài không quá $2^{-|s|}$, có phần trong giao với $P$, sao cho $I_{s0}$ và $I_{s1}$ rời nhau và nằm trong $I_s$. Chứng minh rằng điều này thực hiện được.
2. Với $\sigma \in \{0, 1\}^{\mathbb{N}}$, chứng minh rằng các khoảng $I_{\sigma_1 \dots \sigma_n}$ giao nhau tại một điểm $f(\sigma)$ của $P$, và $f$ là đơn ánh.
3. Suy ra mỗi tập hoàn hảo khác rỗng là không đếm được, và mỗi tập đóng không đếm được của $\mathbb{R}$ chứa một tập song ánh với $\{0, 1\}^{\mathbb{N}}$.
:::

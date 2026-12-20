---
title: Bài tập
source: content/N3-real-analysis/04-compactness/exercises.md
source_hash: "15844c09"
translator: agent
reviewed_by: ""
---

::: exercise exr:cpt-which-compact {level=1}
Hãy xác định những tập nào sau đây là compact, với các mêtric thông thường.

1. Trong $\mathbb{R}$: $[0, 1] \cup [2, 3]$, $\mathbb{Q} \cap [0, 1]$, $[0, \infty)$, và $\{ (-1)^n + 1/n : n \ge 1 \}$.
2. Trong $\mathbb{R}^2$: đường tròn đơn vị, cung $\{ (x, x^2) : |x| \le 1 \}$, hình tròn mở đơn vị, tam giác đóng với các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$, và tập $\{ (x, y) : xy \ge 1 \}$.
3. Với mỗi tập của phần 1 không compact, hãy tìm tập compact nhỏ nhất chứa nó, nếu có.
:::

::: exercise exr:cpt-finite-subcover {level=1}
1. Chứng minh rằng khoảng $(-1, \tfrac12)$ và các khoảng $(1/n, 2)$ với $n \ge 1$ tạo thành một phủ mở của $[0, 1]$, và tìm một phủ con hữu hạn gồm hai phần tử.
2. Chứng minh rằng các khoảng $(-1, 1 - 1/n)$ với $n \ge 1$ phủ $[0, 1)$, và không họ con hữu hạn nào phủ nó.
3. Với mỗi $x \in [0, 1]$, đặt $r(x) = 0.06 + 0.08x$, như trong @fig:cpt-opening. Đặt $x_0 = 0$ và $x_{j+1} = x_j + r(x_j)$. Chứng minh rằng các khoảng $(x_j - r(x_j), x_j + r(x_j))$ với $j = 0, 1, \dots$ phủ $[0, x_J]$ với mỗi $J$. Chứng minh rằng $x_j \ge 0.06j$, và tìm $J$ nhỏ nhất với $x_J + r(x_J) > 1$.
:::

::: exercise exr:cpt-ternary-quarter {level=1}
1. Tìm các chữ số tam phân của $\tfrac14$ và của $\tfrac34$, và suy ra cả hai số đều nằm trong tập Cantor.
2. Chứng minh rằng các đầu mút của các khoảng của các bước $C_n$ là các số $k/3^n$ trong $C$. Chứng minh rằng $\tfrac14$ không phải là đầu mút của khoảng nào trong số đó.
:::

::: exercise exr:cpt-union {level=2}
Cho $X$ là một không gian mêtric.

1. Chứng minh rằng hợp của hữu hạn tập compact của $X$ là compact, bằng các phủ mở.
2. Chứng minh rằng giao của một họ khác rỗng bất kỳ các tập compact của $X$ là compact.
3. Đưa ra đếm được tập compact của $\mathbb{R}$ có hợp không compact.
4. Cho $K$ compact và $F$ đóng trong $X$. Chứng minh rằng $K \cap F$ compact.
:::

::: exercise exr:cpt-separable {level=2}
1. Chứng minh rằng mỗi không gian mêtric hoàn toàn bị chặn là khả li.
2. Chứng minh rằng $\mathbb{R}$ khả li nhưng không hoàn toàn bị chặn.
3. Chứng minh rằng hình cầu đóng đơn vị của $\ell^\infty$ chứa không đếm được điểm đôi một cách nhau $1$. Suy ra nó không hoàn toàn bị chặn, và do đó không compact.
:::

::: exercise exr:cpt-cantor-uncountable {level=2}
1. Dùng song ánh $\varphi$ của @eq:cpt-cantor-map và @thm:cantor-diagonal để đưa ra một chứng minh thứ hai rằng tập Cantor không đếm được.
2. Chứng minh rằng tập các đầu mút của các khoảng của tất cả các bước $C_n$ là đếm được. Suy ra phần lớn các điểm của $C$ không phải là các đầu mút như vậy.
:::

::: exercise exr:cpt-l1-ball {level=2}
Cho $B$ là hình cầu đóng đơn vị của $\ell^1$.

1. Chứng minh rằng $B$ không compact, bằng các vectơ đơn vị.
2. Cho $U_0$ là tập các $x \in \ell^1$ với $|x_k| < \tfrac12$ với mọi $k$, và cho $U_n$ là tập các $x$ với $|x_n| > \tfrac13$. Chứng minh rằng các tập này mở trong $\ell^1$ và phủ $B$, và không họ con hữu hạn nào phủ $B$.
3. Chứng minh rằng tập các $x \in \ell^1$ với $|x_n| \le 2^{-n}$ với mỗi $n$ là compact.
:::

::: exercise exr:cpt-discrete {level=2}
1. Chứng minh rằng một không gian mêtric với mêtric rời rạc là compact khi và chỉ khi nó hữu hạn.
2. Cho $K$ là một tập compact của một không gian mêtric trong đó mỗi điểm là một điểm cô lập của $K$. Chứng minh rằng $K$ hữu hạn.
3. Chứng minh rằng một không gian mêtric compact vô hạn có một điểm không cô lập.
:::

::: exercise exr:cpt-compact-lean {level=2 lean=true}
Trong Mathlib, `IsCompact s` nói rằng mỗi phủ mở của tập `s` có một phủ con hữu hạn, và `Bornology.IsBounded s` nói rằng `s` bị chặn. Hãy chứng minh trong Lean rằng `Set.Icc (0 : ℝ) 1` compact, bằng `isCompact_Icc`. Sau đó chứng minh rằng một tập compact của một không gian mêtric là đóng và bị chặn, bằng `IsCompact.isClosed` và `IsCompact.isBounded`, và một tập đóng bị chặn của $\mathbb{R}$ là compact, bằng `Metric.isCompact_of_isClosed_isBounded`.
:::

::: lean exr:cpt-compact-lean
:::

::: exercise exr:cpt-lebesgue-fails {level=2}
1. Chứng minh rằng phủ của $(0, 1]$ bởi các khoảng $(1/n, 2)$ không có số Lebesgue.
2. Cho $A = \{ n : n \ge 2 \} \cup \{ n + 1/n : n \ge 2 \}$ trong $\mathbb{R}$. Chứng minh rằng $A$ đóng. Phủ mỗi điểm của $A$ bởi một khoảng mở không chứa điểm nào khác của $A$, và chứng minh rằng phủ này không có số Lebesgue.
3. Cho $X$ là một không gian mêtric hoàn toàn bị chặn trong đó mỗi phủ mở có một số Lebesgue. Chứng minh rằng $X$ compact.
:::

::: exercise exr:cpt-tb-cauchy-subsequence {level=3}
1. Chứng minh rằng một tập $A$ của một không gian mêtric là hoàn toàn bị chặn khi và chỉ khi mỗi dãy trong $A$ có một dãy con là dãy Cauchy.
2. Suy ra một không gian mêtric là hoàn toàn bị chặn khi và chỉ khi bổ sung đầy đủ của nó (@def:cmpl-completion) là compact.
3. Chứng minh rằng $\mathbb{Q} \cap [0, 1]$ hoàn toàn bị chặn, và tìm bổ sung đầy đủ của nó.
:::

::: exercise exr:cpt-hilbert-diagonal {level=3}
Cho $H$ là khối lập phương Hilbert của @def:cpt-hilbert-cube.

1. Chứng minh rằng một dãy $(x^{(k)})$ của $H$ hội tụ về $x \in H$ đối với $d_2$ khi và chỉ khi $x^{(k)}_n \to x_n$ với mỗi $n$.
2. Từ @thm:cpt-countable-product, hãy suy ra một chứng minh thứ hai rằng $H$ compact.
3. Chứng minh rằng phần 1 không còn đúng trên hình cầu đóng đơn vị của $\ell^2$: tìm một dãy trong đó mà mỗi số hạng hội tụ nhưng dãy không hội tụ đối với $d_2$.
:::

::: exercise exr:cpt-l2-tails {level=3}
Cho $K \subseteq \ell^2$. Ta nói $K$ có đuôi nhỏ đều khi với mỗi $\varepsilon > 0$ có một $N$ với $\sum_{n > N} x_n^2 < \varepsilon^2$ với mỗi $x \in K$.

1. Chứng minh rằng nếu $K$ đóng, bị chặn và có đuôi nhỏ đều, thì $K$ compact.
2. Chứng minh rằng một tập compact của $\ell^2$ có đuôi nhỏ đều. Dùng một $\varepsilon$-lưới hữu hạn.
3. Cho $c_n \ge 0$. Chứng minh rằng tập các $x \in \ell^2$ với $|x_n| \le c_n$ với mỗi $n$ là compact khi và chỉ khi $\sum c_n^2$ hội tụ.
:::

::: exercise exr:cpt-box-dimension {level=3}
Cho $N(s)$ là số nhỏ nhất các khoảng độ dài $s$ phủ tập Cantor $C$.

1. Chứng minh rằng $N(s)$ không tăng khi $s$ tăng. Với $3^{-n-1} \le s \le 3^{-n}$, dùng @eq:cpt-cantor-boxes để chặn $\log N(s) / \log(1/s)$ từ cả hai phía, và chứng minh rằng nó tiến tới $\log 2 / \log 3$ khi $s \to 0$.
2. Đặt $D_0 = [0, 1]$, và cho $D_{n+1}$ giữ lại hai phần tư ngoài cùng của mỗi khoảng của $D_n$, để $D_1 = [0, \tfrac14] \cup [\tfrac34, 1]$. Chứng minh rằng $D = \bigcap_n D_n$ compact và không đếm được, và giới hạn của phần 1 đối với $D$ là $\tfrac12$.
:::

::: exercise exr:cpt-cantor-sum {level=3}
1. Chứng minh rằng mỗi $z \in [0, 1]$ bằng $(x + y)/2$ với một cặp $x, y \in C$ nào đó. Viết $z$ trong cơ số 3, và tách mỗi chữ số $0$, $1$ hoặc $2$ thành nửa tổng của hai chữ số $0$ hoặc $2$.
2. Suy ra $C + C = \{ x + y : x, y \in C \}$ là khoảng $[0, 2]$.
3. Chứng minh rằng $C - C = \{ x - y : x, y \in C \}$ là $[-1, 1]$. Dùng tính chất $1 - y \in C$ với $y \in C$.
:::

::: exercise exr:cpt-borel-countable {level=4 source=borel1895}
Định lý phủ của Borel nói rằng nếu đếm được khoảng mở $J_1, J_2, \dots$ phủ một khoảng đóng bị chặn $[a, b]$, thì hữu hạn khoảng trong số đó phủ nó. Hãy chứng minh định lý này bằng tính đầy đủ của $\mathbb{R}$ và không dùng @thm:cpt-heine-borel.

1. Giả sử không họ con hữu hạn nào phủ $[a, b]$, và đặt $K_n = [a, b] \setminus (J_1 \cup \dots \cup J_n)$. Chứng minh rằng mỗi $K_n$ là một tập đóng khác rỗng và $K_1 \supseteq K_2 \supseteq \cdots$.
2. Cho $m_n$ là phần tử nhỏ nhất của $K_n$. Chứng minh rằng $m_n$ tồn tại, dãy $(m_n)$ không giảm, và giới hạn $m$ của nó nằm trong mỗi $K_n$.
3. Đi đến một mâu thuẫn từ khoảng $J_k$ chứa $m$.
4. Mỗi tập mở của $\mathbb{R}$ là hợp của các khoảng mở có đầu mút hữu tỉ. Dùng điều này để suy ra từ định lý của Borel rằng mỗi phủ mở của $[a, b]$ có một phủ con hữu hạn.
:::

::: exercise exr:cpt-cantor-image {level=4 source=kechris1995}
Cho $K$ là một không gian mêtric compact khác rỗng. Một ánh xạ $f \colon C \to K$ là liên tục khi $x_k \to x$ trong $C$ kéo theo $f(x_k) \to f(x)$ trong $K$. Bài tập này chứng minh rằng tồn tại một ánh xạ liên tục từ $C$ lên $K$.

1. Cho $L$ là một tập compact khác rỗng của $K$ và cho $\varepsilon > 0$. Chứng minh rằng $L$ là hợp của $2^m$ tập đóng khác rỗng có đường kính không quá $\varepsilon$, với một $m$ nào đó, trong đó các tập có thể lặp lại.
2. Dựng các tập đóng khác rỗng $K_w \subseteq K$, mỗi tập cho một từ hữu hạn $w$ gồm các chữ 0 và 1, với $K_\emptyset = K$, với $K_w = K_{w0} \cup K_{w1}$, và với $\sup_{|w| = n} \operatorname{diam} K_w \to 0$ khi $n \to \infty$. Dùng phần 1 cho các khối chữ cái.
3. Với $\sigma \in \{0, 1\}^{\mathbb{N}}$, chứng minh rằng các tập $K_{\sigma_1 \dots \sigma_n}$ có đúng một điểm chung $g(\sigma)$. Chứng minh rằng $g$ ánh xạ $\{0, 1\}^{\mathbb{N}}$ lên $K$, và $g(\sigma)$ và $g(\tau)$ gần nhau khi $\sigma$ và $\tau$ trùng nhau trên một từ đầu dài.
4. Suy ra $f = g \circ \varphi^{-1}$, với $\varphi$ từ @eq:cpt-cantor-map, là một ánh xạ liên tục từ $C$ lên $K$.
:::

::: exercise exr:cpt-box-count {level=2 compute=true}
1. Viết một chương trình liệt kê các đầu mút trái của $2^m$ khoảng của $C_m$ dưới dạng các số nguyên trên $3^m$. Với $m = 10$ và $n = 0, \dots, 10$, đếm các hộp $[j 3^{-n}, (j + 1) 3^{-n})$ chứa một đầu mút trái, và kiểm tra rằng số đếm được là $2^n$.
2. Với $m = 14$, đếm các hộp cạnh $2^{-n}$ chứa một đầu mút trái, với $n = 4, \dots, 20$. Khớp một đường thẳng với các điểm $(n \log 2, \log N_n)$ và so sánh hệ số góc của nó với $\log 2 / \log 3$.
3. Lặp lại phần 2 cho tập $D$ của @exr:cpt-box-dimension, với các đầu mút trái viết trong cơ số 4 với các chữ số 0 và 3.
:::

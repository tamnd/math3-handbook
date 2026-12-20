---
title: Bài tập
source: content/N3-real-analysis/05-continuous-maps/exercises.md
source_hash: "4d12d5b3"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcont-epsilon-delta {level=1}
Hãy chứng minh bằng $\varepsilon$ và $\delta$, không dùng @prop:mcont-composition, rằng các ánh xạ sau đây là liên tục.

1. Tích $(x, y) \mapsto xy$ từ $\mathbb{R}^2$ với $d_\infty$ vào $\mathbb{R}$, tại điểm $(a, b)$. Dùng $xy - ab = (x - a) y + a (y - b)$.
2. Ánh xạ $x \mapsto 1/x$ trên $(0, \infty)$, tại điểm $a$. Chứng minh rằng $\delta = \min(a/2, a^2 \varepsilon / 2)$ thỏa mãn.
3. Ánh xạ $(x, y) \mapsto \max(x, y)$ từ $\mathbb{R}^2$ với $d_\infty$ vào $\mathbb{R}$. Chứng minh rằng nó là một ánh xạ Lipschitz với hằng số $1$.
:::

::: exercise exr:mcont-evaluation-lipschitz {level=1}
Cho $C[0, 1]$ mang khoảng cách đều $d_\infty$.

1. Chứng minh rằng $f \mapsto f(0) + f(1)$ là một ánh xạ Lipschitz với hằng số $2$, và không hằng số nào nhỏ hơn thỏa mãn.
2. Chứng minh rằng $f \mapsto \max_{[0, 1]} f$ là một ánh xạ Lipschitz với hằng số $1$.
3. Chứng minh rằng $f \mapsto \int_0^1 f(t)^2\, dt$ liên tục, và nó không phải là một ánh xạ Lipschitz. Dùng các hàm hằng $f = c$.
:::

::: exercise exr:mcont-half-line {level=1}
1. Chứng minh rằng $x \mapsto x/(1 - x)$ là một phép đồng phôi từ $(0, 1)$ lên $(0, \infty)$, và tìm ánh xạ ngược của nó.
2. Tìm một phép đồng phôi từ $(0, 1)$ lên $\mathbb{R}$ được dựng từ ánh xạ của phần 1 và hàm lôgarit.
3. Chứng minh rằng hình tròn mở đơn vị của $\mathbb{R}^2$ đồng phôi với $\mathbb{R}^2$, bằng ánh xạ $x \mapsto x/(1 - d_2(x, 0))$.
:::

::: exercise exr:mcont-distance-continuous {level=2}
Cho $X$ là một không gian mêtric, và trang bị cho $X \times X$ mêtric tích $d_1((x, y), (x', y')) = d(x, x') + d(y, y')$ (@def:ms-product-metric).

1. Chứng minh rằng $|d(x, y) - d(x', y')| \le d(x, x') + d(y, y')$. Suy ra hàm khoảng cách $d \colon X \times X \to \mathbb{R}$ là một ánh xạ Lipschitz với hằng số $1$.
2. Suy ra $x_n \to x$ và $y_n \to y$ kéo theo $d(x_n, y_n) \to d(x, y)$.
3. Chứng minh rằng đường chéo $\{ (x, x) : x \in X \}$ đóng trong $X \times X$.
:::

::: exercise exr:mcont-lipschitz-uniform {level=2}
1. Chứng minh rằng hợp thành của một ánh xạ Lipschitz với hằng số $L_1$ và một ánh xạ Lipschitz với hằng số $L_2$ là một ánh xạ Lipschitz với hằng số $L_1 L_2$.
2. Chứng minh rằng một ánh xạ liên tục Hölder với một số mũ $\alpha$ nào đó là liên tục đều.
3. Cho $f \colon [a, b] \to \mathbb{R}$ thỏa mãn $|f(x) - f(y)| \le C |x - y|^\alpha$ với $\alpha > 1$. Chứng minh rằng $f$ khả vi với $f' = 0$, và suy ra $f$ là hàm hằng.
4. Chứng minh rằng một ánh xạ liên tục Hölder với số mũ $\alpha$ trên một không gian mêtric bị chặn là liên tục Hölder với mỗi số mũ $\beta < \alpha$.
:::

::: exercise exr:mcont-square-not-uniform {level=2}
1. Chứng minh rằng $f(x) = x^2$ không liên tục đều trên $\mathbb{R}$, bằng các điểm $n$ và $n + 1/n$.
2. Tìm môđun liên tục của $x^2$ trên $[-R, R]$, và kiểm tra rằng nó tiến tới $0$.
3. Chứng minh rằng $\sin(1/x)$ không liên tục đều trên $(0, 1]$, và $x \sin(1/x)$ thì liên tục đều.
4. Chứng minh rằng $\sqrt{x}$ liên tục đều trên $[0, \infty)$ và không phải là một hàm Lipschitz trên đó.
:::

::: exercise exr:mcont-closed-graph {level=2}
Đồ thị của một ánh xạ $f \colon X \to Y$ là tập $G = \{ (x, f(x)) : x \in X \}$ của $X \times Y$, với mêtric tích $d_1$.

1. Chứng minh rằng đồ thị của một ánh xạ liên tục là tập đóng.
2. Cho $f(x) = 1/x$ với $x \ne 0$ và $f(0) = 0$. Chứng minh rằng đồ thị của $f$ đóng trong $\mathbb{R}^2$ và $f$ không liên tục.
3. Cho $Y$ compact và đồ thị của $f$ đóng. Chứng minh rằng $f$ liên tục. Lấy $x_n \to x$, và chứng minh rằng mỗi dãy con của $f(x_n)$ có một dãy con của nó hội tụ về $f(x)$.
:::

::: exercise exr:mcont-pasting {level=2}
1. Cho $X = A \cup B$ với $A$ và $B$ đóng, và cho $f \colon X \to Y$ liên tục trên $A$ và trên $B$. Chứng minh rằng $f$ liên tục, bằng (3) của @thm:mcont-open-preimage.
2. Chứng minh rằng điều tương tự vẫn đúng nếu $A$ và $B$ mở.
3. Chứng minh bằng một ví dụ với $X = \mathbb{R}$ rằng khẳng định không còn đúng nếu $A$ đóng và $B$ mở.
4. Chứng minh rằng ánh xạ bằng $x \mapsto x$ trên $[0, 1]$ và bằng $x \mapsto 2 - x$ trên $[1, 2]$ là liên tục.
:::

::: exercise exr:mcont-lean {level=2 lean=true}
Trong Mathlib, `Continuous f` nói rằng `f` liên tục, và `LipschitzWith K f` nói rằng `f` là một ánh xạ Lipschitz với hằng số `K`. Hãy chứng minh trong Lean rằng $x \mapsto d(x, p)$ liên tục trên một không gian mêtric, bằng `Continuous.dist`, và hàm khoảng cách liên tục trên $X \times X$, bằng `continuous_dist`. Chứng minh rằng một ánh xạ Lipschitz là liên tục, bằng `LipschitzWith.continuous`. Sau đó suy ra dạng $\varepsilon$ và $\delta$ của tính liên tục từ `Metric.continuous_iff`.
:::

::: lean exr:mcont-lean
:::

::: exercise exr:mcont-closed-map {level=3}
Một ánh xạ $f \colon X \to Y$ là đóng khi $f(F)$ đóng trong $Y$ với mỗi tập đóng $F$ của $X$.

1. Chứng minh rằng một ánh xạ liên tục từ một không gian compact vào một không gian mêtric là ánh xạ đóng.
2. Chứng minh rằng một song ánh liên tục đóng là một phép đồng phôi. Từ đó suy ra lại @thm:mcont-compact-bijection.
3. Chứng minh rằng ánh xạ $f$ của @ex:mcont-circle-bijection không đóng, bằng tập đóng $[\pi, 2\pi)$ của $[0, 2\pi)$.
4. Chứng minh rằng phép chiếu $(x, y) \mapsto x$ từ $\mathbb{R}^2$ vào $\mathbb{R}$ không đóng, bằng đường hypebol $xy = 1$. Chứng minh rằng thu hẹp của nó trên $\mathbb{R} \times K$ là đóng khi $K$ compact.
:::

::: exercise exr:mcont-heine-cantor-lebesgue {level=3}
Hãy chứng minh @thm:mcont-heine-cantor bằng một số Lebesgue. Cho $f \colon K \to Y$ liên tục trên không gian compact $K$, và cho $\varepsilon > 0$.

1. Chứng minh rằng các tập $U_x = f^{-1}(B(f(x), \varepsilon/2))$, với $x \in K$, tạo thành một phủ mở của $K$.
2. Cho $\delta$ là một số Lebesgue của phủ này (@thm:cpt-lebesgue-number). Chứng minh rằng $d(y, z) < \delta$ kéo theo $d(f(y), f(z)) < \varepsilon$.
3. Giải thích vì sao chứng minh không còn đúng trên $(0, 1]$ với $f(x) = 1/x$.
:::

::: exercise exr:mcont-circle-interval {level=3}
Cho $S$ là đường tròn đơn vị của $\mathbb{R}^2$. Bài tập này chứng minh rằng $S$ và $[0, 1]$ không đồng phôi, dù cả hai đều compact, bằng cách bỏ đi một điểm.

1. Giả sử $h \colon S \to [0, 1]$ là một phép đồng phôi, và cho $p \in S$ với $h(p) = \tfrac12$. Chứng minh rằng có một ánh xạ liên tục $\gamma \colon [0, 1] \to S$ với $p$ không nằm trong ảnh của nó, $h(\gamma(0)) < \tfrac12$ và $h(\gamma(1)) > \tfrac12$. Dùng một cung của đường tròn.
2. Áp dụng định lý giá trị trung gian (@thm:intermediate-value) cho $h \circ \gamma$, và đi đến một mâu thuẫn.
3. Chứng minh theo cùng cách rằng $\mathbb{R}^2$ và $\mathbb{R}$ không đồng phôi.
4. Chứng minh rằng $[0, 1]$ và $[0, 1)$ không đồng phôi, và $(0, 1)$ và $[0, 1)$ không đồng phôi.
:::

::: exercise exr:mcont-totally-bounded-image {level=3}
1. Cho $f \colon X \to Y$ liên tục đều và cho $A \subseteq X$ hoàn toàn bị chặn. Chứng minh rằng $f(A)$ hoàn toàn bị chặn.
2. Chứng minh rằng một ánh xạ liên tục không nhất thiết biến một tập hoàn toàn bị chặn thành một tập hoàn toàn bị chặn.
3. Suy ra một hàm liên tục đều trên một tập bị chặn của $\mathbb{R}^m$ là bị chặn.
4. Cho $f \colon (0, 1) \to \mathbb{R}$ liên tục đều. Chứng minh rằng $f$ thác triển được thành một hàm liên tục trên $[0, 1]$, bằng @thm:cmpl-extension.
:::

::: exercise exr:mcont-distance-compact-closed {level=3}
Với các tập khác rỗng $A$ và $B$ của một không gian mêtric, đặt $d(A, B) = \inf \{ d(a, b) : a \in A, b \in B \}$.

1. Cho $K$ và $L$ là các tập compact khác rỗng. Chứng minh rằng có các điểm $a \in K$ và $b \in L$ với $d(a, b) = d(K, L)$.
2. Cho $K$ compact và $F$ đóng trong $\mathbb{R}^m$, cả hai đều khác rỗng. Chứng minh rằng có các điểm $a \in K$ và $b \in F$ với $d(a, b) = d(K, F)$. Dùng tập đóng bị chặn gồm các điểm của $F$ có khoảng cách không quá $d(K, F) + 1$ tới $K$.
3. Chứng minh rằng phần 2 không còn đúng trong $\ell^2$. Dùng tập $K = \{ 0 \}$ và các điểm $(1 + 1/n) e^{(n)}$.
:::

::: exercise exr:mcont-tietze {level=4 source=tietze1915}
Năm 1915, Tietze đã chứng minh rằng một hàm liên tục trên một tập đóng của một không gian mêtric thác triển được lên toàn không gian, với cùng các cận khi nó bị chặn. Cho $A$ là một tập đóng khác rỗng của một không gian mêtric $X$ và cho $f \colon A \to [-1, 1]$ liên tục.

1. Cho $u \colon A \to [-c, c]$ liên tục, với $c > 0$. Chứng minh rằng có một hàm liên tục $v \colon X \to [-c/3, c/3]$ với $|u(x) - v(x)| \le 2c/3$ với mọi $x \in A$. Dùng @prop:mcont-urysohn cho các tập nơi $u \le -c/3$ và nơi $u \ge c/3$, và xét trường hợp một trong hai tập là rỗng.
2. Áp dụng phần 1 lặp đi lặp lại, cho $f$ rồi cho các sai số, và nhận được các hàm liên tục $v_n \colon X \to \mathbb{R}$ với $|v_n| \le \tfrac13 (\tfrac23)^{n-1}$ và $|f - (v_1 + \dots + v_n)| \le (\tfrac23)^n$ trên $A$.
3. Chứng minh rằng $F = \sum_n v_n$ là một hàm liên tục trên $X$ với giá trị trong $[-1, 1]$ và với $F = f$ trên $A$. Về tính liên tục, hãy so sánh $F$ với một tổng riêng trên một hình cầu và dùng một lập luận với $\varepsilon/3$.
4. Cho $f \colon A \to \mathbb{R}$ liên tục và không bị chặn. Chứng minh rằng $f$ thác triển được thành một hàm liên tục trên $X$. Áp dụng phần 3 cho hợp thành của một phép đồng phôi từ $\mathbb{R}$ lên $(-1, 1)$ với $f$, và sửa thác triển trên tập đóng nơi nó nhận các giá trị $\pm 1$.
:::

::: exercise exr:mcont-hilbert-curve {level=4 source=hilbert1891}
Năm 1891, Hilbert đã đưa ra một ánh xạ liên tục từ $[0, 1]$ lên hình vuông $Q = [0, 1]^2$. Với $n \ge 0$, chia $Q$ thành $4^n$ hình vuông đóng cạnh $2^{-n}$ và chia $[0, 1]$ thành $4^n$ khoảng $I_{n,k} = [k 4^{-n}, (k + 1) 4^{-n}]$. Hilbert liệt kê các hình vuông thành $Q_{n,0}, \dots, Q_{n,4^n - 1}$, sao cho hai hình vuông có số thứ tự liên tiếp có chung một cạnh, và sao cho $Q_{n,k}$ là hợp của $Q_{n+1,4k}, \dots, Q_{n+1,4k+3}$. Hãy coi một cách liệt kê như vậy là đã có.

1. Với mỗi $n$, cho $h_n \colon [0, 1] \to Q$ là một ánh xạ liên tục với $h_n(I_{n,k}) \subseteq Q_{n,k}$ với mỗi $k$, chẳng hạn đường gấp khúc qua tâm của các hình vuông. Chứng minh rằng $d_2(h_m(t), h_n(t)) \le \sqrt 2 \cdot 2^{-n}$ với $m \ge n$ và mọi $t$.
2. Suy ra $h_n$ hội tụ đều về một ánh xạ liên tục $h \colon [0, 1] \to Q$, và $h(I_{n,k}) \subseteq Q_{n,k}$.
3. Chứng minh rằng $h$ là toàn ánh. Dùng @thm:mcont-compact-image, và chứng minh rằng $h([0, 1])$ đóng và cắt mỗi hình vuông $Q_{n,k}$.
4. Chứng minh rằng $d_2(h(s), h(t)) \le \sqrt 5 \cdot 2^{-n}$ khi $|s - t| \le 4^{-n}$. Suy ra $h$ liên tục Hölder với số mũ $\tfrac12$.
5. Chứng minh rằng $h$ không phải là đơn ánh, bằng @thm:mcont-compact-bijection và phương pháp của @exr:mcont-circle-interval.
:::

::: exercise exr:mcont-modulus-compute {level=2 compute=true}
1. Viết một chương trình cho @alg:mcont-modulus. Kiểm tra nó trên $\sqrt{x}$ tại các điểm $i/1024$, $i = 0, \dots, 1024$, so với $\omega(\delta) = \sqrt{\delta}$, và so với phép kiểm tra mọi cặp điểm trên dữ liệu ngẫu nhiên.
2. Cho $f(x) = x \log x$ trên $[0, 1]$, với $f(0) = 0$. Tính môđun liên tục của các mẫu tại các điểm $i/4096$ với các bước $\delta = 2^{-k}$, $k = 2, \dots, 10$. So sánh nó với $\delta \log(1/\delta)$, và khớp một đường thẳng với các điểm $(\log \delta, \log \omega(\delta))$. Hàm $f$ có phải là một hàm Lipschitz không? Nó có liên tục Hölder với số mũ $\tfrac12$ không?
3. Cho $W(x) = \sum_{k=0}^{11} 2^{-k/2} \cos(2^k \pi x)$. Lặp lại phần 2 cho $W$, và so sánh hệ số góc với $\tfrac12$.
:::

---
title: Bài tập
source: content/D4-probabilistic-method/06-dependent-random-choice/exercises.md
source_hash: "ffd6ab23"
translator: agent
reviewed_by: ""
---

::: exercise exr:drch-numbers {level=1}
Cho $n = 1000$, $d = 300$, $r = 2$ và $m = 10$. Hãy tính vế trái của @eq:drch-condition với $t = 1, \dots, 5$. $t$ nào tốt nhất, @thm:drch-lemma cho $a$ nào, và chứng minh của nó cho cỡ nào?
:::

::: exercise exr:drch-cube-degrees {level=1}
Với hình lập phương $Q_4$, hãy tìm số đỉnh, bậc của mỗi đỉnh, số cạnh và cỡ của hai phần. So sánh cận của @cor:drch-cube cho $r(Q_4)$ với cận $2^{3d}$.
:::

::: exercise exr:drch-subdivision-count {level=1}
Chứng minh rằng phép chia nhỏ bậc 1 của $K_k$ có $k(k + 1)/2$ đỉnh và $k(k - 1)$ cạnh, và kiểm tra các số này với $k = 5$ trong @fig:drch-subdivision. Chứng minh rằng $k(k + 1)/2 \le k^2$ với mỗi $k \ge 1$.
:::

::: exercise exr:drch-common-q3 {level=1}
Trong hình lập phương $Q_3$, hãy tìm số đỉnh kề chung của hai đỉnh có khoảng cách 1, 2 và 3. Tìm một tập 4 đỉnh của $Q_3$ trong đó mỗi 2 đỉnh có đúng 2 đỉnh kề chung.
:::

::: exercise exr:drch-embedding-tight {level=2}
Sửa @lem:drch-embedding để mỗi $r$ đỉnh của $U$ có ít nhất $a + b - 1$ đỉnh kề chung. Chứng minh rằng $G$ vẫn chứa $H$. Chứng minh của bạn dùng việc không đỉnh nào kề với chính nó ở đâu? Hãy chỉ ra bằng một ví dụ rằng $a + b - 2$ đỉnh kề chung là không đủ.
:::

::: exercise exr:drch-kst-compare {level=2}
Với $s = 2$ và $t = 2, 3, 10$, hãy tính ba hằng số $c$ trong các cận dạng $c \, n^{3/2}$ cho $\operatorname{ex}(n, K_{2,t})$. Dùng hằng số của @prop:drch-kst-again, hằng số $h = 2 + t$ của @thm:drch-turan-bipartite, và hằng số $\frac{1}{2} (t - 1)^{1/2}$ của @thm:tur-kst khi bỏ số hạng tuyến tính. Hằng số nào tốt nhất?
:::

::: exercise exr:drch-ramsey-families {level=2}
Dùng @thm:drch-ramsey-bipartite để chứng minh rằng $r(C_{2k}) \le 128 k$ với mỗi $k \ge 2$, và $r(K_{s,s}) \le s^2 \, 2^{s+4}$ với mỗi $s \ge 1$. So sánh cận thứ hai với cận dưới $r(K_{s,s}) \ge 2s$.
:::

::: exercise exr:drch-r-c4 {level=2}
Chứng minh rằng $r(C_4) = 6$. Với cận trên, lấy một đỉnh $v$ của $K_6$ có 3 cạnh cùng một màu. Với cận dưới, tô các cạnh của $K_5$ sao cho mỗi màu tạo thành một chu trình độ dài 5. So sánh với cận của @thm:drch-ramsey-bipartite.
:::

::: exercise exr:drch-subdivision-turan {level=2}
Cho $F$ là một đồ thị có $f \ge 1$ đỉnh và $q$ cạnh, và $F'$ là phép chia nhỏ bậc 1 của nó. Dùng @thm:drch-turan-bipartite để chứng minh rằng $\operatorname{ex}(n, F') < (f + q) \, n^{3/2}$. Suy ra $\operatorname{ex}(n, F') = O(n^{3/2})$ với mỗi $F$ cố định.
:::

::: exercise exr:drch-subdivision-random {level=2}
Cho $t \ge 1$ là một số nguyên, và đặt $p = n^{-1/2 - 1/(2t)}$.

1. Chứng minh rằng phép chia nhỏ bậc 1 của $K_{2t+2}$ có $v = (t + 1)(2t + 3)$ đỉnh và $e = (2t + 2)(2t + 1)$ cạnh.
2. Chứng minh rằng số trung bình các bản sao của nó trong $G(n, p)$ không quá $n^v p^e = n^{-(t+1)/t}$.
3. Dùng bất đẳng thức Markov (@thm:markov-inequality) để suy ra rằng $G(n, p)$ không có bản sao nào với xác suất ít nhất $1 - n^{-(t+1)/t}$.
:::

::: exercise exr:drch-lean-degrees {level=2 lean=true}
Trong Mathlib, một đồ thị hữu hạn là một `SimpleGraph V` với `[Fintype V]`, và `G.CliqueFree n` nói rằng $G$ không có clique nào có $n$ đỉnh.

1. Chứng minh trong Lean rằng một đồ thị có ít hơn $n$ đỉnh là `CliqueFree n`, bằng `SimpleGraph.cliqueFree_of_card_lt`. Suy ra một đồ thị có một clique $n$ đỉnh thì có ít nhất $n$ đỉnh, và giải thích vì sao điều này cho $r(H) \ge \lvert V(H) \rvert$.
2. Với `G.degree v` là bậc của `v`, hãy phát biểu và chứng minh
$$ \frac{\bigl( \sum_v d(v) \bigr)^{t+1}}{n^t} \le \sum_v d(v)^{t+1} $$
trên tập số thực, trong đó $n$ là số đỉnh. Dùng `pow_sum_div_card_le_sum_pow`. Sau đó thay tổng các bậc bằng $2e$ nhờ `SimpleGraph.sum_degrees_eq_twice_card_edges`, và giải thích đây là bước nào của chứng minh @thm:drch-lemma.
:::

::: exercise exr:drch-compute-t {level=2 compute=true}
Dùng `RandomBipartite`, `Choose` và `BipartiteBound` của `examples/D4/dependent`. Rút một đồ thị hai phía ngẫu nhiên có 100 đỉnh ở mỗi phần và $p = 1/2$. Với $r = 2$, $m = 10$ và $t = 1, \dots, 5$, chạy `Choose` với tập nguồn $Y$ cho 40 hạt giống, và so sánh trung bình của $\lvert U \rvert$ với cận @eq:drch-bipartite. $t$ nào cho các tập lớn nhất? Cận có phải là một chỉ dẫn tốt để chọn $t$ tốt nhất không?
:::

::: exercise exr:drch-no-repetition {level=3}
Sửa chứng minh của @thm:drch-lemma để $T$ là một tập ngẫu nhiên đều gồm $t$ đỉnh phân biệt, với $t \le n$.

1. Chứng minh rằng $\mathbb{P}(S \subseteq A) = \binom{\lvert N(S) \rvert}{t} / \binom{n}{t}$, và giá trị này không quá $(\lvert N(S) \rvert / n)^t$.
2. Chứng minh rằng $G$ có một tập $U$ như trong bổ đề với ít nhất $\sum_v \binom{d(v)}{t} / \binom{n}{t} - \binom{n}{r} (m/n)^t$ đỉnh.
3. Cho $G$ là $d$-chính quy. Chứng minh rằng số hạng thứ nhất mới không quá $d^t / n^{t-1}$, nên cách chọn có lặp lại cho một cận ít nhất cũng lớn bằng.
:::

::: exercise exr:drch-bipartite-host {level=3}
Cho $H$ như trong @thm:drch-turan-bipartite, với $r \le a$. Cho $G$ là một đồ thị hai phía với hai phần $X$ và $Y$, mỗi phần $n$ đỉnh, và có ít nhất $2h \, n^{2 - 1/r}$ cạnh. Dùng @eq:drch-bipartite để chứng minh rằng $G$ chứa một bản sao của $H$ với $A$ nằm trong $X$ và $B$ nằm trong $Y$.
:::

::: exercise exr:drch-cube-basic {level=3}
Cho $d \ge 2$, $N = 2^{3d}$, $t = \lceil 3d/2 \rceil$, $m = 2^d$ và $a = 2^{d-1}$. Gọi $G$ là đồ thị của màu có nhiều cạnh hơn trong một cách tô 2 màu $K_N$. Chứng minh rằng @eq:drch-condition đúng với $G$ khi $r = d$, và suy ra $r(Q_d) \le 2^{3d}$.
:::

::: exercise exr:drch-subdivision-general {level=3}
Cho $F$ là một đồ thị có $f \ge 2$ đỉnh và $q$ cạnh. Cho $G$ có $n$ đỉnh và ít nhất $\varepsilon n^2$ cạnh, và giả sử $f + q \le \varepsilon^3 n$ và $f \le \varepsilon \sqrt{n}$. Chứng minh rằng $G$ chứa phép chia nhỏ bậc 1 của $F$.
:::

::: exercise exr:drch-degenerate-embed {level=4 source=foxsudakov2011}
Fox và Sudakov nhúng các đồ thị suy biến bằng hai tập giàu [@foxsudakov2011, Lemma 7.1]. Cho $G$ có hai tập đỉnh $U_1$ và $U_2$ sao cho, với $k = 1, 2$, mỗi tập không quá $r$ đỉnh của $U_k$ có ít nhất $n$ đỉnh kề chung trong $U_{3-k}$. Chứng minh rằng $G$ chứa mọi đồ thị hai phía $r$-suy biến có $n$ đỉnh.
:::

::: exercise exr:drch-tight-subdivision {level=4 source=foxsudakov2011}
Fox và Sudakov chứng minh cận của Alon, Krivelevich và Sudakov bằng một phép đếm có trọng số [@foxsudakov2011, Theorem 8.1]. Cho $G$ có một tập $U$ gồm $k$ đỉnh sao cho, với mỗi $i$ thỏa $1 \le i \le \binom{k}{2}$, có ít hơn $i$ cặp của $U$ có ít hơn $i$ đỉnh kề chung nằm ngoài $U$. Chứng minh rằng $G$ chứa phép chia nhỏ bậc 1 của $K_k$. Sau đó chứng minh rằng mỗi đồ thị có $n$ đỉnh và $\varepsilon n^2$ cạnh có một tập như vậy với $k$ có cấp $\varepsilon \sqrt{n}$.
:::

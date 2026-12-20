---
title: Bài tập
source: content/D4-probabilistic-method/02-alterations/exercises.md
source_hash: "7556a7f9"
translator: agent
reviewed_by: ""
---

::: exercise exr:altr-ramsey-k6 {level=1}
Với $k = 6$, tính $n - \binom{n}{6} 2^{-14}$ với $n = 17, \dots, 22$, và tìm $n$ làm cho giá trị này lớn nhất. @thm:altr-ramsey-deletion cho cận dưới nào của $R(6, 6)$? So sánh nó với $n$ lớn nhất mà $\binom{n}{6} 2^{-14} < 1$, và với cận $2^{k/2}$ của Erdős.
:::

::: exercise exr:altr-dominating-cubic {level=1}
Tính cận của @thm:altr-dominating cho các đồ thị có bậc nhỏ nhất $\delta = 3$, dưới dạng một phần của $n$. Áp dụng nó cho đồ thị Petersen, và so sánh nó với cận dưới $n / (\Delta + 1)$. Tìm một tập thống trị của đồ thị Petersen có 3 đỉnh.
:::

::: exercise exr:altr-crossing-k6 {level=1}
Tính cận $m - 3n + 6$ của @prop:altr-crossing-euler cho $K_6$ và cho $K_7$. Dùng @fig:altr-crossing để tìm $\operatorname{cr}(K_6)$. Với $K_7$, so sánh cận này với số đếm $H(7)$ của Hill.
:::

::: exercise exr:altr-codes-15 {level=1}
Với $n = 15$ và $d = 5$, tính $V(15, 4)$, cận của @thm:altr-codes, cận tham lam $2^{15} / V(15, 4)$ và cận Hamming.
:::

::: exercise exr:altr-independent-p {level=2}
Cho $G$ có $n$ đỉnh và $m \ge n/2$ cạnh.

1. Làm lại chứng minh của @thm:altr-independent với $p$ tự do, và chứng minh rằng $\alpha(G) \ge np - mp^2$ với mỗi $p \in [0, 1]$.
2. Chứng minh rằng $p$ tốt nhất cho $\alpha(G) \ge n^2 / (4m)$, và đó là cận của định lý.
3. Vì sao chứng minh cần $m \ge n/2$?
:::

::: exercise exr:altr-hypergraph-independent {level=2}
Một siêu đồ thị 3-đều $H$ có $n$ đỉnh và $m \ge n/3$ cạnh, mỗi cạnh là một tập 3 đỉnh. Một tập đỉnh là độc lập nếu nó không chứa cạnh nào. Bằng một tập ngẫu nhiên và phép xóa một đỉnh khỏi mỗi cạnh nằm trong tập đó, hãy chứng minh rằng $H$ có một tập độc lập với ít nhất
$$ \frac{2}{3} \, n \sqrt{\frac{n}{3m}} $$
đỉnh.
:::

::: exercise exr:altr-short-cycles-count {level=2}
1. Chứng minh rằng kỳ vọng của số bản sao của $K_4$ trong $G(n, p)$ là $\binom{n}{4} p^6$.
2. Chứng minh rằng kỳ vọng của số chu trình độ dài $\ell$ đi qua đỉnh 1 trong $G(n, p)$ là $(n - 1)^{\underline{\ell - 1}} \, p^\ell / 2$.
3. Lấy tổng câu trả lời của phần 2 trên tất cả $n$ đỉnh, và giải thích vì sao kết quả bằng $\ell$ lần @eq:altr-cycles-mean.
:::

::: exercise exr:altr-greedy-steps {level=2}
Gọi $u_t$ là số đỉnh chưa bị thống trị sau $t$ bước của @alg:altr-greedy-dominating.

1. Chứng minh rằng tập tham lam có nhiều nhất $t + u_t$ đỉnh, với mỗi $t \ge 0$.
2. Chứng minh rằng $u_t \le n \bigl( 1 - (\delta + 1)/n \bigr)^t$.
3. Với $n = 100$ và $\delta = 9$, tìm $t$ làm cho $t + 100 \cdot 0.9^t$ nhỏ nhất. So sánh kết quả với cận của @thm:altr-dominating.
:::

::: exercise exr:altr-crossing-bipartite {level=2}
1. Theo @prop:planar-edge-bound, một đồ thị phẳng liên thông có $n \ge 3$ đỉnh và không có tam giác thì có nhiều nhất $2n - 4$ cạnh. Chứng minh rằng cùng cận đó đúng với mỗi đồ thị phẳng có $n \ge 3$ đỉnh và không có tam giác, dù liên thông hay không.
2. Như trong @prop:altr-crossing-euler, chứng minh rằng $\operatorname{cr}(G) \ge m - 2n + 4$ với mỗi đồ thị có $n \ge 3$ đỉnh và không có tam giác.
3. Suy ra $\operatorname{cr}(K_{3,3}) \ge 1$ và $\operatorname{cr}(K_{4,4}) \ge 4$.
:::

::: exercise exr:altr-rich-lines {level=2}
Cho $P$ là một tập $n$ điểm trong mặt phẳng, và cho $r \ge 2$. Dùng @thm:altr-szemeredi-trotter để chứng minh rằng số đường thẳng chứa ít nhất $r$ điểm của $P$ nhiều nhất là
$$ \frac{4096 \, n^2}{r^3} + \frac{16 n}{r} . $$
:::

::: exercise exr:altr-dominating-exact {level=3}
Cho $G$ có $n$ đỉnh và bậc nhỏ nhất $\delta \ge 1$.

1. Như trong chứng minh của @thm:altr-dominating, chứng minh rằng $\gamma(G) \le np + n (1 - p)^{\delta + 1}$ với mỗi $p \in [0, 1]$, không dùng bước $1 - p \le e^{-p}$.
2. Tìm $p$ làm cho vế phải nhỏ nhất, và chứng minh rằng giá trị nhỏ nhất là
$$ n \left( 1 - \frac{\delta}{\delta + 1} (\delta + 1)^{-1/\delta} \right) . $$
3. So sánh nó với @eq:altr-dominating khi $\delta = 3$.
:::

::: exercise exr:altr-crossing-best-p {level=3}
Trong chứng minh của @thm:altr-crossing-lemma, cận $\operatorname{cr}(G) \ge m/p^2 - 3n/p^3$ đúng với mỗi $p \in (0, 1]$. Tìm $p$ làm cho cận này lớn nhất, và chứng minh rằng $\operatorname{cr}(G) \ge 4 m^3 / (243 n^2)$ khi $m \ge 9n/2$. So sánh hằng số này với $1/64$.
:::

::: exercise exr:altr-unit-circles {level=3}
Cho $P$ là một tập $n$ điểm trong mặt phẳng.

1. Cho $C$ là một tập các đường tròn bán kính 1. Chứng minh rằng $I(P, C) \le c \bigl( n^{2/3} \lvert C \rvert^{2/3} + n + \lvert C \rvert \bigr)$ với một hằng số $c$. Làm theo chứng minh của @thm:altr-szemeredi-trotter, với các cung tròn thay cho các cạnh.
2. Suy ra rằng có nhiều nhất $c' n^{4/3}$ cặp điểm của $P$ ở khoảng cách 1.
:::

::: exercise exr:altr-r4k {level=3}
Làm theo chứng minh của @prop:altr-r3k với các bản sao của $K_4$ thay cho các tam giác, và $p = n^{-1/2}$. Chứng minh rằng $R(4, k) \ge c (k / \ln k)^2$ với một hằng số $c > 0$ và mọi $k$ lớn.
:::

::: exercise exr:altr-ajtai-averaging {level=4 source=ajtai1982}
Chứng minh đầu tiên của bổ đề giao cắt không dùng xác suất [@ajtai1982]. Hãy chứng minh một bổ đề giao cắt bằng cách lấy trung bình trên các tập có cỡ cố định. Cho $G$ có $n$ đỉnh và $m \ge 4n$ cạnh, cố định một hình vẽ tốt với $\operatorname{cr}(G)$ giao điểm, và cho $4 \le s \le n$. Lấy trung bình cận $x_H \ge m_H - 3 n_H$ trên mọi đồ thị con cảm sinh $H$ có $s$ đỉnh. Chọn $s$ để chứng minh $\operatorname{cr}(G) \ge c \, m^3 / n^2$ với một hằng số $c > 0$.
:::

::: exercise exr:altr-distinct-distances {level=4 source=szekely1997}
Székely đã dùng bổ đề giao cắt cho một câu hỏi của Erdős về khoảng cách [@szekely1997]. Cho $P$ là một tập $n$ điểm trong mặt phẳng, và gọi $t$ là số khoảng cách khác nhau giữa chúng. Chứng minh rằng $t \ge c \, n^{4/5}$ với một hằng số $c > 0$. Vẽ $nt$ đường tròn có tâm tại các điểm của $P$, với $t$ khoảng cách làm bán kính. Nối các điểm liên tiếp của $P$ trên mỗi đường tròn chứa ít nhất 3 điểm trong số đó. Chặn số cạnh nối cùng một cặp điểm nhiều lần.
:::

::: exercise exr:altr-dominating-compute {level=2 compute=true}
Dùng các hàm `Random`, `RandomDominating` và `GreedyDominating` của gói `examples/D4/deletion`. Với $n = 400$ và $q = 0.02, 0.05, 0.1, 0.2$, lấy ngẫu nhiên một đồ thị $G(n, q)$, tìm bậc nhỏ nhất $\delta$ của nó, và tính cận của @thm:altr-dominating. Chạy phương pháp ngẫu nhiên 20 lần với $p = \ln(\delta + 1)/(\delta + 1)$, và so sánh cỡ trung bình và cỡ của tập tham lam với cận. Phương pháp nào cho các tập nhỏ hơn? Trung bình của phương pháp ngẫu nhiên có luôn nằm dưới cận không?
:::

::: exercise exr:altr-lean-complement {level=2 lean=true}
Trong Mathlib, một đồ thị là một `SimpleGraph V`, phần bù của nó là `Gᶜ`, và `G.IsIndepSet s` nói rằng không có hai đỉnh nào của tập `s` kề nhau trong `G`. Hãy phát biểu và chứng minh trong Lean rằng `s` là một tập độc lập của `G` khi và chỉ khi nó là một clique của `Gᶜ`. Dùng `SimpleGraph.isClique_compl`. Sau đó giải thích vì sao @thm:altr-independent cho một clique của $\overline{G}$ với ít nhất $n/(2d)$ đỉnh.
:::

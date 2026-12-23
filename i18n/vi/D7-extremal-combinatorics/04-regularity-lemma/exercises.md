---
title: "Bài tập"
source: content/D7-extremal-combinatorics/04-regularity-lemma/exercises.md
source_hash: "870c15ad"
translator: agent
reviewed_by: ""
---

::: exercise exr:szrl-three-densities {level=1}
Cho $G$ có các đỉnh $1, \dots, 8$, và cho $i$ và $j$ kề nhau nếu $i - j$ đồng dư với $1$, $-1$ hoặc $4$ modulo 8. Đặt $A = \{1, 2, 3, 4\}$ và $B = \{5, 6, 7, 8\}$. Tìm $d(V, V)$, $d(A, B)$ và $d(\{1, 4\}, \{5, 8\})$. Với những $\varepsilon$ nào thì cặp cuối cùng là một nhân chứng cho thấy $(A, B)$ không $\varepsilon$-chính quy?
:::

::: exercise exr:szrl-complement {level=1}
1. Cho $A$ và $B$ rời nhau, và cho $(A, B)$ là một cặp $\varepsilon$-chính quy trong $G$. Chứng minh rằng $(A, B)$ là $\varepsilon$-chính quy trong đồ thị bù của $G$, với mật độ $1 - d(A, B)$.
2. Dùng một đồ thị có 2 đỉnh để chỉ ra rằng điều này sai với cặp $(V, V)$.
:::

::: exercise exr:szrl-single-vertices {level=1}
Cho $G$ có $n$ đỉnh và $m$ cạnh. Tìm năng lượng của phân hoạch thành các đỉnh đơn lẻ, và suy ra rằng mọi phân hoạch đều có năng lượng không quá $\frac{2m}{n^2}$. Với chu trình 4 đỉnh, tìm năng lượng của ba phân hoạch: một phần, hai cặp đỉnh đối nhau, và các đỉnh đơn lẻ.
:::

::: exercise exr:szrl-sparse-pair {level=1}
Cho $0 < \varepsilon \le 1$. Chứng minh rằng một cặp $(A, B)$ có $d(A, B) \le \varepsilon^3$ là $\varepsilon$-chính quy. Chứng minh điều tương tự khi $d(A, B) \ge 1 - \varepsilon^3$.
:::

::: exercise exr:szrl-slicing-constants {level=2}
Cho $A$ và $B$ rời nhau với $\lvert A \rvert = \lvert B \rvert$, và cho $A_0 \subseteq A$ và $B_0 \subseteq B$ có $\rho \lvert A \rvert$ đỉnh mỗi tập. Nối mọi đỉnh của $A_0$ với mọi đỉnh của $B_0$. Giữa $A$ và $B$ không có cạnh nào khác.

1. Cho $\varepsilon = \frac{1}{4}$ và $\rho = \frac{1}{8}$. Chứng minh rằng $(A, B)$ là $\varepsilon$-chính quy.
2. Cho $A' \supseteq A_0$ và $B' \supseteq B_0$ chứa một nửa số đỉnh của $A$ và của $B$. Tìm $d(A', B')$, và chứng minh rằng $(A', B')$ không $\frac{1}{4}$-chính quy. So sánh điều này với @lem:szrl-slicing.
3. Cho $\varepsilon = s^{-2}$ với một số nguyên $s \ge 2$, và cho $\alpha$ là một số hữu tỉ với $\varepsilon \le \alpha \le 1$. Tìm một cặp $\varepsilon$-chính quy và hai phần của nó, mỗi phần chiếm tỉ lệ $\alpha$, sao cho hai phần này không tạo thành một cặp $\frac{\varepsilon^{3/2}}{\alpha}$-chính quy.
:::

::: exercise exr:szrl-random-pair {level=2}
Cho $A$ và $B$ là hai tập rời nhau, mỗi tập có $k$ đỉnh, và cho $0 \le p \le 1$. Nối mỗi $a \in A$ với mỗi $b \in B$ với xác suất $p$, mọi lựa chọn đều độc lập với nhau. Cho $0 < \varepsilon \le 1$.

1. Chứng minh rằng $(A, B)$ là $\varepsilon$-chính quy với xác suất ít nhất $1 - 2 \cdot 4^k e^{-\varepsilon^4 k^2 / 2}$.
2. Cho $\varepsilon = 0.1$. Chứng minh rằng $k = 28\,000$ đỉnh là đủ để có xác suất ít nhất $0.99$.
:::

::: exercise exr:szrl-variance {level=2}
Cho $\mathcal{P}$ là một phân hoạch của tập đỉnh của $G$, với $n$ đỉnh và $m$ cạnh. Chọn các đỉnh $u$ và $v$ độc lập với nhau, mỗi đỉnh được chọn với xác suất $\frac{1}{n}$. Đặt $Z_{\mathcal{P}} = d(V_i, V_j)$ nếu $u \in V_i$ và $v \in V_j$.

1. Chứng minh rằng $\mathbb{E}[Z_{\mathcal{P}}] = d(V, V)$ và $q(\mathcal{P}) = d(V, V)^2 + \operatorname{Var}(Z_{\mathcal{P}})$.
2. Cho $\mathcal{Q}$ mịn hơn $\mathcal{P}$. Chứng minh rằng $\operatorname{Var}(Z_{\mathcal{Q}}) = \operatorname{Var}(Z_{\mathcal{P}}) + \mathbb{E}\big[ (Z_{\mathcal{Q}} - Z_{\mathcal{P}})^2 \big]$.
3. Khi nào thì $q(\mathcal{P}) = \frac{2m}{n^2}$? Mô tả đồ thị $G$ trong trường hợp này.
:::

::: exercise exr:szrl-unequal-parts {level=2}
Cho $G$ có $n$ đỉnh, và cho $\mathcal{P}$ gồm một phần $W$ có $n - k + 1$ đỉnh và $k - 1$ đỉnh đơn lẻ, trong đó $2 \le k \le n$.

1. Chứng minh rằng với mỗi $\varepsilon > 0$, trong $k^2$ cặp phần có thứ tự, có không quá $2k - 1$ cặp không $\varepsilon$-chính quy. Vậy với $k \ge \frac{2}{\varepsilon}$, có không quá $\varepsilon k^2$ cặp như thế, với mọi đồ thị $G$.
2. Cho $n \ge 40$ là số chẵn, cho $G$ gồm hai bản sao rời nhau của $K_{n/2}$, và cho $k - 1 \le \frac{n}{4}$. Chứng minh rằng $\mathcal{P}$ không $\frac{1}{3}$-chính quy theo nghĩa của @def:szrl-regular-partition.
:::

::: exercise exr:szrl-sparse-graphs {level=2}
Cho $0 < \varepsilon \le 1$, và cho $G$ có $n$ đỉnh và $m$ cạnh.

1. Chứng minh rằng phân hoạch có một phần là $\varepsilon$-chính quy nếu $2m \le \varepsilon^3 n^2$. Suy ra rằng điều này đúng với mọi đồ thị có $m \le n^{1.9}$ và $n \ge \left( \frac{2}{\varepsilon^3} \right)^{10}$.
2. Cho $m \le n^{1.9}$, và cho $k$ và $\delta > 0$ cố định. Chứng minh rằng với $n$ lớn, đồ thị rút gọn của mọi phân hoạch cân bằng thành $k$ phần đều không có cạnh, với bất kỳ $\varepsilon$ nào. Bổ đề chính quy cho ta biết điều gì về một đồ thị như vậy?
:::

::: exercise exr:szrl-four-cycles {level=2}
Cho $G$ có $n$ đỉnh và $m$ cạnh, và đặt $d = \frac{2m}{n^2}$.

1. Chứng minh $\hom(C_4, G) \ge d^4 n^4$ bằng bất đẳng thức Cauchy-Schwarz, không dùng trị riêng.
2. Suy ra rằng $G$ có ít nhất $d^4 n^4 - 2n^3$ chu trình 4 đỉnh có nhãn.
3. Theo phần 2, một đồ thị có 100 đỉnh và 2500 cạnh phải có bao nhiêu chu trình 4 đỉnh? Đồ thị $K_{50,50}$ có bao nhiêu?
:::

::: exercise exr:szrl-paley-17 {level=2}
1. Liệt kê các số chính phương khác 0 modulo 17. Tìm bậc và các số đỉnh kề chung trong đồ thị Paley $P(17)$, và từ đó tính $\hom(C_4, P(17))$.
2. Tìm các trị riêng cùng các bội của chúng, và từ đó tính lại chính con số ấy.
3. Chứng minh rằng với mỗi số nguyên tố $n \equiv 1 \pmod 4$ ta có $\hom(C_4, P(n)) = \left( \frac{n-1}{2} \right)^4 + \frac{(n-1)(n^2 + 6n + 1)}{16}$.
4. Đồ thị $P(17)$ có bao nhiêu tam giác? So sánh với con số $\frac{1}{6} \cdot \frac{17^3}{8}$ từ tính chất (b).
:::

::: exercise exr:szrl-wrong-eigenvalues {level=2}
1. Với $n$ chẵn, cho $G_n$ gồm hai bản sao rời nhau của $K_{n/2}$. Chứng minh rằng $2e(G_n) = \frac{1}{2} n^2 + o(n^2)$. Kiểm tra trực tiếp từng tính chất (a), (c), (d) và (e) của @thm:szrl-quasirandom với $p = \frac{1}{2}$.
2. Với $n$ chia hết cho 3, cho $T_n$ là đồ thị 3-phần đầy đủ với các phần có kích thước $\frac{n}{3}$. Tìm các trị riêng của nó. Chứng minh rằng $\lambda_2 = o(n)$, nhưng các đồ thị $T_n$ không tựa ngẫu nhiên với mật độ $\frac{2}{3}$. Phần nào của (e) sai?
:::

::: exercise exr:szrl-compute-energy {level=2 compute=true}
Dùng `Hidden`, `Energy` và `Greedy` của `examples/D7/regularity`.

1. Lấy bốn nhóm ẩn, mỗi nhóm 60 đỉnh, hạt giống 7, và các xác suất với các hàng $(0.8, 0.2, 0.5, 0.1)$, $(0.2, 0.7, 0.1, 0.6)$, $(0.5, 0.1, 0.3, 0.9)$ và $(0.1, 0.6, 0.9, 0.2)$. Bắt đầu với một phần và chạy sáu bước của `Greedy` với $\eta = 0.02$. So sánh các năng lượng với năng lượng của các nhóm ẩn.
2. Làm tương tự cho một nhóm 240 đỉnh với xác suất $0.5$ và hạt giống 7. Làm sao bạn có thể nhận ra từ các năng lượng rằng đồ thị này không có nhóm ẩn nào?
:::

::: exercise exr:szrl-lean-energy {level=2 lean=true}
Trong Mathlib, `P : Finpartition (univ : Finset V)` là một phân hoạch của một kiểu hữu hạn, `P.parts` là tập các phần của nó, và `G.edgeDensity A B` là $d(A, B)$ dưới dạng một số hữu tỉ.

1. Định nghĩa `P.energy G` của Mathlib khác @def:szrl-energy như thế nào? Chứng minh rằng năng lượng đó không quá 1.
2. Định nghĩa năng lượng của @def:szrl-energy, và chứng minh rằng nó không quá 1 nếu `V` khác rỗng.
:::

::: exercise exr:szrl-several-graphs {level=3}
Cho $G_1, \dots, G_r$ là các đồ thị trên cùng một tập đỉnh $V$. Cho $0 < \varepsilon \le 1$.

1. Chứng minh rằng có một số $M(\varepsilon, r)$ không phụ thuộc vào các đồ thị, và một phân hoạch của $V$ thành không quá $M(\varepsilon, r)$ phần, sao cho phân hoạch này $\varepsilon$-chính quy với mỗi $G_t$. (Cộng $r$ năng lượng.) Số bước phụ thuộc vào $r$ như thế nào?
2. Một sinh viên áp dụng @thm:szrl-regularity cho từng đồ thị và lấy phân hoạch mịn chung của $r$ phân hoạch. Chứng minh rằng cách này có thể thất bại: với mọi $n$ chẵn đủ lớn, có một đồ thị có $n$ đỉnh mà $\{V\}$ là $\frac{1}{4}$-chính quy, nhưng một phân hoạch thành các cặp đỉnh thì không. (Lấy một đồ thị ngẫu nhiên.)
:::

::: exercise exr:szrl-equitable-refinement {level=3}
Cho $0 < \varepsilon \le 1$ và $m_0 \ge 1$. Chứng minh rằng có $M = M(\varepsilon, m_0)$ với tính chất sau. Cho $G$ là một đồ thị có $n \ge M$ đỉnh, và cho $\mathcal{A}$ là một phân hoạch của $V$ có không quá $m_0$ phần. Khi đó có một phân hoạch cân bằng với $k \le M$ phần sao cho trong các cặp phần có thứ tự, có không quá $\varepsilon k^2$ cặp không $\varepsilon$-chính quy. Hơn nữa, trừ không quá $\varepsilon k$ phần, mọi phần của nó đều nằm trọn trong một phần của $\mathcal{A}$.

1. Tìm một phân hoạch cân bằng với đúng $k_0 = m_0 \lceil \frac{1}{\varepsilon} \rceil$ phần, trong đó có ít hơn $m_0$ phần không nằm trọn trong một phần của $\mathcal{A}$.
2. Trong mỗi bước của chứng minh của @thm:szrl-equitable, thay $\mathcal{Q}$ bằng phân hoạch mịn chung của nó với $\mathcal{A}$. Năng lượng và số phần thay đổi như thế nào?
3. Chọn các số $k_s$ và hoàn thành chứng minh.
:::

::: exercise exr:szrl-half-graph-count {level=3}
Cho $H_n$ là đồ thị nửa.

1. Cho $k \ge 1$ và $n \ge 8k$. Chứng minh rằng mọi phân hoạch cân bằng của $2n$ đỉnh của $H_n$ thành $k$ phần đều có tính chất sau: trong các cặp phần có thứ tự, có nhiều hơn $\frac{k}{9}$ cặp không $\frac{1}{16}$-chính quy. (Dùng các tập $I$ và $J$ trong chứng minh của @prop:szrl-half-graph. Có thể có bao nhiêu số $x$ ứng với cùng một cặp $(P, Q)$?)
2. Cho $k$ là số chẵn, và cho $n$ chia hết cho $\frac{k}{2}$. Tìm một phân hoạch cân bằng thành $k$ phần, sao cho với mỗi $\varepsilon > 0$, trong các cặp phần có thứ tự có không quá $k$ cặp không $\varepsilon$-chính quy.
3. Một phân hoạch $\varepsilon$-chính quy của đồ thị nửa cần nhiều nhất là bao nhiêu phần nếu $n$ lớn? So sánh với @prop:szrl-tower.
:::

::: exercise exr:szrl-bipartite {level=3}
Cho $0 \le p \le 1$. Với mỗi $n$, cho $G_n$ là một đồ thị hai phía với các phía $A_n$ và $B_n$, mỗi phía có $n$ đỉnh, và cho $e(A_n, B_n) = pn^2 + o(n^2)$. Với $u, v \in A_n$, đặt $c(u, v) = \lvert N(u) \cap N(v) \rvert$. Chứng minh rằng các tính chất sau tương đương với nhau.

(a) Giá trị lớn nhất của $\big\lvert e(X, Y) - p \lvert X \rvert \lvert Y \rvert \big\rvert$ trên mọi $X \subseteq A_n$ và $Y \subseteq B_n$ là $o(n^2)$.

(b) Ta có $\sum_{u, v \in A_n} c(u, v)^2 \le p^4 n^4 + o(n^4)$.

(c) Ta có $\sum_{u, v \in A_n} \lvert c(u, v) - p^2 n \rvert = o(n^3)$.

(d) Với mỗi $\varepsilon > 0$, cặp $(A_n, B_n)$ là $\varepsilon$-chính quy với mọi $n$ đủ lớn.

(Để đi từ (c) đến (d), dùng @prop:szrl-codegree-test.)
:::

::: exercise exr:szrl-common-neighbors {level=4 source=alonduke1994}
Cho $A$ và $B$ là các tập đỉnh khác rỗng với $a = \lvert A \rvert$, $b = \lvert B \rvert$ và $d = d(A, B)$, và đặt $c(u, v) = \lvert N(u) \cap N(v) \cap B \rvert$ với $u, v \in A$. Cho $0 < \varepsilon \le 1$ và $\theta = \frac{\varepsilon^5}{16}$. Các đỉnh kề chung cho biết một cặp có chính quy hay không, sai khác một lũy thừa của $\varepsilon$ [@alonduke1994]:

1. Chứng minh rằng $\sum_{u, v \in A} \big( c(u, v) - d^2 b \big) \ge 0$.
2. Giả sử $c(u, v) \le (d^2 + \theta) b$ với mọi cặp có thứ tự $(u, v)$ trong $a^2$ cặp, trừ không quá $\theta a^2$ cặp. Chứng minh rằng $\sigma(A, B) \le 4 \theta a^2 b$, và suy ra rằng $(A, B)$ là $\varepsilon$-chính quy.
3. Bây giờ cho $(A, B)$ là $\gamma$-chính quy với $0 < \gamma \le 1$. Chứng minh rằng $\lvert c(u, v) - d^2 b \rvert \le 2 \gamma b$ với mọi cặp có thứ tự $(u, v)$, trừ không quá $4 \gamma a^2$ cặp. (Cố định $u$ có bậc điển hình. Xét riêng trường hợp $\lvert N(u) \cap B \rvert < \gamma b$.)
4. Suy ra rằng số các cặp có thứ tự $(u, v)$ có $c(u, v) > (d^2 + \theta) b$ cho ta biết một trong hai điều: hoặc $(A, B)$ là $\varepsilon$-chính quy, hoặc nó không $\frac{\varepsilon^5}{64}$-chính quy.
:::

## Cùng trao đổi

- Giải thích cho một người bạn không biết gì về lý thuyết đồ thị rằng bổ đề chính quy nói gì về một bức hình đen trắng lớn, đối xứng qua đường chéo của nó.
- Năng lượng, số chu trình 4 đỉnh và số $\lVert f \rVert^2$ của @prop:szrl-rectangles đều là tổng các bình phương. Các bình phương cho thấy điều gì mà tổng của chính các số không cho thấy?
- *Dạy lại.* Vẽ đồ thị nửa với 8 và 8 đỉnh dưới dạng một ma trận trên bảng. Cho cả lớp cắt các hàng và các cột thành hai đoạn, rồi thành bốn đoạn, và đánh dấu các khối không phải là màu xám đều. Một cách chọn các phần khác có thể tránh được chúng không?
- Dự án: Lấy một mạng lưới có thật với vài trăm đỉnh. Chạy `Greedy` với một số giá trị của $\eta$ và vẽ đồ thị của năng lượng theo số bước. So sánh với một đồ thị ngẫu nhiên có cùng số cạnh. Các phần có ý nghĩa gì không?

---
title: Bài tập
source: content/D4-probabilistic-method/08-correlation-inequalities/exercises.md
source_hash: "a9bd5b09"
translator: agent
reviewed_by: ""
---

::: exercise exr:corr-list-upsets {level=1}
Liệt kê các tập trên của $\mathcal{P}([2])$. Những tập nào trong số đó cũng là tập dưới?
:::

::: exercise exr:corr-harris-g3 {level=1}
Trong $G(3, p)$, gọi $A$ là biến cố đồ thị có ít nhất một cạnh, và $B$ là biến cố nó có ít nhất hai cạnh. Tìm $\mathbb{P}_p(A)$, $\mathbb{P}_p(B)$ và $\mathbb{P}_p(A \cap B)$, rồi kiểm tra @thm:corr-harris. Với những $p$ nào thì khoảng chênh bằng $0$?
:::

::: exercise exr:corr-daykin-check {level=1}
Kiểm tra @eq:corr-daykin với $\mathcal{A} = \{\{1\}, \{2\}\}$ và $\mathcal{B} = \{\{1\}, [2]\}$. Tìm hai họ khác rỗng có dấu bằng trong @eq:corr-daykin.
:::

::: exercise exr:corr-tree-edges {level=1}
Đồ thị đầy đủ $K_4$ có $16$ cây khung. Cho $T$ là một trong số đó, được chọn đều. Tìm $\mathbb{P}(e \in T)$ với một cạnh $e$. Tìm $\mathbb{P}(e \in T, \, f \in T)$ với hai cạnh có chung một đỉnh, và với hai cạnh rời nhau, rồi so sánh với @prop:corr-spanning-tree.
:::

::: exercise exr:corr-conditioning {level=2}
Cho $Q$ là một tính chất tăng và $R$ là một tính chất giảm của đồ thị trên $[n]$, với $\mathbb{P}_p(R) > 0$. Chứng minh rằng $\mathbb{P}_p(Q \mid R) \le \mathbb{P}_p(Q)$. Suy ra rằng khi biết $G(n, p)$ phẳng, khả năng nó liên thông không lớn hơn khả năng liên thông của chính $G(n, p)$.
:::

::: exercise exr:corr-product-mixed {level=2}
Cho $\mathcal{U}_1, \dots, \mathcal{U}_k$ là các tập trên và $\mathcal{D}_1, \dots, \mathcal{D}_l$ là các tập dưới gồm các tập con của $[n]$, với $k, l \ge 1$. Gọi $\mathcal{I}$ là giao của cả $k + l$ họ. Chứng minh rằng $\mu_p(\mathcal{I}) \le \mu_p(\bigcap_i \mathcal{U}_i) \, \mu_p(\bigcap_j \mathcal{D}_j)$, và bất đẳng thức $\mu_p(\mathcal{I}) \le \prod_i \mu_p(\mathcal{U}_i) \prod_j \mu_p(\mathcal{D}_j)$ có thể sai.
:::

::: exercise exr:corr-daykin-downsets {level=2}
Cho $\mathcal{A}$ và $\mathcal{B}$ là các tập dưới gồm các tập con của $[n]$. Chứng minh rằng $\mathcal{A} \wedge \mathcal{B} = \mathcal{A} \cap \mathcal{B}$, rồi suy ra $|\mathcal{A}| \, |\mathcal{B}| \le 2^n \, |\mathcal{A} \cap \mathcal{B}|$ từ @cor:corr-daykin.
:::

::: exercise exr:corr-product-lsm {level=2}
Cho $\mu$ là một độ đo xác suất trên $\mathcal{P}([n])$ với $\mu(S) > 0$ cho mỗi $S$, và có dấu bằng trong @eq:corr-lsm với mọi $S, T$. Chứng minh rằng $\mu = \mu_p$ với một $p$ nào đó có mỗi $p_i$ thuộc $(0, 1)$.
:::

::: exercise exr:corr-holley-monotone {level=2}
Cho $p, q \in [0, 1]^n$ với $p_i \le q_i$ cho mỗi $i$. Chứng minh rằng $\mu_1 = \mu_p$ và $\mu_2 = \mu_q$ thỏa mãn @eq:corr-holley, rồi suy ra $\mu_p(\mathcal{U}) \le \mu_q(\mathcal{U})$ với mỗi tập trên $\mathcal{U}$.
:::

::: exercise exr:corr-bk-example {level=2}
Cho $n = 3$, gọi $\mathcal{A}$ là họ các tập giao với $\{1, 2\}$, và $\mathcal{B}$ là họ các tập giao với $\{2, 3\}$. Tìm $\mathcal{A} \square \mathcal{B}$. Với $p_1 = p_2 = p_3 = p$, so sánh $\mu_p(\mathcal{A} \square \mathcal{B})$ với $\mu_p(\mathcal{A}) \, \mu_p(\mathcal{B})$ và với $\mu_p(\mathcal{A} \cap \mathcal{B})$.
:::

::: exercise exr:corr-compute {level=2 compute=true}
Với $n = 2, \dots, 12$, rút $100$ cặp hàm tăng ngẫu nhiên trên $\mathcal{P}([n])$ và một độ đo tích ngẫu nhiên cho mỗi cặp. Tính mỗi khoảng chênh $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g]$ bằng @alg:corr-exact-mean, và báo cáo giá trị nhỏ nhất và lớn nhất. Sau đó kiểm tra @thm:corr-four-functions bằng @alg:corr-check-four trên các độ đo log-siêu môđula ngẫu nhiên với $n \le 6$.
:::

::: exercise exr:corr-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean với Mathlib: với hai tập dưới $\mathcal{A}, \mathcal{B}$ của `Finset (Fin n)`, ta có `#𝒜 * #ℬ ≤ 2 ^ n * #(𝒜 ∩ ℬ)`. Dùng `IsLowerSet.le_card_inter_finset`.
:::

::: exercise exr:corr-harris-chains {level=3}
Cho $m \ge 1$, và cho $X_1, \dots, X_n$ là các biến ngẫu nhiên độc lập nhận giá trị trong $\{0, 1, \dots, m\}$. Cho $f, g \colon \{0, \dots, m\}^n \to \mathbb{R}$ tăng theo từng tọa độ. Chứng minh rằng $\mathbb{E}[f(X) g(X)] \ge \mathbb{E}[f(X)] \, \mathbb{E}[g(X)]$ bằng quy nạp theo $n$, như trong chứng minh của @thm:corr-harris.
:::

::: exercise exr:corr-four-sublattice {level=3}
Cho $\mathcal{L} \subseteq \mathcal{P}([n])$ đóng đối với phép hợp và phép giao. Cho $\alpha, \beta, \gamma, \delta \colon \mathcal{L} \to [0, \infty)$ thỏa mãn @eq:corr-four-hyp với mọi $S, T \in \mathcal{L}$. Chứng minh rằng @eq:corr-four đúng với mọi $\mathcal{A}, \mathcal{B} \subseteq \mathcal{L}$. Suy ra bất đẳng thức FKG cho một độ đo log-siêu môđula trên $\mathcal{L}$.
:::

::: exercise exr:corr-holley-to-fkg {level=3}
Cho $\mu$ là một độ đo xác suất log-siêu môđula trên $\mathcal{P}([n])$, và cho $f, g$ tăng với $g \ge 0$ và $\mathbb{E}[g] > 0$. Áp dụng @thm:corr-holley cho $\mu_1 = \mu$ và $\mu_2 = \mu g / \mathbb{E}[g]$, rồi suy ra @thm:corr-fkg.
:::

::: exercise exr:corr-kleitman-sharp {level=3}
Cho $n \ge 1$ và $k > n$. Tìm kích thước lớn nhất của hợp của $k$ họ giao nhau gồm các tập con của $[n]$.
:::

::: exercise exr:corr-fkg-paper {level=4 source=fortuin1971}
Hãy đọc bài báo của Fortuin, Kasteleyn và Ginibre. Các tác giả phát biểu bất đẳng thức trên một dàn phân phối hữu hạn. Chứng minh dạng này từ @exr:corr-four-sublattice và định lý Birkhoff: mỗi dàn phân phối hữu hạn đẳng cấu với một họ tập hợp đóng đối với phép hợp và phép giao.
:::

::: exercise exr:corr-ahlswede-paper {level=4 source=ahlswede1978}
Hãy đọc bài báo của Ahlswede và Daykin, và so sánh chứng minh trong đó với chứng minh của @thm:corr-four-functions. Sau đó cho $\mathcal{A}$ là một họ các tập con của $[n]$, và gọi $\mathcal{A} - \mathcal{A}$ là họ các tập $S \setminus T$ với $S, T \in \mathcal{A}$. Chứng minh rằng $|\mathcal{A} - \mathcal{A}| \ge |\mathcal{A}|$.
:::

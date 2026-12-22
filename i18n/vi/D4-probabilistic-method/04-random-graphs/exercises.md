---
title: Bài tập
source: content/D4-probabilistic-method/04-random-graphs/exercises.md
source_hash: "daca88b3"
translator: agent
reviewed_by: ""
---

::: exercise exr:gnp-isolated-mean {level=1}
Cho $p = \ln n / n$. Chứng minh rằng trung bình của số đỉnh cô lập của $G(n, p)$ dần tới 1. Hãy tính trung bình này với $n = 100$ và $n = 1000$.
:::

::: exercise exr:gnp-pendant-triangle {level=1}
Cho $H$ là một tam giác cùng với một cạnh nữa nối một đỉnh của tam giác với một đỉnh mới. Hãy tính $d(H)$ và $m(H)$. Đồ thị $H$ có cân bằng không? Nó có cân bằng ngặt không? Ngưỡng xuất hiện của $H$ là gì?
:::

::: exercise exr:gnp-beta-two {level=1}
Tìm $\beta(2)$ chính xác tới ba chữ số từ $1 - \beta = e^{-2\beta}$, bằng @alg:gnp-giant-fraction hoặc bằng phương pháp chia đôi. Khoảng bao nhiêu đỉnh của $G(10^5, 2/10^5)$ nằm trong thành phần khổng lồ?
:::

::: exercise exr:gnp-union-coupling {level=2}
Cho $0 \le p \le p' \le 1$ và cho $r$ thỏa $1 - p' = (1 - p)(1 - r)$. Chứng minh rằng hợp của $G(n, p)$ và một $G(n, r)$ độc lập trên cùng tập đỉnh có phân phối của $G(n, p')$. Từ phép ghép cặp này, hãy suy ra phần 1 của @prop:gnp-monotone-coupling.
:::

::: exercise exr:gnp-bt-decreasing {level=2}
Cho $Q$ là một tính chất giảm không tầm thường, và cho $Q^c$ là tính chất của các đồ thị không thuộc $Q$. Chứng minh rằng $Q^c$ là tăng và không tầm thường, và suy ra từ @thm:gnp-bollobas-thomason rằng $Q$ có một hàm ngưỡng. Xác suất $\mathbb{P}_p(Q)$ thay đổi thế nào ở hai phía của hàm ngưỡng đó?
:::

::: exercise exr:gnp-edges-poisson {level=2}
Cho $p = 2a/n^2$ với một hằng số $a > 0$. Dùng @prop:gnp-factorial-moments để chứng minh rằng số cạnh của $G(n, p)$ hội tụ theo phân phối tới phân phối Poisson với trung bình $a$.
:::

::: exercise exr:gnp-degree-one {level=2}
Cho $p = (\ln n + \ln \ln n + c)/n$. Chứng minh rằng trung bình của số đỉnh bậc 1 dần tới $e^{-c}$, và trung bình của số đỉnh cô lập dần tới 0.
:::

::: exercise exr:gnp-gilbert-small {level=2}
Cho $C_n$ là xác suất để $G(n, p)$ liên thông, và $q = 1 - p$. Dùng hệ thức truy hồi của @rem:gnp-gilbert-recursion để viết $C_4$ thành một đa thức theo $p$ và $q$, và tính $C_4$ tại $p = 1/2$. Kiểm tra giá trị này bằng cách đếm các đồ thị liên thông trên 4 đỉnh được gán nhãn: 16 cây, và các đồ thị có 4, 5 và 6 cạnh.
:::

::: exercise exr:gnp-cycles-mean {level=2}
Cho $0 < c < 1$ và $p = c/n$. Chứng minh rằng trung bình của số chu trình của $G(n, p)$, với mọi độ dài, không vượt quá $\frac{1}{2} \ln \frac{1}{1 - c}$. Tính cận này với $c = 1/2$, và giải thích vì sao nó không dần tới vô cùng theo $n$.
:::

::: exercise exr:gnp-star-threshold {level=3}
Cho $X$ là số đỉnh có bậc ít nhất 3 trong $G(n, p)$. Không dùng @thm:gnp-subgraph-threshold, hãy chứng minh bằng mômen bậc nhất và mômen bậc hai của $X$ rằng $n^{-4/3}$ là một hàm ngưỡng cho tính chất $X \ge 1$. So sánh với $m(K_{1,3})$.
:::

::: exercise exr:gnp-components-count {level=2}
Cho $p = (\ln n + c)/n$, và cho $K$ là số thành phần liên thông của $G(n, p)$. Chứng minh rằng $K - 1$ hội tụ theo phân phối tới phân phối Poisson với trung bình $e^{-c}$.
:::

::: exercise exr:gnp-unicyclic {level=3}
Cho $0 < c < 1$ và $p = c/n$. Chứng minh rằng trung bình của số đỉnh của $G(n, p)$ nằm trong các thành phần có đúng một chu trình và có nhiều nhất $\ln^2 n$ đỉnh vẫn bị chặn khi $n \to \infty$. Gợi ý: một đồ thị liên thông trên $k$ đỉnh với $k$ cạnh là một cây khung cộng thêm một cạnh, và $c e^{1 - c} < 1$.
:::

::: exercise exr:gnp-rado-universal {level=3}
Cho $R$ là một đồ thị Rado.

1. Chứng minh rằng mọi đồ thị hữu hạn đều là một đồ thị con cảm sinh của $R$.
2. Chứng minh rằng $R$ bỏ đi một tập hữu hạn đỉnh vẫn là một đồ thị Rado.
3. Chứng minh rằng đồ thị bù của $R$ là một đồ thị Rado, và do đó đẳng cấu với $R$.
:::

::: exercise exr:gnp-sprinkling {level=3}
Cho $c > 1$, $p_2 = 1/(n \ln n)$ và $p_1$ thỏa $1 - c/n = (1 - p_1)(1 - p_2)$, sao cho $G(n, c/n)$ là hợp của $G(n, p_1)$ và một $G(n, p_2)$ độc lập. Giả sử rằng whp mọi thành phần của $G(n, p_1)$ có nhiều nhất $K \ln n$ hoặc ít nhất $n^{2/3}$ đỉnh. Chứng minh rằng whp các cạnh của $G(n, p_2)$ nối mọi thành phần có ít nhất $n^{2/3}$ đỉnh thành một. Gợi ý: chia các thành phần lớn thành hai nhóm, mỗi nhóm có ít nhất $n^{2/3}$ đỉnh, và đếm số cách chia.
:::

::: exercise exr:gnp-evolution {level=4 source=erdosrenyi1960}
Hãy đọc phần của bài báo về thành phần khổng lồ. Erdős và Rényi làm việc với $G(n, m)$ và $m \sim cn$, nên giá trị tới hạn của họ là $c = 1/2$. Hãy chuyển phát biểu của họ về thành phần lớn nhất với $c > 1$ sang $G(n, p)$ bằng @prop:gnp-models, và so sánh phương pháp của họ với quá trình khám phá ở @sec:gnp-giant.
:::

::: exercise exr:gnp-bt-paper {level=4 source=bollobasthomason1987}
Hãy đọc chứng minh rằng mọi tính chất đơn điệu đều có một ngưỡng. Phát biểu kết quả cho các tập con của một tập hữu hạn mà bài báo chứng minh, và chứng minh rằng @thm:gnp-bollobas-thomason là trường hợp các cặp của $n$ đỉnh.
:::

::: exercise exr:gnp-connected-compute {level=2 compute=true}
Dùng @alg:gnp-sample và @alg:gnp-components để ước lượng xác suất để $G(n, (\ln n + c)/n)$ liên thông, với $n = 1000$, $c = -1, 0, 1$ và 1000 mẫu cho mỗi giá trị. Nêu bộ sinh và hạt giống. So sánh các ước lượng với $e^{-e^{-c}}$.
:::

::: exercise exr:gnp-lean-apply {level=2 lean=true}
Trong Mathlib, `G(V, p)` là phân phối của đồ thị ngẫu nhiên nhị thức trên một kiểu hữu hạn `V`. Dùng `SimpleGraph.binomialRandom_apply` để biểu diễn xác suất của một tập `S` các đồ thị qua phân phối của các biến chỉ thị cạnh.
:::

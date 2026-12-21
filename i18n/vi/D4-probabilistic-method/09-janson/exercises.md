---
title: Bài tập
source: content/D4-probabilistic-method/09-janson/exercises.md
source_hash: "b60052f5"
translator: agent
reviewed_by: ""
---

::: exercise exr:jsn-triangle-sums {level=1}
Hãy tính $\mu$ và $\Delta$ cho các tam giác của $G(10, 0.2)$. Hãy xác định xem @thm:jsn-extended có áp dụng được không, và đưa ra cận tốt nhất từ @sec:jsn-janson cho xác suất không có tam giác.
:::

::: exercise exr:jsn-harris-20 {level=1}
Với $G(20, 0.1)$, hãy tính cận dưới Harris @eq:jsn-harris bằng tích chính xác, và cận trên Janson, cho xác suất không có tam giác.
:::

::: exercise exr:jsn-k0-1000 {level=1}
Hãy tìm $k_0$ với $n = 1000$ bằng một chương trình hoặc một máy tính bỏ túi. Sau đó tính vế phải của @eq:jsn-clique-tail với $n = 1000$. Nó cho biết điều gì?
:::

::: exercise exr:jsn-k4-pairs {level=1}
Trong @ex:jsn-k4, hãy giải thích các số đếm $6 \binom{n-4}{2}$ và $4(n - 4)$ của các tập $4$ đỉnh có chung $2$ hoặc $3$ đỉnh với một tập $4$ đỉnh cố định, và các số mũ $11$ và $9$.
:::

::: exercise exr:jsn-c4 {level=2}
Cho $p > 0$ và $p \, n^{2/3} \to 0$. Hãy chứng minh rằng xác suất để $G(n, p)$ không có chu trình độ dài $4$ bằng $\exp\big( -(1 + o(1)) \, 3 \binom{n}{4} p^4 \big)$.
:::

::: exercise exr:jsn-alpha-p {level=2}
Cho $0 < p < 1$ cố định, và đặt $b = 1/(1 - p)$. Hãy chứng minh rằng whp $\alpha(G(n, p)) < 2 \log_b n + 1$.
:::

::: exercise exr:jsn-colorings {level=2}
Cho $\varepsilon > 0$ và $k \le (1 - \varepsilon) \, n / (2 \log_2 n)$. Hãy chặn số trung bình các cách tô màu đúng $V \to [k]$ của $G(n, 1/2)$, và suy ra cận dưới của @thm:jsn-chromatic mà không dùng @cor:jsn-independence-number.
:::

::: exercise exr:jsn-degree-one {level=2}
Cho $c$ là một hằng số thực và $p = (\ln n + \ln \ln n + c)/n$. Hãy dùng @thm:jsn-brun để chứng minh rằng số đỉnh bậc $1$ trong $G(n, p)$ hội tụ theo phân phối tới phân phối Poisson với trung bình $e^{-c}$.
:::

::: exercise exr:jsn-fixed-points {level=2}
Gọi $X_n$ là số điểm bất động của một hoán vị ngẫu nhiên đều của $[n]$. Hãy tính chính xác $S_r$, và suy ra từ @thm:jsn-brun rằng $X_n$ hội tụ theo phân phối tới phân phối Poisson với trung bình $1$.
:::

::: exercise exr:jsn-four-term {level=2}
Cho $p > 0$ và $p \, n^{1/3} \to 0$. Hãy chứng minh rằng xác suất để tập ngẫu nhiên $R \subseteq [n]$ của @sec:jsn-arithmetic không chứa cấp số cộng $4$ số hạng nào bằng $\exp\big( -(1 + o(1)) \, n^2 p^4 / 6 \big)$.
:::

::: exercise exr:jsn-compute {level=2 compute=true}
Với $n = 100$ và $p = 0.003, 0.006, \dots, 0.030$, hãy ước lượng xác suất để $G(n, p)$ không có tam giác từ $20000$ mẫu với một hạt giống cố định. In ra mỗi ước lượng cùng sai số chuẩn của nó và các cận của @alg:jsn-bounds.
:::

::: exercise exr:jsn-lean {level=2 lean=true}
Hãy phát biểu và chứng minh trong Lean với Mathlib rằng số clique của một đồ thị không vượt quá sắc số của nó, dùng `SimpleGraph.cliqueNum` và `SimpleGraph.chromaticNumber`. Hãy dùng `SimpleGraph.cliqueNum_le_chromaticNumber`.
:::

::: exercise exr:jsn-lower-tail {level=3}
Trong khung cảnh của @def:jsn-setting, gọi $X$ là số biến cố $A_i$ xảy ra, cho $\mu > 0$ và $0 \le t \le 1$. Hãy chứng minh rằng
$$ \mathbb{P}\big( X \le (1 - t) \mu \big) \le \exp\Big( -\frac{t^2 \mu^2}{2 (\mu + \Delta)} \Big) . $$
:::

::: exercise exr:jsn-k4-extended {level=3}
Hãy chứng minh rằng có một hằng số $c > 0$ sao cho $\mathbb{P}(G(n, p) \text{ không chứa } K_4) \le e^{-c n^2 p}$ với mọi $n$ đủ lớn và $n^{-2/5} \le p \le 1$. Hãy chứng minh rằng bậc $n^2 p$ của số mũ là đúng khi $p \le 1/2$.
:::

::: exercise exr:jsn-clique-p {level=3}
Cho $0 < p < 1$ cố định, đặt $f(k) = \binom{n}{k} p^{\binom{k}{2}}$, và gọi $k_0$ là số $k$ lớn nhất với $f(k) \ge 1$. Hãy chứng minh rằng $\mathbb{P}(\omega(G(n, p)) < k_0 - 3) \le e^{-n^{2 - o(1)}}$.
:::

::: exercise exr:jsn-chromatic-p {level=3}
Cho $0 < p < 1$ cố định, và đặt $b = 1/(1 - p)$. Hãy chứng minh rằng whp $\chi(G(n, p)) = (1 + o(1)) \, n / (2 \log_b n)$.
:::

::: exercise exr:jsn-bollobas {level=4 source=bollobas1988}
Hãy đọc bài báo của Bollobás. Đặt $k = k_0 - 4$, và gọi $Y$ là số lớn nhất các clique có $k$ đỉnh trong $G(n, 1/2)$ đôi một có không quá một đỉnh chung. Hãy chứng minh rằng $\mathbb{E} Y \ge n^{2 - o(1)}$, và suy ra từ @cor:expo-graph-lipschitz rằng $\mathbb{P}(\omega(G(n, 1/2)) < k) \le e^{-n^{2 - o(1)}}$.
:::

::: exercise exr:jsn-laplace {level=4 source=jansonluczakrucinski2000}
Hãy đọc Chương 2 trong cuốn sách của Janson, Łuczak và Ruciński. Với $\mu > 0$ và hàm $\Psi(s) = \mathbb{E} e^{-sX}$, hãy chứng minh $\mathbb{P}(X = 0) \le e^{-\mu^2/(\mu + \Delta)}$: chặn dưới $-(\ln \Psi)'(s)$ bằng @thm:corr-harris, lấy tích phân, rồi cho $s \to \infty$. Hãy suy ra @eq:jsn-combined từ cận này.
:::

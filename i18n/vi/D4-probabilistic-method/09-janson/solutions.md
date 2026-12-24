---
title: Lời giải
source: content/D4-probabilistic-method/09-janson/solutions.md
source_hash: "dcc692f6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jsn-opening
1. Ta có $\mu = 20/8 = 2.5$ và $\Delta = 3 \cdot 3 \cdot \frac14 \cdot 2.5 = 5.625$.
2. Theo @eq:jsn-triangle-delta, với $p > 0$ và $n \ge 4$, ta có $\Delta \ge \mu$ khi và chỉ khi $3(n - 3) p^2 \ge 1$. Với $n = 3$ hoặc $p = 0$ thì $\Delta = 0$, và $\Delta \ge \mu$ chỉ đúng khi $p = 0$.
3. Ta có $\mathbb{P}(A_1) = \mathbb{P}(A_2) = 1/4$, nên $\mu = 1/2$. Hai tập giao nhau, và $\mathbb{P}(A_1 \cap A_2) = 1/8$, nên $\Delta = 1/4$. Khi đó $\mathbb{P}(A_1^c \cap A_2^c) = 1 - (1/4 + 1/4 - 1/8) = 5/8$.
:::

::: answer chk:jsn-janson
1. Ở bước $\mathbb{P}(A_i \cap I) = \mathbb{P}(A_i) \, \mathbb{P}(I)$. Bước này cho $\mathbb{P}(I \mid A_i) = \mathbb{P}(I)$, và biến cận có $\mathbb{P}(I)$ ở mẫu thành một cận có $\mathbb{P}(D \mid A_i)$.
2. Theo @chk:jsn-opening, $\mu = 1/2$, $\Delta = 1/4$ và xác suất bằng $5/8 = 0.625$. Cận là $e^{-1/2 + 1/8} = e^{-3/8} \approx 0.687$, và $0.625 \le 0.687$.
3. Với $q = 1$, tập $S$ là toàn bộ $[m]$, và cận là $e^{-\mu + \Delta/2}$.
:::

::: answer chk:jsn-poisson
1. Ta có $S_1 = 1$, $S_2 = 1/4$ và $\mathbb{P}(X = 0) = 1/4$. Với $t = 0$, @eq:jsn-bonferroni trở thành $1 - 1 \le 1/4 \le 1$.
2. Chu trình $C_4$ cân bằng ngặt, với $v = e = 4$ và $a_H = 8$. Vậy $p = c/n$ và $\lambda = c^4/8$, và $\lambda = 1$ khi $c = 8^{1/4} \approx 1.682$.
3. Đồ thị $H$ đó không cân bằng ngặt: $K_4$ của nó có mật độ $3/2 > 4/3$. Hai bản sao có chung $K_4$ cho $K_2 = K_4$, với $v_{K_2} = 4$ và $e_{K_2} = 6$, và độ thay đổi của $\varphi$ là $-4 + \frac34 \cdot 6 = \frac12 > 0$. Vậy $\varphi(F) < 0$ không còn đúng, và tổng $S''_2$ không nhất thiết dần tới $0$.
:::

::: answer chk:jsn-clique
1. Dạng mở rộng, $e^{-\mu^2/(2\Delta)}$, vì nó không lớn hơn $e^{-\mu + \Delta/2}$ khi $\Delta \ge \mu$.
2. Đồ thị bù chứa một cặp khi và chỉ khi $G(n, 1/2)$ không chứa cặp đó. Vậy nó chứa mỗi cặp với xác suất $1/2$, một cách độc lập, và đây là phân phối của $G(n, 1/2)$.
3. Theo @eq:smm-clique-ratio, trung bình $f$ tăng lên hơn $n/(32 \log_2 n)$ lần sau mỗi bước đi xuống từ $k_0$. Vậy $\mu = f(k_0 - 3)$ lớn hơn $n^3/(32 \log_2 n)^3$, trong khi $f(k_0)$ có thể gần $1$. Cả $\mu$ và $\mu^2/\Delta$ đều đi vào số mũ.
:::

::: answer chk:jsn-chromatic
1. Một tập $U$ có ít nhất $m$ đỉnh chứa một tập $W$ gồm $m$ đỉnh. Một tập độc lập của $G[W]$ cũng độc lập trong $G[U]$.
2. Ta có $m = \lfloor 2^{20}/400 \rfloor = 2621$, và $k = \lfloor 40 - 6 \log_2 20 - 7 \rfloor = 7$. Cận là $2^{20}/7 + 2621 \approx 152418$, trong khi $n/(2 \log_2 n) \approx 26214$. Ở kích thước này, chứng minh còn cách xa giá trị đúng.
3. Không. Trong đường đi $a, b, c, d$, tập $\{a, d\}$ là một tập độc lập lớn nhất. Nếu chương trình lấy tập này, cạnh $bc$ còn lại và cần thêm hai màu. Kết quả có $3$ màu, trong khi $\chi = 2$.
:::

::: answer chk:jsn-arithmetic
1. Trong $[6]$ có bốn cấp số với $d = 1$ và hai cấp số với $d = 2$, nên $N_3 = 6 = 6 \cdot 4/4$.
2. Đó là $\{2, 3, 4\}$ và $\{2, 4, 6\}$. Ứng viên thứ ba $\{0, 2, 4\}$ không nằm trong $[7]$.
3. Tập rỗng cho $\mathbb{P}(X = 0) \ge (1 - p)^n \ge e^{-2np}$ khi $p \le 1/2$. Với $p > n^{-1/2}$ ta có $np < n^2 p^3$, nên xác suất này lớn hơn $e^{-n^2 p^3}$ rất nhiều.
:::

::: answer chk:jsn-limits
1. Ta có $n^2 p = n^{5/3}$ và $n^2 p^2 \ln n = n^{4/3} \ln n$. Số mũ của đuôi trên nhỏ hơn $n^{1/3}/\ln n$ lần, nên đuôi trên có khả năng xảy ra cao hơn nhiều.
2. Có $\binom{s}{3}$ tam giác.
3. Bất đẳng thức chặn xác suất của $\bigcap_i A_i^c$, một giao của các biến cố giảm. Biến cố $X \ge 2\mu$ là biến cố tăng và không phải là một giao như vậy, và chứng minh không có bước nào cho nó.
:::

## Bài tập

::: solution exr:jsn-triangle-sums
Ta có $\mu = \binom{10}{3} \, 0.2^3 = 0.96$ và $\Delta = 3 \cdot 7 \cdot 0.04 \cdot 0.96 = 0.8064$. Vì $\Delta < \mu$, @thm:jsn-extended không áp dụng được. @thm:jsn-janson cho $e^{-0.96 + 0.4032} = e^{-0.5568} \approx 0.573$.
:::

::: solution exr:jsn-harris-20
Ta có $\mu = 1140 \cdot 0.001 = 1.14$ và $\Delta = 3 \cdot 17 \cdot 0.01 \cdot 1.14 = 0.5814$. Cận Harris là $0.999^{1140} = e^{-1.1406} \approx 0.3196$, và cận Janson là $e^{-1.14 + 0.2907} \approx 0.4277$. Phép kiểm thử `TestBoundsNumbers` kiểm tra các giá trị này.
:::

::: solution exr:jsn-k0-1000
Ta có $f(15) \approx 16.96$ và $f(16) \approx 0.0319$, nên $k_0 = 15$, như trong Chương 3. Ở đây $2 \log_2 1000 + 1 \approx 20.93$ và $20.93^8 \approx 3.68 \cdot 10^{10}$, nên số mũ là $-10^6 / (2.21 \cdot 10^{11}) \approx -4.5 \cdot 10^{-6}$. Cận xấp xỉ $0.999995$ và không cho thông tin gì tại $n = 1000$. Định lý là một khẳng định cho $n$ lớn. Các tổng chính xác của @fig:jsn-tail cho các cận tốt hơn nhiều ở những kích thước này.
:::

::: solution exr:jsn-k4-pairs
Một tập $T$ gồm $4$ đỉnh có chung hai đỉnh với $S$ được xác định bởi $2$ đỉnh chung, có $\binom{4}{2} = 6$ cách chọn, và $2$ đỉnh mới, có $\binom{n-4}{2}$ cách chọn. Hai $K_4$ có chung một cặp, nên hợp của chúng có $6 + 6 - 1 = 11$ cặp. Với ba đỉnh chung, có $4$ cách chọn chúng và $n - 4$ cách chọn đỉnh mới, và hợp có $6 + 6 - 3 = 9$ cặp.
:::

::: solution exr:jsn-c4
Dùng khung cảnh với $\Omega$ là tập các cặp và $B_C$ là bốn cặp của một chu trình độ dài $4$ ký hiệu là $C$. Đồ thị $K_n$ có $3\binom{n}{4}$ chu trình như vậy, nên $\mu = 3\binom{n}{4} p^4$. Hai chu trình độ dài $4$ khác nhau có cặp chung thì có chung một cặp, với $6$ hoặc $5$ đỉnh và $7$ cặp trong hợp, hoặc có chung hai cặp, với $5$ hoặc $4$ đỉnh và $6$ cặp. Ba cặp chung xác định chu trình. Vậy $\Delta = O(n^6 p^7 + n^5 p^6 + n^4 p^6)$ và $\Delta/\mu = O(n^2 p^3 + n p^2 + p^2) \to 0$. Với $\varepsilon = p^4 \to 0$, @eq:jsn-two-sides cho $\ln \mathbb{P} = -(1 + o(1)) \mu$.
:::

::: solution exr:jsn-alpha-p
Đặt $k = \lceil 2 \log_b n + 1 \rceil$. Số trung bình các tập độc lập gồm $k$ đỉnh là $\binom{n}{k} (1 - p)^{\binom{k}{2}} \le (n \, b^{-(k-1)/2})^k / k! \le 1/k!$, vì $b^{(k-1)/2} \ge n$. Đại lượng này dần tới $0$, nên whp $\alpha < k$, và $\alpha \le k - 1 < 2 \log_b n + 1$.
:::

::: solution exr:jsn-colorings
Một ánh xạ $V \to [k]$ với các lớp có kích thước $n_1, \dots, n_k$ là một cách tô màu đúng với xác suất $2^{-\sum_j \binom{n_j}{2}}$. Theo tính lồi, $\sum_j \binom{n_j}{2} \ge k \binom{n/k}{2} = n(n/k - 1)/2$. Vậy số trung bình các cách tô màu đúng không quá $k^n 2^{-n(n/k - 1)/2}$. Với $n/k \ge 2 \log_2 n / (1 - \varepsilon)$, giá trị $\log_2$ của nó không quá $n \log_2 n - n \log_2 n/(1 - \varepsilon) + n/2 = -n \big( \frac{\varepsilon}{1 - \varepsilon} \log_2 n - \frac12 \big) \to -\infty$. Theo mômen bậc nhất, whp $\chi > k$.
:::

::: hint exr:jsn-degree-one
Gọi $A_u$ là biến cố $u$ có bậc $1$. Với một tập $I$ gồm $r$ đỉnh, hãy tách biến cố mọi $u \in I$ đều có bậc $1$ theo các cặp trong $I$ là cạnh. Nếu không cặp nào như vậy là cạnh, mỗi $u \in I$ có một đỉnh kề nằm ngoài $I$, với xác suất $\big( (n - r) p (1 - p)^{n - r - 1} \big)^r (1 - p)^{\binom{r}{2}}$. Hãy chứng minh rằng các trường hợp còn lại đóng góp $o(1)$ vào $S_r$, và $\binom{n}{r} (np)^r e^{-rnp} \to e^{-cr}/r!$, vì $np = \ln n + \ln \ln n + c$ và $np/\ln n \to 1$.
:::

::: solution exr:jsn-fixed-points
Với một tập $I \subseteq [n]$ gồm $r$ phần tử, số hoán vị giữ cố định từng điểm của $I$ là $(n - r)!$. Vậy $S_r = \binom{n}{r} (n - r)!/n! = 1/r!$ khi $r \le n$, và $S_r = 0$ khi $r > n$. Với mỗi $r$ cố định, $S_r = 1/r!$ khi $n \ge r$, và phần 2 của @thm:jsn-brun với $\lambda = 1$ cho $\mathbb{P}(X_n = k) \to e^{-1}/k!$.
:::

::: solution exr:jsn-four-term
Với $d$ cố định có $n - 3d$ cấp số $\{a, \dots, a + 3d\}$, nên $N_4 = \sum_{3d < n} (n - 3d) = (1 + o(1)) n^2/6$ và $\mu = (1 + o(1)) n^2 p^4/6$. Một số nằm trong không quá $4(n - 1)$ cấp số độ dài $4$, và hai số nằm trong không quá $\binom{4}{2} = 6$ cấp số, vì hai vị trí của chúng xác định $a$ và $d$. Hai cấp số phụ thuộc có chung $1$, $2$ hoặc $3$ số và hợp của chúng có $7$, $6$ hoặc $5$ số. Vậy $\Delta \le \mu (16 n p^3 + 36 p^2 + 36 p)$, và $\Delta/\mu \to 0$ vì $n p^3 \to 0$. Với $\varepsilon = p^4$, @eq:jsn-two-sides kết thúc chứng minh.
:::

::: solution exr:jsn-compute
Phép kiểm thử `TestEstimateBetweenBounds` trong `examples/D4/janson/janson_test.go` thực hiện phép tính này với bộ sinh `rand.NewPCG(9, 9)`, và kiểm tra rằng mỗi ước lượng nằm giữa hai cận với sai lệch không quá ba lần sai số chuẩn. Các giá trị như sau.

| $p$ | Harris | ước lượng | Janson | sai số chuẩn |
| --- | --- | --- | --- | --- |
| 0.003 | 0.9956 | 0.9961 | 0.9956 | 0.0004 |
| 0.006 | 0.9657 | 0.9655 | 0.9659 | 0.0013 |
| 0.009 | 0.8888 | 0.8907 | 0.8900 | 0.0022 |
| 0.012 | 0.7562 | 0.7574 | 0.7607 | 0.0030 |
| 0.015 | 0.5794 | 0.5923 | 0.5899 | 0.0035 |
| 0.018 | 0.3894 | 0.4052 | 0.4071 | 0.0035 |
| 0.021 | 0.2237 | 0.2452 | 0.2462 | 0.0030 |
| 0.024 | 0.1070 | 0.1242 | 0.1290 | 0.0023 |
| 0.027 | 0.0415 | 0.0540 | 0.0581 | 0.0016 |
| 0.030 | 0.0127 | 0.0203 | 0.0225 | 0.0010 |

Ba ước lượng nằm trên cận Janson, tại $p = 0.003$, $0.009$ và $0.015$, và một ước lượng nằm dưới cận Harris, tại $p = 0.006$, mỗi lần với sai lệch nhỏ hơn $1.3$ lần sai số chuẩn. Khoảng cách giữa hai cận tăng theo $p$, và ước lượng luôn ở gần cận Janson.
:::

::: solution exr:jsn-lean
Mathlib chứng minh bất đẳng thức này dưới tên `SimpleGraph.cliqueNum_le_chromaticNumber`. Số clique là một số tự nhiên còn sắc số nằm trong `ℕ∞`, nên phát biểu ép kiểu số thứ nhất.

```lean
import Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex

open SimpleGraph

example {V : Type*} (G : SimpleGraph V) : (G.cliqueNum : ℕ∞) ≤ G.chromaticNumber :=
  G.cliqueNum_le_chromaticNumber
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: hint exr:jsn-lower-tail
Đặt $\Psi(s) = \mathbb{E} e^{-sX}$ với $s \ge 0$. Viết $X = Y_i + Z_i$, trong đó $Y_i$ đếm các biến cố $A_j$ với $j = i$ hoặc $j \sim i$. Khi biết $A_i$, hãy dùng @thm:corr-harris để chứng minh $\mathbb{E}[\mathbf{1}_{A_i} e^{-sX}] \ge \mathbb{P}(A_i) \, \mathbb{E}[e^{-sY_i} \mid A_i] \, \Psi(s)$. Sau đó bất đẳng thức Jensen cho $-(\ln \Psi)'(s) \ge \mu \, e^{-s(\mu + \Delta)/\mu}$. Lấy tích phân từ $0$ đến $s$, áp dụng bất đẳng thức Markov cho $e^{-sX}$, rồi chọn $s$.
:::

::: hint exr:jsn-k4-extended
Với $p \ge n^{-2/5}$, khi $n$ lớn ta có $3np^2 \ge 4$. Vậy số hạng $6\binom{n-4}{2} p^{11}$ của $\Delta$ trong @ex:jsn-k4 là trội, $\Delta \ge \mu$, và $\Delta \le 6 n^2 \binom{n}{4} p^{11}$. Khi đó $\mu^2/(2\Delta) \ge \binom{n}{4} p / (12 n^2) \ge c n^2 p$. Với cận dưới, hãy dùng đồ thị không có cạnh nào: $(1 - p)^{\binom{n}{2}} \ge e^{-n^2 p}$ khi $p \le 1/2$.
:::

::: hint exr:jsn-clique-p
Hãy làm theo chứng minh của @thm:jsn-clique-tail, thay $2$ bằng $1/p$. Trước hết hãy làm lại @prop:smm-clique-k0 và chứng minh của @lem:smm-clique-variance cho $f(k) = \binom{n}{k} p^{\binom{k}{2}}$: bây giờ $k_0 = 2 \log_{1/p} n - O(\log \log n)$, và $h(i)$ mang thừa số $p^{-\binom{i}{2}}$. Các hằng số thay đổi, nhưng $\Delta/\mu^2 = O(k^8/n^2)$ và $\mu \ge n^{3 - o(1)}$ vẫn đúng.
:::

::: hint exr:jsn-chromatic-p
Cận dưới đến từ @exr:jsn-alpha-p và $\chi \ge n/\alpha$. Với cận trên, các tập độc lập của $G(n, p)$ là các clique của đồ thị bù của nó, đồ thị này có phân phối của $G(n, 1 - p)$. Hãy áp dụng @exr:jsn-clique-p với $1 - p$ trong mọi tập gồm $\lfloor n/(\log n)^2 \rfloor$ đỉnh, và làm theo chứng minh của @thm:jsn-chromatic.
:::

::: hint exr:jsn-bollobas
Hãy chọn một họ ngẫu nhiên các clique có $k$ đỉnh: giữ mỗi clique với xác suất $q$, và bỏ cả hai clique của mỗi cặp được giữ có chung từ hai đỉnh trở lên. Số trung bình các clique còn lại ít nhất bằng $q\mu - q^2\Delta$. Chứng minh của @thm:jsn-clique-tail, với $k_0 - 4$ thay cho $k_0 - 3$, cho $\Delta/\mu^2 = O(k^8/n^2)$ và $\Delta \ge \mu$. Với $q = \mu/(2\Delta)$, trung bình bằng $\mu^2/(4\Delta) = \Omega(n^2/k^8)$. Thay đổi một cạnh làm $Y$ thay đổi không quá $1$, và @cor:expo-graph-lipschitz với $\lambda = \mathbb{E} Y / \sqrt{N}$ cho $\mathbb{P}(Y = 0) \le e^{-2 (\mathbb{E} Y)^2 / N}$, trong đó $N = \binom{n}{2}$.
:::

::: hint exr:jsn-laplace
Hãy làm theo gợi ý của @exr:jsn-lower-tail cho đến $-(\ln \Psi)'(s) \ge \mu \, e^{-s(\mu + \Delta)/\mu}$. Lấy tích phân từ $0$ đến $s$ để được $\ln \Psi(s) \le -\frac{\mu^2}{\mu + \Delta} \big( 1 - e^{-s(\mu + \Delta)/\mu} \big)$, rồi cho $s \to \infty$, vì $\Psi(s) \to \mathbb{P}(X = 0)$. Để so sánh, hãy dùng $\mu + \Delta \le 2 \max(\mu, \Delta)$.
:::

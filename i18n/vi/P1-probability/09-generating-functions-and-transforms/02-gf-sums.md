---
title: Tổng của các biến độc lập
source: content/P1-probability/09-generating-functions-and-transforms/02-gf-sums.md
source_hash: "13f134bb"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc cân đối, và cho $X$ và $Y$ là hai số xuất hiện. Tổng $X + Y$ bằng 7 với sáu cặp $(1, 6), (2, 5), \ldots, (6, 1)$, nên $\mathbb{P}(X + Y = 7) = \frac{6}{36}$. Bây giờ hãy nhân hàm sinh xác suất của hai con xúc xắc:
$$ G(s)^2 = \tfrac{1}{36} (s + s^2 + \cdots + s^6)(s + s^2 + \cdots + s^6) . $$
Khi khai triển tích, mỗi cặp $(i, j)$ cho một số hạng $s^i s^j = s^{i+j}$. Vậy hệ số của $s^7$ đếm các cặp có tổng 7, và nó bằng $\frac{6}{36}$. Mỗi hệ số của $G(s)^2$ là một xác suất của tổng. @fig:gf-sum-of-dice cho thấy cách ghi chép này, cùng phân phối của tổng hai và ba con xúc xắc mà nó cho.

::: figure fig:gf-sum-of-dice {fig=p1-sum-of-dice-pgf width=1}
Tổng các con xúc xắc bằng cách nhân các hàm sinh xác suất. (a) 36 tích $s^i s^j$ trong khai triển của $(s + \cdots + s^6)^2$, với số mũ $i + j$ trong mỗi ô. Sáu ô có số mũ 7 nằm trên một đường chéo, tô màu nhấn. (b) Các hệ số của $G(s)^2$, phân phối của tổng hai con xúc xắc. (c) Các hệ số của $G(s)^3$, phân phối của tổng ba con xúc xắc, với các giá trị lớn nhất $\frac{27}{216}$ tại 10 và 11.
:::

## Quy tắc tích

Các con xúc xắc là một ví dụ của một quy tắc tổng quát. Với các biến độc lập, hàm sinh xác suất của tổng là tích của các hàm sinh xác suất.

::: theorem thm:pgf-sum-independent (Hàm sinh xác suất của tổng các biến độc lập)
Cho $X$ và $Y$ là các biến ngẫu nhiên độc lập nhận giá trị trong $\{0, 1, 2, \ldots\}$. Khi đó
$$ G_{X+Y}(s) = G_X(s) \, G_Y(s) $$
với mọi $s$ mà cả hai hàm sinh xác suất hội tụ tuyệt đối, và nói riêng với $|s| \le 1$.
:::

::: proof
Đặt $p_k = \mathbb{P}(X = k)$ và $r_j = \mathbb{P}(Y = j)$. Biến cố $\{X + Y = n\}$ là hợp rời của các biến cố $\{X = k, Y = n - k\}$ với $k = 0, \ldots, n$. Theo tính độc lập (@def:independent-random-variables),
$$ \mathbb{P}(X + Y = n) = \sum_{k=0}^{n} p_k \, r_{n-k} . $$
Đây là hệ số của $s^n$ trong tích của các chuỗi $\sum p_k s^k$ và $\sum r_j s^j$. Ở nơi cả hai chuỗi hội tụ tuyệt đối, chuỗi tích của chúng hội tụ tuyệt đối đến tích của các tổng (@prop:ps-product). Vậy $G_X(s) G_Y(s) = \sum_n \mathbb{P}(X + Y = n) s^n = G_{X+Y}(s)$.
:::

::: lean thm:pgf-sum-independent
:::

Một chứng minh thứ hai chỉ dài một dòng. Các biến $s^X$ và $s^Y$ là hàm của các biến độc lập, nên chúng độc lập (@prop:jd-functions-independent). Với $|s| \le 1$ chúng bị chặn, và kỳ vọng của tích các biến độc lập là tích các kỳ vọng (@thm:expectation-product-independent). Vậy $\mathbb{E}[s^{X+Y}] = \mathbb{E}[s^X s^Y] = \mathbb{E}[s^X] \, \mathbb{E}[s^Y]$.

Tổng $X_1 + \cdots + X_{n-1}$ là một hàm của $n - 1$ biến đầu tiên, nên nó độc lập với $X_n$ khi $X_1, \ldots, X_n$ độc lập (Chương 7). Bằng quy nạp theo $n$, định lý mở rộng cho $n$ số hạng.

::: corollary cor:gf-pgf-sum-many (Nhiều số hạng)
Cho $X_1, \ldots, X_n$ độc lập và nhận giá trị trong $\{0, 1, 2, \ldots\}$, và đặt $S = X_1 + \cdots + X_n$. Khi đó $G_S(s) = G_{X_1}(s) \cdots G_{X_n}(s)$ với $|s| \le 1$. Nếu mọi $X_i$ có cùng hàm sinh xác suất $G$ thì $G_S = G^n$.
:::

::: lean cor:gf-pgf-sum-many
:::

Cùng với tính duy nhất của hàm sinh xác suất (@prop:gf-pgf-properties, phần 3), quy tắc tích xác định phân phối của một tổng. Điều này cho các chứng minh ngắn của những sự kiện từng tốn công sức ở Chương 5.

::: example ex:gf-sum-laws (Ví dụ: tổng của các phân phối kinh điển)
Cho $X$ và $Y$ độc lập, và đặt $q = 1 - p$.

1. Nếu $X \sim \operatorname{Bin}(m, p)$ và $Y \sim \operatorname{Bin}(n, p)$ thì $G_{X+Y}(s) = (q + ps)^m (q + ps)^n = (q + ps)^{m+n}$. Vậy $X + Y \sim \operatorname{Bin}(m + n, p)$. Với $m = n = 1$ và quy nạp, tổng của $n$ biến $\operatorname{Ber}(p)$ độc lập là $\operatorname{Bin}(n, p)$.
2. Nếu $X \sim \operatorname{Poisson}(\lambda)$ và $Y \sim \operatorname{Poisson}(\mu)$ thì $G_{X+Y}(s) = e^{\lambda(s-1)} e^{\mu(s-1)} = e^{(\lambda + \mu)(s-1)}$. Vậy $X + Y \sim \operatorname{Poisson}(\lambda + \mu)$.
3. Cho $T_1, \ldots, T_r$ độc lập và có phân phối $\operatorname{Geom}(p)$. Tổng của chúng có hàm sinh xác suất $\big( ps / (1 - qs) \big)^r = p^r s^r (1 - qs)^{-r}$ với $|s| < 1/q$. Chuỗi nhị thức (@thm:binomial-series) cho $(1 - x)^{-r} = \sum_{j \ge 0} \binom{r + j - 1}{j} x^j$ với $|x| < 1$. Với $x = qs$ và $n = r + j$, hệ số của $s^n$ là $\binom{n-1}{r-1} p^r q^{n-r}$ với $n \ge r$. Vậy tổng có phân phối $\operatorname{NegBin}(r, p)$, như @prop:dl-negative-binomial-sum đã chứng minh bằng cách đếm.
:::

::: example ex:gf-three-dice (Ví dụ: ba con xúc xắc)
Hãy tìm xác suất để ba con xúc xắc cân đối cho tổng 10. Hàm sinh xác suất của tổng là
$$ G(s)^3 = \frac{1}{216} (s + \cdots + s^6)^3 = \frac{s^3}{216} \Big( \frac{1 - s^6}{1 - s} \Big)^3 = \frac{s^3}{216} (1 - 3s^6 + 3s^{12} - s^{18}) (1 - s)^{-3} . $$
Chuỗi nhị thức cho $(1 - s)^{-3} = \sum_{j \ge 0} \binom{j + 2}{2} s^j$. Ta cần hệ số của $s^{10}$, tức là hệ số của $s^7$ sau thừa số $s^3$. Chỉ hai số hạng đầu của $1 - 3s^6 + \cdots$ đóng góp: $\binom{9}{2} - 3 \binom{3}{2} = 36 - 9 = 27$. Vậy $\mathbb{P}(\text{tổng} = 10) = \frac{27}{216} = \frac18$. Đếm các bộ ba bằng tay cũng cho 27, nhưng tốn công hơn.
:::

## Tổng với số số hạng ngẫu nhiên

Một con côn trùng đẻ $N$ trứng, và mỗi trứng nở với xác suất $p$, độc lập với các trứng khác và với $N$. Số trứng nở $S$ là một tổng $X_1 + \cdots + X_N$ của $N$ biến chỉ thị, và $N$ là ngẫu nhiên. Chương 8 đã tìm kỳ vọng của một tổng như vậy (@thm:wald-identity). Hàm sinh cho toàn bộ phân phối của nó.

::: proposition prop:gf-random-sum (Hàm sinh xác suất của một tổng ngẫu nhiên)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \ldots\}$ với một hàm sinh xác suất chung $G_X$. Cho $N$ là một biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \ldots\}$ với hàm sinh xác suất $G_N$, và cho $N, X_1, X_2, \ldots$ độc lập. Đặt $S = X_1 + \cdots + X_N$, với $S = 0$ khi $N = 0$. Khi đó
$$ G_S(s) = G_N\big( G_X(s) \big) , \qquad |s| \le 1 . $$
:::

::: proof
Đặt $S_n = X_1 + \cdots + X_n$, với $S_0 = 0$. Trên biến cố $\{N = n\}$, $S = S_n$. Biến $S_n$ là một hàm của $X_1, \ldots, X_n$, nên nó độc lập với $N$. Theo tính cộng tính đếm được,
$$ \mathbb{P}(S = k) = \sum_{n \ge 0} \mathbb{P}(N = n, \, S_n = k) = \sum_{n \ge 0} \mathbb{P}(N = n) \, \mathbb{P}(S_n = k) . $$
Nhân với $s^k$ và cộng theo $k$. Với $|s| \le 1$ chuỗi kép hội tụ tuyệt đối, vì giá trị tuyệt đối của các số hạng cộng lại không quá $\sum_{n, k} \mathbb{P}(N = n) \mathbb{P}(S_n = k) = 1$. Vậy ta có thể cộng theo $k$ trước:
$$ G_S(s) = \sum_{n \ge 0} \mathbb{P}(N = n) \sum_{k \ge 0} \mathbb{P}(S_n = k) s^k = \sum_{n \ge 0} \mathbb{P}(N = n) \, G_X(s)^n = G_N\big( G_X(s) \big) , $$
theo @cor:gf-pgf-sum-many. Bước cuối dùng $|G_X(s)| \le 1$, nên chuỗi của $G_N$ hội tụ tại $G_X(s)$.
:::

::: lean prop:gf-random-sum
:::

::: example ex:gf-eggs (Ví dụ: trứng nở)
Cho $N \sim \operatorname{Poisson}(\lambda)$ và $X_i \sim \operatorname{Ber}(p)$, với $q = 1 - p$. Khi đó
$$ G_S(s) = G_N(q + ps) = e^{\lambda (q + ps - 1)} = e^{\lambda p (s - 1)} . $$
Đây là hàm sinh xác suất của $\operatorname{Poisson}(\lambda p)$, nên $S \sim \operatorname{Poisson}(\lambda p)$. Nếu một con côn trùng đẻ trung bình 50 trứng và mỗi trứng nở với xác suất 0.1, thì số con non có phân phối $\operatorname{Poisson}(5)$.
:::

Quy tắc dây chuyền lại cho kỳ vọng. Với $0 \le s < 1$, $G_S'(s) = G_N'(G_X(s)) \, G_X'(s)$. Khi $s \to 1$, $G_X(s) \to 1$ và @prop:gf-pgf-moments cho $\mathbb{E}[S] = \mathbb{E}[N] \, \mathbb{E}[X_1]$, chính là đẳng thức Wald cho các biến nhận giá trị trong $\{0, 1, 2, \ldots\}$.

## Bảng các hàm sinh xác suất

Bảng tập hợp các hàm sinh xác suất của các phân phối ở Chương 5, cùng bán kính $R$ của chuỗi và kỳ vọng $G'(1)$. Như trước, $0 < p < 1$, $q = 1 - p$ và $\lambda > 0$.

| phân phối | $G_X(s)$ | $R$ | $\mathbb{E}[X] = G'(1)$ |
|---|---|---|---|
| $\operatorname{Ber}(p)$ | $q + ps$ | $\infty$ | $p$ |
| $\operatorname{Bin}(n, p)$ | $(q + ps)^n$ | $\infty$ | $np$ |
| $\operatorname{Geom}(p)$ | $\dfrac{ps}{1 - qs}$ | $1/q$ | $1/p$ |
| $\operatorname{NegBin}(r, p)$ | $\Big( \dfrac{ps}{1 - qs} \Big)^r$ | $1/q$ | $r/p$ |
| $\operatorname{Hyp}(N, K, n)$ | $\sum_{k=0}^{n} \binom{K}{k} \binom{N-K}{n-k} s^k / \binom{N}{n}$ | $\infty$ | $nK/N$ |
| $\operatorname{Poisson}(\lambda)$ | $e^{\lambda(s-1)}$ | $\infty$ | $\lambda$ |

Hàm sinh xác suất của phân phối siêu bội là một đa thức không có dạng đóng ngắn hơn. Nó không phải là tích của $n$ thừa số bằng nhau, vì các lần rút không hoàn lại không độc lập.

::: pitfall pit:gf-independence-needed (Quy tắc tích cần tính độc lập)
Cho $X \sim \operatorname{Ber}(\frac12)$ và $Y = X$. Khi đó $X + Y = 2X$ nhận các giá trị 0 và 2, và $G_{X+Y}(s) = \frac12 (1 + s^2)$. Tích $G_X(s) G_Y(s) = \frac14 (1 + s)^2$ là hàm sinh xác suất của $\operatorname{Bin}(2, \frac12)$, một phân phối khác. Trước khi nhân các hàm sinh xác suất, hãy kiểm tra rằng các số hạng độc lập.
:::

::: check chk:gf-sums
1. Cho $X \sim \operatorname{Bin}(3, \frac12)$ và $Y \sim \operatorname{Bin}(5, \frac12)$ độc lập. Phân phối của $X + Y$ là gì?
2. Cho $X \sim \operatorname{Poisson}(1)$ và $Y \sim \operatorname{Poisson}(2)$ độc lập. Hãy tìm $\mathbb{P}(X + Y = 1)$.
3. Một hộp có $N \sim \operatorname{Bin}(10, \frac12)$ lá thư, và mỗi lá thư được giữ lại với xác suất $\frac13$, độc lập với nhau. Hãy tìm hàm sinh xác suất và phân phối của số lá thư được giữ lại.
:::

---
title: Số clique của một đồ thị ngẫu nhiên
source: content/D4-probabilistic-method/03-second-moment/06-smm-clique.md
source_hash: "b93aa2e8"
translator: agent
reviewed_by: ""
---

[[clique|Số clique]] $\omega(G)$ của một đồ thị $G$ là kích thước lớn nhất của một clique trong $G$ (@def:col-clique-independent). Cận dưới của Erdős cho các số Ramsey (@thm:erdos-lower-bound) nói rằng $G(n, 1/2)$ không có clique nào có kích thước $2 \log_2 n$ với một xác suất dương. Mômen bậc hai chỉ ra rằng số clique của $G(n, 1/2)$ nhận một trong hai giá trị whp.

## Số clique trung bình

Cho $G = G(n, 1/2)$, và gọi $X_k$ là số clique có kích thước $k$ trong $G$. Một tập $k$ phần tử là một clique với xác suất $2^{-\binom{k}{2}}$, nên
$$ f(k) = \mathbb{E} X_k = \binom{n}{k} \, 2^{-\binom{k}{2}} . $$ {#eq:smm-clique-f}
Gọi $k_0 = k_0(n)$ là $k$ lớn nhất với $f(k) \ge 1$. @fig:smm-clique-f cho thấy $\log_2 f(k)$ với $n = 1000$. Giá trị tại $k_0 = 15$ là $f(15) = 16.96$, và giá trị tiếp theo là $f(16) = 0.032$.

::: figure fig:smm-clique-f {fig=d4-smm-clique-f width=1}
Số trung bình $f(k)$ các clique có kích thước $k$ trong $G(1000, 1/2)$, theo thang $\log_2$, với $k = 1, \dots, 21$. Giá trị lớn nhất đạt tại $k = 7$. Giá trị $k$ cuối cùng với $f(k) \ge 1$ là $k_0 = 15$. Đường nét đứt đánh dấu $2 \log_2 1000 = 19.93$.
:::

::: proposition prop:smm-clique-k0 (Điểm mà trung bình xuống dưới 1) {lean="none: real estimates of `f(k)` near `2 log_2 n`; the proof is long"}
1. Với $1 \le k < n$,
$$ \frac{f(k + 1)}{f(k)} = \frac{n - k}{(k + 1) \, 2^k} . $$ {#eq:smm-clique-ratio}
Nếu $k \ge \frac32 \log_2 n$ thì tỉ số này nhiều nhất là $n^{-1/2}$.
2. Với $n \ge 16$,
$$ 2 \log_2 n - 2 \log_2 \log_2 n - 2 < k_0 < 2 \log_2 n + 1 . $$
:::

::: proof
1. Ta có $\binom{n}{k + 1} / \binom{n}{k} = (n - k)/(k + 1)$ và $\binom{k + 1}{2} - \binom{k}{2} = k$. Nếu $2^k \ge n^{3/2}$ thì tỉ số nhiều nhất là $n / n^{3/2} = n^{-1/2}$.

2. Với cận trên, $\binom{n}{k} \le n^k / k!$ cho $f(k) \le (n \, 2^{-(k - 1)/2})^k / k!$. Nếu $k \ge 2 \log_2 n + 1$ thì $n \, 2^{-(k - 1)/2} \le 1$ và $f(k) \le 1/k! < 1$. Vậy $k_0 < 2 \log_2 n + 1$.

Với cận dưới, đặt $k = \lfloor 2 \log_2 n - 2 \log_2 \log_2 n - 1 \rfloor$, số này ít nhất là 3 khi $n \ge 16$. Khi đó $\binom{n}{k} \ge (n/k)^k$ cho $f(k) \ge (n / (k \, 2^{(k - 1)/2}))^k$. Ở đây $\log_2 k \le 1 + \log_2 \log_2 n$, vì $k \le 2 \log_2 n$, và $(k - 1)/2 \le \log_2 n - \log_2 \log_2 n - 1$. Vậy $\log_2 (k \, 2^{(k - 1)/2}) \le \log_2 n$, và $f(k) \ge 1$. Do đó $k_0 \ge k > 2 \log_2 n - 2 \log_2 \log_2 n - 2$.
:::

Một phép tính tinh hơn cho $k_0 = 2 \log_2 n - 2 \log_2 \log_2 n + O(1)$ (@exr:smm-clique-k0). Với $n = 100$, 200 và 1000 ta được $k_0 = 9$, 11 và 15, trong khi $2 \log_2 n$ bằng $13.3$, $15.3$ và $19.9$.

Theo mômen bậc nhất, $\mathbb{P}(\omega(G) \ge k) = \mathbb{P}(X_k > 0) \le f(k)$. Phần 1 nói rằng $f$ giảm đi một thừa số ít nhất $\sqrt{n}$ ở mỗi bước gần $k_0$. Vậy $f(k_0 + 2) \le n^{-1/2}$, và $\omega(G) \le k_0 + 1$ whp. Cận dưới cần đến mômen bậc hai.

## Mômen bậc hai của số đếm clique

::: lemma lem:smm-clique-variance (Phương sai của số đếm clique) {lean="none: the variance of the clique count in `G(n, 1/2)`; the proof is long"}
Với mọi $n$ đủ lớn và mỗi $k$ với $\frac32 \log_2 n \le k \le 2 \log_2 n + 1$,
$$ \mathbb{P}(\omega(G) < k) = \mathbb{P}(X_k = 0) \le \frac{2}{f(k)} + \frac{4 k^4}{n} . $$ {#eq:smm-clique-lemma}
:::

::: proof
Ta dùng @prop:smm-variance-indicators. Đặt $S \sim T$ khi $S \ne T$ và $\lvert S \cap T \rvert \ge 2$. Hai tập $k$ phần tử có chung $i$ đỉnh sinh ra $2 \binom{k}{2} - \binom{i}{2}$ cạnh. Có $\binom{n}{k} \binom{k}{i} \binom{n - k}{k - i}$ cặp có thứ tự với $\lvert S \cap T \rvert = i$. Với $\mu = f(k)$ và $\mu^2 = \binom{n}{k}^2 2^{-2\binom{k}{2}}$, ta được
$$ \frac{\Delta}{\mu^2} = \sum_{i = 2}^{k - 1} h(i) , \qquad h(i) = \frac{\binom{k}{i} \binom{n - k}{k - i}}{\binom{n}{k}} \, 2^{\binom{i}{2}} . $$
Lấy $n$ đủ lớn để $n - k \ge n/2$, $2 k^2 n^{-1/2} \le 1/2$ và $\sqrt{2} \, k \, n^{-1/8} \le 1/2$ với mọi $k \le 2 \log_2 n + 1$.

Phần giao nhỏ, $2 \le i \le k/2$. Ta có $\binom{k}{i} \le k^i / i!$, và $\binom{n - k}{k - i} / \binom{n}{k} \le \binom{n}{k - i} / \binom{n}{k} \le (k/(n - k))^i$. Vì $i \le k/2 \le \log_2 n + \frac12$ nên $2^{(i - 1)/2} \le n^{1/2}$. Vậy
$$ h(i) \le \frac{1}{i!} \Bigl( \frac{k^2 \, 2^{(i - 1)/2}}{n - k} \Bigr)^i \le \frac{b^i}{i!} , \qquad b = 2 k^2 n^{-1/2} \le \frac12 . $$
Tổng theo $i \ge 2$ nhiều nhất là $b^2 e^b / 2 \le b^2 = 4k^4 / n$.

Phần giao lớn, $k/2 < i \le k - 1$. Đặt $j = k - i$, để $1 \le j < k/2$. Ở đây $\binom{k}{i} = \binom{k}{j}$, và $\binom{k}{2} - \binom{k - j}{2} = j (2k - j - 1)/2$. Vì $\binom{n}{k} 2^{-\binom{k}{2}} = f(k)$ nên
$$ h(i) = \frac{\binom{k}{j} \binom{n - k}{j}}{f(k)} \, 2^{-j (2k - j - 1)/2} \le \frac{1}{j! \, f(k)} \bigl( k n \, 2^{-(2k - j - 1)/2} \bigr)^j . $$
Từ $j < k/2$ ta được $2k - j - 1 > \frac32 k - 1$, và từ $k \ge \frac32 \log_2 n$ ta được $2^{-3k/4} \le n^{-9/8}$. Vậy cơ số nhiều nhất là $\sqrt{2} \, k \, n \cdot n^{-9/8} = \sqrt{2} \, k \, n^{-1/8} = c \le \frac12$. Tổng theo $j \ge 1$ nhiều nhất là $(e^c - 1)/f(k) \le 1/f(k)$.

Gộp lại, $\Delta / \mu^2 \le 1/f(k) + 4k^4/n$. Với $1/\mu = 1/f(k)$, @prop:smm-variance-indicators cho @eq:smm-clique-lemma.
:::

Các cặp có phần giao nhỏ gần như độc lập, và chúng chỉ đóng góp $O(k^4/n)$. Các cặp có phần giao lớn phụ thuộc mạnh, nhưng chúng ít.

## Hai giá trị

::: theorem thm:smm-clique-two-point (Sự tập trung tại hai điểm của số clique) {lean="none: rests on lem:smm-clique-variance"}
Với mọi $n$ đủ lớn có một số nguyên $k \in \{k_0 - 1, k_0\}$ sao cho
$$ \mathbb{P}\bigl( \omega(G(n, 1/2)) \in \{k, k + 1\} \bigr) \ge 1 - 3 n^{-1/4} - \frac{4 (2 \log_2 n + 1)^4}{n} . $$
Nói riêng, $\omega(G(n, 1/2)) / (2 \log_2 n) \to 1$ theo xác suất.
:::

::: proof
Theo @prop:smm-clique-k0, $k_0 - 1 \ge \frac32 \log_2 n$ và $k_0 \le 2 \log_2 n + 1$ với $n$ đủ lớn. Vậy @lem:smm-clique-variance áp dụng được cho $k_0 - 1$ và cho $k_0$, và phần 1 của @prop:smm-clique-k0 áp dụng được tại $k_0 - 1$, $k_0$ và $k_0 + 1$. Ta dùng $\mathbb{P}(\omega \ge m) \le f(m)$ với mỗi $m$. Có hai trường hợp.

Nếu $f(k_0 + 1) \le n^{-1/4}$, lấy $k = k_0 - 1$. Khi đó $\mathbb{P}(\omega \ge k_0 + 1) \le n^{-1/4}$. Ngoài ra $f(k_0 - 1) \ge n^{1/2} f(k_0) \ge n^{1/2}$, nên bổ đề cho $\mathbb{P}(\omega < k_0 - 1) \le 2 n^{-1/2} + 4 (k_0 - 1)^4 / n$.

Nếu $f(k_0 + 1) > n^{-1/4}$, lấy $k = k_0$. Khi đó $f(k_0) \ge n^{1/2} f(k_0 + 1) > n^{1/4}$, nên bổ đề cho $\mathbb{P}(\omega < k_0) \le 2 n^{-1/4} + 4 k_0^4 / n$. Ngoài ra $f(k_0 + 2) \le n^{-1/2} f(k_0 + 1) < n^{-1/2}$, vì $f(k_0 + 1) < 1$. Vậy $\mathbb{P}(\omega \ge k_0 + 2) < n^{-1/2}$.

Trong cả hai trường hợp, hai sai số cộng lại nhiều nhất là $3 n^{-1/4} + 4 (2 \log_2 n + 1)^4 / n$. Khẳng định cuối suy ra từ $k_0 = 2 \log_2 n - O(\log \log n)$.
:::

Một biến ngẫu nhiên nhận một trong hai giá trị whp được gọi là **tập trung tại hai điểm**. Số clique có tính chất này dù trung bình của nó tăng như $2 \log_2 n$.

Với hầu hết các $n$, hai giá trị thu về một. Ta gọi $n$ là tốt khi $f(k_0) \ge \ln n$ và $f(k_0 + 1) \le 1 / \ln n$.

::: corollary cor:smm-clique-one-value (Một giá trị với hầu hết các $n$) {lean="none: rests on thm:smm-clique-two-point"}
Với mọi $n$ tốt đủ lớn,
$$ \mathbb{P}\bigl( \omega(G(n, 1/2)) = k_0 \bigr) \ge 1 - \frac{3}{\ln n} - \frac{4 (2 \log_2 n + 1)^4}{n} . $$
Số các $n \le N$ không tốt là $O(N \ln \ln N / \ln N)$.
:::

::: proof
Với $n$ tốt, mômen bậc nhất cho $\mathbb{P}(\omega \ge k_0 + 1) \le f(k_0 + 1) \le 1/\ln n$, và @lem:smm-clique-variance cho $\mathbb{P}(\omega < k_0) \le 2/\ln n + 4 k_0^4 / n$.

Với phép đếm, viết $f_n$ thay cho $f$ và $L = \ln N$, và xét $\sqrt{N} \le n \le N$. Theo @prop:smm-clique-k0, $k_0(n) \ge \frac12 \log_2 N$ với các $n$ này khi $N$ đủ lớn, nên mọi $k$ dưới đây thỏa mãn $k \ge 2 \ln L$ và $k \ge \log_2 L$. Nếu $n$ không tốt thì $1/L \le f_n(k) \le L$ với $k = k_0(n)$ hoặc $k = k_0(n) + 1$. Cố định $k$, và gọi $I_k$ là tập các $n$ với $1/L \le f_n(k) \le L$. Từ $f_{n+1}(k)/f_n(k) = (n + 1)/(n + 1 - k)$, giá trị $f_n(k)$ tăng theo $n$, nên $I_k$ là một khoảng $\{a, \dots, a + m\}$. Lôgarit của nó tăng thêm $-\ln(1 - k/(n + 1)) \ge k/(n + 1)$ ở mỗi bước, và tổng cộng tăng nhiều nhất $2 \ln L$. Vậy $k \ln((a + m + 1)/(a + 1)) \le 2 \ln L$, và $m \le (a + 1)(e^{2 \ln L / k} - 1) \le 4 (a + 1) \ln L / k$, vì $e^x - 1 \le 2x$ với $0 \le x \le 1$.

Tiếp theo ta chặn $a$. Từ $f_a(k) \le L$ và $\binom{a}{k} \ge (a/k)^k$ ta được $a \le k \, 2^{(k - 1)/2} L^{1/k} \le 2 k \, 2^{(k - 1)/2}$. Vậy $\lvert I_k \rvert = m + 1 \le 12 \cdot 2^{(k - 1)/2} \ln L + 1 \le 12 \cdot 2^{k/2} \ln L$. Các $k$ liên quan nhiều nhất là $k_1 = k_0(N) + 1$, vì $f_N(k) < N^{-1/2} < 1/L$ với $k \ge k_0(N) + 2$ theo phần 1 của @prop:smm-clique-k0. Ngoài ra $f_N(k_0(N)) \ge 1$ cùng với $\binom{N}{k} \le (eN/k)^k$ cho $2^{(k_0(N) - 1)/2} \le e N / k_0(N)$. Tổng của $12 \cdot 2^{k/2} \ln L$ theo $k \le k_1$ là một tổng cấp số nhân, nhiều nhất là $4 \cdot 12 \cdot 2^{k_1/2} \ln L \le 96 e N \ln L / k_0(N)$. Vì $k_0(N) \ge \log_2 N$ với $N$ đủ lớn, và các $n < \sqrt{N}$ thêm vào nhiều nhất $\sqrt{N}$, số đếm là $O(N \ln \ln N / \ln N)$.
:::

Các số liệu của @fig:smm-clique-f cho thấy hệ quả này hoạt động. Với $n = 1000$, $f(15) = 16.96 \ge \ln 1000$ và $f(16) = 0.032 \le 1/\ln 1000$, nên $n = 1000$ là tốt. Các cận trong chứng minh yếu ở kích thước này, nhưng mômen bậc hai chính xác cho $\mathbb{P}(X_{15} = 0) \le \operatorname{Var} X_{15} / f(15)^2 = 0.178$. Cùng với $\mathbb{P}(\omega \ge 16) \le 0.032$, ta được $\mathbb{P}(\omega(G(1000, 1/2)) = 15) \ge 0.79$.

## Tính số clique

Một phép tìm kiếm nhánh và cận tìm ra số clique chính xác của các đồ thị có vài trăm đỉnh.

::: algorithm alg:smm-clique-number (Số clique bằng nhánh và cận)
1. đặt $R$ rỗng, đặt $P$ là mọi đỉnh, và đặt kích thước tốt nhất là 0
2. tô màu $P$ theo kiểu tham lam, sao cho mỗi lớp màu là một tập độc lập, và sắp xếp $P$ theo màu
3. lấy các đỉnh $v$ của $P$ từ màu cuối cùng trở xuống; nếu $\lvert R \rvert$ cộng với màu của $v$ không vượt quá kích thước tốt nhất thì dừng nhánh này
4. nếu không, tìm kiếm với $R \cup \{v\}$ và các láng giềng của $v$ trong $P$, rồi bỏ $v$ khỏi $P$
5. khi $P$ rỗng, so sánh $\lvert R \rvert$ với kích thước tốt nhất
:::

Một clique gặp mỗi lớp màu nhiều nhất một lần, nên các màu chặn kích thước clique mà một nhánh có thể đạt tới. Chương trình `CliqueNumber` làm theo các bước này với các tập bit.

```go file=examples/D4/secondmoment/secondmoment.go region=clique-number
order, colors := colorSort(g, p)
for i := len(order) - 1; i >= 0; i-- {
    if size+colors[i] <= best {
        return
    }
    v := order[i]
    q := and(p, g.adj[v])
    if count(q) == 0 {
        best = max(best, size+1)
    } else {
        grow(size+1, q)
    }
    p[v/64] &^= 1 << (v % 64)
}
```

Phép thử kiểm tra chương trình so với một phép tìm kiếm trên mọi tập con trên 30 đồ thị ngẫu nhiên nhỏ. Nó cũng kiểm tra [[paley-graph|các đồ thị Paley]] (@def:srg-paley-graph) trên 13 và 17 đỉnh, có số clique bằng 3. @fig:smm-clique cho thấy số clique của 100 mẫu $G(200, 1/2)$, được sinh bởi một chương trình Python với hạt giống 6. Ở đây $k_0 = 11$, với $f(11) = 10.76$ và $f(12) = 0.083$, nên $n = 200$ là tốt, và 94 trong 100 đồ thị có $\omega = 11$.

::: figure fig:smm-clique {fig=d4-smm-clique width=0.6}
Số clique của 100 đồ thị mẫu $G(200, 1/2)$: 4 đồ thị có $\omega = 10$, 94 đồ thị có $\omega = 11$ và 2 đồ thị có $\omega = 12$ (hạt giống 6).
:::

::: check chk:smm-clique
1. Dùng @eq:smm-clique-ratio để tính $f(10)$ từ $f(9) = 27.68$ với $n = 100$.
2. Trong chứng minh của @lem:smm-clique-variance, vì sao các cặp với $\lvert S \cap T \rvert \le 1$ bị loại khỏi $\Delta$?
3. Vì sao @thm:smm-clique-two-point cũng cho hai giá trị của $\alpha(G(n, 1/2))$?
:::

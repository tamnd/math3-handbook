---
title: Phân phối dừng
source: content/P1-probability/12-markov/06-markov-stationary.md
source_hash: "f3e15641"
translator: agent
reviewed_by: ""
---

Trong @fig:n-step phân phối của thời tiết sau $n$ ngày ổn định tại $\frac{1}{46}(21, 13, 12)$. Một phân phối mà xích giữ nguyên một khi đã có nó là một phân phối dừng. Mục này chứng minh rằng một xích hữu hạn tối giản có đúng một phân phối dừng, và nối phân phối đó với các thời gian quay lại trung bình.

::: definition def:stationary-distribution (Phân phối dừng)
Một phân phối $\pi$ trên $S$ là một **phân phối dừng** của ma trận chuyển $P$ nếu
$$ \sum_{i \in S} \pi(i) \, P(i, j) = \pi(j) \quad \text{với mọi } j \in S . $$ {#eq:markov-stationary}
Trong dạng hàng, điều này là $\pi P = \pi$.
:::

Nếu $X_0$ có phân phối $\pi$ thì $X_1$ có phân phối $\pi P = \pi$ theo @thm:chapman-kolmogorov, và theo quy nạp mọi $X_n$ có phân phối $\pi$. Còn hơn thế. Theo @prop:markov-path, dãy $X_1, X_2, \dots$ là một xích với ma trận chuyển $P$ và phân phối ban đầu $\pi P = \pi$. Vậy nó có cùng phân phối với $X_0, X_1, \dots$: một xích bắt đầu từ $\pi$ trông như nhau từ mọi thời điểm trở đi. Xích vẫn di chuyển; chỉ phân phối của nó giữ cố định.

Phương trình @eq:markov-stationary là một sự cân bằng các dòng chảy. Hãy xem $\pi(i)$ như một lượng cát tại $i$, và chuyển phần $P(i, j)$ của nó đến $j$ ở mỗi bước. Lượng cát đến $j$ là $\sum_i \pi(i) P(i, j)$, và phân phối là dừng khi lượng này bằng lượng cát đã có ở đó.

::: example ex:markov-weather-stationary (Phân phối dừng của thời tiết)
Với xích thời tiết các phương trình @eq:markov-stationary là
$$ \pi_0 = 0.7 \pi_0 + 0.3 \pi_1 + 0.2 \pi_2 , \quad \pi_1 = 0.2 \pi_0 + 0.4 \pi_1 + 0.3 \pi_2 , \quad \pi_2 = 0.1 \pi_0 + 0.3 \pi_1 + 0.5 \pi_2 . $$
Cộng ba phương trình được $\pi_0 + \pi_1 + \pi_2 = \pi_0 + \pi_1 + \pi_2$, nên một phương trình suy ra từ hai phương trình kia. Dùng hai phương trình đầu và điều kiện $\pi_0 + \pi_1 + \pi_2 = 1$. Phương trình đầu cho $3 \pi_0 = 3 \pi_1 + 2 \pi_2$, và phương trình thứ hai cho $6 \pi_1 = 2 \pi_0 + 3 \pi_2$. Nghiệm của chúng tỉ lệ với $(21, 13, 12)$, nên
$$ \pi = \left(\tfrac{21}{46}, \tfrac{13}{46}, \tfrac{12}{46}\right) \approx (0.4565, 0.2826, 0.2609) . $$
Kiểm tra phương trình thứ ba: $0.1 \cdot 21 + 0.3 \cdot 13 + 0.5 \cdot 12 = 2.1 + 3.9 + 6 = 12$.
:::

::: example ex:markov-ehrenfest-stationary (Các bình Ehrenfest)
Với xích Ehrenfest có $M$ quả bóng, phân phối $\pi(k) = \binom{M}{k} 2^{-M}$ là dừng. Đây là [[binomial-distribution|phân phối nhị thức]] với các tham số $M$ và $\frac12$ (@def:binomial): mỗi quả bóng ở trong bình bên trái với xác suất $\frac12$, một cách độc lập. Để kiểm tra @eq:markov-stationary, trạng thái $k$ đến được từ $k - 1$ và từ $k + 1$:
$$ \binom{M}{k - 1} \frac{M - k + 1}{M} + \binom{M}{k + 1} \frac{k + 1}{M} = \binom{M}{k} \frac{k}{M} + \binom{M}{k} \frac{M - k}{M} = \binom{M}{k} , $$
với các đẳng thức $\binom{M}{k-1}(M - k + 1) = \binom{M}{k} k$ và $\binom{M}{k+1}(k + 1) = \binom{M}{k}(M - k)$. Với $M = 3$ phân phối là $\frac18 (1, 3, 3, 1)$.
:::

## Sự tồn tại và tính duy nhất

Một xích hữu hạn tối giản quay lại mỗi trạng thái một cách nhanh chóng. Bổ đề tiếp theo làm cho điều này chính xác. Với một trạng thái $k$, hãy nhớ lại thời điểm chạm $H_k = H_{\{k\}}$ của Mục 4 và thời điểm quay lại $T_k$ của Mục 5.

::: lemma lem:markov-geometric-tail (Thời điểm chạm có đuôi hình học)
Cho xích tối giản trên một tập hữu hạn $S$, và cho $k$ là một trạng thái. Có một số nguyên $m \ge 1$ và một số $\varepsilon > 0$ với $\mathbb{P}_i(H_k > tm) \le (1 - \varepsilon)^t$ với mọi trạng thái $i$ và mọi $t \ge 0$. Đặc biệt, $\mathbb{E}_i[H_k] \le \frac{m}{\varepsilon}$ và $\mathbb{E}_k[T_k] < \infty$.
:::

::: proof
Với mỗi $i$ chọn $m_i$ với $P^{m_i}(i, k) > 0$. Cho $m$ là số $m_i$ lớn nhất, ít nhất bằng 1, và cho $\varepsilon$ là số $P^{m_i}(i, k)$ nhỏ nhất. Khi đó $\mathbb{P}_i(H_k \le m) \ge \mathbb{P}_i(X_{m_i} = k) \ge \varepsilon$ với mọi $i$. Bây giờ quy nạp theo $t$. Biến cố $\{H_k > tm\}$ là hợp rời của các biến cố $A_l = \{H_k > tm, X_{tm} = l\}$, và mỗi $A_l$ chỉ phụ thuộc vào $X_0, \dots, X_{tm}$. Biết $A_l$, xích bắt đầu lại tại $l$ theo @prop:markov-restart, và nó tránh $k$ thêm $m$ bước với xác suất không quá $1 - \varepsilon$. Vậy
$$ \mathbb{P}_i(H_k > (t + 1) m) \le \sum_l \mathbb{P}_i(A_l) (1 - \varepsilon) = \mathbb{P}_i(H_k > tm) (1 - \varepsilon) . $$
Theo công thức đuôi, $\mathbb{E}_i[H_k] = \sum_{s \ge 0} \mathbb{P}_i(H_k > s)$. Gom các $s$ thành các khối $m$ số: khối $tm \le s < (t + 1) m$ đóng góp không quá $m (1 - \varepsilon)^t$, và chuỗi hình học (@prop:ser-geometric) cho cận $\frac{m}{\varepsilon}$. Cuối cùng, theo phân tích bước đầu, $\mathbb{E}_k[T_k] = 1 + \sum_j P(k, j) \mathbb{E}_j[H_k] \le 1 + \frac{m}{\varepsilon}$.
:::

::: theorem thm:stationary-exists-unique (Sự tồn tại và tính duy nhất của phân phối dừng)
Một xích tối giản trên một tập hữu hạn $S$ có đúng một phân phối dừng $\pi$. Nó có $\pi(k) > 0$ với mọi $k$, và
$$ \pi(k) = \frac{1}{\mathbb{E}_k[T_k]} . $$ {#eq:markov-kac}
:::

::: proof
Sự tồn tại. Cố định một trạng thái $k$, và với mỗi $j$ cho $\nu(j)$ là số lần thăm trung bình đến $j$ trong một chuyến đi từ $k$, tại các thời điểm $0, 1, \dots, T_k - 1$:
$$ \nu(j) = \sum_{n=0}^{\infty} \mathbb{P}_k(X_n = j, \ n < T_k) . $$
Khi đó $\nu(k) = 1$, vì lần thăm duy nhất đến $k$ trước $T_k$ là tại thời điểm 0. Ngoài ra $\sum_j \nu(j) = \sum_n \mathbb{P}_k(T_k > n) = \mathbb{E}_k[T_k]$ theo công thức đuôi, và số này hữu hạn theo @lem:markov-geometric-tail.

Bây giờ đếm các lần thăm tại các thời điểm $1, \dots, T_k$ thay cho $0, \dots, T_k - 1$. Xích ở $k$ tại các thời điểm 0 và $T_k$, và không ở đó tại thời điểm nào ở giữa, nên số đếm không thay đổi với mọi $j$:
$$ \nu(j) = \sum_{n=1}^{\infty} \mathbb{P}_k(X_n = j, \ n \le T_k) . $$
Biến cố $\{n \le T_k\}$ nói rằng $X_1, \dots, X_{n-1}$ khác $k$. Vậy $\{X_{n-1} = i, \ n \le T_k\}$ chỉ phụ thuộc vào $X_0, \dots, X_{n-1}$, và biết biến cố đó, $X_n = j$ có xác suất $P(i, j)$ theo @prop:markov-restart. Tách theo giá trị $i$ của $X_{n-1}$:
$$ \nu(j) = \sum_{n=1}^{\infty} \sum_i \mathbb{P}_k(X_{n-1} = i, \ n - 1 < T_k) \, P(i, j) = \sum_i \nu(i) \, P(i, j) . $$
Vậy $\pi = \nu / \mathbb{E}_k[T_k]$ là một phân phối dừng, với $\pi(k) = \frac{1}{\mathbb{E}_k[T_k]}$.

Tính duy nhất. Cho $\pi$ là một phân phối dừng bất kỳ, và chạy xích với $X_0 \sim \pi$. Cố định $k$. Với $s \ge 0$ cho $b_s = \mathbb{P}_\pi(X_0 \ne k, X_1 \ne k, \dots, X_s \ne k)$, và cho $b_{-1} = 1$. Với $n \ge 1$,
$$ \mathbb{P}_\pi(X_0 = k, X_1 \ne k, \dots, X_{n-1} \ne k) = \mathbb{P}_\pi(X_1 \ne k, \dots, X_{n-1} \ne k) - b_{n-1} = b_{n-2} - b_{n-1} , $$
trong đó bước cuối dùng sự kiện $X_1, X_2, \dots$ có cùng phân phối với $X_0, X_1, \dots$. Vế trái là $\pi(k) \mathbb{P}_k(T_k \ge n)$. Cộng theo $n = 1, \dots, N$; vế phải rút gọn liên tiếp:
$$ \pi(k) \sum_{n=1}^{N} \mathbb{P}_k(T_k \ge n) = 1 - b_{N-1} . $$
Khi $N \to \infty$, vế trái tiến đến $\pi(k) \mathbb{E}_k[T_k]$ theo công thức đuôi. Ở vế phải, $b_{N-1} \le \sum_i \pi(i) \mathbb{P}_i(H_k > N - 1)$, tiến đến 0 theo @lem:markov-geometric-tail. Vậy $\pi(k) \mathbb{E}_k[T_k] = 1$ với mọi $k$. Điều này xác định $\pi$, nên phân phối dừng là duy nhất, và nó là phân phối của phần tồn tại.
:::

Công thức @eq:markov-kac là bổ đề Kac, theo tên Mark Kac, người chứng minh nó năm 1947 cho các quá trình dừng tổng quát [@kac1947]. Nó biến một phân phối thành một thời gian: một trạng thái với xác suất dừng $\pi(k)$ được thăm trung bình một lần sau mỗi $\frac{1}{\pi(k)}$ bước. Trong xích thời tiết, sau một ngày mưa, ngày mưa tiếp theo đến sau trung bình $\frac{46}{12} \approx 3.83$ ngày, và sau một ngày nắng, ngày nắng tiếp theo đến sau trung bình $\frac{46}{21} \approx 2.19$ ngày.

::: example ex:markov-ehrenfest-return (Vì sao khí không quay về)
Trong xích Ehrenfest với $M$ quả bóng, trạng thái 0 có $\pi(0) = 2^{-M}$. Theo @eq:markov-kac, xích cần trung bình $2^M$ bước để quay lại trạng thái có mọi quả bóng ở bình bên phải. Với $M = 3$ con số này là 8 bước. Với $M = 100$ nó là $2^{100} \approx 1.3 \cdot 10^{30}$ bước. Xích là hồi quy, nên nó chắc chắn quay lại, nhưng với một bước mỗi giây, thời gian chờ là khoảng $4 \cdot 10^{22}$ năm. Vợ chồng Ehrenfest dùng mô hình này để chỉ ra rằng về lý thuyết một chất khí có thể quay lại một trạng thái có trật tự nhưng trong thực tế vẫn không bao giờ làm vậy [@ehrenfest1907].
:::

## Tính phân phối dừng

Với một xích nhỏ, hãy giải hệ phương trình tuyến tính @eq:markov-stationary với điều kiện $\sum_i \pi(i) = 1$, như trong @ex:markov-weather-stationary. Với một xích lớn, hãy đẩy một phân phối về phía trước cho đến khi nó thôi thay đổi. Mục 7 chứng minh rằng phân phối hội tụ khi xích không tuần hoàn.

::: algorithm alg:power-iteration (Phép lặp lũy thừa)
Đầu vào: một ma trận chuyển $P$ trên các trạng thái $0, \dots, m - 1$, một dung sai $\delta > 0$, một số bước tối đa. Đầu ra: một xấp xỉ của phân phối dừng.

1. Đặt $\mu$ là phân phối đều, $\mu(i) = \frac1m$.
2. Lặp lại:
3. | Tính $\mu' = \mu P$, tức là $\mu'(j) = \sum_i \mu(i) P(i, j)$.
4. | Nếu $\frac12 \sum_j |\mu'(j) - \mu(j)| < \delta$, trả về $\mu'$.
5. | Đặt $\mu = \mu'$.
:::

Đại lượng ở bước 4 là khoảng cách của Mục 7 giữa hai phân phối. Phương thức `PowerIteration` của gói Go là thuật toán này, với `Forward` cho bước 3.

```go file=examples/P1/markov/markov.go region=power
n := c.N()
mu := make([]float64, n)
for i := range mu {
    mu[i] = 1 / float64(n)
}
for k := 1; k <= maxIter; k++ {
    next := c.Forward(mu)
    if TV(next, mu) < tol {
        return next, k
    }
    mu = next
}
return mu, maxIter
```

Với xích thời tiết và $\delta = 10^{-12}$, phương thức dừng sau 35 bước, và câu trả lời của nó trùng với $\frac{1}{46}(21, 13, 12)$ đến 11 chữ số thập phân. Sai số co lại theo hệ số $0.4732$ ở mỗi bước, trị riêng thứ hai của Mục 2, và $0.4732^{35} \approx 4 \cdot 10^{-12}$.

## Không gian trạng thái vô hạn

Trên một tập vô hạn $S$, một xích tối giản không nhất thiết có phân phối dừng. Bước ngẫu nhiên đơn giản trên $\mathbb{Z}$ không có phân phối dừng nào. Phương trình @eq:markov-stationary cho nó là $\pi(j) = \frac12 \pi(j - 1) + \frac12 \pi(j + 1)$, nên $\pi(j + 1) - \pi(j) = \pi(j) - \pi(j - 1)$: các hiệu là hằng, và $\pi(j) = a + bj$. Một phân phối không âm với mọi $j$, nên $b = 0$, và khi đó $\sum_j \pi(j)$ bằng 0 hoặc $\infty$, không bao giờ bằng 1. Câu trả lời tổng quát là: một xích tối giản trên một tập đếm được có phân phối dừng khi và chỉ khi các trạng thái của nó hồi quy dương, và khi đó phân phối là duy nhất và được cho bởi @eq:markov-kac [@norris1997]. Bước ngẫu nhiên trên $\mathbb{Z}$ là hồi quy không (@ex:markov-walk-null), và đó là lý do nó không có phân phối dừng.

::: pitfall pit:markov-stationary-not-limit
Một phân phối dừng không nhất thiết là một giới hạn. Xích Ehrenfest có phân phối dừng $\frac18(1, 3, 3, 1)$ với $M = 3$, nhưng từ trạng thái 0 phân phối của $X_n$ không hội tụ: tại các thời điểm chẵn xích ở trong $\{0, 2\}$, và tại các thời điểm lẻ ở trong $\{1, 3\}$. Ngoài ra, một xích không tối giản có thể có nhiều phân phối dừng. Trong xích của @ex:markov-classes, khối lượng điểm tại 5 là dừng, và phân phối đều trên $\{3, 4\}$ cũng vậy.
:::

::: check chk:markov-stationary
1. Hãy tìm phân phối dừng của xích của @ex:markov-three, và thời gian quay lại trung bình về trạng thái 1.
2. Một xích hai trạng thái có $P(0, 1) = a$ và $P(1, 0) = b$, với $0 < a, b \le 1$. Hãy tìm phân phối dừng của nó.
3. Hãy dùng @eq:markov-kac để tìm thời gian quay lại trung bình về trạng thái 1 của xích Ehrenfest với $M = 3$.
:::

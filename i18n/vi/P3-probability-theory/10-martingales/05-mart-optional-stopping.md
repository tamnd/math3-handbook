---
title: Định lý dừng tùy chọn
source: content/P3-probability-theory/10-martingales/05-mart-optional-stopping.md
source_hash: "2841ae58"
translator: agent
reviewed_by: ""
---

Một martingale giữ trung bình của nó tại mỗi thời điểm cố định. **Định lý dừng tùy chọn** nói rằng nó cũng giữ trung bình tại một thời điểm dừng, nếu không có gì là không bị chặn. Cần có một điều kiện nào đó: bước ngẫu nhiên dừng tại lần đầu tiên đến $1$ có giá trị $1$ ở đó, mặc dù nó bắt đầu tại $0$.

## Định lý

::: theorem thm:mart-optional-stopping (Định lý dừng tùy chọn)
Cho $(X_n)$ là một martingale dưới và $\tau$ là một thời điểm dừng.

1. Thời điểm bị chặn: nếu $\sigma$ là một thời điểm dừng với $\tau \le \sigma \le N$ cho một hằng số $N$, thì $\mathbb{E}[X_\sigma \mid \mathcal{F}_\tau] \ge X_\tau$, và do đó $\mathbb{E}[X_\sigma] \ge \mathbb{E}[X_\tau] \ge \mathbb{E}[X_0]$.
2. Thời điểm không bị chặn: $X_\tau$ khả tích và $\mathbb{E}[X_\tau] \ge \mathbb{E}[X_0]$ trong mỗi trường hợp sau.
   - (a) $\mathbb{E}[\tau] < \infty$, và $\lvert X_n - X_{n-1} \rvert \le c$ với mỗi $n \ge 1$ và một hằng số $c$.
   - (b) $\tau < \infty$ hầu chắc chắn, và $\lvert X_{\tau \wedge n} \rvert \le K$ với mỗi $n$ và một hằng số $K$.

Với một martingale trên, các bất đẳng thức đổi chiều. Với một martingale, chúng là các đẳng thức: $\mathbb{E}[X_\sigma \mid \mathcal{F}_\tau] = X_\tau$ ở phần 1, và $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$ ở phần 2.
:::

::: proof
1. Trước hết là các trung bình. Cho $\pi \le \sigma \le N$ là các thời điểm dừng, và $H_k = \mathbf{1}\{\pi < k \le \sigma\} = \mathbf{1}\{\pi \le k - 1\} - \mathbf{1}\{\sigma \le k - 1\}$, là khả đoán và nằm trong $[0, 1]$. Tổng $\sum_{k=1}^N H_k (X_k - X_{k-1})$ là một tổng lồng nhau, bằng $X_\sigma - X_\pi$. Theo @thm:mart-transform, $\mathbb{E}[X_\sigma - X_\pi] = \mathbb{E}[(H \cdot X)_N] \ge \mathbb{E}[(H \cdot X)_0] = 0$. Các biến $X_\pi$ và $X_\sigma$ khả tích, vì $\lvert X_\pi \rvert \le \sum_{k \le N} \lvert X_k \rvert$.

Bây giờ là dạng có điều kiện. $X_\tau$ là $\mathcal{F}_\tau$-đo được theo @prop:mart-stopping-rules. Cho $A \in \mathcal{F}_\tau$, và đặt $\pi = \tau$ trên $A$ và $\pi = \sigma$ trên $A^c$. Khi đó
$$ \{\pi \le n\} = \big(A \cap \{\tau \le n\}\big) \cup \big(A^c \cap \{\sigma \le n\}\big) \in \mathcal{F}_n , $$
vì $A \in \mathcal{F}_\tau$ và $A^c \in \mathcal{F}_\tau \subseteq \mathcal{F}_\sigma$. Vậy $\pi$ là một thời điểm dừng với $\pi \le \sigma \le N$, và $\mathbb{E}[X_\sigma - X_\pi] \ge 0$. Nhưng $X_\sigma - X_\pi = (X_\sigma - X_\tau) \mathbf{1}_A$. Vậy $\mathbb{E}[X_\sigma \mathbf{1}_A] \ge \mathbb{E}[X_\tau \mathbf{1}_A]$ với mỗi $A \in \mathcal{F}_\tau$. Đặt $Y = \mathbb{E}[X_\sigma \mid \mathcal{F}_\tau]$ và lấy $A = \{Y < X_\tau\}$. Khi đó $\mathbb{E}[(Y - X_\tau) \mathbf{1}_A] \ge 0$, và biến dưới dấu trung bình là $< 0$ trên $A$. Vậy $\mathbb{P}(A) = 0$. Phần 1 cho cặp $0 \le \tau$ cho ta $\mathbb{E}[X_\tau] \ge \mathbb{E}[X_0]$.

2. Trong cả hai trường hợp $\tau < \infty$ hầu chắc chắn, nên $X_{\tau \wedge n} \to X_\tau$ hầu chắc chắn. Theo phần 1 với các thời điểm bị chặn $0 \le \tau \wedge n$, $\mathbb{E}[X_{\tau \wedge n}] \ge \mathbb{E}[X_0]$. Trong trường hợp (a),
$$ \lvert X_{\tau \wedge n} \rvert \le \lvert X_0 \rvert + \sum_{k=1}^{\tau \wedge n} \lvert X_k - X_{k-1} \rvert \le \lvert X_0 \rvert + c \tau , $$
và vế phải khả tích. Trong trường hợp (b) cận là $K$. Trong cả hai trường hợp, hội tụ bị trội (N6, @thm:mct-dominated) cho $\mathbb{E}[X_\tau] = \lim_n \mathbb{E}[X_{\tau \wedge n}] \ge \mathbb{E}[X_0]$, và biến trội làm cho $X_\tau$ khả tích. Với một martingale trên, áp dụng định lý cho $-X$, và với một martingale, cho $X$ và $-X$.
:::

::: lean thm:mart-optional-stopping
:::

Với bước ngẫu nhiên dừng tại lần đầu tiên đến $1$, (a) không thỏa vì $\mathbb{E}[\tau] = \infty$, và (b) không thỏa vì bước ngẫu nhiên dừng không có cận dưới. Cả hai điều kiện đều làm cho $(X_{\tau \wedge n})$ khả tích đều (@prop:pexp-bounded-lp-ui), và Chương 11 chỉ ra rằng điều kiện này là đủ. Phương pháp là: tìm một martingale chứa đại lượng chưa biết, kiểm tra một điều kiện, và giải $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$.

## Bài toán phá sản của con bạc

Một bước ngẫu nhiên bắt đầu tại $i \in \{0, \ldots, N\}$, và các bước $\xi_k$ của nó độc lập, bằng $+1$ với xác suất $p$ và $-1$ với xác suất $q = 1 - p$. Cho $\tau$ là thời điểm đầu tiên bước ngẫu nhiên $S_n = i + \xi_1 + \cdots + \xi_n$ bằng $0$ hoặc $N$. Đặt $r_i = \mathbb{P}(S_\tau = 0)$ và $k_i = \mathbb{E}[\tau]$. P1, @prop:gamblers-ruin đã tìm cả hai bằng phân tích bước đầu. Bốn martingale cho ta chúng mà không cần hệ thức truy hồi.

::: proposition prop:mart-gambler-ruin (Phá sản qua martingale) {lean="none: thư viện này chưa định nghĩa mô hình phá sản của con bạc, một bước ngẫu nhiên dừng ở hai đầu"}
Trong bài toán phá sản của con bạc với $0 < p < 1$, $\mathbb{E}[\tau] < \infty$, và với $\rho = q/p$:

1. nếu $p = \frac12$, thì $r_i = 1 - \frac{i}{N}$ và $k_i = i(N - i)$;
2. nếu $p \ne \frac12$, thì $r_i = \dfrac{\rho^i - \rho^N}{1 - \rho^N}$ và $k_i = \dfrac{N(1 - r_i) - i}{p - q}$.
:::

::: proof
Từ mỗi điểm của $(0, N)$, $N$ bước lên liên tiếp kết thúc trò chơi. Vậy $\mathbb{P}(\tau > mN) \le (1 - p^N)^m$, và $\mathbb{E}[\tau] = \sum_{n \ge 0} \mathbb{P}(\tau > n) \le N \sum_{m \ge 0} (1 - p^N)^m < \infty$. Bước ngẫu nhiên dừng nằm trong $[0, N]$, và $S_\tau$ là $0$ hoặc $N$.

1. $S_n$ là một martingale (@prop:mart-examples, phần 1), và bước ngẫu nhiên dừng bị chặn. Điều kiện (b) cho $i = \mathbb{E}[S_\tau] = N(1 - r_i)$. Tiếp theo, $S_n^2 - n$ là một martingale (phần 2, dịch đi bởi điểm xuất phát hằng $i$). Theo phần 1 của @thm:mart-optional-stopping, $\mathbb{E}[S_{\tau \wedge n}^2] = i^2 + \mathbb{E}[\tau \wedge n]$. Khi $n \to \infty$, định lý hội tụ đơn điệu ở vế phải và định lý hội tụ bị chặn ở vế trái cho $\mathbb{E}[S_\tau^2] = i^2 + \mathbb{E}[\tau]$. Vậy $k_i = N^2(1 - r_i) - i^2 = Ni - i^2$.

2. $\mathbb{E}[\rho^{\xi_k}] = p \frac{q}{p} + q \frac{p}{q} = 1$, nên $\rho^{S_n} = \rho^i \prod_{k \le n} \rho^{\xi_k}$ là một martingale (phần 3 của @prop:mart-examples). Khi bị dừng, nó nằm giữa $\min(1, \rho^N)$ và $\max(1, \rho^N)$. Điều kiện (b) cho $\rho^i = r_i + (1 - r_i) \rho^N$, đó chính là công thức cho $r_i$. Tiếp theo, $S_n - (p - q) n$ là một martingale với các số gia bị chặn bởi $2$, và $\mathbb{E}[\tau] < \infty$. Điều kiện (a) cho $i = \mathbb{E}[S_\tau] - (p - q)\mathbb{E}[\tau] = N(1 - r_i) - (p - q) k_i$.
:::

Các công thức khớp với P1, @prop:gamblers-ruin. Các hàm Go `RuinProb` và `MeanDuration` tính chúng, và phép thử kiểm tra chúng với các phương trình tuyến tính của phân tích bước đầu. `SimulateRuin` chơi $200\,000$ trò chơi với hạt giống $2$ từ $i = 10$, với $N = 20$.

| $p$ | $r_{10}$ | mô phỏng | $k_{10}$ | mô phỏng |
| --- | --- | --- | --- | --- |
| $0.50$ | $0.5000$ | $0.5016$ | $100.00$ | $99.84$ |
| $0.49$ | $0.5987$ | $0.6003$ | $98.70$ | $98.49$ |
| $0.45$ | $0.8815$ | $0.8823$ | $76.30$ | $76.24$ |

Một độ lệch $0.01$ làm tăng xác suất phá sản từ $\frac12$ lên $0.60$. @fig:mart-ruin cho thấy mọi điểm xuất phát.

::: figure fig:mart-ruin {fig=p3-mart-ruin width=1.0 panels=2}
Bài toán phá sản của con bạc với $N = 20$ cho $p = 0.5$, $0.49$ và $0.45$. (a) Xác suất phá sản $r_i$ theo điểm xuất phát $i$. (b) Thời gian trung bình $k_i$, theo đơn vị $100$. Các đường cong là các công thức của @prop:mart-gambler-ruin, và các chấm là kết quả mô phỏng $2000$ trò chơi từ mỗi điểm xuất phát chẵn, với hạt giống numpy $2$.
:::

## Chờ một từ

Những con khỉ gõ các chữ cái độc lập, mỗi chữ cái phân phối đều trên một bảng chữ cái gồm $m$ chữ cái. Cho $\tau$ là thời điểm đầu tiên mà $L$ chữ cái cuối cùng tạo thành một từ cho trước $w = w_1 \cdots w_L$. Một sòng bạc đầy con bạc tìm ra $\mathbb{E}[\tau]$. Gọi $j \in \{1, \ldots, L\}$ là một độ chồng của $w$ khi $j$ chữ cái đầu tiên của $w$ là $j$ chữ cái cuối cùng của nó, $w_1 \cdots w_j = w_{L-j+1} \cdots w_L$. Độ dài $L$ luôn là một độ chồng.

::: proposition prop:mart-abracadabra (Thời gian chờ một từ) {lean="none: thư viện này chưa định nghĩa sòng bạc gồm những con bạc đặt cược vào các chữ cái của từ"}
$\mathbb{E}[\tau] = \sum_j m^j$, trong đó tổng chạy qua các độ chồng $j$ của $w$.
:::

::: proof
Trước chữ cái $n$, một con bạc mới đến với $1$ và cược số tiền đó theo tỉ lệ cược công bằng rằng chữ cái $n$ là $w_1$: khi đó anh ta có $m$ hoặc $0$. Nếu thắng, anh ta cược tất cả rằng chữ cái $n + 1$ là $w_2$, và cứ thế, cho đến khi anh ta thua hoặc đã cược trên cả $L$ chữ cái. Vốn của anh ta là một tích các thừa số độc lập có trung bình $1$, nên nó là một martingale.

Cho $M_n$ là tổng các vốn sau chữ cái $n$ trừ đi $n$ đơn vị mà các con bạc mang đến, một martingale với $M_0 = 0$. Có nhiều nhất $L$ con bạc đang chơi tại mỗi thời điểm, mỗi người có nhiều nhất $m^L$, nên $\lvert M_n - M_{n-1} \rvert \le 1 + L m^L$. Các chữ cái trong các khối rời nhau $\{kL + 1, \ldots, kL + L\}$ tạo thành $w$ với xác suất $m^{-L}$ mỗi khối, một cách độc lập, nên $\mathbb{P}(\tau > kL) \le (1 - m^{-L})^k$ và $\mathbb{E}[\tau] < \infty$. Điều kiện (a) của @thm:mart-optional-stopping cho $\mathbb{E}[M_\tau] = 0$.

Tại thời điểm $\tau$ chưa có con bạc nào kết thúc sớm hơn, vì $\tau$ là lần xuất hiện đầu tiên của $w$. Con bạc đến trước chữ cái $\tau - j + 1$ đã thấy $j$ chữ cái cuối cùng của $w$. Anh ta có $m^j$ nếu chúng là $j$ chữ cái đầu tiên của $w$, và $0$ nếu không. Mọi con bạc đến sớm hơn đều có $0$. Vậy $M_\tau = \sum_j m^j - \tau$, với tổng chạy qua các độ chồng, và $\mathbb{E}[\tau] = \sum_j m^j$.
:::

Với ABRACADABRA trên $26$ chữ cái, các độ chồng là $1$, $4$ và $11$, như @fig:mart-abracadabra cho thấy. Vậy thời gian chờ trung bình là $26^{11} + 26^4 + 26 = 3\,670\,344\,487\,444\,778$, lớn hơn $26^{11}$ một chút. Với một đồng xu cân đối, hàm Go `WaitingTime` của @alg:mart-waiting-word cho các trung bình chính xác, và `SimulateWaiting` ước lượng chúng từ $200\,000$ lần chạy với hạt giống $3$.

| từ | HT | HH | HTH | HHH | HTHT |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{E}[\tau]$ | $4$ | $6$ | $10$ | $14$ | $20$ |
| mô phỏng | $3.994$ | $6.012$ | $9.994$ | $13.976$ | $19.977$ |

HH và HT có khả năng xuất hiện như nhau tại mỗi vị trí, nhưng HH cần nhiều thời gian hơn. Các lần xuất hiện của nó tụ thành cụm, vì sau HH chữ cái tiếp theo lại cho HH với xác suất $\frac12$. Về lâu dài cả hai từ xuất hiện thường xuyên như nhau, nên các cụm của HH để lại những khoảng trống dài hơn.

::: figure fig:mart-abracadabra {fig=p3-mart-abracadabra width=1.0}
Từ ABRACADABRA tại thời điểm $\tau$ của lần xuất hiện đầu tiên, với các thời điểm $\tau - 10, \ldots, \tau$ dưới các chữ cái. Các dấu ngoặc đánh dấu ba con bạc vẫn còn tiền. Người đến trước chữ cái đầu tiên có $26^{11}$, người đến trước ABRA thứ hai có $26^4$, và người đến trước chữ A cuối cùng có $26$.
:::

::: algorithm alg:mart-waiting-word (Thời gian chờ một từ) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/martingale/martingale.go region=waiting-word
// Overlaps returns the lengths j = 1, ..., len(w) for which the first j letters
// of w equal its last j letters. The length len(w) is always one of them.
func Overlaps(w string) []int {
    var out []int
    for j := 1; j <= len(w); j++ {
        if w[:j] == w[len(w)-j:] {
            out = append(out, j)
        }
    }
    return out
}

// WaitingTime returns the mean number of letters until the word w first
// appears in a sequence of independent letters, uniform on an alphabet of m
// letters. By the casino of gamblers it is the sum of m^j over the overlaps j.
func WaitingTime(w string, m uint64) uint64 {
    var t uint64
    for _, j := range Overlaps(w) {
        p := uint64(1)
        for range j {
            p *= m
        }
        t += p
    }
    return t
}
```
:::

::: check chk:mart-optional-stopping
1. Với bước ngẫu nhiên công bằng xuất phát từ $0$ và $\tau$ là thời điểm đầu tiên nó ở $-a$ hoặc $b$, với $a, b > 0$ là các số nguyên, hãy tìm $\mathbb{P}(S_\tau = b)$ và $\mathbb{E}[\tau]$.
2. Tìm thời gian chờ trung bình cho HTTH và cho HHTT với một đồng xu cân đối.
3. Chiến lược gấp đôi không có giới hạn vi phạm những điều kiện nào của @thm:mart-optional-stopping?
:::

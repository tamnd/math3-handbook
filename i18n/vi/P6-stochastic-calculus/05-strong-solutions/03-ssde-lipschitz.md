---
title: Các hệ số Lipschitz
source: content/P6-stochastic-calculus/05-strong-solutions/03-ssde-lipschitz.md
source_hash: "61fa49d2"
translator: agent
reviewed_by: ""
---

Với một phương trình vi phân thường $x' = b(t, x)$ có $b$ Lipschitz theo $x$, phép lặp Picard $x_{n+1}(t) = x_0 + \int_0^t b(s, x_n(s)) \, ds$ hội tụ, và bổ đề Grönwall chứng minh tính duy nhất. Cả hai bước đều chuyển được sang @eq:ssde-sde, với bất đẳng thức Doob dùng cho tích phân ngẫu nhiên.

Trong cả mục này, có một hằng số $K$ sao cho với mọi $t \ge 0$ và $x, y \in \mathbb{R}^d$
$$ \lvert b(t, x) - b(t, y) \rvert + \lvert \sigma(t, x) - \sigma(t, y) \rvert \le K \lvert x - y \rvert , \qquad \lvert b(t, x) \rvert + \lvert \sigma(t, x) \rvert \le K (1 + \lvert x \rvert) . $$ {#eq:ssde-lipschitz}

::: lemma lem:ssde-gronwall (Bổ đề Grönwall)
Cho $g$ là một hàm Borel bị chặn trên $[0, T]$, và cho $a \ge 0$ và $L \ge 0$ là các hằng số sao cho
$$ g(t) \le a + L \int_0^t g(s) \, ds \quad \text{với mọi } t \in [0, T] . $$
Khi đó $g(t) \le a e^{L t}$ với mọi $t \in [0, T]$.
:::

::: proof
Giả sử $\lvert g \rvert \le G$. Thay bất đẳng thức vào chính vế phải của nó. Vì $L \ge 0$, tích phân giữ nguyên thứ tự, và sau $n$ bước ta được
$$ g(t) \le a \sum_{k = 0}^{n - 1} \frac{(L t)^k}{k!} + L^n \int_{0 < s_n < \dots < s_1 < t} g(s_n) \, ds_n \cdots ds_1 \le a \sum_{k = 0}^{n - 1} \frac{(L t)^k}{k!} + G \frac{(L t)^n}{n!} , $$
vì đơn hình $\{ 0 < s_n < \dots < s_1 < t \}$ có thể tích $t^n/n!$. Khi $n \to \infty$, vế phải dần tới $a e^{L t}$.
:::

Với một quá trình $Y$ liên tục và thích nghi trong $\mathbb{R}^d$ có $\mathbb{E} \sup_{t \le T} \lvert Y_t \rvert^2 < \infty$ với mọi $T$, và với $\xi \in L^2$, đặt
$$ \Phi(Y)_t = \xi + \int_0^t b(s, Y_s) \, ds + \int_0^t \sigma(s, Y_s) \, dB_s . $$
Một nghiệm của @eq:ssde-integral là một điểm bất động $\Phi(X) = X$.

::: theorem thm:ssde-existence (Sự tồn tại và tính duy nhất, Itô)
Cho $b$ và $\sigma$ thỏa mãn @eq:ssde-lipschitz, và cho $\xi$ là $\mathcal{F}_0$-đo được với $\mathbb{E} \lvert \xi \rvert^2 < \infty$. Khi đó @eq:ssde-sde có một nghiệm mạnh $X$ xuất phát từ $\xi$ thỏa mãn $\mathbb{E} \sup_{t \le T} \lvert X_t \rvert^2 < \infty$ với mọi $T$, và phương trình có tính duy nhất theo quỹ đạo.
:::

::: proof
Cố định $T$, và đặt $L = 2 K^2 (T + 4)$.

*Bước 1: ước lượng co.* Với các quá trình $Y$ và $Y'$ như trên và $t \le T$,
$$ \mathbb{E} \sup_{u \le t} \lvert \Phi(Y)_u - \Phi(Y')_u \rvert^2 \le L \int_0^t \mathbb{E} \lvert Y_s - Y'_s \rvert^2 \, ds . $$ {#eq:ssde-contraction}
Hiệu này là $D_u + M_u$ với $D_u = \int_0^u (b(s, Y_s) - b(s, Y'_s)) \, ds$ và $M_u = \int_0^u (\sigma(s, Y_s) - \sigma(s, Y'_s)) \, dB_s$, và $\lvert D + M \rvert^2 \le 2 \lvert D \rvert^2 + 2 \lvert M \rvert^2$. Theo bất đẳng thức Cauchy-Schwarz và @eq:ssde-lipschitz, $\lvert D_u \rvert^2 \le u \int_0^u \lvert b(s, Y_s) - b(s, Y'_s) \rvert^2 \, ds \le T K^2 \int_0^t \lvert Y_s - Y'_s \rvert^2 \, ds$ với $u \le t$. Đặt $\Delta_s = \sigma(s, Y_s) - \sigma(s, Y'_s)$. Khi đó @prop:itoi-stopping (2) cho $\langle M^i \rangle_t = \sum_j \int_0^t \Delta_{ij}(s)^2 \, ds$, và $\mathbb{E} \int_0^t \lvert \Delta_s \rvert^2 \, ds \le K^2 \int_0^t \mathbb{E} \lvert Y_s - Y'_s \rvert^2 \, ds < \infty$. Vậy mỗi $M^i$ là một martingale bình phương khả tích trên $[0, t]$ theo @cor:itoi-isometry, và bất đẳng thức Doob @eq:ctm-doob-lp với $p = 2$ cho
$$ \mathbb{E} \sup_{u \le t} \lvert M_u \rvert^2 \le \sum_i \mathbb{E} \sup_{u \le t} (M^i_u)^2 \le 4 \sum_i \mathbb{E} (M^i_t)^2 = 4 \, \mathbb{E} \int_0^t \lvert \Delta_s \rvert^2 \, ds \le 4 K^2 \int_0^t \mathbb{E} \lvert Y_s - Y'_s \rvert^2 \, ds . $$
Cộng hai phần lại, ta được @eq:ssde-contraction với $2(T K^2 + 4 K^2) = L$. Cũng các bước đó, với cận tăng trưởng trong @eq:ssde-lipschitz, cho thấy $\mathbb{E} \sup_{t \le T} \lvert \Phi(Y)_t \rvert^2 < \infty$, nên $\Phi(Y)$ lại là một quá trình cùng loại.

*Bước 2: sự tồn tại.* Đặt $X^0_t = \xi$ và $X^{n + 1} = \Phi(X^n)$, và đặt $D_n(t) = \mathbb{E} \sup_{u \le t} \lvert X^{n + 1}_u - X^n_u \rvert^2$. Theo @eq:ssde-contraction, $D_n(t) \le L \int_0^t D_{n - 1}(s) \, ds$, và bằng quy nạp $D_n(t) \le D_0(T) (L t)^n / n!$. Theo bất đẳng thức Chebyshev,
$$ \sum_n \mathbb{P} \Big( \sup_{t \le T} \lvert X^{n + 1}_t - X^n_t \rvert > 2^{-n} \Big) \le D_0(T) \sum_n \frac{(4 L T)^n}{n!} < \infty , $$
nên theo bổ đề Borel-Cantelli, chuỗi $\sum_n (X^{n + 1} - X^n)$ hội tụ đều trên $[0, T]$, hầu chắc chắn. Giới hạn $X$ của nó liên tục và thích nghi, vì bộ lọc đầy đủ. Các chuẩn $D_n(T)^{1/2}$ có tổng hữu hạn, nên $\mathbb{E} \sup_{t \le T} \lvert X^n_t - X_t \rvert^2 \to 0$ và $\mathbb{E} \sup_{t \le T} \lvert X_t \rvert^2 < \infty$. Theo @eq:ssde-contraction, $X^{n + 1} = \Phi(X^n) \to \Phi(X)$ theo cùng nghĩa đó, nên $\Phi(X) = X$ trên $[0, T]$. Các phần tử lặp không phụ thuộc vào $T$, nên $X$ giải @eq:ssde-integral với mọi $t$.

*Bước 3: tính duy nhất.* Cho $X$ và $X'$ là hai nghiệm mạnh xuất phát từ $\xi$, không có giả thiết nào về các mômen của chúng. Đặt $\tau_N = \inf \{ t : \lvert X_t \rvert \ge N \text{ hoặc } \lvert X'_t \rvert \ge N \}$, nên $\tau_N = 0$ trên $\{ \lvert \xi \rvert \ge N \}$, và đặt $g(t) = \mathbb{E} \sup_{u \le t} \lvert X_{u \wedge \tau_N} - X'_{u \wedge \tau_N} \rvert^2$, một hàm bị chặn bởi $4 N^2$. Theo @prop:itoi-stopping (3), hiệu được dừng là $\int_0^{u} \mathbf{1}_{s \le \tau_N} (b(s, X_s) - b(s, X'_s)) \, ds + \int_0^u \mathbf{1}_{s \le \tau_N} (\sigma(s, X_s) - \sigma(s, X'_s)) \, dB_s$, và các hàm dưới dấu tích phân bị chặn bởi $K \lvert X_{s \wedge \tau_N} - X'_{s \wedge \tau_N} \rvert$. Lập luận của Bước 1 cho $g(t) \le L \int_0^t g(s) \, ds$, và @lem:ssde-gronwall với $a = 0$ cho $g = 0$. Vậy $X = X'$ trên $[0, \tau_N \wedge T]$. Vì các quỹ đạo liên tục, $\tau_N \to \infty$, và $X$ và $X'$ không phân biệt được.
:::

Mỗi phần tử lặp được dựng từ $\xi$ và $B$, nên nghiệm thích nghi với bộ lọc đầy đủ hóa của chúng. Thuật toán dưới đây chạy phép lặp trên một lưới với các tổng trái, khi $d = m = 1$.

::: algorithm alg:ssde-picard (Các phần tử lặp Picard trên một lưới)
Mảng `iter[i]` chứa phần tử lặp thứ $i$ tại các điểm lưới $k h$.

```go file=examples/P6/sde/sde.go region=picard
for i := 1; i <= n; i++ {
    prev, next := iter[i-1], make([]float64, len(dB)+1)
    next[0] = x0
    for k, w := range dB {
        next[k+1] = next[k] + b(prev[k])*h + sigma(prev[k])*w
    }
    iter[i] = next
}
```
:::

Phần tử lặp thứ $n$ trùng với lược đồ của Mục 5.9 tại $n + 1$ điểm lưới đầu tiên, vì giá trị của nó tại điểm $k$ chỉ dùng phần tử lặp trước đó tại các điểm trước $k$. Với $dX = X \, dB$ xuất phát từ $1$ trên $[0, 1]$ với $2000$ bước, khoảng cách lớn nhất giữa phần tử lặp và lược đồ là $1.92$ khi $n = 0$, $0.0568$ khi $n = 4$, $7.7 \times 10^{-4}$ khi $n = 8$ và $5.0 \times 10^{-6}$ khi $n = 12$ (@fig:ssde-picard).

::: figure fig:ssde-picard {fig=p6-ssde-picard width=0.95}
Phép lặp Picard cho $dX = X \, dB$ xuất phát từ $1$ trên một quỹ đạo với $2000$ bước trên $[0, 1]$. (a) Các phần tử lặp $X^0, \dots, X^4$ (nét mảnh) và giới hạn (nét đậm). (b) Lôgarit thập phân của khoảng cách lớn nhất giữa $X^n$ và giới hạn, với $n = 0, \dots, 12$. Các điểm cong xuống, giống như $(L T)^n / n!$.
:::

Cũng lập luận đó cho thấy nghiệm phụ thuộc liên tục vào giá trị ban đầu. Viết $X^x$ cho nghiệm xuất phát từ $x \in \mathbb{R}^d$.

::: proposition prop:ssde-dependence (Sự phụ thuộc vào giá trị ban đầu)
Dưới điều kiện @eq:ssde-lipschitz, cho $X$ và $Y$ là các nghiệm xuất phát từ $\xi$ và $\eta$ trong $L^2$. Khi đó với mọi $T$
$$ \mathbb{E} \sup_{t \le T} \lvert X_t - Y_t \rvert^2 \le 3 \, e^{3 K^2 (T + 4) T} \, \mathbb{E} \lvert \xi - \eta \rvert^2 . $$ {#eq:ssde-dependence}
Nói riêng, $\mathbb{E} \sup_{t \le T} \lvert X^x_t - X^y_t \rvert^2 \le C \lvert x - y \rvert^2$ với $C = 3 e^{3 K^2 (T + 4) T}$.
:::

::: proof
Bây giờ $X - Y = (\xi - \eta) + D + M$, với $D$ và $M$ như trong Bước 1 nhưng thay $Y$ và $Y'$ bằng $X$ và $Y$, và $\lvert \xi - \eta + D + M \rvert^2 \le 3 (\lvert \xi - \eta \rvert^2 + \lvert D \rvert^2 + \lvert M \rvert^2)$. Với $g(t) = \mathbb{E} \sup_{u \le t} \lvert X_u - Y_u \rvert^2$, các cận của Bước 1 cho
$$ g(t) \le 3 \, \mathbb{E} \lvert \xi - \eta \rvert^2 + 3 K^2 (T + 4) \int_0^t g(s) \, ds . $$
Hàm $g$ bị chặn theo @thm:ssde-existence, và @lem:ssde-gronwall cho khẳng định.
:::

::: check chk:ssde-lipschitz
1. $b(x) = \sin x$ cùng với $\sigma(x) = \sqrt{1 + x^2}$ có thỏa mãn @eq:ssde-lipschitz không? Tìm một hằng số $K$.
2. Bước 3 của chứng minh dùng tính liên tục của các nghiệm ở chỗ nào?
:::

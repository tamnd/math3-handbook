---
title: "Tính toán bằng phương pháp tách bước"
source: content/N12-spectral-theory/05-stone-theorem/08-ston-computing.md
source_hash: "c15046be"
translator: agent
reviewed_by: ""
---

Phương trình Schrödinger $i u_t = -u_{xx} + V u$ trên đường thẳng có nghiệm $u(t) = e^{-itH} u(0)$ với $H = A + V$, trong đó $A = -\frac{d^2}{dx^2}$ là nhân tử $4\pi^2 \xi^2$ và $V$ là một thế thực bị chặn. Theo phần 3 của @prop:sadj-sum-product, $(A + V)^* = A^* + V = A + V$, nên $H$ tự liên hợp trên $D(A)$, và theo @thm:ston-trotter $e^{-itH} = \lim_n (e^{-itA/n} e^{-itV/n})^n$ theo nghĩa mạnh, và mỗi thừa số là một nhân tử, của $u$ hoặc của biến đổi của nó. Trên hộp tuần hoàn $[-\frac L2, \frac L2)$ với $N$ điểm, phép biến đổi là phép biến đổi rời rạc, như trong @alg:spub-fft-calculus.

::: algorithm alg:ston-split-step (Tách bước cho phương trình Schrödinger)
1. đầu vào: các mẫu $u_j = u(x_j)$ và $V_j = V(x_j)$ tại $x_j = -\frac L2 + j \frac LN$, thời điểm $t$, số bước $n$, và lựa chọn Lie hoặc Strang
2. đặt $\tau = t/n$, $p_j = e^{-i\tau V_j}$ với Lie và $p_j = e^{-i\tau V_j/2}$ với Strang, và $q_k = e^{-4\pi^2 i \tau \xi_k^2}$ với $\xi_k$ như trong @alg:spub-fft-calculus
3. lặp lại $n$ lần: nhân $u_j$ với $p_j$; biến đổi; nhân hệ số thứ $k$ với $q_k$; biến đổi ngược và chia cho $N$; với Strang, nhân $u_j$ với $p_j$ một lần nữa
4. trả về $u_j$
:::

Vòng lặp của bước 3, từ `examples/N12/stone/stone.go`:

```go file=examples/N12/stone/stone.go region=step
for j := range c {
    c[j] *= pot[j] // e^{-i h V}, with h = tau (Lie) or tau/2 (Strang)
}
_ = FFT(c, false)
for k := range c {
    c[k] *= kin[k] * scale // the multiplier e^{-i tau 4 pi^2 xi^2}
}
_ = FFT(c, true)
if s == Strang {
    for j := range c {
        c[j] *= pot[j] // the second half of the potential step
    }
}
```

Mỗi bước là unita trên lưới, vì phép biến đổi rời rạc chia cho $\sqrt N$ là unita và các nhân tử có môđun $1$. Vậy chuẩn rời rạc được giữ nguyên, chỉ sai khác sai số làm tròn, và phương pháp không thể bùng nổ. Với $P = e^{-i\tau V/2}$ và bước Strang $S = P e^{-i\tau A} P$, bước Lie là $e^{-i\tau A} P^2 = P^{-1} S P$, nên
$$ (e^{-i\tau A} e^{-i\tau V})^n = P^{-1} S^n P . $$ {#eq:ston-lie-strang}
Vậy sai số bậc nhất của bước Lie đến từ hai đầu, và nó là $\frac{i\tau}{2} [V, e^{-itH}]$ tới bậc nhất. Khi $V$ giao hoán với toán tử đúng $e^{-itH}$, bước Lie cũng có bậc $2$; @exr:ston-harmonic-split gặp trường hợp này.

## Các phép thử

Với $V = 0$, các sai số duy nhất là các sai số của hộp. Với $u = e^{-\pi x^2}$, $L = 160$ và $N = 2048$, nghiệm của @eq:ston-free-gaussian tại $t = 1$ và biến đổi của nó nhỏ hơn $e^{-100}$ ở các mép, và sai số nhỏ hơn $10^{-9}$.

Đối với các bậc, phép thử lấy bó sóng $e^{-x^2 + 2ix}$ trong thế $5 e^{-(x - 1)^2}$ trên một hộp có độ dài $40$ với $512$ điểm, và so sánh với bước Strang dùng $25600$ bước tại $t = 1$. Tăng gấp đôi số bước chia sai số Strang cho $4.001$ (từ $100$ bước) và sai số Lie cho $1.999$ (từ $400$ bước). @fig:ston-split-step cho thấy một bó sóng va vào một rào thế.

::: figure fig:ston-split-step {fig=n12-ston-split-step width=0.95}
(a) $|u(t, x)|^2$ với bó sóng $e^{-(x + 10)^2/4 + 2ix}$ và rào thế $V = 4 e^{-x^2}$ (một phần tư của nó vẽ bằng nét đứt) tại $t = 0$, $1.5$, $2.5$, $3.5$ và $5$. (b) Bình phương của chuẩn, so với $t = 0$, và các phần của nó trên $x < 0$ và $x > 0$.
:::

## Các trung bình theo thời gian

Với một độ đo điểm thuần túy $\mu = \sum_j w_j \delta_{\lambda_j}$, trung bình theo thời gian của định lý Wiener có một dạng đóng. Khai triển bình phương, như trong chứng minh của @thm:ston-wiener, và lấy phần thực,
$$ \frac1T \int_0^T | \sum_j w_j e^{-it\lambda_j} |^2 dt = \sum_{j, k} w_j w_k \operatorname{sinc}( T (\lambda_j - \lambda_k) ) , \qquad \operatorname{sinc} y = \frac{\sin y}{y} , $$ {#eq:ston-time-mean}
với $\operatorname{sinc} 0 = 1$. Khi $T \to \infty$ chỉ các cặp với $\lambda_j = \lambda_k$ còn lại, và đó là @eq:ston-wiener. Các số hạng khác tắt dần như $1/T$, nên với $|\lambda_j - \lambda_k| = \delta$ trung bình chỉ ổn định khi $T \gg 1/\delta$.

::: algorithm alg:ston-time-mean (Trung bình theo thời gian của một độ đo điểm thuần túy)
1. đầu vào: các trọng số $w_j \ge 0$, các điểm $\lambda_j$, và $T > 0$
2. cộng $w_j w_k \operatorname{sinc}(T(\lambda_j - \lambda_k))$ trên mọi cặp $j, k$
3. trả về tổng
:::

```go file=examples/N12/stone/stone.go region=mean
sum := 0.0
for j := range w {
    for k := range w {
        y := T * (lambda[j] - lambda[k])
        sinc := 1.0
        if y != 0 {
            sinc = math.Sin(y) / y
        }
        sum += w[j] * w[k] * sinc
    }
}
```

Với vectơ dao động tử của @ex:ston-oscillator-returns, công thức cho $\frac12 + \frac{\sin 4\pi T}{8\pi T}$, là trung bình của $\cos^2(2\pi t)$, và phép thử kiểm tra điều này tới $10^{-14}$.

::: check chk:ston-computing
1. Chứng minh rằng phép biến đổi rời rạc chia cho $\sqrt N$ là unita trên $\mathbb{C}^N$, và suy ra rằng mỗi bước tách giữ nguyên chuẩn rời rạc.
2. Dùng @eq:ston-time-mean để tìm trung bình theo thời gian trên $[0, T]$ với $w = (\frac12, \frac12)$ và $\lambda = (0, \delta)$, và chứng minh rằng nó cách giới hạn của nó không quá $0.01$ với mọi $T \ge 50/\delta$.
:::

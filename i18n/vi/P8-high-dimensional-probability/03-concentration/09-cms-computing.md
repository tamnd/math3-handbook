---
title: "Tính toán"
source: content/P8-high-dimensional-probability/03-concentration/09-cms-computing.md
source_hash: "d087943f"
translator: agent
reviewed_by: ""
---

Chỏm cầu $\langle \xi, u \rangle \ge \frac3{10}$ của mặt cầu trong $\mathbb{R}^{1000}$ lớn đến mức nào? Nếu ta tính đới cầu $\lvert \xi_1 \rvert \le \frac3{10}$ và lấy một nửa phần còn lại thì một số dấu phẩy động chỉ cho một sai số làm tròn, $1.7 \cdot 10^{-16}$. Phương pháp sau đây không bao giờ dùng phép trừ.

::: algorithm alg:cms-cap (Độ đo của một đới cầu và của một chỏm cầu)
Đầu vào: số chiều $n \ge 2$ và số $0 < \varepsilon \le 1$.

1. Nếu $n$ chẵn, đặt $b = \frac2\pi \arcsin\varepsilon$, $d = \frac1\pi \varepsilon \sqrt{1 - \varepsilon^2}$ và $m = 4$. Nếu $n$ lẻ, đặt $b = \varepsilon$, $d = \frac14 \varepsilon (1 - \varepsilon^2)$ và $m = 5$.
2. Chừng nào $m \le n$, cộng $2d$ vào $b$, nhân $d$ với $(1 - \varepsilon^2) \frac{m-2}{m-1}$, và cộng $2$ vào $m$.
3. Với đới cầu, trả về $b$.
4. Với chỏm cầu, đặt $s = 0$. Chừng nào $d > 10^{-17} \varepsilon^2 s$, cộng $d$ vào $s$, nhân $d$ với $(1 - \varepsilon^2) \frac{m-2}{m-1}$, và cộng $2$ vào $m$. Trả về $s$.
:::

```go file=examples/P8/concentration/concentration.go region=cap
// Cap returns the measure of the cap x_1 >= eps of the unit sphere of R^n, for
// n >= 2 and 0 < eps <= 1. It returns 0 if the first term is below 1e-300.
func Cap(n int, eps float64) float64 {
    _, d := start(n, eps)
    m := n%2 + 4
    for ; m <= n; m += 2 {
        d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
    }
    s := 0.0
    for d > 1e-300 && d > 1e-17*eps*eps*s { // the rest is at most d/eps^2
        s += d
        d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
        m += 2
    }
    return s
}

// start returns the values b and d of step 1 of the algorithm.
func start(n int, eps float64) (band, d float64) {
    if n%2 == 0 {
        return 2 / math.Pi * math.Asin(eps), eps * math.Sqrt(1-eps*eps) / math.Pi
    }
    return eps, eps * (1 - eps*eps) / 4
}
```

*Vì sao thuật toán đúng.* Gọi $s_n$ là độ đo của chỏm cầu trong $\mathbb{R}^n$, và đặt $J_k(\varphi) = \int_0^\varphi \sin^k t \, dt$. Theo @eq:rvd-one-coordinate, mật độ của $\theta_1$ là một bội của $(1 - x^2)^{(n-3)/2}$. Phép đổi biến $x = \cos t$ cho $s_n = J_{n-2}(\varphi)/J_{n-2}(\pi)$ với $\varphi = \arccos\varepsilon$. Tích phân từng phần, ta được
$$ J_k(\varphi) = \frac{k-1}k J_{k-2}(\varphi) - \frac1k \cos\varphi \, \sin^{k-1}\varphi , \qquad J_k(\pi) = \frac{k-1}k J_{k-2}(\pi) \qquad (k \ge 2) . $$
Chia công thức thứ nhất cho công thức thứ hai và đặt $k = m - 2$:
$$ s_{m-2} - s_m = d_m , \qquad d_m = \frac{\varepsilon (1 - \varepsilon^2)^{(m-3)/2}}{(m-2) \, J_{m-2}(\pi)} \qquad (m \ge 4) . $$ {#eq:cms-cap-step}
Thương $d_{m+2}/d_m$ là $(1 - \varepsilon^2) \frac{m-2}{m-1}$, và $J_2(\pi) = \frac\pi2$ cùng $J_3(\pi) = \frac43$ cho các giá trị đầu $d_4$ và $d_5$. Đới cầu có độ đo $1 - 2s_n$, nên độ đo này tăng thêm $2d_m$ ở mỗi bước. Với chỏm cầu, ta dùng $s_m \to 0$ (@prop:cms-cap) và cộng các đẳng thức @eq:cms-cap-step:
$$ s_n = d_{n+2} + d_{n+4} + d_{n+6} + \cdots . $$ {#eq:cms-cap-series}
Mọi số hạng đều dương. Các thương nhỏ hơn $1 - \varepsilon^2$, nên tổng các số hạng kể từ $d$ trở đi không vượt quá $d/\varepsilon^2$. Điều này giải thích quy tắc kết thúc vòng lặp. Mã nguồn cũng dừng khi $d \le 10^{-300}$. Hàm `Band` trong cùng tệp thực hiện các bước 1 đến 3 cho đới cầu.

Với $n = 1000$ và $\varepsilon = \frac3{10}$, chuỗi cần $412$ số hạng và cho $1.45 \cdot 10^{-22}$. Cận $e^{-n\varepsilon^2/2}$ là $2.9 \cdot 10^{-20}$. Phần kiểm thử của gói so sánh các kết quả với một tích phân số với mọi $n \le 50$.

## Bốn hàm của một vectơ ngẫu nhiên

Hàm `Spread` lấy mẫu các vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$ và tính bốn hàm của mỗi vectơ: độ dài $\lvert x \rvert$, tọa độ lớn nhất, tổng chuẩn hóa $\lVert x \rVert_1/\sqrt n$, và khoảng cách đến hình lập phương $[-1, 1]^n$. Cả bốn hàm đều là $1$-Lipschitz. Bảng sau cho trung bình và độ lệch chuẩn tính trên $2000$ vectơ trong mỗi số chiều.

| $n$ | $\lvert g \rvert$ | $\max_i g_i$ | $\lVert g \rVert_1/\sqrt n$ | khoảng cách đến $[-1, 1]^n$ |
| --- | --- | --- | --- | --- |
| $10$ | $3.09$, $0.708$ | $1.54$, $0.599$ | $2.52$, $0.611$ | $1.07$, $0.618$ |
| $100$ | $9.97$, $0.713$ | $2.51$, $0.441$ | $7.97$, $0.612$ | $3.83$, $0.642$ |
| $1000$ | $31.61$, $0.707$ | $3.23$, $0.353$ | $25.22$, $0.613$ | $12.26$, $0.632$ |
| $10000$ | $100.01$, $0.717$ | $3.86$, $0.300$ | $79.80$, $0.605$ | $38.82$, $0.655$ |

Ba trong số các trung bình tăng như $\sqrt n$, và mọi độ lệch chuẩn đều nhỏ hơn $0.72$. @exr:cms-second-moment chứng minh cận $1.12$ cho mọi hàm $1$-Lipschitz. @fig:cms-lipschitz cho thấy các giá trị với $n = 1000$.

::: figure fig:cms-lipschitz {fig=p8-cms-lipschitz width=0.95}
Các giá trị của bốn hàm $1$-Lipschitz trên cùng một mẫu gồm $20000$ vectơ Gauss chuẩn tắc trong $\mathbb{R}^{1000}$. Từ trái sang phải: $\max_i x_i$, khoảng cách đến hình lập phương $[-1, 1]^n$, $\lVert x \rVert_1/\sqrt n$ và $\lvert x \rvert$. Các giá trị của mỗi hàm nằm trong một khoảng ngắn.
:::

::: check chk:cms-computing
1. Chạy @alg:cms-cap bằng tay cho đới cầu với $n = 5$. Bạn thu được đa thức nào theo $\varepsilon$?
2. Vì sao vòng lặp cho chỏm cầu cần nhiều bước khi $\varepsilon$ nhỏ, và bạn sẽ làm gì với $\varepsilon = 10^{-3}$ và $n = 10$?
3. Vì sao khoảng cách đến hình lập phương $[-1, 1]^n$ là một hàm $1$-Lipschitz?
:::

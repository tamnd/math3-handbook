---
title: "Lược đồ nhảy cóc"
source: content/N9-partial-differential-equations/06-wave-equation/09-pwv-leapfrog.md
source_hash: "3e4ce5b9"
translator: agent
reviewed_by: ""
---

## Lược đồ

Ta tính nghiệm của $u_{tt} = c^2 u_{xx}$ trên một lưới. Trong chương này chữ $h$ đã dùng cho vận tốc ban đầu, nên ta gọi $\delta > 0$ là bước theo không gian và $\tau > 0$ là bước theo thời gian. Gọi $U_j^k$ là giá trị tính được tại $x = j\delta$, $t = k\tau$. Thay cả hai đạo hàm cấp hai bằng các sai phân cấp hai:
$$ \frac{U_j^{k+1} - 2U_j^k + U_j^{k-1}}{\tau^2} = c^2 \, \frac{U_{j+1}^k - 2U_j^k + U_{j-1}^k}{\delta^2} . $$
Với [[courant-number|số Courant]] $\lambda = \frac{c\tau}{\delta}$, đây là *lược đồ nhảy cóc*
$$ U_j^{k+1} = 2U_j^k - U_j^{k-1} + \lambda^2 \big( U_{j+1}^k - 2U_j^k + U_{j-1}^k \big) . $$ {#eq:pwv-leapfrog}
Lược đồ cần hai hàng để bắt đầu. Hàng thứ nhất là $U_j^0 = g(j\delta)$. Với hàng thứ hai, công thức Taylor cùng với $u_{tt} = c^2 u_{xx}$ tại $t = 0$ cho
$$ U_j^1 = g(j\delta) + \tau h(j\delta) + \frac{\lambda^2}{2} \Big( g\big( (j+1)\delta \big) - 2g(j\delta) + g\big( (j-1)\delta \big) \Big) . $$ {#eq:pwv-leapfrog-start}
Với $\lambda = 1$, hàng này đúng chính xác nếu $h = 0$, và trong trường hợp khác có sai số cấp $\delta^3$ khi $h \in C^2$.

::: algorithm alg:pwv-leapfrog (Lược đồ nhảy cóc)
Đầu vào: các hàng $U^0$ và $U^1$ với các chỉ số $0, \dots, N$ và cùng các giá trị ở hai đầu, số $\lambda$ và một số $K \ge 1$. Đầu ra: hàng $U^K$.

1. Với $k = 1, \dots, K - 1$, tính $U_j^{k+1}$ từ @eq:pwv-leapfrog với $0 < j < N$, và giữ lại hai giá trị ở hai đầu.
2. Trả về $U^K$.
:::

```go file=examples/N9/wave/wave.go region=leapfrog
// Leapfrog returns the row number steps >= 1 of the leapfrog scheme with
// the Courant number lambda, from the rows 0 and 1. These rows must have
// the same end values, which are kept.
func Leapfrog(u0, u1 []float64, lambda float64, steps int) []float64 {
    old := append([]float64(nil), u0...)
    now := append([]float64(nil), u1...)
    for ; steps > 1; steps-- {
        for j := 1; j < len(now)-1; j++ {
            old[j] = 2*now[j] - old[j]
        }
        for j := 1; j < len(now)-1; j++ {
            old[j] += lambda * lambda * (now[j+1] - 2*now[j] + now[j-1])
        }
        old, now = now, old
    }
    return now
}
```

## Chính xác khi bằng một, không ổn định khi lớn hơn một

Với một hàng $V = (V_j)_{j \in \mathbb{Z}}$, đặt $\lVert V \rVert = \big( \sum_j |V_j|^2 \big)^{1/2}$. Ta xét các hàng có chuẩn hữu hạn. Lược đồ với số Courant $\lambda$ được gọi là *ổn định* nếu có một hằng số $C$ với
$$ \lVert U^k \rVert \le Ck \big( \lVert U^0 \rVert + \lVert U^1 \rVert \big) \qquad \text{với mọi } k \ge 1 \text{ và mọi hàng } U^0, U^1 . $$ {#eq:pwv-stable}
Phải cho phép một thừa số $k$. Lược đồ có nghiệm $U_j^k = k$, giống như $u = t$, và các sóng dài có chuẩn hữu hạn đến gần nghiệm này.

::: proposition prop:pwv-leapfrog (Lược đồ nhảy cóc trên một đường thẳng) {lean="none: thư viện này chỉ có một nghiệm tăng của lược đồ, chưa có cận cho tính ổn định"}
Cho $\lambda > 0$. Đặt $q = 1$ nếu $\lambda \le 1$, và $q = \big( \lambda + \sqrt{\lambda^2 - 1} \, \big)^2$ nếu $\lambda > 1$.

1. Cho $\lambda = 1$, cho $g$ và $h$ liên tục, và cho $u$ xác định bởi công thức d'Alembert. Nếu $U_j^0 = g(j\delta)$ và $U_j^1 = u(j\delta, \tau)$ với mọi $j$ thì $U_j^k = u(j\delta, k\tau)$ với mọi $j \in \mathbb{Z}$ và $k \ge 0$.
2. Với mọi $k \ge 1$ và mọi hàng, $\lVert U^k \rVert \le kq^{k-1} \big( \lVert U^0 \rVert + \lVert U^1 \rVert \big)$. Vậy lược đồ ổn định khi $\lambda \le 1$.
3. Cho $\lambda > 1$. Lược đồ có nghiệm $U_j^k = (-1)^{j+k} q^k$. Với mỗi $q' < q$, có các hàng $U^0 \ne 0$ và $U^1$ có chuẩn hữu hạn với $\lVert U^k \rVert \ge (q')^k \lVert U^0 \rVert$ với mọi $k$. Vậy lược đồ không ổn định, và $q$ là tốc độ tăng của nó.
:::

::: proof
*Phần 1.* Với $\lambda = 1$, lược đồ nói rằng $U_j^{k+1} + U_j^{k-1} = U_{j+1}^k + U_{j-1}^k$. Bốn điểm lưới là các đỉnh của một hình bình hành với $\alpha = \beta = \tau$, vì $\delta = c\tau$. Hàm $u$ là một tổng $F(x + ct) + G(x - ct)$ và thỏa mãn quy tắc hình bình hành @eq:pwv-parallelogram. Vậy $u(j\delta, k\tau)$ tuân theo lược đồ và có cùng hai hàng đầu. Khẳng định suy ra bằng quy nạp theo $k$.

*Phần 2.* Với một hàng $V$, đặt $\hat V(\theta) = \sum_j V_j e^{-ij\theta}$, một hàm trong $L^2(-\pi, \pi)$. Theo đẳng thức Parseval (@thm:ltwo-parseval-fejer), $\lVert V \rVert^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |\hat V|^2 \, d\theta$. Dịch hàng đi một vị trí tức là nhân $\hat V$ với $e^{\pm i\theta}$, và $e^{i\theta} - 2 + e^{-i\theta} = -4 \sin^2 \frac\theta2$. Vậy lược đồ trở thành
$$ \hat U^{k+1} = 2p \, \hat U^k - \hat U^{k-1} , \qquad p(\theta) = 1 - 2\lambda^2 \sin^2 \tfrac\theta2 . $$
Cho $z_1, z_2$ là các nghiệm của $z^2 - 2pz + 1 = 0$, và đặt $S_k = \sum_{m=0}^{k-1} z_1^m z_2^{k-1-m}$ với $S_0 = 0$. Khi đó $S_1 = 1$ và $S_{k+1} = 2pS_k - S_{k-1}$, vì $z_1 + z_2 = 2p$ và $z_1 z_2 = 1$. Bằng quy nạp
$$ \hat U^k = S_k \hat U^1 - S_{k-1} \hat U^0 \qquad (k \ge 1) . $$ {#eq:pwv-leapfrog-solution}
Các nghiệm lớn đến đâu? Nếu $|p| \le 1$, chúng là $p \pm i\sqrt{1 - p^2}$, có giá trị tuyệt đối bằng $1$. Nếu $|p| > 1$ thì $p < -1$. Giá trị tuyệt đối lớn hơn là $|p| + \sqrt{p^2 - 1}$. Giá trị này tăng theo $|p|$, nên nó lớn nhất tại $\theta = \pi$, nơi $|p| = 2\lambda^2 - 1$ và
$$ 2\lambda^2 - 1 + \sqrt{(2\lambda^2 - 1)^2 - 1} = 2\lambda^2 - 1 + 2\lambda \sqrt{\lambda^2 - 1} = \big( \lambda + \sqrt{\lambda^2 - 1} \, \big)^2 . $$
Khi $\lambda \le 1$ ta có $-1 \le p \le 1$ với mọi $\theta$. Vậy trong mọi trường hợp $|z_1|, |z_2| \le q$. Do đó $|S_k| \le kq^{k-1}$ và $|S_{k-1}| \le kq^{k-1}$, và phần 2 suy ra từ @eq:pwv-leapfrog-solution và đẳng thức Parseval.

*Phần 3.* Tại $\theta = \pi$, nghiệm có giá trị tuyệt đối $q$ là số âm. Vậy $U_j^k = (-1)^j (-q)^k$ là nghiệm của lược đồ, điều mà ta cũng có thể kiểm tra trực tiếp. Chuẩn của nó không hữu hạn. Với khẳng định thứ hai, cho $1 < q' < q$, và gọi $z(\theta)$ là nghiệm có giá trị tuyệt đối lớn hơn. Hàm này liên tục gần $\theta = \pi$. Vậy có một số $\varepsilon > 0$ với $|z(\theta)| \ge q'$ khi $\pi - \varepsilon \le |\theta| \le \pi$. Đặt $\hat U^0 = 1$ tại các $\theta$ này và bằng $0$ ở những chỗ khác, và $\hat U^1 = z\hat U^0$. Các hệ số Fourier của các hàm này là những hàng có chuẩn hữu hạn. Theo hệ thức truy hồi, $\hat U^k = z^k \hat U^0$, và đẳng thức Parseval cho khẳng định.
:::

::: example ex:pwv-courant (Một số Courant lớn hơn năm phần trăm)
Với $\lambda = 1.05$ ta có $\lambda^2 - 1 = 0.1025$ và $q = (1.05 + 0.32016)^2 = 1.8773$. Các sai số làm tròn cỡ $10^{-16}$ chứa mẫu hình $(-1)^j$. Sau $59$ bước, thừa số $q^k$ lớn hơn $10^{16}$. Trong @fig:pwv-leapfrog, dữ kiện có một thành phần mạnh hơn thuộc loại này, và mẫu hình hiện ra sau $18$ bước.
:::

::: figure fig:pwv-leapfrog {fig=n9-pwv-leapfrog width=0.95}
Các hàng của lược đồ nhảy cóc sau $18$ bước với $c = 1$, $\delta = 0.1$, $g(x) = \max(0, 1 - x^2)^3$, $h = 0$ và hàng khởi đầu @eq:pwv-leapfrog-start. (a) Với $\lambda = 1$, các chấm nằm trên nghiệm chính xác. (b) Với $\lambda = 1.05$, các giá trị chạy từ $-3.0$ đến $3.0$, trên một thang khác. Các đường cong mảnh là nghiệm chính xác tại các thời điểm $1.8$ và $1.89$.
:::

Có một lý do không cần tính toán. Giá trị $U_j^k$ dùng dữ kiện tại các điểm lưới với $|x - j\delta| \le k\delta = \frac{ct}{\lambda}$, trong đó $t = k\tau$. Miền phụ thuộc của giá trị chính xác có bán kính $ct$. Khi $\lambda > 1$, lược đồ không nhìn thấy toàn bộ miền đó. Một thay đổi của dữ kiện mà lược đồ không nhìn thấy sẽ làm thay đổi nghiệm nhưng không làm thay đổi giá trị tính được. Vậy các giá trị tính được không thể hội tụ tới nghiệm với mọi dữ kiện khi $\delta \to 0$. Courant, Friedrichs và Lewy tìm ra lập luận này năm 1928 [@courant1928].

Khi $\lambda \le 1$ và nghiệm trơn, sai số có cấp $\delta^2$. Sai số của hai sai phân cấp hai là $\frac{\tau^2}{12} u_{tttt}$ và $\frac{c^2\delta^2}{12} u_{xxxx}$. Chúng triệt tiêu nhau khi $\lambda = 1$, vì $u_{tttt} = c^4 u_{xxxx}$. @exr:pwv-order đo cả hai sự kiện này. Trên một lưới trong $\mathbb{R}^n$ với cùng bước $\delta$ theo mọi hướng, điều kiện trở thành $\lambda \le \frac{1}{\sqrt n}$.

::: check chk:pwv-leapfrog
1. Cho $\lambda = 1$, $h = 0$, và cho $g$ bằng $1$ tại một điểm lưới và bằng $0$ tại các điểm khác. Hãy tính các hàng $U^1$, $U^2$ và $U^3$.
2. Hãy tính tốc độ tăng $q$ với $\lambda = 2$.
3. Khi $\lambda \le 1$, @eq:pwv-stable nói gì về ảnh hưởng của một sai số có chuẩn $10^{-16}$ trong $U^1$ sau $1000$ bước?
:::

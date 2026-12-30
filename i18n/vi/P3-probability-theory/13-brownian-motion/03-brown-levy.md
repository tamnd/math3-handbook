---
title: Cách dựng của Lévy
source: content/P3-probability-theory/13-brownian-motion/03-brown-levy.md
source_hash: "57b5c7f6"
translator: agent
reviewed_by: ""
---

Bắt đầu với một biến chuẩn $Z$ và đặt $B(0) = 0$ và $B(1) = Z$. Nối hai điểm bằng một đoạn thẳng. Bây giờ đặt một điểm tại $t = \frac12$: trung bình của hai đầu mút cộng một hiệu chỉnh chuẩn. Rồi làm như vậy tại $\frac14$ và $\frac34$, và cứ thế, với các hiệu chỉnh co lại theo thừa số $\sqrt{2}$ ở mỗi mức. @fig:brown-levy chạy sáu mức từ hạt giống numpy $3$.

::: figure fig:brown-levy {fig=p3-brown-levy width=1.0 panels=6 cols=3}
Cách dựng của Lévy từ hạt giống numpy $3$. Khung $n$ vẽ đường gấp khúc của mức $n$ có màu, trên đường gấp khúc của mức $n - 1$ vẽ nét đứt màu xám từ ô $1$ trở đi. Mỗi mức giữ lại các điểm cũ và thêm một điểm tại mỗi trung điểm: trung bình của hai điểm lân cận cộng một hiệu chỉnh chuẩn độc lập có phương sai $2^{-(n+1)}$.
:::

Quy tắc tại trung điểm đến từ một phép tính hiệp phương sai. Nếu $B$ là một chuyển động Brown, thì
$$ \operatorname{Cov}\big(B_{1/2} - \tfrac12 B_1, B_1\big) = \tfrac12 - \tfrac12 = 0 , \qquad \operatorname{Var}\big(B_{1/2} - \tfrac12 B_1\big) = \tfrac12 - \tfrac12 + \tfrac14 = \tfrac14 . $$
Vậy $B_{1/2} = \frac12 B_1 + Y$ với $Y \sim N(0, \frac14)$ độc lập với $B_1$. Lévy đảo ngược điều này: rút $B_1$, rồi $Y$, và cứ thế tại mọi trung điểm [@levy1948].

## Các hàm Schauder

Cho $D_n = \{k 2^{-n} : 0 \le k \le 2^n\}$ là các điểm nhị phân của mức $n$ trong $[0, 1]$.

::: definition def:brown-schauder (Các hàm Schauder)
**Các hàm Schauder** trên $[0, 1]$ là $s_0(t) = t$ và, với $n \ge 1$ và $k$ lẻ với $1 \le k < 2^n$, các hàm lều $s_{n,k}$. Hàm lều $s_{n,k}$ bằng $0$ bên ngoài $\big[(k-1) 2^{-n}, (k+1) 2^{-n}\big]$, tuyến tính trên mỗi nửa của khoảng đó, và có giá trị $2^{-(n+1)/2}$ tại tâm $k 2^{-n}$ của nó.
:::

::: lean def:brown-schauder
:::

@fig:brown-schauder vẽ ba mức đầu tiên. Các hàm lều của mức $n$ có phần trong rời nhau, và mỗi hàm có đỉnh tại một điểm của $D_n \setminus D_{n-1}$.

::: figure fig:brown-schauder {fig=p3-brown-schauder width=1.0 panels=3}
Các hàm Schauder của các mức đầu tiên. (a) $s_0(t) = t$ và hàm lều $s_{1,1}$ có độ cao $2^{-1}$. (b) Các hàm lều $s_{2,1}$ và $s_{2,3}$ có độ cao $2^{-3/2}$. (c) Bốn hàm lều của mức $3$, có độ cao $2^{-2}$.
:::

Cho $Z_0$ và $Z_{n,k}$ là các biến $N(0, 1)$ độc lập, và đặt
$$ F_0(t) = Z_0 \, s_0(t) , \qquad F_n(t) = \sum_{k \text{ lẻ}} Z_{n,k} \, s_{n,k}(t) \quad (n \ge 1) . $$ {#eq:brown-levy-series}
Tổng riêng $P_N = F_0 + \cdots + F_N$ là đường gấp khúc của mức $N$ trong @fig:brown-levy. Thật vậy, $F_n$ triệt tiêu trên $D_{n-1}$ và tuyến tính giữa các điểm của $D_n$. Tại $d = k 2^{-n}$ với $k$ lẻ, nó cộng thêm $2^{-(n+1)/2} Z_{n,k}$ vào trung bình của hai điểm lân cận. Mỗi $P_N$ là một tổng các số hạng Gauss độc lập, nên $\operatorname{Cov}\big(P_N(s), P_N(t)\big) = \sum_e e(s) \, e(t)$, lấy tổng trên các hàm Schauder $e$ đến mức $N$. Chương trình của @fig:brown-schauder kiểm tra rằng tổng này đến mức $14$ sai khác không quá $10^{-3}$ so với $\min(s, t)$ tại hai cặp thời điểm.

::: algorithm alg:brown-levy (Cách dựng của Lévy trên một lưới nhị phân) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/brownian/brownian.go region=levy
// LevyPath runs Lévy's construction on [0, 1] up to the given level. The
// result holds B(k 2^-level) for k = 0, ..., 2^level. Level 0 sets B(0) = 0
// and B(1) = Z. Passing from level n to n + 1 puts at each new midpoint the
// mean of the two neighbours plus an independent N(0, 2^-(n+2)) correction.
func LevyPath(rng *rand.Rand, level int) []float64 {
    m := 1 << level
    b := make([]float64, m+1)
    b[m] = rng.NormFloat64()
    for n, gap := 0, m; n < level; n, gap = n+1, gap/2 {
        sd := math.Sqrt(math.Ldexp(1, -(n + 2)))
        for l := 0; l < m; l += gap {
            mid := l + gap/2
            b[mid] = (b[l]+b[l+gap])/2 + sd*rng.NormFloat64()
        }
    }
    return b
}

```
:::

Thuật toán cần $2^L$ lần rút biến chuẩn và $O(2^L)$ bước cho lưới của mức $L$. Mỗi mức mới làm mịn quỹ đạo mà mức trước đã vẽ, và các giá trị cũ được giữ lại.

## Sự hội tụ của chuỗi

::: proposition prop:brown-gaussian-tail (Cận đuôi Gauss)
Cho $Z \sim N(0, 1)$ và $\varphi(x) = e^{-x^2/2} / \sqrt{2\pi}$. Với $x > 0$,
$$ \mathbb{P}(Z \ge x) \le \frac{\varphi(x)}{x} . $$
:::

::: proof
Với $u \ge x$ ta có $u/x \ge 1$, nên $\mathbb{P}(Z \ge x) = \int_x^\infty \varphi(u) \, du \le \int_x^\infty \frac{u}{x} \varphi(u) \, du = \frac{\varphi(x)}{x}$.
:::

::: lean prop:brown-gaussian-tail
:::

::: theorem thm:brown-levy-construction (Cách dựng của Lévy)
Hầu chắc chắn, chuỗi $\sum_{n \ge 0} F_n(t)$ của @eq:brown-levy-series hội tụ đều trên $[0, 1]$. Tổng $B(t)$ của nó là một chuyển động Brown trên $[0, 1]$: $B$ là một quá trình Gauss có trung bình $0$ và hiệp phương sai $\min(s, t)$ trên $[0, 1]$, và mọi quỹ đạo đều liên tục.
:::

::: proof
Bước 1: các giá trị nhị phân. Ta chứng minh bằng quy nạp theo $n$ rằng các số gia của $P_n$ trên $2^n$ khoảng của mức $n$ độc lập và có phân phối $N(0, 2^{-n})$. Với $n = 0$, số gia duy nhất là $Z_0$. Cho $n \ge 1$, cho $d = k 2^{-n}$ với $k$ lẻ, và cho $d_\pm = d \pm 2^{-n}$. Đặt $X = \frac12\big(P_n(d_+) - P_n(d_-)\big)$, một nửa của một số gia của mức $n - 1$, và $Y = 2^{-(n+1)/2} Z_{n,k}$. Khi đó $X$ và $Y$ độc lập và cả hai đều có phân phối $N(0, 2^{-(n+1)})$. Hai số gia mới là
$$ P_n(d) - P_n(d_-) = X + Y , \qquad P_n(d_+) - P_n(d) = X - Y . $$
Mọi số gia của mức $n$ đều tuyến tính theo các biến chuẩn độc lập của các mức đến $n$, nên chúng tạo thành một vectơ Gauss. Mỗi số gia có phương sai $2 \cdot 2^{-(n+1)} = 2^{-n}$. Hai số gia từ cùng một $d$ có hiệp phương sai $\operatorname{Var} X - \operatorname{Var} Y = 0$, và các số gia từ các $d$ khác nhau dùng các cặp $(X, Y)$ độc lập. Theo @prop:lind-uncorrelated-independent, chúng độc lập. Vì $F_m = 0$ trên $D_n$ với $m > n$, các giá trị trên $D_n$ không bao giờ thay đổi nữa. Vậy theo @prop:brown-increments, giới hạn $B$ trên các điểm nhị phân có các phân phối hữu hạn chiều của một chuyển động Brown.

Bước 2: hội tụ đều. Các hàm lều của mức $n$ có phần trong rời nhau, nên $\sup_t \lvert F_n(t) \rvert = 2^{-(n+1)/2} M_n$ với $M_n = \max_k \lvert Z_{n,k} \rvert$, cực đại của $2^{n-1}$ biến. Theo @prop:brown-gaussian-tail với $x = 2\sqrt{n}$,
$$ \mathbb{P}\big(M_n > 2\sqrt{n}\big) \le 2^{n-1} \cdot 2 \, \frac{\varphi(2\sqrt{n})}{2\sqrt{n}} = \frac{(2 e^{-2})^n}{2\sqrt{2\pi n}} . $$
Vì $2e^{-2} < 1$, các số này có tổng hữu hạn. Theo bổ đề thứ nhất của Borel và Cantelli (P1, @thm:borel-cantelli-first), hầu chắc chắn $M_n \le 2\sqrt{n}$ với mọi $n$ đủ lớn. Khi đó $\sup_t \lvert F_n(t) \rvert \le 2\sqrt{n} \, 2^{-(n+1)/2}$ với $n$ lớn, và các cận này có tổng hữu hạn. Theo tiêu chuẩn M của Weierstrass (N3, @prop:nsp-m-test), chuỗi hội tụ đều, và tổng của các hàm liên tục là liên tục. Trên tập có độ đo không nơi điều này không xảy ra, đặt $B = 0$.

Bước 3: mọi thời điểm. Cho $0 \le t_1 < \cdots < t_m \le 1$, và chọn các điểm nhị phân $t_i^{(j)} \to t_i$ khi $j \to \infty$. Theo bước 1, vectơ $V_j = \big(B(t_i^{(j)})\big)_i$ có hàm đặc trưng $\exp\big(-\frac12 \sum_{i,l} u_i u_l \min(t_i^{(j)}, t_l^{(j)})\big)$. Do tính liên tục của các quỹ đạo, $V_j \to V = \big(B(t_i)\big)_i$ hầu chắc chắn. Vậy $e^{i \langle u, V_j \rangle} \to e^{i \langle u, V \rangle}$, và các biến này bị chặn bởi $1$. Định lý hội tụ bị trội (N6, @thm:mct-dominated) cho $\mathbb{E} e^{i \langle u, V \rangle} = \exp\big(-\frac12 \sum_{i,l} u_i u_l \min(t_i, t_l)\big)$. Vậy $V \sim N(0, \Sigma)$ với $\Sigma_{il} = \min(t_i, t_l)$.
:::

::: lean thm:brown-levy-construction
:::

Để có toàn bộ $[0, \infty)$, lấy các bản sao độc lập $B^{(0)}, B^{(1)}, \ldots$ trên $[0, 1]$, và với $t = k + r$, trong đó $k$ là một số nguyên và $0 \le r < 1$, đặt
$$ B_t = B^{(0)}(1) + \cdots + B^{(k-1)}(1) + B^{(k)}(r) . $$
Quỹ đạo liên tục, vì tại mỗi số nguyên $k$ bản sao $B^{(k)}$ xuất phát từ $0$. Các số gia trên các mảnh của một phân hoạch bất kỳ là tổng các số gia của các bản sao độc lập, nên theo @prop:brown-increments, $B$ là một chuyển động Brown. Vậy chuyển động Brown tồn tại.

## Độ đo Wiener

Cho $C = C[0, \infty)$ là tập các hàm liên tục $w : [0, \infty) \to \mathbb{R}$, và cho $\mathcal{C}$ là σ-đại số sinh bởi các tọa độ $w \mapsto w(t)$.

::: definition def:brown-wiener-measure (Độ đo Wiener)
**Độ đo Wiener** là độ đo xác suất $\mathbb{W}$ trên $(C, \mathcal{C})$ mà dưới nó quá trình tọa độ $X_t(w) = w(t)$ là một chuyển động Brown.
:::

::: lean def:brown-wiener-measure
:::

Nó tồn tại: một chuyển động Brown $B$ với mọi quỹ đạo liên tục xác định một ánh xạ $\omega \mapsto B(\omega)$ vào $C$. Ánh xạ này đo được, vì mỗi tọa độ $B_t$ là một biến ngẫu nhiên. Phân phối ảnh của nó là một độ đo Wiener. Nó duy nhất: các tập trụ $\{w : (w(t_1), \ldots, w(t_m)) \in A\}$ với các tập Borel $A$ tạo thành một π-hệ sinh ra $\mathcal{C}$. Hai độ đo Wiener trùng nhau trên các tập trụ, nên chúng trùng nhau trên $\mathcal{C}$ theo N6, @thm:salg-uniqueness. σ-đại số $\mathcal{C}$ là σ-đại số Borel của mêtric hội tụ đều trên các tập compact [@billingsley1999]. Như với xích chính tắc của Chương 12, ta có thể lấy $\Omega = C$ và $B_t(w) = w(t)$. Wiener dựng độ đo này năm 1923, trước khi lý thuyết độ đo có một ngôn ngữ xác suất [@wiener1923].

::: check chk:brown-levy
1. Viết $P_1(t)$ tại $t = \frac12$ và tại $t = \frac14$ theo $Z_0$ và $Z_{1,1}$.
2. Tìm $\operatorname{Var} P_1(\frac14)$ và so sánh nó với $\frac14$. Mức nào cho phần phương sai còn thiếu?
3. Vì sao bước 2 của chứng minh cần một cận cho cực đại $M_n$ chứ không chỉ một cận cho mỗi $Z_{n,k}$?
:::

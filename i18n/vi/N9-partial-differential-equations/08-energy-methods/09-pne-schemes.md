---
title: "Các lược đồ bảo toàn một năng lượng"
source: content/N9-partial-differential-equations/08-energy-methods/09-pne-schemes.md
source_hash: "892d22a1"
translator: agent
reviewed_by: ""
---

Một lược đồ sai phân có năng lượng riêng của nó thì không thể để sai số tăng ngoài tầm kiểm soát. Ta xét một lược đồ cho nhiệt và một lược đồ cho sóng, cả hai trên $(0, 1)$ với giá trị $0$ ở hai đầu. Gọi $\delta = \frac1N$ là bước theo không gian, $\tau$ là bước theo thời gian, và $U_j^k$ là giá trị tính được tại $x = j\delta$, $t = k\tau$, với $U_0^k = U_N^k = 0$. Với các hàng $V$ và $W$ thỏa mãn $V_0 = V_N = W_0 = W_N = 0$, đặt
$$ \langle V, W \rangle = \delta \sum_{j=1}^{N-1} V_j W_j , \qquad (AV)_j = V_{j+1} - 2V_j + V_{j-1} , \qquad (DV)_j = V_{j+1} - V_j . $$
Đặt $\lVert V \rVert = \langle V, V \rangle^{1/2}$. Với $\lVert DV \rVert^2 = \delta \sum_{j=0}^{N-1} (DV)_j^2$ và tổng tương tự cho tích, phép lấy tổng từng phần cho
$$ \langle AV, W \rangle = -\langle DV, DW \rangle . $$ {#eq:pne-sum-parts}

## Lược đồ Crank-Nicolson

Đặt $\mu = \frac{\tau}{\delta^2}$. Lược đồ hiện lấy sai phân cấp hai tại thời điểm cũ, còn lược đồ ẩn lấy nó tại thời điểm mới (@alg:pht-schemes). Còn **lược đồ Crank-Nicolson** lấy trung bình của cả hai [@cranknicolson1947]:
$$ U^{k+1} - U^k = \frac\mu2 \big( A U^{k+1} + A U^k \big) . $$ {#eq:pne-crank}

::: proposition prop:pne-crank (Chuẩn giảm sau mỗi bước) {lean="none: needs the invertibility of the Crank-Nicolson matrix and Taylor bounds for the scheme, a long computation not done here"}
1. Với mọi $\mu > 0$ và mọi hàng $U^k$, phương trình @eq:pne-crank có đúng một nghiệm $U^{k+1}$. Nghiệm này thỏa mãn
$$ \lVert U^{k+1} \rVert^2 = \lVert U^k \rVert^2 - \frac\mu2 \, \lVert D (U^{k+1} + U^k) \rVert^2 , $$ {#eq:pne-crank-energy}
và $\lVert U^{k+1} \rVert < \lVert U^k \rVert$ nếu $U^k \ne 0$.
2. Cho $u$ là nghiệm của $u_t = u_{xx}$ với $u = 0$ tại $x = 0$ và $x = 1$. Giả sử các đạo hàm của $u$ theo $t$ đến cấp $3$ và theo $x$ đến cấp $4$ liên tục trên $[0, 1] \times [0, T]$, với $|u_{ttt}|, |u_{xxxx}| \le M$. Nếu $U_j^0 = u(j\delta, 0)$ và $u^k$ là hàng các giá trị $u(j\delta, k\tau)$ thì $\lVert U^k - u^k \rVert \le \frac{M}{12} \, k\tau \, (\tau^2 + \delta^2)$ khi $k\tau \le T$.
:::

::: proof
*Phần 1.* Nếu $V = \frac\mu2 AV$ thì $\lVert V \rVert^2 = -\frac\mu2 \lVert DV \rVert^2 \le 0$, nên $V = 0$. Do đó hệ tuyến tính vuông cho $U^{k+1}$ có đúng một nghiệm. Tích của @eq:pne-crank với $W = U^{k+1} + U^k$ chính là @eq:pne-crank-energy. Nếu $DW = 0$ thì $W = 0$. Khi đó $U^{k+1} = -U^k$, và @eq:pne-crank cho $-2U^k = 0$.

*Phần 2.* Sai số của công thức hình thang là $\frac{u^{k+1} - u^k}{\tau} = \frac12 (u_t^{k+1} + u_t^k) + \varrho$ với $|\varrho| \le \frac{\tau^2}{12} M$, và $u_t = u_{xx}$ sai khác sai phân cấp hai của nó không quá $\frac{\delta^2}{12} M$. Vậy $e^k = U^k - u^k$ thỏa mãn @eq:pne-crank, sai khác một số hạng $\tau r$ với $|r_j| \le \frac{M}{12} (\tau^2 + \delta^2)$. Tích với $e^{k+1} + e^k$ cho
$$ \lVert e^{k+1} \rVert^2 - \lVert e^k \rVert^2 \le \tau \langle r, e^{k+1} + e^k \rangle \le \tau \lVert r \rVert \big( \lVert e^{k+1} \rVert + \lVert e^k \rVert \big) , $$
nên $\lVert e^{k+1} \rVert \le \lVert e^k \rVert + \tau \lVert r \rVert$. Vì $e^0 = 0$, ta được khẳng định.
:::

Phương trình @eq:pne-crank nói rằng $U^{k+1} - \frac\mu2 A U^{k+1} = U^k + \frac\mu2 A U^k$. Vậy một bước gồm một bước hiện rồi một bước ẩn, cả hai với $\frac\mu2$.

::: algorithm alg:pne-crank (Lược đồ Crank-Nicolson)
Đầu vào: hàng $U^0$, số $\mu$ và số bước. Đầu ra: hàng nhận được sau các bước đó. Ở mỗi bước, thực hiện một bước hiện rồi một bước ẩn của @alg:pht-schemes, cả hai với $\lambda = \frac\mu2$.
:::

```go file=examples/N9/energy/energy.go region=crank
// CrankNicolson does the given number of steps of the Crank-Nicolson scheme
// with mu = tau/delta^2, and keeps the two end values.
func CrankNicolson(u []float64, mu float64, steps int) []float64 {
    for ; steps > 0; steps-- {
        u = heat.Implicit(heat.Explicit(u, mu/2, 1), mu/2, 1)
    }
    return u
}
```

Cái được là cấp $\tau^2$. Với giá trị ban đầu $\sin \pi x$, với $\tau = \delta$ và tại $t = 0.2$, sai số lớn nhất là $2.14 \cdot 10^{-2}$, $5.08 \cdot 10^{-3}$, $1.25 \cdot 10^{-3}$, $3.13 \cdot 10^{-4}$ ứng với $N = 10, 20, 40, 80$. Mỗi lần $N$ tăng gấp đôi, sai số giảm khoảng $4$ lần. Với lược đồ ẩn, nó chỉ giảm khoảng $2$ lần.

Chuẩn không phải là tất cả. Khi $\mu \le 1$, cả hai nửa bước đều thỏa mãn nguyên lý cực đại (@prop:pht-explicit, @prop:pht-implicit), nên lược đồ Crank-Nicolson cũng vậy. Khi $\mu$ lớn thì không, như @fig:pne-crank cho thấy. Lý do nằm ở các dạng dao động: hàng $\sin(m\pi j\delta)$ được nhân với thừa số $\frac{1 - 2\mu s}{1 + 2\mu s}$, trong đó $s = \sin^2 \frac{m\pi\delta}{2}$. Khi $s$ gần $1$ và $\mu$ lớn, thừa số này gần $-1$. Một phần gồ ghề của giá trị ban đầu đổi dấu sau mỗi bước và tắt dần chậm.

::: figure fig:pne-crank {fig=n9-pne-crank width=0.95}
Hai bước với $N = 20$ và $\mu = 10$, với giá trị ban đầu bằng $1$ tại ba điểm lưới $0.45$, $0.5$, $0.55$ và bằng $0$ ở những nơi khác. (a) Lược đồ hiện cho các giá trị từ $-280$ đến $281$. (b) Lược đồ Crank-Nicolson cho các giá trị từ $-0.12$ đến $0.42$. Chuẩn của nó giảm từ $0.387$ xuống $0.180$, nhưng xuất hiện các giá trị âm. Đường mảnh là nghiệm chính xác tại $t = 0.05$ với giá trị ban đầu bằng $1$ trên $0.425 < x < 0.575$ và bằng $0$ ở những nơi khác.
:::

## Năng lượng của lược đồ nhảy cóc

Với $u_{tt} = c^2 u_{xx}$, lược đồ nhảy cóc @eq:pwv-leapfrog có dạng $U^{k+1} - 2U^k + U^{k-1} = \lambda^2 A U^k$ với số Courant $\lambda = \frac{c\tau}{\delta}$. Năng lượng của nó gắn với hai hàng cùng lúc:
$$ E^{k+1/2} = \frac12 \Big\lVert \frac{U^{k+1} - U^k}{\tau} \Big\rVert^2 + \frac{c^2}{2\delta^2} \, \langle D U^{k+1} , D U^k \rangle . $$ {#eq:pne-leapfrog-energy}

::: proposition prop:pne-leapfrog (Lược đồ nhảy cóc bảo toàn một năng lượng) {lean="none: needs the summation by parts for the leapfrog scheme with the boundary values, a long computation not done here"}
1. Với mỗi $\lambda > 0$, năng lượng $E^{k+1/2}$ của một nghiệm của lược đồ nhảy cóc không phụ thuộc vào $k$.
2. Với trung bình $M^k = \frac12 (U^{k+1} + U^k)$
$$ E^{k+1/2} \ge \frac{1 - \lambda^2}{2} \Big\lVert \frac{U^{k+1} - U^k}{\tau} \Big\rVert^2 + \frac{c^2}{2\delta^2} \lVert D M^k \rVert^2 . $$ {#eq:pne-leapfrog-positive}
Vậy khi $\lambda < 1$, năng lượng dương trừ khi $U^k = U^{k+1} = 0$, và $\max_j |M_j^k| \le \frac{\sqrt{2E}}{c}$ với mọi $k$, trong đó $E$ là giá trị không đổi của năng lượng.
:::

::: proof
*Phần 1.* Lấy tích của lược đồ với $U^{k+1} - U^{k-1} = (U^{k+1} - U^k) + (U^k - U^{k-1})$ và chia cho $2\tau^2$. Theo @eq:pne-sum-parts và $\frac{\lambda^2}{\tau^2} = \frac{c^2}{\delta^2}$, ta được
$$ \frac{\lVert U^{k+1} - U^k \rVert^2 - \lVert U^k - U^{k-1} \rVert^2}{2\tau^2} = -\frac{c^2}{2\delta^2} \, \langle DU^k, DU^{k+1} - DU^{k-1} \rangle , $$
và đây chính là $E^{k+1/2} = E^{k-1/2}$.

*Phần 2.* Đặt $V = U^{k+1} - U^k$. Khi đó $DU^{k+1}$ và $DU^k$ là $DM^k \pm \frac12 DV$, nên tích của chúng là $\lVert DM^k \rVert^2 - \frac14 \lVert DV \rVert^2$. Từ $(V_{j+1} - V_j)^2 \le 2V_{j+1}^2 + 2V_j^2$ ta được $\lVert DV \rVert^2 \le 4 \lVert V \rVert^2$. Điều này cho @eq:pne-leapfrog-positive. Nếu vế phải bằng $0$ thì $V = 0$ và $M^k = 0$. Cuối cùng, theo bất đẳng thức Cauchy-Schwarz, $|M_j^k| \le \sum_i |(DM^k)_i| \le \frac1\delta \lVert DM^k \rVert \le \frac{\sqrt{2E}}{c}$.
:::

Điều này nói nhiều hơn những gì @prop:pwv-leapfrog khẳng định. Ở đó chặn @eq:pwv-stable tăng như $k$. Ở đây, giữa hai đầu cố định và với $\lambda < 1$, trung bình của hai hàng bị chặn với mọi thời gian.

::: algorithm alg:pne-energy (Năng lượng của lược đồ nhảy cóc)
Đầu vào: các hàng $U^k$ và $U^{k+1}$ và các số $c$, $\delta$, $\tau$. Đầu ra: năng lượng $E^{k+1/2}$. Cộng các số $\big( \frac{U_j^{k+1} - U_j^k}{\tau} \big)^2 + \frac{c^2}{\delta^2} (DU^{k+1})_j (DU^k)_j$ với $j = 0, \dots, N - 1$, rồi nhân tổng với $\frac\delta2$.
:::

```go file=examples/N9/energy/energy.go region=energy
// Energy returns the discrete energy of two rows of the leapfrog scheme.
func Energy(old, now []float64, c, delta, tau float64) float64 {
    sum := 0.0
    for j := 0; j < len(now)-1; j++ {
        v := (now[j] - old[j]) / tau
        sum += v*v + c*c/(delta*delta)*(now[j+1]-now[j])*(old[j+1]-old[j])
    }
    return delta / 2 * sum
}
```

Với dây được gảy, $N = 100$, $\lambda = 0.9$ và giá trị ban đầu @eq:pwv-leapfrog-start, năng lượng bằng $2.637867$ trong suốt $10^5$ bước, và nó thay đổi ít hơn $10^{-12}$. Bản thân dây có năng lượng $\frac83 = 2.667$. Nếu con số này thay đổi trong chương trình của bạn thì có lỗi trong mã.

::: check chk:pne-schemes
1. Hãy chứng tỏ rằng $\lVert D U^k \rVert$ cũng không tăng trong lược đồ Crank-Nicolson. Hãy nhân @eq:pne-crank với $U^{k+1} - U^k$.
2. Với $\mu = 10$ và $N = 20$, hãy tính thừa số của dạng dao động $m = 19$.
3. Với $N = 2$, lược đồ nhảy cóc có một ẩn $U_1^k$. Với những $\lambda$ nào thì năng lượng của nó dương với mọi hàng khác không?
:::

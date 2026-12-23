---
title: "Trung bình Abel và nhân Poisson"
source: content/N8-fourier-analysis/02-convergence-summability/06-fejr-abel.md
source_hash: "49f83675"
translator: agent
reviewed_by: ""
---

Cách thứ hai để lấy tổng một chuỗi là làm tắt dần các số hạng của nó bằng các lũy thừa của $r < 1$ rồi cho $r \to 1$. Theo định lý Abel (@thm:abel), cách này giữ nguyên tổng của các chuỗi hội tụ.

::: definition def:fejr-abel-mean (Trung bình Abel)
Cho $\sum_{n \ge 0} a_n$ là một chuỗi số phức với $\sum_n a_n r^n$ hội tụ khi $0 \le r < 1$. Tại $r$, **trung bình Abel** của nó là $A(r) = \sum_{n \ge 0} a_n r^n$, và chuỗi khả tổng Abel về $s$ nếu $A(r) \to s$ khi $r \to 1-$. Với một hàm khả tích $f$ trên đường tròn, các trung bình Abel của chuỗi Fourier của nó là
$$ A_r f(\theta) = \sum_{n \in \mathbb{Z}} r^{|n|} \hat f(n) e^{in\theta} . $$ {#eq:fejr-abel-mean}
:::

::: lean def:fejr-abel-mean
:::

Ở đây chuỗi Fourier được đọc là $\sum_{n \ge 0} a_n$ với $a_0 = \hat f(0)$ và $a_n = \hat f(n) e^{in\theta} + \hat f(-n) e^{-in\theta}$, có các tổng riêng là các $S_N f(\theta)$. Vì $|\hat f(n)| \le \lVert f \rVert_1$, @eq:fejr-abel-mean hội tụ tuyệt đối khi $r < 1$.

Với chuỗi Grandi $1 - 1 + 1 - \dots$, trung bình Abel là $\sum (-1)^n r^n = \frac{1}{1 + r}$, dần tới $\frac12$, tức tổng Cesàro.

## Nhân Poisson là một nhân tốt

::: proposition prop:fejr-poisson-good (Trung bình Abel là tích phân Poisson) {lean="none: Mathlib has no Abel means of Fourier series and no Poisson kernel on the circle"}
Cho $f$ khả tích trên đường tròn và $0 \le r < 1$.

1. $A_r f = P_r * f$, với nhân Poisson $P_r(t) = \sum_{n} r^{|n|} e^{int} = \dfrac{1 - r^2}{1 - 2r \cos t + r^2}$ của @def:harm-poisson-kernel.
2. Họ $(P_r)_{0 \le r < 1}$ là một họ nhân tốt khi $r \to 1$. Chính xác hơn, $P_r > 0$, $P_r$ có trung bình $1$, và với $0 < \delta \le |t| \le \pi$ và $0 < r < 1$,
$$ P_r(t) \le \frac{1 - r^2}{2r (1 - \cos \delta)} . $$ {#eq:fejr-poisson-bound}
:::

::: proof
Phần 1. Chuỗi $\sum_n r^{|n|} e^{in(\theta - s)}$ hội tụ đều theo $s$, theo tiêu chuẩn Weierstrass, nên
$$ A_r f(\theta) = \sum_n r^{|n|} \frac{1}{2\pi} \int_{-\pi}^{\pi} f(s) e^{in(\theta - s)} \, ds = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(s) P_r(\theta - s) \, ds . $$
Dạng đóng là @eq:harm-kernel.

Phần 2. Tính dương và trung bình là các phần 1 và 2 của @prop:harm-kernel-properties. Mẫu số $(1 - r)^2 + 2r (1 - \cos t)$ không nhỏ hơn $2r (1 - \cos \delta)$ khi $\delta \le |t| \le \pi$. Vậy $\int_{\delta \le |t| \le \pi} P_r \le \frac{2\pi (1 - r^2)}{2r(1 - \cos \delta)} \to 0$ khi $r \to 1$.
:::

::: corollary cor:fejr-dirichlet-problem (Trung bình Abel và bài toán Dirichlet) {lean="none: Mathlib has no Poisson integral for the disc and no Dirichlet problem"}
1. Nếu $f$ liên tục trên đường tròn thì $A_r f \to f$ đều khi $r \to 1$. Hàm $u$ với $u(re^{i\theta}) = A_r f(\theta)$ khi $r < 1$ và $u(e^{i\theta}) = f(\theta)$ là hàm điều hòa trong hình tròn đơn vị mở và liên tục trên hình tròn đóng.
2. Nếu $f \in L^p(\mathbb{T})$ với $1 \le p < \infty$ thì $\lVert A_r f - f \rVert_p \to 0$.
3. Nếu $f$ bị chặn và có các giới hạn một phía tại $\theta$ thì $A_r f(\theta) \to \frac12 \big( f(\theta+) + f(\theta-) \big)$.
:::

::: proof
Các giới hạn là các phần 2, 3 và 4 của @thm:fejr-good-kernel, vì $P_r$ là hàm chẵn. Về tính điều hòa, viết $z = re^{i\theta}$. Khi đó $u(z) = \sum_{n \ge 0} \hat f(n) z^n + \sum_{n \ge 1} \hat f(-n) \bar z^n$. Cả hai chuỗi lũy thừa đều có hệ số bị chặn, nên chúng hội tụ trên hình tròn mở; chuỗi thứ nhất là hàm chỉnh hình và chuỗi thứ hai là liên hợp của một hàm chỉnh hình. Vậy $u$ là hàm điều hòa. Về tính liên tục tại một điểm biên $e^{i\varphi}$,
$$ |u(re^{i\theta}) - f(\varphi)| \le \sup_{\theta'} |A_r f(\theta') - f(\theta')| + |f(\theta) - f(\varphi)| , $$
và cả hai số hạng đều nhỏ khi $r$ gần $1$ và $\theta$ gần $\varphi$.
:::

Vậy các trung bình Abel của một hàm liên tục $f$ chính là nghiệm $P[f]$ của bài toán Dirichlet trong @thm:harm-dirichlet-disc. N5 Chương 8 đã viết nghiệm đó dưới dạng chuỗi @eq:harm-poisson-series và hứa rằng nhân Poisson sẽ lấy tổng được các chuỗi Fourier; phần 1 giữ lời hứa đó. @fig:fejr-poisson cho thấy các nhân và các trung bình Abel của sóng vuông.

::: example ex:fejr-square-abel (Các trung bình Abel của sóng vuông)
Theo @eq:fejr-square-sum, với $z = re^{i\theta}$,
$$ A_r w(\theta) = \frac{4}{\pi} \sum_{k \text{ odd}} \frac{r^k \sin k\theta}{k} = \frac{4}{\pi} \operatorname{Im} \sum_{k \text{ odd}} \frac{z^k}{k} = \frac{2}{\pi} \operatorname{Im} \log \frac{1 + z}{1 - z} , $$
ở đây ta dùng $\sum_{k \text{ odd}} z^k / k = \frac12 \log \frac{1 + z}{1 - z}$ khi $|z| < 1$, với nhánh chính của lôgarit. Như trong N5, $\frac{1 + z}{1 - z} = \frac{1 - r^2 + 2ir \sin \theta}{|1 - z|^2}$, có phần thực dương. Vậy
$$ A_r w(\theta) = \frac{2}{\pi} \arctan \frac{2r \sin \theta}{1 - r^2} . $$ {#eq:fejr-square-abel}
Với $0 < \theta < \pi$, giá trị này nằm ngặt giữa $0$ và $1$, nên các trung bình Abel không bao giờ vượt quá, và nó dần tới $1$ khi $r \to 1$. Tại $\theta = 0$ và $\theta = \pi$, nó bằng $0$.
:::

::: figure fig:fejr-poisson {fig=n8-fejr-poisson width=0.95}
(a) Các nhân Poisson $P_r$ với $r = 0.8$ và $r = 0.95$, có các đỉnh $P_r(0) = \frac{1 + r}{1 - r} = 9$ và $39$. (b) Các trung bình Abel $A_r w$ của sóng vuông theo @eq:fejr-square-abel, với cùng hai giá trị của $r$. Chúng nằm giữa $-1$ và $1$.
:::

## Cesàro và Abel

::: proposition prop:fejr-cesaro-abel (Chuỗi khả tổng Cesàro thì khả tổng Abel) {lean="none: Mathlib has no Cesàro or Abel summability of series"}
Nếu $\sum a_n$ khả tổng Cesàro về $s$ thì nó khả tổng Abel về $s$.
:::

::: proof
Các trung bình Cesàro hội tụ, nên $|\sigma_n| \le C$ với một $C$ nào đó. Khi đó $s_n = (n + 1) \sigma_n - n \sigma_{n-1}$ cho $|s_n| \le (2n + 1) C$ và $|a_n| \le 4(n + 1) C$, nên các chuỗi dưới đây hội tụ tuyệt đối khi $0 \le r < 1$. Tích Cauchy với $\frac{1}{1 - r} = \sum r^n$ tạo ra các tổng riêng:
$$ \sum_n a_n r^n = (1 - r) \sum_n s_n r^n = (1 - r)^2 \sum_n (n + 1) \sigma_n r^n . $$
Vì $(1 - r)^2 \sum_n (n + 1) r^n = 1$,
$$ \sum_n a_n r^n - s = (1 - r)^2 \sum_n (n + 1) (\sigma_n - s) r^n . $$
Cho $\varepsilon > 0$ và chọn $K$ sao cho $|\sigma_n - s| < \varepsilon$ khi $n > K$. Các số hạng với $n > K$ đóng góp không quá $\varepsilon (1 - r)^2 \sum (n + 1) r^n = \varepsilon$. Các số hạng với $n \le K$ là một đa thức theo $r$ nhân với $(1 - r)^2$, dần tới $0$ khi $r \to 1$.
:::

Chiều ngược lại không đúng (@exr:fejr-abel-not-cesaro). Các điều kiện để một chuỗi khả tổng thì hội tụ được gọi là điều kiện Tauber, theo định lý Tauber năm 1897 [@tauber1897] (@exr:fejr-tauber). @alg:fejr-means tính cả hai loại trung bình.

::: algorithm alg:fejr-means (Trung bình Cesàro và trung bình Abel)
1. đầu vào: các số hạng $a_0, \dots, a_{M-1}$ và một số $r \in [0, 1)$
2. đặt $s = 0$ và $t = 0$
3. với $n = 0, \dots, M - 1$: cộng $a_n$ vào $s$, cộng $s$ vào $t$, và đặt $\sigma_n = t / (n + 1)$
4. đặt $v = 0$; với $n = M - 1$ giảm dần xuống $0$, đặt $v = vr + a_n$
5. trả về $\sigma_0, \dots, \sigma_{M-1}$ và trung bình Abel đã cắt cụt $v$
:::

```go file=examples/N8/kernels/kernels.go region=means
sigma := make([]float64, len(a))
s, sum := 0.0, 0.0 // s is s_N, sum is s_0 + ... + s_N
for n, an := range a {
    s += an
    sum += s
    sigma[n] = sum / float64(n+1)
}
return sigma
```

Với chuỗi Grandi, các phép kiểm thử tìm được $\sigma_2 = \frac23$ và $\sigma_{100000}$ lệch không quá $10^{-5}$ so với $\frac12$. Với $\sum (-1)^n n$, trung bình Abel tại $r = 0.999$ lệch không quá $10^{-6}$ so với $-\frac14$, trong khi $\sigma_{9999}$ và $\sigma_{10000}$ gần $-\frac12$ và $0$.

::: check chk:fejr-abel
1. Tính trung bình Abel của $f(\theta) = \cos 2\theta$, và so sánh nó với hàm điều hòa $x^2 - y^2$ của N5.
2. Tính $P_r(\pi)$ với $r = 0.8$, và kiểm tra nó với @eq:fejr-poisson-bound khi $\delta = \pi$.
3. Trung bình Abel của chuỗi Grandi là $\frac{1}{1 + r}$. Tìm trung bình Abel của $1 + 0 - 1 + 1 + 0 - 1 + \dots$ và giới hạn của nó.
:::

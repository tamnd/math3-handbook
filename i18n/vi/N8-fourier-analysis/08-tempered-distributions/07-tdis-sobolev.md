---
title: Không gian Sobolev trên $\mathbb{R}^n$
source: content/N8-fourier-analysis/08-tempered-distributions/07-tdis-sobolev.md
source_hash: "7b8a26aa"
translator: agent
reviewed_by: ""
---

Theo @prop:tdis-rules, một đạo hàm của $T$ nhân $\hat T$ với một lũy thừa của $\xi$. Vậy $T$ và các đạo hàm của nó đến cấp $m$ nằm trong $L^2$ khi $(1 + |\xi|^2)^{m/2} \hat T$ bình phương khả tích. Điều này có nghĩa với mọi $m$ thực.

::: definition def:tdis-sobolev (Không gian Sobolev)
Cho $s \in \mathbb{R}$. Ta gọi **không gian Sobolev** $H^s(\mathbb{R}^n)$ là tập các $T \in \mathcal{S}'(\mathbb{R}^n)$ mà $\hat T$ là một hàm đo được với
$$ \lVert T \rVert_{H^s}^2 = \int_{\mathbb{R}^n} (1 + |\xi|^2)^s \, |\hat T(\xi)|^2 \, d\xi < \infty . $$ {#eq:tdis-sobolev}
:::

::: lean def:tdis-sobolev
:::

Theo @thm:tdis-l2-restriction, $H^0(\mathbb{R}^n) = L^2(\mathbb{R}^n)$ với cùng chuẩn. Trọng số tăng theo $s$, nên $H^t \subset H^s$ với $t > s$ (@fig:tdis-sobolev). Với $s \ge 0$ các phần tử là các hàm trong $L^2$. Với $s < 0$ chúng không nhất thiết là hàm, nhưng biến đổi của chúng thì luôn là hàm. Định nghĩa này là định nghĩa của $H^s(\mathbb{T})$ (@def:ltwo-sobolev), với tích phân trên các tần số $\xi \in \mathbb{R}^n$ thay cho tổng trên $n \in \mathbb{Z}$, và cho phép $s$ âm.

Nhân tử $(1 + |\xi|^2)^{s/2}$ là hàm tăng ôn hòa. Vậy $J_s T$, biến đổi ngược của $(1 + |\xi|^2)^{s/2} \hat T$, xác định với mỗi $T \in \mathcal{S}'(\mathbb{R}^n)$, và $J_s$ là một song ánh của $\mathcal{S}'(\mathbb{R}^n)$ với nghịch đảo $J_{-s}$. Các toán tử $J_{-s}$ với $s > 0$ là các thế vị Bessel. Theo định nghĩa, $J_s$ ánh xạ $H^s(\mathbb{R}^n)$ lên $L^2(\mathbb{R}^n)$ và giữ nguyên chuẩn. Vậy $H^s(\mathbb{R}^n)$ là một không gian Hilbert.

::: figure fig:tdis-sobolev {fig=n8-tdis-sobolev width=0.85}
Các trọng số $(1 + \xi^2)^s$ trên $[-2, 2]$ với $s = -1, 0, 1, 2$. Tại $\xi = 1$ chúng là $\frac12, 1, 2, 4$.
:::

::: proposition prop:tdis-sobolev-integer (Cấp nguyên) {lean="none: Mathlib has Sobolev spaces by the Bessel potential and the derivatives of Sobolev functions, but not the characterization of integer order by derivatives in L2"}
Cho $m \ge 0$ là một số nguyên và $T \in \mathcal{S}'(\mathbb{R}^n)$. Khi đó $T \in H^m(\mathbb{R}^n)$ khi và chỉ khi $\partial^\beta T \in L^2(\mathbb{R}^n)$ với mọi $|\beta| \le m$.
:::

::: proof
Theo @thm:tdis-l2-restriction và @prop:tdis-rules, $\partial^\beta T \in L^2$ khi và chỉ khi $(2\pi \xi)^\beta \hat T \in L^2$. Đa thức $\sum_{|\beta| \le m} (2\pi \xi)^{2\beta}$ chứa các số hạng $1$ và $(2\pi \xi_j)^{2m}$, nên nó nằm giữa $c (1 + |\xi|^2)^m$ và $C (1 + |\xi|^2)^m$ với các hằng số $c, C > 0$.
:::

::: proposition prop:tdis-delta-sobolev (Delta) {lean="none: Mathlib has no computation of the Sobolev order of the delta"}
Cho $a \in \mathbb{R}^n$. Khi đó $\delta_a \in H^s(\mathbb{R}^n)$ khi và chỉ khi $s < -\frac n2$.
:::

::: proof
$|\hat \delta_a| = |e^{-2\pi i a \cdot \xi}| = 1$. Trong tọa độ cực (@thm:cvar-polar), $\int (1 + |\xi|^2)^s \, d\xi$ là một hằng số nhân với $\int_0^\infty (1 + r^2)^s r^{n-1} \, dr$. Với $r \ge 1$ hàm dưới dấu tích phân nằm giữa hai bội của $r^{2s + n - 1}$. Vậy tích phân hữu hạn khi và chỉ khi $2s + n < 0$.
:::

Hàm hộp $\mathbf{1}_{[-1/2, 1/2]}$ trên $\mathbb{R}$ có $|\hat f(\xi)|^2 = \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$, nên nó nằm trong $H^s(\mathbb{R})$ khi và chỉ khi $s < \frac12$. Đây là ngưỡng của sóng vuông trong Mục 3.4. Đạo hàm $\delta_{-1/2} - \delta_{1/2}$ của nó nằm trong $H^{s-1}$, thấp hơn một cấp.

::: theorem thm:tdis-sobolev-embedding (Phép nhúng Sobolev) {lean="none: Mathlib proves that the transform of a Sobolev function of order s greater than n/2 is in L1, but not that the function is of class Ck with these bounds"}
Cho $s > \frac n2 + k$ với một số nguyên $k \ge 0$, và cho $T \in H^s(\mathbb{R}^n)$. Khi đó $T$ là một hàm $f$ khả vi liên tục $k$ lần. Với $|\beta| \le k$, $\partial^\beta f(x) \to 0$ khi $|x| \to \infty$, và
$$ \sup_x |\partial^\beta f(x)| \le C \lVert f \rVert_{H^s} , \qquad C^2 = (2\pi)^{2|\beta|} \int_{\mathbb{R}^n} (1 + |\xi|^2)^{|\beta| - s} \, d\xi < \infty . $$ {#eq:tdis-embedding}
:::

::: proof
Cho $|\beta| \le k$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \int |(2\pi \xi)^\beta \hat T(\xi)| \, d\xi \le (2\pi)^{|\beta|} \int (1 + |\xi|^2)^{\frac{|\beta| - s}{2}} \, (1 + |\xi|^2)^{\frac s2} |\hat T(\xi)| \, d\xi \le C \lVert T \rVert_{H^s} . $$
Vì $2(|\beta| - s) + n < 0$, $C$ hữu hạn, như trong chứng minh trước. Với $\beta = 0$ điều này nói rằng $\hat T \in L^1(\mathbb{R}^n)$. Theo @thm:tdis-isomorphism, $T$ là biến đổi ngược của $\hat T$, tức hàm
$$ f(x) = \int \hat T(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi . $$
Nó liên tục và dần tới $0$ ở vô cực, theo bổ đề Riemann-Lebesgue (@thm:ftr-riemann-lebesgue). Vì $(2\pi \xi)^\beta \hat T$ khả tích với $|\beta| \le k$, ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Vậy $\partial^\beta f$ là biến đổi ngược của $(2\pi i \xi)^\beta \hat T$, và điều này cho cận cùng giới hạn $0$.
:::

Chứng minh này là chứng minh của @thm:ltwo-sobolev-embedding, với một tích phân thay cho chuỗi. Không thể bỏ điều kiện $s > \frac n2$: @exr:tdis-sobolev-embedding xét trường hợp giới hạn.

## Tính chuẩn

::: algorithm alg:tdis-sobolev (Chuẩn Sobolev của một hàm được lấy mẫu)
1. đầu vào: $f$ trên $\mathbb{R}$, nhỏ bên ngoài $[-A, A]$, một cấp $s$ và một số chẵn $N$
2. đặt $h = \frac{2A}{N}$ và $x_j = -A + jh$ với $j = 0, \dots, N - 1$; đặt $\sigma = 0$
3. với $k = -\frac N2, \dots, \frac N2 - 1$, đặt $\xi_k = \frac{k}{2A}$, tính $F_k = h \sum_j f(x_j) \, e^{-2\pi i x_j \xi_k}$, và cộng $\frac{1}{2A} (1 + \xi_k^2)^s |F_k|^2$ vào $\sigma$
4. trả về $\sqrt\sigma$
:::

```go file=examples/N8/tempered/tempered.go region=sobolev
for k := -n / 2; k < n/2; k++ {
    xi := float64(k) / (2 * a)
    var c complex128
    for j, v := range y {
        x := -a + float64(j)*h
        c += complex(h*v, 0) * cmplx.Exp(complex(0, -2*math.Pi*x*xi))
    }
    r := cmplx.Abs(c)
    total += math.Pow(1+xi*xi, s) * r * r / (2 * a)
}
return math.Sqrt(total)
```

Với $f(x) = e^{-\pi x^2}$, giá trị chính xác là $\lVert f \rVert_{H^1}^2 = \int (1 + \xi^2) e^{-2\pi \xi^2} \, d\xi = \frac{1}{\sqrt2} \big( 1 + \frac{1}{4\pi} \big)$. Với $A = 8$ và $N = 256$, thuật toán trả về căn $0.873714$. Với $n = s = 1$ và $\beta = 0$, hằng số trong @eq:tdis-embedding là $C = \sqrt\pi$, nên phép nhúng cho $\sup |f| \le 1.5486$. Giá trị đúng là $1$.

Với hàm hộp và $A = 4$, lấy mẫu với giá trị $\frac12$ tại $\pm\frac12$, kết quả tại $s = 1$ tăng từ $1.38$ lên $2.16$ khi $N$ tăng từ $256$ lên $1024$. Tại $s = \frac14$ nó chỉ thay đổi từ $1.03$ thành $1.05$. Điều này khớp với việc hàm hộp nằm trong $H^{1/4}$ và không nằm trong $H^1$.

::: check chk:tdis-sobolev
1. Với những $s$ nào thì $e^{-|x|}$ nằm trong $H^s(\mathbb{R})$?
2. Hằng số $1$ có nằm trong $H^s(\mathbb{R})$ nào không?
3. Cho $T \in H^s(\mathbb{R}^n)$. $\Delta T$ nằm trong không gian nào?
:::

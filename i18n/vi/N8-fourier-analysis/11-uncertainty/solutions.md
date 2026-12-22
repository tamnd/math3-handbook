---
title: "Lời giải"
source: content/N8-fourier-analysis/11-uncertainty/solutions.md
source_hash: "14d38f2e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:uncp-examples
1. Hữu hạn. Mở rộng $F$ là hàm nguyên và khác $0$, nên các không điểm của nó không có điểm tụ. Ở đây chúng là các số nguyên khác không.
2. $\frac2T = 2 \cdot 10^6$ Hz, tức là $2$ MHz.
3. Không. Các không điểm của $\hat f$ sẽ có điểm tụ, nên phần 2 của @prop:uncp-compact-support cho $f = 0$.
:::

::: answer chk:uncp-heisenberg
1. $\Delta(f)$ giảm một nửa và $\Delta(\hat f)$ tăng gấp đôi. Tích không đổi.
2. Cả hai bằng $\frac{1}{2\sqrt\pi} = 0.2821$, theo @prop:uncp-equality với $a = 1$.
3. Tích của hai chuẩn sẽ nhiều nhất là $\frac{1}{20} \lVert f \rVert^2$, và $\frac{1}{20} < \frac{1}{4\pi}$.
:::

::: answer chk:uncp-oscillator
1. $2\pi(2 \cdot 3 + 1) = 14\pi$.
2. $D C h_0 = C D h_0 + \frac1\pi h_0 = \frac1\pi h_0$, vì $D h_0 = 0$.
3. Với các bội của $e^{-\pi x^2}$, theo phần 3 của @prop:uncp-oscillator.
:::

::: answer chk:uncp-hardy
1. Không. Ở đây $a = b = \frac4\pi$, nên $ab = \frac{16}{\pi^2} > 1$.
2. Ở đó $\theta = \pi$, nên nó áp dụng được với $\rho < 1$.
3. Ta mất $|G| \le K$ trên nửa trục thực âm. Khi đó chứng minh thất bại trong góc phần tư thứ hai và thứ ba.
:::

::: answer chk:uncp-paley-wiener
1. $\cos^2 \pi z = \frac12(1 + \cos 2\pi z)$ có kiểu $2\pi$, và không có kiểu nhỏ hơn do độ tăng của nó trên trục ảo.
2. Mở rộng $e^{-\pi z^2}$ của nó có cỡ $e^{\pi y^2}$ tại $z = iy$. Giá trị này tăng nhanh hơn $e^{\alpha y}$ với mọi $\alpha$.
3. Nó không nằm trong $L^2(\mathbb{R})$. Biến đổi của nó là tổng của hai delta (@prop:tdis-delta-transform), và dạng cho các phân bố áp dụng được.
:::

::: answer chk:uncp-finite
1. Các hàm khác không chỉ tại một điểm $j_0$. Khi đó $\hat f(k) = \frac1N f(j_0) e^{-2\pi i j_0 k/N}$ không bao giờ bằng $0$, nên giá của $\hat f$ là cả nhóm.
2. Không, vì $3 \cdot 3 = 9 < 12$.
3. Điều kiện $2 \cdot 10 \cdot m < 1000$ cho phép $m \le 49$.
:::

::: answer chk:uncp-gabor
1. $V_g f(x, \xi)$ là biến đổi của $g(t - x)$ tại $\xi - \nu$, nên $|V_g f(x, \xi)|^2 = \sqrt2 \, e^{-2\pi (\xi - \nu)^2}$ với mọi $x$.
2. $|V_g u(x, \xi)| = |V_g f(x - 5, \xi)|$, theo phép đổi biến $t \to t + 5$.
3. Chúng không phải là một cơ sở trực chuẩn. Với $m = 0$, $\int_0^1 e^{\pi i t} \, dt = \frac{2i}{\pi} \ne 0$, nên các hàm với $n = 0$ và $n = 1$ không trực giao. Ngoài ra, các tần số là $\frac n2$, không phải $n$, nên dàn không phải là dàn của định lý.
:::

## Lời giải

::: solution exr:uncp-moved
Các trung bình là $\mu(f) = 3$ và $\mu(\hat f) = 5$, và cả hai độ phân tán là $\frac{1}{2\sqrt\pi}$. Vậy @eq:uncp-heisenberg-spread là một đẳng thức. Với dạng kia, $\lVert xf \rVert^2 = (9 + \frac{1}{4\pi}) \lVert f \rVert^2$ và $\lVert \xi \hat f \rVert^2 = (25 + \frac{1}{4\pi}) \lVert f \rVert^2$, vì mômen bậc hai là phương sai cộng với bình phương của trung bình. Vế phải của @eq:uncp-heisenberg là $189.6 \, \lVert f \rVert^2$.
:::

::: solution exr:uncp-box
$\hat f(\xi) = \int_{-1}^1 e^{-2\pi i x \xi} \, dx = \frac{\sin 2\pi \xi}{\pi \xi}$, với giá trị $2$ tại $0$. Chuỗi lũy thừa của $\sin$ cho thấy $\frac{\sin 2\pi z}{\pi z}$ là hàm nguyên. Theo @prop:uncp-compact-support với $R = 1$ nó có kiểu $2\pi$. Không kiểu nhỏ hơn nào dùng được, vì giá trị của nó tại $iy$ là $\frac{\sinh 2\pi y}{\pi y}$. Các không điểm là $\frac k2$ với $k \in \mathbb{Z}$, $k \ne 0$.
:::

::: solution exr:uncp-evens
Các số chẵn là nhóm con với $d = 2$, nên theo @prop:uncp-subgroups $\hat f \ne 0$ đúng trên các bội của $4$, tức là trên $\{0, 4\}$. Tích là $4 \cdot 2 = 8$. Với $\{0, 1\}$, $\hat f(k) = \frac18 (1 + e^{-2\pi i k/8})$ bằng $0$ chỉ với $k = 4$. Tích là $2 \cdot 7 = 14$.
:::

::: solution exr:uncp-triangle
$\lVert f \rVert^2 = 2 \int_0^1 (1 - x)^2 \, dx = \frac23$ và $\lVert xf \rVert^2 = 2 \int_0^1 x^2 (1 - x)^2 \, dx = \frac{1}{15}$. Ở đây $\hat f(\xi) = \big(\frac{\sin \pi\xi}{\pi\xi}\big)^2$, nên $\xi\hat f \in L^2(\mathbb{R})$ và @lem:uncp-derivative áp dụng được. Đạo hàm là $\pm 1$ trên $(-1, 1)$, nên $\lVert f' \rVert^2 = 2$. Cả hai trung bình bằng $0$, vì $f$ chẵn. Vậy
$$ \Delta(f) \Delta(\hat f) = \frac32 \cdot \frac{1}{\sqrt{15}} \cdot \frac{\sqrt2}{2\pi} = \frac{1}{4\pi} \cdot 3 \sqrt{\frac{2}{15}} = \frac{1}{4\pi} \sqrt{\frac65} . $$
:::

::: solution exr:uncp-hermite-spread
Từ @eq:uncp-ladder, $x h_n = \frac12 (C + D) h_n$ và $h_n' = \pi (D - C) h_n$. Theo $\lVert h_n \rVert^2 = 2^{n - 1/2} n!$ ta có $\lVert h_{n+1} \rVert^2 = 2(n + 1) \lVert h_n \rVert^2$. Vậy
$$ \lVert C h_n \rVert^2 = \frac{1}{2\pi} \lVert h_{n+1} \rVert^2 = \frac{n + 1}{\pi} \lVert h_n \rVert^2 , \qquad \lVert D h_n \rVert^2 = \frac{4n^2}{2\pi} \lVert h_{n-1} \rVert^2 = \frac n\pi \lVert h_n \rVert^2 . $$
$C h_n$ và $D h_n$ trực giao, vì là các bội của $h_{n+1}$ và $h_{n-1}$. Vậy $\lVert x h_n \rVert^2 = \frac{2n + 1}{4\pi} \lVert h_n \rVert^2$ và $\lVert h_n' \rVert^2 = \pi (2n + 1) \lVert h_n \rVert^2$, và điều này cho $\lVert \xi \hat h_n \rVert^2 = \frac{2n+1}{4\pi} \lVert h_n \rVert^2$. Các trung bình bằng $0$, vì $|h_n|$ và $|\hat h_n|$ chẵn.
:::

::: solution exr:uncp-type
1. Dùng @eq:uncp-type cho $F$ và $G$ với $\frac\varepsilon2$ rồi nhân lại. Với $F'$, ước lượng Cauchy trên đường tròn bán kính $1$ quanh $z$ (@thm:cif-estimates) cho $|F'(z)| \le K_\varepsilon e^{(\sigma + \varepsilon)(|z| + 1)}$.
2. $F(z) = \big( \frac{\sin \pi z}{\pi z} \big)^n$ có kiểu $n\pi$ theo phần 1, và nó nằm trong $L^2(\mathbb{R})$. Vậy $M = \frac n2$ dùng được, theo @thm:uncp-paley-wiener. Một $M$ nhỏ hơn sẽ cho một kiểu nhỏ hơn $n\pi$. Nhưng $F(iy) = \big( \frac{\sinh \pi y}{\pi y} \big)^n$ tăng như $e^{n \pi y}$ chia cho một lũy thừa của $y$.
:::

::: solution exr:uncp-dimension
Như trong @eq:uncp-parts, tích phân từng phần theo $x_j$ cho $\lVert f \rVert_2^2 \le 2 \lVert x_j f \rVert_2 \lVert \partial_j f \rVert_2$ với mỗi $j$. Cộng $n$ bất đẳng thức và dùng bất đẳng thức Cauchy-Schwarz cho tổng:
$$ n \lVert f \rVert_2^2 \le 2 \Big( \sum_j \lVert x_j f \rVert_2^2 \Big)^{1/2} \Big( \sum_j \lVert \partial_j f \rVert_2^2 \Big)^{1/2} = 2 \, \lVert |x| f \rVert_2 \cdot 2\pi \, \lVert |\xi| \hat f \rVert_2 . $$
Với $f = e^{-\pi |x|^2}$, $\lVert x_j f \rVert_2^2 = \frac{1}{4\pi} \lVert f \rVert_2^2$, nên cả hai chuẩn ở vế phải của khẳng định là $\sqrt{\frac{n}{4\pi}} \, \lVert f \rVert_2$.
:::

::: solution exr:uncp-recovery
1. Ở đây $2nm = 2 \cdot 2 \cdot 2 = 8 < 12$, nên lập luận của Mục 11.6 áp dụng được.
2. Lấy $f_1 = \mathbf{1}_{\{0, 3\}}$ và $f_2 = -\mathbf{1}_{\{6, 9\}}$. Hiệu là hàm chỉ thị của nhóm con $\{0, 3, 6, 9\}$, và biến đổi của nó có giá $\{0, 4, 8\}$. Vậy với $m = 3$ giá trị bị mất, khi $2nm = 12$, tín hiệu không được xác định.
:::

::: solution exr:uncp-window
Như trong @ex:uncp-chirp, bây giờ với $z = a - ic$. Ở đây $|z| = \sqrt{a^2 + c^2}$ và $\operatorname{Re} \frac1z = \frac{a}{a^2 + c^2}$, nên
$$ |V_g f(x, \xi)|^2 = \sqrt{\frac{2a}{a^2 + c^2}} \; \exp\!\Big( {-\frac{2\pi a (\xi - cx)^2}{a^2 + c^2}} \Big) . $$
Bình phương của độ rộng của dải tỉ lệ với $\frac{a^2 + c^2}{a} = a + \frac{c^2}{a}$. Giá trị này nhỏ nhất với $a = c$. Một hàm chirp nhanh cần một cửa sổ ngắn.
:::

::: solution exr:uncp-heisenberg-hermite
Cho $\lambda_n = 2\pi(2n + 1)$. Vì $\langle e_n, A f \rangle = \langle A e_n, f \rangle = \lambda_n \langle e_n, f \rangle$, đẳng thức Parseval cho cơ sở $(e_n)$ cho
$$ \langle f, A f \rangle = \sum_{n \ge m} \lambda_n |\langle e_n, f \rangle|^2 \ge \lambda_m \sum_{n \ge m} |\langle e_n, f \rangle|^2 = \lambda_m \lVert f \rVert^2 . $$
Chia cho $4\pi^2$ và dùng @eq:uncp-energy. Có dấu bằng khi và chỉ khi mọi hệ số với $n > m$ bằng $0$, tức là với các bội của $h_m$. Với $m = 0$ và phép co giãn của Mục 11.3 đây là @thm:uncp-heisenberg cho các hàm Schwartz.
:::

::: solution exr:uncp-donoho-equality
Cho $S = \operatorname{supp} f$ và $T = \operatorname{supp} \hat f$. Tịnh tiến và điều biến $f$ để $0 \in S$ và $0 \in T$. Dấu bằng trong @eq:uncp-donoho-stark buộc có dấu bằng trong cả hai cận của chứng minh, nên
$$ \max |f| = |T| \max |\hat f| , \qquad \max |\hat f| = \tfrac1N |S| \max |f| . $$
Đẳng thức thứ hai đạt được tại một $k$ nào đó, nên mọi số hạng $|f(j)|$, $j \in S$, bằng $\max |f|$. Khi đó với mỗi $j \in S$ ta có $|\sum_{k \in T} \hat f(k) e^{2\pi i jk/N}| = |T| \max |\hat f|$. Vậy mọi số hạng của tổng này bằng nhau, với mỗi $j \in S$. Với $j = 0$ điều này nói rằng $\hat f$ là một hằng số $c$ trên $T$. Với $j \in S$, so sánh với $k = 0$ cho $e^{2\pi i jk/N} = 1$ với mọi $k \in T$. Vậy $f(j) = c|T|$ với $j \in S$, và $f$ là một bội của $\mathbf{1}_S$.

Cho $H = \{0, d, \dots, N - d\}$ là nhóm con sinh bởi $S$. Khi đó $dk$ chia hết cho $N$ với mỗi $k \in T$, nên $|T| \le d$. Với $|S| \le |H| = \frac Nd$ và $|S| |T| = N$ ta được $S = H$.
:::

::: solution exr:uncp-benedicks
Cho $P = \{f \ne 0\}$ và $Q = \{\hat f \ne 0\}$. Với phần 1 thay $f(x)$ bằng $f(sx)$ với một $s$ lớn. Độ đo của $P$ bị chia cho $s$, và độ đo của $Q$ vẫn hữu hạn.

Với phần 2, $\int_0^1 \sum_k \mathbf{1}_Q(\xi + k) \, d\xi = m(Q) < \infty$. Vậy với hầu hết mọi $\xi$ chỉ có hữu hạn $k$ có $\hat f(\xi + k) \ne 0$. Cố định một $\xi$ như vậy. Hàm $f(x) e^{-2\pi i x \xi}$ có biến đổi $\hat f(\cdot + \xi)$. Theo @prop:psum-periodization-coefficients tuần hoàn hóa $p$ của nó khả tích trên $[0, 1]$ và có các hệ số Fourier $\hat f(\xi + k)$. Vậy $p$ hầu khắp nơi là một đa thức lượng giác, theo tính duy nhất của các hệ số Fourier. Tập các $x \in [0, 1)$ có $x + k \in P$ với một $k$ nào đó có độ đo nhiều nhất là $m(P) < 1$, và $p = 0$ ở ngoài nó. Một đa thức lượng giác khác $0$ có hữu hạn không điểm trong $[0, 1)$. Vậy $p = 0$, và $\hat f(\xi + k) = 0$ với mọi $k$. Điều này đúng với hầu hết mọi $\xi$, nên $\hat f = 0$ và $f = 0$ hầu khắp nơi (@cor:ftr-injective).
:::

::: solution exr:uncp-bernstein
Nếu $\hat f = 0$ ngoài $[-M, M]$, thì $|\xi^k \hat f| \le M^k |\hat f|$ hầu khắp nơi, và cận suy ra từ đó. Ngược lại, với $\delta > 0$,
$$ \int_{|\xi| \ge M + \delta} |\hat f(\xi)|^2 \, d\xi \le \frac{\lVert \xi^k \hat f \rVert^2}{(M + \delta)^{2k}} \le \Big( \frac{M}{M + \delta} \Big)^{2k} \lVert f \rVert^2 \to 0 \qquad (k \to \infty) . $$
Vậy $\hat f = 0$ hầu khắp nơi với $|\xi| \ge M + \delta$, với mọi $\delta > 0$. Áp dụng @lem:uncp-derivative nhiều lần, ta thấy điều kiện nói rằng $f$ có các đạo hàm mọi cấp trong $L^2(\mathbb{R})$, với $\lVert f^{(k)} \rVert \le (2\pi M)^k \lVert f \rVert$.
:::

::: solution exr:uncp-half-plane
Cho $\varepsilon > 0$ và $G(z) = F(z) e^{i(\tau + \varepsilon) z}$ trong nửa mặt phẳng trên. Trên $\mathbb{R}$, $|G| \le 1$. Tại $iy$, $y \ge 0$, @eq:uncp-type cho $|G(iy)| \le K_\varepsilon e^{(\tau + \varepsilon) y} e^{-(\tau + \varepsilon) y} = K_\varepsilon$. Ngoài ra $|G(z)| \le K_\varepsilon e^{(\tau + \varepsilon)|z|}$, và $1 < 2$. Vậy @prop:uncp-phragmen-lindelof với $\theta = \frac\pi2$ cho thấy $G$ bị chặn trong góc phần tư thứ nhất, và theo cùng cách ấy trong góc phần tư thứ hai. Bây giờ áp dụng nó trong nửa mặt phẳng, với $\theta = \pi$ và $\rho = 0$. Nó cho $|G| \le 1$, nên $|F(x + iy)| \le e^{(\tau + \varepsilon) y}$ với $y \ge 0$. Cho $\varepsilon \to 0$. Với $y < 0$ dùng $\overline{F(\bar z)}$.
:::

::: hint exr:uncp-hardy-polynomial
Như trong @eq:uncp-hardy-entire, $|F(\xi + i\eta)| \le K' (1 + |\eta|)^m e^{\pi \eta^2}$. Trong góc phần tư thứ nhất $|z + i| \ge \frac{1 + |z|}{\sqrt2}$. Áp dụng lập luận của @thm:uncp-hardy cho $e^{\pi z^2} F(z) (z + i)^{-m}$ ở đó, và cho các thương tương tự trong các góc phần tư khác. Vậy $e^{\pi z^2} F(z)$ là một hàm nguyên có độ tăng đa thức, tức là một đa thức bậc nhiều nhất $m$ (@prop:cif-polynomial-growth). Sau đó nghịch đảo phép biến đổi.
:::

::: hint exr:uncp-half-line
Nếu $\hat f = 0$ trên $(-\infty, 0)$, lấy $F(z) = \int_0^\infty \hat f(\xi) e^{2\pi i z \xi} \, d\xi$ và dùng định lý Plancherel trên mỗi đường thẳng $\operatorname{Im} z = y$. Ngược lại cho $F_y(x) = F(x + iy)$. Lấy tích phân $F(z) e^{-2\pi i z \xi}$ quanh một hình chữ nhật có các cạnh $y$ và $y'$. Vì $|F|^2$ khả tích trên dải ở giữa chúng, các cạnh đứng dần đến $0$ dọc theo một dãy hình chữ nhật. Điều này cho $\hat F_{y'}(\xi) = e^{-2\pi (y' - y)\xi} \hat F_y(\xi)$ với hầu hết mọi $\xi$. Cho $y \to 0$, rồi $y' \to \infty$. Cận của $\lVert F_{y'} \rVert$ nói gì về $\hat f$ trên $(-\infty, 0)$?
:::

::: solution exr:uncp-compute
Với $R = 20$ và $N = 10^5$ các tích là $0.0795775$, $0.1125395$, $0.087173$ và $0.238732$. Các tỉ số với cận là $1$, $\sqrt2$, $\sqrt{6/5} = 1.0954$ và $3$. Tỉ số cuối là trường hợp $n = 1$ của @exr:uncp-hermite-spread.
:::

::: solution exr:uncp-lean
Mathlib có điều này dưới tên `fourier_gaussian_pi`. Điều kiện `0 < b.re` làm cho hàm khả tích, và $b^{1/2}$ là căn chính.

```lean
import Mathlib.Analysis.SpecialFunctions.Gaussian.FourierTransform

open Complex Real FourierTransform

example {b : ℂ} (hb : 0 < b.re) :
    (𝓕 fun x : ℝ => cexp (-π * b * x ^ 2)) =
      fun ξ : ℝ => 1 / b ^ (1 / 2 : ℂ) * cexp (-π / b * ξ ^ 2) :=
  fourier_gaussian_pi hb
```
:::

---
title: Lời giải
source: content/N5-complex-analysis/11-entire/solutions.md
source_hash: "7991c298"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ent-products
1. Tích thứ nhất hội tụ theo @thm:ent-product-convergence. Tích thứ hai có $P_N = \prod_{n \le N} \frac{n}{n + 1} = \frac{1}{N + 1} \to 0$ mà không có thừa số nào bằng $0$, nên nó phân kỳ.
2. Trên $|z| \le r$, $\sum r/n^2 < \infty$, nên @thm:ent-product-holomorphic áp dụng được. Các không điểm là các điểm $-n^2$, tất cả đều đơn.
3. Theo @eq:ent-log-derivative, $\frac{F'}{F}(z) = \sum_{n \ge 1} \frac{2z}{z^2 - n^2}$ ngoài các số nguyên.
:::

::: answer chk:ent-sine
1. Vì $\sin \pi i = i \sinh \pi$, tích bằng $\frac{\sinh \pi}{\pi} \approx 3.676$.
2. Thay $z$ bởi $z/\pi$: $\sin z = z \prod_{n \ge 1} (1 - \frac{z^2}{n^2 \pi^2})$. Tại $z = 3\pi$ thừa số với $n = 3$ bằng $0$.
3. Sai số tương đối gần $x^2/N = 12.25/N$, nên $N \approx 12\,250$.
:::

::: answer chk:ent-weierstrass
1. Ở đây $E_1(w) = (1 - w) e^{w} = 1 - \frac{w^2}{2} - \frac{w^3}{3} - \cdots$ và $E_2(w) = (1 - w) e^{w + w^2/2}$.
2. Ta cần $\frac{2(p + 1)}{3} > 1$, nên $p = 1$.
3. Ở đây $m = 0$ và tích là rỗng, nên $f = e^{g}$ với một hàm nguyên $g$.
:::

::: answer chk:ent-mittag-leffler
1. Tổng $\sum_{n \ge 1} \frac{1}{(z - n)^2}$ thỏa yêu cầu. Nó hội tụ đều địa phương ngoài các cực điểm, bằng cách so sánh với $\sum 1/n^2$.
2. Với $|z| \le r$ và $n \ge 2r$, $|\frac{1}{z - n}| \ge \frac{2}{3n}$, và $\sum \frac{1}{n}$ phân kỳ. Các bình phương không vượt quá $\frac{4}{n^2}$.
3. Viết $\tan z = \frac{\sin z}{\cos z}$. Các cực điểm là các không điểm đơn $(k + \frac{1}{2})\pi$, $k \in \mathbb{Z}$, của $\cos z$.
:::

::: answer chk:ent-jensen
1. Vế trái là $\log |a| + \log \frac{r}{|a|} = \log r$. Trên đường tròn $|z - a| = \frac{1}{r} |r^2 - \bar a z|$, và hàm điều hòa $\log |r^2 - \bar a z|$ có trung bình $2 \log r$. Vậy vế phải là $\log r$.
2. Vì $n$ tăng, $n(r) \le \int_r^{er} \frac{n(t)}{t} \, dt \le \log M(er) - \log |f(0)| \le er$ theo @eq:ent-jensen-counting.
3. Trong việc chọn $R > r$ sao cho $g$ không có không điểm trên $D(0, R)$, để $\log |g|$ điều hòa gần đĩa đóng.
:::

::: answer chk:ent-order
1. Các cấp là $1$, $2$ và $2$. Với $\sin(z^2)$, $M(r) \le e^{r^2}$, và tại $z = re^{i\pi/4}$ môđun bằng $\sinh r^2$.
2. Các số mũ là $\frac{1}{2}$, $3$ và $0$.
3. Như trong chứng minh của @prop:ent-zero-count, $n(r) \log 2 \le \log M(2r) - \log |f(0)| \le 4r^2$.
:::

::: answer chk:ent-hadamard
1. Ở đây $m = 0$ và $p = 1$, và các thừa số ứng với $\pm a$ nhân lại thành $1 - z^2/a^2$. Như với hàm sin, $g = 0$, nên $\cos \pi z = \prod_{k \ge 1} \big( 1 - \frac{4z^2}{(2k - 1)^2} \big)$.
2. Khi đó $f = e^{g}$ với $\deg g \le 1$, có cấp $0$ hoặc $1$ (@exr:ent-noninteger-proof).
3. Đó là $f(z) = e^{az}$ với $a \ne 0$.
:::

::: answer chk:ent-blaschke
1. Ở đây $B(z) = e^{i\theta} z \frac{z - 1/2}{1 - z/2}$ với $B'(0) = -\frac{1}{2} e^{i\theta} > 0$, nên $B(z) = z \frac{1/2 - z}{1 - z/2}$.
2. Ánh xạ $B$ liên tục đều trên $|z| \le R$ với một $R > 1$ nào đó, và $|B| = 1$ trên đường tròn.
3. Có, vì $\sum 2^{-n} = 1 < \infty$: tích Blaschke @eq:ent-blaschke-infinite với các không điểm này.
:::

## Bài tập

::: solution exr:ent-products-converge
1. Viết $\frac{n^3 - 1}{n^3 + 1} = \frac{n - 1}{n + 1} \cdot \frac{n^2 + n + 1}{n^2 - n + 1}$. Vì $n^2 + n + 1 = (n + 1)^2 - (n + 1) + 1$, các phân số thứ hai triệt tiêu nhau theo kiểu dây chuyền:
$$ \prod_{n=2}^{N} \frac{n - 1}{n + 1} = \frac{1 \cdot 2}{N(N + 1)} , \qquad \prod_{n=2}^{N} \frac{n^2 + n + 1}{n^2 - n + 1} = \frac{N^2 + N + 1}{3} . $$
Tích của hai biểu thức này dần tới $\frac{2}{3}$.
2. Các môđun $|1 + i/n| = (1 + 1/n^2)^{1/2}$ có tích hội tụ. Các acgumen $\arctan(1/n)$ có tổng bằng $\infty$, vì $\arctan(1/n) \ge \frac{1}{2n}$. Vậy các tích riêng có môđun nằm giữa $1$ và $\sqrt{\sinh(\pi)/\pi}$ và quay quanh $0$ mà không có giới hạn. Tích phân kỳ.
3. Với $n = 2k$ và $2k + 1$, tích của hai thừa số là $1 + \frac{1}{\sqrt{2k}} - \frac{1}{\sqrt{2k + 1}} - \frac{1}{\sqrt{2k(2k + 1)}} = 1 - \frac{1}{2k} + O(k^{-3/2})$. Các số này nằm trong $(0, 1)$ với $k$ lớn, và tổng của $\frac{1}{2k}$ phân kỳ. Vậy các tích riêng dần tới $0$, và tích phân kỳ.
:::

::: solution exr:ent-zeros-order
1. Các không điểm là $2\pi i k$, $k \in \mathbb{Z}$, tất cả đều đơn, vì đạo hàm $e^{z}$ khác $0$. Cấp là $1$, và $\lambda = 1$.
2. Hàm $\sin w$ triệt tiêu tại $w = k\pi$. Vậy $\sin(z^2)$ có một không điểm cấp $2$ tại $0$, và các không điểm đơn tại $\pm \sqrt{k\pi}$ và $\pm i \sqrt{k\pi}$ với $k \ge 1$. Cấp là $2$ (@sec:ent-order). Tổng $\sum_k 4 (k\pi)^{-s/2}$ hội tụ đúng khi $s > 2$, nên $\lambda = 2$.
3. Hàm $\cosh \sqrt{z} = \cos(i\sqrt{z})$ triệt tiêu khi $i \sqrt{z} = \pm(k - \frac{1}{2})\pi$, tức là tại $z = -((k - \frac{1}{2})\pi)^2$. Các không điểm là đơn, cấp là $\frac{1}{2}$ như với $\cos \sqrt{z}$, và $\lambda = \frac{1}{2}$.
4. Các không điểm là $2^n$, đơn, và $\lambda = 0$. Trên $|z| = r$, $|1 - z/2^n| \le 1 + r/2^n$. Với các $n$ mà $2^n \le r$, có không quá $\log_2 r + 1$ giá trị như vậy, $\log(1 + r/2^n) \le \log 2r$. Với các $n$ còn lại, $\log(1 + r/2^n) \le r/2^n$, và tổng của chúng không quá $2$. Vậy $\log M(r) \le (\log_2 r + 1) \log 2r + 2 \le C (\log r)^2$, và cấp là $0$.
:::

::: solution exr:ent-jensen-polynomial
Ở đây $p = (z - 1)(z - 2)$ và $p(0) = 2$. Với $r = \frac{3}{2}$, vế trái của @eq:ent-jensen là $\log 2 + \log \frac{3}{2} = \log 3$. Vế phải là trung bình của $\log |z - 1|$ cộng trung bình của $\log |z - 2|$, bằng $\log \frac{3}{2} + \log 2 = \log 3$. Với $r = 3$ cả hai không điểm đều ở bên trong, và hai vế là $\log 2 + \log 3 + \log \frac{3}{2} = \log 9$ và $\log 3 + \log 3 = \log 9$.

Sự kiện: với $|a| > r$, hàm $z - a$ không có không điểm trong đĩa đóng, và @eq:ent-jensen cho trung bình $\log |a|$. Với $0 < |a| < r$ nó cho $\log |a| + \log \frac{r}{|a|} = \log r$. Với $a = 0$, $\log |z| = \log r$ trên đường tròn.
:::

::: solution exr:ent-dyadic
Tích hội tụ trên $\mathbb{D}$ vì $\sum |z|^{2^n} < \infty$. Bằng quy nạp, $(1 - z) \prod_{n = 0}^{N - 1} (1 + z^{2^n}) = 1 - z^{2^N}$: nhân $1 - z^{2^{N}}$ với $1 + z^{2^{N}}$. Khi $N \to \infty$, $z^{2^N} \to 0$. Khai triển tích riêng cho $\sum z^{k}$ trên các $k$ là tổng của các lũy thừa phân biệt $2^n$ với $n < N$. Công thức nói rằng mỗi $k \ge 0$ là một tổng như vậy theo đúng một cách: mỗi số nguyên có một biểu diễn nhị phân.
:::

::: solution exr:ent-cos-product
1. Theo @eq:ent-sine-product với $2z$, $\sin 2\pi z = 2\pi z \prod_{m \ge 1} (1 - 4z^2/m^2)$. Lấy tích riêng tới $m = 2N$, và tách nó thành phần chẵn $m = 2k$, cho các thừa số $1 - z^2/k^2$, và phần lẻ $m = 2k - 1$. Khi $N \to \infty$, phần chẵn dần tới $\frac{\sin \pi z}{\pi z}$. Vậy với $z$ không nguyên, phần lẻ dần tới $\frac{\sin 2\pi z}{2 \sin \pi z} = \cos \pi z$. Tại các số nguyên cả hai vế đều liên tục, theo @thm:ent-product-holomorphic.
2. Hệ số của $z^2$ ở vế phải là $-4 \sum_k \frac{1}{(2k - 1)^2}$, như với hàm sin trong @sec:ent-sine. Ở vế trái nó là $-\frac{\pi^2}{2}$. Vậy tổng bằng $\frac{\pi^2}{8}$.
3. Theo @eq:ent-log-derivative, $-\pi \tan \pi z = \sum_k \frac{-8z/(2k - 1)^2}{1 - 4z^2/(2k - 1)^2}$. Vậy $\pi \tan \pi z = \sum_{k \ge 1} \frac{8z}{(2k - 1)^2 - 4z^2}$.
:::

::: solution exr:ent-order-sum-product
1. Cho $\lambda > \max(\rho_f, \rho_g)$ và $\rho_f, \rho_g < \mu < \lambda$. Với $r$ lớn, $M_{fg}(r) \le M_f(r) M_g(r) \le e^{2r^{\mu}} \le e^{r^{\lambda}}$, và $M_{f + g}(r) \le 2e^{r^{\mu}} \le e^{r^{\lambda}}$.
2. Cho $\rho_f > \rho_g$. Khi đó $f = (f + g) + (-g)$, và phần 1 cho $\rho_f \le \max(\rho_{f+g}, \rho_g)$. Vì $\rho_f > \rho_g$, điều này có nghĩa là $\rho_{f + g} \ge \rho_f$. Cùng với phần 1, $\rho_{f+g} = \rho_f$.
3. Theo các ước lượng Cauchy (@thm:cif-estimates) trên đường tròn bán kính $1$ tâm $z$, $|f'(z)| \le M_f(r + 1)$ với $|z| = r$. Vì $e^{(r + 1)^{\mu}} \le e^{r^{\lambda}}$ với $\mu < \lambda$ và $r$ lớn, $f'$ có cấp không quá $\rho_f$. Ngược lại $|f(z)| \le |f(0)| + r M_{f'}(r)$, nên $f$ có cấp không quá $\rho_{f'}$.
4. Lấy $f = e^{z}$ và $g = 1 - e^{z}$. Khi đó $f + g = 1$ có cấp $0$.
:::

::: solution exr:ent-blaschke-two
1. Ở đây $B(z) = e^{i\theta} \frac{(z - 1/2)(z + 1/2)}{(1 - z/2)(1 + z/2)} = e^{i\theta} \frac{z^2 - 1/4}{1 - z^2/4}$. Tại $0$ giá trị là $-\frac{1}{4} e^{i\theta}$, nên $e^{i\theta} = -1$ và $B(z) = \frac{1/4 - z^2}{1 - z^2/4}$.
2. Ta có $B(z) = \varphi(z^2)$ với $\varphi(w) = \frac{1/4 - w}{1 - w/4} = -\varphi_{1/4}(w)$, một tự đẳng cấu của đĩa.
3. Đạo hàm là $B'(z) = 2z \varphi'(z^2)$, và $\varphi'$ không có không điểm. Vậy $B' = 0$ chỉ tại $z = 0$. Mỗi $w \ne \frac{1}{4}$ trong $\mathbb{D}$ được nhận tại hai điểm $\pm z$, và $w = \frac{1}{4}$ chỉ tại $0$, như một giá trị kép. Trong cả hai trường hợp, số lần đếm theo cấp là $2$.
:::

::: solution exr:ent-sinh-product
1. Như trong @chk:ent-sine, $\prod (1 + 1/n^2) = \frac{\sinh \pi}{\pi} \approx 3.676$.
2. Với $z = ix$, $\sinh \pi x = \pi x \prod (1 + x^2/n^2)$ với $x$ thực, với các thừa số dương khi $x > 0$. Lấy lôgarit và lấy đạo hàm từng số hạng, như trong @eq:ent-log-derivative: $\pi \coth \pi x = \frac{1}{x} + \sum_n \frac{2x}{n^2 + x^2}$. Vậy
$$ \sum_{n \ge 1} \frac{1}{n^2 + x^2} = \frac{\pi x \coth \pi x - 1}{2x^2} . $$
3. Vì $\pi x \coth \pi x = 1 + \frac{\pi^2 x^2}{3} + O(x^4)$, giới hạn là $\frac{\pi^2}{6} = \sum 1/n^2$. Chuỗi hội tụ đều theo $x$, nên có thể lấy giới hạn từng số hạng, và điều này cho một chứng minh thứ ba của @prop:res-basel.
:::

::: solution exr:ent-gamma-preview
1. Các thừa số là $E_1(-z/n)$. Vì $\sum 1/n^2 < \infty$, @thm:ent-weierstrass với $p_n = 1$ áp dụng được. Vì $\sum 1/n = \infty$, giống là $1$. Các không điểm là $0$ và $-n$, tất cả đều đơn.
2. Ta có $G(z) G(-z) = -z^2 \prod (1 + z/n)(1 - z/n) e^{-z/n} e^{z/n} = -z^2 \prod (1 - z^2/n^2) = -\frac{z \sin \pi z}{\pi}$.
3. Các không điểm của $G(z - 1)$ là các điểm với $z - 1 \in \{0, -1, -2, \dots\}$, tức là $1, 0, -1, \dots$, tất cả đều đơn. Hàm $(z - 1) G(z)$ có cùng các không điểm đơn này. Vậy thương có các kỳ dị khử được và không có không điểm.
:::

::: solution exr:ent-compute-sine
1. Các sai số $|P_N(z) - \sin \pi z|$ là:

| $z$ | $N = 10$ | $N = 100$ | $N = 1000$ | $N = 10^4$ |
|---|---|---|---|---|
| $0.5$ | $0.0241$ | $0.00249$ | $2.50 \cdot 10^{-4}$ | $2.50 \cdot 10^{-5}$ |
| $2.5$ | $0.823$ | $0.0642$ | $0.00627$ | $6.25 \cdot 10^{-4}$ |
| $0.5 + i$ | $1.33$ | $0.144$ | $0.0145$ | $0.00145$ |

2. Ở đây $|\sin \pi z|$ bằng $1$, $1$ và $\cosh \pi = 11.59$. Vậy $N$ nhân với sai số tương đối bằng $0.25$, $6.25$ và $1.25$ với $N = 10^4$, chính là các giá trị của $|z|^2$.
3. Với thừa số $e^{-z^2/N}$, các sai số với $N = 100$, $1000$ và $10^4$ trở thành $1.24 \cdot 10^{-5}$, $1.25 \cdot 10^{-7}$ và $1.25 \cdot 10^{-9}$ tại $z = 0.5$, và $7.2 \cdot 10^{-4}$, $7.2 \cdot 10^{-6}$ và $7.2 \cdot 10^{-8}$ tại $z = 0.5 + i$. Chúng giảm như $N^{-2}$ thay vì $N^{-1}$. Lý do là $\sum_{n > N} n^{-2} = \frac{1}{N} - \frac{1}{2N^2} + O(N^{-3})$.
:::

::: solution exr:ent-lean-euler
Khẳng định thứ nhất là định lý của Mathlib. Với khẳng định thứ hai, viết lại $\pi \cdot \frac{1}{2}$ thành số thực $\pi/2$ và dùng $\sin(\pi/2) = 1$. Tệp đã được kiểm tra bằng `lake env lean` với phiên bản Mathlib của kế hoạch.

```lean
import Mathlib

open Filter Topology

/-- Euler's product for the sine, as Mathlib states it. -/
example (z : ℂ) :
    Tendsto (fun n : ℕ => Real.pi * z * ∏ j ∈ Finset.range n, (1 - z ^ 2 / ((j : ℂ) + 1) ^ 2))
      atTop (𝓝 (Complex.sin (Real.pi * z))) :=
  Complex.tendsto_euler_sin_prod z

/-- At z = 1/2 the partial products tend to sin (π/2) = 1. -/
example :
    Tendsto (fun n : ℕ => Real.pi * (1 / 2 : ℂ) *
        ∏ j ∈ Finset.range n, (1 - (1 / 2 : ℂ) ^ 2 / ((j : ℂ) + 1) ^ 2))
      atTop (𝓝 1) := by
  have h := Complex.tendsto_euler_sin_prod (1 / 2 : ℂ)
  have hs : Complex.sin (Real.pi * (1 / 2 : ℂ)) = 1 := by
    rw [show (Real.pi : ℂ) * (1 / 2 : ℂ) = (Real.pi / 2 : ℝ) by push_cast; ring]
    rw [← Complex.ofReal_sin, Real.sin_pi_div_two]
    simp
  rwa [hs] at h
```
:::

::: solution exr:ent-weierstrass-proof
1. Với $|z| \le r$, $\sum_n (r/|a_n|)^{p + 1} = r^{p + 1} \sum_n |a_n|^{-(p + 1)} < \infty$.
2. Với mỗi $k$, $(\log(n + 1))^{-k} \ge \frac{1}{n}$ với $n$ lớn, nên $\sum (r/\log(n + 1))^{k}$ phân kỳ với $r = 1$. Với $p_n = n - 1$, một khi $\log(n + 1) \ge 2r$ thì số hạng là $(r/\log(n + 1))^{n} \le 2^{-n}$.
3. Liệt kê điểm $\sqrt{n}$ đúng $n$ lần. Khi đó tổng $\sum$ trên danh sách của $|a|^{-(p + 1)}$ là $\sum_n n \cdot n^{-(p + 1)/2}$, hội tụ khi $\frac{p + 1}{2} - 1 > 1$, tức là $p \ge 4$. Vậy $\prod_{n \ge 1} E_4(z/\sqrt{n})^{n}$ là một hàm như vậy.
:::

::: solution exr:ent-mittag-leffler-proof
1. Các điểm với $\max(|m|, |n|) = k$ nằm trên biên của một hình vuông, và có $8k$ điểm như vậy, với $k \le |\omega| \le \sqrt{2} k$. Vậy $\sum_{\omega \ne 0} |\omega|^{-s}$ nằm giữa $\sum_k 8k (\sqrt{2} k)^{-s}$ và $\sum_k 8k \cdot k^{-s}$. Cả hai hội tụ đúng khi $s > 2$.
2. Với $|z| \le r$ và $|\omega| \ge 2r$,
$$ \Big| \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \Big| = \frac{|z| \, |2\omega - z|}{|\omega|^2 |z - \omega|^2} \le \frac{r \cdot 3|\omega|}{|\omega|^2 \cdot |\omega|^2/4} = \frac{12 r}{|\omega|^3} . $$
Theo phần 1 với $s = 3$ và tiêu chuẩn M, chuỗi hội tụ đều trên $|z| \le r$ sau khi bỏ đi hữu hạn số hạng, như trong chứng minh của @thm:ent-mittag-leffler. Đa thức $q$ ứng với cực điểm $\omega$ là hằng số $\frac{1}{\omega^2}$, số hạng Taylor đầu tiên của $\frac{1}{(z - \omega)^2}$ tại $0$. Chương 13 nghiên cứu hàm này.
3. Với $z$ cố định và $|\omega|$ lớn, $|z - \omega| \le 2|\omega|$, nên $\frac{1}{|z - \omega|^2} \ge \frac{1}{4|\omega|^2}$, và $\sum |\omega|^{-2} = \infty$ theo phần 1.
:::

::: solution exr:ent-jensen-proof
1. Với $r < 1$ hàm $1 - z$ không có không điểm trong $\bar D(0, r)$, nên @eq:ent-jensen cho $\int_0^{2\pi} \log |1 - re^{it}| \, dt = 0$. Với $\frac{1}{2} \le r \le 1$, $|1 - re^{it}|^2 = (1 - r)^2 + 4r \sin^2 \frac{t}{2} \ge 2 \sin^2 \frac{t}{2}$, và $|1 - re^{it}| \le 2$. Vậy $|\log |1 - re^{it}|| \le \log 2 + |\log(\sqrt{2} |\sin \frac{t}{2}|)|$, một hàm khả tích. Theo định lý hội tụ bị chặn, tích phân tại $r = 1$ bằng $0$.
2. Cho $b_1, \dots, b_k$ là các không điểm trên đường tròn, và $f = g \prod_j (z - b_j)$. Áp dụng @eq:ent-jensen cho $g$. Theo phần 1, sau khi đổi tỉ lệ, trung bình của $\log |re^{it} - b_j|$ là $\log r = \log |b_j|$. Vậy việc cộng thêm $\sum_j \log |z - b_j|$ cộng $k \log r$ vào cả hai vế, và các không điểm $b_j$ thêm các số hạng $\log(r/|b_j|) = 0$.
3. Viết $f(z) = c \prod_k (z - a_k)$. Trung bình của $\log |f|$ là $\log |c| + \sum_k \log \max(r, |a_k|)$, theo sự kiện của @exr:ent-jensen-polynomial, mà phần 1 mở rộng cho $|a_k| = r$. Giá trị $\log |f(0)|$ là $\log |c| + \sum_k \log |a_k|$. Hiệu của chúng là $\sum_{|a_k| < r} \log \frac{r}{|a_k|}$.
:::

::: solution exr:ent-noninteger-proof
1. Cho $g(z) = c z^d + \cdots$ với $c \ne 0$, và $d \ge 1$. Trên $|z| = r$, $|P e^{g}| \le C r^k e^{|c| r^d + C r^{d-1}}$, nên cấp không quá $d$. Viết $c = |c| e^{i\alpha}$ và lấy $z = re^{-i\alpha/d}$. Khi đó $\operatorname{Re} g(z) \ge |c| r^d - C r^{d - 1}$ và $|P(z)| \ge \delta > 0$ với $r$ lớn. Vậy $M(r) \ge \delta e^{|c| r^d/2}$, và cấp ít nhất là $d$. Với $d = 0$ hàm là một đa thức, có cấp $0$.
2. Cho $f$ có hữu hạn không điểm. Trong @eq:ent-hadamard tích là hữu hạn, và mỗi $E_p(z/a_n)$ là $1 - z/a_n$ nhân với $e$ mũ một đa thức bậc không quá $p$. Vậy $f = P e^{h}$ với một đa thức $P$ và một đa thức $h$. Theo phần 1, cấp của $f$ là $\deg h$, một số nguyên. Với $w \in \mathbb{C}$, $f - w$ có cùng cấp $\rho$ theo @exr:ent-order-sum-product, vì một hằng số có cấp $0 < \rho$. Vậy $f - w$ có vô hạn không điểm.
3. Phương trình $\cos w = 2$ đúng khi và chỉ khi $w = \pm i \operatorname{arccosh} 2 + 2\pi k$ với $k \in \mathbb{Z}$, và $\operatorname{arccosh} 2 = \log(2 + \sqrt{3}) \approx 1.317$. Vì $\cos \sqrt{z}$ chỉ phụ thuộc vào $z = w^2$, các nghiệm là $z_k = (2\pi k + 1.317 i)^2$ với $k \in \mathbb{Z}$, một nghiệm cho mỗi $k$. Có vô hạn nghiệm, như @cor:ent-noninteger-order khẳng định.
:::

::: solution exr:ent-hadamard-borel
1. Trước hết cho $g(0) = 0$ và $A = A(R)$. Trung bình của $\operatorname{Re} g$ trên $|z| = R$ bằng $0$, nên $A \ge 0$, và $A = 0$ chỉ khi $g = 0$. Cho $A > 0$. Ở nơi $\operatorname{Re} g \le A$, điểm $g$ gần $0$ ít nhất bằng gần $2A$, nên $h = g/(2A - g)$ ánh xạ $D(0, R)$ vào $\bar{\mathbb{D}}$, với $h(0) = 0$. Theo bổ đề Schwarz (@thm:conf-schwarz-lemma) trên $D(0, R)$, $|h(z)| \le r/R$ với $|z| = r$. Khi đó $g = 2Ah/(1 + h)$ cho $|g| \le \frac{2A r/R}{1 - r/R} = \frac{2Ar}{R - r}$. Với $g$ tổng quát, áp dụng điều này cho $g - g(0)$, có phần thực không quá $A + |g(0)|$ trên $|z| = R$. Điều này cho $|g| \le \frac{2r(A + |g(0)|)}{R - r} + |g(0)|$, chính là cận cần tìm.
2. Tóm lược: $|E_p(w)| \ge e^{-c|w|^{p+1}}$ với $|w| \le \frac{1}{2}$, và $|E_p(w)| \ge |1 - w| e^{-c|w|^{p}}$ với $|w| \ge \frac{1}{2}$. Tách tích thành các không điểm với $|a_n| \le 2r$ và các không điểm còn lại. Bên ngoài các đĩa $D(a_n, |a_n|^{-(\rho + \varepsilon)})$, $|1 - z/a_n| \ge |a_n|^{-1 - \rho - \varepsilon}$. Bán kính của các đĩa này có tổng hữu hạn, nên tồn tại các đường tròn $|z| = r$ tránh chúng với một dãy $r \to \infty$. Gộp các cận cùng với @prop:ent-zero-count cho $\log |P| \ge -r^{\rho + 2\varepsilon}$ trên các đường tròn này.
3. Thương $f/P$ là hàm nguyên không có không điểm, nên $f/P = e^{g}$. Trên các đường tròn của phần 2, $\operatorname{Re} g = \log |f| - \log |P| \le 2r^{\rho + 2\varepsilon}$. Theo nguyên lý cực đại cho hàm điều hòa $\operatorname{Re} g$, cùng cận đó đúng trên đĩa. Phần 1 với $R = 2r$ cho $|g(z)| \le C r^{\rho + 2\varepsilon}$ trên $|z| = r$. Theo các ước lượng Cauchy, hệ số Taylor $c_k$ của $g$ thỏa $|c_k| \le C r^{\rho + 2\varepsilon - k} \to 0$ với $k > \rho + 2\varepsilon$. Với $\rho + 2\varepsilon < p + 1$ điều này cho $\deg g \le p$.
:::

::: solution exr:ent-quotient-region
1. Nếu không, tồn tại $\delta > 0$ và vô hạn $n$ với $\operatorname{dist}(b_n, \mathbb{C} \setminus U) \ge \delta$. Các $b_n$ này nằm trong tập các điểm của $\bar U$ có khoảng cách ít nhất $\delta$ tới $\mathbb{C} \setminus U$. Tập này compact, vì $U$ bị chặn, và nằm trong $U$. Vậy các cực điểm sẽ có một điểm giới hạn trong $U$, điều không thể xảy ra.
2. Cho $K \subseteq U$ compact và $\eta = \operatorname{dist}(K, \mathbb{C} \setminus U) > 0$. Với $n$ lớn, $|b_n - c_n| \le \eta/2$, và với $z \in K$, $|z - c_n| \ge \eta$. Vậy $w_n = \frac{b_n - c_n}{z - c_n}$ thỏa $|w_n| \le \frac{1}{2}$, và $|1 - E_n(w_n)| \le 2^{-n-1}$ theo @prop:ent-elementary-bound. Mỗi thừa số chỉnh hình trên $U$, vì $c_n \notin U$. Theo @thm:ent-product-holomorphic tích hội tụ đều địa phương trên $U$. Thừa số thứ $n$ triệt tiêu khi $w_n = 1$, tức là tại $z = b_n$, và không điểm này là đơn.
3. Cho $h$ là tích và $g = fh$. Như trong chứng minh của @thm:ent-quotient, $g$ có các kỳ dị khử được tại các cực điểm của $f$, nên $g$ chỉnh hình trên $U$ và $f = g/h$.
:::

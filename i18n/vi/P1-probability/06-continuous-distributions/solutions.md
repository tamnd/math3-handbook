---
title: Lời giải
source: content/P1-probability/06-continuous-distributions/solutions.md
source_hash: "9253248b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cl-uniform
1. Biến cố $\lvert E \rvert > 0.4$ là hợp của hai khoảng có độ dài 0.1. Theo @prop:cl-uniform-facts, xác suất của nó là $0.2$. Độ lệch chuẩn là $1/\sqrt{12} \approx 0.289$ xu.
2. Thời gian chờ $W$ có phân phối $\operatorname{Unif}(0, 15)$. Vậy $\mathbb{P}(W > 10) = \frac{5}{15} = \frac13$, và thời gian chờ trung bình là 7.5 phút.
3. $\mathbb{E}[X^3] = \int_0^2 \frac{x^3}{2} \, dx = 2$. Ánh xạ $x \mapsto 1 - x/2$ là affine và giảm, và nó biến $(0, 2)$ lên $(0, 1)$. Theo @thm:density-transform, $1 - X/2$ có mật độ $2 \cdot \frac12 = 1$ trên $(0, 1)$, nên nó có phân phối $\operatorname{Unif}(0, 1)$.
:::

::: answer chk:cl-exponential
1. $\mathbb{P}(X > 1) = e^{-2} \approx 0.135$, $\mathbb{P}(1 < X \le 2) = e^{-2} - e^{-4} \approx 0.117$, và trung vị là $\ln 2 / 2 \approx 0.347$.
2. Cường độ là $\frac14$ mỗi năm. Theo @thm:exponential-memoryless, xác suất cần tìm là $\mathbb{P}(X > 2) = e^{-1/2} \approx 0.607$. 3 năm hoạt động trước đó không ảnh hưởng gì.
3. Các cường độ là $0.1$, $0.05$ và $0.05$ mỗi ngày. Theo @prop:cl-exponential-minimum, lần hỏng đầu tiên có phân phối $\operatorname{Exp}(0.2)$, với kỳ vọng 5 ngày.
:::

::: answer chk:cl-normal
1. Ở đây $\sigma = 2$. Vậy $\mathbb{P}(X \le 13) = \Phi(1.5) \approx 0.9332$, $\mathbb{P}(8 < X \le 12) = 2\Phi(1) - 1 \approx 0.6826$, và $\mathbb{P}(X > 6) = 1 - \Phi(-2) = \Phi(2) \approx 0.9772$.
2. Theo @thm:normal-affine, $3 - 2Z \sim \mathcal{N}(3, 4)$. Phương trình $2\Phi(c) - 1 = 0.95$ cho $\Phi(c) = 0.975$, nên $c \approx 1.96$.
3. Từ $n = 16$ đến $n = 128$, số đoạn chia nhân đôi ba lần. Mỗi lần nhân đôi chia sai số cho khoảng $2^4 = 16$, vì sai số xấp xỉ một hằng số nhân với $h^4$. Vậy sai số vào khoảng $5.5 \cdot 10^{-7} / 4096 \approx 1.3 \cdot 10^{-10}$.
:::

::: answer chk:cl-gamma-beta
1. $\mathbb{E}[X] = \frac42 = 2$ và $\operatorname{Var}(X) = \frac44 = 1$. Theo @thm:gamma-mean-variance với $s = -1$, $\mathbb{E}[1/X] = \frac{\Gamma(3)}{\Gamma(4)} \cdot 2 = \frac{2 \cdot 2}{6} = \frac23$.
2. Theo @prop:cl-beta-function, $\mathrm{B}(2, 3) = \frac{1! \, 2!}{4!} = \frac{1}{12}$. Vậy mật độ là $12 x (1 - x)^2$ trên $(0, 1)$. Kỳ vọng là $\frac25$. Đạo hàm $12(1 - x)(1 - 3x)$ triệt tiêu tại $x = \frac13$, nên giá trị lớn nhất là $f(\frac13) = 12 \cdot \frac13 \cdot \frac49 = \frac{16}{9} \approx 1.78$.
3. Giá trị lớn nhất $M$ có hàm phân phối $x^{10}$ trên $[0, 1]$, nên $M \sim \operatorname{Beta}(10, 1)$. Khi đó $\mathbb{P}(M < 0.8) = 0.8^{10} \approx 0.107$.
:::

::: answer chk:cl-normal-functions
1. $\mathbb{E}[V] = 4$ và $\operatorname{Var}(V) = 8$. Phân phối $\chi^2(4)$ là $\operatorname{Gamma}(2, \frac12)$, với mật độ $\frac14 x e^{-x/2}$. Tích phân từng phần cho $\mathbb{P}(V > 4) = e^{-2}(1 + 2) = 3e^{-2} \approx 0.406$.
2. Theo @prop:cl-cauchy-tangent, $F(x) = \frac14$ nghĩa là $\arctan\big( (x - 1)/2 \big) = -\frac\pi4$, nên $x = -1$. Tương tự, tứ phân vị trên là $3$. Vậy $\mathbb{P}(X > 3) = \frac14$.
3. $Y = e^X$ với $X \sim \mathcal{N}(0, 1)$. Vậy $\mathbb{P}(Y \le 1) = \mathbb{P}(X \le 0) = \frac12$, và $\mathbb{P}(Y > e^2) = \mathbb{P}(X > 2) = 1 - \Phi(2) \approx 0.0228$.
:::

::: answer chk:cl-sampling
1. $-1 + 4U$ có phân phối $\operatorname{Unif}(-1, 3)$, theo @prop:cl-uniform-facts. Công thức $-2 \ln(1 - U)$ cho $\operatorname{Exp}(\frac12)$, và $-2 \ln U$ cũng vậy.
2. Hàm phân phối là $F(x) = x^2$ trên $[0, 1]$, nên $F^{-1}(u) = \sqrt u$. Với $U = 0.25$, mẫu là $0.5$.
3. Phương sai 9 cho $\sigma = 3$. Vậy lấy $10 + 3 Z$, trong đó $Z$ là kết quả của `Normal`. Theo @thm:normal-affine, biến này có phân phối $\mathcal{N}(10, 9)$.
:::

## Bài tập

::: solution exr:cl-normal-table
1. $\mathbb{P}(X > 130) = 1 - \Phi(2) \approx 0.0228$.
2. $\mathbb{P}(85 < X \le 115) = 2\Phi(1) - 1 \approx 0.6826$.
3. $\mathbb{P}(X \le 92.5) = \Phi(-0.5) = 1 - 0.6915 = 0.3085$.
4. $\Phi(1.645) = 0.95$, nên điểm số cần tìm là $100 + 15 \cdot 1.645 \approx 124.7$.
:::

::: solution exr:cl-exponential-waits
1. $\lambda = \frac15 = 0.2$ mỗi phút.
2. $\mathbb{P}(W > 10) = e^{-2} \approx 0.135$ và $\mathbb{P}(W \le 1) = 1 - e^{-0.2} \approx 0.181$.
3. Theo @thm:exponential-memoryless, xác suất cần tìm là $\mathbb{P}(W \ge 5) = e^{-1} \approx 0.368$. 8 phút đã chờ không làm thay đổi nó.
:::

::: solution exr:cl-uniform-basics
1. $f(x) = \frac16$ với $2 \le x \le 8$ và $f(x) = 0$ trong các trường hợp khác. $F(x) = 0$ với $x < 2$, $F(x) = (x - 2)/6$ với $2 \le x \le 8$, và $F(x) = 1$ với $x > 8$.
2. $\mathbb{P}(3 < X \le 5) = \frac26 = \frac13$. Kỳ vọng là 5, và phương sai là $\frac{36}{12} = 3$.
3. $\mathbb{P}(X > 5 \mid X > 3) = \frac{3/6}{5/6} = \frac35$, trong khi $\mathbb{P}(X > 4) = \frac46 = \frac23$. Hai giá trị khác nhau. Đầu mút 8 đến gần hơn khi thời gian trôi qua, nên phân phối đều có trí nhớ.
:::

::: solution exr:cl-gamma-beta-values
1. $\Gamma(5) = 4! = 24$, và $\Gamma(\frac52) = \frac32 \cdot \frac12 \cdot \Gamma(\frac12) = \frac{3\sqrt\pi}{4} \approx 1.329$.
2. $\mathrm{B}(3, 3) = \frac{2! \, 2!}{5!} = \frac{4}{120} = \frac{1}{30}$. Ngoài ra $\Gamma(3)\Gamma(3)/\Gamma(6) = 4/120$.
3. Với phân phối gamma, kỳ vọng là $3 / \frac12 = 6$ và phương sai là $3 / \frac14 = 12$. Với phân phối beta, kỳ vọng là $\frac12$ và phương sai là $\frac{9}{36 \cdot 7} = \frac{1}{28}$.
:::

::: solution exr:cl-normal-moments
1. Mọi mômen đều tồn tại, vì $\lvert t \rvert^k \varphi(t) \le C_k e^{-t^2/4}$ với một hằng số $C_k$. Viết $t^{n+2} \varphi(t) = t^{n+1} \cdot \big( -\varphi'(t) \big)$ và tích phân từng phần trên $[-b, b]$. Các số hạng biên $\mp b^{n+1} \varphi(b)$ tiến tới 0 khi $b \to \infty$, và tích phân còn lại là $(n + 1) \int_{-b}^{b} t^n \varphi(t) \, dt$. Vậy $\mathbb{E}[Z^{n+2}] = (n + 1) \, \mathbb{E}[Z^n]$.
2. $\mathbb{E}[Z^3] = 2 \, \mathbb{E}[Z] = 0$ và $\mathbb{E}[Z^4] = 3 \, \mathbb{E}[Z^2] = 3$. Theo quy nạp, $\mathbb{E}[Z^{2m}] = (2m - 1)(2m - 3) \cdots 3 \cdot 1 = \frac{(2m)!}{2^m \, m!}$.
3. $\mathbb{E}[\lvert Z \rvert] = 2 \int_0^\infty t \varphi(t) \, dt = 2 \big[ -\varphi(t) \big]_0^\infty = 2\varphi(0) = \sqrt{2/\pi} \approx 0.798$.
:::

::: solution exr:cl-exponential-min-max
1. $\min(X, Y) \sim \operatorname{Exp}(2\lambda)$, theo @prop:cl-exponential-minimum.
2. $M \le t$ khi và chỉ khi $X \le t$ và $Y \le t$. Do tính độc lập, $F_M(t) = (1 - e^{-\lambda t})^2$ với $t \ge 0$, và $F_M(t) = 0$ với $t < 0$.
3. $\mathbb{E}[M] = \int_0^\infty \big( 1 - (1 - e^{-\lambda t})^2 \big) \, dt = \int_0^\infty (2 e^{-\lambda t} - e^{-2\lambda t}) \, dt = \frac2\lambda - \frac{1}{2\lambda} = \frac{3}{2\lambda}$.
4. Với $\lambda = \frac{1}{1000}$, kỳ vọng là 1500 giờ. Xác suất để cả hai bóng vẫn sáng sau 1000 giờ là $e^{-1} \cdot e^{-1} = e^{-2} \approx 0.135$.
:::

::: solution exr:cl-geometric-rounding
1. Với số nguyên $n \ge 0$, $\lceil T \rceil > n$ khi và chỉ khi $T > n$. Vậy $\mathbb{P}(N > n) = e^{-\lambda n} = q^n$ với $q = e^{-\lambda}$. Ngoài ra $N \ge 1$ với xác suất 1, vì $\mathbb{P}(T = 0) = 0$. Khi đó $\mathbb{P}(N = n) = q^{n-1} - q^n = q^{n-1}(1 - q)$ với $n \ge 1$, đó là $\operatorname{Geom}(1 - e^{-\lambda})$.
2. $\mathbb{E}[N] = \frac{1}{1 - e^{-\lambda}}$. Khi đó
$$ \mathbb{E}[N] - \mathbb{E}[T] = \frac{\lambda - 1 + e^{-\lambda}}{\lambda (1 - e^{-\lambda})} = \frac{\lambda^2/2 - \lambda^3/6 + \cdots}{\lambda^2 - \lambda^3/2 + \cdots} \to \frac12 . $$
Làm tròn lên cộng thêm trung bình khoảng nửa đơn vị, khi đơn vị nhỏ so với kỳ vọng.
3. $\lambda = 0.1$, nên $\mathbb{P}(N = 1) = 1 - e^{-0.1} \approx 0.0952$.
:::

::: solution exr:cl-lognormal
1. $\exp$ tăng ngặt, nên $\mathbb{P}(Y \le e^\mu) = \mathbb{P}(X \le \mu) = \frac12$. Hàm phân phối của $Y$ liên tục và tăng ngặt trên $(0, \infty)$, nên $e^\mu$ là trung vị duy nhất.
2. Theo @thm:lotus, $\mathbb{E}[e^{sX}] = \int e^{sx} \frac{1}{\sigma\sqrt{2\pi}} e^{-(x - \mu)^2/(2\sigma^2)} \, dx$. Số mũ là
$$ sx - \frac{(x - \mu)^2}{2\sigma^2} = -\frac{(x - \mu - s\sigma^2)^2}{2\sigma^2} + s\mu + \frac{s^2 \sigma^2}{2} . $$
Phần còn lại dưới dấu tích phân là mật độ của $\mathcal{N}(\mu + s\sigma^2, \sigma^2)$, có tích phân bằng 1 theo @thm:normal-density-integrates.
3. Với $s = 1$ và $s = 2$: $\mathbb{E}[Y] = e^{\mu + \sigma^2/2}$ và $\mathbb{E}[Y^2] = e^{2\mu + 2\sigma^2}$. Vậy $\operatorname{Var}(Y) = e^{2\mu + \sigma^2} (e^{\sigma^2} - 1)$.
4. Trung vị là 1, và kỳ vọng là $e^{0.02} \approx 1.020$. Một nửa số kết cục bị lỗ, nhưng mức lãi trung bình là 2%.
:::

::: solution exr:cl-normalcdf-compute
1. Phép thử `TestErrorTable` của gói in ra bảng trong @sec:cl-normal khi chạy `go test -v`. Nó cũng kiểm tra rằng từ $n = 8$ trở đi, mỗi lần nhân đôi $n$ chia sai số cho một thừa số nằm giữa 12 và 20.
2. Số chẵn $n$ nhỏ nhất có sai số dưới $10^{-10}$ là 138. Cận chỉ xuống dưới $10^{-10}$ từ $n = 358$ trở đi. Tỉ số $(358/138)^4 \approx 45$ là thừa số mà cận ước lượng sai số quá cao, như trong phép so sánh $9.6 \cdot 10^{-8}$ với $2.1 \cdot 10^{-9}$ khi $n = 64$.
3. Với $x = 5$, `1 - Phi(5, 64)` cho $2.86685 \cdot 10^{-7}$, trong khi `PhiErf(-5)` cho $2.86652 \cdot 10^{-7}$. Sai số nhỏ của công thức Simpson là lớn so với đuôi. Với $x = 10$, `1 - Phi(10, 64)` cho $2.2 \cdot 10^{-16}$, trong khi giá trị thật là $7.62 \cdot 10^{-24}$. Gần 1, khoảng cách giữa các số `float64` vào khoảng $10^{-16}$, nên phép trừ làm mất mọi chữ số của đuôi.
:::

::: solution exr:cl-lean-normal-integrates
Định lý `ProbabilityTheory.integral_gaussianPDFReal_eq_one` có phát biểu sau trong Mathlib:

```lean
lemma integral_gaussianPDFReal_eq_one (μ : ℝ) {v : ℝ≥0} (hv : v ≠ 0) :
    ∫ x, gaussianPDFReal μ v x = 1
```

Vậy chứng minh chỉ có một dòng:

```lean
open MeasureTheory ProbabilityTheory NNReal

example (μ : ℝ) (v : ℝ≥0) (hv : v ≠ 0) :
    ∫ x, gaussianPDFReal μ v x = 1 := by
  exact integral_gaussianPDFReal_eq_one μ hv
```

Giả thiết `hv` loại trừ phương sai 0. Trong Lean $0^{-1} = 0$, nên với $v = 0$ hàm này bằng 0 ở mọi điểm, và tích phân của nó bằng 0. Sách loại trừ trường hợp này bằng điều kiện $\sigma > 0$ trong @def:normal-law.
:::

::: hint exr:cl-memoryless-characterization
1. Viết xác suất có điều kiện thành một thương, và dùng $\{T > s + t\} \subseteq \{T > s\}$. Với $s = t = 0$, $G(0) = G(0)^2$ và $G(0) > 0$.
2. Theo quy nạp, $G(mt) = G(t)^m$. Với $t = 1/n$ và $m = n$, $G(1/n)$ là căn bậc $n$ dương của $q$.
3. Với các số hữu tỉ $r < t < r'$, $q^{r'} \le G(t) \le q^r$. Cho $r$ và $r'$ tiến tới $t$.
4. $q > 0$ theo giả thiết. Nếu $q = 1$ thì $G = 1$ ở mọi điểm, nhưng $G(t) \to 0$ khi $t \to \infty$ theo @thm:cdf-properties. Khi đó $1 - G$ là hàm phân phối của $\operatorname{Exp}(\lambda)$, và @thm:cdf-determines-distribution cho ra phân phối.
:::

::: hint exr:cl-normal-square
1. $\{Z^2 \le y\} = \{-\sqrt y \le Z \le \sqrt y\}$, và $\Phi(-\sqrt y) = 1 - \Phi(\sqrt y)$.
2. Quy tắc dây chuyền cho $2 \varphi(\sqrt y) \cdot \frac{1}{2\sqrt y}$. So sánh với @def:cl-chi-squared khi $k = 1$, với $\Gamma(\frac12) = \sqrt\pi$.
3. $\mathbb{P}(R \le r) = 1 - e^{-r^2/2}$, nên $f_R(r) = r e^{-r^2/2}$ với $r > 0$. Kỳ vọng là $\int_0^\infty r^2 e^{-r^2/2} \, dr = \frac12 \sqrt{2\pi} \, \mathbb{E}[Z^2] = \sqrt{\pi/2} \approx 1.25$.
:::

::: hint exr:cl-mills-ratio
1. Dùng quy tắc đạo hàm của tích và $\varphi'(t) = -t\varphi(t)$.
2. Lấy tích phân ba hàm $(1 - 3t^{-4})\varphi(t) < \varphi(t) < (1 + t^{-2})\varphi(t)$ trên $[x, \infty)$. Các số hạng biên ở vô cực tiến tới 0.
3. Với $x = 2$: $0.0203 < 0.0228 < 0.0270$. Với $x = 3$: $0.00131 < 0.00135 < 0.00148$. Với $x = 4$: $3.14 \cdot 10^{-5} < 3.17 \cdot 10^{-5} < 3.35 \cdot 10^{-5}$.
4. Nhân các cận với $x/\varphi(x)$: tỉ số nằm giữa $1 - x^{-2}$ và 1.
:::

::: hint exr:cl-beta-order-statistics
1. $U_{(k)} \le x$ khi và chỉ khi có ít nhất $k$ trong các $U_i$ không vượt quá $x$. Số các $U_i$ như vậy có phân phối $\operatorname{Bin}(n, x)$.
2. Dùng $j \binom{n}{j} = n \binom{n-1}{j-1}$ và $(n - j) \binom{n}{j} = n \binom{n-1}{j}$. Khi đó $n \binom{n-1}{k-1} = 1/\mathrm{B}(k, n + 1 - k)$ theo @prop:cl-beta-function.
3. $\mathbb{E}[U_{(k)}] = \frac{k}{n + 1}$, theo @prop:cl-beta-moments. $n$ điểm cắt $[0, 1]$ thành $n + 1$ đoạn, và do tính đối xứng các đoạn này có cùng độ dài trung bình. Điểm thứ $k$ nằm ở cuối $k$ đoạn đầu tiên.
:::

::: hint exr:cl-maxwell
1. Với $y = z = 0$, $H(s) = h(\sqrt s) + 2h(0)$, nên $H$ khả vi với $s > 0$. Đạo hàm theo $x$ cho $h'(x) = 2x H'(x^2 + y^2 + z^2)$. Với hai giá trị $x$ và $x'$, chọn $y$ và $z$ sao cho hai tổng bình phương bằng nhau.
2. $h'(x) = -2ax$ cho $h(x) = h(0) - ax^2$. Mật độ $g$ phải có tích phân bằng 1, nên $a > 0$, và $\sigma^2 = 1/(2a)$.
3. $S^2/\sigma^2 \sim \chi^2(3)$. Áp dụng @thm:density-transform với $g(w) = \sigma\sqrt w$. Mật độ là $f_S(s) = \sqrt{2/\pi} \, s^2 e^{-s^2/(2\sigma^2)} / \sigma^3$ với $s > 0$, và $\mathbb{E}[S] = 2\sigma\sqrt{2/\pi} \approx 1.60\,\sigma$.
4. Phần này để mở. Một hướng tiếp cận nghiên cứu các va chạm giữa các phân tử, và hỏi phân phối vận tốc nào không thay đổi qua các va chạm.
:::

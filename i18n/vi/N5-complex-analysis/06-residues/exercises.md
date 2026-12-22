---
title: Bài tập
source: content/N5-complex-analysis/06-residues/exercises.md
source_hash: "150e4e83"
translator: agent
reviewed_by: ""
---

::: exercise exr:res-compute-residues {level=1}
1. Tìm các thặng dư của $\frac{z}{z^2 + 3z + 2}$ tại hai cực điểm của nó.
2. Tìm thặng dư của $\frac{e^z}{(z - 1)^2}$ tại $1$.
3. Tìm thặng dư của $\frac{1}{z \sin z}$ tại $0$.
4. Tìm thặng dư của $\frac{z^2 + 1}{z^3}$ tại $\infty$.
:::

::: exercise exr:res-trig-a {level=1}
Cho $a > 1$.

1. Chứng tỏ rằng $\int_0^{2\pi} \frac{d\theta}{a + \cos \theta} = \frac{2\pi}{\sqrt{a^2 - 1}}$.
2. Giải thích tại sao đúng một cực điểm của hàm $F$ trong @prop:res-trigonometric nằm trong đĩa đơn vị.
3. Lấy đạo hàm theo $a$ để tìm $\int_0^{2\pi} \frac{d\theta}{(a + \cos \theta)^2}$.
:::

::: exercise exr:res-rational-integrals {level=1}
Dùng @prop:res-rational.

1. Chứng tỏ rằng $\int_{-\infty}^{\infty} \frac{dx}{(1 + x^2)^2} = \frac{\pi}{2}$.
2. Chứng tỏ rằng $\int_{-\infty}^{\infty} \frac{x^2 \, dx}{1 + x^4} = \frac{\pi}{\sqrt2}$.
3. Chứng tỏ rằng $\int_0^{\infty} \frac{dx}{1 + x^6} = \frac{\pi}{3}$.
:::

::: exercise exr:res-principal-values {level=1}
1. Chứng tỏ rằng $\operatorname{PV} \int_{-\infty}^{\infty} \frac{x^3 \, dx}{1 + x^4} = 0$, và tích phân suy rộng phân kỳ.
2. Tính $\operatorname{PV} \int_{-1}^{2} \frac{dx}{x}$.
3. Tính $\operatorname{PV} \int_{0}^{3} \frac{dx}{x - 1}$.
:::

::: exercise exr:res-x-sin-x {level=2}
1. Chứng tỏ rằng $\int_{-\infty}^{\infty} \frac{x \sin x}{x^2 + 1} \, dx = \frac{\pi}{e}$.
2. Giải thích tại sao ước lượng trên cung của @prop:res-arc-estimate không đủ ở đây, còn bổ đề Jordan thì đủ.
3. Tính $\int_{-\infty}^{\infty} \frac{\cos x}{x^2 + 4} \, dx$.
:::

::: exercise exr:res-cube-root {level=2}
1. Đưa $\int_0^\infty \frac{x^{1/3}}{1 + x^2} \, dx$ về @prop:res-keyhole bằng phép thế $t = x^2$, và chứng tỏ rằng giá trị của nó là $\frac{\pi}{\sqrt3}$.
2. Tính cùng tích phân đó bằng một chu tuyến lỗ khóa và hàm $\frac{z^{1/3}}{1 + z^2}$, với nhánh của @eq:res-two-edges.
:::

::: exercise exr:res-sum-n2-plus-1 {level=2}
1. Chứng tỏ rằng $\sum_{n=1}^{\infty} \frac{1}{n^2 + 1} = \frac{\pi \coth \pi - 1}{2} \approx 1.0767$.
2. Cho $b \to 0$ trong @eq:res-sum-b, sau khi bỏ đi các số hạng $n = 0$, và thu lại @prop:res-basel.
3. Dùng @thm:res-series-sum để chứng tỏ rằng $\sum_{n=1}^{\infty} \frac{1}{4n^2 - 1} = \frac12$, và kiểm tra giá trị bằng phân thức đơn giản.
:::

::: exercise exr:res-rational-sum-zero {level=2}
Cho $P$ là một đa thức bậc $n \ge 2$ với hệ số cao nhất $c$ và các không điểm đơn $z_1, \dots, z_n$.

1. Dùng @thm:res-sphere-sum để chứng tỏ rằng $\sum_{k=1}^{n} \frac{1}{P'(z_k)} = 0$.
2. Chứng tỏ rằng $\sum_{k=1}^{n} \frac{z_k^{n-1}}{P'(z_k)} = \frac{1}{c}$.
3. Kiểm tra cả hai đẳng thức với $P(z) = z^2 - 1$ và với $P(z) = z^3 - 1$.
:::

::: exercise exr:res-sector-cubic {level=2}
1. Lấy tích phân $\frac{1}{1 + z^3}$ quanh hình quạt với các cạnh $[0, R]$ và $[0, R e^{2\pi i/3}]$, và chứng tỏ rằng tích phân trên cung dần tới $0$.
2. Suy ra rằng $\int_0^\infty \frac{dx}{1 + x^3} = \frac{2\pi}{3\sqrt3}$.
3. Tìm giá trị của $\int_{-\infty}^{\infty} \frac{dx}{1 + |x|^3}$.
:::

::: exercise exr:res-prove-residue-theorem {level=3}
Bài tập này đưa ra một chứng minh thứ hai của @thm:res-residue-theorem bằng các đường tròn nhỏ. Giữ nguyên các ký hiệu của định lý.

1. Chọn $r > 0$ sao cho các đĩa đóng $\bar D(a_j, r)$ nằm trong $U$, không cắt $\Gamma^*$ và không cắt nhau. Đặt $\Gamma_0 = \Gamma - \sum_j n(\Gamma, a_j) \, C(a_j, r)$. Chứng tỏ rằng $n(\Gamma_0, w) = 0$ với mỗi $w \notin U \setminus S$.
2. Áp dụng @thm:cint-general cho $f$ trên $U \setminus S$ và chu trình $\Gamma_0$.
3. Suy ra @eq:res-residue-theorem từ @eq:res-residue-integral.
:::

::: exercise exr:res-prove-jordan {level=3}
1. Chứng minh @eq:res-sine-chord từ tính lõm của hàm sin trên $[0, \frac{\pi}{2}]$.
2. Chứng minh rằng $\int_0^\pi e^{-R \sin \theta} \, d\theta < \frac{\pi}{R}$ với $R > 0$.
3. Phát biểu và chứng minh dạng của @thm:res-jordan-lemma cho $a < 0$, với nửa dưới của $C(0, R)$.
:::

::: exercise exr:res-prove-keyhole {level=3}
Cho $0 < a < 1$, và cho $R$ là một hàm hữu tỉ không có cực điểm trên $[0, \infty)$ và $|R(z)| \le K/|z|$ với $|z|$ lớn.

1. Chứng minh rằng
$$ \int_0^\infty x^{a-1} R(x) \, dx = \frac{2\pi i}{1 - e^{2\pi i a}} \sum_{b} \operatorname{Res}\big( z^{a-1} R(z), b \big) , $$
trong đó $b$ chạy trên các cực điểm của $R$ và $z^{a-1}$ là nhánh của @eq:res-two-edges.
2. Giải thích giới hạn $\delta \to 0$ của @fig:res-keyhole: tại sao các tích phân dọc hai bờ hội tụ?
3. Áp dụng phần 1 cho $R(z) = \frac{1}{(1 + z)^2}$, và chứng tỏ rằng giá trị là $\frac{(1 - a)\pi}{\sin \pi a}$.
:::

::: exercise exr:res-zeta-four {level=3}
1. Suy ra @eq:res-cot-series từ các chuỗi của $\sin$ và $\cos$.
2. Tìm thặng dư của $\frac{\pi \cot \pi z}{z^4}$ tại $0$.
3. Suy ra rằng $\sum_{n=1}^{\infty} \frac{1}{n^4} = \frac{\pi^4}{90}$.
:::

::: exercise exr:res-small-arc {level=3}
1. Cho $f$ có một cực điểm đơn tại $c$ với thặng dư $b$, và đặt $A_\varepsilon(t) = c + \varepsilon e^{it}$ với $\theta_0 \le t \le \theta_0 + \alpha$. Chứng tỏ rằng $\int_{A_\varepsilon} f \, dz \to i \alpha b$ khi $\varepsilon \to 0$.
2. Cho $P/Q$ thỏa mãn $\deg Q \ge \deg P + 2$, và giả sử các không điểm thực của $Q$ là đơn. Chứng tỏ rằng
$$ \operatorname{PV} \int_{-\infty}^{\infty} \frac{P(x)}{Q(x)} \, dx = 2\pi i \sum_{\operatorname{Im} a > 0} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) + \pi i \sum_{a \in \mathbb{R}} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) , $$
với giá trị chính được lấy tại mỗi không điểm thực.
3. Chứng tỏ rằng $\operatorname{PV} \int_{-\infty}^{\infty} \frac{dx}{(x - 1)(x^2 + 1)} = -\frac{\pi}{2}$, và kiểm tra giá trị bằng phân thức đơn giản.
:::

::: exercise exr:res-gamma-reflection {level=4 source=steinshakarchi2003}
Cho $0 < a < 1$, và cho $\Gamma$ là [[gamma-function|hàm gamma]].

1. Viết $\Gamma(a) \Gamma(1 - a)$ dưới dạng một tích phân kép trên $(0, \infty)^2$, và thế $s = tx$ trong tích phân bên trong.
2. Chứng tỏ rằng $\Gamma(a) \Gamma(1 - a) = \int_0^\infty \frac{x^{a-1}}{1 + x} \, dx$, và suy ra $\Gamma(a) \Gamma(1 - a) = \frac{\pi}{\sin \pi a}$ từ @prop:res-keyhole.
3. Suy ra $\Gamma(\frac12) = \sqrt\pi$, và so sánh với @thm:gaussian-integral.
:::

::: exercise exr:res-mitrinovic {level=4 source=mitrinovic1984}
Bài tập này đi theo hai phương pháp của [@mitrinovic1984].

1. Chứng tỏ rằng $|\frac{1}{\sin \pi z}| \le 1$ trên các hình vuông $C_N$ của @sec:res-sums. Chứng minh rằng $\sum_{n \in \mathbb{Z}} (-1)^n f(n) = -\sum_j \operatorname{Res}\big( \frac{\pi f(z)}{\sin \pi z}, a_j \big)$ với $f$ như trong @thm:res-series-sum và không có cực điểm tại các số nguyên.
2. Suy ra rằng $\sum_{n \in \mathbb{Z}} \frac{(-1)^n}{n^2 + 1} = \frac{\pi}{\sinh \pi}$.
3. Lấy tích phân $\frac{(\log z)^2}{(z + 1)(z + 2)}$ dọc một chu tuyến lỗ khóa, với $0 < \arg z < 2\pi$. Chứng tỏ rằng $\int_0^\infty \frac{dx}{(x + 1)(x + 2)} = \ln 2$ và $\int_0^\infty \frac{\ln x \, dx}{(x + 1)(x + 2)} = \frac{(\ln 2)^2}{2}$.
:::

::: exercise exr:res-quadrature-compute {level=2 compute=true}
Dùng chương trình của @alg:res-numeric.

1. Tính thặng dư của $\frac{1}{1 + z^4}$ tại $e^{i\pi/4}$ với $\rho = \frac12$ và $N = 4, 8, 16, 32$, và ghi lại các sai số.
2. Tính $\int_{-L}^{L} \frac{\cos x}{1 + x^2} \, dx$ bằng công thức Simpson với $L = 10, 100, 1000$, và so sánh với $\frac{\pi}{e}$. Giải thích độ lớn của sai số từ $\int_L^\infty \frac{\cos x}{x^2} \, dx$.
3. Kiểm tra @eq:res-sum-b với $b = \frac12, 1, 2$ bằng các tổng riêng của chuỗi, và ước lượng sai số của một tổng riêng.
:::

::: exercise exr:res-lean {level=2 lean=true}
Mathlib phát biểu @prop:res-basel là `hasSum_zeta_two : HasSum (fun n : ℕ => 1 / (n : ℝ) ^ 2) (π ^ 2 / 6)`.

1. Tại sao số hạng $n = 0$ không làm thay đổi tổng trong phát biểu này?
2. Dùng bổ đề để chứng minh rằng `∑' n : ℕ, 1 / (n : ℝ) ^ 2 = π ^ 2 / 6`.
3. Chứng minh dạng với $n + 1$ thay cho $n$, dạng này bắt đầu tổng từ $1$.
:::

::: lean exr:res-lean
:::

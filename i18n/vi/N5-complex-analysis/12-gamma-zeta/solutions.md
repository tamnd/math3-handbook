---
title: Lời giải
source: content/N5-complex-analysis/12-gamma-zeta/solutions.md
source_hash: "af68638a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gz-continuation
1. Hàm chỉnh hình trừ tại $1$, nên bán kính là $|1 - \frac{i}{2}| = \frac{\sqrt5}{2}$.
2. Không. Các tâm cách nhau $2$ và các bán kính bằng $1$, nên các đĩa mở không giao nhau, mà định nghĩa cần $D \cap E \ne \emptyset$.
3. Ở đây $f(z) = -\operatorname{Log}(1 - z)$, vì cả hai có đạo hàm $\frac{1}{1 - z}$ và giá trị $0$ tại $0$. Hàm $\log(1 - z)$ thác triển được dọc mọi đường tránh $1$, nên mọi thác triển chỉ dừng lại tại $1$.
:::

::: answer chk:gz-monodromy
1. Theo @eq:gz-log-path, giá trị là $\int \frac{dz}{z} = 4\pi i$.
2. Giá trị là $\exp(\frac12 (\ln 4 + 2\pi i)) = -2$.
3. Có. Mỗi hàm $\sqrt z$ và $\sqrt{z - 1}$ đổi dấu một lần dọc đường tròn, nên tích trở về các giá trị ban đầu của nó.
:::

::: answer chk:gz-natural-boundary
1. Nếu $f(z) = \sum \frac{z^n}{n^2}$ có một thác triển lên một đĩa quanh $1$, thì $z f'(z) = \sum \frac{z^n}{n} = -\operatorname{Log}(1 - z)$ sẽ bị chặn khi $z \to 1^-$. Nhưng nó không bị chặn.
2. Các điểm $i$ và $-i$, nơi hàm có cực điểm.
3. Không. Tỉ số $\frac{(k + 1)^2}{k^2}$ dần tới $1$, nên không có $\lambda > 1$ cố định nào dùng được.
:::

::: answer chk:gz-gamma
1. $\Gamma(-\frac12) = \Gamma(\frac12) / (-\frac12) = -2\sqrt\pi$ và $\Gamma(-\frac32) = \Gamma(-\frac12) / (-\frac32) = \frac{4\sqrt\pi}{3}$.
2. Theo @prop:gz-gamma-residues, nó bằng $\frac{(-1)^3}{3!} = -\frac16$.
3. Với $x > 0$, hàm dưới dấu tích phân của @eq:gz-euler-integral dương. Trên $(-3, -2)$, @eq:gz-gamma-shift với $n = 2$ cho $\Gamma(x) = \frac{\Gamma(x + 3)}{x (x + 1)(x + 2)}$, với tử số dương và ba thừa số âm ở mẫu. Vậy $\Gamma < 0$ ở đó.
:::

::: answer chk:gz-gamma-product
1. Tại $z = 1$, phân thức bằng $\frac{n! \, n}{(n + 1)!} = \frac{n}{n + 1}$, dần tới $1$.
2. $\Gamma(\frac14) \Gamma(\frac34) = \frac{\pi}{\sin(\pi/4)} = \pi \sqrt2$.
3. $B(3, 4) = \frac{\Gamma(3) \Gamma(4)}{\Gamma(7)} = \frac{2 \cdot 6}{720} = \frac{1}{60}$.
:::

::: answer chk:gz-zeta
1. Các thừa số là $\frac43$ và $\frac98$, với tích $\frac32$.
2. Mỗi thừa số $(1 - p^{-\sigma})^{-1}$ lớn hơn $1$, nên các tích riêng tăng, và giới hạn ít nhất bằng thừa số đầu tiên $(1 - 2^{-\sigma})^{-1} > 1$.
3. Ở đây $\zeta(s)^2 = \frac{1}{(s - 1)^2} + \frac{2\gamma}{s - 1} + \dots$, nên thặng dư là $2\gamma$.
:::

::: answer chk:gz-functional-equation
1. $\zeta(8) = (-1)^5 \frac{2^7 \pi^8}{8!} \cdot \big( -\frac{1}{30} \big) = \frac{\pi^8}{9450}$.
2. $\zeta(-7) = (-1)^7 \frac{B_8}{8} = \frac{1}{240}$.
3. Theo @eq:gz-functional-equation, $\Lambda(\frac12 + it) = \Lambda(\frac12 - it)$. Hàm $\Lambda$ thực trên $(1, \infty)$, nên $\Lambda(\bar s) = \overline{\Lambda(s)}$ theo định lý đồng nhất. Vậy $\Lambda(\frac12 + it)$ bằng liên hợp của nó.
:::

::: answer chk:gz-primes
1. Dùng $\cos 2\phi = 2 \cos^2 \phi - 1$.
2. Tại $t = 0$, các điểm $1 + it$ và $1 + 2it$ là cực điểm của $\zeta$, và $\zeta(1)$ không xác định.
3. Hàm $Z$ thực và liên tục, nên một lần đổi dấu cho một $t_0$ thực với $Z(t_0) = 0$ theo định lý giá trị trung gian. Vì $|Z(t)| = |\zeta(\frac12 + it)|$, nên $\zeta(\frac12 + it_0) = 0$. Các giá trị tính được phải lớn hơn sai số của chúng.
:::

## Bài tập

::: solution exr:gz-series-continuation
1. $\frac{1}{1 - z} = \frac{2/3}{1 - \frac23 (z + \frac12)} = \sum_{n \ge 0} (\frac23)^{n + 1} (z + \frac12)^n$, với bán kính $\frac32$. Đĩa mới $D(-\frac12, \frac32)$ chứa các điểm của $[-2, -1]$, nằm ngoài $D(0, 1)$.
2. $g(z) = \frac{1}{1 + z^2}$, với các cực điểm tại $\pm i$. Đây là các điểm kỳ dị trên đường tròn. Theo @thm:cif-analytic, bán kính quanh $1$ là khoảng cách $|1 - i| = \sqrt2$.
3. Cả hai hàm có đạo hàm $\frac{1}{1 - z}$ và giá trị $0$ tại $0$. Hàm $-\operatorname{Log}(1 - z)$ chỉnh hình ngoài $[1, \infty)$, nên $(-\operatorname{Log}(1 - z), D(-1, 2))$ là một phần tử hàm. Đĩa của nó giao $D(0, 1)$, và nó chứa $-2$.
:::

::: solution exr:gz-half-integers
1. Quy nạp: $\Gamma(n + \frac32) = (n + \frac12) \Gamma(n + \frac12)$, và $\frac{(2n + 2)!}{4^{n + 1} (n + 1)!} = \frac{(2n)!}{4^n n!} \cdot \frac{(2n + 1)(2n + 2)}{4(n + 1)}$, trong đó thừa số cuối bằng $n + \frac12$.
2. $\Gamma(\frac52) = \frac{3\sqrt\pi}{4}$ và $\Gamma(-\frac52) = \frac{\Gamma(\frac12)}{(-\frac52)(-\frac32)(-\frac12)} = -\frac{8\sqrt\pi}{15}$.
3. Tại $z = n + \frac12$, $\Gamma(n + \frac12) \, n! = 2^{-2n} \sqrt\pi \, (2n)!$.
:::

::: solution exr:gz-residues
1. Các cực điểm nằm tại $-\frac n2$, $n \ge 0$. Gần $-\frac n2$, $\Gamma(2z) = \frac{(-1)^n / n!}{2z + n} + \dots$, nên thặng dư là $\frac{(-1)^n}{2 \cdot n!}$.
2. Các tích riêng hội tụ đều địa phương, nên các đạo hàm lôgarit của chúng cũng hội tụ, theo @thm:cif-weierstrass. Điều này cho $-\frac{\Gamma'(z)}{\Gamma(z)} = \frac1z + \gamma + \sum_{k \ge 1} \big( \frac{1}{k + z} - \frac1k \big)$. Tại $z = 1$, tổng triệt tiêu nhau theo kiểu dây chuyền thành $-1$, nên $-\Gamma'(1) = \gamma$.
3. $\Gamma(z)^2 = \frac{\Gamma(z + 1)^2}{z^2}$, nên thặng dư là đạo hàm của $\Gamma(z + 1)^2$ tại $0$, tức là $2 \Gamma'(1) = -2\gamma$.
:::

::: solution exr:gz-zeta-four
1. Theo @eq:laur-cot, $\pi \cot \pi z = \frac1z - \frac{\pi^2 z}{3} - \frac{\pi^4 z^3}{45} - \frac{2 \pi^6 z^5}{945} - \cdots$. Thặng dư của $\frac{\pi \cot \pi z}{z^4}$ tại $0$ là $-\frac{\pi^4}{45}$. Vậy $\sum_{n \ne 0} \frac{1}{n^4} = \frac{\pi^4}{45}$ và $\zeta(4) = \frac{\pi^4}{90}$.
2. Thặng dư là $-\frac{2\pi^6}{945}$, nên $\zeta(6) = \frac{\pi^6}{945}$. @eq:gz-zeta-even cho $\frac{2^5 \pi^6}{6!} \cdot \frac{1}{42} = \frac{\pi^6}{945}$.
:::

::: solution exr:gz-zeta-values
1. $\zeta(6) = \frac{\pi^6}{945}$, $\zeta(-5) = -\frac{B_6}{6} = -\frac{1}{252}$, và $\zeta(-6) = 0$, một không điểm tầm thường.
2. $\zeta(-1) = 2 (2\pi)^{-2} \cos(\pi) \, \Gamma(2) \, \frac{\pi^2}{6} = -\frac{1}{12}$.
3. $\zeta(-2k - 1) = -\frac{B_{2k + 2}}{2k + 2}$, và $B_{2k + 2}$ có dấu $(-1)^k$. Vậy $\zeta(-2k - 1)$ có dấu $(-1)^{k + 1}$: âm tại $-1, -5, -9$ và dương tại $-3, -7$.
:::

::: solution exr:gz-log-paths
1. $\pi i$.
2. Đường gấp khúc đóng cộng thêm $2\pi i$, và cạnh cuối cộng thêm $\frac{\pi i}{2}$, nên giá trị là $\frac{5\pi i}{2}$.
3. $1 - 4\pi i$.
4. $\exp(\frac{5\pi i}{4}) = -\frac{1 + i}{\sqrt2}$ cho đường của phần 2, và $\exp(\frac12 - 2\pi i) = \sqrt e$ cho đường của phần 3.
:::

::: solution exr:gz-beta
1. Với $a, b > 0$ thực, các hàm dưới dấu tích phân dương, nên định lý Fubini áp dụng được cho $\Gamma(a) \Gamma(b) = \iint s^{a - 1} t^{b - 1} e^{-s - t} \, ds \, dt$. Ánh xạ $(u, v) \mapsto (uv, u(1 - v))$ là một song ánh từ $(0, \infty) \times (0, 1)$ lên $(0, \infty)^2$, với ánh xạ ngược $u = s + t$, $v = \frac{s}{s + t}$, và định thức Jacobi $-u$. Hàm dưới dấu tích phân trở thành $u^{a + b - 1} e^{-u} \, v^{a - 1} (1 - v)^{b - 1}$, và tích phân tách thành tích.
2. Với $b > 0$ thực cố định, cả hai vế chỉnh hình theo $a$ trên $\operatorname{Re} a > 0$, theo @prop:cif-integral-holomorphic và @cor:gz-gamma-no-zeros. Chúng trùng nhau với $a$ thực, nên trùng nhau với mọi $a$. Rồi cố định $a$ và làm tương tự theo $b$.
3. Đặt $t = \sin^2 \theta$, với $dt = 2 \sin \theta \cos \theta \, d\theta$. Với $\sin^4$, $a = \frac52$ và $b = \frac12$, và tích phân bằng $\frac12 \cdot \frac{\Gamma(\frac52) \Gamma(\frac12)}{\Gamma(3)} = \frac{3\pi}{16}$.
:::

::: solution exr:gz-gamma-critical
1. Theo $\Gamma(\bar z) = \overline{\Gamma(z)}$, $|\Gamma(\frac12 + it)|^2 = \Gamma(\frac12 + it) \Gamma(\frac12 - it)$. Theo @eq:gz-reflection tại $z = \frac12 + it$, đại lượng này bằng $\frac{\pi}{\sin(\frac\pi2 + i\pi t)} = \frac{\pi}{\cos(i\pi t)} = \frac{\pi}{\cosh \pi t}$.
2. $\Gamma(-it) = \frac{\Gamma(1 - it)}{-it}$, nên $|\Gamma(it)|^2 = \frac{\pi}{-it \sin(i\pi t)} = \frac{\pi}{t \sinh \pi t}$.
3. $\cosh \pi t \sim \frac12 e^{\pi |t|}$.
:::

::: solution exr:gz-eta
1. Vì $\frac{d}{dx} x^{-s} = -s x^{-s - 1}$, đẳng thức chính là định lý cơ bản của giải tích. Mỗi cặp có môđun không quá $|s| (2m - 1)^{-\sigma - 1}$. Trên một tập compact trong $\operatorname{Re} s > 0$, $\sigma \ge \sigma_0 > 0$ và $|s| \le R$, và tiêu chuẩn M áp dụng được.
2. Các số hạng dần tới $0$ đều trên tập compact, vì $|n^{-s}| \le n^{-\sigma_0}$. Vậy các tổng riêng có độ dài lẻ cũng hội tụ đều. Tổng chỉnh hình theo @thm:cif-weierstrass.
3. Cả hai vế của @eq:gz-eta chỉnh hình trên $\operatorname{Re} s > 0$ bỏ đi điểm $1$, theo @thm:gz-zeta-continuation. Chúng trùng nhau với $\operatorname{Re} s > 1$, nên trùng nhau ở đó theo định lý đồng nhất. Tại $s_k \ne 1$, nhân tử triệt tiêu còn $\zeta$ hữu hạn.
:::

::: solution exr:gz-prime-sums
1. Khai triển mỗi thừa số thành một chuỗi hình học rồi nhân lại, như trong chứng minh của @thm:gz-euler-product. Tích bằng tổng các $\frac1n$ trên các $n$ có mọi ước nguyên tố không quá $N$, và chúng bao gồm mọi $n \le N$. Ngoài ra $\sum_{n \le N} \frac1n > \int_1^{N + 1} \frac{dx}{x} > \ln N$.
2. Lấy lôgarit: $\sum_{p \le N} -\ln(1 - \frac1p) > \ln \ln N$. Vế trái không quá $\sum_{p \le N} \frac1p + \sum_p \frac{1}{p^2}$, và tổng sau cùng nhỏ hơn $1$.
3. Theo phần bài giảng, $\sum_p p^{-\sigma} = \ln \zeta(\sigma) + O(1)$. Theo @thm:gz-zeta-continuation, $\zeta(\sigma) = \frac{1}{\sigma - 1} (1 + O(\sigma - 1))$.
:::

::: solution exr:gz-hardy-zeros
1. Với $n = 60$ và bước $0.05$, các không điểm là $40.9187$, $43.3271$, $48.0052$ và $49.7738$.
2. Các môđun vào khoảng $0.031$, $1.5 \cdot 10^{-7}$ và $2 \cdot 10^{-15}$. Sai số giảm hơn $10^5$ lần sau mỗi mười số hạng thêm vào, cho đến khi chạm sai số làm tròn.
3. Hiệu vào khoảng $1.1 \cdot 10^{-3}$. Cận sai số chứa $\frac{1}{|\Gamma(s)|} = \sqrt{\cosh(\pi t)/\pi}$, vào khoảng $10^{9}$ tại $t = 14$ và $10^{27}$ tại $t = 40$. Vậy $n$ phải tăng tỉ lệ với $t$.
:::

::: solution exr:gz-lean
1. và 2. Hai chứng minh dưới đây viết lại trường hợp cụ thể của bổ đề.
3. Với $s = -n$, trong Mathlib $\Gamma(-n) = 0$ và $\sin(-\pi n) = 0$, nên cả hai vế bằng $0$. Với $s = n \ge 1$, $\Gamma(1 - n) = 0$ theo cách tương tự. Ví dụ thứ ba dưới đây cho thấy trường hợp đầu.

```lean
import Mathlib

open Real

example : Complex.Gamma (1 / 2) * Complex.Gamma (1 / 2) = π := by
  have h := Complex.Gamma_mul_Gamma_one_sub (1 / 2)
  rw [show (1 : ℂ) - 1 / 2 = 1 / 2 by norm_num, show (π : ℂ) * (1 / 2) = π / 2 by ring,
    Complex.sin_pi_div_two, div_one] at h
  exact h

example : Real.Gamma (1 / 4) * Real.Gamma (3 / 4) = π * √2 := by
  have h := Real.Gamma_mul_Gamma_one_sub (1 / 4)
  rw [show (1 : ℝ) - 1 / 4 = 3 / 4 by norm_num, show π * (1 / 4) = π / 4 by ring,
    Real.sin_pi_div_four] at h
  rw [h]
  have h2 : √2 ≠ 0 := by positivity
  field_simp
  rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]

example (n : ℕ) : Complex.Gamma (-n) * Complex.Gamma (1 - (-n)) = 0 := by
  rw [Complex.Gamma_neg_nat_eq_zero, zero_mul]
```
:::

::: solution exr:gz-monodromy-proof
1. Mỗi đoạn $\gamma_t([s_j, s_{j+1}])$ compact và nằm trong đĩa mở $D_j$, nên khoảng cách từ nó tới phần bù của $D_j$ dương. Có hữu hạn đoạn, và $\gamma_t(1) \in D_n$; lấy $\varepsilon$ nhỏ hơn khoảng cách nhỏ nhất trong số đó.
2. Nếu $|\sigma(s) - \gamma_t(s)| < \varepsilon$ với mọi $s$, thì $\sigma([s_j, s_{j+1}]) \subseteq D_j$ và $\sigma(1) \in D_n$. Điều kiện còn lại của @def:gz-continuation-path chỉ liên quan đến các phần tử. Vậy cùng các phần tử đó tạo thành một thác triển dọc $\sigma$, và nó kết thúc bằng $(f_n, D_n)$.
3. Phép đồng luân $H$ liên tục đều, nên có $\delta > 0$ với $|\gamma_u(s) - \gamma_t(s)| < \varepsilon$ khi $|u - t| < \delta$. Theo phần 2 và @thm:gz-uniqueness, $g_u = g_t$ gần $b$ với các $u$ này. Vậy cả tập đó và phần bù của nó đều mở. Khoảng liên thông, nên tập đó là $[0, 1]$.
4. Trên $\mathbb{C} \setminus \{0\}$, phần tử $(\operatorname{Log}, D(1, 1))$ thác triển được dọc mọi đường, nhưng dọc đường tròn đơn vị nó trở về thành $\operatorname{Log} + 2\pi i$. Không có hàm chỉnh hình nào trên $\mathbb{C} \setminus \{0\}$ mở rộng nó.
:::

::: solution exr:gz-factorial-series
1. Các hệ số là $0$ và $1$, và vô hạn hệ số bằng $1$, nên bán kính là $1$ theo @thm:cps-cauchy-hadamard.
2. Với $n \ge q$, $q$ chia hết $n!$, nên $w^{n!} = 1$. Như trong chứng minh của @prop:gz-lacunary, $|f(rw)| \ge \sum_{n = q}^{N} r^{n!} - q$, đại lượng này dần tới $N - q + 1 - q$ khi $r \to 1$, với mọi $N$.
3. Các điểm $w$ trù mật trên đường tròn, không điểm nào trong số đó là điểm chính quy, và các điểm kỳ dị tạo thành một tập đóng. Định lý khoảng trống cũng áp dụng được, với $\lambda = 2$, vì $\frac{(k + 1)!}{k!} = k + 1 \ge 2$.
:::

::: solution exr:gz-reflection-product
1. Nhân @eq:gz-weierstrass tại $z$ và tại $-z$. Các thừa số $e^{\pm \gamma z}$ và $e^{\pm z/k}$ triệt tiêu nhau, và $(1 + \frac zk)(1 - \frac zk) = 1 - \frac{z^2}{k^2}$.
2. Theo phần 1 và tích của hàm sin, $\Gamma(z) \Gamma(-z) = -\frac{\pi}{z \sin \pi z}$. Nhân với $-z$.
3. Tại $z = \frac12$, $1 = \frac\pi2 \prod_{k \ge 1} \frac{4k^2 - 1}{4k^2}$, nên $\frac\pi2 = \prod_{k \ge 1} \frac{2k \cdot 2k}{(2k - 1)(2k + 1)}$.
:::

::: solution exr:gz-no-zeros
1. Tổng kép hội tụ tuyệt đối, vì nó không quá $\sum_n n^{-\sigma}$. Với mỗi $p$, $\exp \sum_k \frac{p^{-ks}}{k} = \frac{1}{1 - p^{-s}}$, vì $\sum_k \frac{w^k}{k} = -\operatorname{Log}(1 - w)$ với $|w| < 1$. Vậy hàm mũ của tổng trên các $p \le N$ là tích riêng, và @thm:gz-euler-product cho giới hạn.
2. Dùng $\cos 2\phi = 2\cos^2 \phi - 1$.
3. Một không điểm tại $1 + it$ làm cho $|\zeta(\sigma + it)| \le C(\sigma - 1)$, và $\zeta(\sigma) \le \frac{2}{\sigma - 1}$. Tích vẫn bị chặn, không có mâu thuẫn nào. Chứng minh cần một tổng côsin $a_0 + a_1 \cos \phi + a_2 \cos 2\phi \ge 0$ với $a_1 > a_0$.
:::

::: solution exr:gz-bohr-mollerup
1. Với $0 < \lambda < 1$, viết $t^{\lambda x + (1 - \lambda) y - 1} e^{-t} = (t^{x - 1} e^{-t})^\lambda (t^{y - 1} e^{-t})^{1 - \lambda}$, và dùng bất đẳng thức Hölder với $p = \frac1\lambda$. Điều này cho $\Gamma(\lambda x + (1 - \lambda) y) \le \Gamma(x)^\lambda \Gamma(y)^{1 - \lambda}$.
2. Từ $f(1) = 1$ suy ra $f(n) = (n - 1)!$. Các hệ số góc của một hàm lồi tăng dần, nên $\ln(n - 1) \le \frac{\ln f(n + x) - \ln f(n)}{x} \le \ln n$. Do đó $(n - 1)^x (n - 1)! \le f(n + x) \le n^x (n - 1)!$, và $f(n + x) = x (x + 1) \cdots (x + n - 1) f(x)$.
3. Cận trên bằng $G_n(x) \cdot \frac{x + n}{n}$, với $G_n$ là phân thức của @eq:gz-gauss. Cận dưới với $n + 1$ thay cho $n$ bằng $G_n(x)$. Cả hai dần tới $\Gamma(x)$, nên $f = \Gamma$ trên $(0, 1]$, và công thức truy hồi cho $f = \Gamma$ trên $(0, \infty)$.
:::

::: solution exr:gz-theta-proof
1. Tích phân của hàm nguyên $e^{-\pi t z^2}$ quanh hình chữ nhật bằng $0$. Trên các cạnh thẳng đứng, $|e^{-\pi t z^2}| \le e^{-\pi t R^2 + \pi a^2/t}$, dần tới $0$. Vậy tích phân trên đường thẳng $\operatorname{Im} z = \frac at$ bằng $\int e^{-\pi t x^2} \, dx = t^{-1/2}$. Khai triển $-\pi t (x + \frac{ia}{t})^2 = -\pi t x^2 - 2\pi i a x + \frac{\pi a^2}{t}$.
2. Phép tịnh tiến $x \mapsto x + 1$ chuyển $n$ thành $n + 1$. Chuỗi và đạo hàm của nó hội tụ đều trên $[0, 1]$ theo tiêu chuẩn M. Vì $e^{-2\pi i m n} = 1$, hệ số bằng $\sum_n \int_n^{n + 1} e^{-\pi t u^2} e^{-2\pi i m u} \, du$, chính là tích phân của phần 1 với $a = m$.
3. Tại $x = 0$, $\theta(t) = g(0) = \sum_m t^{-1/2} e^{-\pi m^2/t} = t^{-1/2} \theta(\frac1t)$.
:::

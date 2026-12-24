---
title: Bài tập
source: content/N5-complex-analysis/04-integral-formula/exercises.md
source_hash: "d56c2c65"
translator: agent
reviewed_by: ""
---

::: exercise exr:cif-integrals {level=1}
Tính mỗi tích phân, với các đường tròn được đi ngược chiều kim đồng hồ.

1. $\oint_{|\zeta| = 2} \frac{\zeta e^\zeta}{\zeta - 1} \, d\zeta$.
2. $\oint_{|\zeta| = 1} \frac{\sin \zeta}{\zeta^4} \, d\zeta$.
3. $\oint_{|\zeta| = 3} \frac{d\zeta}{(\zeta - 1)(\zeta - 2)}$ và $\oint_{|\zeta| = 3/2} \frac{d\zeta}{(\zeta - 1)(\zeta - 2)}$.
:::

::: exercise exr:cif-radii {level=1}
Tìm bán kính hội tụ của chuỗi Taylor của mỗi hàm quanh điểm đã cho, mà không tính các hệ số.

1. $\tan z$ quanh $0$.
2. $1/(1 + z + z^2)$ quanh $1$.
3. $1/(z^2 + 4)$ quanh $1 + i$.
:::

::: exercise exr:cif-estimates-examples {level=1}
1. Cho $f$ là hàm nguyên với $|f(z)| \le 10$ trên đường tròn $|z| = 2$. Chặn $|f'''(0)|$.
2. Cho $f$ là hàm nguyên với $|f(z)| \le e^{|z|}$ với mọi $z$. Chứng tỏ rằng $|f^{(n)}(0)| \le n! \, e^n / n^n$ với mỗi $n \ge 1$.
:::

::: exercise exr:cif-growth {level=2}
Cho $f$ là hàm nguyên với $|f(z)| \le 1 + |z|^{3/2}$ với mọi $z$. Chứng tỏ rằng $f(z) = a + bz$ với các hằng số $a$ và $b$ nào đó, và $|a| \le 1$.
:::

::: exercise exr:cif-uniqueness {level=2}
Xác định xem có hàm $f$ chỉnh hình trên $\mathbb{D}$ với tính chất đã cho hay không, và tìm mọi hàm như vậy.

1. $f(1/n) = 1/n^2$ với mọi $n \ge 2$.
2. $f(1/(2n)) = f(1/(2n - 1)) = 1/n$ với mọi $n \ge 2$.
3. $|f(1/n)| \le e^{-n}$ với mọi $n \ge 2$.
:::

::: exercise exr:cif-max-disc {level=2}
Tìm giá trị lớn nhất và nhỏ nhất của $|f|$ trên đĩa đơn vị đóng, và các điểm đạt chúng, với $f(z) = z^2 - 1$ và với $f(z) = e^{z^2}$.
:::

::: exercise exr:cif-series {level=2}
Cho $S = \{ z : |\operatorname{Im} z| < \ln 2 \}$. Chứng tỏ rằng $F(z) = \sum_{n = 1}^{\infty} 2^{-n} \sin(nz)$ chỉnh hình trên $S$, và viết $F'$ dưới dạng một chuỗi. Gợi ý: $|\sin(x + iy)| \le \cosh y \le e^{|y|}$.
:::

::: exercise exr:cif-zeta-series {level=2}
Với $n \ge 1$ và $z \in \mathbb{C}$, đặt $n^{-z} = e^{-z \ln n}$. Chứng tỏ rằng $\zeta(z) = \sum_{n \ge 1} n^{-z}$ chỉnh hình trên nửa mặt phẳng $\operatorname{Re} z > 1$, và ở đó $\zeta'(z) = -\sum_{n \ge 2} (\ln n) \, n^{-z}$.
:::

::: exercise exr:cif-real-part-bounded {level=2}
1. Cho $f$ là hàm nguyên với $\operatorname{Re} f(z) \le 0$ với mọi $z$. Chứng tỏ rằng $f$ là hằng.
2. Cho $f$ là hàm nguyên, và giả sử có một đĩa $D(w, \delta)$ không chứa giá trị nào của $f$. Chứng tỏ rằng $f$ là hằng.
:::

::: exercise exr:cif-periodic {level=2}
Cho $f$ là hàm nguyên với $f(z + 1) = f(z)$ và $f(z + i) = f(z)$ với mọi $z$. Chứng tỏ rằng $f$ là hằng. Chương 13 nghiên cứu các hàm có hai chu kỳ được phép có cực điểm.
:::

::: exercise exr:cif-coefficients-compute {level=2 compute=true}
Hàm $f(z) = 1/(1 - z - z^2)$ có các hệ số Taylor $a_n = F_{n + 1}$, các số Fibonacci $1, 1, 2, 3, 5, \dots$, và các cực điểm của nó là $(-1 \pm \sqrt 5)/2$.

1. Dùng hàm Go của @alg:cif-coefficients với $a = 0$ để tính $a_{10}$ và $a_{20}$ với $r = 0.3$, $0.5$ và $0.6$ và $N = 32$, $64$ và $128$. So sánh với $F_{11} = 89$ và $F_{21} = 10946$.
2. Giải thích từ @eq:cif-aliasing vì sao sai số tương đối gần như bằng nhau với $a_{10}$ và $a_{20}$, và vì sao nó vào khoảng $(r \varphi)^N$ với $\varphi = (1 + \sqrt 5)/2$.
:::

::: exercise exr:cif-lean {level=2 lean=true}
Chứng minh định lý Liouville trong Lean với Mathlib: một hàm nguyên $f \colon \mathbb{C} \to \mathbb{C}$ với $\|f(z)\| \le M$ với mọi $z$ là hằng. Sau đó phát biểu định lý cơ bản của đại số cho một đa thức phức có bậc dương và chứng minh nó bằng bổ đề Mathlib `Complex.exists_root`.
:::

::: lean exr:cif-lean
:::

::: exercise exr:cif-mean-square {level=3}
Cho $f(z) = \sum_n a_n z^n$ chỉnh hình trên $D(0, R)$, và cho $0 < r < R$.

1. Chứng minh công thức Gutzmer $\frac{1}{2\pi} \int_0^{2\pi} |f(r e^{it})|^2 \, dt = \sum_{n = 0}^{\infty} |a_n|^2 r^{2n}$.
2. Suy ra $|a_n| r^n \le \max_{C(0, r)} |f|$, một chứng minh thứ hai của @thm:cif-estimates.
3. Suy ra nguyên lý môđun cực đại: nếu $|f(0)| \ge |f(z)|$ với mọi $|z| < R$, thì $f$ là hằng.
:::

::: exercise exr:cif-poisson {level=3}
Cho $f$ chỉnh hình trên một lân cận của đĩa đơn vị đóng, và cho $|z| < 1$. Chứng tỏ rằng
$$ f(z) = \frac{1}{2\pi} \int_0^{2\pi} f(e^{it}) \, \frac{1 - |z|^2}{|e^{it} - z|^2} \, dt . $$
Gợi ý: cộng vào công thức Cauchy tích phân của $f(\zeta) \bar z/(1 - \bar z \zeta)$, tích phân này bằng $0$. Chương 8 dùng công thức này cho hàm điều hòa.
:::

::: exercise exr:cif-real-on-real {level=3}
Cho $f$ là hàm nguyên và nhận giá trị thực trên trục thực. Chứng tỏ rằng $f(\bar z) = \overline{f(z)}$ với mọi $z$, và các hệ số Taylor của $f$ tại mỗi điểm thực là số thực.
:::

::: exercise exr:cif-polynomial-bound {level=3}
Cho $p$ là một đa thức bậc $n$ với $|p(z)| \le M$ trên đường tròn $|z| = 1$. Chứng tỏ rằng $|p(z)| \le M |z|^n$ với $|z| \ge 1$. Gợi ý: áp dụng nguyên lý môđun cực đại cho $z^n p(1/z)$.
:::

::: exercise exr:cif-general-derivatives {level=3}
Cho $U$ và $\Gamma$ như trong @thm:cif-general-formula, và cho $f$ chỉnh hình trên $U$. Chứng tỏ rằng với $z \in U \setminus \Gamma^*$ và $k \ge 0$,
$$ n(\Gamma, z) f^{(k)}(z) = \frac{k!}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{(\zeta - z)^{k + 1}} \, d\zeta . $$
:::

::: exercise exr:cif-dixon-lemma {level=4 source=dixon1971}
Cho $U$, $\Gamma$, $f$ và $g$ như trong chứng minh của @thm:cif-general-formula, và cho $h(z) = \frac{1}{2\pi i} \oint_\Gamma g(\zeta, z) \, d\zeta$.

1. Chứng tỏ rằng $g$ liên tục đều trên $\Gamma^* \times K$ với mỗi tập compact $K \subseteq U$, và suy ra $h$ liên tục.
2. Đổi thứ tự của các tích phân trên $\Gamma$ và trên biên của một tam giác trong $U$, và suy ra $h$ chỉnh hình mà không dùng @prop:cif-integral-holomorphic.
3. Chứng tỏ điều ngược lại của @thm:cif-general-formula: nếu $\oint_\Gamma f = 0$ với mọi $f$ chỉnh hình trên $U$, thì $n(\Gamma, a) = 0$ với mỗi $a \notin U$.
:::

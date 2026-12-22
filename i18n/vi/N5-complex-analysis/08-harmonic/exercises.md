---
title: Bài tập
source: content/N5-complex-analysis/08-harmonic/exercises.md
source_hash: "ce34c45b"
translator: agent
reviewed_by: ""
---

::: exercise exr:harm-conjugates {level=1}
Với mỗi hàm sau, hãy tìm một liên hợp điều hòa, và một hàm chỉnh hình $f$ với $\operatorname{Re} f = u$.

1. $u = x^2 - y^2 + 3xy$ trên $\mathbb{C}$.
2. $u = e^{-y} \sin x$ trên $\mathbb{C}$.
3. $u = \frac{y}{x^2 + y^2}$ trên $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:harm-poisson-trig {level=1}
Hãy tìm các tích phân Poisson của $g(t) = \cos^3 t$ và $g(t) = \sin t \cos t$ dưới dạng đa thức theo $x$ và $y$. Kiểm tra rằng mỗi đa thức đều điều hòa.
:::

::: exercise exr:harm-mean-x2y2 {level=1}
Cho $u = x^2 - y^2$ và $a = \alpha + i\beta$. Hãy tính trung bình của $u$ trên đường tròn $|z - a| = r$ bằng cách lấy tích phân trực tiếp, và kiểm tra rằng nó bằng $u(a)$ với mọi $r > 0$.
:::

::: exercise exr:harm-abs-cos {level=2}
Hãy giải bài toán Dirichlet trong đĩa với giá trị biên $g(\theta) = |\cos \theta|$, dưới dạng một chuỗi. Dùng $|\cos t| = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k \ge 1} \frac{(-1)^{k + 1}}{4k^2 - 1} \cos 2kt$. Tìm $u(0)$ và $u(1/2)$ với ba chữ số.
:::

::: exercise exr:harm-unbounded {level=2}
1. Chứng tỏ rằng $u = \operatorname{Im} z$ và $u = \operatorname{Im}(-1/z)$ điều hòa trên $\mathbb{H}$, liên tục tới trục thực (trừ điểm $0$ đối với hàm thứ hai), và bằng $0$ trên đó. Vậy bài toán Dirichlet trên một miền không bị chặn có thể có nhiều nghiệm.
2. Cho $u$ bị chặn và điều hòa trên $\mathbb{H}$, liên tục trên bao đóng của nó, và bằng $0$ trên $\mathbb{R}$. Dùng @thm:harm-schwarz-reflection và @cor:harm-liouville để chứng tỏ rằng $u = 0$.
:::

::: exercise exr:harm-half-plane {level=2}
Dùng @prop:harm-half-plane để tìm hàm điều hòa bị chặn trên $\mathbb{H}$ với giá trị biên $g(t) = \frac{1}{1 + t^2}$. Gợi ý: $g = \operatorname{Re} \frac{i}{t + i}$, và $\frac{i}{z + i}$ chỉnh hình và bị chặn trên $\mathbb{H}$.
:::

::: exercise exr:harm-source-vortex {level=2}
1. Cho $\Phi = \operatorname{Log} z$ trên mặt phẳng có vết cắt. Chứng tỏ rằng vận tốc @eq:harm-velocity là $z/|z|^2$, và nó thác triển được lên $\mathbb{C} \setminus \{0\}$. Tìm các đường dòng, và chứng tỏ rằng thông lượng của vận tốc ra khỏi mỗi đường tròn $|z| = r$ bằng $2\pi$. Dòng chảy này là một nguồn.
2. Làm tương tự với $\Phi = -i \operatorname{Log} z$. Chứng tỏ rằng vận tốc là $iz/|z|^2$, các đường dòng là các đường tròn, và lưu số $\oint v \cdot T \, ds$ quanh $|z| = r$ bằng $2\pi$. Dòng chảy này là một xoáy.
:::

::: exercise exr:harm-step {level=2}
Chứng minh @eq:harm-step. Dùng chuỗi Fourier $g(t) = \frac{1}{2} + \frac{2}{\pi} \sum_{k \text{ lẻ}} \frac{\sin kt}{k}$ trong @eq:harm-poisson-series, và chuỗi $\operatorname{Log} \frac{1 + z}{1 - z} = 2 \sum_{k \text{ lẻ}} \frac{z^k}{k}$ với $|z| < 1$. Sau đó chứng tỏ rằng $\operatorname{Arg} \frac{1 + z}{1 - z} = \arctan \frac{2r \sin\theta}{1 - r^2}$.
:::

::: exercise exr:harm-schwarz-example {level=2}
Cho $g(t) = \frac{1}{5 - 4\cos t}$. Chứng tỏ rằng $g = \frac{1}{3} P_{1/2}$. Hãy tìm hàm chỉnh hình $f$ trên một lân cận của $\bar{\mathbb{D}}$ với $\operatorname{Re} f = g$ trên đường tròn và $f(0)$ thực, trước hết từ @prop:harm-schwarz-formula và sau đó từ @eq:harm-kernel-complex.
:::

::: exercise exr:harm-poisson-proof {level=3}
Bài tập này chứng minh @thm:harm-poisson-formula từ công thức tích phân Cauchy. Cho $f$ chỉnh hình trên $D(0, R)$ với $R > 1$, và cho $0 < |z| < 1$.

1. Đặt $z^* = 1/\bar z$. Chứng tỏ rằng $\oint_{|\zeta| = 1} \frac{f(\zeta)}{\zeta - z^*} \, d\zeta = 0$.
2. Chứng tỏ rằng với $|\zeta| = 1$,
$$ \frac{1}{\zeta - z} - \frac{1}{\zeta - z^*} = \frac{1}{\zeta} \cdot \frac{1 - |z|^2}{|\zeta - z|^2} . $$
3. Kết luận rằng $f(z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{1 - |z|^2}{|e^{it} - z|^2} f(e^{it}) \, dt$, và suy ra @eq:harm-poisson cho $u = \operatorname{Re} f$.
:::

::: exercise exr:harm-dirichlet-proof {level=3}
Cho $g$ có chu kỳ $2\pi$, bị chặn, và liên tục trừ tại hữu hạn bước nhảy trong $[0, 2\pi)$.

1. Chứng tỏ rằng $P[g]$ điều hòa trên $\mathbb{D}$.
2. Điều chỉnh chứng minh của @thm:harm-dirichlet-disc để chứng tỏ rằng $P[g](z) \to g(\theta_0)$ khi $z \to e^{i\theta_0}$ nếu $g$ liên tục tại $\theta_0$.
3. Tại một bước nhảy $\theta_0$ với các giới hạn một phía $g(\theta_0^-)$ và $g(\theta_0^+)$, chứng tỏ rằng $P[g](re^{i\theta_0}) \to \frac{1}{2} \big( g(\theta_0^-) + g(\theta_0^+) \big)$ khi $r \to 1$. Gợi ý: trừ đi một bội của hàm trong @eq:harm-step, quay một góc $\theta_0$.
:::

::: exercise exr:harm-harnack-proof {level=3}
Cho $u \ge 0$ điều hòa trên $D(a, R)$.

1. Dùng @thm:harm-harnack để chứng tỏ rằng $|\nabla u(a)| \le \frac{2}{R} u(a)$. Gợi ý: so sánh $u(a + he)$ với $u(a)$ với một vectơ đơn vị $e$ và $h > 0$ nhỏ.
2. Chứng tỏ rằng hằng số $2$ là tốt nhất có thể, với hàm $\operatorname{Re} \frac{1 + z}{1 - z}$ trên $\mathbb{D}$.
3. Suy ra lại @cor:harm-liouville: một hàm điều hòa dương trên $\mathbb{C}$ có gradient bằng $0$.
:::

::: exercise exr:harm-reflection-proof {level=3}
1. Cho $f$ chỉnh hình trên một tập mở $W$, và cho $W^* = \{ \bar z : z \in W \}$. Dùng các tỉ sai phân để chứng tỏ rằng $z \mapsto \overline{f(\bar z)}$ chỉnh hình trên $W^*$.
2. Chứng minh phần 2 của @thm:harm-schwarz-reflection theo cách thứ hai, bằng [[morera-theorem|định lý Morera]]. Trước hết chứng tỏ rằng $\oint_{\partial T} F(z) \, dz = 0$ với một tam giác $T \subseteq U$ có một cạnh nằm trên $I$. Dịch cạnh này lên trên một khoảng $\varepsilon$, và dùng tính liên tục đều của $F$ trên các tập compact.
:::

::: exercise exr:harm-perron {level=4 source=perron1923}
Một hàm liên tục $v$ trên một tập mở $U$ là điều hòa dưới khi mỗi $a \in U$ có một bán kính $\rho_a$ với $v(a) \le \frac{1}{2\pi} \int_0^{2\pi} v(a + re^{it}) \, dt$ với $0 < r < \rho_a$. Cho $U$ là một miền bị chặn và $g$ liên tục trên $\partial U$.

1. Chứng tỏ rằng một hàm điều hòa dưới thỏa mãn nguyên lý cực đại, và giá trị lớn nhất của hai hàm điều hòa dưới là hàm điều hòa dưới.
2. Cho $v$ điều hòa dưới và $\bar D(a, r) \subseteq U$. Thay $v$ trên $D(a, r)$ bằng tích phân Poisson của các giá trị của nó trên đường tròn. Chứng tỏ rằng hàm mới điều hòa dưới và không nhỏ hơn $v$.
3. Cho $\mathcal{P}$ là tập các hàm điều hòa dưới $v$ trên $U$ với $\limsup_{z \to \zeta} v(z) \le g(\zeta)$ với $\zeta \in \partial U$, và đặt $u = \sup_{v \in \mathcal{P}} v$. Dùng các phần 1 và 2 và @thm:harm-harnack-principle để chứng tỏ rằng $u$ điều hòa. Đây là phương pháp Perron.
4. Cho $U = D'(0, 1)$, $g = 0$ trên đường tròn đơn vị và $g(0) = 1$. Chứng tỏ rằng $u = 0$, nên bài toán Dirichlet không có nghiệm. Gợi ý: với $v \in \mathcal{P}$ và $\varepsilon > 0$, áp dụng nguyên lý cực đại cho $v + \varepsilon \log |z|$.
:::

::: exercise exr:harm-harnack-removable {level=4 source=harnack1887}
Cho $u$ điều hòa và bị chặn trên đĩa thủng $D'(0, 1)$.

1. Cho $w$ là nghiệm của bài toán Dirichlet trên $D(0, 1/2)$ với các giá trị biên của $u$, và đặt $h = u - w$ trên $0 < |z| \le 1/2$. Với $\varepsilon > 0$, chứng tỏ rằng $h + \varepsilon \log(2|z|) \le 0$, bằng nguyên lý cực đại trên các hình vành khăn $\delta < |z| < 1/2$.
2. Cho $\varepsilon \to 0$, và làm tương tự với $-h$. Kết luận rằng $u = w$, nên $u$ thác triển thành một hàm điều hòa trên $D(0, 1)$.
3. Chứng tỏ rằng $\log |z|$ không thác triển được. Giả thiết nào không thỏa mãn?
:::

::: exercise exr:harm-compute {level=2 compute=true}
1. Với `examples/N5/poisson` hoặc chương trình của riêng bạn, hãy tính tích phân Poisson của $|\cos t|$ tại $z = 0.5$ với $N = 16$, $64$ và $256$. So sánh với @exr:harm-abs-cos. Sai số giảm nhanh đến mức nào, và tại sao nó chậm hơn so với một đa thức lượng giác?
2. Giải cùng bài toán đó bằng phương pháp giảm dư với $m = 20$, $40$ và $80$, và so sánh giá trị tại nút $z = 0.5$ với tích phân Poisson.
:::

::: exercise exr:harm-lean {level=2 lean=true}
Mathlib phát biểu tính chất giá trị trung bình dưới dạng `InnerProductSpace.HarmonicOnNhd.circleAverage_eq`. Nếu $f$ điều hòa trên một lân cận của `closedBall c |R|` thì `circleAverage f c R = f c`. Dùng nó để chứng tỏ rằng với hai hàm điều hòa $u$ và $w$ trên một lân cận như vậy, trung bình trên đường tròn của $u - w$ bằng $u(c) - w(c)$.
:::

::: lean exr:harm-lean
:::

---
title: Bài tập
source: content/N6-measure/09-radon-nikodym/exercises.md
source_hash: "843e2f37"
translator: agent
reviewed_by: ""
---

::: exercise exr:radn-hahn-line {level=1}
Cho $\nu = f \cdot m$ trên $[0, 3]$ với $f(x) = x - 1$. Tìm một phân tích Hahn của $\nu$, và các khối lượng $\nu^+([0, 3])$, $\nu^-([0, 3])$ và $|\nu|([0, 3])$.
:::

::: exercise exr:radn-dirac-lebesgue {level=1}
Trên $\mathcal{B}(\mathbb{R})$, có $\delta_0 \ll m$ không? Có $m \ll \delta_0$ không? $\delta_0$ và $m$ có kỳ dị lẫn nhau không?
:::

::: exercise exr:radn-twice {level=1}
Cho $\mu$ là σ-hữu hạn. Tìm $\frac{d(2\mu)}{d\mu}$ và $\frac{d\mu}{d(2\mu)}$.
:::

::: exercise exr:radn-variation-sup {level=2}
Cho $\nu$ là một độ đo có dấu. Chứng minh rằng $|\nu|(A)$ là giá trị lớn nhất của $\sum_{i=1}^{k} |\nu(A_i)|$ trên các phân hoạch của $A$ thành các tập đo được $A_1, \dots, A_k$. Với $\nu = f \cdot \mu$, suy ra rằng giá trị lớn nhất này là $\int_A |f| \, d\mu$.
:::

::: exercise exr:radn-chain-three {level=2}
Trên $(0, \infty)$ cho $\mu = m$, $\nu(A) = \int_A e^{-x} \, dx$ và $\lambda(A) = \int_A x e^{-x} \, dx$. Dùng @prop:radn-chain-rule để tìm $\frac{d\lambda}{d\nu}$. Sau đó chứng minh rằng $\frac{d\mu}{d\nu} = 1 / \frac{d\nu}{d\mu}$.
:::

::: exercise exr:radn-dirac-plus-lebesgue {level=2}
Tìm phân tích Lebesgue của $\delta_0 + m$ đối với $m$. Sau đó chứng minh rằng $m \ll \delta_0 + m$, và tìm $\frac{dm}{d(\delta_0 + m)}$.
:::

::: exercise exr:radn-partition {level=2}
Cho $\Omega = \{1, \dots, 6\}$ với xác suất đều, $f(\omega) = \omega^2$, và $\mathcal{G}$ là σ-đại số sinh bởi $\{1, 2, 3\}$ và $\{4, 5, 6\}$. Tìm $\mathbb{E}[f \mid \mathcal{G}]$, và kiểm tra @prop:radn-tower với $\mathcal{H} = \{\emptyset, \Omega\}$.
:::

::: exercise exr:radn-hahn-proof {level=3}
Chứng minh bước mà chứng minh của @thm:radn-hahn coi là hiển nhiên: một độ đo có dấu thì bị chặn. Giả sử $\sup_A \nu(A) = \infty$, và dựng các tập rời nhau $D_1, D_2, \dots$ với $|\nu(D_k)| \ge 1$.
:::

::: exercise exr:radn-jordan-proof {level=3}
Chứng minh tính duy nhất trong @thm:radn-jordan: nếu $\nu = \lambda_1 - \lambda_2$ với các độ đo hữu hạn $\lambda_1 \perp \lambda_2$, thì $\lambda_1 = \nu^+$ và $\lambda_2 = \nu^-$.
:::

::: exercise exr:radn-rn-proof {level=3}
Hoàn thành chứng minh của @thm:radn-radon-nikodym. Chứng minh rằng hai đạo hàm bằng nhau $\mu$-hầu khắp nơi, và chứng minh trường hợp một độ đo có dấu $\nu \ll \mu$.
:::

::: exercise exr:radn-epsilon-delta-proof {level=3}
Chứng minh @thm:radn-epsilon-delta. Sau đó chứng tỏ rằng nó sai với độ đo $\nu(A) = \int_A \frac{dx}{x}$ trên $(0, 1)$, và chỉ ra bước nào của chứng minh không còn đúng.
:::

::: exercise exr:radn-radon1913 {level=4 source=radon1913}
Công trình của Radon [@radon1913] đã chứng minh rằng một hàm tập liên tục tuyệt đối trên $\mathbb{R}^n$ có một mật độ. Cho $\nu$ là một độ đo Borel hữu hạn trên $[0, 1]$, và $K > 0$. Chứng minh rằng $\nu(I) \le K m(I)$ với mọi khoảng $I \subseteq [0, 1]$ khi và chỉ khi $\nu = g \cdot m$ với $0 \le g \le K$.
:::

::: exercise exr:radn-nikodym1930 {level=4 source=nikodym1930}
Nikodym [@nikodym1930] đã chứng minh định lý cho các không gian độ đo trừu tượng. Cho $\mu$ là một độ đo hữu hạn, và $\nu \ll \mu$ là một độ đo bất kỳ, nói chung không σ-hữu hạn. Chứng minh rằng $\nu = g \cdot \mu$ với một hàm đo được $g : X \to [0, \infty]$. Dùng các tập trên đó $\nu$ là σ-hữu hạn.
:::

::: exercise exr:radn-compute {level=2 compute=true}
Với gói Go `radon`, gói cài đặt @alg:radn-dyadic, lấy $\mu = m$ trên $[0, 1]$, và tìm các tỉ số tại các mức $n = 4$, $8$, $16$ và $24$.

1. Với $\nu$ có $F(x) = x^2$, tại các điểm $x = 0.3$ và $x = 0.5$. Bạn chờ đợi các giới hạn nào?
2. Với độ đo Cantor, với $F = c$, tại các điểm $x = 0.5$ và $x = \frac14$.
:::

::: exercise exr:radn-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `μ : Measure α`. Chứng minh rằng `μ.withDensity 1 = μ` bằng `MeasureTheory.withDensity_one`, và rằng độ đo có mật độ hằng $2$ là `2 • μ`.
:::

---
title: "Lời giải"
source: content/D9-boolean-functions/10-majority-is-stablest/solutions.md
source_hash: "61d64cec"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mjst-halfspaces

Phần 3 cho $\Lambda_{-1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin(-1/2)}{2\pi} = \frac{1}{4} - \frac{1}{12} = \frac{1}{6}$. Theo @eq:mjst-reflection với $\rho = -\frac{1}{2}$, ta có $\Lambda_{-1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{2} - \Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{2} - \frac{1}{3} = \frac{1}{6}$.
:::

::: answer chk:mjst-matrix

Với $\rho < 0$, phần 1 của @lem:mjst-matrix cho $J_{aa} = -\rho \varphi_\rho(s, t)/\varphi(s)^2 > 0$. Vậy $a \mapsto J(a, \frac{1}{2})$ là hàm lồi, và thiết diện này đổi tính lồi lõm. Trên đường chéo, đạo hàm cấp hai $2(1 - \rho) \varphi_\rho(s, s)/\varphi(s)^2$ vẫn dương, nên $a \mapsto J(a, a)$ vẫn là hàm lồi.
:::

::: answer chk:mjst-borell

Ở đây $J(f(G), f(G')) = \mathbf{1}\{G \in H, G' \in H\}$, vì $J(1, 1) = 1$ và $J(a, 0) = J(0, b) = 0$ theo phần 2 của @prop:mjst-lambda. Vậy theo phần 1 của @prop:mjst-lambda, vế trái bằng $\Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{3}$, và vế phải là $J(\frac{1}{2}, \frac{1}{2})$, cũng bằng $\frac{1}{3}$. Nửa không gian đạt dấu bằng. Các Bước 1 đến 3 cần các giá trị trong $[\varepsilon, 1 - \varepsilon]$ để các đạo hàm của $J$ vẫn bị chặn, còn $1_H$ nhận các giá trị $0$ và $1$. Bước 4 xử lý trường hợp này: bước đó áp dụng các Bước 1 đến 3 cho $\varepsilon + (1 - 2\varepsilon) 1_H$ rồi cho $\varepsilon \to 0$.
:::

::: answer chk:mjst-theorem

1. $\mathrm{Maj}_3 = \frac{1}{2}(x_1 + x_2 + x_3) - \frac{1}{2} x_1 x_2 x_3$, nên $\hat{f}(\{1\}) = \frac{1}{4}$ và $\hat{f}(\{1, 2, 3\}) = -\frac{1}{4}$. Do đó $\operatorname{Inf}_1^{\le 1}[f] = \frac{1}{16}$ và $\operatorname{Inf}_1[f] = \frac{1}{16} + \frac{1}{16} = \frac{1}{8}$.
2. Bước 1 dùng $\rho \ge 0$ khi chặn $s \rho^s$ bởi $\rho/(1 - \rho)$. Với $\rho < 0$, bước này vẫn đúng sau khi lấy giá trị tuyệt đối, với $\lvert \rho \rvert$ thay cho $\rho$. Bước 4 cần $\rho \ge 0$, vì bước đó dùng phần 1 của @cor:mjst-borell-stability. Các Bước 2, 3 và 5 đúng với mọi $\rho$.
:::

::: answer chk:mjst-elections

Mỗi phiếu bị đọc sai với xác suất $\delta = 0.1$, nên $\rho = 1 - 2\delta = 0.8$. Theo @thm:nstb-majority và @eq:mjst-agree, giới hạn bằng $\frac{1}{2} + \frac{1}{\pi} \arcsin 0.8 = 0.79517$.
:::

::: answer chk:mjst-max-cut

Với $f = x_1 x_2$, ta có $\operatorname{Stab}_{-1/2}[f] = \frac{1}{4}$, nên theo @eq:mjst-accept, hàm này qua phép thử với xác suất $\frac{1}{2} - \frac{1}{8} = \frac{3}{8}$. Với $f = -\mathrm{Maj}_3$, ta có $\operatorname{Stab}_\rho[f] = \frac{3}{4} \rho + \frac{1}{4} \rho^3 = -\frac{13}{32}$, nên hàm này qua phép thử với xác suất $\frac{1}{2} + \frac{13}{64} = \frac{45}{64}$. Xác suất này lớn hơn cận $\frac{2}{3}$, nhưng $\operatorname{Inf}_1^{\le 1}[-\mathrm{Maj}_3] = \frac{1}{4}$, nên hàm này không thỏa mãn giả thiết với $k \ge 1$ và $\delta < \frac{1}{4}$. Hàm $x_1 x_2$ có $\operatorname{Inf}_i^{\le k} = 0$ với $k \le 1$ và $\operatorname{Inf}_i^{\le k} = 1$ với $k \ge 2$. Vậy với $\delta < 1$, hàm này chỉ thỏa mãn giả thiết khi bậc $k$ của định lý bằng $0$ hoặc $1$. Dù thế nào, xác suất $\frac{3}{8}$ của hàm này cũng nhỏ hơn $\frac{2}{3}$.
:::

::: answer chk:mjst-isoperimetry

Đẳng thức $\gamma_2(D) = 1 - e^{-R^2/2} = \frac{1}{2}$ cho $R = \sqrt{2 \ln 2} = 1.17741$. Khi đó $\gamma_2^+(D) = R e^{-R^2/2} = R/2 = 0.58871$. Cận bằng $I(\frac{1}{2}) = \varphi(0) = 0.39894$, và cận này nhỏ hơn, đúng như @cor:mjst-isoperimetry khẳng định.
:::

## Bài tập

::: solution exr:mjst-lambda-ends

Đặt $s = \Phi^{-1}(a)$, $t = \Phi^{-1}(b)$, và viết $V = \rho U + \sigma Z$, trong đó $U$ và $Z$ độc lập và có phân phối chuẩn tắc, còn $\sigma = \sqrt{1 - \rho^2}$. Khi $\rho \to 1$, $V \to U$ tại mỗi điểm của không gian mẫu. Tại những điểm có $U \ne t$, hàm chỉ thị của $\{V \le t\}$ dần tới hàm chỉ thị của $\{U \le t\}$, và $\Pr[U = t] = 0$. Theo định lý hội tụ bị trội, $\Lambda_\rho(a, b) \to \Pr[U \le s, U \le t] = \Phi(\min(s, t)) = \min(a, b)$. Các trường hợp $t = \pm \infty$ không cần lấy giới hạn. Khi $\rho \to -1$, @eq:mjst-reflection cho $\Lambda_\rho(a, b) = a - \Lambda_{-\rho}(a, 1 - b) \to a - \min(a, 1 - b) = \max(a + b - 1, 0)$.
:::

::: solution exr:mjst-halfspace-given

Tập $H$ có độ đo $\frac{1}{2}$, và theo các phần 1 và 3 của @prop:mjst-lambda, xác suất có điều kiện bằng $\Lambda_\rho(\frac{1}{2}, \frac{1}{2})/\frac{1}{2} = \frac{1}{2} + \frac{\arcsin \rho}{\pi}$. Giá trị này bằng $\frac{2}{3}$ với $\rho = \frac{1}{2}$ và bằng $\frac{1}{3}$ với $\rho = -\frac{1}{2}$.
:::

::: solution exr:mjst-quotient-half

Ta có $\arccos(-\frac{1}{2}) = \frac{2\pi}{3}$, nên $q(-\frac{1}{2}) = \frac{2/3}{3/4} = \frac{8}{9} = 0.88889$. Theo phần 2 của @lem:mjst-quotient, $q^* = 0.87857 < \frac{8}{9}$. Phần 1 cũng chỉ ra điều này: với $\theta = \frac{2\pi}{3}$, ta có $\tan(\theta/2) = \sqrt{3} \ne \theta$. Vậy $\rho^* \ne -\frac{1}{2}$, và $\rho^*$ là điểm cực tiểu duy nhất.
:::

::: solution exr:mjst-product

Ta có $\hat{F}(\emptyset) = \frac{1}{2}$ và $\hat{F}(\{1, 2\}) = \frac{1}{2}$. Với $\varepsilon = \frac{1}{100}$, ta có $k(\varepsilon) = \lfloor 4.6052/4.3944 \rfloor = 1$, và $\operatorname{Inf}_i^{\le 1}[F] = 0 \le \varepsilon$ với mọi $i$. Với $\varepsilon = 10^{-4}$, ta có $k(\varepsilon) = \lfloor 9.2103/4.3944 \rfloor = 2$ và $\operatorname{Inf}_1^{\le 2}[F] = \frac{1}{4} > \varepsilon$. Theo @prop:nstb-stability, $\operatorname{Stab}_{0.9}[F] = \frac{1}{4} + \frac{0.81}{4} = 0.4525$, còn $\Lambda_{0.9}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin 0.9}{2\pi} = 0.42822$. Điều này không mâu thuẫn: $\psi(\frac{1}{100}) = 0.33162$ và $C_{0.9} = 39$, nên số hạng sai số bằng $12.93$.
:::

::: solution exr:mjst-best-rational

Ta có $\arcsin \frac{1}{3} = 0.339837$, nên cận bằng $0.75 + 0.162260 = 0.91226$. Hàm độc tài có một độ ảnh hưởng bằng $1$, nên với mỗi $\delta < 1$, hàm này không thỏa mãn giả thiết $\operatorname{Inf}_i[f] \le \delta$.
:::

::: solution exr:mjst-triangle

Trong ba đỉnh, có hai đỉnh nhận cùng một dấu, nên mỗi lát cắt để lại ít nhất một cạnh không bị cắt, và các dấu $+, +, -$ cắt hai cạnh. Vậy $\mathrm{Opt}(\Gamma) = \frac{2}{3}$. Với các vectơ đơn vị, $0 \le \lvert v_1 + v_2 + v_3 \rvert^2 = 3 + 2 \sum \langle v_i, v_j \rangle$, trong đó tổng lấy trên ba cạnh. Vậy tổng này ít nhất là $-\frac{3}{2}$, và
$$ \frac{1}{3} \sum \frac{1 - \langle v_i, v_j \rangle}{2} \le \frac{1}{3} \cdot \frac{3 + 3/2}{2} = \frac{3}{4} . $$
Ba vectơ đơn vị trong một mặt phẳng, từng cặp tạo với nhau góc $\frac{2\pi}{3}$, có tổng bằng $0$ và đạt giá trị này. Vậy $\mathrm{SDP}(\Gamma) = \frac{3}{4}$, và $\mathrm{Opt}/\mathrm{SDP} = \frac{8}{9} = 0.889$. Đây là $q(-\frac{1}{2})$ của @exr:mjst-quotient-half, lớn hơn $q^* = 0.87857$.
:::

::: solution exr:mjst-quotient-digits

Đặt $k(\theta) = 1 - \cos\theta - \theta \sin\theta$. Bắt đầu với $[\frac{\pi}{2}, \pi]$, trên đó $k$ đổi dấu từ $-$ sang $+$, và chia đôi khoảng $50$ lần theo dấu của $k$ tại điểm giữa. Khi đó $\theta^* = 2.331122$ và $q^* = 2\theta^*/(\pi(1 - \cos\theta^*)) = 0.878567$. Phép thử `TestQuotient` trong `examples/D9/stablest` làm việc này.
:::

::: solution exr:mjst-complement

Ta có $\Pr[G \notin A, G' \notin A] = 1 - \Pr[G \in A] - \Pr[G' \in A] + \Pr[G \in A, G' \in A]$, và cả $G$ lẫn $G'$ đều có phân phối $\gamma_n$. Hai nửa đường thẳng tạo thành phần bù của khoảng $I$ của @ex:mjst-two-sets, có độ đo $\frac{1}{2}$. Vậy độ ổn định của chúng bằng $1 - 1 + 0.27660 = 0.27660$, bằng độ ổn định của $I$.
:::

::: solution exr:mjst-not-boolean

Lấy hàm hằng $f = \mu$. Các độ ảnh hưởng của hàm này bằng $0$, và $\operatorname{Stab}_\rho[f] = \mu^2$. Theo @eq:mjst-angle với $s = t = \Phi^{-1}(\mu)$, hiệu $\Lambda_\rho(\mu, \mu) - \mu^2$ bằng $\frac{1}{2\pi}$ nhân với tích phân của một hàm dương trên $[0, \arcsin\rho]$, và hiệu này dương khi $\rho > 0$.
:::

::: solution exr:mjst-not-concave

Ma trận Hesse $H(p)$ đối xứng và có định thức âm, nên nó có một trị riêng dương $\lambda$, với một vectơ riêng đơn vị $e$. Đặt $g(\tau) = u(p + \tau e)$. Khi đó $g''(0) = e^{\top} H(p) e = \lambda > 0$, và $g''$ liên tục, nên $g'' > 0$ trên một khoảng $[-c, c]$ nào đó. Trên khoảng đó, $g$ lồi ngặt, nên $g(0) < \frac{1}{2}(g(-c) + g(c))$. Nếu $u$ lõm trên một hình tròn có tâm $p$ chứa $p \pm c e$, thì ta sẽ có $g(0) \ge \frac{1}{2}(g(-c) + g(c))$. Với các hình tròn nhỏ hơn, hãy dùng một $c$ nhỏ hơn.
:::

::: solution exr:mjst-few-coordinates

Theo @def:mjst-low-degree,
$$ \sum_{i = 1}^n \operatorname{Inf}_i^{\le k}[f] = \sum_{0 < \lvert S \rvert \le k} \lvert S \rvert \, \hat{f}(S)^2 \le k \sum_{S \ne \emptyset} \hat{f}(S)^2 = k \operatorname{Var}(f) , $$
theo @thm:wcub-parseval. Một hàm Boole $f$ có $\operatorname{Var}(f) \le \mathbb{E}[f^2] = 1$. Nếu có nhiều hơn $k/\delta$ tọa độ có $\operatorname{Inf}_i^{\le k}[f] > \delta$, thì tổng sẽ lớn hơn $k$.
:::

::: solution exr:mjst-signed

Đặt $F = \frac{1}{2}(1 + f)$. Hàm này có giá trị trong $[0, 1]$, có trung bình $\frac{1}{2}$ và có $\operatorname{Inf}_i[F] = \frac{1}{4} \operatorname{Inf}_i[f] \le \varepsilon$. Với một cặp tương quan với hệ số $\rho$, ta có $\mathbb{E}[f(x) f(y)] = 4 \mathbb{E}[F(x) F(y)] - 2 \mathbb{E}[F(x)] - 2\mathbb{E}[F(y)] + 1 = 4 \operatorname{Stab}_\rho[F] - 1$. Theo @thm:mjst-majority-stablest và phần 3 của @prop:mjst-lambda, giá trị này không vượt quá $4(\frac{1}{4} + \frac{\arcsin\rho}{2\pi}) - 1 + 4 C_\rho \psi(\varepsilon) = \frac{2}{\pi} \arcsin \rho + 4 C_\rho \psi(\varepsilon)$.
:::

::: solution exr:mjst-half-lines

Với các giá trị trong $\{0, 1\}$, phần 2 của @prop:mjst-lambda cho $\Lambda_\rho(1, 1) = 1$ và $\Lambda_\rho(1, 0) = \Lambda_\rho(0, 1) = \Lambda_\rho(0, 0) = 0$. Vậy với $f = 1_A$ và $g = 1_B$, vế trái của @eq:mjst-borell bằng $\Pr[G \in A, G' \in B]$, và vế phải bằng $\Lambda_\rho(a, b)$. Với hai nửa đường thẳng cùng hướng, phần 1 của @prop:mjst-lambda cho dấu bằng. Với $B = [-t, \infty)$, ta có $\Pr[G' \in B] = 1 - \Phi(-t) = b$, và cặp $(G, -G')$ tương quan với hệ số $-\rho$. Vậy $\Pr[G \le s, G' \ge -t] = \Pr[G \le s, -G' \le t] = \Lambda_{-\rho}(a, b)$. Theo @eq:mjst-derivatives,
$$ \Lambda_\rho(a, b) - \Lambda_{-\rho}(a, b) = \int_{-\rho}^{\rho} \varphi_r(s, t) \, dr > 0 . $$
:::

::: solution exr:mjst-surface-limit

Đặt $s = \Phi^{-1}(a)$ và $\theta = \arccos \rho$. Bước 4 của chứng minh @cor:mjst-isoperimetry cho
$$ a - \Lambda_\rho(a, a) = \frac{1}{2\pi} \int_0^\theta e^{-s^2/(1 + \cos v)} \, dv . $$
Hàm dưới dấu tích phân liên tục và có giá trị $e^{-s^2/2}$ tại $v = 0$, nên tích phân bằng $\theta e^{-s^2/2} (1 + o(1))$ khi $\theta \to 0$. Ngoài ra $1 - \rho = 1 - \cos\theta = 2\sin^2(\theta/2)$, nên $\theta/\sqrt{1 - \rho} \to \sqrt{2}$. Do đó thương dần tới $\sqrt{2} \, e^{-s^2/2}/(2\pi) = \varphi(s)/\sqrt{\pi} = I(a)/\sqrt{\pi}$. Với $a = 0.3$ và $\rho = 1 - 10^{-6}$, một tổng theo quy tắc điểm giữa cho $0.196165$, so với giới hạn $0.196165$.
:::

::: solution exr:mjst-tightness

*Phần 1.* Trước hết cho $m = 2r$. Giá trị ở giữa $\binom{2r}{r} 4^{-r}$ là lớn nhất, và nó bằng $p_r = \prod_{j=1}^r \frac{2j - 1}{2j}$. Vì $(2j - 1)(2j + 1) \le (2j)^2$, ta có
$$ p_r^2 \le \prod_{j=1}^r \frac{2j - 1}{2j} \cdot \frac{2j}{2j + 1} = \frac{1}{2r + 1} . $$
Vậy $p_r \le 1/\sqrt{2r + 1} \le 1/\sqrt{m}$. Với $m = 2r + 1$, giá trị lớn nhất là $\binom{2r+1}{r} 2^{-2r-1} = p_r \cdot \frac{2r + 1}{2r + 2} \le p_r \le 1/\sqrt{2r + 1} = 1/\sqrt{m}$. Cho $S_{-i}$ là tổng các $x_j$ với $j \ne i$, và đặt $c = u\sqrt{n}$. Giá trị $f_n(x)$ thay đổi theo $x_i$ khi và chỉ khi $S_{-i} - 1 \le c < S_{-i} + 1$, tức là khi $S_{-i} \in (c - 1, c + 1]$. Các giá trị của $S_{-i}$ cách nhau những bội của $2$, nên có nhiều nhất một giá trị nằm trong khoảng này. Với $m = n - 1$, xác suất để giá trị này thay đổi không vượt quá $1/\sqrt{n - 1}$. Với một hàm có các giá trị $0$ và $1$, $\operatorname{Inf}_i[f_n]$ bằng một phần tư xác suất này, nên $\operatorname{Inf}_i[f_n] \le 1/\sqrt{n - 1}$.

*Phần 2.* Cho $(x, y)$ tương quan với hệ số $\rho$. Các cặp $(x_i, y_i)$ độc lập, có trung bình $0$, phương sai $1$ và hiệp phương sai $\rho$. Theo @thm:lind-multivariate, $(S_n/\sqrt{n}, S'_n/\sqrt{n})$ hội tụ yếu tới $(U, V)$, trong đó $S_n = \sum x_i$ và $S'_n = \sum y_i$. Biên của góc phần tư $\{U \le u, V \le u\}$ nằm trên hai đường thẳng, là một tập có độ đo không đối với phân phối của $(U, V)$, vì $\lvert \rho \rvert < 1$. Vậy xác suất của góc phần tư hội tụ, và $\operatorname{Stab}_\rho[f_n] = \Pr[S_n \le c, S'_n \le c] \to \Lambda_\rho(\mu, \mu)$. Theo cách tương tự, $\mathbb{E}[f_n] = \Pr[S_n \le c] \to \Phi(u) = \mu$.
:::

::: solution exr:mjst-lean-dictator

Các cặp có $x \ne y$ là $(\mathrm{false}, \mathrm{true})$ và $(\mathrm{true}, \mathrm{false})$, mỗi cặp có trọng số $\frac{1 - \rho}{4}$. Tổng của chúng bằng $\frac{1 - \rho}{2}$. Trong Lean, `simp` viết ra hai tổng trên `Bool` và quyết định bốn điều kiện, rồi `ring` hoàn tất chứng minh. Lean cùng Mathlib chấp nhận chứng minh này.

```lean
theorem dictator_accept (ρ : ℝ) :
    ∑ x : Bool, ∑ y : Bool, (if x = y then (0 : ℝ) else w ρ x y) = (1 - ρ) / 2 := by
  simp [w]
  ring
```
:::

---
title: "Phương pháp Cook"
source: content/N12-spectral-theory/12-scattering/03-scat-cook.md
source_hash: "9b955cc7"
translator: agent
reviewed_by: ""
---

Để chứng minh $\Omega(t) \varphi$ hội tụ, ta lấy đạo hàm của nó. Nếu $\varphi \in D(H_0)$ và $D(H_0) \subset D(H)$, đạo hàm là $i e^{itH} (H - H_0) e^{-itH_0} \varphi$, và nó khả tích khi $V e^{-itH_0} \varphi$ giảm đủ nhanh. Đó là **phương pháp Cook**.

::: theorem thm:scat-cook (Phương pháp Cook)
Cho $H_0$ là một toán tử tự liên hợp, $V$ đối xứng với $D(H_0) \subset D(V)$, và $H = H_0 + V$ tự liên hợp trên $D(H_0)$. Giả sử một tập trù mật $\mathcal{D} \subset D(H_0)$ thỏa mãn
$$ \int_1^\infty \lVert V e^{-itH_0} \varphi \rVert \, dt < \infty \qquad (\varphi \in \mathcal{D}) . $$ {#eq:scat-cook}
Khi đó $\Omega_+$ tồn tại. Điều tương tự đúng cho $\Omega_-$ với $\int_{-\infty}^{-1}$.
:::

::: proof
Cho $\varphi \in D(H_0)$ và $u(t) = e^{-itH_0} \varphi$. Vectơ này nằm trong $D(H_0) = D(H)$ và có $H_0 u(t) = e^{-itH_0} H_0 \varphi$. Với $h \ne 0$,
$$ \frac{\Omega(t + h) \varphi - \Omega(t) \varphi}{h} = e^{i(t + h)H} \, \frac{u(t + h) - u(t)}{h} + \frac{e^{i(t + h)H} - e^{itH}}{h} \, u(t) . $$
Khi $h \to 0$, phân thức thứ nhất dần tới $-i H_0 u(t)$, và $e^{i(t + h)H}$ bị chặn bởi $1$ và liên tục mạnh, nên số hạng thứ nhất dần tới $-i e^{itH} H_0 u(t)$; số hạng thứ hai dần tới $i e^{itH} H u(t)$ theo @thm:ston-stone. Do đó
$$ \frac{d}{dt} \Omega(t) \varphi = i e^{itH} V e^{-itH_0} \varphi . $$
Đạo hàm này liên tục theo $t$. Thật vậy, vì $V$ đối xứng nên nó đóng hóa được. Theo định lý đồ thị đóng (@thm:omap-closed-graph), nó bị chặn từ $D(H_0)$ với chuẩn đồ thị vào $\mathcal{H}$, và $t \mapsto u(t)$ liên tục theo chuẩn đồ thị. Do đó, với $\varphi \in \mathcal{D}$ và $1 \le s < t$,
$$ \lVert \Omega(t) \varphi - \Omega(s) \varphi \rVert = \Big\lVert \int_s^t e^{iuH} V e^{-iuH_0} \varphi \, du \Big\rVert \le \int_s^t \lVert V e^{-iuH_0} \varphi \rVert \, du , $$
và vế này dần tới $0$ khi $s \to \infty$ theo @eq:scat-cook. Vậy $\Omega(t) \varphi$ thỏa mãn điều kiện Cauchy nên hội tụ. Với $\varphi$ bất kỳ và $\varepsilon > 0$, lấy $\varphi' \in \mathcal{D}$ với $\lVert \varphi - \varphi' \rVert < \varepsilon$. Vì $\lVert \Omega(t) \rVert = 1$, ta có $\lVert \Omega(t) \varphi - \Omega(s) \varphi \rVert < 2\varepsilon + \lVert \Omega(t) \varphi' - \Omega(s) \varphi' \rVert$, và giá trị này nhỏ hơn $3\varepsilon$ khi $s$ và $t$ lớn.
:::

Trong $\mathbb{R}^3$, chuyển động tự do phân tán: theo @prop:fpde-dispersion,
$$ \lVert e^{-itH_0} \varphi \rVert_\infty \le (4\pi |t|)^{-3/2} \lVert \varphi \rVert_1 \qquad (\varphi \in L^1 \cap L^2) . $$ {#eq:scat-dispersive}
Một thế trong $L^2$ cảm nhận chuẩn sup của bó sóng, và $|t|^{-3/2}$ khả tích ở vô cực.

::: theorem thm:scat-short-range (Các thế tầm ngắn)
Cho $V \in L^2(\mathbb{R}^3)$ thực và $H = -\Delta + V$ trên $H^2(\mathbb{R}^3)$. Khi đó $\Omega_\pm(H, -\Delta)$ tồn tại.
:::

::: proof
Theo @thm:krel-kato, $V$ là $H_0$-bị chặn với cận tương đối $0$, nên $H$ tự liên hợp trên $D(H_0)$ và $D(H_0) \subset D(V)$. Lấy $\mathcal{D}$ là không gian Schwartz, vốn trù mật trong $L^2$ và nằm trong $L^1 \cap H^2$. Với $\varphi \in \mathcal{D}$ và $|t| \ge 1$, theo @eq:scat-dispersive,
$$ \lVert V e^{-itH_0} \varphi \rVert_2 \le \lVert V \rVert_2 \, \lVert e^{-itH_0} \varphi \rVert_\infty \le \lVert V \rVert_2 \, (4\pi |t|)^{-3/2} \lVert \varphi \rVert_1 , $$
và $\int_1^\infty t^{-3/2} \, dt = 2$. Khi đó @thm:scat-cook cho cả hai giới hạn.
:::

@fig:scat-cook vẽ hàm dưới dấu tích phân trong @eq:scat-cook với một bó sóng Gauss. Với các bó sóng Gauss, ta tính được hàm này, và phương pháp Cook áp dụng được mỗi khi $|V(x)| \le C (1 + |x|)^{-\beta}$ với $\beta > 1$ (@exr:scat-cook-power).

::: figure fig:scat-cook {fig=n12-scat-cook width=0.95}
Đại lượng $\lVert V e^{-itH_0} \varphi \rVert$ theo $t$ trên các thang lôgarit, chia cho giá trị của nó tại $t = 0$, với $\varphi(x) = e^{-|x|^2/2}$ trong $\mathbb{R}^3$. Nét liền: $V = e^{-|x|^2}$, với hệ số góc $-\frac32$ khi $t$ lớn. Nét đứt: $V = (1 + |x|)^{-1}$, với hệ số góc $-1$, ứng với một hàm không khả tích.
:::

Với thế Coulomb $V = \gamma / |x|$, phương pháp Cook không dùng được, và các toán tử sóng cũng không tồn tại. Một bó sóng có vận tốc $v$ ở gần $vt$ tại thời điểm $t$, nên thế dọc theo đường đi của nó xấp xỉ $\gamma / (|v| t)$, và pha $\int V \, dt$ mà nó tích lũy tăng như $\log t$ (@fig:scat-coulomb). Dollard chứng minh rằng $\Omega_\pm$ không tồn tại và rằng các toán tử hiệu chỉnh
$$ \Omega^D_\pm = \operatorname*{s-lim}_{t \to \pm \infty} e^{itH} \exp\Big( -itH_0 - i \operatorname{sgn}(t) \frac{\gamma}{2 \sqrt{H_0}} \log |t| \Big) $$
thì tồn tại, với các tính chất của @thm:scat-intertwining [@reedsimon1979]. Ở đây $2\sqrt{H_0}$ là độ lớn vận tốc $|v|$ của một bó sóng tự do có năng lượng $H_0$.

::: figure fig:scat-coulomb {fig=n12-scat-coulomb width=0.95}
Pha $\Phi(t) = \int_0^t V(x(s)) \, ds$ dọc theo chuyển động cổ điển $\dot x = 2p$, $\dot p = -V'(x)$ trên một đường thẳng, từ $x = 1$, $p = 1$, theo $\log_{10} t$. Nét liền: thế Coulomb $V = 1/x$, với hệ số góc $\frac{\ln 10}{2 p_\infty} \approx 0.81$ theo $\log_{10} t$, tức là $\frac{1}{2 p_\infty}$ theo $\ln t$, trong đó $p_\infty = \sqrt 2$ là động lượng cuối cùng. Nét đứt: thế Yukawa $V = e^{-x}/x$, có pha hội tụ.
:::

::: check chk:scat-cook
1. Trong một chiều, $\lVert e^{-itH_0} \varphi \rVert_\infty$ giảm như $|t|^{-1/2}$. Chứng minh của @thm:scat-short-range có dùng được trong trường hợp đó không?
2. Hàm $1/|x|$ có thuộc $L^2(\mathbb{R}^3)$ không?
:::

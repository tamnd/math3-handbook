---
title: Độ cong có dấu và hàm góc
source: content/G3-curves-and-surfaces/02-global-plane-curves/01-gpc-signed.md
source_hash: "bab26bdc"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, một đường cong có thể uốn sang trái hoặc sang phải, và độ cong của Chương 1 không nhận ra sự khác biệt đó. Mục này gán cho độ cong một dấu. Sau đó nó viết vectơ tiếp tuyến đơn vị dưới dạng $(\cos\theta, \sin\theta)$ với một góc $\theta$ liên tục, và chứng tỏ rằng độ cong có dấu là tốc độ thay đổi của góc này. Nhờ góc đó, một đường cong phẳng có thể viết ra từ độ cong của nó bằng hai tích phân.

Trong suốt chương, $J(x, y) = (-y, x)$ là phép quay mặt phẳng một góc $\pi/2$, như trong cuốn N2. Với một góc $\alpha$ ta viết $\mathbf{e}(\alpha) = (\cos\alpha, \sin\alpha)$, để $J\mathbf{e}(\alpha) = \mathbf{e}(\alpha + \pi/2)$. Như trong Chương 1, $\boldsymbol{\beta}$ là một đường cong theo độ dài cung với $\mathbf{T} = \boldsymbol{\beta}'$, và $\boldsymbol{\gamma}$ là một đường cong chính quy với tham số bất kỳ.

## Độ cong có dấu

Cho $\boldsymbol{\beta}$ là một đường cong phẳng tốc độ đơn vị thuộc lớp $C^2$. Vì $\mathbf{T} \cdot \mathbf{T} = 1$ nên đạo hàm $\mathbf{T}'$ trực giao với $\mathbf{T}$, do đó nó là một bội của $J\mathbf{T}$.

::: definition def:gpc-signed-curvature (Độ cong có dấu)
**Độ cong có dấu** của một đường cong phẳng tốc độ đơn vị $\boldsymbol{\beta}$ thuộc lớp $C^2$ là hàm $\kappa_s$ với
$$ \mathbf{T}'(s) = \kappa_s(s)\, J\mathbf{T}(s) , \qquad \text{tức là,} \qquad \kappa_s = \mathbf{T}' \cdot J\mathbf{T} = \det(\mathbf{T}, \mathbf{T}') . $$ {#eq:gpc-signed}
:::

::: lean def:gpc-signed-curvature
:::

Độ cong là $\kappa = \lVert \mathbf{T}' \rVert = \lvert \kappa_s \rvert$. Dấu cho biết đường cong quay về phía nào: $\kappa_s > 0$ ở chỗ nó quay sang trái, ngược chiều kim đồng hồ, và $\kappa_s < 0$ ở chỗ nó quay sang phải. Cuốn N2 viết $k$ cho hàm này (@eq:cur-signed-curvature). Ở chỗ $\kappa_s \ne 0$, pháp tuyến chính là $\mathbf{N} = \pm J\mathbf{T}$ với dấu của $\kappa_s$. Pháp tuyến $J\mathbf{T}$ liên tục ở mọi nơi, kể cả ở chỗ đường cong có một điểm uốn và $\mathbf{N}$ nhảy.

::: proposition prop:gpc-signed-formula (Độ cong có dấu với tham số bất kỳ)
Cho $\boldsymbol{\gamma}(t) = (x(t), y(t))$ là một đường cong phẳng chính quy thuộc lớp $C^2$. Theo độ dài cung của $\boldsymbol{\gamma}$, độ cong có dấu của nó là
$$ \kappa_s = \frac{\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'')}{\lVert \boldsymbol{\gamma}' \rVert^3} = \frac{x'y'' - y'x''}{(x'^2 + y'^2)^{3/2}} . $$ {#eq:gpc-signed-formula}
:::

::: proof
Đặt $v = \lVert \boldsymbol{\gamma}' \rVert$, để $\mathbf{T} = \boldsymbol{\gamma}'/v$ và $d/ds = (1/v)\,d/dt$. Khi đó
$$ \frac{d\mathbf{T}}{ds} = \frac{1}{v}\Big( \frac{\boldsymbol{\gamma}''}{v} - \frac{v'}{v^2}\boldsymbol{\gamma}' \Big) . $$
Định thức tuyến tính theo từng cột và $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}') = 0$. Vậy $\det(\mathbf{T}, d\mathbf{T}/ds) = \det(\boldsymbol{\gamma}'/v, \boldsymbol{\gamma}''/v^2) = \det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'')/v^3$.
:::

::: example ex:gpc-signed-examples (Đường tròn, đường elip và đồ thị)
Đường tròn $(r\cos t, r\sin t)$ có $\boldsymbol{\gamma}' = (-r\sin t, r\cos t)$ và $\boldsymbol{\gamma}'' = (-r\cos t, -r\sin t)$, nên định thức bằng $r^2$ và $\kappa_s = r^2/r^3 = 1/r$. Khi đi theo chiều kim đồng hồ, dưới dạng $(r\cos t, -r\sin t)$, nó có $\kappa_s = -1/r$.

Đường elip $(a\cos t, b\sin t)$ với $a, b > 0$ có $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = ab\sin^2 t + ab\cos^2 t = ab$, nên
$$ \kappa_s(t) = \frac{ab}{(a^2\sin^2 t + b^2\cos^2 t)^{3/2}} . $$ {#eq:gpc-ellipse-curvature}
Với $a > b$, nó lớn nhất, bằng $a/b^2$, tại hai đầu $t = 0, \pi$ của trục dài, và nhỏ nhất, bằng $b/a^2$, tại hai đầu của trục ngắn.

Đồ thị $(t, f(t))$ của một hàm thuộc lớp $C^2$ có $\kappa_s = f''/(1 + f'^2)^{3/2}$. Dấu của nó là dấu của $f''$, nên đồ thị quay sang trái ở chỗ $f$ lồi.
:::

Độ cong có dấu phụ thuộc vào chiều mà đường cong chạy theo. Nếu $\tilde{\boldsymbol{\beta}}(s) = \boldsymbol{\beta}(-s)$ thì $\tilde{\mathbf{T}}(s) = -\mathbf{T}(-s)$ và $\tilde{\mathbf{T}}'(s) = \mathbf{T}'(-s)$, nên $\tilde\kappa_s(s) = \det(-\mathbf{T}, \mathbf{T}')(-s) = -\kappa_s(-s)$. Một phép dời hình thuận giữ nguyên $\kappa_s$, còn một phép đối xứng đổi dấu nó, như với độ xoắn trong @prop:scv-invariance (@exr:gpc-reflection-sign).

## Hàm góc

Vectơ tiếp tuyến đơn vị của một đường cong phẳng là một điểm của đường tròn đơn vị $S^1$, nên tại mỗi $s$ có một góc $\alpha$ với $\mathbf{T}(s) = \mathbf{e}(\alpha)$. Góc này chỉ được xác định sai khác một bội của $2\pi$. Ta muốn chọn nó sao cho nó thay đổi liên tục theo $s$.

::: definition def:gpc-angle-function (Hàm góc)
Cho $K \subseteq \mathbb{R}^m$ và cho $\boldsymbol{\varphi} : K \to S^1$ liên tục. Một **hàm góc** của $\boldsymbol{\varphi}$ là một hàm liên tục $\theta : K \to \mathbb{R}$ với $\boldsymbol{\varphi}(\mathbf{p}) = \mathbf{e}(\theta(\mathbf{p}))$ với mọi $\mathbf{p} \in K$. Một hàm góc của một đường cong phẳng chính quy là một hàm góc của vectơ tiếp tuyến đơn vị của nó.
:::

::: lean def:gpc-angle-function
:::

Chứng minh sự tồn tại của hàm góc dùng một sự kiện nhỏ về hai vectơ đơn vị $\mathbf{u}$ và $\mathbf{w}$ với $\mathbf{u} \cdot \mathbf{w} > 0$. Đặt
$$ \operatorname{ang}(\mathbf{u}, \mathbf{w}) = \arcsin \det(\mathbf{u}, \mathbf{w}) \in (-\pi/2, \pi/2) . $$ {#eq:gpc-ang}
Các vectơ $\mathbf{u}$ và $J\mathbf{u}$ tạo thành một cơ sở trực chuẩn, và $\mathbf{w} = (\mathbf{u} \cdot \mathbf{w})\mathbf{u} + \det(\mathbf{u}, \mathbf{w})\,J\mathbf{u}$. Với $\delta = \operatorname{ang}(\mathbf{u}, \mathbf{w})$, hệ số thứ hai là $\sin\delta$, và hệ số thứ nhất là căn dương $\cos\delta$ của $1 - \sin^2\delta$. Vì $\mathbf{e}(\alpha + \delta) = \cos\delta\,\mathbf{e}(\alpha) + \sin\delta\,J\mathbf{e}(\alpha)$ nên ta được
$$ \mathbf{u} = \mathbf{e}(\alpha) \implies \mathbf{w} = \mathbf{e}\big(\alpha + \operatorname{ang}(\mathbf{u}, \mathbf{w})\big) . $$ {#eq:gpc-ang-step}
Hàm $\operatorname{ang}$ liên tục trên tập các cặp với $\mathbf{u} \cdot \mathbf{w} > 0$, và $\operatorname{ang}(\mathbf{u}, \mathbf{u}) = 0$.

::: theorem thm:gpc-lifting (Sự tồn tại và duy nhất của hàm góc) {lean="none: thư viện này chỉ có tính duy nhất của hàm góc, chưa có sự tồn tại"}
Cho $K \subseteq \mathbb{R}^m$ compact và lồi, cho $\boldsymbol{\varphi} : K \to S^1$ liên tục, cho $\mathbf{p}_0 \in K$ và cho $\theta_0$ là một góc với $\boldsymbol{\varphi}(\mathbf{p}_0) = \mathbf{e}(\theta_0)$. Khi đó $\boldsymbol{\varphi}$ có đúng một hàm góc $\theta$ với $\theta(\mathbf{p}_0) = \theta_0$.
:::

::: proof
Tính duy nhất. Cho $\theta$ và $\tilde\theta$ là hai hàm góc như vậy. Với mỗi $\mathbf{p}$, $\mathbf{e}(\theta(\mathbf{p})) = \mathbf{e}(\tilde\theta(\mathbf{p}))$, nên $g = (\theta - \tilde\theta)/2\pi$ nhận giá trị nguyên. Với $\mathbf{p} \in K$, đoạn thẳng từ $\mathbf{p}_0$ đến $\mathbf{p}$ nằm trong $K$, và $g$ liên tục trên đó. Theo định lý giá trị trung gian (@thm:intermediate-value), $g$ là hằng trên đoạn thẳng đó, nên $g(\mathbf{p}) = g(\mathbf{p}_0) = 0$.

Sự tồn tại. Theo @thm:uniform-continuity-rn, $\boldsymbol{\varphi}$ liên tục đều trên $K$, nên có $\delta > 0$ với $\lVert \boldsymbol{\varphi}(\mathbf{p}) - \boldsymbol{\varphi}(\mathbf{q}) \rVert < \sqrt{2}$ mỗi khi $\lVert \mathbf{p} - \mathbf{q} \rVert < \delta$. Với các vectơ đơn vị, $\lVert \mathbf{u} - \mathbf{w} \rVert^2 = 2 - 2\,\mathbf{u} \cdot \mathbf{w}$, nên khi đó $\boldsymbol{\varphi}(\mathbf{p}) \cdot \boldsymbol{\varphi}(\mathbf{q}) > 0$. Tập $K$ bị chặn, chẳng hạn có đường kính $D$. Chọn một số nguyên $n$ với $D/n < \delta$. Với $\mathbf{p} \in K$, đặt $\mathbf{p}_k = \mathbf{p}_0 + \frac{k}{n}(\mathbf{p} - \mathbf{p}_0)$ với $k = 0, \dots, n$. Các điểm này nằm trong $K$ vì $K$ lồi, và $\lVert \mathbf{p}_k - \mathbf{p}_{k-1} \rVert \le D/n < \delta$. Định nghĩa
$$ \theta(\mathbf{p}) = \theta_0 + \sum_{k=1}^{n} \operatorname{ang}\big(\boldsymbol{\varphi}(\mathbf{p}_{k-1}), \boldsymbol{\varphi}(\mathbf{p}_k)\big) . $$
Theo @eq:gpc-ang-step và quy nạp theo $k$, $\boldsymbol{\varphi}(\mathbf{p}_k) = \mathbf{e}(\theta_0 + \text{tổng } k \text{ số hạng đầu})$, nên $\boldsymbol{\varphi}(\mathbf{p}) = \mathbf{e}(\theta(\mathbf{p}))$. Mỗi $\mathbf{p}_k$ phụ thuộc liên tục vào $\mathbf{p}$, và mỗi cặp giá trị kề nhau có tích vô hướng dương, nên mỗi số hạng liên tục theo $\mathbf{p}$. Với $\mathbf{p} = \mathbf{p}_0$ mọi số hạng đều bằng $\operatorname{ang}(\mathbf{u}, \mathbf{u}) = 0$, nên $\theta(\mathbf{p}_0) = \theta_0$.
:::

Với một đường cong chính quy trên $[a, b]$ ta dùng định lý với $K = [a, b]$. Hai hàm góc của cùng một đường cong sai khác nhau một hằng số $2\pi k$, vì theo tính duy nhất mỗi hàm được xác định bởi giá trị của nó tại $a$. Trên một khoảng mở, hàm góc cũng tồn tại: dựng chúng trên một dãy tăng các khoảng compact, và chúng trùng nhau theo tính duy nhất. @sec:gpc-rotation-index dùng định lý trên một hình chữ nhật, và @sec:gpc-turning-tangents dùng nó trên một tam giác.

::: proposition prop:gpc-angle-derivative (Góc thay đổi với tốc độ bằng độ cong)
Cho $\boldsymbol{\beta}$ là một đường cong phẳng tốc độ đơn vị thuộc lớp $C^2$ và $\theta$ là một hàm góc của nó. Khi đó $\theta$ thuộc lớp $C^1$ và $\theta' = \kappa_s$.
:::

::: proof
Cố định $s_1$. Với $s$ gần $s_1$, $\mathbf{T}(s_1) \cdot \mathbf{T}(s) > 0$, và $\theta(s_1) + \operatorname{ang}(\mathbf{T}(s_1), \mathbf{T}(s))$ là một hàm góc ở đó theo @eq:gpc-ang-step. Nó trùng với $\theta$ tại $s_1$, nên theo tính duy nhất nó bằng $\theta$ gần $s_1$. Hàm arcsin có đạo hàm $1/\sqrt{1 - y^2}$, và $\det(\mathbf{T}(s_1), \mathbf{T}(s)) = 0$ tại $s = s_1$. Vậy $\theta'(s_1) = \det(\mathbf{T}(s_1), \mathbf{T}'(s_1)) = \kappa_s(s_1)$, và $\kappa_s$ liên tục.
:::

::: lean prop:gpc-angle-derivative
:::

## Đường cong từ độ cong của nó

Trong không gian, Chương 1 cần một định lý về hệ tuyến tính để dựng lại một đường cong từ $\kappa$ và $\tau$. Trong mặt phẳng, góc biến bài toán thành hai phép lấy tích phân, và không cần điều kiện $\kappa > 0$.

::: theorem thm:gpc-plane-fundamental (Định lý cơ bản cho đường cong phẳng) {lean="none: thư viện này chỉ có sự tồn tại của đường cong trên cả đường thẳng, chưa có tính duy nhất sai khác một phép dời hình"}
Cho $\kappa$ liên tục trên một khoảng $I$, cho $s_0 \in I$, cho $\mathbf{p}_0 \in \mathbb{R}^2$ và $\theta_0 \in \mathbb{R}$. Đặt
$$ \theta(s) = \theta_0 + \int_{s_0}^{s} \kappa(u)\,du , \qquad \boldsymbol{\beta}(s) = \mathbf{p}_0 + \int_{s_0}^{s} \mathbf{e}(\theta(u))\,du . $$ {#eq:gpc-rebuild}
Khi đó $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị thuộc lớp $C^2$ với độ cong có dấu $\kappa$, $\boldsymbol{\beta}(s_0) = \mathbf{p}_0$ và $\mathbf{T}(s_0) = \mathbf{e}(\theta_0)$. Mọi đường cong tốc độ đơn vị trên $I$ với độ cong có dấu $\kappa$ là ảnh của $\boldsymbol{\beta}$ qua một phép dời hình thuận.
:::

::: proof
Theo định lý cơ bản của giải tích, $\boldsymbol{\beta}' = \mathbf{e}(\theta)$, có độ dài $1$, và $\mathbf{T}' = \theta'\,J\mathbf{e}(\theta) = \kappa\,J\mathbf{T}$. Vậy $\boldsymbol{\beta}$ có độ cong có dấu $\kappa$, và các giá trị tại $s_0$ là đúng.

Cho $\tilde{\boldsymbol{\beta}}$ là một đường cong tốc độ đơn vị khác với độ cong có dấu $\kappa$, và cho $\tilde\theta$ là một hàm góc của nó. Theo @prop:gpc-angle-derivative, $\tilde\theta' = \kappa = \theta'$, nên $\tilde\theta = \theta + c$ với một hằng số $c$. Cho $R$ là phép quay góc $c$, để $R\,\mathbf{e}(\alpha) = \mathbf{e}(\alpha + c)$. Khi đó $\tilde{\mathbf{T}} = \mathbf{e}(\theta + c) = R\mathbf{T}$, nên $\tilde{\boldsymbol{\beta}} - R\boldsymbol{\beta}$ có đạo hàm $\mathbf{0}$ và là một hằng $\mathbf{b}$. Ánh xạ $\mathbf{x} \mapsto R\mathbf{x} + \mathbf{b}$ là một phép dời hình thuận (@def:scv-rigid-motion).
:::

::: example ex:gpc-clothoid (Đường xoắn ốc Euler)
Lấy $\kappa(s) = s$ với $s_0 = 0$, $\mathbf{p}_0 = \mathbf{0}$ và $\theta_0 = 0$. Khi đó $\theta(s) = s^2/2$ và
$$ \boldsymbol{\beta}(s) = \Big( \int_0^s \cos\frac{u^2}{2}\,du , \; \int_0^s \sin\frac{u^2}{2}\,du \Big) . $$
Đường cong này, [đường xoắn ốc Euler]{.idx} hay đường clothoid, có độ cong tỉ lệ với độ dài cung, nên những người thiết kế đường bộ và đường sắt dùng nó để nối một đoạn thẳng với một đoạn cong. Phép đổi biến $w = u^2/2$ biến tích phân thứ nhất thành $\int \cos w\,(2w)^{-1/2}\,dw$. Trên các khoảng giữa những không điểm của $\cos w$, các mảnh của tích phân này đan dấu và nhỏ dần, nên nó hội tụ khi $s \to \infty$, và tích phân thứ hai cũng vậy. Các giới hạn là các tích phân Fresnel, cả hai đều bằng $\sqrt{\pi}/2$, một giá trị ta công nhận không chứng minh. Đường cong cuộn vào các điểm $\pm(\sqrt{\pi}/2, \sqrt{\pi}/2)$, vì $\kappa$ lẻ và $\boldsymbol{\beta}(-s) = -\boldsymbol{\beta}(s)$. @fig:gpc-angle cho thấy đường cong và hàm góc của nó.
:::

::: figure fig:gpc-angle {fig=g3-gpc-angle width=1.0}
Bên trái: đường xoắn ốc Euler của @ex:gpc-clothoid với $-3.5 \le s \le 3.5$, cùng vectơ tiếp tuyến đơn vị của nó tại $s = -2, -1, 0, 1, 2$. Bên phải: hàm góc $\theta(s) = s^2/2$ của nó. Tại $s = \pm\sqrt{2\pi} \approx \pm 2.51$ góc bằng $\pi$, và vectơ tiếp tuyến chỉ theo $(-1, 0)$.
:::

Với một $\kappa$ tổng quát, các tích phân trong @eq:gpc-rebuild không có dạng đóng. Máy tính tính chúng bằng một công thức cầu phương, đơn giản hơn phương pháp Runge-Kutta của @alg:scv-rebuild.

::: check chk:gpc-signed
1. Tìm độ cong có dấu của parabol $(t, t^2)$ và của $(t, -t^2)$ tại $t = 0$.
2. Dùng @eq:gpc-rebuild với $\kappa(s) = 1/(1 + s^2)$, $s_0 = 0$, $\mathbf{p}_0 = \mathbf{0}$ và $\theta_0 = 0$. Chứng tỏ rằng $\boldsymbol{\beta}(s) = (\operatorname{arsinh} s, \sqrt{1 + s^2} - 1)$, một mảnh của đồ thị của $\cosh x - 1$.
3. Một hàm góc của một đường cong trên $[0, 1]$ có $\theta(0) = 0.3$. Một hàm góc khác của cùng đường cong có thể nhận những giá trị nào tại $0$?
:::

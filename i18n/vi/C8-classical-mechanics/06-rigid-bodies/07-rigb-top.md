---
title: "Con quay nặng"
source: content/C8-classical-mechanics/06-rigid-bodies/07-rigb-top.md
source_hash: "d9182989"
translator: agent
reviewed_by: ""
---

Một con quay đang quay không đổ, mặc dù trọng lực kéo nó xuống. Trục của nó chuyển động quanh phương thẳng đứng. Mục này giải thích điều đó bằng ba hằng số của chuyển động.

## Vật và thế năng của nó

::: definition def:rigb-heavy-top (Con quay nặng)
Một **con quay nặng** là một vật rắn với một điểm cố định $\mathbf{0}$ trong trọng trường không đổi $-g\,\mathbf{e}_3$ của không gian, có khối tâm $\mathbf{c} \ne \mathbf{0}$ trong vật không phải là điểm cố định. Nó là một **con quay Lagrange** nếu $I_1 = I_2$ và $\mathbf{c} = l\,\mathbf{e}_3$ với $l > 0$, đối với các mômen quán tính chính đối với điểm cố định.
:::

::: lean def:rigb-heavy-top
:::

Thế năng bằng $mg$ nhân với độ cao của khối tâm, $U(R) = mg\,(R\mathbf{c}) \cdot \mathbf{e}_3$. Đặt $\boldsymbol{\gamma} = R^{\mathsf T}\mathbf{e}_3$ là hướng lên trên trong hệ quy chiếu gắn với vật. Mômen của trọng lực trong vật là $\mathbf{N} = \mathbf{c} \times (-mg\boldsymbol{\gamma})$. Một vectơ cố định trong không gian thì quay trong vật, nên với @eq:rigb-torque
$$ \mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} + mg\,\boldsymbol{\gamma} \times \mathbf{c} , \qquad \boldsymbol{\gamma}' = \boldsymbol{\gamma} \times \boldsymbol{\Omega} . $$ {#eq:rigb-heavy}

::: pitfall pit:rigb-fixed-point (Các mômen đối với điểm cố định)
Trong mục này $I_1$ và $I_3$ ứng với điểm tựa chứ không phải với khối tâm. Với một con quay có các mômen $I_1^c, I_3^c$ đối với khối tâm của nó, @prop:rigb-parallel-axis cho $I_1 = I_1^c + ml^2$ và $I_3 = I_3^c$.
:::

Với một con quay Lagrange $U = mgl\cos\theta$ với góc Euler $\theta$ của trục. Theo @eq:rigb-euler-omega Lagrangian là, với $0 < \theta < \pi$,
$$ L = \tfrac12I_1\bigl(\theta'^2 + \varphi'^2\sin^2\theta\bigr) + \tfrac12I_3\bigl(\psi' + \varphi'\cos\theta\bigr)^2 - mgl\cos\theta . $$ {#eq:rigb-top-lagrangian}
Các góc $\varphi$ và $\psi$ không xuất hiện. Chúng là cyclic (@def:symn-cyclic), nên $\partial L/\partial\varphi'$ và $\partial L/\partial\psi'$ không đổi (@prop:symn-cyclic).

::: proposition prop:rigb-top-integrals (Ba tích phân của con quay Lagrange)
Dọc theo mỗi chuyển động của một con quay Lagrange, năng lượng $E = T + U$, thành phần $M_3 = I_3\Omega_3$ của mômen động lượng dọc theo trục của vật, và thành phần $M_z = \mathbf{M}_s \cdot \mathbf{e}_3 = \mathbf{M} \cdot \boldsymbol{\gamma}$ của nó dọc theo phương thẳng đứng không đổi. Với $0 < \theta < \pi$,
$$ M_3 = \frac{\partial L}{\partial\psi'} = I_3(\psi' + \varphi'\cos\theta) , \qquad M_z = \frac{\partial L}{\partial\varphi'} = I_1\varphi'\sin^2\theta + M_3\cos\theta . $$ {#eq:rigb-top-integrals}
:::

::: proof
Năng lượng không đổi theo @thm:lagm-energy. Với hai hàm còn lại ta dùng @eq:rigb-heavy, vốn cũng đúng tại $\theta = 0$ và $\theta = \pi$, là nơi các góc không dùng được. Với $\mathbf{c} = l\mathbf{e}_3$ thành phần thứ ba của $\boldsymbol{\gamma} \times \mathbf{c}$ là $0$, và của $\mathbf{M} \times \boldsymbol{\Omega}$ là $(I_1 - I_2)\Omega_1\Omega_2 = 0$. Vậy $M_3' = 0$. Trong không gian, mômen lực $\mathbf{x} \times (-mg\,\mathbf{e}_3)$ trực giao với $\mathbf{e}_3$, nên $M_z' = 0$.

Công thức của $M_3$ là dòng thứ ba của @eq:rigb-euler-omega. Theo @eq:rigb-euler-angles, $\boldsymbol{\gamma} = (\sin\theta\sin\psi, \sin\theta\cos\psi, \cos\theta)$, nên $I_1(\Omega_1\gamma_1 + \Omega_2\gamma_2) = I_1\varphi'\sin^2\theta$. Cả hai biểu thức là các đạo hàm của @eq:rigb-top-lagrangian.
:::

::: lean prop:rigb-top-integrals
:::

## Một bậc tự do

Hai hằng số cho các tốc độ của $\varphi$ và $\psi$ khi biết $\theta$:
$$ \varphi' = \frac{M_z - M_3\cos\theta}{I_1\sin^2\theta} , \qquad \psi' = \frac{M_3}{I_3} - \varphi'\cos\theta . $$ {#eq:rigb-top-rates}
Đặt $\varphi'$ vào năng lượng, và bỏ đi hằng số $M_3^2/(2I_3)$:
$$ E_* = E - \frac{M_3^2}{2I_3} = \tfrac12I_1\theta'^2 + U_{\mathrm{eff}}(\theta) , \qquad U_{\mathrm{eff}}(\theta) = \frac{(M_z - M_3\cos\theta)^2}{2I_1\sin^2\theta} + mgl\cos\theta . $$ {#eq:rigb-top-energy}

::: proposition prop:rigb-top-reduction (Trục chuyển động giữa hai đường tròn)
Xét các chuyển động của một con quay Lagrange với $M_z$ và $M_3$ cho trước, $\lvert M_z\rvert \ne \lvert M_3\rvert$.

1. Trục không bao giờ thẳng đứng, và $I_1\theta'' = -U_{\mathrm{eff}}'(\theta)$.
2. $U_{\mathrm{eff}}$ có đúng một điểm tới hạn $\theta_0$ trong $(0, \pi)$. Nó là điểm cực tiểu, và $U_{\mathrm{eff}}''(\theta_0) > 0$.
3. Hoặc $\theta = \theta_0$ không đổi, hoặc $\theta$ dao động tuần hoàn giữa hai góc $\theta_1 < \theta_2$, là các nghiệm của $U_{\mathrm{eff}}(\theta) = E_*$.
:::

::: proof
Phần 1. Nếu $\boldsymbol{\gamma} = \pm\mathbf{e}_3$ tại một thời điểm, thì $M_z = \mathbf{M} \cdot \boldsymbol{\gamma} = \pm M_3$, điều này đã bị loại. Vậy các góc Euler dùng được với mọi $t$. Phương trình Lagrange cho $\theta$ là $I_1\theta'' = I_1\varphi'^2\sin\theta\cos\theta - M_3\varphi'\sin\theta + mgl\sin\theta$, và với @eq:rigb-top-rates vế phải là $-U_{\mathrm{eff}}'(\theta)$.

Phần 2. Đặt $u = \cos\theta \in (-1, 1)$. Với một số $e$, đặt
$$ f_e(u) = \frac{2}{I_1}(1 - u^2)(e - mgl\,u) - \frac{(M_z - M_3u)^2}{I_1^2} = \frac{2\sin^2\theta}{I_1}\bigl(e - U_{\mathrm{eff}}(\theta)\bigr) . $$ {#eq:rigb-cubic}
Đây là một đa thức bậc $3$ theo $u$ với hệ số đầu dương, $f_e(1) < 0$ và $f_e(-1) < 0$. Vậy nó có một không điểm $u_3 > 1$, và nhiều nhất hai không điểm trong $(-1, 1)$, tính cả bội. Vì $U_{\mathrm{eff}} \to \infty$ ở cả hai đầu, nó có một điểm cực tiểu. Cho $\theta_0$ là một điểm tới hạn bất kỳ, với $e = U_{\mathrm{eff}}(\theta_0)$ và $u_0 = \cos\theta_0$. Khi đó $f_e$ và $f_e'$ triệt tiêu tại $u_0$. Vậy $f_e(u) = c\,(u - u_0)^2(u - u_3)$ với $c > 0$, và nó âm tại mọi $u \in (-1, 1)$ khác. Vậy $U_{\mathrm{eff}} > e$ tại mọi góc khác, và $\theta_0$ là điểm cực tiểu duy nhất và điểm tới hạn duy nhất. Từ $f_e''(u_0) = 2c(u_0 - u_3) < 0$ ta được $U_{\mathrm{eff}}''(\theta_0) > 0$.

Phần 3. Nếu $E_* = U_{\mathrm{eff}}(\theta_0)$, thì $\theta = \theta_0$. Nếu không thì $E_*$ lớn hơn. Theo phần 2, $U_{\mathrm{eff}}$ giảm trên $(0, \theta_0)$ và tăng trên $(\theta_0, \pi)$, nên nó nhận giá trị $E_*$ tại đúng một điểm ở mỗi phía, với $U_{\mathrm{eff}}' \ne 0$. Theo @prop:phpl-period, $\theta$ tuần hoàn giữa chúng.
:::

::: lean prop:rigb-top-reduction
:::

Chuyển động của $\theta$ được gọi là chương động, và chuyển động của $\varphi$ là tiến động. Theo @eq:rigb-top-rates tiến động đổi hướng ở nơi $\cos\theta = M_z/M_3$. Nếu góc này nằm hẳn giữa $\theta_1$ và $\theta_2$, thì đường đi của trục có các vòng thắt. Nếu nó nằm ngoài, thì đường đi là một đường lượn sóng. Nếu nó là $\theta_1$, thì đường đi có các điểm lùi, như trong @fig:rigb-top-nutation. Trường hợp $\lvert M_z\rvert = \lvert M_3\rvert$ cần cẩn thận, vì khi đó trục có thể trở nên thẳng đứng.

::: example ex:rigb-top-release (Một con quay được bạn thả ra)
Cho $I_1 = 1$, $I_3 = \frac12$, $mgl = 1$ và $M_3 = 3$. Bạn giữ con quay đang quay với trục nghiêng $60°$ đứng yên rồi thả nó ra, nên $\theta' = \varphi' = 0$ lúc xuất phát. Khi đó $M_z = 3\cos60° = \frac32$ và $E_* = \cos60° = \frac12$. Đa thức bậc ba @eq:rigb-cubic là
$$ f(u) = 2(1 - u^2)(\tfrac12 - u) - 9(\tfrac12 - u)^2 = (\tfrac12 - u)\bigl(2 - 2u^2 - \tfrac92 + 9u\bigr) . $$
Thừa số thứ hai triệt tiêu tại $u = (9 - \sqrt{61})/4 = 0.2974$. Vậy trục hạ xuống $72.70°$, lên lại $60°$, và cứ thế tiếp tục. Một lần chương động mất thời gian $2.28$ và đưa $\varphi$ tiến thêm $0.79$. Sự hạ xuống khởi động tiến động: với $\theta > 60°$ tử số $M_z - M_3\cos\theta$ là dương.
:::

::: figure fig:rigb-top-nutation {fig=c8-rigb-top-nutation width=1.0}
Đường đi của trục trên mặt cầu đơn vị, với $I_1 = 1$, $I_3 = \frac12$, $mgl = 1$ và $M_3 = 3$. (a) Một đường lượn sóng, (b) các điểm lùi, với con quay của @ex:rigb-top-release, (c) các vòng thắt. Hai đường tròn là $\theta = \theta_1$ và $\theta = \theta_2$.
:::

## Con quay ngủ

Một con quay quay nhanh với trục thẳng đứng có vẻ như đứng yên, và nó được gọi là một con quay ngủ. Khi đó $\boldsymbol{\gamma} = \mathbf{e}_3$ và $\boldsymbol{\Omega} = \Omega_3\mathbf{e}_3$ không đổi, và @eq:rigb-heavy đúng. Các góc Euler không dùng được đúng ở đây, nên ta dùng $\mathbf{M}$ và $\boldsymbol{\gamma}$. Ta gọi phép quay thẳng đứng là ổn định nếu $\lvert\boldsymbol{\gamma} - \mathbf{e}_3\rvert$ và $\lvert\boldsymbol{\Omega} - \Omega_3\mathbf{e}_3\rvert$ vẫn nhỏ bao nhiêu tùy ý với mọi $t \ge 0$, khi chúng đủ nhỏ tại $t = 0$.

::: proposition prop:rigb-sleeping-top (Khi nào một con quay có thể ngủ)
Phép quay thẳng đứng của một con quay Lagrange với tốc độ $\Omega_3$ là ổn định nếu $I_3^2\Omega_3^2 \ge 4I_1mgl$, và nó không ổn định nếu $I_3^2\Omega_3^2 < 4I_1mgl$.
:::

::: proof
Ta chứng tỏ tính ổn định ở đây, và tính không ổn định là @exr:rigb-sleeping-top. Với một chuyển động bất kỳ đặt $p = M_3$, $s = 1 - \gamma_3 \in [0, 2]$, $\mathbf{x} = (M_1, M_2)$ và $\mathbf{y} = (\gamma_1, \gamma_2)$, nên $\lvert\mathbf{y}\rvert^2 = 1 - \gamma_3^2 = 2s - s^2$. Theo @prop:rigb-top-integrals số
$$ V = \Bigl(E - \frac{p^2}{2I_3} - mgl\Bigr) - \frac{p}{2I_1}(M_z - p) = \frac{\lvert\mathbf{x}\rvert^2}{2I_1} - mgl\,s - \frac{p}{2I_1}(\mathbf{x} \cdot \mathbf{y} - ps) $$
không đổi. Hoàn thành bình phương, và dùng $\lvert\mathbf{y}\rvert^2 = 2s - s^2$:
$$ V = \frac{1}{2I_1}\Bigl\lvert\mathbf{x} - \frac p2\mathbf{y}\Bigr\rvert^2 + \Bigl(\frac{p^2}{4I_1} - mgl\Bigr)s + \frac{p^2}{8I_1}s^2 . $$ {#eq:rigb-sleeping-v}
Cho $p_0 = I_3\Omega_3$ với $p_0^2 \ge 4I_1mgl$, và cho một chuyển động xuất phát gần phép quay thẳng đứng. Hằng số $p$ của nó gần $p_0$, và $V$ gần $0$. Hệ số của $s$ có thể âm, nhưng nó ít nhất là $-\eta$ với một $\eta \ge 0$ nhỏ bao nhiêu tùy ý. Vì $s \le 2$, @eq:rigb-sleeping-v cho
$$ \frac{p^2}{8I_1}s^2 \le V + 2\eta , \qquad \frac{1}{2I_1}\Bigl\lvert\mathbf{x} - \frac p2\mathbf{y}\Bigr\rvert^2 \le V + 2\eta $$
tại mọi thời điểm. Vì $p^2 \ge p_0^2/2 > 0$ với $p$ gần $p_0$, $s$ vẫn nhỏ, rồi $\mathbf{y}$, và rồi $\mathbf{x}$. Vậy $\boldsymbol{\gamma}$ ở gần $\mathbf{e}_3$ và $\boldsymbol{\Omega}$ ở gần $\Omega_3\mathbf{e}_3$.
:::

::: lean prop:rigb-sleeping-top
:::

Arnold phát biểu bất đẳng thức ngặt [@arnold1989, §31]. Trường hợp đẳng thức cũng ổn định, nhờ số hạng có $s^2$.

::: example ex:rigb-sleeping-top (Trên và dưới ngưỡng)
Cho $I_1 = 1$, $I_3 = \frac12$ và $mgl = 1$. Ngưỡng là $M_3^2 = 4$, tức là $\Omega_3 = 4$. Lấy $M_z = M_3$. Với $w = \tan^2(\theta/2)$ thế năng hiệu dụng là
$$ U_{\mathrm{eff}} = mgl + \frac{M_3^2}{2I_1}\,w - 2mgl\,\frac{w}{1 + w} . $$ {#eq:rigb-sleeping-potential}
Với $M_3 = 2.5$ nó tăng theo $\theta$, và một sai số nhỏ vẫn nhỏ. Với $M_3 = 1.6$ lúc đầu nó giảm, và nó trở lại giá trị $mgl$ tại $1 + w = 4/1.6^2 = 1.5625$. Ở đó $\cos\theta = 2/(1 + w) - 1 = 0.28$ và $\theta = 73.74°$. Vậy một con quay xuất phát gần phương thẳng đứng ngả ra đến khoảng $74°$ rồi trở lại. @fig:rigb-sleeping-top cho thấy cả hai thế năng.
:::

::: figure fig:rigb-sleeping-top {fig=c8-rigb-sleeping-top width=0.8}
Thế năng hiệu dụng $U_{\mathrm{eff}}$ của một con quay thẳng đứng có $M_z = M_3$, với $I_1 = mgl = 1$. Tại $\theta = 0$ nó có một cực tiểu với $M_3 = 2.5$ và tại ngưỡng $M_3 = 2$, và một cực đại với $M_3 = 1.6$. Chấm đánh dấu góc $73.74°$, nơi đường cong cuối cùng trở lại độ cao $mgl$.
:::

::: check chk:rigb-top
1. Con quay của @ex:rigb-top-release quay theo chiều ngược lại, $M_3 = -3$, với cùng cách xuất phát từ trạng thái nghỉ. Nó tiến động theo hướng nào?
2. Một con quay có $\theta = \pi/2$ và $M_z = 0$ với $M_3 \ne 0$ lúc xuất phát và $\theta' = 0$. Trục có giữ nằm ngang không?
3. Tốc độ ngưỡng $\Omega_3$ phải thay đổi theo thừa số nào nếu con quay nặng gấp đôi, với cùng hình dạng?
:::

---
title: "Lời giải"
source: content/G6-riemann-surfaces/09-uniformization/solutions.md
source_hash: "a9843098"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:unfm-models
1. Ánh xạ $z \mapsto e^z$ biến dải lên $H$. Vậy $z \mapsto \frac{e^z - i}{e^z + i}$ là một ánh xạ như vậy.
2. Một ánh xạ chỉnh hình $\mathbb{C} \setminus \{ 0 \} \to \mathbb{D}$ bị chặn, nên nó có một điểm bất thường bỏ được tại $0$ và thác triển thành một hàm nguyên bị chặn. Vậy nó là hằng.
3. Ánh xạ $z + 1$ không có điểm bất động. Ánh xạ $- 1/z$ cố định đúng các điểm có $z^2 = -1$, và chỉ $i$ nằm trong $H$.
:::

::: answer chk:unfm-subharmonic
1. Trung bình của $|z|^2$ trên đường tròn tâm $a$ bán kính $s$ là $|a|^2 + s^2 \geq |a|^2$. Trên $|z| = \rho$ ta có $u = \rho^2$, nên $u_B = \rho^2$.
2. Theo tính chất giá trị trung bình, $|f(p)|$ là môđun của trung bình của $f$ trên một đường tròn nhỏ, và môđun này không lớn hơn trung bình của $|f|$. Đây chính là phép thử địa phương.
3. Giả thiết đó cho một điểm biên của $W'$. Trên một mặt compact $X$ với $W = X$, $u = 1$ và $h = 0$, điều kiện trên $\partial W = \varnothing$ được thỏa mãn, nhưng $u \leq h$ sai.
:::

::: answer chk:unfm-perron
1. Hằng số $5$, vì nó thuộc $\mathcal{F}$.
2. Có, theo @prop:unfm-max-subharmonic và @prop:unfm-poisson-modification. Họ này chứa mọi hằng số, nên bao trên là $\infty$.
3. Ta có $\omega_\Omega = \frac{\log(\rho/|z|)}{\log(\rho/r)}$. Hàm này dần tới $1$ khi $\rho \to \infty$.
:::

::: answer chk:unfm-green
1. Hàm Green là $\log \left| \frac{z + i}{z - i} \right|$, suy ra từ $z \mapsto \frac{z - i}{z + i}$ và $- \log |w|$ trên $\mathbb{D}$.
2. Ta có $|b - a| = |a - b|$ và $|1 - \bar{a} b| = |1 - \bar{b} a|$, vì hai số này liên hợp với nhau.
3. Hàm $z$ bị chặn và chỉnh hình trên $X$, và không phải là hằng. Theo @lem:unfm-liouville, $X$ không có các hàm cắt nhỏ. Vậy @thm:unfm-green cho hàm Green.
:::

::: answer chk:unfm-theorem
1. Việc $f_p$ đơn ánh gần $q$ là một phần của khẳng định. Đánh giá đúng với không điểm cấp $m \geq 1$ bất kỳ, vì $- m \log |z| \geq - \log |z|$ gần $q$.
2. Ta có $G_p = - \log |f|$, theo @prop:unfm-green-disc và ánh xạ song chỉnh hình $f$.
3. Phần 1 của @prop:unfm-dipole. Dạng đóng $\sigma - d(\frac{\chi}{z})$ không phải là $dS$. Nếu không, sẽ có một hàm chỉ có một cực điểm đơn. Hàm đó sẽ là một ánh xạ bậc $1$ từ xuyến vào $\mathbb{P}^1$, tức là một ánh xạ song chỉnh hình.
:::

::: answer chk:unfm-quotients
1. Trong cả hai trường hợp là $\mathbb{D}$. Cả hai nhóm đều là nhóm tự do sinh bởi nhiều hơn một phần tử, nên chúng không abel. Các mặt không hyperbolic có nhóm abel.
2. Nhóm này abel. Theo @prop:unfm-list, các nhóm abel có thể xuất hiện là $1$, $\mathbb{Z}$ và $\mathbb{Z}^2$.
3. Ta có $\log \lambda = \frac{2 \pi^2}{\log 2} \approx 28.48$, nên $\lambda = e^{2 \pi^2/\log 2}$.
:::

::: answer chk:unfm-metrics
1. Mêtric này là $2 m_{\mathbb{D}}$. Một thừa số hằng $c$ không làm thay đổi $\Delta \log \lambda$, và nó chia $K$ cho $c^2$. Vậy $K = - \frac{1}{4}$.
2. Ta có $\cosh d = 1 + \frac{2}{2 \cdot 1 \cdot 2} = \frac{3}{2}$, nên $d \approx 0.9624$.
3. Hàm $e^f$ không nhận giá trị $0$, và không nhận giá trị $1$, vì $e^g \neq 0$. Theo @thm:unfm-picard, nó là hằng. Vậy hàm liên tục $f$ nhận giá trị trong một tập rời rạc $c + 2 \pi i \mathbb{Z}$, và nó là hằng. Điều tương tự đúng với $g$.
:::

## Bài tập

::: solution exr:unfm-automorphisms
1. Cho $g(z) = az + b$. Khi đó $g(T(z)) = az + a + b$ và $T(g(z)) = az + b + 1$. Vậy $a = 1$, và $g$ là một phép tịnh tiến.
2. Ở đây $\Gamma$ gồm các ánh xạ $z \mapsto z + n$. Mỗi tự đẳng cấu có một phép nâng $g(z) = az + b$ với $g \Gamma g^{-1} = \Gamma$. Ánh xạ $g T g^{-1}$ là $z \mapsto z + a$, nên $a \mathbb{Z} = \mathbb{Z}$ và $a = \pm 1$. Với $w = e^{2 \pi i z}$ và $c = e^{2 \pi i b}$, các tự đẳng cấu là $w \mapsto cw$ và $w \mapsto c/w$ với $c \neq 0$. Tất cả các ánh xạ đó đều là tự đẳng cấu.
:::

::: solution exr:unfm-green-examples
1. Ta có $G_a(0) = - \log |a|$. Đường cong $G_a = t$ là nghịch ảnh của đường tròn $|w| = e^{-t}$ qua ánh xạ Möbius $\varphi(z) = \frac{z - a}{1 - \bar{a} z}$. Nghịch ảnh là một đường tròn hoặc một đường thẳng, và nó nằm trong $\mathbb{D}$, nên nó là một đường tròn.
2. Cho $\sqrt{z}$ là căn có phần thực dương. Nó ánh xạ miền lên nửa mặt phẳng phải và đưa $1$ tới $1$. Khi đó $s \mapsto \frac{s - 1}{s + 1}$ ánh xạ nửa mặt phẳng lên $\mathbb{D}$ và đưa $1$ tới $0$. Vậy $G_1(z) = \log \left| \frac{\sqrt{z} + 1}{\sqrt{z} - 1} \right|$.
:::

::: solution exr:unfm-curvature-examples
1. Hàm $\log \lambda = a \log |z|$ điều hòa, nên $K = 0$.
2. Ta có $\Delta |z|^2 = 4$ và $\lambda^2 = e^{2 |z|^2}$, nên $K = - 4 e^{- 2 |z|^2}$.
3. Hàm $\log \lambda = - \log \cos x$ có đạo hàm cấp hai $\frac{1}{\cos^2 x} = \lambda^2$, nên $K = -1$. Mêtric này là kéo lùi của $m_H$ qua $z \mapsto i e^{iz}$.
:::

::: solution exr:unfm-classify
1. Mô hình là $\mathbb{D}$. Nếu $\mathbb{C}$ hoặc $\mathbb{P}^1$ phủ mặt này thì $\pi$ sẽ bị chặn và do đó là hằng.
2. Mô hình là $\mathbb{D}$. Mặt này không compact, nên không thể được phủ bởi $\mathbb{P}^1$. Một ánh xạ phủ $\pi \colon \mathbb{C} \to \mathbb{C} \setminus \mathbb{Z}$ sẽ là một hàm nguyên khác hằng bỏ qua $0$ và $1$, trái với @thm:unfm-picard.
3. Mô hình là $\mathbb{D}$. Theo @prop:brc-plane-curve-genus, giống bằng $3$.
4. Mô hình là $\mathbb{C}$. Qua tọa độ $x$, đường cong song chỉnh hình với $\mathbb{C} \setminus \{ 0 \}$.
:::

::: solution exr:unfm-plane-not-disc
1. Một ánh xạ song chỉnh hình biến các hàm Green thành các hàm Green. Đĩa có các hàm Green theo @prop:unfm-green-disc, còn $\mathbb{C}$ không có theo @prop:unfm-compact-no-green và @thm:unfm-green.
2. Theo @prop:unfm-models, các tự đẳng cấu của $\mathbb{C}$ không có điểm bất động là các phép tịnh tiến, và chúng giao hoán với nhau. Trên $H \cong \mathbb{D}$, các ánh xạ $z + 1$ và $2z$ không có điểm bất động, nhưng $2(z + 1) \neq 2z + 1$.
3. Cho $\lambda \, |dz|$ là một mêtric như vậy. Các phép tịnh tiến là phép đẳng cự, nên $\lambda$ là hằng. Ánh xạ $z \mapsto 2z$ biến $\lambda$ thành $2 \lambda$. Vậy $\lambda = 0$, điều này không được phép. Đĩa có mêtric $m_{\mathbb{D}}$ với tính chất này.
:::

::: solution exr:unfm-smooth-subharmonic
1. Cho $B = \{ |z| \leq \rho \}$ và $v = u - u_B + \varepsilon |z|^2$ trên $B$. Trong $\operatorname{int} B$ ta có $\Delta v \geq 4 \varepsilon > 0$. Tại một điểm cực đại trong $\operatorname{int} B$, cả hai đạo hàm cấp hai đều sẽ không lớn hơn $0$. Vậy cực đại đạt trên $\partial B$, nơi $v = \varepsilon \rho^2$. Do đó $u - u_B \leq \varepsilon \rho^2$ trên $B$. Cho $\varepsilon \to 0$.
2. Với một hàm thực, $\Delta = 4 \, \partial_z \partial_{\bar{z}}$. Trước hết $\partial_{\bar{z}} \log(1 + f \bar{f}) = \frac{f \overline{f'}}{1 + f \bar{f}}$. Khi đó
$$ \Delta \log(1 + |f|^2) = 4 \, \frac{f' \overline{f'} (1 + f \bar{f}) - f \overline{f'} f' \bar{f}}{(1 + f \bar{f})^2} = \frac{4 |f'|^2}{(1 + |f|^2)^2} . $$
3. Theo phần 1 và 2, $\log(1 + |f|^2)$ điều hòa dưới. Trên một mặt compact, hàm này là hằng. Vậy Laplacian của nó bằng $0$, và $f' = 0$ trong mỗi bản đồ.
:::

::: solution exr:unfm-no-green
1. Cho $h$ là một hàm điều hòa dương trên $X \setminus \{ p \}$ có cực lôgarit tại $p$. Khi đó $h \to \infty$ tại $p$. Phần bù của một đĩa mở nhỏ quanh $p$ là tập compact, nên $h$ đạt cực tiểu trên $X \setminus \{ p \}$. Theo @prop:unfm-maximum, $h$ là hằng, mâu thuẫn.
2. Cho $h$ là một hàm điều hòa dương trên $\mathbb{C} \setminus \{ 0 \}$ có cực lôgarit tại $0$. Thu hẹp của $h$ lên $|z| < R$ là dương. Đĩa $|z| < R$ có hàm Green $\log(R/|z|)$, theo @prop:unfm-green-disc áp dụng cho $z/R$. Đó là hàm nhỏ nhất như vậy, nên $h(z) \geq \log(R/|z|)$ với mỗi $R > |z|$. Khi đó $h(z) = \infty$, mâu thuẫn. Lập luận tương tự đúng với mỗi cực điểm khác.
:::

::: solution exr:unfm-flat-cylinder
1. Với $w = e^z$ ta có $|dw| = |w| \, |dz|$. Vậy $m = \frac{|dw|}{|w|}$.
2. Độ dài bằng $\frac{2 \pi r}{r} = 2 \pi$ với mọi $r$. Diện tích bằng $\int_1^R \frac{2 \pi t \, dt}{t^2} = 2 \pi \log R$. Với mêtric này, $X$ là một hình trụ vô hạn có chu vi $2 \pi$.
3. Bây giờ $|dw| = 2 \pi |w| \, |dz|$, và $m = \frac{|dw|}{2 \pi |w|}$. Vậy mêtric phụ thuộc vào cách chọn ánh xạ phủ, và chỉ một mặt hyperbolic mới có một mêtric được xác định theo cách này.
:::

::: solution exr:unfm-constant-maps
1. Cho $\pi \colon M \to X$ là phủ bởi một mô hình. Một ánh xạ chỉnh hình $f \colon \mathbb{P}^1 \to X$ có một phép nâng $\tilde{f} \colon \mathbb{P}^1 \to M$, và phép nâng này chỉnh hình theo @lem:unfm-cover. Nếu $f$ khác hằng thì $\tilde{f}$ cũng vậy, nên $M$ compact theo @prop:rsurf-onto. Khi đó $M = \mathbb{P}^1$, và $X \cong \mathbb{P}^1$ theo @prop:unfm-list.
2. Hợp thành ánh xạ đó với $\mathbb{C} \to \mathbb{C}/\Lambda$. Mặt đích được phủ bởi $\mathbb{D}$, nên ánh xạ hợp có một phép nâng chỉnh hình $\mathbb{C} \to \mathbb{D}$, và phép nâng này là hằng.
:::

::: solution exr:unfm-hyperbolic-maps
1. Cho $\pi_X$ và $\pi_Y$ là các phủ bởi $\mathbb{D}$. Ánh xạ $f \circ \pi_X$ có một phép nâng chỉnh hình $F \colon \mathbb{D} \to \mathbb{D}$ với $\pi_Y \circ F = f \circ \pi_X$. Cho $\tilde{\gamma}$ là một phép nâng của $\gamma$ lên $\mathbb{D}$. Các ánh xạ phủ bảo toàn độ dài. Vậy $\gamma$ có độ dài bằng độ dài của $\tilde{\gamma}$, và $f \circ \gamma = \pi_Y \circ F \circ \tilde{\gamma}$ có độ dài bằng độ dài của $F \circ \tilde{\gamma}$. Theo @prop:unfm-hyperbolic-metric, độ dài này không lớn hơn độ dài của $\tilde{\gamma}$.
2. Theo @ex:unfm-rings, ánh xạ phủ là $w = e^{2 \pi i z}$ trên $H$. Với $y = \operatorname{Im} z$ ta có $|w| = e^{-2 \pi y}$, nên $\log(1/|w|) = 2 \pi y$, và $|dw| = 2 \pi |w| \, |dz|$. Vậy kéo lùi của mêtric đã cho là $\frac{|dz|}{y} = m_H$.
3. Độ dài là $\frac{2 \pi r}{r \log(1/r)} = \frac{2 \pi}{\log(1/r)}$, và nó dần tới $0$.
:::

::: solution exr:unfm-prove-perron
1. Lấy $v_n \in \mathcal{F}$ với $v_n(x_0) \to s(x_0)$ và $w_n = (\max(v_1, \dots, v_n))_B$. Theo hai tính chất của một họ Perron, $w_n \in \mathcal{F}$, nên $w_n \leq s$. Các cực đại tăng theo $n$, và theo @prop:unfm-poisson-modification, các hàm $w_n$ cũng vậy. Vì $v_n(x_0) \leq w_n(x_0) \leq s(x_0)$ nên giới hạn tại $x_0$ là $s(x_0)$.
2. Theo nguyên lý Harnack, $w$ điều hòa, vì $w(x_0) < \infty$. Cho $x_1 \in \operatorname{int} B$ và $v_n' \in \mathcal{F}$ với $v_n'(x_1) \to s(x_1)$. Đặt $w_n' = (\max(v_1, \dots, v_n, v_1', \dots, v_n'))_B$. Dãy này tăng tới một hàm $w'$ với $w \leq w' \leq s$ và $w'(x_1) = s(x_1)$. Vì $w'(x_0) \leq s(x_0) < \infty$ nên $w'$ điều hòa. Hàm điều hòa $w' - w \geq 0$ bằng $0$ tại $x_0$, nên nó bằng $0$ theo @prop:unfm-maximum. Vậy $w(x_1) = s(x_1)$.
3. Nếu $s(x_0) < \infty$ tại một điểm của $\operatorname{int} B$ thì $s$ điều hòa trên $\operatorname{int} B$ theo phần 2. Nếu không thì $s = \infty$ trên $\operatorname{int} B$. Vậy cả $\{ s < \infty \}$ lẫn $\{ s = \infty \}$ đều mở. Vì $W$ liên thông nên một trong hai tập là $W$.
:::

::: solution exr:unfm-prove-uniformization
1. Gần mỗi điểm có một hàm chỉnh hình $F$ với $|F| = e^{-G_p}$: bên ngoài $p$, lấy $e^{- (G_p + i G_p^*)}$ với một hàm liên hợp trên một đĩa, và gần $p$, lấy $z e^{- (k + i k^*)}$ với $k = G_p + \log |z|$. Hai hàm như vậy trên một tập liên thông sai khác một thừa số hằng có môđun $1$. Vậy các mầm của các hàm này tạo thành một không gian phủ của $X$. Vì $X$ đơn liên nên không gian phủ này có một lát cắt. Lát cắt đó cho $f_p$. Ta có $|f_p| < 1$, vì $G_p > 0$.
2. Đặt $a = f_p(q)$, $F = \frac{f_p - a}{1 - \bar{a} f_p}$, $h = - \log |F|$, và cho $Z$ là tập không điểm của $F$. Cho $v \in \mathcal{F}_q$ và $\varepsilon > 0$. Khi đó $v - (1 + \varepsilon) h$ dần tới $- \infty$ tại $q$, với mọi cấp $m \geq 1$ của không điểm, và tại các điểm khác của $Z$. Hàm này âm bên ngoài một tập compact. Theo nguyên lý so sánh, nó không lớn hơn $0$. Vậy $G_q \leq h$. Tại $p$, điều này cho $G_q(p) \leq - \log |a| = G_p(q)$. Đổi chỗ $p$ và $q$ để được đẳng thức.
3. Hàm điều hòa $h - G_q \geq 0$ trên $X \setminus Z$ bằng $0$ tại $p$, nên nó bằng $0$. Vậy $h$ hữu hạn bên ngoài $q$, và $Z = \{ q \}$. Tức là $f_p$ chỉ nhận giá trị $a$ tại $q$. Điều này đúng với mỗi $q \neq p$, và giá trị $0$ chỉ được nhận tại $p$. Vậy $f_p$ là đơn ánh, và $X$ song chỉnh hình với $f_p(X) \subseteq \mathbb{D}$. Đây là một miền đơn liên khác $\mathbb{C}$. Theo @thm:rmt-riemann-mapping, nó song chỉnh hình với $\mathbb{D}$.
:::

::: solution exr:unfm-prove-picard
1. Giả sử $f$ bỏ qua $a \neq b$. Khi đó $\frac{f - a}{b - a}$ là một ánh xạ $\mathbb{C} \to \mathbb{C} \setminus \{ 0, 1 \}$. Mặt này có nhóm không abel, nên nó được phủ bởi $\mathbb{D}$. Phép nâng $\mathbb{C} \to \mathbb{D}$ chỉnh hình, vì ánh xạ phủ song chỉnh hình địa phương, và nó là hằng theo định lý Liouville. Vậy $f$ là hằng.
2. Một điểm bất động của $f$ cũng là điểm bất động của $f \circ f$, nên $f$ không có điểm bất động, và $h$ là hàm nguyên. Hàm này bỏ qua $0$, và bỏ qua $1$, vì $f(f(z)) = f(z)$ sẽ làm cho $f(z)$ là một điểm bất động của $f$. Vậy $h$ là một hằng số $c \neq 0, 1$, và
$$ f(f(z)) - z = c \, (f(z) - z) . $$
Lấy đạo hàm, ta được $f'(z) \, (f'(f(z)) - c) = 1 - c \neq 0$. Vậy $f'$ không có không điểm, và $f'(f(z))$ không bao giờ bằng $c$. Hàm nguyên $f' \circ f$ bỏ qua $0$ và $c$, nên nó là hằng. Hàm $f$ khác hằng, vì một hằng có điểm bất động. Vậy $f(\mathbb{C})$ mở, và $f'$ là hằng trên tập đó, do đó là hằng ở mọi nơi. Vậy $f(z) = a z + b$. Vì không có điểm bất động nên $a = 1$ và $b \neq 0$.
:::

::: solution exr:unfm-curvature-comparison
1. Mêtric $\lambda_r \, |dz|$ trên $|z| < r$ là kéo lùi của $m_{\mathbb{D}}$ qua $z \mapsto z/r$, nên nó có độ cong $-1$. Trên $|z| \leq r$, hàm $\lambda$ bị chặn, và $\lambda_r \to \infty$ khi $|z| \to r$. Vậy $\lambda/\lambda_r$ đạt cực đại tại một điểm $z_0$. Tại đó
$$ 0 \geq \Delta \log \lambda - \Delta \log \lambda_r = - K \lambda^2 - \lambda_r^2 \geq \lambda^2 - \lambda_r^2 . $$
Vậy $\lambda \leq \lambda_r$ tại $z_0$, và do đó trên $|z| < r$. Cho $r \to 1$.
2. Cho $m_1 = \lambda_1 \, |dz|$ và $m_2 = \lambda_2 \, |dz|$ là hai mêtric như vậy. Theo @eq:unfm-metric-change, thương $\lambda_1/\lambda_2$ là một hàm trên $X$. Tại điểm cực đại của nó, $0 \geq \Delta \log \lambda_1 - \Delta \log \lambda_2 = \lambda_1^2 - \lambda_2^2$. Vậy $\lambda_1 \leq \lambda_2$ tại đó, và do đó trên $X$. Đổi vai trò hai mêtric để được $\lambda_1 = \lambda_2$.
:::

::: solution exr:unfm-exhaustion
1. Theo @thm:unfm-uniformization áp dụng cho $\Omega_n$, một mặt có hàm Green, có một ánh xạ song chỉnh hình $g_n \colon \Omega_n \to \mathbb{D}$. Sau một tự đẳng cấu của $\mathbb{D}$, ta có $g_n(p) = 0$. Cho $c$ là đạo hàm của nó tại $p$ trong bản đồ $z$. Vì $g_n$ đơn ánh nên $c \neq 0$. Đặt $f_n = g_n/c$ và $R_n = 1/|c|$. Ánh xạ $F = f_{n + 1} \circ f_n^{-1}$ từ $|w| < R_n$ vào $|w| < R_{n + 1}$ có $F(0) = 0$ và $F'(0) = 1$. Theo bổ đề Schwarz áp dụng cho $F(R_n \zeta)/R_{n + 1}$, ta được $R_n/R_{n + 1} \leq 1$.
2. Cố định $m$. Với $n \geq m$, ánh xạ $F_n = f_n \circ f_m^{-1}$ trên $|\zeta| < R_m$ thỏa mãn các điều kiện với $R = R_m$. Vậy trên mỗi đĩa $|\zeta| \leq \rho < R_m$, các ánh xạ này bị chặn bởi cùng một số. Theo @thm:rmt-montel, một dãy con hội tụ đều trên các tập compact, và dãy các $f_n$ trên $\Omega_m$ cũng vậy. Làm điều này với $m = 1, 2, \dots$, mỗi lần với một dãy con của dãy trước, và lấy dãy đường chéo. Dãy này hội tụ đều trên các tập con compact của mỗi $\Omega_m$, và mỗi tập con compact của $X$ nằm trong một $\Omega_m$ nào đó. Giới hạn $f$ có đạo hàm $1$ tại $p$, nên nó không là hằng trên bất kỳ $\Omega_m$ nào. Theo @cor:argp-univalent-limits, nó đơn ánh trên mỗi $\Omega_m$, nên nó đơn ánh trên $X$.
3. Một đường đi đóng trong $X$ là một tập compact, nên nó nằm trong một $\Omega_m$ nào đó và co rút được ở đó. Vậy $X$ đơn liên, và nó song chỉnh hình với miền đơn liên $f(X) \subseteq \mathbb{C}$. Miền này là $\mathbb{C}$, hoặc theo @thm:rmt-riemann-mapping, nó song chỉnh hình với $\mathbb{D}$.
:::

::: solution exr:unfm-algebraic-functions
1. Cho $\pi \colon M \to X$ và $\Gamma$ như trong @thm:unfm-quotients. Cho $x(t)$ và $y(t)$ là hợp thành của các hàm phân hình $x$ và $y$ trên $X$ với $\pi$. Chúng thỏa mãn $F = 0$, và chúng bất biến vì $\pi \circ g = \pi$ với $g \in \Gamma$.
2. Với giống $0$ ta có $M = X = \mathbb{P}^1$, nên $x(t)$ và $y(t)$ là các hàm hữu tỉ (@prop:rsurf-sphere-functions). Với giống $1$ ta có $M = \mathbb{C}$ và một lưới $\Gamma$, nên chúng là các hàm eliptic.
3. Giả sử $x(t)$ khác hằng. Với $t$ nằm ngoài một tập $E$ không có điểm tụ trong $\mathbb{C}$, $(x(t), y(t))$ là một điểm của tập mở $X_0 \subset X$ của @thm:brc-algebraic-function, trên đó $x$ là một tọa độ địa phương. Điều này cho một ánh xạ $\varphi \colon \mathbb{C} \setminus E \to X$. Ánh xạ này chỉnh hình, vì $x \circ \varphi = x(t)$ chỉnh hình ở đó. Cho $t_0 \in E$. Khi $t \to t_0$, $x(t)$ dần tới một điểm $x_0 \in \mathbb{P}^1$. Nghịch ảnh trong $X$ của một đĩa nhỏ quanh $x_0$ là một hợp hữu hạn các đĩa tọa độ rời nhau. Vậy $\varphi$ ánh xạ một đĩa thủng quanh $t_0$ vào một trong các đĩa đó. Trong tọa độ của đĩa đó, $\varphi$ bị chặn, nên điểm bất thường tại $t_0$ bỏ được. Vậy $\varphi$ thác triển thành một ánh xạ chỉnh hình $\mathbb{C} \to X$. Vì $X$ hyperbolic nên $\varphi$ có một phép nâng $\mathbb{C} \to \mathbb{D}$ và là hằng. Khi đó $x(t)$ là hằng, mâu thuẫn với giả thiết. Vậy $x(t)$ là một hằng số $c$. Đa thức $F(c, y)$ khác $0$, vì $F$ bất khả quy có bậc dương theo $y$ và $x - c$ không chia hết nó. Vậy $y(t)$ chỉ có hữu hạn giá trị, và nó là hằng.
:::

::: solution exr:unfm-compute
1. Các giá trị là $0.7012$ với đĩa và $0.7644$ với hình vuông. Hàm Green của hình vuông với cực điểm $0$ dương trên $\mathbb{D}$ và có cực lôgarit tại $0$. Hàm Green của $\mathbb{D}$ là hàm nhỏ nhất như vậy, nên nó không lớn hơn.
2. Các giá trị là $0.9446$, $1.6296$ và $2.3168$. Mỗi lần bán kính tăng gấp đôi, giá trị tăng khoảng $\log 2$. Điều này phù hợp với $\log(R/|z|)$ với $R = n/2$ và $|z| = 4$. Các giá trị không bị chặn, vì $\mathbb{C}$ không có hàm Green.
:::

::: solution exr:unfm-lean
Cả hai khẳng định đều có trong Mathlib.

```lean
import Mathlib.Analysis.Complex.CoveringMap

example : IsCoveringMap
    (fun z : ℂ ↦ (⟨Complex.exp z, z.exp_ne_zero⟩ : {z : ℂ // z ≠ 0})) := by
  exact Complex.isCoveringMap_exp

example (z w : ℂ) : Complex.exp z = Complex.exp w ↔
    ∃ n : ℤ, z = w + n * (2 * Real.pi * Complex.I) := by
  exact Complex.exp_eq_exp_iff_exists_int
```
:::

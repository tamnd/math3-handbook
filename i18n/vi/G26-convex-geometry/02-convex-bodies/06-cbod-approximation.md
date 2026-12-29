---
title: "Xấp xỉ"
source: content/G26-convex-geometry/02-convex-bodies/06-cbod-approximation.md
source_hash: "8e993149"
translator: agent
reviewed_by: ""
---

## Đa diện lồi

Một đa diện lồi là bao lồi của hữu hạn điểm.

::: theorem thm:cbod-polytopes (Xấp xỉ bằng đa diện lồi) {lean="none: Mathlib không có phát biểu này"}
Cho $K$ là một vật thể lồi và $\varepsilon > 0$.

1. Có một đa diện lồi $P \subseteq K$ với $d_H(P, K) \le \varepsilon$.
2. Nếu $0$ là một điểm trong của $K$, thì có một đa diện lồi $P$ với $P \subseteq K \subseteq (1 + \varepsilon) P$.
:::

::: proof

1. Các hình cầu mở bán kính $\varepsilon$ tâm tại các điểm của $K$ phủ $K$, nên hữu hạn hình cầu trong số đó phủ $K$, chẳng hạn các hình cầu tâm $x_1, \dots, x_k$. Đặt $P = \operatorname{conv}\{x_1, \dots, x_k\}$. Khi đó $P \subseteq K$, và $K \subseteq \{x_1, \dots, x_k\} + \varepsilon B \subseteq P + \varepsilon B$.
2. Chọn $\rho > 0$ sao cho $\rho B \subseteq K$; khi đó $h_K(u) \ge \rho$ với $u$ đơn vị. Đặt $\delta = \varepsilon\rho/(1 + \varepsilon)$, và lấy $P$ từ phần 1 với $d_H(P, K) \le \delta$. Với $u$ đơn vị, @eq:cbod-metric cho
$$ h_K(u) \le h_P(u) + \delta \le h_P(u) + \frac{\delta}{\rho} h_K(u) . $$
Vì $1 - \delta/\rho = 1/(1 + \varepsilon)$, điều này nói rằng $h_K(u) \le (1 + \varepsilon) h_P(u)$. Theo tính thuần nhất và @prop:cbod-support-rules, $K \subseteq (1 + \varepsilon)P$.
:::

@fig:cbod-polygons cho thấy cả hai bao hàm của phần 2 với một vật thể phẳng.

::: figure fig:cbod-polygons {fig=g26-cbod-polygons width=0.75}
Một vật thể hình bầu dục $K$, một hình bảy cạnh $P$ có các đỉnh nằm trên biên của $K$, và ảnh vị tự $\lambda P$ với $\lambda \approx 1.14$, hệ số nhỏ nhất sao cho $K \subseteq \lambda P$. Dấu chấm là gốc tọa độ.
:::

::: example ex:cbod-regular-polygons (Các đa giác trong một hình tròn)
Cho $P_m$ là $m$-giác đều có các đỉnh nằm trên đường tròn đơn vị. Hàm tựa của nó lớn nhất, với giá trị $1$, theo hướng của các đỉnh. Nó nhỏ nhất theo hướng của các pháp tuyến ngoài của các cạnh, và ở đó nó bằng khoảng cách $\cos(\pi/m)$ từ một cạnh đến tâm. Vậy theo @eq:cbod-metric
$$ d_H(P_m, B) = 1 - \cos\frac{\pi}{m} \approx \frac{\pi^2}{2m^2} , \qquad P_m \subseteq B \subseteq \frac{1}{\cos(\pi/m)} P_m . $$ {#eq:cbod-regular-polygons}
Với $m = 3, 4, 6, 8, 12$, khoảng cách là $0.5$, $0.2929$, $0.1340$, $0.0761$ và $0.0341$, và hệ số $1/\cos(\pi/m)$ là $2$, $1.4142$, $1.1547$, $1.0824$ và $1.0353$.
:::

## Hàm tựa trơn

Với $x \ne 0$ ta có $h(x) = |x| \, h(x/|x|)$, nên một hàm tựa được xác định bởi các giá trị của nó trên mặt cầu. Ngược lại, mỗi hàm $f$ trên $S^{n-1}$ có mở rộng $\bar f(x) = |x| \, f(x/|x|)$ với $x \ne 0$ và $\bar f(0) = 0$. Ta nói $f$ thuộc lớp $C^k$ nếu $\bar f$ thuộc lớp $C^k$ trên $\mathbb{R}^n \setminus \{0\}$.

::: definition def:cbod-smooth-body (Vật thể trơn có độ cong dương) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Một vật thể lồi $L$ *thuộc lớp $C^\infty_+$* nếu $h_L$ thuộc lớp $C^\infty$ trên $\mathbb{R}^n \setminus \{0\}$ và, với mỗi vectơ đơn vị $u$, ma trận các đạo hàm cấp hai $D^2 h_L(u)$ xác định dương trên $u^\perp$. Tức là $\langle D^2 h_L(u) v, v \rangle > 0$ với mọi $v \ne 0$ có $\langle v, u \rangle = 0$. Với $n = 1$, điều kiện thứ hai không đòi hỏi gì.
:::

Phải bỏ chính hướng $u$ ra. Theo @prop:euler-homogeneous, $\langle \nabla h_L(x), x \rangle = h_L(x)$ ở gần $u$. Đạo hàm của đồng nhất thức này là $D^2 h_L(x) x = 0$, nên $D^2 h_L(u) u = 0$. Với hình cầu, $D^2 |x|$ tại một vectơ đơn vị $u$ là $I - u u^{\mathsf T}$, phép chiếu trực giao lên $u^\perp$, nên $B$ thuộc lớp $C^\infty_+$.

::: theorem thm:cbod-smooth-approximation (Xấp xỉ bằng vật thể trơn) {lean="none: Mathlib không có phát biểu này"}
Với mỗi vật thể lồi $K$ và mỗi $\varepsilon > 0$, có một vật thể lồi $L$ thuộc lớp $C^\infty_+$ với $d_H(K, L) \le \varepsilon$.
:::

Chứng minh có bốn bước.

1. Lấy trung bình $h = h_K$ trên các hình cầu nhỏ có bán kính tăng theo $|x|$: $Th(x) = \int h(x + |x|z) \, \varphi(|z|) \, dz$.
2. Phép lấy trung bình giữ nguyên tính thuần nhất và tính dưới cộng tính, nên $Th$ là hàm tựa của một vật thể gần $K$.
3. Phép thế $y = x + |x|z$ chuyển $x$ vào một hạch trơn, nên $Th$ trơn ở ngoài $0$.
4. Cộng thêm $\delta|x|$ thì cộng thêm $\delta(I - uu^{\mathsf T})$ vào đạo hàm cấp hai tại $u$, và điều này cho độ cong dương.

::: proof
Cho $K \subseteq RB$ và $0 < \delta < 1/2$. Hàm $g(s) = e^{-1/s}$ với $s > 0$, $g(s) = 0$ với $s \le 0$ là hàm trơn (@exr:tay-bump, sau @ex:tay-flat). Đặt $\varphi(r) = c \, g(\delta^2 - r^2)$, với $c > 0$ sao cho $\int_{\mathbb{R}^n} \varphi(|z|) \, dz = 1$. Khi đó $z \mapsto \varphi(|z|)$ trơn, không âm, và bằng $0$ với $|z| \ge \delta$. Định nghĩa $Th$ như ở bước 1.

Tính thuần nhất và khoảng cách. Với $\lambda \ge 0$ ta có $h(\lambda x + |\lambda x| z) = \lambda h(x + |x|z)$, nên $Th(\lambda x) = \lambda \, Th(x)$. Theo @eq:cbod-support-lipschitz, $|h(x + |x|z) - h(x)| \le R\delta|x|$ với $|z| \le \delta$, nên $|Th(x) - h(x)| \le R\delta |x|$.

Tính dưới cộng tính. Cố định $x$ và $y$, và đặt $G(r) = \int h(x + y + rz) \, \varphi(|z|) \, dz$ với $r \in \mathbb{R}$. Hàm $G$ lồi vì nó là một trung bình của các hàm lồi theo $r$. Phép thế $z \mapsto -z$ cho thấy $G$ là hàm chẵn. Với $0 \le r < s$, ta có thể viết $r$ thành một tổ hợp lồi của $s$ và $-s$, nên $G(r) \le G(s)$. Với $|x + y| \le |x| + |y|$ và tính dưới cộng tính của $h$,
$$ Th(x + y) = G(|x + y|) \le G(|x| + |y|) \le \int \big( h(x + |x|z) + h(y + |y|z) \big) \varphi(|z|) \, dz = Th(x) + Th(y) . $$
Theo @thm:cbod-support, $Th = h_{K'}$ với một vật thể lồi $K'$, và $d_H(K, K') \le R\delta$ theo @prop:cbod-metric.

Tính trơn. Với $x \ne 0$, phép thế $y = x + |x|z$, @thm:cvar-linear và tính bất biến tịnh tiến của độ đo Lebesgue cho
$$ Th(x) = \int h(y) \, k(x, y) \, dy , \qquad k(x, y) = |x|^{-n} \Phi\big( (y - x) / |x| \big) , $$
với $\Phi(z) = \varphi(|z|)$. Hạch $k$ trơn trên $(\mathbb{R}^n \setminus \{0\}) \times \mathbb{R}^n$. Cố định $x_0 \ne 0$ và cho $|x - x_0| \le |x_0|/2$. Khi đó $k(x, y) = 0$ trừ khi $|y| \le (1 + \delta)|x| \le 3|x_0|$. Mỗi đạo hàm riêng của $k$ theo $x$ là liên tục, nên nó bị chặn trên tập compact các cặp $(x, y)$ này, và $h$ bị chặn trên $3|x_0| B$. Theo @thm:mct-parameter-derivative, dùng một lần cho mỗi đạo hàm riêng, $Th$ có các đạo hàm riêng liên tục mọi cấp ở gần $x_0$.

Độ cong. Đặt $H = Th + \delta |x|$, hàm tựa của $L = K' + \delta B$. Khi đó $d_H(K, L) \le (R + 1)\delta$. Cố định một vectơ đơn vị $u$. Hàm $Th$ lồi và thuộc lớp $C^2$ trên một hình cầu tâm $u$ không chứa $0$, nên $D^2 Th(u)$ nửa xác định dương theo @prop:ext-convex-hessian. Với $v \perp u$ ta được $\langle D^2 H(u) v, v \rangle \ge \delta \langle (I - uu^{\mathsf T}) v, v \rangle = \delta |v|^2$. Vậy $L$ thuộc lớp $C^\infty_+$, và $\delta \le \varepsilon/(R + 1)$ cho $d_H(K, L) \le \varepsilon$.
:::

## Hiệu của các hàm tựa

::: proposition prop:cbod-differences (Hiệu của các hàm tựa) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Cho $f$ là một hàm thuộc lớp $C^2$ trên $S^{n-1}$. Khi đó có một vật thể lồi $K$ và một số $r \ge 0$ sao cho $f = h_K - r h_B$ trên $S^{n-1}$.
:::

::: proof
Với $n = 1$, mặt cầu là $\{1, -1\}$. Một hàm $g$ trên $\mathbb{R}$ thuần nhất dương là hàm dưới tuyến tính khi và chỉ khi $g(1) + g(-1) \ge 0$. Với $r = \max(|f(1)|, |f(-1)|)$, mở rộng của $f + r$ thỏa điều này.

Cho $n \ge 2$ và $g = \bar f + r|x|$, với $r$ được chọn ở dưới. Khi đó $g$ thuần nhất dương và liên tục. Một hàm lồi thuần nhất dương là hàm dưới tuyến tính, vì $g(x + y) = 2g\big(\frac{x + y}{2}\big) \le g(x) + g(y)$. Vậy theo @thm:cbod-support, chỉ cần chứng minh rằng $g$ lồi.

Như với $h_L$ ở trên, $D^2 \bar f(u) u = 0$ với $u$ đơn vị, và $D^2\bar f(u)$ đối xứng theo @thm:schwarz. Gọi $M$ là giá trị lớn nhất của chuẩn toán tử của $D^2 \bar f$ trên mặt cầu, và lấy $r \ge M$. Với $v = \alpha u + w$ có $w \perp u$,
$$ \langle D^2 g(u) v, v \rangle = \langle D^2 \bar f(u) w, w \rangle + r |w|^2 \ge (r - M)|w|^2 \ge 0 . $$
Các đạo hàm cấp một của $g$ thuần nhất bậc $0$, nên $D^2 g(x) = |x|^{-1} D^2 g(x/|x|)$, và $D^2 g(x)$ nửa xác định dương với mọi $x \ne 0$.

Cho $a, b \in \mathbb{R}^n$ và $0 \le t \le 1$. Nếu đường thẳng qua $a$ và $b$ không đi qua $0$, thì $s \mapsto g(a + s(b - a))$ có đạo hàm cấp hai không âm trên $\mathbb{R}$, nên nó lồi theo @prop:convex-second-derivative. Nếu đường thẳng đi qua $0$, dời $a$ và $b$ đi một vectơ nhỏ không song song với $b - a$. Điều này làm được vì $n \ge 2$. Bất đẳng thức lồi cho các điểm đã dời còn đúng khi qua giới hạn, vì $g$ liên tục. Vậy $g$ lồi, $g = h_K$, và $f = h_K - r$ trên $S^{n-1}$.
:::

::: check chk:cbod-approximation

1. Theo @eq:cbod-regular-polygons, với những $m$ nào thì $d_H(P_m, B) < 0.01$?
2. Vì sao $Th$ trong chứng minh của @thm:cbod-smooth-approximation không trơn tại $0$ khi $K = B$?
3. Chứng minh rằng đoạn thẳng $[-e_1, e_1]$ trong $\mathbb{R}^2$ không thuộc lớp $C^\infty_+$.
:::

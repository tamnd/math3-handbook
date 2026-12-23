---
title: Bốn ánh xạ
source: content/G6-riemann-surfaces/02-branched-coverings/01-brc-examples.md
source_hash: "c6392866"
translator: agent
reviewed_by: ""
---

Mỗi mặt xuyên suốt của Chương 1 đi kèm một ánh xạ vào $\mathbb{P}^1$. Mục này đếm các nghịch ảnh của một điểm qua bốn ánh xạ như vậy. Trong mỗi trường hợp, hầu hết các điểm có cùng một số $n$ nghịch ảnh, và một vài điểm có ít hơn.

## Lũy thừa trên mặt cầu

Cho $n \ge 1$ và cho $f \colon \mathbb{P}^1 \to \mathbb{P}^1$ là $f(z) = z^n$, với $f(\infty) = \infty$. Trong bản đồ $u = 1/z$ tại $\infty$, ánh xạ lại là $u \mapsto u^n$, nên $f$ chỉnh hình. Một điểm $w \ne 0, \infty$ có $n$ nghịch ảnh $a, a \zeta, \dots, a \zeta^{n-1}$, trong đó $a^n = w$ và $\zeta = e^{2 \pi i / n}$. Hai điểm $0$ và $\infty$ mỗi điểm có một nghịch ảnh. Khi $w = r e^{i t}$ chạy một vòng quanh đường tròn $|w| = r$, với $t$ từ $0$ tới $2 \pi$, nghịch ảnh $r^{1/n} e^{i t / n}$ chạy từ $r^{1/n}$ tới $r^{1/n} \zeta$. Vậy một đường đóng quanh $0$ chuyển mỗi nghịch ảnh tới nghịch ảnh kế tiếp, như trong @fig:brc-opening với $n = 3$.

## Mặt siêu eliptic giống hai

Cho $X$ là mặt Riemann compact của $y^2 = x^5 - 1$ trong Mục 1.7. Đó là đường cong afin của @prop:rsurf-hyperelliptic-chart cùng thêm một điểm $\infty_X$, tức điểm $u = v = 0$ của bản đồ $v^2 = u - u^6$ trong @eq:rsurf-second-chart, với $u = 1/x$ và $v = y/x^3$. Hàm $x$ là một ánh xạ chỉnh hình $X \to \mathbb{P}^1$, với $x(\infty_X) = \infty$.

Đặt $\zeta = e^{2 \pi i / 5}$. Một giá trị $x_0 \in \mathbb{C}$ với $x_0^5 \ne 1$ có hai nghịch ảnh $(x_0, \pm y_0)$, trong đó $y_0^2 = x_0^5 - 1$ và $y_0 \ne 0$. Mỗi giá trị trong năm giá trị $\zeta^k$ có một nghịch ảnh $(\zeta^k, 0)$, và $\infty$ có một nghịch ảnh là $\infty_X$. Theo @prop:rsurf-hyperelliptic-chart, $x$ có bội $2$ tại $(\zeta^k, 0)$. Cũng mệnh đề đó, áp dụng cho $v^2 = u - u^6$, cho $u$ bội $2$ tại $\infty_X$, nên $x = 1/u$ có một cực điểm cấp $2$ tại đó. Tại mỗi điểm trong sáu điểm mà hai nghịch ảnh gặp nhau, ánh xạ $x$ trông giống $z \mapsto z^2$.

## Hàm Weierstrass

Cho $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ là một dàn (@def:ell-lattice), và cho $\wp$ là hàm Weierstrass của nó (@def:ell-wp). Hàm này eliptic, nên nó cho một hàm trên hình xuyến $\mathbb{C}/\Lambda$ (@def:ell-torus). Các cực điểm duy nhất của nó là các điểm của $\Lambda$, nơi nó có phần chính $1/z^2$. Vậy nó là một ánh xạ chỉnh hình $\wp \colon \mathbb{C}/\Lambda \to \mathbb{P}^1$, với $\wp(0) = \infty$.

::: proposition prop:brc-wp-degree (Hàm $\wp$ trên hình xuyến) {lean="none: Mathlib không có định lý rằng một hàm eliptic có số không điểm bằng số cực điểm"}
Mỗi giá trị $c \in \mathbb{P}^1$ được $\wp$ nhận tại hai điểm của $\mathbb{C}/\Lambda$, tính cả bội. Các nghịch ảnh của $\wp(z)$ là $z$ và $-z$. Chúng trùng nhau đúng tại bốn điểm có $2z \in \Lambda$, đó là
$$ 0 , \quad \tfrac{1}{2} \omega_1 , \quad \tfrac{1}{2} \omega_2 , \quad \tfrac{1}{2} (\omega_1 + \omega_2) , $$ {#eq:brc-half-periods}
với các giá trị $\infty$, $e_1$, $e_3$ và $e_2$ của @prop:ell-distinct-roots, mỗi giá trị được nhận với bội $2$.
:::

::: proof
Hàm $\wp$ là hàm eliptic cấp $2$, vì cực điểm duy nhất của nó trong một hình bình hành cơ bản là cực điểm kép tại $0$. Vậy nó nhận mỗi giá trị $c \in \mathbb{C}$ hai lần, tính cả bội (@thm:ell-zeros-poles). Nó chỉ nhận giá trị $\infty$ tại $0$, với cấp $2$. Vì $\wp$ chẵn nên $\wp(-z) = \wp(z)$, do đó $z$ và $-z$ là các nghịch ảnh của $\wp(z)$. Nếu chúng là hai điểm phân biệt của hình xuyến thì chúng là hai nghịch ảnh, mỗi nghịch ảnh có bội $1$. Chúng trùng nhau khi $-z \equiv z$, tức là khi $2z \in \Lambda$, và điều này cho @eq:brc-half-periods. Tại $0$, bội là cấp $2$ của cực điểm. Tại ba nửa chu kỳ, $\wp'$ có một không điểm đơn (@prop:ell-distinct-roots), nên $\wp - e_i$ có một không điểm cấp $2$.
:::

Vậy bên ngoài bốn điểm này, $\wp$ là ánh xạ hai-một, còn tại chúng nó là một-một (@fig:brc-wp). Mục 2.7 xem $\mathbb{P}^1$ ở đây như thương của hình xuyến theo $z \mapsto -z$.

::: figure fig:brc-wp {fig=g6-brc-wp width=0.8}
Bên trái, một hình bình hành cơ bản với bốn điểm $2z \in \Lambda$ được đánh dấu: $0$ tại các góc và ba nửa chu kỳ. Các điểm $z$ và $-z$ được vẽ cùng màu. Bên phải, $\mathbb{P}^1$ với bốn giá trị $\infty$, $e_1$, $e_2$, $e_3$, mỗi giá trị có một nghịch ảnh.
:::

## Các đường cong Fermat

Cho $d \ge 2$ và cho $C_d \subset \mathbb{P}^2$ là đường cong Fermat $x^d + y^d = z^d$, đường cong này trơn theo @prop:rsurf-fermat-klein-smooth và liên thông theo @exr:rsurf-fermat. Cho $f \colon C_d \to \mathbb{P}^1$ là $f(x : y : z) = (x : z)$. Ánh xạ này xác định tại mọi điểm của $C_d$, vì $x = z = 0$ kéo theo $y^d = 0$. Nó chỉnh hình: tại nơi $z \ne 0$ nó là hàm $x/z$, và tại nơi $x \ne 0$ nó là $z/x$ trong bản đồ tại $\infty$.

Thớ phía trên $(a : 1)$ gồm các điểm $(a : b : 1)$ với $b^d = 1 - a^d$. Có $d$ điểm như vậy nếu $a^d \ne 1$, và có một điểm, là $(a : 0 : 1)$, nếu $a^d = 1$. Thớ phía trên $(1 : 0)$ gồm các điểm $(1 : \eta : 0)$ với $\eta^d = -1$, và có $d$ điểm như vậy. Gần $(a : 0 : 1)$ với $a^d = 1$, tọa độ afin $y$ là một bản đồ, vì $\partial (x^d + y^d - 1) / \partial x = d a^{d-1} \ne 0$. Từ $x^d - 1 = -y^d$ ta được $x - a = -y^d / g(x)$, trong đó $g(x) = (x^d - 1)/(x - a)$ có $g(a) = d a^{d - 1} \ne 0$. Vậy $x - a$ triệt tiêu với cấp $d$ tại điểm này. Ánh xạ $f$ nhận $d$ giá trị đúng một lần và nhận mọi giá trị khác $d$ lần.

::: check chk:brc-examples
1. Tìm các nghịch ảnh của $w = -8$ qua $z \mapsto z^3$, và kiểm tra rằng khi $w$ quay nửa vòng quanh $0$, mỗi nghịch ảnh dịch chuyển một góc $\pi / 3$.
2. Mặt compact của $y^2 = x^5 - 1$ có đúng một điểm phía trên những giá trị nào của $x$? Vì sao $y$ không là một bản đồ tại $\infty_X$?
3. Với đường bậc ba Fermat $x^3 + y^3 = z^3$, hãy liệt kê ba điểm phía trên $(1 : 0)$ và ba giá trị có một nghịch ảnh.
:::

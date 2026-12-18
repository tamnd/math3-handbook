---
title: Các họ ánh xạ và các họ dòng
source: content/N10-dynamical-systems/05-bifurcations/01-bif-families.md
source_hash: "c61a184e"
translator: agent
reviewed_by: ""
---

Một mô hình có các tham số: một tốc độ tăng trưởng, một biên độ ngoại lực, một hằng số liên kết. Vậy đối tượng nghiên cứu là một họ ánh xạ $x \mapsto f(x, \mu)$, hoặc một họ trường vectơ $x' = f(x, \mu)$, trong đó $f$ xác định trên một tập mở của $\mathbb{R}^n \times \mathbb{R}$ và là $C^k$ theo cả hai biến cùng lúc. Ta cũng viết $f_\mu = f(\cdot, \mu)$. Mục này chỉ ra rằng rẽ nhánh chỉ có thể xảy ra ở nơi một điểm bất động không hyperbolic. Sau đó nó nhắc lại các rẽ nhánh của N4 và thêm rẽ nhánh xuyên tới hạn.

## Các điểm bất động hyperbolic không rẽ nhánh

Trong N4, một giá trị rẽ nhánh của một phương trình trên đường thẳng là một tham số mà tại đó số lượng hoặc loại của các điểm cân bằng thay đổi (@def:foe-bifurcation). Ta dùng từ này theo cùng nghĩa cho các ánh xạ và các dòng trong $\mathbb{R}^n$, gần một điểm $p_0$. Khi đó $\mu_0$ là một giá trị rẽ nhánh tại $p_0$ nếu, với $\mu$ gần $\mu_0$ tùy ý, chân dung pha của $f_\mu$ gần $p_0$ khác chân dung pha của $f_{\mu_0}$. @sec:bif-normal-forms làm chính xác khái niệm “cùng một chân dung pha”.

::: proposition prop:bif-hyperbolic (Các điểm bất động hyperbolic tồn tại tiếp trong một họ)
Cho $f(x, \mu)$ là $C^1$ gần $(p_0, \mu_0)$, và cho $p_0$ là một điểm bất động hyperbolic của $f_{\mu_0}$. Có các lân cận $V$ của $p_0$ và $I$ của $\mu_0$ và một đường cong $C^1$ $p \colon I \to V$ với $p(\mu_0) = p_0$ sao cho, với $\mu \in I$:

1. $p(\mu)$ là điểm bất động duy nhất của $f_\mu$ trong $V$;
2. $p(\mu)$ là hyperbolic, và $D_x f_\mu(p(\mu))$ có số trị riêng bên trong đường tròn đơn vị bằng số trị riêng như vậy của $D_x f_{\mu_0}(p_0)$;
3. $f_\mu$ gần $p(\mu)$ liên hợp tô pô với $f_{\mu_0}$ gần $p_0$.
:::

::: proof
Cho $B$ là một hình cầu đóng tâm $p_0$ như trong @thm:sst-persistence. Đạo hàm $D_x f$ liên tục đều trên tập compact $B \times [\mu_0 - 1, \mu_0 + 1]$, nên $d_1(f_{\mu_0}, f_\mu) \to 0$ trên $B$ khi $\mu \to \mu_0$. Vậy với $\mu$ gần $\mu_0$, @thm:sst-persistence cho 1 và 2. Đường cong là $C^1$ theo định lý hàm ẩn, như trong @eq:sst-branch.

Với 3, đặt $A = D_x f_{\mu_0}(p_0)$ và $A_\mu = D_x f_\mu(p(\mu))$. Theo @thm:hgr-hartman-grobman, $f_\mu$ gần $p(\mu)$ liên hợp với $A_\mu$ gần $0$, và $f_{\mu_0}$ gần $p_0$ liên hợp với $A$ gần $0$. Còn phải liên hợp $A_\mu$ với $A$ gần $0$. Đặt $F(x) = (A_\mu - A)x$, và cắt nó như trong @prop:hgr-cutoff. Hàm đã cắt $\tilde F$ bị chặn, trùng với $F$ gần $0$, và hằng số Lipschitz của nó không quá một bội cố định của $\lVert A_\mu - A \rVert$, đại lượng này dần tới $0$. Theo @lem:hgr-unique, với $0$ và $\tilde F$ là hai nhiễu, có một phép đồng phôi $h$ với $h \circ A = (A + \tilde F) \circ h$. Cả hai ánh xạ có $0$ là điểm bất động duy nhất, nên $h(0) = 0$. Gần $0$, ánh xạ $A + \tilde F$ là $A_\mu$. Hợp ba phép liên hợp lại cho 3.
:::

Vậy một rẽ nhánh tại $p_0$ cần một điểm bất động không hyperbolic: một nhân tử nào đó nằm trên đường tròn đơn vị. Với một điểm cân bằng của một dòng, nó cần một trị riêng trên trục ảo. Ánh xạ thời gian một của dòng có các nhân tử $e^\lambda$ ứng với các trị riêng $\lambda$ (@prop:hgr-time-one), nên hai điều kiện khớp nhau: $\lambda = 0$ cho nhân tử $1$, và $\lambda = \pm i\omega$ cho $e^{\pm i\omega}$. Trong một họ một tham số, thông thường mỗi lần chỉ một nhân tử thực hoặc một cặp phức chạm tới đường tròn. Điều này cho các trường hợp của chương này.

- Một nhân tử $1$, hoặc một trị riêng $0$ của một dòng: rẽ nhánh gấp (@sec:bif-saddle-node), và khi họ có một điểm bất động với mọi $\mu$, rẽ nhánh xuyên tới hạn dưới đây.
- Một nhân tử $-1$: rẽ nhánh lật (@sec:bif-flip). Các dòng không có tương tự tại một điểm cân bằng, vì $e^\lambda \ne -1$ với $\lambda$ thực.
- Một cặp phức trên đường tròn đơn vị: rẽ nhánh Neimark-Sacker (@sec:bif-neimark-sacker). Với các dòng, một cặp trên trục ảo cho rẽ nhánh Hopf (@sec:bif-hopf).

## Các rẽ nhánh của N4

N4 đã tìm ra hai rẽ nhánh trên đường thẳng. Trong rẽ nhánh yên-nút của $y' = r + y^2$ (@eq:foe-saddle-node), hai điểm cân bằng gặp nhau rồi biến mất, và @prop:foe-saddle-node cho phép thử $f = f_y = 0$, $f_{yy} \ne 0$, $f_r \ne 0$. Trong rẽ nhánh chĩa của $y' = ry - y^3$ (@eq:foe-pitchfork), một tính đối xứng giữ $0$ là một điểm cân bằng với mọi $r$, và hai điểm cân bằng mới tách ra từ nó. Các ô (a) và (c) của @fig:bif-opening vẽ chúng theo ký hiệu của chương này. @sec:bif-saddle-node chứng minh phép thử yên-nút cho các ánh xạ, và @exr:bif-pitchfork-theorem cho phép thử của rẽ nhánh chĩa.

## Rẽ nhánh xuyên tới hạn

Nhiều họ có một điểm bất động không di chuyển theo tham số. Trong một mô hình quần thể, trạng thái $0$, sự tuyệt chủng, là một điểm cân bằng với mọi tốc độ tăng trưởng. Khi đó phép thử gấp thất bại, vì $f_\mu = 0$ dọc theo $x = 0$. Ví dụ đơn giản nhất là
$$ x' = \mu x - x^2 . $$ {#eq:bif-transcritical}
Các điểm cân bằng của nó là $0$ và $\mu$, với các trị riêng $f_x(0, \mu) = \mu$ và $f_x(\mu, \mu) = \mu - 2\mu = -\mu$. Với $\mu < 0$, điểm cân bằng $0$ hút và $\mu$ đẩy. Với $\mu > 0$ thì ngược lại. Hai nhánh cắt nhau tại $\mu = 0$ và đổi tính ổn định cho nhau (@fig:bif-transcritical).

::: figure fig:bif-transcritical {fig=n10-bif-transcritical width=0.62}
Rẽ nhánh xuyên tới hạn của $x' = \mu x - x^2$ trong mặt phẳng $(\mu, x)$. Các điểm cân bằng nằm trên các đường thẳng $x = 0$ và $x = \mu$; các phần hút vẽ nét liền (màu nhấn) và các phần đẩy vẽ nét đứt. Các mũi tên dọc chỉ hướng của dòng trên đường pha tại mỗi $\mu$. Tại $\mu = 0$, hai nhánh cắt nhau và đổi tính ổn định cho nhau.
:::

::: definition def:bif-transcritical (Rẽ nhánh xuyên tới hạn)
Cho $f(x, \mu)$ là một họ $C^2$ trên $\mathbb{R}$ với $f(0, \mu) = 0$ với mọi $\mu$ gần $0$. Họ dòng $x' = f(x, \mu)$ có một **rẽ nhánh xuyên tới hạn** tại $(0, 0)$ nếu
$$ f_x(0, 0) = 0 , \qquad f_{x\mu}(0, 0) \ne 0 , \qquad f_{xx}(0, 0) \ne 0 . $$ {#eq:bif-transcritical-test}
Họ ánh xạ $x \mapsto f(x, \mu)$ có một rẽ nhánh xuyên tới hạn tại $(0, 0)$ nếu điều tương tự đúng với $f_x(0, 0) = 1$ thay cho $f_x(0, 0) = 0$.
:::

::: proposition prop:bif-transcritical (Sự trao đổi tính ổn định)
Cho họ dòng $x' = f(x, \mu)$ có một rẽ nhánh xuyên tới hạn tại $(0, 0)$. Gần $(0, 0)$, các điểm cân bằng là các điểm $x = 0$ và các điểm của một đường cong $C^1$ $x = q(\mu)$ với
$$ q(0) = 0 , \qquad q'(0) = -\frac{2 f_{x\mu}(0, 0)}{f_{xx}(0, 0)} . $$
Các trị riêng của chúng là
$$ f_x(0, \mu) = f_{x\mu}(0, 0) \, \mu + o(\mu) , \qquad f_x(q(\mu), \mu) = -f_{x\mu}(0, 0) \, \mu + o(\mu) , $$
nên với $\mu \ne 0$ nhỏ, một trong hai điểm hút và điểm kia đẩy, và chúng đổi vai trò cho nhau khi $\mu$ đi qua $0$. Với một họ ánh xạ, điều tương tự đúng, với các nhân tử $1 + f_{x\mu}(0, 0)\mu + o(\mu)$ và $1 - f_{x\mu}(0, 0)\mu + o(\mu)$.
:::

::: proof
Viết $f(x, \mu) = x \, g(x, \mu)$ với
$$ g(x, \mu) = \int_0^1 f_x(sx, \mu) \, ds , $$
điều này đúng vì $f(0, \mu) = 0$. Hàm $g$ là $C^1$, với $g(0, \mu) = f_x(0, \mu)$, $g_x(0, 0) = \frac12 f_{xx}(0, 0)$ và $g_\mu(0, 0) = f_{x\mu}(0, 0)$. Các không điểm của $f$ là $x = 0$ và các không điểm của $g$. Vì $g(0, 0) = 0$ và $g_x(0, 0) \ne 0$, @thm:bder-implicit-function cho các không điểm của $g$ gần $(0, 0)$ dưới dạng một đường cong $C^1$ $x = q(\mu)$, với $q'(0) = -g_\mu(0, 0)/g_x(0, 0)$, đó là giá trị đã nêu. Tại $x = 0$, trị riêng là $g(0, \mu) = f_{x\mu}(0, 0)\mu + o(\mu)$. Tại $x = q(\mu)$ ta có $g = 0$, nên
$$ f_x = g + x g_x = q(\mu) \, g_x(q(\mu), \mu) = -\frac{2 f_{x\mu}(0, 0) \, \mu}{f_{xx}(0, 0)} \cdot \frac{f_{xx}(0, 0)}{2} + o(\mu) = -f_{x\mu}(0, 0) \, \mu + o(\mu) . $$
Với một ánh xạ, áp dụng điều này cho $f(x, \mu) - x$, có các điểm cân bằng là các điểm bất động của $f_\mu$ và có đạo hàm là $f_x - 1$. Một điểm bất động hút khi nhân tử của nó nằm trong $(-1, 1)$ và đẩy khi nhân tử lớn hơn $1$ (@thm:orb-attracting, @prop:orb-repelling).
:::

::: example ex:bif-logistic-transcritical (Ánh xạ logistic tại $\mu = 1$)
Với $f(x, \mu) = \mu x(1 - x)$ ta có $f(0, \mu) = 0$, $f_x(0, 1) = 1$, $f_{x\mu}(0, 1) = 1$ và $f_{xx} = -2\mu = -2$. Vậy họ logistic có một rẽ nhánh xuyên tới hạn tại $\mu = 1$, với tham số $\mu - 1$ thay cho $\mu$. Nhánh thứ hai là $q(\mu) = 1 - 1/\mu$, với $q'(1) = 1 = -2 \cdot 1/(-2)$. Ở đây các nhân tử chính xác là $\mu = 1 + (\mu - 1)$ tại $0$ và $2 - \mu = 1 - (\mu - 1)$ tại $q(\mu)$. Với $\mu < 1$, điểm bất động $0$ hút, còn điểm bất động thứ hai âm và đẩy; với $\mu$ hơi lớn hơn $1$, các vai trò đổi cho nhau.
:::

::: check chk:bif-families
1. Vì sao điểm bất động $0$ của $x \mapsto \frac12 x + \mu x^2$ không thể rẽ nhánh tại $\mu = 0$?
2. Tìm các nhân tử của các điểm bất động của ánh xạ thời gian một của @eq:bif-transcritical với $\mu = 0.1$.
3. Ánh xạ $x \mapsto \mu \sin x$ có một rẽ nhánh xuyên tới hạn tại $(0, 1)$ không? Điều kiện nào của @def:bif-transcritical thất bại?
:::

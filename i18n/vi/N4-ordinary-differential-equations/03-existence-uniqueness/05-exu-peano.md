---
title: Khi tính duy nhất không còn
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/05-exu-peano.md
source_hash: "ee0938f2"
translator: agent
reviewed_by: ""
---

Điều kiện Lipschitz đã cho sự tồn tại và tính duy nhất cùng một lúc. Hai phần này cần những thứ khác nhau. Định lý Peano của N3 cho một nghiệm với mỗi vế phải liên tục, và mục này chỉ ra rằng tính liên tục không cho tính duy nhất. Sau đó nó chứng minh định lý Osgood, định lý cho tính duy nhất dưới một điều kiện yếu hơn điều kiện Lipschitz.

## Sự tồn tại khi không có điều kiện Lipschitz

Trong N3, định lý Peano cho một nghiệm của $y' = f(t, y)$, $y(a) = y_0$ trên $[a, a + h]$ với mỗi $f$ liên tục trên một hình chữ nhật, với $h = \min(\alpha, r/M)$ như trong định lý Picard và Lindelöf (@thm:asc-peano). Chứng minh lấy một giới hạn của các đa giác Euler nhờ định lý Arzelà và Ascoli. Nó vẫn đúng mà không cần thay đổi cho các hệ trên một hộp $[a, a + \alpha] \times \bar B(\mathbf{x}_0, r)$. Các đa giác có tốc độ không vượt quá $M$, chúng tạo thành một họ bị chặn và đồng liên tục các ánh xạ vào $\mathbb{R}^n$, và một dãy con hội tụ đều tới một nghiệm. Phép phản xạ của @thm:exu-picard-lindelof cho phía bên trái. Vậy một $\mathbf{f}$ liên tục trên một tập mở $U$ có một nghiệm đi qua mỗi điểm của $U$.

Định lý không nói đa giác nào hội tụ, chỉ nói rằng có một dãy con nào đó hội tụ. Khi có nhiều nghiệm, những dãy con khác nhau có thể chọn ra những nghiệm khác nhau.

## Nhiều nghiệm

::: example ex:exu-cube-root (Phương trình $y' = 3y^{2/3}$)
Vế phải $f(t, y) = 3y^{2/3} = 3 (y^2)^{1/3}$ liên tục trên $\mathbb{R}^2$, và nó Lipschitz địa phương trên mỗi nửa mặt phẳng $y > 0$ và $y < 0$, theo @prop:exu-c1-lipschitz. Nó không Lipschitz địa phương gần $y = 0$. Qua điểm $(0, 0)$ có các nghiệm $y = 0$ và $y = t^3$. Với mỗi $a \le 0 \le b$, hàm
$$ y(t) = \begin{cases} (t - a)^3 & t < a , \\ 0 & a \le t \le b , \\ (t - b)^3 & t > b \end{cases} $$
cũng là một nghiệm trên $\mathbb{R}$: trên mỗi mảnh trong ba mảnh, nó giải phương trình, và tại $a$ và $b$ các mảnh gặp nhau với giá trị $0$ và đạo hàm $0$. Các trường hợp $a = -\infty$ và $b = \infty$, khi thiếu một mảnh, cho thêm những nghiệm khác nữa. Vậy có vô hạn nghiệm đi qua $(0, 0)$, mỗi nghiệm xác định trên toàn bộ $\mathbb{R}$.
:::

@fig:exu-nonunique cho thấy các nghiệm đi qua $(0, 0)$. Chúng lấp đầy miền giữa trục $y = 0$ và đường bậc ba $y = t^3$: mỗi điểm của miền này nằm trên một nghiệm trong số đó. Một điểm $(t_1, y_1)$ với $y_1 \ne 0$ có một nghiệm duy nhất gần $t_1$, theo @thm:exu-picard-lindelof trên một nửa mặt phẳng. Tính duy nhất chỉ không còn ở nơi các nghiệm chạm vào đường $y = 0$, và ở đó chúng có thể chờ một khoảng thời gian bất kỳ trước khi rời khỏi nó.

::: figure fig:exu-nonunique {fig=n4-exu-nonunique width=0.75}
Các nghiệm của $y' = 3y^{2/3}$ đi qua $(0, 0)$. Mỗi nghiệm ở trên trục $y = 0$ một lúc, trên một đoạn $[a, b]$ với $a \le 0 \le b$, và rời khỏi trục dọc theo một đường bậc ba tịnh tiến $(t - b)^3$ về bên phải và $(t - a)^3$ về bên trái. Đường màu nhấn là $y = t^3$, với $a = b = 0$. Mỗi điểm của miền tô bóng giữa trục và đường bậc ba nằm trên một nghiệm đi qua gốc tọa độ.
:::

::: pitfall pit:exu-numerics-nonunique (Một chương trình chọn một nghiệm)
Phương pháp Euler cho $y' = 3y^{2/3}$ từ $y(0) = 0$ cho $y_k = 0$ với mọi $k$, vì $f(t, 0) = 0$. Mỗi phương pháp Runge và Kutta cũng vậy. Chương trình trả về một nghiệm và không cho dấu hiệu nào rằng còn những nghiệm khác. Một sai số làm tròn $10^{-16}$ trong giá trị ban đầu cho nghiệm $(t + 10^{-16/3})^3$, nghiệm này rời trục ngay lập tức. Một chương trình không thể quyết định một câu hỏi về tính duy nhất. Chỉ việc phân tích $f$ mới làm được.
:::

## Điều kiện Osgood

Điều kiện Lipschitz chặn $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert$ bởi một hàm tuyến tính của khoảng cách. Với $y' = 3y^{2/3}$, cận gần $0$ là $3|y - z|^{2/3}$, lớn hơn tuyến tính rất nhiều khi khoảng cách nhỏ. Osgood đã tìm ra ranh giới chính xác giữa hai trường hợp: nó là một tính chất của tích phân của $1/\omega$ gần $0$.

::: definition def:exu-osgood-condition (Điều kiện Osgood)
Cho $\omega \colon [0, \infty) \to [0, \infty)$ liên tục và tăng, với $\omega(0) = 0$, $\omega(r) > 0$ khi $r > 0$, và
$$ \int_0^{1} \frac{dr}{\omega(r)} = \infty . $$ {#eq:exu-osgood-integral}
Ánh xạ $\mathbf{f} \colon U \to \mathbb{R}^n$ thỏa **điều kiện Osgood** với môđun $\omega$ nếu
$$ \lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le \omega(\lVert \mathbf{x} - \mathbf{y} \rVert) \qquad \text{với mọi } (t, \mathbf{x}), (t, \mathbf{y}) \in U . $$
:::

::: lean def:exu-osgood-condition
:::

Điều kiện Lipschitz là trường hợp $\omega(r) = Lr$, khi đó tích phân là $\int_0^1 dr/(Lr) = \infty$. Môđun $\omega(r) = r \log(1/r)$ với $0 < r \le e^{-1}$, kéo dài bởi hằng $e^{-1}$ khi $r > e^{-1}$, cũng thỏa @eq:exu-osgood-integral, vì $\int_\varepsilon^{1/e} dr/(r \log(1/r)) = \log \log(1/\varepsilon)$. Môđun $\omega(r) = 3r^{2/3}$ của ví dụ thì không: $\int_0^1 dr/(3r^{2/3}) = 1$. @fig:exu-osgood so sánh ba tích phân này.

::: figure fig:exu-osgood {fig=n4-exu-osgood width=0.75}
Tích phân $G(\varepsilon) = \int_\varepsilon^{1/e} dr/\omega(r)$ theo $\log_{10}(1/\varepsilon)$ với ba môđun. Với $\omega(r) = r$, nó tăng tuyến tính. Với $\omega(r) = r \log(1/r)$, nó tăng như $\log \log (1/\varepsilon)$, chậm nhưng không bị chặn: đường màu nhấn. Với $\omega(r) = 3r^{2/3}$, nó luôn nhỏ hơn $e^{-1/3} \approx 0.72$ (nét đứt). Hai môđun đầu cho tính duy nhất, còn môđun thứ ba thì không.
:::

::: theorem thm:exu-osgood (Định lý duy nhất Osgood)
Cho $\mathbf{f}$ liên tục trên $U$ và thỏa điều kiện Osgood với một môđun $\omega$. Cho $\mathbf{x}$ và $\mathbf{y}$ là các nghiệm của @eq:exu-system trên một khoảng $J$, với $\mathbf{x}(t_0) = \mathbf{y}(t_0)$ tại một $t_0 \in J$. Khi đó $\mathbf{x} = \mathbf{y}$ trên $J$.
:::

::: proof
Đặt $u(t) = \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert$. Ta chứng minh $u = 0$ với $t > t_0$; phép phản xạ $t \mapsto 2t_0 - t$ cho phía còn lại, vì trường phản xạ thỏa cùng điều kiện. Giả sử $u(t_1) > 0$ với một $t_1 > t_0$ nào đó trong $J$. Các phương trình tích phân cho, với $t_0 \le t \le t_1$,
$$ u(t) \le \int_{t_0}^t \omega(u(s)) \, ds . $$
Với $\varepsilon > 0$, đặt $U_\varepsilon(t) = \varepsilon + \int_{t_0}^t \omega(u(s)) \, ds$. Khi đó $U_\varepsilon$ thuộc lớp $C^1$ với $U_\varepsilon \ge \varepsilon > 0$, và $u < U_\varepsilon$. Vì $\omega$ tăng nên $U_\varepsilon' = \omega(u) \le \omega(U_\varepsilon)$.

Đặt $G(r) = \int_r^1 ds/\omega(s)$ với $r > 0$. Đây là một hàm $C^1$ giảm với $G' = -1/\omega$, và $G(r) \to \infty$ khi $r \to 0$ theo @eq:exu-osgood-integral. Theo quy tắc dây chuyền,
$$ \frac{d}{dt} G(U_\varepsilon(t)) = -\frac{U_\varepsilon'(t)}{\omega(U_\varepsilon(t))} \ge -1 , $$
nên $G(U_\varepsilon(t_1)) \ge G(\varepsilon) - (t_1 - t_0)$. Mà $U_\varepsilon(t_1) > u(t_1)$ và $G$ giảm, nên $G(u(t_1)) \ge G(U_\varepsilon(t_1)) \ge G(\varepsilon) - (t_1 - t_0)$. Cho $\varepsilon \to 0$: vế phải dần tới $\infty$, nhưng vế trái là một số cố định. Đây là một mâu thuẫn, nên $u = 0$.
:::

Chứng minh này là chứng minh của bất đẳng thức Grönwall với $\omega$ thay cho hàm tuyến tính $Lu$. Với trường hợp Lipschitz $\omega(r) = Lr$, hàm $G$ là $-\log(r)/L$, và bất đẳng thức $G(U_\varepsilon(t_1)) \ge G(\varepsilon) - (t_1 - t_0)$ nói rằng $U_\varepsilon(t_1) \le \varepsilon e^{L(t_1 - t_0)}$, đây là cận Grönwall với $C = \varepsilon$.

Hàm $f(y) = -y \log|y|$, với $f(0) = 0$, không thỏa điều kiện Lipschitz nào gần $0$, vì $f'(y) = -\log|y| - 1$ không bị chặn. Trên một dải $|y| < \delta$ với $\delta$ nhỏ, nó thỏa điều kiện Osgood với môđun $3r\log(1/r)$. Vậy định lý cho tính duy nhất với $y' = -y\log|y|$, và @exr:exu-log-lipschitz chứng minh cận này và tìm các nghiệm.

::: check chk:exu-peano
1. Tìm hai nghiệm của $y' = \sqrt{|y|}$ với $y(0) = 0$.
2. Hàm $\omega(r) = r^2$ có thỏa @eq:exu-osgood-integral không? Những hàm $\mathbf{f}$ nào thỏa điều kiện Osgood với môđun này?
3. Tại sao phương pháp Euler và các nghiệm thật của $y' = 3y^{2/3}$, $y(0) = 1$ không cho thấy vấn đề của @pit:exu-numerics-nonunique?
:::

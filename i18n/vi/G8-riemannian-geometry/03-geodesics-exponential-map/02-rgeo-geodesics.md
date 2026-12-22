---
title: "Đường trắc địa và dòng của chúng"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/02-rgeo-geodesics.md
source_hash: "17f00e1a"
translator: agent
reviewed_by: ""
---

Cho $M$ là một đa tạp Riemann với liên thông Levi-Civita $\nabla$ và đạo hàm $D_t$ dọc theo các đường cong.

::: definition def:rgeo-geodesic (Đường trắc địa)
Một đường cong trơn $\gamma \colon I \to M$ trên một khoảng $I$ là một **đường trắc địa Riemann** nếu $D_t \gamma' = 0$ trên $I$.
:::

Ta nói gọn là “đường trắc địa”. Theo @eq:lcc-along-chart, một đường cong với các tọa độ $x^k(t)$ là một đường trắc địa khi và chỉ khi
$$ \ddot{x}^k + \Gamma^k_{ij}(x) \, \dot{x}^i \dot{x}^j = 0 \qquad (k = 1, \dots, n) . $$ {#eq:rgeo-geodesic}
Với một mặt trong $\mathbb{R}^3$, đây là @def:geo-geodesic. Ba điều sau suy ra từ định nghĩa.

- *Tốc độ không đổi.* Liên thông này là liên thông mêtric, nên $\frac{d}{dt} \langle \gamma', \gamma' \rangle = 2 \langle D_t \gamma', \gamma' \rangle = 0$. Một đường trắc địa có tốc độ $0$ là một đường cong hằng.
- *Đổi thời gian.* Nếu $\gamma$ là một đường trắc địa thì $t \mapsto \gamma(at + b)$ cũng vậy, vì đạo hàm cấp hai của nó là $a^2 D_t \gamma' = 0$. Khi $\gamma$ không phải là đường cong hằng, không có phép đổi thời gian nào khác được phép: với $c = \gamma \circ \tau$ ta được $D_t c' = \tau'' \gamma'(\tau)$.
- *Phép đẳng cự.* Một phép đẳng cự địa phương giao hoán với $D_t$ (@sec:lcc-levi-civita). Vậy nó biến các đường trắc địa thành các đường trắc địa, và một đường cong là một đường trắc địa nếu ảnh của nó là đường trắc địa.

::: example ex:rgeo-half-plane (Một đường thẳng trong nửa mặt phẳng)
Trong nửa mặt phẳng với mêtric $(dx^2 + dy^2)/y^2$, lấy $\gamma(t) = (0, e^t)$. Theo @eq:lcc-half-plane-gamma, phương trình thứ nhất của @eq:rgeo-geodesic đúng vì $\dot{x} = 0$, và phương trình thứ hai là
$$ \ddot{y} - \frac{\dot{y}^2}{y} = e^t - \frac{e^{2t}}{e^t} = 0 . $$
Vậy $\gamma$ là một đường trắc địa. Tốc độ của nó là $\dot{y}/y = 1$. Do đó phần nằm giữa các độ cao $1$ và $2$ có độ dài $\log 2$, và đường thẳng này dài vô hạn theo cả hai chiều.
:::

## Sự tồn tại và dòng

Phương trình @eq:rgeo-geodesic có cấp hai. Ta viết nó thành một phương trình cấp một cho điểm và vận tốc cùng một lúc. Cặp này là một điểm của $TM$, nên các đường trắc địa trở thành các đường cong tích phân của một trường vectơ trên $TM$.

::: theorem thm:rgeo-geodesic-flow (Dòng trắc địa)
Cho $M$ là một đa tạp Riemann.

1. Với mỗi $v \in T_pM$ có đúng một đường trắc địa $\gamma_v \colon I_v \to M$ với $\gamma_v(0) = p$ và $\gamma_v'(0) = v$ trên một khoảng mở $I_v$ lớn nhất có thể. Mỗi đường trắc địa có cùng điều kiện đầu, trên một khoảng chứa $0$, là một thu hẹp của $\gamma_v$.
2. Tập $\{(t, v) : v \in TM, \, t \in I_v\}$ mở trong $\mathbb{R} \times TM$, và ánh xạ $(t, v) \mapsto \gamma_v'(t) \in TM$ trơn trên tập đó. Đó là dòng của một trường vectơ trơn trên $TM$.
3. Với $s, t \in \mathbb{R}$, ta có $\gamma_{sv}(t) = \gamma_v(st)$ mỗi khi một trong hai vế xác định.
4. Nếu $M$ compact, thì $I_v = \mathbb{R}$ với mọi $v$.
:::

::: proof
Một bản đồ $U$ của $M$ cho các tọa độ $(x, y)$ trên $TU$, ứng với vectơ $y^k \partial_k$ tại $x$. Trên $TU$, định nghĩa
$$ Z = y^k \frac{\partial}{\partial x^k} - \Gamma^k_{ij}(x) \, y^i y^j \frac{\partial}{\partial y^k} . $$ {#eq:rgeo-geodesic-field}
Một đường cong $(x(t), y(t))$ là một đường cong tích phân của $Z$ khi và chỉ khi $\dot{x} = y$ và $\dot{y}^k = -\Gamma^k_{ij} y^i y^j$. Vậy các đường cong tích phân của $Z$ chính là các đường cong $\gamma'$ với các đường trắc địa $\gamma$ trong $U$. Cách mô tả này không dùng bản đồ nào. Giả sử hai bản đồ cho các trường $Z$ và $\tilde{Z}$, và cho $\gamma$ là một đường trắc địa với $\gamma'(0) = v$. Tại $v$, cả hai trường đều là vận tốc của đường cong $\gamma'$ trong $TM$. Vậy các trường này trùng nhau, và $Z$ là một trường trơn trên toàn bộ $TM$.

Theo @thm:vff-fundamental-flows, trường $Z$ có một dòng trên một tập mở của $\mathbb{R} \times TM$, và dòng này trơn ở đó. Đường cong tích phân xuất phát từ $v$ xác định trên một khoảng mở lớn nhất $I_v$. Hình chiếu của nó xuống $M$ là $\gamma_v$. Điều này chứng minh 1 và 2.

Với phần 3, đường cong $t \mapsto \gamma_v(st)$ là một đường trắc địa có vận tốc $sv$ tại $0$, nên nó là một thu hẹp của $\gamma_{sv}$. Với $s \ne 0$, áp dụng điều này cho $sv$ và $1/s$ để được chiều ngược lại. Với $s = 0$, cả hai vế đều là $p$ với mọi $t$.

Với phần 4, đặt $r = |v|$. Nếu $r = 0$, đường trắc địa là hằng. Nếu $r > 0$, tập $\{w \in TM : |w| = r\}$ compact vì $M$ compact. Đường cong $\gamma_v'$ luôn nằm trong tập đó, vì tốc độ không đổi. Một đường cong tích phân luôn nằm trong một tập compact thì xác định với mọi thời gian (@prop:vff-escape).
:::

Dòng trong phần 2 là **dòng trắc địa** của $M$, và $Z$ là trường trắc địa. Vì các đường trắc địa có tốc độ không đổi, dòng này biến phân thớ tiếp xúc đơn vị $UM = \{v \in TM : |v| = 1\}$ thành chính nó. Nếu $M$ không compact, một đường trắc địa có thể dừng lại. Trong đĩa đơn vị mở với mêtric của $\mathbb{R}^2$, đường trắc địa từ $0$ với $|v| = 1$ là $tv$ với $I_v = (-1, 1)$. Chương 6 mô tả các đa tạp mà trên đó mỗi đường trắc địa xác định với mọi thời gian.

## Các không gian mô hình

::: proposition prop:rgeo-model-geodesics (Đường trắc địa của các không gian mô hình)
Cho $p \in M$ và $v \in T_pM$ với $|v| = 1$. Đường trắc địa $\gamma_v$ là
$$ p + tv \ \text{ trong } \mathbb{R}^n, \qquad \cos t \, p + \sin t \, v \ \text{ trong } S^n, \qquad \cosh t \, p + \sinh t \, v \ \text{ trong } \mathbb{H}^n , $$ {#eq:rgeo-models}
với mọi $t \in \mathbb{R}$. Ở đây $S^n \subset \mathbb{R}^{n+1}$ là mặt cầu đơn vị, và $\mathbb{H}^n \subset \mathbb{R}^{n,1}$ là mặt hyperboloid của @def:rmet-hyperbolic-space. Vậy các đường trắc địa của $S^n$ và $\mathbb{H}^n$ chạy trong các thiết diện cắt bởi các mặt phẳng qua $0$.
:::

::: proof
Trong $\mathbb{R}^n$, mọi $\Gamma^k_{ij}$ bằng $0$, và $\ddot{x} = 0$ có các nghiệm $p + tv$. Với hai không gian còn lại, ta dùng một phép phản xạ. Gọi $\langle \cdot, \cdot \rangle_*$ là tích trong của $\mathbb{R}^{n+1}$, hoặc dạng Lorentz của $\mathbb{R}^{n,1}$. Gọi $P$ là mặt phẳng sinh bởi $p$ và $v$. Dạng này không suy biến trên $P$, vì $\langle p, p \rangle_* = \pm 1$, $\langle v, v \rangle_* = 1$ và $\langle p, v \rangle_* = 0$. Vậy có một ánh xạ tuyến tính $A$ với $A = 1$ trên $P$ và $A = -1$ trên phần bù trực giao của $P$. Nó bảo toàn dạng này và cố định $p$. Vậy nó biến $S^n$, hoặc tầng $\mathbb{H}^n$, thành chính nó, và nó là một phép đẳng cự ở đó.

Đường cong $A \circ \gamma_v$ là một đường trắc địa với vận tốc đầu $Av = v$. Theo tính duy nhất, $A \gamma_v(t) = \gamma_v(t)$, nên $\gamma_v$ luôn nằm trong $P$. Viết $\gamma_v = a p + b v$. Trên $S^n$ ta có $a^2 + b^2 = 1$ và $a'^2 + b'^2 = 1$, với $a(0) = 1$, $b(0) = 0$ và $b'(0) = 1$. Vậy $a = \cos t$ và $b = \sin t$. Trên $\mathbb{H}^n$ ta có $a^2 - b^2 = 1$, $a > 0$ và $b'^2 - a'^2 = 1$. Đặt $b = \sinh \tau(t)$ và $a = \cosh \tau(t)$. Khi đó $\tau'^2 = 1$, nên $\tau = t$. Điều này chứng minh các công thức với $t \in I_v$. Các đường cong trong @eq:rgeo-models có cùng dạng khi bạn bắt đầu từ một điểm khác của chúng, nên chúng là các đường trắc địa với mọi $t$.
:::

Trong nửa mặt phẳng, các đường cong này là các đường thẳng đứng và các nửa đường tròn có tâm trên trục $y = 0$ (@thm:ccs-hyperbolic-geodesics).

::: example ex:rgeo-torus-line (Các đường thẳng trên xuyến phẳng)
Phép chiếu $\mathbb{R}^2 \to T = \mathbb{R}^2/\mathbb{Z}^2$ là một phép đẳng cự địa phương. Vậy các đường trắc địa của xuyến vuông là ảnh của các đường thẳng. Xét đường thẳng $t \mapsto (t, mt)$ có hệ số góc $m$. Nó trở về điểm đầu khi và chỉ khi có một $t > 0$ với $t \in \mathbb{Z}$ và $mt \in \mathbb{Z}$, tức là khi $m$ hữu tỉ. Với $m = a/b$ tối giản và $b > 0$, thời điểm đầu tiên như vậy là $t = b$, và độ dài là $\sqrt{a^2 + b^2}$. Một đường thẳng đứng cũng khép kín.

Nếu $m$ vô tỉ, đường này trù mật trong $T$. Nó gặp đường tròn $x = 0$ ở các độ cao $km$ modulo $1$ với $k \in \mathbb{Z}$, và các độ cao này đôi một khác nhau. Trong $N + 1$ độ cao như vậy, có hai độ cao cách nhau nhiều nhất là $1/N$. Vậy với một $j \ne 0$ nào đó, số $jm$ cách một số nguyên một khoảng $\delta$, với $0 < \delta \le 1/N$. Khi đó, mỗi điểm của đường tròn đều cách một bội của $jm$ không quá $1/N$. Vậy các độ cao trù mật, và khi bạn di chuyển đường tròn dọc theo đường thẳng, bạn được toàn bộ $T$. @fig:rgeo-torus-line cho thấy cả hai trường hợp.
:::

::: figure fig:rgeo-torus-line {fig=g8-rgeo-torus-line width=0.9}
Các đường trắc địa trên xuyến vuông, vẽ trong hình vuông $[0, 1]^2$ có các cạnh đối diện được dán với nhau. (a) Hệ số góc $\frac23$. Đường trắc địa khép kín sau ba lần đi ngang qua hình vuông, với độ dài $\sqrt{13} = 3.606$. (b) Hệ số góc $\frac{\sqrt5 - 1}{2} = 0.618\dots$, với $25$ lần đi ngang đầu tiên. Nó không bao giờ khép kín, và các phần dài hơn lấp hình vuông ngày càng dày đặc.
:::

::: pitfall pit:rgeo-parameter (Đường trắc địa là đường cong có thời gian)
“Nửa đường tròn là một đường trắc địa của nửa mặt phẳng” là cách nói gọn của “nửa đường tròn, với tốc độ không đổi, là một đường trắc địa”. Với một tham số loại khác, đường cong chạy qua cùng một tập, nhưng nó không thỏa mãn @eq:rgeo-geodesic. @exr:rgeo-reparametrize cho biết phương trình nào cho phép mọi tham số.
:::

::: check chk:rgeo-geodesics
1. Tìm tất cả các đường trắc địa của $\mathbb{R}$ với mêtric $e^{2x} dx^2$. Chúng xác định với những thời gian nào?
2. Cho $\gamma$ là một đường trắc địa với $\gamma(0) = \gamma(1)$. Nó có nhất thiết đóng không, tức là có $\gamma(t + 1) = \gamma(t)$ với mọi $t$ không?
3. Đường trắc địa $\gamma_{3v}$ xác định trên khoảng thời gian nào, nếu $\gamma_v$ xác định trên $(-1, 6)$?
:::

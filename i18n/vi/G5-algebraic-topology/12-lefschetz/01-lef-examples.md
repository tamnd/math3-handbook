---
title: "Đếm các điểm bất động"
source: content/G5-algebraic-topology/12-lefschetz/01-lef-examples.md
source_hash: "0f0ba898"
translator: agent
reviewed_by: ""
---

Một điểm $x$ là một điểm bất động của một ánh xạ $f \colon X \to X$ nếu $f(x) = x$. Định lý Brouwer (@cor:exc-brouwer) nói rằng mỗi ánh xạ của đĩa $D^n$ có một điểm như vậy. Mục này đếm các điểm bất động của một số ánh xạ của đường tròn, mặt cầu và mặt xuyến, và so sánh các số đếm với các vết trên đồng điều.

## Các lũy thừa của đường tròn

Cho $f_d \colon S^1 \to S^1$ là $f_d(z) = z^d$ với một số nguyên $d$. Một điểm bất động là một nghiệm của $z^d = z$, tức là $z = 0$ hoặc $z^{d-1} = 1$ với $z \neq 0$. Trên đường tròn chỉ trường hợp thứ hai xảy ra. Với $d \neq 1$, phương trình $z^{d-1} = 1$ có $|d - 1|$ căn của đơn vị có cấp chia hết $|d - 1|$. Vậy
$$ \# \{ z \in S^1 : z^d = z \} = |d - 1| \qquad (d \neq 1) . $$
Với $d = 1$, mọi điểm đều bất động.

@fig:lef-opening cho thấy trường hợp $d = 3$ theo các góc. Đồ thị của $t \mapsto 3 t$ modulo $1$ có ba nhánh với hệ số góc $3$, và đường chéo cắt nhánh thứ nhất và nhánh thứ hai. Tại mỗi giao điểm, đồ thị đi từ dưới đường chéo lên trên nó. Bây giờ hãy nhìn vào đồng điều. Ánh xạ $f_d$ tác động trên $H_0(S^1) \cong \mathbb{Z}$ bởi $1$ và trên $H_1(S^1) \cong \mathbb{Z}$ bởi $d$ (@def:cell-degree). Tổng đan dấu của hai số này là $1 - d$, và giá trị tuyệt đối của nó là số đếm. Với $d = 0$, ánh xạ là hằng, với một điểm bất động duy nhất là $1$, và $1 - 0 = 1$. Với $d = -1$, ánh xạ là $z \mapsto \bar{z}$, với các điểm bất động $\pm 1$, và $1 - (-1) = 2$.

## Các phép quay và phép phản xạ của mặt cầu

Cho $\rho \colon S^2 \to S^2$ là phép quay một góc $\theta$ quanh trục thứ ba, với $0 < \theta < 2 \pi$. Một điểm $x$ là bất động khi nó nằm trên trục, nên $\rho$ có hai điểm bất động $(0, 0, \pm 1)$, tức là hai cực (@fig:lef-rotation). Phép quay đồng luân với ánh xạ đồng nhất, qua các phép quay một góc $s \theta$ với $0 \le s \le 1$. Vậy nó tác động bởi $1$ trên $H_0$ và trên $H_2$, và tổng đan dấu là $1 + 1 = 2$.

::: figure fig:lef-rotation {fig=g5-lef-rotation width=0.8}
(a) Một phép quay $\rho$ của mặt cầu quanh trục thẳng đứng. Các vĩ tuyến quay thành chính chúng, và chỉ hai cực $N$ và $S$ đứng yên. (b) Ánh xạ xuyên tâm $a$ gửi mỗi điểm tới điểm đối diện và không có điểm bất động nào.
:::

Ánh xạ xuyên tâm $a(x) = -x$ hoàn toàn không có điểm bất động. Trên $H_2(S^2)$ nó tác động bởi $\deg a = -1$ (@prop:cell-antipodal), nên tổng đan dấu là $1 - 1 = 0$. Phép phản xạ $r(x_1, x_2, x_3) = (x_1, x_2, -x_3)$ giữ cố định đường xích đạo, cả một đường tròn, và nó cũng có bậc $-1$. Vậy tổng bằng $0$ không có nghĩa là không có điểm bất động. Một tổng khác $0$ sẽ buộc phải có một điểm bất động.

## Các phép tịnh tiến của mặt xuyến

Cho $T^2 = \mathbb{R}^2 / \mathbb{Z}^2$, và cho $\tau(x) = x + c$ với một vectơ $c \notin \mathbb{Z}^2$. Khi đó $\tau(x) = x$ sẽ có nghĩa là $c \in \mathbb{Z}^2$, nên $\tau$ không có điểm bất động. Nó đồng luân với ánh xạ đồng nhất qua các phép tịnh tiến theo $s c$, nên nó tác động như ánh xạ đồng nhất trên $H_0 \cong \mathbb{Z}$, $H_1 \cong \mathbb{Z}^2$ và $H_2 \cong \mathbb{Z}$. Tổng đan dấu của các vết là $1 - 2 + 1 = 0$, chính là đặc trưng Euler của mặt xuyến.

## Vết

Các ví dụ dùng vết $\operatorname{tr} A$ của một ma trận vuông, tức là tổng các phần tử trên đường chéo của nó (@def:trace). Các ma trận đồng dạng có cùng vết (@prop:similar-trace), nên vết của một ánh xạ tuyến tính $\varphi \colon V \to V$ của một không gian vectơ hữu hạn chiều được định nghĩa tốt. Ta dùng thêm ba quy tắc.

1. $\operatorname{tr}(A B) = \operatorname{tr}(B A)$ với một ma trận $m \times n$, ký hiệu $A$, và một ma trận $n \times m$, ký hiệu $B$ (@exr:trace-ab).
2. Nếu $W \subseteq V$ là một không gian con với $\varphi(W) \subseteq W$, và $\bar{\varphi}$ là ánh xạ cảm sinh trên $V / W$, thì $\operatorname{tr} \varphi = \operatorname{tr} \varphi|_W + \operatorname{tr} \bar{\varphi}$.
3. Vết của một ma trận nguyên là một số nguyên.

Quy tắc 2 suy ra từ một cơ sở của $W$ được mở rộng thành một cơ sở của $V$. Trong cơ sở đó, ma trận của $\varphi$ là tam giác trên theo khối, với các khối của $\varphi|_W$ và $\bar{\varphi}$ trên đường chéo.

::: check chk:lef-examples
1. Hãy tìm các điểm bất động của $z \mapsto z^{-2}$ trên $S^1$, và so sánh số lượng của chúng với $1 - d$.
2. Hãy tìm một ánh xạ $S^2 \to S^2$ đồng luân với ánh xạ đồng nhất và có đúng một điểm bất động.
3. Cho $\varphi$ là ánh xạ tuyến tính của $\mathbb{Q}^3$ gửi $e_1 \mapsto e_1 + e_2$, $e_2 \mapsto 2 e_2$, $e_3 \mapsto e_1 + e_3$. Hãy tính $\operatorname{tr} \varphi$ bằng quy tắc 2 với $W$ sinh bởi $e_1$ và $e_2$.
:::

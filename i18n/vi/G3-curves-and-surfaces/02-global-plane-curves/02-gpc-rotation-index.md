---
title: Chỉ số quay
source: content/G3-curves-and-surfaces/02-global-plane-curves/02-gpc-rotation-index.md
source_hash: "f5016346"
translator: agent
reviewed_by: ""
---

Hãy đi một vòng quanh một đường cong đóng và để ý hướng mà bạn đang nhìn. Khi trở lại điểm xuất phát, bạn nhìn về cùng hướng cũ, nên hướng đó đã quay một số nguyên vòng trọn. Số này là chỉ số quay. Mục này định nghĩa nó bằng một hàm góc, chứng minh rằng nó không phụ thuộc vào các lựa chọn đã thực hiện, và chứng tỏ rằng nó không đổi khi đường cong biến dạng qua các đường cong chính quy.

## Đường cong đóng và chỉ số của chúng

Một đường cong đóng chính quy $\boldsymbol{\gamma} : [a, b] \to \mathbb{R}^2$ thuộc lớp $C^k$ là một đường cong mà thác triển tuần hoàn của nó lên $\mathbb{R}$, với chu kỳ $b - a$, thuộc lớp $C^k$. Với $k = 1$ điều này có nghĩa là $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$ và $\boldsymbol{\gamma}'(a) = \boldsymbol{\gamma}'(b)$. Vectơ tiếp tuyến đơn vị $\mathbf{T} = \boldsymbol{\gamma}'/\lVert \boldsymbol{\gamma}' \rVert$ của nó liên tục trên $[a, b]$, nên nó có một hàm góc $\theta$ theo @thm:gpc-lifting. Vì $\mathbf{e}(\theta(b)) = \mathbf{T}(b) = \mathbf{T}(a) = \mathbf{e}(\theta(a))$ nên hiệu $\theta(b) - \theta(a)$ là một bội của $2\pi$.

::: definition def:gpc-rotation-index (Chỉ số quay)
**Chỉ số quay** của một đường cong phẳng đóng chính quy $\boldsymbol{\gamma}$ thuộc lớp $C^1$ trên $[a, b]$ là số nguyên
$$ n_{\boldsymbol{\gamma}} = \frac{\theta(b) - \theta(a)}{2\pi} , $$
trong đó $\theta$ là một hàm góc của $\boldsymbol{\gamma}$.
:::

::: lean def:gpc-rotation-index
:::

::: theorem thm:gpc-rotation-integer (Các tính chất của chỉ số quay)
Cho $\boldsymbol{\gamma}$ là một đường cong phẳng đóng chính quy thuộc lớp $C^1$ trên $[a, b]$.

1. Số nguyên $n_{\boldsymbol{\gamma}}$ không phụ thuộc vào cách chọn hàm góc.
2. Nó không đổi qua một phép tham số hóa lại $t = h(u)$ với $h' > 0$, và nó đổi dấu qua phép đảo chiều $u \mapsto \boldsymbol{\gamma}(a + b - u)$.
3. Nó không phụ thuộc vào điểm xuất phát: cùng đường cong đó đi từ $c$ đến $c + (b - a)$ có cùng chỉ số.
4. Nếu $\boldsymbol{\gamma}$ thuộc lớp $C^2$ với độ dài $L$ và $\boldsymbol{\beta}$ là tham số hóa theo độ dài cung của nó thì
$$ n_{\boldsymbol{\gamma}} = \frac{1}{2\pi} \int_0^L \kappa_s(s)\,ds . $$ {#eq:gpc-index-integral}
:::

::: proof
1. Hai hàm góc sai khác nhau một hằng số, và hằng số này triệt tiêu trong $\theta(b) - \theta(a)$.

2. Nếu $\tilde{\boldsymbol{\gamma}} = \boldsymbol{\gamma} \circ h$ với $h' > 0$ thì $\tilde{\boldsymbol{\gamma}}' = h'\,(\boldsymbol{\gamma}' \circ h)$ có vectơ tiếp tuyến đơn vị $\mathbf{T} \circ h$, nên $\theta \circ h$ là một hàm góc của $\tilde{\boldsymbol{\gamma}}$. Nó có cùng các giá trị tại hai đầu mút. Đường cong đảo chiều có vectơ tiếp tuyến đơn vị $-\mathbf{T}(a + b - u) = \mathbf{e}(\theta(a + b - u) + \pi)$, nên góc của nó thay đổi một lượng $\theta(a) - \theta(b)$.

3. Thác triển $\boldsymbol{\gamma}$ một cách tuần hoàn lên $\mathbb{R}$ và lấy một hàm góc $\theta$ trên $\mathbb{R}$, theo nhận xét sau @thm:gpc-lifting. Hàm $t \mapsto \theta(t + b - a) - \theta(t)$ liên tục và nhận giá trị trong $2\pi\mathbb{Z}$, nên nó là hằng. Giá trị của nó tại $t = c$ bằng $2\pi$ nhân chỉ số tính từ $c$, và giá trị của nó tại $t = a$ là $2\pi n_{\boldsymbol{\gamma}}$.

4. Theo phần 2 ta có thể dùng $\boldsymbol{\beta}$, và theo @prop:gpc-angle-derivative hàm góc của nó có $\theta' = \kappa_s$. Lấy tích phân từ $0$ đến $L$.
:::

Tích phân @eq:gpc-index-integral là tổng lượng quay có dấu của tiếp tuyến. Một số sách lấy nó làm định nghĩa của chỉ số quay. Cách đó chỉ dùng được cho các đường cong thuộc lớp $C^2$, trong khi định nghĩa bằng hàm góc chỉ cần lớp $C^1$.

## Chỉ số như một số vòng quấn

Cuốn N2 đo số lần một đường cong đóng quấn quanh một điểm bằng số vòng quấn của @def:winding-number. Chỉ số quay cũng là một số vòng quấn, của đường cong vận tốc $\boldsymbol{\gamma}'$, đường cong này không bao giờ đi qua $\mathbf{0}$ vì $\boldsymbol{\gamma}$ chính quy.

::: proposition prop:gpc-winding-tangent (Chỉ số quay như một số vòng quấn)
Với một đường cong phẳng đóng chính quy $\boldsymbol{\gamma}$ thuộc lớp $C^2$, $n_{\boldsymbol{\gamma}} = w(\boldsymbol{\gamma}', \mathbf{0})$.
:::

::: proof
Đường cong $\boldsymbol{\gamma}' = (x', y')$ đóng và thuộc lớp $C^1$. Theo @eq:li-winding,
$$ w(\boldsymbol{\gamma}', \mathbf{0}) = \frac{1}{2\pi} \int_a^b \frac{x'y'' - y'x''}{x'^2 + y'^2}\,dt = \frac{1}{2\pi} \int_a^b \kappa_s\, \lVert \boldsymbol{\gamma}' \rVert\,dt , $$
theo @eq:gpc-signed-formula. Với $ds = \lVert \boldsymbol{\gamma}' \rVert\,dt$, tích phân cuối là $\int_0^L \kappa_s\,ds$, và @eq:gpc-index-integral hoàn tất chứng minh.
:::

Chứng minh của @thm:winding-integer trong cuốn N2 dựng một hàm góc của $\boldsymbol{\gamma}(t) - \mathbf{p}$ bằng tích phân. Phương pháp đó cần một đường cong thuộc lớp $C^1$ để lấy tích phân dọc theo, đó là lý do mệnh đề đòi hỏi $\boldsymbol{\gamma}$ thuộc lớp $C^2$. Định lý nâng chỉ cần tính liên tục.

::: example ex:gpc-index-examples (Đường tròn, đường hình số tám và đường limaçon)
Đường tròn $(\cos kt, \sin kt)$, $0 \le t \le 2\pi$, chạy quanh $k$ lần. Hàm góc của nó là $kt + \pi/2$, nên chỉ số của nó là $k$, với mọi số nguyên $k \ne 0$.

Đường hình số tám $\boldsymbol{\gamma}(t) = (\sin t, \sin t\cos t)$, $0 \le t \le 2\pi$, có $\boldsymbol{\gamma}'(t) = (\cos t, \cos 2t) \ne \mathbf{0}$. Cho $R(x, y) = (-x, y)$ là phép đối xứng qua trục $y$. Khi đó $\boldsymbol{\gamma}(t + \pi) = R\boldsymbol{\gamma}(t)$, nên vòng thứ hai là ảnh gương của vòng thứ nhất. Nếu $\theta$ là một hàm góc trên $[0, \pi]$ thì đẳng thức $R\,\mathbf{e}(\alpha) = \mathbf{e}(\pi - \alpha)$ cho thấy $\pi - \theta(t - \pi)$ là một hàm góc trên $[\pi, 2\pi]$. Hai mảnh trùng nhau tại $t = \pi$ sai khác một bội của $2\pi$, và ta cộng bội đó vào mảnh thứ hai. Khi đó nửa sau quay một lượng $-(\theta(\pi) - \theta(0))$, nửa đầu quay một lượng $\theta(\pi) - \theta(0)$, và chỉ số bằng $0$.

Đường limaçon $\boldsymbol{\gamma}(t) = (\tfrac12 + \cos t)(\cos t, \sin t)$ của @fig:li-winding-number dễ xử lý nhất bằng ký hiệu phức, với $\boldsymbol{\gamma} = \tfrac12 e^{it} + \tfrac12(e^{2it} + 1)$. Khi đó
$$ \boldsymbol{\gamma}'(t) = i e^{2it}\big(1 + \tfrac12 e^{-it}\big) . $$
Góc của một tích là tổng các góc. Thừa số thứ nhất có hàm góc $2t + \pi/2$. Thừa số thứ hai nằm trong đĩa bán kính $\tfrac12$ quanh $1$, nên acgumen chính của nó liên tục và có cùng giá trị tại $t = 0$ và $t = 2\pi$. Vậy chỉ số bằng $2$. @exr:gpc-epicycle-proof dùng cùng phương pháp này cho cả một họ đường cong. @fig:gpc-rotation cho thấy đường hình số tám, một đường cong đơn, đường limaçon và một đường cong thứ tư cùng các chỉ số của chúng.
:::

::: figure fig:gpc-rotation {fig=g3-gpc-rotation width=1.0}
Bốn đường cong đóng với các chỉ số quay $0$, $1$, $2$ và $-1$: đường hình số tám, một đường cong đơn không lồi, đường limaçon $r = \frac12 + \cos t$, và đường cong $e^{-it} + 0.4\,e^{2it}$, chạy theo chiều kim đồng hồ. Các mũi tên chỉ chiều của tham số.
:::

## Đồng luân chính quy

Chỉ số quay giữ nguyên khi đường cong biến dạng, miễn là nó vẫn đóng và chính quy trong suốt quá trình biến dạng.

Một [đồng luân chính quy]{.idx} giữa hai đường cong đóng chính quy $\boldsymbol{\gamma}_0$ và $\boldsymbol{\gamma}_1$ trên $[a, b]$ là một họ $\boldsymbol{\gamma}_u$, $0 \le u \le 1$, gồm các đường cong đóng chính quy thuộc lớp $C^1$ trên $[a, b]$. Các ánh xạ $(u, t) \mapsto \boldsymbol{\gamma}_u(t)$ và $(u, t) \mapsto \boldsymbol{\gamma}_u'(t)$ phải liên tục trên $[0, 1] \times [a, b]$. Chẳng hạn, $\boldsymbol{\gamma}_u(t) = (\cos t, (1 + u)\sin t)$ biến dạng đường tròn thành một đường elip.

::: proposition prop:gpc-homotopy-invariant (Chỉ số qua một đồng luân chính quy)
Hai đường cong đóng chính quy được nối với nhau bởi một đồng luân chính quy có cùng chỉ số quay.
:::

::: proof
Ánh xạ $\boldsymbol{\varphi}(u, t) = \boldsymbol{\gamma}_u'(t)/\lVert \boldsymbol{\gamma}_u'(t) \rVert$ liên tục trên hình chữ nhật $K = [0, 1] \times [a, b]$, là một tập compact và lồi. Theo @thm:gpc-lifting nó có một hàm góc $\Theta$ trên $K$. Với mỗi $u$, $t \mapsto \Theta(u, t)$ là một hàm góc của $\boldsymbol{\gamma}_u$. Vậy $u \mapsto (\Theta(u, b) - \Theta(u, a))/2\pi$ liên tục và nhận giá trị nguyên trên $[0, 1]$, và nó là hằng theo định lý giá trị trung gian.
:::

Vậy đường hình số tám, có chỉ số $0$, không thể biến dạng qua các đường cong chính quy thành một đường tròn, có chỉ số $1$. Trong một phép biến dạng từ đường này sang đường kia, phải có một đường cong có một điểm với $\boldsymbol{\gamma}_u' = \mathbf{0}$, chẳng hạn một điểm lùi. Điều ngược lại cũng đúng. Ta phát biểu nó mà không chứng minh.

::: theorem thm:gpc-whitney-graustein (Whitney-Graustein)
Hai đường cong phẳng đóng chính quy thuộc lớp $C^1$ trên $[a, b]$ được nối với nhau bởi một đồng luân chính quy khi và chỉ khi chúng có cùng chỉ số quay [@whitney1937].
:::

Bài báo của Whitney cũng tính chỉ số của một đường cong mà các điểm tự cắt của nó đều là điểm cắt đơn, từ các điểm cắt với một dấu tại mỗi điểm (@exr:gpc-whitney-paper).

::: check chk:gpc-rotation-index
1. Tìm chỉ số quay của đường elip $(3\cos t, -\sin t)$, $0 \le t \le 2\pi$.
2. Một đường cong đóng thuộc lớp $C^2$ có độ dài $10$ và $\kappa_s \le 0.5$ ở mọi nơi. Chứng tỏ rằng chỉ số quay của nó không lớn hơn $0$.
3. Vì sao họ đường tròn $\boldsymbol{\gamma}_u(t) = (u\cos t, u\sin t)$, $0 \le u \le 1$, không phải là một đồng luân chính quy?
:::

---
title: "Đạo hàm của một trường vectơ"
source: content/G8-riemannian-geometry/02-levi-civita-connection/01-lcc-opening.md
source_hash: "de4b37a5"
translator: agent
reviewed_by: ""
---

Một trường vectơ trên $\mathbb{R}^n$ được lấy đạo hàm theo từng thành phần. Trên một đa tạp, có hai điều không ổn. Điều thứ nhất thấy được trên một mặt trong $\mathbb{R}^3$, còn điều thứ hai xuất hiện trong mọi bản đồ.

## Đạo hàm rời khỏi mặt phẳng tiếp xúc

Gọi $c(t) = (\sin\varphi \cos t, \sin\varphi \sin t, \cos\varphi)$ là vĩ tuyến trên mặt cầu đơn vị ở góc $\varphi$ tính từ cực bắc. Trường đơn vị $X(t) = (-\sin t, \cos t, 0)$ hướng về phía đông dọc theo vĩ tuyến. Đạo hàm của nó trong $\mathbb{R}^3$ là $X'(t) = (-\cos t, -\sin t, 0)$, hướng thẳng vào trục. Một vectơ tiếp xúc tại $c(t)$ thì trực giao với $c(t)$, nhưng $\langle X', c \rangle = -\sin\varphi$. Phần của $X'$ dọc theo $c$ là $-\sin\varphi \, c$, nên phần tiếp xúc là
$$ X' + \sin\varphi \, c = \cos\varphi \, (-\cos\varphi \cos t, \, -\cos\varphi \sin t, \, \sin\varphi) . $$ {#eq:lcc-opening}
Vectơ trong ngoặc là vectơ đơn vị hướng về phía bắc. Vậy phần tiếp xúc có độ dài $|\cos\varphi|$. Tại $\varphi = 60^\circ$, độ dài này là $0.5$, như trong @fig:lcc-opening. Trên xích đạo nó bằng $0$. Với các mặt trong $\mathbb{R}^3$, G3 đã lấy phần tiếp xúc này làm đạo hàm (@def:geo-covariant-derivative).

## Đạo hàm của các thành phần không tạo thành một vectơ

Khi không có không gian bên ngoài, bạn có thể thử lấy đạo hàm của các thành phần trong một bản đồ. Lấy trường hằng $\partial_x$ trên mặt phẳng. Trong bản đồ $(x, y)$, các thành phần của nó là $1$ và $0$, và các đạo hàm của chúng triệt tiêu. Trong tọa độ cực, $\partial_x = \cos\theta \, \partial_r - \frac{\sin\theta}{r} \, \partial_\theta$, và các thành phần không phải là hằng. Một bản đồ nói rằng trường không thay đổi, còn bản đồ kia nói rằng nó có thay đổi.

Phép tính tổng quát cho thấy lý do. Gọi $x$ và $y$ là hai bản đồ, và gọi $X = X^i \partial_i$ là biểu thức của trường trong bản đồ $x$. Ở đây $\partial_i$ là cách viết gọn của $\partial/\partial x^i$. Một chỉ số lặp lại, một lần ở trên và một lần ở dưới, được lấy tổng, và quy ước này áp dụng cho phần còn lại của cuốn sách. Trong bản đồ $y$, các thành phần là $\tilde{X}^a = \frac{\partial y^a}{\partial x^i} X^i$. Các đạo hàm của chúng là
$$ \frac{\partial \tilde{X}^a}{\partial x^j} = \frac{\partial y^a}{\partial x^i} \, \frac{\partial X^i}{\partial x^j} + \frac{\partial^2 y^a}{\partial x^j \, \partial x^i} \, X^i . $$ {#eq:lcc-second-derivatives}
Số hạng thứ nhất là quy tắc cho một vectơ. Số hạng thứ hai có mặt ngay khi hai bản đồ không liên hệ với nhau bởi một ánh xạ afin. Muốn có một đạo hàm không phụ thuộc vào bản đồ, ta cần thêm một số hạng hiệu chỉnh.

## Một đạo hàm phải tuân theo những quy tắc nào?

G4 có một đạo hàm của các trường vectơ mà không cần mêtric, đó là đạo hàm Lie $\mathcal{L}_X Y = [X, Y]$. Nó không trả lời câu hỏi của ta. Với một hàm $f$, ta có $[fX, Y] = f[X, Y] - (Yf) X$. Vậy giá trị của $[X, Y]$ tại $p$ phụ thuộc vào các đạo hàm của $X$, chứ không chỉ vào vectơ $X_p$.

Vì thế, với đạo hàm $\nabla_X Y$ của $Y$ dọc theo $X$, ta đòi hỏi hai quy tắc:

1. tại $p$, nó chỉ phụ thuộc vào $X$ qua vectơ $X_p$, và tuyến tính theo vectơ đó;
2. nó tuyến tính theo $Y$ trên $\mathbb{R}$, và $\nabla_X(fY) = (Xf) Y + f \, \nabla_X Y$.

Phần tiếp xúc của đạo hàm trong $\mathbb{R}^3$ có cả hai tính chất. Nhiều toán tử khác cũng vậy, chẳng hạn đạo hàm thông thường trên $\mathbb{R}^2$ cộng với $\langle a, X \rangle Y$, trong đó $a$ là một vectơ hằng. Vậy các quy tắc này không chọn ra một đạo hàm duy nhất. Các mục tiếp theo nghiên cứu tất cả chúng cùng một lúc, và trong Mục 2.7 mêtric sẽ chọn ra một đạo hàm.

::: check chk:lcc-opening
1. Với những vĩ tuyến $\varphi = \text{const}$ nào trên mặt cầu đơn vị thì phần tiếp xúc của $X'$ trong @eq:lcc-opening có độ dài $1/\sqrt{2}$?
2. Tính $\partial_y$ trên mặt phẳng trong tọa độ cực, và kiểm tra rằng các thành phần của nó không phải là hằng.
3. Cho $X = \partial_x$ và $Y = \partial_y$ trên $\mathbb{R}^2$. Tìm một hàm $f$ với $f = 1$ tại gốc và $[fX, Y] \ne f[X, Y]$ ở đó.
:::

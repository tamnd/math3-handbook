---
title: Mặt tròn xoay
source: content/G3-curves-and-surfaces/06-gauss-curvature/03-gcv-revolution.md
source_hash: "1f1609ca"
translator: agent
reviewed_by: ""
---

Một mặt tròn xoay có các độ cong không đổi dọc theo mỗi vĩ tuyến, nên chúng là hàm của một biến. Với một đường cong sinh được tham số hóa theo độ dài cung, độ cong Gauss có một công thức ngắn, và tích phân của nó trên mặt có thể tính được dưới dạng tường minh.

## Độ cong Gauss của một mặt tròn xoay

::: proposition prop:gcv-revolution (Các độ cong của một mặt tròn xoay)
Cho $(\varphi(v), \psi(v))$ là một đường cong sinh với $\varphi > 0$ và $\varphi'^2 + \psi'^2 = 1$, và cho $\mathbf{x}(u, v) = (\varphi(v)\cos u, \ \varphi(v)\sin u, \ \psi(v))$ với pháp tuyến bản đồ. Khi đó
$$ K = -\frac{\varphi''}{\varphi} , \qquad H = \frac{1}{2}\Big( \varphi''\psi' - \varphi'\psi'' - \frac{\psi'}{\varphi} \Big) . $$ {#eq:gcv-revolution}
:::

::: proof
Theo @ex:gmap-revolution, $E = \varphi^2$, $F = 0$, $G = 1$, $e = -\varphi\psi'$, $f = 0$ và $g = \varphi''\psi' - \varphi'\psi''$. Theo @eq:gcv-formulas,
$$ K = \frac{eg}{EG} = -\frac{\varphi''\psi'^2 - \varphi'\psi'\psi''}{\varphi} . $$
Đạo hàm của $\varphi'^2 + \psi'^2 = 1$ cho $\varphi'\varphi'' + \psi'\psi'' = 0$, nên $-\varphi'\psi'\psi'' = \varphi'^2\varphi''$. Khi đó tử số là $\varphi''(\psi'^2 + \varphi'^2) = \varphi''$. Công thức cho $H$ là $(eG + gE)/(2EG)$.
:::

Độ cong Gauss chỉ phụ thuộc vào $\varphi$, và $\varphi$ là hàm duy nhất trong dạng cơ bản thứ nhất $E = \varphi^2$, $F = 0$, $G = 1$. Chương 7 cho thấy đây không phải là ngẫu nhiên. Ở nơi đường cong sinh uốn về phía trục, $\varphi'' < 0$ và $K > 0$; ở nơi nó uốn ra xa trục, $K < 0$.

::: example ex:gcv-revolution-examples (Mặt cầu, mặt trụ và mặt nón)
1. Mặt cầu bán kính $r$ có đường cong sinh $\varphi(v) = r\cos(v/r)$, $\psi(v) = r\sin(v/r)$, với tốc độ đơn vị. Khi đó $\varphi'' = -\varphi/r^2$ và $K = 1/r^2$.
2. Mặt trụ có $\varphi = r$, và mặt nón với nửa góc ở đỉnh $\alpha$ có $\varphi(v) = v\sin\alpha$, $\psi(v) = v\cos\alpha$. Trong cả hai trường hợp $\varphi'' = 0$, nên $K = 0$.
:::

@fig:gcv-revolution-profiles cho thấy một đường cong sinh có một chỗ thắt và một chỗ phình, cùng với mặt mà nó quét ra.

::: figure fig:gcv-revolution-profiles {fig=g3-gcv-revolution-profiles width=0.8}
Bên trái: đường cong sinh $\varphi(s) = 1.2 + 0.5\sin s$, $-\pi \le s \le \pi$, theo độ dài cung, và trục. Bên phải: mặt tròn xoay, với $K = 0.5\sin s/(1.2 + 0.5\sin s)$. Trên chỗ phình ($0 < s < \pi$) đường cong sinh uốn về phía trục và $K > 0$; trên chỗ thắt ($-\pi < s < 0$) nó uốn ra xa và $K < 0$.
:::

## Độ cong toàn phần

::: definition def:gcv-total-curvature (Độ cong toàn phần)
Cho $R = \mathbf{x}(Q)$ là một miền trong một bản đồ, như trong @def:ffm-area. **Độ cong toàn phần** của nó là
$$ \iint_R K \, dA = \iint_Q K\,\sqrt{EG - F^2} \, du \, dv . $$
Với một miền không nằm trong một bản đồ, và với một mặt compact, ta cắt nó dọc theo các đường cong thành những mảnh nằm trong một bản đồ, rồi cộng các tích phân của các mảnh.
:::

::: lean def:gcv-total-curvature
:::

Hàm dưới dấu tích phân là $K$ nhân với phần tử diện tích của @eq:ffm-area, nên độ cong toàn phần không phụ thuộc vào bản đồ hay vào cách cắt, như đối với diện tích. Với mặt của @prop:gcv-revolution trên $a \le v \le b$, phần tử diện tích là $\varphi\,du\,dv$, và
$$ \iint K \, dA = \int_0^{2\pi} \!\! \int_a^b -\frac{\varphi''}{\varphi}\,\varphi \, dv \, du = -2\pi \big( \varphi'(b) - \varphi'(a) \big) . $$ {#eq:gcv-revolution-total}
Với mặt cầu đơn vị, $\varphi(v) = \cos v$ trên $[-\pi/2, \pi/2]$, và độ cong toàn phần là $-2\pi(-1 - 1) = 4\pi$. Độ cong toàn phần chỉ phụ thuộc vào độ dốc của đường cong sinh tại hai đầu của nó.

::: proposition prop:gcv-torus-total (Độ cong toàn phần của mặt xuyến)
Trên mặt xuyến của @eq:gmap-torus, nửa ngoài $\cos v > 0$ có độ cong toàn phần $4\pi$, nửa trong $\cos v < 0$ có $-4\pi$, và cả mặt xuyến có $0$.
:::

::: proof
Theo @eq:gmap-torus, $\sqrt{EG - F^2} = R(A + R\cos v)$, và cùng với @eq:gcv-torus, $K\sqrt{EG - F^2} = \cos v$. Bản đồ phủ mặt xuyến trừ hai đường tròn, có diện tích $0$. Nửa ngoài cho $\int_0^{2\pi}\!\int_{-\pi/2}^{\pi/2} \cos v \, dv\,du = 2\pi \cdot 2 = 4\pi$, và nửa trong cho $2\pi\int_{\pi/2}^{3\pi/2} \cos v\,dv = -4\pi$.
:::

@fig:gcv-torus cho thấy hai nửa và mật độ $\cos v$. Độ cong toàn phần của mặt xuyến không phụ thuộc vào $A$ hay $R$, và độ cong toàn phần của mặt cầu không phụ thuộc vào bán kính. Chương 10 chứng minh rằng độ cong toàn phần của mỗi mặt compact bằng $2\pi$ nhân với một số nguyên chỉ phụ thuộc vào tôpô của nó: $2$ với mặt cầu và $0$ với mặt xuyến.

::: figure fig:gcv-torus {fig=g3-gcv-torus width=1.0}
Bên trái: mặt xuyến với $A = 2$ và $R = 0.8$, với nửa ngoài ($K > 0$) và nửa trong ($K < 0$) tô hai màu. Bên phải: $K$ như một hàm của $v$ (nét liền), và mật độ $\cos v$ của $K\,dA$ (tô bóng). Các diện tích tô bóng phía trên và phía dưới trục bằng nhau, nên độ cong toàn phần bằng $0$.
:::

::: check chk:gcv-revolution
1. Dùng @eq:gcv-revolution-total để tìm độ cong toàn phần của chỏm mặt cầu đơn vị phía trên vĩ độ $v_0$, và so sánh nó với diện tích của chỏm trong @ex:ffm-cap.
2. Trên mặt của @fig:gcv-revolution-profiles, $K$ lớn nhất ở đâu, và giá trị của nó tại đó là bao nhiêu?
:::

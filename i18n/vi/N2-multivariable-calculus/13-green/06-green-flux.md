---
title: Lưu số và thông lượng
source: content/N2-multivariable-calculus/13-green/06-green-flux.md
source_hash: "b1819959"
translator: agent
reviewed_by: ""
---

Hãy xem một trường vectơ $\mathbf{F}$ trong mặt phẳng như vận tốc của một lớp chất lỏng mỏng. Một đường cong đóng trong chất lỏng cho hai số. Số thứ nhất đo lượng chất lỏng chảy dọc theo đường cong, và số thứ hai đo lượng chất lỏng đi qua đường cong. Định lý Green cho một tích phân kép với mỗi số đó.

## Lưu số

Cho $\boldsymbol{\gamma}$ là một đường cong đóng chính quy với vectơ tiếp tuyến đơn vị $\mathbf{T}$, và cho $ds$ là phần tử độ dài cung. Khi đó $d\mathbf{r} = \mathbf{T} \, ds$, nên
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot \mathbf{T} \, ds . $$
Hàm dưới dấu tích phân là thành phần của trường dọc theo đường cong. Tích phân là [lưu số]{.idx} của $\mathbf{F}$ quanh $\boldsymbol{\gamma}$. Theo cách nói này, định lý Green nói rằng lưu số quanh $\partial D$ bằng tích phân của rot vô hướng trên $D$:
$$ \int_{\partial D} \mathbf{F} \cdot \mathbf{T} \, ds = \iint_D \operatorname{curl} \mathbf{F} \, dA . $$ {#eq:green-circulation}

Áp dụng điều này cho một hình vuông nhỏ $R_h$ cạnh $h$ có tâm $\mathbf{p}$. Rot vô hướng liên tục, nên trên $R_h$ nó chỉ khác $\operatorname{curl} \mathbf{F}(\mathbf{p})$ một lượng nhỏ khi $h$ nhỏ. Do đó
$$ \operatorname{curl} \mathbf{F}(\mathbf{p}) = \lim_{h \to 0} \frac{1}{h^2} \int_{\partial R_h} \mathbf{F} \cdot \mathbf{T} \, ds . $$ {#eq:green-curl-limit}
Rot vô hướng tại một điểm là lưu số trên một đơn vị diện tích quanh điểm đó. Một bánh guồng nhỏ đặt vào chất lỏng tại $\mathbf{p}$ quay ngược chiều kim đồng hồ khi $\operatorname{curl} \mathbf{F}(\mathbf{p}) > 0$ và quay theo chiều kim đồng hồ khi nó âm. @fig:green-circulation-cells cho thấy các lưu số của các hình vuông nhỏ cộng lại thành lưu số quanh biên như thế nào.

Một trường có thể làm bánh guồng quay mà không chảy theo vòng tròn. Dòng trượt $\mathbf{F} = (y, 0)$ đẩy chất lỏng sang phải ở phía trên trục $x$ và sang trái ở phía dưới nó. Các đường dòng của nó là các đường thẳng, nhưng $\operatorname{curl} \mathbf{F} = 0 - 1 = -1$. Một bánh guồng cảm nhận dòng chảy ở phía trên nhanh hơn ở phía dưới, nên nó quay theo chiều kim đồng hồ. Ngược lại, trường góc của @eq:green-angle-field chảy theo vòng tròn, nhưng rot vô hướng của nó bằng 0 ở ngoài gốc tọa độ.

## Thông lượng

Để đo lượng chất lỏng đi qua một đường cong, ta cần vectơ pháp tuyến của đường cong. Với một đường cong chạy ngược chiều kim đồng hồ quanh một miền, vectơ pháp tuyến đơn vị hướng ra ngoài miền là $\mathbf{T}$ quay một phần tư vòng theo chiều kim đồng hồ:
$$ \mathbf{n} = (T_2, -T_1) . $$
Thật vậy, theo @def:positively-oriented-boundary, $\mathbf{T}$ quay ngược chiều kim đồng hồ hướng vào trong miền, nên $\mathbf{n}$ là vectơ ngược hướng với vectơ đó.

::: definition def:flux-plane (Thông lượng qua một đường cong)
Cho $\boldsymbol{\gamma}$ là một đường cong đóng chính quy với vectơ tiếp tuyến đơn vị $\mathbf{T}$ và vectơ pháp tuyến $\mathbf{n} = (T_2, -T_1)$, và cho $\mathbf{F} = (P, Q)$ liên tục trên vết của nó. **Thông lượng** của $\mathbf{F}$ qua $\boldsymbol{\gamma}$ là
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot \mathbf{n} \, ds = \int_{\boldsymbol{\gamma}} P \, dy - Q \, dx . $$
:::

Hai dạng này trùng nhau: $\mathbf{T} \, ds = (dx, dy)$, nên $\mathbf{n} \, ds = (dy, -dx)$, và $\mathbf{F} \cdot \mathbf{n} \, ds = P \, dy - Q \, dx$. Nếu $\mathbf{F}$ là vận tốc của chất lỏng, $\mathbf{F} \cdot \mathbf{n} \, ds$ là diện tích chất lỏng đi qua một phần tử độ dài $ds$ của đường cong trong một đơn vị thời gian, được tính là dương khi nó chảy ra.

::: definition def:divergence-plane (Độ phân kỳ trong mặt phẳng)
Cho $\mathbf{F} = (P, Q)$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở $U \subseteq \mathbb{R}^2$. **Độ phân kỳ** của $\mathbf{F}$ là hàm
$$ \operatorname{div} \mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} \quad \text{trên } U . $$
:::

::: proposition prop:green-flux-form (Định lý Green dạng thông lượng)
Cho $D$ và $\mathbf{F} = (P, Q)$ như trong @thm:green-general, và cho $\mathbf{n}$ là vectơ pháp tuyến đơn vị của $\partial D$ hướng ra ngoài $D$. Khi đó
$$ \int_{\partial D} \mathbf{F} \cdot \mathbf{n} \, ds = \iint_D \operatorname{div} \mathbf{F} \, dA . $$ {#eq:green-flux}
:::

::: proof
Áp dụng định lý Green cho trường $\mathbf{G} = (-Q, P)$, là $\mathbf{F}$ quay một phần tư vòng ngược chiều kim đồng hồ. Rot vô hướng của nó là $\partial P / \partial x - \partial (-Q) / \partial y = \operatorname{div} \mathbf{F}$, và tích phân đường của nó là $\int_{\partial D} -Q \, dx + P \, dy$, chính là thông lượng của $\mathbf{F}$ qua $\partial D$.
:::

::: lean prop:green-flux-form
:::

Trong @fig:green-flux-boundary, trường $\mathbf{F}(x, y) = (x, y)/2$ đi qua biên của một hình tròn. Độ phân kỳ của nó là $1/2 + 1/2 = 1$, nên thông lượng bằng diện tích của hình tròn.

::: figure fig:green-flux-boundary {fig=n2-flux-boundary width=0.7}
Trường $\mathbf{F}(x, y) = (x, y)/2$ và hình tròn bán kính 1.5. Tại tám điểm của đường tròn biên, trường được vẽ bằng màu. Ở đó nó bằng $0.75 \, \mathbf{n}$, trong đó $\mathbf{n}$ là vectơ pháp tuyến đơn vị hướng ra ngoài. Trường chảy ra khỏi hình tròn ở mọi nơi, và độ phân kỳ của nó bằng 1 tại mỗi điểm, nên thông lượng bằng diện tích $2.25\pi$ của hình tròn.
:::

Lập luận giống như với rot cho ý nghĩa của độ phân kỳ. Nó là thông lượng ra khỏi một hình vuông nhỏ trên một đơn vị diện tích:
$$ \operatorname{div} \mathbf{F}(\mathbf{p}) = \lim_{h \to 0} \frac{1}{h^2} \int_{\partial R_h} \mathbf{F} \cdot \mathbf{n} \, ds . $$
Nơi $\operatorname{div} \mathbf{F} > 0$, chất lỏng tỏa ra từ một nguồn, và nơi $\operatorname{div} \mathbf{F} < 0$, nó dồn vào một giếng. Một chất lỏng không bị nén và không có nguồn có $\operatorname{div} \mathbf{F} = 0$, và khi đó thông lượng qua mỗi đường cong đóng bao quanh một miền trong $U$ bằng 0.

::: example ex:green-radial-rotation (Một trường xuyên tâm và một trường quay)
Với trường xuyên tâm $\mathbf{F} = (x, y)$, ta có $\operatorname{div} \mathbf{F} = 2$ và $\operatorname{curl} \mathbf{F} = 0$. Trên đường tròn bán kính $r$, trường bằng $r\mathbf{n}$, nên thông lượng là $r \cdot 2\pi r = 2\pi r^2$, gấp đôi diện tích. Lưu số bằng 0, vì $\mathbf{F} \cdot \mathbf{T} = 0$.

Với trường quay $\mathbf{G} = (-y, x)$, vai trò đổi ngược: $\operatorname{div} \mathbf{G} = 0$ và $\operatorname{curl} \mathbf{G} = 2$. Trên đường tròn, trường bằng $r\mathbf{T}$, nên thông lượng bằng 0 và lưu số bằng $2\pi r^2$.
:::

Trong Chương 15, cả hai dạng của định lý Green trở thành các định lý trong không gian. Dạng lưu số trở thành định lý Stokes, cho một mặt và đường cong biên của nó, và dạng thông lượng trở thành định lý Gauss, cho một khối và mặt biên của nó.

::: check chk:green-flux
1. Tính $\operatorname{div} \mathbf{F}$ và $\operatorname{curl} \mathbf{F}$ với $\mathbf{F} = (x^2 - y, \ xy)$.
2. Tính thông lượng của $\mathbf{F} = (x^3, y^3)$ qua biên của hình vuông $[0, 1]^2$ bằng @prop:green-flux-form.
:::

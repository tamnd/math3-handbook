---
title: "Liên kết: dải tới hạn"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/10-eums-link-zeta.md
source_hash: "a617e15e"
translator: agent
reviewed_by: ""
---

Mục này so sánh các công thức của chương với các phương pháp mà T3 dùng cho hàm zeta trong dải tới hạn.

## Hàm zeta trong dải tới hạn {#sec:eums-link-strip link=T3}

Các không điểm của $\zeta$ với $0 < \operatorname{Re} s < 1$ quyết định mức độ đều đặn trong sự phân bố của các số nguyên tố. T3 có cùng công thức Euler-Maclaurin ấy trong @thm:anzf-zeta-em, và @thm:eums-zeta phù hợp với công thức đó. Cận @eq:anzf-em-bound ở T3 là cận của @prop:eums-zeta-error. T3 dùng cận này trong @alg:anzf-sign-changes để tìm các không điểm trên đường thẳng $\operatorname{Re} s = \frac12$. Thuật toán ấy tính một hàm thực có cùng giá trị tuyệt đối với $\zeta(\frac12 + it)$, và mỗi lần hàm này đổi dấu chứng minh rằng có một không điểm. Cận sai số là một phần của chứng minh đó, vì ta chỉ chắc chắn về dấu khi giá trị tính được lớn hơn cận.

Các không điểm đầu tiên ở $t = 14.134725$, $21.022040$ và $25.010858$. Trong @fig:eums-zeta, đó là các điểm mà đường cong chạm vào trục. @exr:eums-zeta-zero tính $\zeta$ ở gần không điểm đầu tiên.

Khối lượng tính toán là bao nhiêu? Theo @eq:eums-zeta-quotient, số $N$ phải lớn hơn khoảng $|t|/(2\pi)$, nếu không thì các số hạng hiệu chỉnh không giảm. Vậy một giá trị của $\zeta(\frac12 + it)$ tốn khoảng $C |t|$ phép cộng với một hằng số $C$. Cách tính này tốt với $t = 100$ nhưng không tốt với $t = 10^{12}$. T3 có một công thức tốt hơn cho $t$ lớn. Trong công thức Riemann-Siegel @eq:anzf-riemann-siegel, tổng chính chỉ có khoảng $\sqrt{t/(2\pi)}$ số hạng. Với $t = 1000$, hai số này là 159 và 12.

| Độ cao $t$ | $t/(2\pi)$ | $\sqrt{t/(2\pi)}$ |
| --- | --- | --- |
| $10^2$ | $16$ | $4$ |
| $10^4$ | $1592$ | $40$ |
| $10^{6}$ | $1.6 \cdot 10^{5}$ | $399$ |
| $10^{12}$ | $1.6 \cdot 10^{11}$ | $4 \cdot 10^{5}$ |

T3 cũng cần công thức Stirling. Hàm thực nói ở trên chứa acgumen của $\Gamma(\frac14 + \frac{it}{2})$, và số các không điểm đến độ cao $T$ được suy ra từ độ biến thiên của acgumen này. T3 chứng minh dạng mà cuốn đó cần trong @thm:anzf-stirling, với sai số $O(1/|z|)$ trong một hình quạt, và @cor:anzf-gamma-size chính là @cor:eums-vertical. Trong chương này, @thm:eums-stirling thêm một cận tường minh cho mỗi số lượng số hạng.

::: check chk:eums-link-zeta
1. Tổng chính của công thức Riemann-Siegel có bao nhiêu số hạng ở gần $t = 5000$, và công thức Euler-Maclaurin cần $N$ ít nhất bằng bao nhiêu?
2. Vì sao cận của @prop:eums-zeta-error quan trọng đối với một chứng minh rằng có một không điểm, chứ không chỉ đối với số chữ số đúng?
:::

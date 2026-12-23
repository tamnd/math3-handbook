---
title: Dạng Lorentz
source: content/G2-classical-geometry/10-hyperboloid/01-hyb-lorentz.md
source_hash: "124d49de"
translator: agent
reviewed_by: ""
---

Tích vô hướng của $\mathbb{R}^3$ dương trên mỗi vectơ khác không. Trong mục này ta đổi dấu số hạng cuối của nó. Dạng mới cũng nhận giá trị âm, và bất đẳng thức Cauchy-Schwarz bị đảo chiều.

::: definition def:hyb-lorentz-form (Dạng Lorentz)
**Dạng Lorentz** trên $\mathbb{R}^3$ là
$$\langle x, y \rangle = x_1 y_1 + x_2 y_2 - x_3 y_3 = x^{\mathsf{T}} J y, \qquad J = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{pmatrix}.$$
:::

::: lean def:hyb-lorentz-form
:::

Trong các Chương 10 đến 12, dấu ngoặc $\langle x, y \rangle$ chỉ dạng Lorentz, còn $x \cdot y$ là tích vô hướng. Dạng này đối xứng và song tuyến tính (@def:form-bilinear). Ma trận $J$ của nó khả nghịch, nên nó không suy biến (@def:form-nondegenerate), và ký số của nó là $(2, 1)$ (@def:form-signature). Theo luật quán tính Sylvester (@thm:form-sylvester), mỗi dạng có ký số $(2, 1)$ trên $\mathbb{R}^3$ có ma trận $J$ trong một cơ sở thích hợp. Vậy một dạng này bao quát mọi trường hợp. Lưu ý rằng $J^2 = I$ và $\langle J a, x \rangle = a \cdot x$.

## Ba loại vectơ

::: definition def:hyb-timelike (Vectơ kiểu thời gian, kiểu không gian và kiểu ánh sáng)
Cho $x \ne 0$ là một vectơ của $\mathbb{R}^3$. Nó là một **vectơ kiểu thời gian** khi $\langle x, x \rangle < 0$, một **vectơ kiểu không gian** khi $\langle x, x \rangle > 0$, và một **vectơ kiểu ánh sáng** khi $\langle x, x \rangle = 0$.
:::

::: lean def:hyb-timelike
:::

::: definition def:hyb-light-cone (Nón ánh sáng)
**Nón ánh sáng** là tập các vectơ $x$ với $\langle x, x \rangle = 0$, tức là $x_1^2 + x_2^2 = x_3^2$.
:::

::: lean def:hyb-light-cone
:::

Viết $x' = (x_1, x_2)$. Một vectơ có kiểu thời gian khi $|x'| < |x_3|$, tức là nằm bên trong nón kép của @fig:hyb-light-cone, và có kiểu không gian khi $|x'| > |x_3|$, tức là nằm bên ngoài nón. Các tên gọi này đến từ vật lý. Năm 1908, Hermann Minkowski hợp nhất không gian và thời gian thành một không gian với một dạng như vậy, trong đó $x_3$ là thời gian [@minkowski1909]. Ánh sáng từ $0$ lan ra dọc theo nón, còn một vật chậm hơn chuyển động bên trong nón.

::: figure fig:hyb-light-cone {fig=g2-hyb-light-cone width=0.62}
Mặt phẳng $x_2 = 0$. Nón ánh sáng gặp nó theo hai đường thẳng nét đứt, và miền tô bóng chứa các vectơ kiểu thời gian với $x_3 > 0$. Nhánh trên qua $e_3 = (0, 0, 1)$ là một phần của tầng $\mathbf{H}^2$ của @sec:hyb-model.
:::

Phần bù trực giao của $x$ là $x^{\perp} = \{ y : \langle x, y \rangle = 0 \}$. Với $x \ne 0$, nó là một mặt phẳng qua $0$. Khác với tích vô hướng, $x$ nằm trong $x^{\perp}$ khi $x$ có kiểu ánh sáng.

::: lemma lem:hyb-complement (Phần bù của một vectơ kiểu thời gian)
Cho $x$ có kiểu thời gian. Khi đó $\langle y, y \rangle > 0$ với mỗi $y$ khác không trong $x^{\perp}$, và mỗi vectơ $v$ viết được thành $a x + z$ với đúng một số $a$ và một $z$ trong $x^{\perp}$.
:::

::: proof
Cho $y \ne 0$ nằm trong $x^{\perp}$, sao cho $x' \cdot y' = x_3 y_3$. Nếu $y_3 = 0$, thì $\langle y, y \rangle = |y'|^2 > 0$. Nếu không, bất đẳng thức Cauchy-Schwarz trong $\mathbb{R}^2$ cho
$$|x_3| \, |y_3| = |x' \cdot y'| \le |x'| \, |y'| < |x_3| \, |y'|.$$
Vậy $|y_3| < |y'|$ và $\langle y, y \rangle > 0$. Với khẳng định thứ hai, $a = \langle v, x \rangle / \langle x, x \rangle$ và $z = v - a x$ là cách chọn duy nhất.
:::

::: lean lem:hyb-complement
:::

Vậy trên mặt phẳng $x^{\perp}$, dạng Lorentz là một tích trong, với độ dài và góc. Đây là lý do góc có nghĩa trong mặt phẳng hyperbolic.

## Bất đẳng thức đảo chiều

::: theorem thm:hyb-reverse-cauchy-schwarz (Bất đẳng thức Cauchy-Schwarz đảo chiều) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $x$ có kiểu thời gian và $y$ là một vectơ bất kỳ.

1. $\langle x, y \rangle^2 \ge \langle x, x \rangle \langle y, y \rangle$, với dấu bằng khi và chỉ khi $y$ là một bội của $x$.
2. Nếu $y$ cũng có kiểu thời gian, thì $\langle x, y \rangle < 0$ khi $x_3$ và $y_3$ cùng dấu, và $\langle x, y \rangle > 0$ khi chúng trái dấu.
:::

::: proof
Với phần 1, viết $y = a x + z$ với $z$ trong $x^{\perp}$, theo @lem:hyb-complement. Khi đó
$$\langle x, y \rangle^2 - \langle x, x \rangle \langle y, y \rangle = a^2 \langle x, x \rangle^2 - \langle x, x \rangle (a^2 \langle x, x \rangle + \langle z, z \rangle) = -\langle x, x \rangle \langle z, z \rangle,$$
và đại lượng này dương trừ khi $z = 0$. Với phần 2, $|x' \cdot y'| \le |x'| \, |y'| < |x_3 y_3|$, nên $\langle x, y \rangle = x' \cdot y' - x_3 y_3$ có dấu của $-x_3 y_3$.
:::

Với các vectơ kiểu không gian $(1, 0, 0)$ và $(0, 1, 0)$, phần 1 sai, vì $0 < 1$.

::: check chk:hyb-lorentz
1. Xếp các vectơ $(1, 1, 2)$, $(3, 4, 5)$ và $(2, 0, 1)$ vào các loại kiểu thời gian, kiểu không gian và kiểu ánh sáng.
2. Kiểm tra phần 1 của @thm:hyb-reverse-cauchy-schwarz với $x = (0, 0, 1)$ và $y = (1, 1, 2)$.
3. Tìm một vectơ khác không trong $e_3^{\perp}$. Nó thuộc loại nào, và vì sao @lem:hyb-complement dự đoán điều này?
:::

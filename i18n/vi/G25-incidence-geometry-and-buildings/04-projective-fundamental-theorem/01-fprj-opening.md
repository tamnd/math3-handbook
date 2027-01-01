---
title: "Một ánh xạ mà không ma trận nào cho"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/01-fprj-opening.md
source_hash: "e46e988e"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{F}_4$ có các phần tử $0$, $1$, $\omega$ và $\omega^2$, với $\omega^2 = \omega + 1$. Đặc số của trường này là $2$, nên $(a + b)^2 = a^2 + b^2$ với mọi $a$ và $b$. Ánh xạ $a \mapsto a^2$ là [[frobenius-automorphism|tự đẳng cấu Frobenius]] của $\mathbb{F}_4$. Ánh xạ này cố định $0$ và $1$, và đổi chỗ $\omega$ và $\omega^2$, vì $\omega^4 = \omega$.

::: example ex:fprj-squares (Ánh xạ bình phương)
Cho $\varphi$ là ánh xạ của $\mathbf{P}^2(\mathbb{F}_4)$ với
$$ \varphi [x : y : z] = [x^2 : y^2 : z^2] . $$
*Đây là một song ánh được xác định tốt.* Nếu ta nhân $(x, y, z)$ với $\lambda \ne 0$, thì các bình phương được nhân với $\lambda^2 \ne 0$. Mỗi $a \in \mathbb{F}_4$ thỏa $a^4 = a$, nên $\varphi \circ \varphi$ là ánh xạ đồng nhất.

*Ánh xạ này biến các đường thẳng lên các đường thẳng.* Theo @thm:dsrg-plane, mỗi đường thẳng là tập các điểm với $ax + by + cz = 0$ cho một hàng $(a, b, c) \ne 0$. Nếu $ax + by + cz = 0$, thì $0 = (ax + by + cz)^2 = a^2x^2 + b^2y^2 + c^2z^2$. Vậy $\varphi$ biến đường thẳng của $(a, b, c)$ vào đường thẳng của $(a^2, b^2, c^2)$. Cả hai đường thẳng đều có năm điểm, và $\varphi$ là đơn ánh. Vậy ảnh là toàn bộ đường thẳng.

*Các điểm bất động.* Viết mỗi điểm sao cho tọa độ đầu tiên khác $0$ của điểm đó là $1$. Ánh xạ $\varphi$ giữ nguyên dạng này. Vậy $[x : y : z]$ là điểm bất động khi và chỉ khi $x^2 = x$, $y^2 = y$ và $z^2 = z$, tức là khi và chỉ khi mọi tọa độ là $0$ hoặc $1$. Đây là bảy điểm của $\mathbf{P}^2(\mathbb{F}_2)$, và các điểm này tạo thành một mặt phẳng con Fano (@def:plax-subplane). @fig:fprj-squares cho thấy các điểm này.

*Không ma trận nào cho ánh xạ này.* Cho $A$ là một ma trận khả nghịch với $\varphi[v] = [Av]$ với mọi $v$. Ánh xạ cố định $[e_1]$, $[e_2]$ và $[e_3]$, nên $Ae_i = e_i \lambda_i$. Ánh xạ cố định $[e_1 + e_2 + e_3]$, nên $\lambda_1 = \lambda_2 = \lambda_3$. Vậy $A = \lambda I$, và $A$ cố định mỗi điểm. Nhưng $\varphi[1 : \omega : 0] = [1 : \omega^2 : 0]$, và đây là một điểm khác.
:::

Vậy ánh xạ bình phương là một phép cộng tuyến không phải là một phép biến đổi xạ ảnh. Ở đây, một phép cộng tuyến của một không gian là một song ánh trên các điểm của không gian đó biến mỗi đường thẳng lên một đường thẳng, như trong @def:pmap-collineation cho các mặt phẳng.

::: example ex:fprj-plane-four (Các phép cộng tuyến của mặt phẳng cấp bốn)
Bằng cách tìm kiếm trên các ảnh của các điểm, chương trình trong `examples/G25/collineations` tìm thấy $120960$ phép cộng tuyến của $\mathbf{P}^2(\mathbb{F}_4)$. Chương trình cũng duyệt qua các ma trận khả nghịch cỡ $3 \times 3$ trên $\mathbb{F}_4$. Có
$$ (4^3 - 1)(4^3 - 4)(4^3 - 4^2) = 63 \cdot 60 \cdot 48 = 181440 $$
ma trận như vậy. Ba ma trận $\lambda A$ với $\lambda \ne 0$ cho cùng một ánh xạ, nên các ma trận này cho $181440 / 3 = 60480$ phép biến đổi xạ ảnh. Mỗi phép trong $120960$ phép cộng tuyến có dạng $[v] \mapsto [Av]$ hoặc $[v] \mapsto [A \sigma(v)]$, trong đó $\sigma(v)$ là cột gồm các bình phương của các tọa độ của $v$.
:::

Vậy số phép cộng tuyến gấp đôi số phép biến đổi xạ ảnh. Trường $\mathbb{F}_4$ có hai tự đẳng cấu, và chương này chỉ ra rằng điều này giải thích thừa số $2$.

::: check chk:fprj-opening
1. Tìm ảnh của đường thẳng $x + \omega y + z = 0$ qua ánh xạ bình phương.
2. $[x : y : z] \mapsto [x^2 : y^2 : z^2]$ có phải là một song ánh của $\mathbf{P}^2(\mathbb{F}_3)$ không?
3. Hãy nêu ba điểm bất động của ánh xạ bình phương trên đường thẳng $z = 0$.
:::

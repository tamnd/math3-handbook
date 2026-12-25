---
title: Không gian con cyclic và ma trận đồng hành
source: content/A2-advanced-linear-algebra/07-rational-form/02-rcf-cyclic.md
source_hash: "d8487d50"
translator: agent
reviewed_by: ""
---

Các môđun đơn giản nhất là những môđun do một vectơ sinh ra. Chương 4 đã tìm không gian con bất biến nhỏ nhất chứa một vectơ $v$ (@prop:inv-smallest-invariant), và Chương 5 đã tìm đa thức $m_{T,v}$ cho biết khi nào dãy Krylov $v, Tv, T^2 v, \dots$ dừng.

::: definition def:rcf-cyclic-subspace (Không gian con cyclic)
**Không gian con cyclic** của $v$ dưới $T$ là
$$ Z(v) = \{ p(T)v : p \in F[x] \} = \operatorname{span}(v, Tv, T^2 v, \dots). $$
Toán tử $T$ là cyclic nếu $Z(v) = V$ với một $v$ nào đó, và một $v$ như vậy là một [vectơ cyclic]{.idx} của $T$.
:::

::: lean def:rcf-cyclic-subspace
:::

Theo phần 5 của @prop:rcf-dictionary, $Z(v)$ là môđun con của $V_T$ do $v$ sinh ra. Trong @ex:rcf-module-diagonal, $v = (1, 1)$ là một vectơ cyclic của $\operatorname{diag}(2, 3)$. Ma trận đơn vị $I$ trên $F^2$ không cyclic: $Z(v)$ là đường thẳng của $v$ với mọi $v$.

::: definition def:rcf-companion (Ma trận đồng hành)
Cho $p = x^d + a_{d-1} x^{d-1} + \dots + a_1 x + a_0$ là đa thức chuẩn hóa bậc $d \geq 1$. **Ma trận đồng hành** của $p$ là ma trận cỡ $d \times d$
$$ C(p) = \begin{bmatrix} 0 & 0 & \cdots & 0 & -a_0 \\ 1 & 0 & \cdots & 0 & -a_1 \\ 0 & 1 & \cdots & 0 & -a_2 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & 1 & -a_{d-1} \end{bmatrix}. $$
:::

::: lean def:rcf-companion
:::

Nó có các số một ngay dưới đường chéo, các hệ số đổi dấu của $p$ ở cột cuối, và các số không ở những chỗ khác. Với $d = 1$, $C(x - a) = [a]$. @fig:rcf-companion-shape vẽ hình dạng này. Một số sách đặt các hệ số ở hàng cuối, hoặc dùng ma trận chuyển vị. Các kết quả của chương này đúng với mỗi quy ước đó.

::: figure fig:rcf-companion-shape {fig=a2-rcf-companion-shape width=0.75}
Ma trận đồng hành của $p = x^4 + a_3 x^3 + a_2 x^2 + a_1 x + a_0$. Các số một dưới đường chéo chuyển $e_1 \to e_2 \to e_3 \to e_4$. Cột cuối gửi $e_4$ tới $-a_0 e_1 - a_1 e_2 - a_2 e_3 - a_3 e_4$.
:::

::: theorem thm:rcf-cyclic-companion (Không gian con cyclic và ma trận đồng hành) {lean="none: Mathlib không có ma trận đồng hành của một đa thức"}
Cho $v \neq 0$, và cho $d = \deg m_{T,v}$.

1. Các vectơ $v, Tv, \dots, T^{d-1} v$ là một cơ sở của $Z(v)$, nên $\dim Z(v) = d$.
2. Trong cơ sở này, ma trận của thu hẹp của $T$ lên $Z(v)$ là $C(m_{T,v})$.
3. Với mọi đa thức chuẩn hóa $p$ bậc $d \geq 1$, đa thức đặc trưng và đa thức tối tiểu của $C(p)$ đều là $p$.
:::

::: proof
1. Đây là @prop:inv-smallest-invariant: $d$ là chỉ số đầu tiên mà $T^d v$ nằm trong bao tuyến tính của các vectơ trước đó, và $m_{T,v}$ có bậc $d$ theo định nghĩa của nó.
2. Viết $m_{T,v} = x^d + a_{d-1} x^{d-1} + \dots + a_0$ và $b_i = T^{i-1} v$. Khi đó $T b_i = b_{i+1}$ với $i < d$, điều này cho các số một dưới đường chéo. Với vectơ cuối, $m_{T,v}(T) v = 0$ cho
$$ T b_d = T^d v = -a_0 b_1 - a_1 b_2 - \dots - a_{d-1} b_d , $$
đây là cột cuối của $C(m_{T,v})$.
3. Cho $C = C(p)$. Trong $xI - C$, cộng $x^{i-1}$ lần hàng $i$ vào hàng $1$, với $i = 2, \dots, d$. Ở cột $j < d$, hàng $j$ cho $x^{j-1} \cdot x$ và hàng $j + 1$ cho $x^j \cdot (-1)$, nên phần tử mới là $0$. Ở cột $d$ phần tử mới là $a_0 + a_1 x + \dots + a_{d-1} x^{d-1} + x^d = p(x)$. Khai triển định thức theo hàng thứ nhất mới. Định thức con của phần tử $(1, d)$ có $-1$ trên đường chéo và các số không bên dưới, nên
$$ \det(xI - C) = (-1)^{1+d} \, p(x) \, (-1)^{d-1} = p(x). $$
Các phép biến đổi hàng này không đổi định thức (A1, @thm:det-elimination). Vậy $\chi_C = p$. Tiếp theo, $C e_i = e_{i+1}$ với $i < d$, nên $e_1, Ce_1, \dots, C^{d-1} e_1$ độc lập. Khi đó $m_{C, e_1}$ có bậc $d$, và nó chia hết $m_C$, đa thức này chia hết $\chi_C = p$ (@thm:minp-cayley-hamilton). Cả ba đều chuẩn hóa bậc $d$, nên $m_C = p$.
:::

Vậy $T$ cyclic khi và chỉ khi $V$ có một cơ sở mà trong đó ma trận của $T$ là một ma trận đồng hành. Khi đó $m_T = \chi_T$, theo phần 3. Chiều ngược lại cũng đúng: nếu $m_T = \chi_T$ thì $T$ cyclic (@cor:rcf-cyclic-test, ở Mục 7.5).

::: example ex:rcf-cyclic-three (Một vectơ cyclic trong R^3)
Cho $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$, ma trận của @fig:minp-krylov ở Chương 5. Ở đó, $v = (1, 1, 0)$ cho $m_{A,v} = (x - 2)^2$, nên $Z(v)$ là một mặt phẳng. Bây giờ lấy $v = (1, 1, 1)$:
$$ v = (1, 1, 1), \quad Av = (3, 2, 3), \quad A^2 v = (8, 4, 9), \quad A^3 v = (20, 8, 27). $$
Ba vectơ đầu độc lập: định thức của chúng là $-1$. Vậy $Z(v) = \mathbb{R}^3$, và $v$ là một vectơ cyclic. Vectơ thứ tư là $A^3 v = 7A^2 v - 16 Av + 12 v$. Vậy $m_{A,v} = x^3 - 7x^2 + 16x - 12 = (x - 2)^2 (x - 3)$. Với cơ sở $v, Av, A^2 v$ làm các cột của $S$,
$$ S^{-1} A S = C\big((x - 2)^2 (x - 3)\big) = \begin{bmatrix} 0 & 0 & 12 \\ 1 & 0 & -16 \\ 0 & 1 & 7 \end{bmatrix}. $$
@fig:rcf-cyclic-krylov vẽ cả hai dãy.
:::

::: figure fig:rcf-cyclic-krylov {fig=a2-rcf-cyclic-krylov width=1.0}
Hai dãy Krylov cho $A$ của @ex:rcf-cyclic-three. (a) Dãy của $(1, 1, 0)$ nằm trong mặt phẳng $z = 0$, nên $Z(v)$ là mặt phẳng đó. (b) Dãy của $(1, 1, 1)$ rời khỏi mọi mặt phẳng qua $0$ sau ba bước, nên $Z(v) = \mathbb{R}^3$.
:::

Một ma trận đồng hành rẻ để lưu trữ: $d$ số thay vì $d^2$. Nó không phải là một ma trận tốt cho tính toán số. Các trị riêng của nó là các nghiệm của $p$, và chúng có thể dịch chuyển xa khi các hệ số thay đổi một chút. Trong số học chính xác, trên $\mathbb{Q}$ hay một trường hữu hạn, nó không gặp vấn đề đó.

::: check chk:rcf-cyclic
1. Viết $C(x^3 - 2x + 5)$, và kiểm tra rằng $\chi = x^3 - 2x + 5$ bằng phép biến đổi hàng của chứng minh.
2. $e_1$ có phải là một vectơ cyclic của $A = \operatorname{diag}(1, 1, 2)$ không? Có vectơ nào cyclic với $A$ không?
:::

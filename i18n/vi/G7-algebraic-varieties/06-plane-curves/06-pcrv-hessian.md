---
title: "Điểm uốn và đường cong Hesse"
source: content/G7-algebraic-varieties/06-plane-curves/06-pcrv-hessian.md
source_hash: "55533963"
translator: agent
reviewed_by: ""
---


## Các tiếp tuyến khớp quá tốt

Tại một điểm trơn tiếp tuyến gặp đường cong với cấp ít nhất $2$ (@prop:pcrv-lines). Trên đường bậc ba $y = x^3 - 3x$ tiếp tuyến tại $(a, b)$ có hệ số góc $3a^2 - 3$, và dọc theo nó ta được
$$ (a + t)^3 - 3(a + t) - b - (3a^2 - 3)t = 3at^2 + t^3 . $$
Với $a \ne 0$ cấp là $2$, nếu $\operatorname{char} k \ne 3$. Với $a = 0$ nó là $3$.

Một *điểm uốn* của một đường cong $F$ là một điểm trơn $p$ của $F$ mà tiếp tuyến $L$ gặp $F$ tại $p$ với cấp ít nhất $3$, hoặc là một thành phần của $F$. Nếu $F$ không có nhân tử bội thì điều này nghĩa là $\operatorname{ord}_p(L) \ge 3$.

Các đạo hàm cấp hai của $F$ lập thành một ma trận đối xứng. Với $x_1, x_2, x_3$ thay cho $x, y, z$ ta viết
$$ H(F) = \left( \frac{\partial^2 F}{\partial x_i\,\partial x_j} \right)_{1 \le i, j \le 3} , \qquad h_F = \det H(F) . $$

::: definition def:pcrv-hessian (Đường cong Hesse)
Cho $F$ là một đường cong bậc $d \ge 2$. Đa thức $h_F$ là $0$ hoặc là một dạng bậc $3(d - 2)$. Nếu nó khác hằng, nó xác định **đường cong Hesse** của $F$.
:::

::: lean def:pcrv-hessian
:::

Dưới một phép đổi tọa độ $A$ quy tắc dây chuyền cho $H(F \circ A) = A^{\mathsf{T}}\,(H(F) \circ A)\,A$. Vậy
$$ h_{F \circ A} = (\det A)^2 \; h_F \circ A , $$ {#eq:pcrv-hessian-change}
và đường cong Hesse di chuyển cùng với $F$.

::: theorem thm:pcrv-hessian (Điểm uốn và Hesse) {lean="none: Mathlib has the Euler identity, but not the flexes of a plane curve as points where the tangent meets with order at least 3, so their relation to the Hessian has no statement there"}
Cho $F$ là một đường cong bậc $d \ge 2$, và cho $2(d - 1) \ne 0$ trong $k$. Điều này đúng nếu $\operatorname{char} k = 0$ hoặc $\operatorname{char} k > d$.

1. Một điểm trơn $p$ của $F$ là một điểm uốn khi và chỉ khi $h_F(p) = 0$.
2. Tại mọi điểm kỳ dị của $F$ Hesse $h_F$ bằng $0$.
:::

::: proof
Cho $p = [a]$, đặt $H$ là ma trận $H(F)$ tại $a$, và $\nabla F$ là hàng các đạo hàm cấp một tại $a$. Các đạo hàm này là các dạng bậc $d - 1$, vậy đồng nhất thức Euler cho chúng nói rằng
$$ a^{\mathsf{T}} H = (d - 1)\,\nabla F . $$ {#eq:pcrv-euler-second}
Nếu $p$ kỳ dị thì $\nabla F = 0$. Vậy $a^{\mathsf{T}}H = 0$ với $a \ne 0$, và $\det H = 0$. Đây là phần 2.

Cho $p$ trơn. Tiếp tuyến gồm các điểm $[v]$ với $\nabla F \cdot v = 0$. Nó chứa $a$, vì $\nabla F \cdot a = dF(a) = 0$. Chọn $v_0$ sao cho $a, v_0$ là một cơ sở của mặt phẳng này trong $k^3$, và một vectơ $w$ nằm ngoài nó. Khi đó $\beta = (d - 1)\,\nabla F \cdot w \ne 0$. Theo @eq:pcrv-euler-second ta có $a^{\mathsf{T}}Ha = 0$, $a^{\mathsf{T}}Hv_0 = 0$ và $a^{\mathsf{T}}Hw = \beta$. Đặt $B$ là ma trận có các cột $a, v_0, w$. Với $\gamma = v_0^{\mathsf{T}}Hv_0$ ta được
$$ B^{\mathsf{T}}HB = \begin{pmatrix} 0 & 0 & \beta \\ 0 & \gamma & * \\ \beta & * & * \end{pmatrix} , \qquad (\det B)^2 \det H = -\beta^2\gamma . $$
Vậy $h_F(p) = 0$ khi và chỉ khi $\gamma = 0$.

Trên tiếp tuyến, công thức Taylor đến bậc $2$ là
$$ F(a + tv_0) = F(a) + t\,\nabla F \cdot v_0 + \tfrac{1}{2}t^2\,v_0^{\mathsf{T}}Hv_0 + \cdots = \tfrac{1}{2}\gamma t^2 + (\text{các số hạng bậc ít nhất } 3) . $$
Do đó $\gamma = 0$ nghĩa là $F$ triệt tiêu trên tiếp tuyến tại $p$ với cấp ít nhất $3$, hoặc triệt tiêu đồng nhất.
:::

::: corollary cor:pcrv-flex (Sự tồn tại của điểm uốn) {lean="none: Mathlib has no flexes of plane curves and no Bezout's theorem, which the existence of a flex needs"}
Cho $F$ là một đường cong trơn bậc $d \ge 3$, và cho $2(d - 1) \ne 0$ trong $k$. Khi đó $F$ có một điểm uốn.
:::

::: proof
Nếu $h_F = 0$ thì mọi điểm là điểm uốn. Nếu không thì $h_F$ là một dạng bậc $3(d - 2) \ge 3$. Hai dạng có bậc dương theo ba biến có một không điểm chung trong $\mathbb{P}^2$ (@cor:vdim-many-equations). Một không điểm chung của $F$ và $h_F$ là một điểm trơn của $F$, vậy nó là một điểm uốn.
:::

::: example ex:pcrv-fermat (Chín điểm uốn)
Cho $\operatorname{char} k \ne 2, 3$ và $F = x^3 + y^3 + z^3$. Các đạo hàm $3x^2, 3y^2, 3z^2$ không có không điểm chung, vậy $F$ trơn. Ma trận $H(F)$ là ma trận chéo và $h_F = 216\,xyz$. Vậy các điểm uốn là các điểm của đường cong với $xyz = 0$. Với $x = 0$ chúng là các điểm $[0 : 1 : -\varepsilon]$ với $\varepsilon^3 = 1$. Điều tương tự đúng với $y = 0$ và $z = 0$, và không điểm nào có hai tọa độ bằng không. Điều này cho chín điểm uốn. Đường cong Hesse là một tam giác, và mỗi cạnh chứa ba điểm uốn.

Ba điểm uốn là thực: $[0 : 1 : -1]$, $[1 : 0 : -1]$ và $[1 : -1 : 0]$. Chúng nằm trên đường thẳng $x + y + z = 0$.
:::

Trong @fig:pcrv-hessian đường cong Hesse không phải là một tam giác.

::: figure fig:pcrv-hessian {fig=g7-pcrv-hessian width=0.68}
Một đường bậc ba trơn của họ $x^3 + y^3 + z^3 + 3\lambda xyz$ và đường cong Hesse của nó, vẽ nét đứt, trong một phần afin thực. Chúng gặp nhau tại ba điểm uốn thực, và ba điểm này nằm trên một đường thẳng. Sáu điểm uốn còn lại không thực.
:::

Cho $\operatorname{char} k \ne 2, 3$, và cho $F = x^3 + y^3 + z^3 + 3\lambda xyz$ là đường bậc ba của @fig:pcrv-hessian. Hesse của nó thuộc cùng một họ:
$$ h_F = -54\lambda^2(x^3 + y^3 + z^3) + 54(4 + \lambda^3)\,xyz . $$ {#eq:pcrv-hesse-family}
Trên $F$ ta có $x^3 + y^3 + z^3 = -3\lambda xyz$, vậy ở đó $h_F = 216(1 + \lambda^3)\,xyz$. Với $\lambda^3 \ne -1$ các điểm chung lại là chín điểm của @ex:pcrv-fermat.

::: pitfall pit:pcrv-small-characteristic (Hesse trong đặc số nhỏ)
Cho $\operatorname{char} k = 3$ và $F = yz^3 - x^2z^2 - x^4$, đường cong của $y = x^2 + x^4$. Ở đây $d = 4$, vậy $d - 1 = 0$ trong $k$. Đạo hàm $\partial F/\partial y = z^3$ có các đạo hàm $0$, $0$ và $3z^2 = 0$. Vậy $H(F)$ có một hàng toàn số không, và $h_F = 0$. Nhưng không điểm $(a, b)$ nào là một điểm uốn: dọc theo tiếp tuyến các số hạng bậc $2$ là $(1 + 6a^2)t^2 = t^2$. Trong đặc số $2$ ma trận đối xứng $H(F)$ có đường chéo $0$ với mọi $F$, vậy $h_F = 0$ với mọi đường cong.
:::

::: check chk:pcrv-hessian
1. Dùng Hesse chứng tỏ rằng một đường conic trơn không có điểm uốn nếu $\operatorname{char} k \ne 2$.
2. Tìm các điểm uốn của $yz^2 = x^3$ với $\operatorname{char} k \ne 2, 3$. Đường cong này có trơn không?
3. Một đường cong $F$ chứa đường thẳng $L$ làm một thành phần. Vì sao $L$ chia hết $h_F$, nếu $2(d - 1) \ne 0$ trong $k$?
:::

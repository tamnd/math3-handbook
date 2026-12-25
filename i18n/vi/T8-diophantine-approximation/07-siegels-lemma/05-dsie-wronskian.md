---
title: "Một giá trị khác không"
source: content/T8-diophantine-approximation/07-siegels-lemma/05-dsie-wronskian.md
source_hash: "44d064e1"
translator: agent
reviewed_by: ""
---

Bước thứ ba trong kế hoạch của Thue có thể thất bại. Lấy $P = 2x^3 + 2 - 3x^2y$ từ @ex:dsie-cube-root và hai phân số đầu tiên của chương này. Vì phương pháp Newton biến $\frac54$ thành $\frac{63}{50}$, ta có
$$ P\bigl(\tfrac54, \tfrac{63}{50}\bigr) = 0 . $$
Vậy hai phân số tốt có thể cho một điểm nằm trên đường cong $P = 0$. Đạo hàm theo $x$ giúp được ta. Ta có $\partial_{10}P = 6x(x - y)$, và giá trị của nó tại điểm này là $-\frac3{40}$. @fig:dsie-wronskian cho thấy điều xảy ra ở gần $\alpha$.

::: figure fig:dsie-wronskian {fig=t8-dsie-wronskian width=0.85}
Hai đồ thị cho $P = 2x^3 + 2 - 3x^2y$. Đa thức $P(x, \alpha)$, vẽ bằng nét đứt, có không điểm cấp hai tại $\alpha = \sqrt[3]{2}$. Đa thức $P(x, \frac{63}{50})$ có hai không điểm đơn gần số đó, và một trong hai là $\frac54$. Thang dọc được phóng to.
:::

Ta chỉ biết $P$ qua bổ đề Siegel. Cần bao nhiêu đạo hàm để có một đạo hàm khác không? Câu trả lời đến từ định thức
$$ W = P_0P_1' - P_0'P_1 . $$ {#eq:dsie-wronskian}
Đó là *định thức Wronski* của $P_0$ và $P_1$. Nó không chứa $y$, và là một đa thức nguyên cố định. Vì vậy, nó không thể triệt tiêu đến cấp cao tại một phân số có mẫu số lớn.

::: lemma lem:dsie-determinant (Định thức) {lean="none: Mathlib has Polynomial.wronskian, but not this bound for its coefficients"}
Cho $P_0$, $P_1$, $k$ và $c$ như trong @prop:dsie-thue-polynomial. Khi đó $W \in \mathbb{Z}[x]$ khác $0$, và $H(W) \leq c^{3m}$.
:::

::: proof
Theo tính chất 4, $P_1 \neq 0$. Nếu $W = 0$, thì $P_0/P_1$ có đạo hàm $-W/P_1^2 = 0$. Vậy nó là một hằng số hữu tỉ, và điều này mâu thuẫn với tính chất 4.

Hệ số của $x^l$ trong $W$ là $\sum(i' - i)g_ih_{i'}$ trên các cặp với $i + i' = l + 1$. Có nhiều nhất $k + 1$ cặp như vậy, và $\lvert i' - i\rvert \leq k$. Vì $k + 1 \leq nm \leq 2^{nm}$, ta được
$$ H(W) \leq (k+1)k\,c^{2m} \leq 4^{nm}c^{2m} \leq c^{3m} , $$
bởi vì $c \geq 8^n$.
:::

::: lemma lem:dsie-nonvanishing (Một đạo hàm không triệt tiêu) {lean="none: Mathlib has Gauss's lemma and Polynomial.wronskian, but no auxiliary polynomials in two variables"}
Cho $P = P_0 - yP_1$ và $c$ như trong @prop:dsie-thue-polynomial. Cho $p_1/q_1$ là một phân số tối giản với $q_1 \geq 2$, và cho $p_2/q_2$ là một phân số bất kỳ. Khi đó có một số nguyên $j$ với
$$ 0 \leq j \leq 1 + \frac{3\log c}{\log q_1}\,m \qquad\text{và}\qquad \partial_{j0}P\Bigl(\frac{p_1}{q_1}, \frac{p_2}{q_2}\Bigr) \neq 0 . $$ {#eq:dsie-order}
:::

::: proof
*Cấp của $W$.* Gọi $t \geq 0$ là cấp của không điểm của $W$ tại $p_1/q_1$. Khi đó $(q_1x - p_1)^t$ là ước của $W$ trong $\mathbb{Q}[x]$. Đa thức $q_1x - p_1$ là nguyên bản, nên lũy thừa của nó cũng vậy, theo bổ đề Gauss (A4, @thm:pring-gauss-lemma). Do đó $(q_1x - p_1)^t$ là ước của $W$ trong $\mathbb{Z}[x]$ (@lem:pring-divides-primitive). So sánh các hệ số cao nhất: $q_1^t$ là ước của một số nguyên khác không có giá trị tuyệt đối không quá $H(W)$. Vậy
$$ q_1^t \leq c^{3m}, \qquad t \leq \frac{3\log c}{\log q_1}\,m . $$ {#eq:dsie-gauss}

*Từ $W$ đến $P$.* Đặt $\eta = p_2/q_2$ và $R(x) = P(x, \eta) = P_0(x) - \eta P_1(x)$. Khi đó
$$ RP_1' - R'P_1 = P_0P_1' - P_0'P_1 = W , $$
vì các hạng tử chứa $\eta$ triệt tiêu nhau. Giả sử $\partial_{j0}P(p_1/q_1, \eta) = 0$ với mọi $j \leq t + 1$. Khi đó $R$ có không điểm cấp ít nhất $t + 2$ tại $p_1/q_1$, và $R'$ có không điểm cấp ít nhất $t + 1$. Vậy $W$ có không điểm cấp ít nhất $t + 1$ tại đó, trái với cách chọn $t$. Do đó có $j \leq t + 1$ với $\partial_{j0}P(p_1/q_1, \eta) \neq 0$.
:::

Cận của $j$ là một phần nhỏ của $m$ nếu $\log q_1$ lớn so với $\log c$.

::: example ex:dsie-determinant (Định thức cho căn bậc ba của 2)
Với $P_0 = 2x^3 + 2$ và $P_1 = 3x^2$, ta được
$$ W = (2x^3 + 2)6x - 6x^2 \cdot 3x^2 = -6x(x^3 - 2) . $$
Không điểm hữu tỉ duy nhất của nó là $0$, và đó là một không điểm đơn. Vậy tại một điểm với $p_1 \neq 0$, đa thức $P$ hoặc $\partial_{10}P$ khác không, dù $p_2/q_2$ là số nào. Với $p_1 = 0$, ta có $P(0, y) = 2$.
:::

Nhân tử $x^3 - 2$ không phải là ngẫu nhiên. Với $\alpha$ thay cho $\eta$, chứng minh trên cho $W = RP_1' - R'P_1$ với $R = P_0 - \alpha P_1$. Vì vậy $f^{m-1}$ là ước của $W$, và cấp của $W$ tại $p_1/q_1$ không quá $\deg W - n(m - 1)$. Phép đếm bậc như vậy thất bại khi có nhiều biến, nhưng bổ đề Gauss vẫn dùng được ở đó, và Chương 8 cần nó.

::: check chk:dsie-wronskian
1. Tính $W$ với $P_0 = x^4 + 4x$ và $P_1 = 2x^3 + 2$, và phân tích nó thành nhân tử.
2. Chứng minh dùng ở đâu giả thiết rằng $p_1/q_1$ tối giản?
3. Cho $q_1 \geq c^{30}$. Với $m = 100$, $j$ có thể lớn đến mức nào?
:::

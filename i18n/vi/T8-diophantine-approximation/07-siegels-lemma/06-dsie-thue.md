---
title: "Định lý Thue"
source: content/T8-diophantine-approximation/07-siegels-lemma/06-dsie-thue.md
source_hash: "46af4c2c"
translator: agent
reviewed_by: ""
---

Bây giờ ta ghép bốn bước lại với nhau.

::: theorem thm:dsie-thue (Thue) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Cho $\alpha$ là một số đại số thực bậc $n \geq 3$, và cho $\varepsilon > 0$. Khi đó chỉ có hữu hạn phân số $p/q$ thỏa mãn
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac1{q^{\frac n2 + 1 + \varepsilon}} . $$ {#eq:dsie-thue}
:::

Đây là **định lý Thue về xấp xỉ**. Với $n = 2$, cận Liouville tốt hơn. Trước hết, ta chặn $P$ và các đạo hàm của nó ở gần $(\alpha, \alpha)$.

::: lemma lem:dsie-upper (Giá trị này nhỏ) {lean="none: rests on the auxiliary polynomial of this chapter"}
Cho $P$ và $c$ như trong @prop:dsie-thue-polynomial, và đặt
$$ C = c\,(2 + \lvert\alpha\rvert)^{2n} . $$ {#eq:dsie-big-c}
Với các số thực $x, y$ mà $\lvert x - \alpha\rvert \leq 1$ và với $0 \leq j \leq m$, ta có
$$ \lvert\partial_{j0}P(x, y)\rvert \leq C^m\bigl(\lvert x - \alpha\rvert^{m-j} + \lvert y - \alpha\rvert\bigr) . $$ {#eq:dsie-upper}
:::

::: proof
Đặt $R(x) = P(x, \alpha) = \sum_lr_lx^l$, nên $\lvert r_l\rvert \leq c^m(1 + \lvert\alpha\rvert)$, và đặt $B = 2 + \lvert\alpha\rvert$. Theo @eq:dsie-split,
$$ \partial_{j0}P(x, y) = \partial_{j0}R(x) - (y - \alpha)\,\partial_{j0}P_1(x) . $$
*Phần thứ nhất.* Hệ số Taylor cấp $i$ của $R$ tại $\alpha$ là $\sum_l\binom lir_l\alpha^{l-i}$, và nó bằng $0$ với $i < m$. Vậy
$$ \partial_{j0}R(x) = \sum_{i \geq m}\binom ij(x - \alpha)^{i-j}\sum_{l \geq i}\binom lir_l\alpha^{l-i} . $$
Dùng $\lvert x - \alpha\rvert^{i-j} \leq \lvert x - \alpha\rvert^{m-j}$, $\binom ij \leq 2^i$ và $\sum_i\binom li2^i\lvert\alpha\rvert^{l-i} = B^l$. Vì $B \geq 2$, ta được cận $\lvert x - \alpha\rvert^{m-j}c^m(1 + \lvert\alpha\rvert)\sum_{l \leq k}B^l \leq \lvert x - \alpha\rvert^{m-j}c^mB^{k+2}$.

*Phần thứ hai.* Vì $\lvert x\rvert \leq 1 + \lvert\alpha\rvert$, ta có $\lvert\partial_{j0}P_1(x)\rvert \leq c^m\sum_{l \leq k}(1 + \lvert x\rvert)^l \leq c^mB^{k+1}$.

Cuối cùng, $k + 2 \leq nm + 1 \leq 2nm$, nên cả hai thừa số không quá $c^mB^{2nm} = C^m$.
:::

## Thứ tự các lựa chọn

Đặt $\tau = \frac n2 + 1 + \varepsilon$. Chỉ cần xét $\varepsilon \leq 1$, vì một $\varepsilon$ nhỏ hơn cho một điều kiện yếu hơn trên $p/q$. Các số được chọn theo thứ tự này.

1. $\varepsilon$ được cho trước. Đặt $\delta = \frac\varepsilon{2n}$, nên $0 < \delta < 1$.
2. Các hằng số $c = (8H)^{n/\delta}$ và $C = c\,(2 + \lvert\alpha\rvert)^{2n}$ phụ thuộc vào $\alpha$ và $\varepsilon$. Các số $Q_0$ và $m_0$ sau đây cũng vậy:
$$ \log Q_0 = \frac4\varepsilon\bigl(3(\tau - 1)\log c + \log(2C)\bigr), \qquad m_0 = \Bigl\lfloor\frac{2\tau}\varepsilon\Bigr\rfloor + 1 . $$ {#eq:dsie-q-zero}
3. $p_1/q_1$ là một nghiệm với $q_1 \geq Q_0$.
4. $p_2/q_2$ là một nghiệm với $q_2 \geq q_1^{m_0}$.
5. $m$ là số nguyên với $q_1^m \leq q_2 < q_1^{m+1}$. Vậy $m \geq m_0$.
6. $P$ là đa thức của Thue cho $m$ này, và $j$ có từ @lem:dsie-nonvanishing.

Đa thức đến sau cùng, vì $m$ phụ thuộc vào cả hai phân số. Cách này được là vì $c$ không phụ thuộc vào $m$. @fig:dsie-two-solutions cho thấy điểm mà tại đó ta lấy giá trị.

::: figure fig:dsie-two-solutions {fig=t8-dsie-two-solutions width=0.8}
Điểm $(p_1/q_1, p_2/q_2) = (\frac54, \frac{63}{50})$ gần $(\alpha, \alpha)$ với $\alpha = \sqrt[3]{2}$. Hộp là tập $\lvert x - \alpha\rvert \leq q_1^{-2.4}$, $\lvert y - \alpha\rvert \leq q_2^{-2.4}$. Thang dọc được phóng to $100$ lần. Đường cong $P = 0$ với $P = 2x^3 + 2 - 3x^2y$ đi qua điểm này.
:::

Mệnh đề sau là định lý Thue ở dạng chính xác.

::: proposition prop:dsie-two-solutions (Hai nghiệm loại trừ lẫn nhau) {lean="none: rests on the auxiliary polynomial of this chapter"}
Cho $\alpha$ là một số đại số thực bậc $n \geq 3$, cho $0 < \varepsilon \leq 1$ và $\tau = \frac n2 + 1 + \varepsilon$. Cho $Q_0$ và $m_0$ là các số trong @eq:dsie-q-zero. Nếu $p_1/q_1$ là một nghiệm của @eq:dsie-thue với $q_1 \geq Q_0$, thì mỗi nghiệm $p_2/q_2$ đều có $q_2 < q_1^{m_0}$.
:::

::: proof
Giả sử có các nghiệm với $q_1 \geq Q_0$ và $q_2 \geq q_1^{m_0}$, cả hai đều tối giản. Chọn $m$ và $P$ như trong danh sách. Đặt $\theta = \frac{3\log c}{\log q_1}$ và $\gamma = \frac{\log(2C)}{\log q_1}$. Theo @eq:dsie-q-zero,
$$ (\tau - 1)\theta + \gamma \leq \frac\varepsilon4 . $$ {#eq:dsie-small-parameters}
@lem:dsie-nonvanishing cho một số nguyên $j \leq 1 + \theta m$ với $u = \partial_{j0}P(p_1/q_1, p_2/q_2) \neq 0$. Ta có $\tau - 1 \geq \frac32$, nên $\theta \leq \frac16$. Vì $m \geq m_0 \geq 2$, suy ra $j \leq m$.

*Cận dưới.* Đa thức $\partial_{j0}P$ có các hệ số nguyên, bậc không quá $k - j$ theo $x$ và bậc không quá $1$ theo $y$. Vậy $q_1^{k-j}q_2u$ là một số nguyên. Nó khác không, và $\lvert u\rvert \geq q_1^{-(k-j)}q_2^{-1}$.

*Cận trên.* Nghiệm thứ nhất cho $\lvert p_1/q_1 - \alpha\rvert^{m-j} \leq q_1^{-\tau(m-j)}$. Nghiệm thứ hai cho $\lvert p_2/q_2 - \alpha\rvert < q_2^{-\tau} \leq q_1^{-\tau m} \leq q_1^{-\tau(m-j)}$. Theo @lem:dsie-upper, ta được $\lvert u\rvert \leq 2C^mq_1^{-\tau(m-j)}$.

*Kết hợp lại.* Ta dùng $q_2 < q_1^{m+1}$ và $2C^m \leq (2C)^m = q_1^{\gamma m}$. Hai cận này cho
$$ 1 \leq q_1^{k-j}\,q_2\,\lvert u\rvert < q_1^E, \qquad E = k - j + (m + 1) + \gamma m - \tau(m - j) . $$
Bây giờ thay $k \leq \frac n2(1 + \delta)m$, $j \leq 1 + \theta m$ và $\tau = \frac n2 + 1 + \varepsilon$ vào:
$$ \begin{aligned} E &= k + m + 1 - \tau m + (\tau - 1)j + \gamma m \\ &\leq \Bigl(\frac n2(1 + \delta) + 1 - \tau + (\tau - 1)\theta + \gamma\Bigr)m + \tau \\ &= \Bigl(\frac{n\delta}2 - \varepsilon + (\tau - 1)\theta + \gamma\Bigr)m + \tau \\ &\leq \Bigl(\frac\varepsilon4 - \varepsilon + \frac\varepsilon4\Bigr)m + \tau = \tau - \frac\varepsilon2m < 0 , \end{aligned} $$ {#eq:dsie-chain}
vì $m \geq m_0 > 2\tau/\varepsilon$. Vậy $1 < q_1^E < 1$, mâu thuẫn.
:::

::: proof (của @thm:dsie-thue)
Cho $\varepsilon \leq 1$. Với mỗi $q$, có hữu hạn $p$ thỏa mãn @eq:dsie-thue. Vì vậy, chỉ cần chặn các mẫu số. Nếu mọi nghiệm có $q < Q_0$, thì ta đã xong. Nếu không, lấy một nghiệm $p_1/q_1$ với $q_1 \geq Q_0$. Theo @prop:dsie-two-solutions, mọi nghiệm khác có $q < q_1^{m_0}$.
:::

Các số hạng chính của $E$ là $\frac n2m$ cho mẫu số theo $x$, $m$ cho $q_2$, và $-\tau m$ cho độ lớn. Đây là nơi $\frac n2 + 1$ xuất hiện. Các tham số $\delta$, $\theta$ và $\gamma$ gây ra một sai số nhỏ hơn $\varepsilon$.

::: example ex:dsie-constants (Độ lớn của các hằng số)
Cho $\alpha = \sqrt[3]{2}$ và $\varepsilon = \frac1{10}$, nên $\tau = 2.6$. Khi đó $\delta = \frac1{60}$ và $c = 16^{180}$. Ta được $\log c = 499.06\ldots$, $\log C = 506.15\ldots$ và $m_0 = 53$. Số $Q_0$ có cỡ $10^{50419}$. Với $q_1 = Q_0$ và $m = 53$, số mũ chính xác $E$ không quá $-1.968$ với mọi $j$ được phép, nên chuỗi bất đẳng thức chỉ còn dư rất ít.
:::

::: check chk:dsie-thue
1. Trong các số $\delta$, $c$, $Q_0$, $m$, những số nào phụ thuộc vào $p_1/q_1$ hoặc vào $p_2/q_2$?
2. Trong @eq:dsie-chain, điều gì hỏng với $\tau = \frac n2 + 1$?
3. Tính $m_0$ với $n = 4$ và $\varepsilon = \frac12$.
:::

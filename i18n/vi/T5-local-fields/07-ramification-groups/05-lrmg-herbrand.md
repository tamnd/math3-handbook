---
title: "Nhóm thương và hàm Herbrand"
source: content/T5-local-fields/07-ramification-groups/05-lrmg-herbrand.md
source_hash: "07930227"
translator: agent
reviewed_by: ""
---

Cho $H$ là một nhóm con chuẩn tắc của $G$ với trường cố định $M$. Khi đó $H = \operatorname{Gal}(L/M)$ và $G/H = \operatorname{Gal}(M/K)$. Với nhóm con, ta có $H_i = H \cap G_i$. Với nhóm thương, ta có thể hy vọng rằng $(G/H)_i$ là ảnh của $G_i$. Điều này sai.

::: example ex:lrmg-quotient-fails (Số thứ tự trong nhóm thương thì khác)
Lấy $L = \mathbb{Q}_2(\zeta_8)$ và $M = \mathbb{Q}_2(\sqrt2)$, với $\sqrt2 = \zeta + \zeta^{-1}$. Khi đó $H = \{1, \sigma_7\}$. Nhóm $G_3 = \{1, \sigma_5\}$ trong @ex:lrmg-zeta-eight có ảnh là $G/H$ trong $\operatorname{Gal}(M/\mathbb{Q}_2)$, vì $\sigma_5(\sqrt2) = -\sqrt2$. Nhưng theo @ex:lrmg-quadratic-two, điểm nhảy của $\mathbb{Q}_2(\sqrt2)$ là $2$, nên $(G/H)_3 = 1$. Điểm nhảy $3$ của $L$ trở thành điểm nhảy $2$ của $M$.
:::

Ta tìm quy tắc biến $3$ thành $2$. Bước đầu tiên là một công thức cho hàm $i_{G/H}$ của $M/K$.

::: proposition prop:lrmg-quotient-function (Hàm của nhóm thương) {lean="none: chứng minh cần một phần tử sinh cho vành các số nguyên, mà thư viện này chưa phát biểu"}
Với mỗi $s \in G/H$, ta có
$$ i_{G/H}(s) = \frac1{e(L/M)} \sum_{\sigma \mapsto s} i_G(\sigma) , $$ {#eq:lrmg-quotient-sum}
trong đó $\sigma$ chạy qua các phần tử của $G$ có ảnh là $s$.
:::

::: proof
Với $s = 1$, cả hai vế đều là $\infty$. Giả sử $s \neq 1$. Các mở rộng thặng dư của $L/K$, $L/M$ và $M/K$ đều tách được. Theo @thm:lrmg-monogenic, có $x$ và $y$ với $\mathcal{O}_L = \mathcal{O}_K[x]$ và $\mathcal{O}_M = \mathcal{O}_K[y]$. Cố định một $\sigma$ có ảnh là $s$. Các phần tử còn lại có ảnh $s$ là các $\sigma\tau$ với $\tau \in H$. Ta có $v_L = e(L/M)v_M$ trên $M$. Vậy cần chứng minh rằng hai phần tử
$$ a = \sigma(y) - y , \qquad b = \prod_{\tau \in H} (\sigma\tau(x) - x) $$
có cùng định giá. Ta chứng tỏ rằng mỗi phần tử chia hết phần tử kia trong $\mathcal{O}_L$. Gọi $g(X) = \prod_{\tau \in H}(X - \tau(x))$ là đa thức tối tiểu của $x$ trên $M$. Các hệ số của nó thuộc $\mathcal{O}_M$. Ta ký hiệu $\sigma g$ là đa thức nhận được khi áp dụng $\sigma$ vào các hệ số. Do đó $\sigma g(X) = \prod_\tau (X - \sigma\tau(x))$, và $\sigma g(x) = \pm b$.

*$a$ chia hết $b$.* Mỗi hệ số $c$ của $g(X)$ là một đa thức theo $y$ với hệ số trong $\mathcal{O}_K$. Do đó $a$ chia hết $\sigma(c) - c$, như trong chứng minh của @lem:lrmg-one-element. Vậy $a$ chia hết $\sigma g(x) - g(x) = \pm b$.

*$b$ chia hết $a$.* Ta viết $y = r(x)$ với $r \in \mathcal{O}_K[X]$. Đa thức $r(X) - y$ có các hệ số trong $\mathcal{O}_M$ và nhận $x$ làm nghiệm. Ta chia nó cho đa thức $g(X)$, vốn có hệ số cao nhất 1, và được $r(X) - y = g(X)h(X)$ với $h \in \mathcal{O}_M[X]$. Bây giờ ta áp dụng $\sigma$ vào các hệ số. Các hệ số của $r$ không thay đổi, nên $r(X) - \sigma(y) = \sigma g(X) \cdot \sigma h(X)$. Với $X = x$, đẳng thức này trở thành $y - \sigma(y) = \pm b \cdot \sigma h(x)$.
:::

Trong ví dụ trên, $e(L/M) = 2$, và các phần tử có ảnh $s \neq 1$ là $\sigma_3$ và $\sigma_5$. Do đó $i_{G/H}(s) = \frac{2 + 4}2 = 3$, và điểm nhảy là $2$, đúng như mong đợi.

## Hàm Herbrand

Tổng trong @eq:lrmg-quotient-sum là một trung bình, và một tích phân mô tả nó rất tốt.

::: definition def:lrmg-herbrand (Hàm Herbrand)
**Hàm Herbrand** của $L/K$ là
$$ \varphi_{L/K}(u) = \int_0^u \frac{dt}{[G_0 : G_t]} \quad (u \geq 0) , \qquad \varphi_{L/K}(u) = u \quad (-1 \leq u \leq 0) . $$ {#eq:lrmg-herbrand}
:::

::: lean def:lrmg-herbrand
:::

Với $-1 < t \leq 0$, ta có $G_t = G_0$, nên cả hai phần dùng cùng một hàm dưới dấu tích phân. Hàm này liên tục và tăng ngặt, và hệ số góc của nó chỉ có thể giảm dần. Nó ánh xạ $[-1, \infty)$ lên $[-1, \infty)$, vì hệ số góc ít nhất là $\frac1{\lvert G_0 \rvert}$. Với một số nguyên $m \geq 0$, ta có
$$ \varphi_{L/K}(m) = \frac1{\lvert G_0 \rvert} \bigl( \lvert G_1 \rvert + \lvert G_2 \rvert + \dots + \lvert G_m \rvert \bigr) . $$ {#eq:lrmg-herbrand-sum}
Ta ký hiệu hàm ngược là $\psi_{L/K}$. Đừng nhầm $\varphi_{L/K}$ với hàm Euler $\varphi(m)$ hay với một tự đẳng cấu Frobenius: hàm ở đây luôn mang tên của một mở rộng.

::: example ex:lrmg-herbrand-eight (Hàm Herbrand của $\mathbb{Q}_2(\zeta_8)$)
Cấp của $G_1, G_2, G_3, G_4$ lần lượt là $4, 2, 2, 1$. Do đó $\varphi_{L/K}(1) = 1$, $\varphi_{L/K}(2) = \frac32$, $\varphi_{L/K}(3) = 2$ và $\varphi_{L/K}(4) = \frac94$. Hàm này có các hệ số góc $1$, $\frac12$ và $\frac14$, và các điểm gãy nằm tại các điểm nhảy $1$ và $3$, như trong @fig:lrmg-herbrand. Với trường phân rã của $x^3 - 3$ trên $\mathbb{Q}_3$, cấp của $G_0, \dots, G_4$ lần lượt là $6, 3, 3, 3, 1$. Do đó $\varphi(3) = \frac96 = \frac32$.
:::

::: figure fig:lrmg-herbrand {fig=t5-lrmg-herbrand width=0.95}
Hàm Herbrand của $\mathbb{Q}_2(\zeta_8)/\mathbb{Q}_2$. Hệ số góc là $\frac1{[G_0 : G_u]}$. Nó thay đổi tại các điểm nhảy $u = 1$ và $u = 3$. Các giá trị ở đó là $1$ và $2$.
:::

::: lemma lem:lrmg-herbrand-sum (Hàm Herbrand dưới dạng một tổng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mọi $u \geq -1$, ta có
$$ \varphi_{L/K}(u) + 1 = \frac1{\lvert G_0 \rvert} \sum_{\sigma \in G} \min\bigl( i_G(\sigma), u + 1 \bigr) . $$ {#eq:lrmg-min-sum}
:::

::: proof
Cả hai vế đều là hàm liên tục theo $u$. Tại $u = 0$, tổng này đếm các $\sigma$ với $i_G(\sigma) \geq 1$. Đó là các phần tử của $G_0$, nên cả hai vế đều bằng $1$. Nếu $u > -1$ không phải là số nguyên thì cả hai vế đều có đạo hàm tại đó. Ở vế phải, mỗi $\sigma$ với $i_G(\sigma) > u + 1$ đóng góp $\frac1{\lvert G_0 \rvert}$, và các $\sigma$ khác đóng góp $0$. Do đó đạo hàm là $\frac{\lvert G_u \rvert}{\lvert G_0 \rvert}$. Đây cũng là đạo hàm của vế trái.
:::

## Định lý Herbrand

::: theorem thm:lrmg-herbrand (Định lý Herbrand) {lean="none: chứng minh cần hàm của thương, mà thư viện này chưa phát biểu"}
Cho $H$ là một nhóm con chuẩn tắc của $G$ với trường cố định $M$. Với mọi $u \geq -1$, ảnh của $G_u$ trong $G/H$ là
$$ G_uH/H = (G/H)_{\varphi_{L/M}(u)} . $$ {#eq:lrmg-herbrand-theorem}
:::

::: proof
Phần tử $s = 1$ thuộc cả hai vế. Với $s \in G/H$ và $s \neq 1$, gọi $m(s)$ là giá trị lớn nhất của $i_G(\sigma)$ khi $\sigma$ chạy qua các phần tử có ảnh là $s$. Trước hết ta chứng tỏ rằng
$$ i_{G/H}(s) - 1 = \varphi_{L/M}(m(s) - 1) . $$ {#eq:lrmg-largest}
Lấy $\sigma$ có ảnh là $s$ và $i_G(\sigma) = m = m(s)$. Ta khẳng định rằng $i_G(\sigma\tau) = \min(i_G(\tau), m)$ với mọi $\tau \in H$. Nếu $i_G(\tau) \geq m$ thì $i_G(\sigma\tau) \geq m$ theo phần 2 của @prop:lrmg-lower, và giá trị này không vượt quá $m$ do cách chọn $m$. Nếu $i_G(\tau) < m$ thì $i_G(\sigma\tau) \geq i_G(\tau)$. Không thể có giá trị lớn hơn, vì khi đó $\tau = \sigma^{-1} \cdot \sigma\tau$ cũng có giá trị lớn hơn. Khẳng định được chứng minh. Mặt khác, $i_G(\tau) = i_H(\tau)$ và $e(L/M) = \lvert H_0 \rvert$. Do đó @prop:lrmg-quotient-function cùng với @lem:lrmg-herbrand-sum cho mở rộng $L/M$ cho ta
$$ i_{G/H}(s) = \frac1{\lvert H_0 \rvert} \sum_{\tau \in H} \min(i_H(\tau), m) = \varphi_{L/M}(m - 1) + 1 . $$

Phần còn lại là một chuỗi các khẳng định tương đương. Phần tử $s$ thuộc ảnh của $G_u$ khi và chỉ khi $m(s) \geq u + 1$. Vì $\varphi_{L/M}$ tăng ngặt, điều này có nghĩa là $\varphi_{L/M}(m(s) - 1) \geq \varphi_{L/M}(u)$. Theo @eq:lrmg-largest, bất đẳng thức này là $i_{G/H}(s) \geq \varphi_{L/M}(u) + 1$. Đó chính là định nghĩa của $s \in (G/H)_{\varphi_{L/M}(u)}$.
:::

Trong ví dụ trên, $\varphi_{L/M}$ là hàm Herbrand ứng với nhóm $H = \{1, \sigma_7\}$, có điểm nhảy $1$. Do đó $\varphi_{L/M}(3) = 1 + \frac12(3 - 1) = 2$. Đây chính là sự thay đổi từ $3$ sang $2$.

::: proposition prop:lrmg-tower (Tháp mở rộng) {lean="none: chứng minh cần định lý Herbrand, mà thư viện này chưa phát biểu"}
Cho $H$ là một nhóm con chuẩn tắc của $G$ với trường cố định $M$. Khi đó
$$ \varphi_{L/K} = \varphi_{M/K} \circ \varphi_{L/M} , \qquad \psi_{L/K} = \psi_{L/M} \circ \psi_{M/K} . $$ {#eq:lrmg-tower}
:::

::: proof
Cả hai vế của công thức thứ nhất đều liên tục và có giá trị $0$ tại $0$. Vì thế ta so sánh các hệ số góc, với mọi $u > -1$ trừ một tập không có điểm giới hạn. Đặt $w = \varphi_{L/M}(u)$. Hệ số góc của vế phải là
$$ \frac{\lvert (G/H)_w \rvert}{e(M/K)} \cdot \frac{\lvert H_u \rvert}{e(L/M)} . $$
Theo định lý Herbrand, $(G/H)_w \cong G_u/(G_u \cap H) = G_u/H_u$. Do đó tích này là $\frac{\lvert G_u \rvert}{e(L/K)}$, tức là hệ số góc của vế trái. Công thức thứ hai được suy ra từ đó, vì $\psi$ là hàm ngược.
:::

::: check chk:lrmg-herbrand
1. Tính $\varphi_{L/M}$ với $L = \mathbb{Q}_2(\zeta_8)$ và $M = \mathbb{Q}_2(i)$. Ảnh của $G_1$ trong $\operatorname{Gal}(M/\mathbb{Q}_2)$ có số thứ tự nào?
2. Cho $L/M$ phân nhánh hiền với $e(L/M) = e'$. Tìm $\varphi_{L/M}(u)$ với $u \geq 0$.
3. Kiểm tra @eq:lrmg-quotient-sum với $L = \mathbb{Q}_3(\zeta_9)$, $M = \mathbb{Q}_3(\zeta_3)$ và $s$ không tầm thường.
:::

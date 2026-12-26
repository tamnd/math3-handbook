---
title: Tính nhất quán
source: content/C1-numerical-analysis/11-multistep-methods/03-lmm-consistency.md
source_hash: "7aa1a5ba"
translator: agent
reviewed_by: ""
---

Một phương pháp một bước là nhất quán nếu hàm số gia của nó tiến về $f$ khi $h \to 0$ (@def:osm-consistent). Với một phương pháp đa bước, cùng ý tưởng đó trở thành hai điều kiện trên các đa thức đặc trưng.

## Hai điều kiện trên các hệ số

Ta gọi phương pháp @eq:lmm-method là một [[consistent-method|phương pháp nhất quán]] nếu
$$ \rho(1) = 0 \qquad \text{và} \qquad \rho'(1) = \sigma(1) . $$ {#eq:lmm-consistent}
Điều kiện thứ nhất nói rằng các nghiệm hằng của $y' = 0$ thỏa mãn phương pháp với $f = 0$: đặt $y_{n + j} = c$ vào @eq:lmm-method, và vế trái là $c \rho(1)$. Điều kiện thứ hai nói rằng nghiệm $y = t$ của $y' = 1$ cũng thỏa mãn nó: với $y_{n + j} = t_n + jh$ và $f_{n + j} = 1$, vế trái là $t_n \rho(1) + h \rho'(1)$ và vế phải là $h \sigma(1)$. Với $k = 1$ và $\rho(\zeta) = \zeta - 1$, điều kiện $\sigma(1) = 1$ nói rằng $\beta_0 + \beta_1 = 1$, và hàm số gia của phương pháp một bước $y_{n + 1} = y_n + h (\beta_0 f_n + \beta_1 f_{n + 1})$ tiến về $(\beta_0 + \beta_1) f$. Vậy hai khái niệm khớp nhau.

::: proposition prop:lmm-consistency (Tính nhất quán) {lean="none: thư viện này chỉ có điều kiện `C_0 = C_1 = 0` cho hai đa thức, chưa có cấp của phương pháp hay cận của sai số địa phương"}
1. Phương pháp @eq:lmm-method là nhất quán khi và chỉ khi $C_0 = C_1 = 0$, và khi và chỉ khi nó có bậc ít nhất là 1.
2. Cho phương pháp là nhất quán, và cho nghiệm $y$ của @eq:osm-ivp thuộc $C^{1}[t_0, T]$. Gọi $\omega(\delta)$ là giá trị lớn nhất của $\lvert y'(s) - y'(t) \rvert$ với $s, t \in [t_0, T]$ và $\lvert s - t \rvert \le \delta$. Khi đó
$$ \lvert \tau_{n + k} \rvert \le c \, h \, \omega(kh) , \qquad c = \sum_{j = 0}^{k} \big( j \lvert \alpha_j \rvert + \lvert \beta_j \rvert \big) , $$ {#eq:lmm-tau-small}
với mọi $n$ mà $t_{n + k} \le T$, và $\omega(kh) \to 0$ khi $h \to 0$.
:::

::: proof
Theo @eq:lmm-constants, $C_0 = \sum_j \alpha_j = \rho(1)$ và $C_1 = \sum_j j \alpha_j - \sum_j \beta_j = \rho'(1) - \sigma(1)$. Vậy phần 1 là @thm:lmm-order-conditions với $p = 1$. Với phần 2, viết $t = t_n$ và
$$ y(t + jh) = y(t) + jh \, y'(t) + \int_0^{jh} \big( y'(t + s) - y'(t) \big) \, ds , \qquad y'(t + jh) = y'(t) + r_j , $$
trong đó tích phân có độ lớn không quá $jh \, \omega(kh)$ và $\lvert r_j \rvert \le \omega(kh)$. Đặt các biểu thức này vào @eq:lmm-operator. Các số hạng chứa $y(t)$ và $h y'(t)$ có các thừa số $C_0 = 0$ và $C_1 = 0$, và phần còn lại không quá $\sum_j (j \lvert \alpha_j \rvert h + \lvert \beta_j \rvert h) \, \omega(kh)$. Cuối cùng $y'$ liên tục trên khoảng đóng, nên nó [[uniform-continuity|liên tục đều]], và $\omega(\delta) \to 0$ khi $\delta \to 0$.
:::

Phần 2 chỉ đòi hỏi $y \in C^{1}$, và điều này đúng mỗi khi $f$ liên tục. Đó là dạng ta dùng trong chứng minh sự hội tụ: các sai số địa phương là $o(h)$, nên tổng của chúng trên $(T - t_0)/h$ bước tiến về 0.

## Một phương pháp giải sai phương trình

Một phương pháp với $\rho(1) = 0$ nhưng $\rho'(1) \ne \sigma(1)$ có thể hội tụ, nhưng hội tụ đến một hàm sai. Lấy
$$ y_{n + 2} - y_n = h f_{n + 1} , \qquad \rho(\zeta) = \zeta^{2} - 1 , \quad \sigma(\zeta) = \zeta . $$
Ở đây $\rho'(1) = 2$ và $\sigma(1) = 1$. Chia cho 2: $y_{n + 2} - y_n = 2h \cdot \frac{1}{2} f_{n + 1}$. Đây là công thức trung điểm hiện cho phương trình $y' = \frac{1}{2} f(t, y)$. Công thức trung điểm hội tụ, nên trên $y' = y$, $y(0) = 1$, phương pháp này cho các giá trị gần $e^{t/2}$, chứ không gần $e^{t}$. Trong @sec:lmm-equivalence, ta chứng minh trong trường hợp tổng quát rằng một phương pháp hội tụ phải thỏa mãn $\rho'(1) = \sigma(1)$.

## Tính nhất quán chưa đủ

Phương pháp của @fig:lmm-opening có bậc 3, nên nó nhất quán, nhưng nó vẫn thất bại. Đa thức đặc trưng thứ nhất $\rho(\zeta) = (\zeta - 1)(\zeta + 5)$ của nó có nghiệm 1, như tính nhất quán đòi hỏi, và một nghiệm thứ hai $-5$. @fig:lmm-roots cho thấy các nghiệm của $\rho$ với bốn phương pháp hai bước. Ba phương pháp kia hội tụ, và nghiệm thứ hai của chúng nằm trong đĩa đơn vị đóng.

::: figure fig:lmm-roots {fig=c1-lmm-roots width=0.85}
Các nghiệm của đa thức đặc trưng thứ nhất $\rho$ cùng với đường tròn đơn vị, cho bốn phương pháp hai bước nhất quán. (a) AB2, các nghiệm $0$ và $1$; (b) BDF2, các nghiệm $\frac{1}{3}$ và $1$; (c) Milne-Simpson, các nghiệm $-1$ và $1$, cả hai nằm trên đường tròn; (d) phương pháp của @fig:lmm-opening, các nghiệm $1$ và $-5$ (màu nhấn), ở rất xa bên ngoài.
:::

Nghiệm 1 thuộc về lời giải: nó mang giá trị xấp xỉ của $y$. Các nghiệm khác chỉ thuộc về hệ thức truy hồi, và chúng được gọi là [các nghiệm ký sinh]{.idx}. Mục tiếp theo chỉ ra cách một nghiệm của $\rho$ trở thành một nghiệm của phương pháp, và vì sao một nghiệm nằm ngoài đĩa là chết người.

::: check chk:lmm-consistency
1. Kiểm tra các điều kiện @eq:lmm-consistent cho AB3, BDF2 và phương pháp Milne-Simpson.
2. Phương pháp $y_{n + 2} - y_{n + 1} = h (2 f_{n + 1} - f_n)$ có nhất quán không? Bậc của nó là bao nhiêu?
3. Tìm $\beta_0$ để $y_{n + 2} - y_n = h (f_{n + 2} + \beta_0 f_n)$ là nhất quán.
:::

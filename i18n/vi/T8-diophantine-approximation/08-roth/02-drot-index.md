---
title: "Chỉ số trong nhiều biến"
source: content/T8-diophantine-approximation/08-roth/02-drot-index.md
source_hash: "28e711ac"
translator: agent
reviewed_by: ""
---

Chương 7 đo không điểm của một đa thức hai biến bằng chỉ số của nó (@def:dsie-index). Chứng minh của Roth cần $m$ biến, với một trọng số cho mỗi biến.

## Đạo hàm chia

Cho $K$ là một trường có đặc số $0$; ta cần $K = \mathbb{R}$ và $K = \mathbb{Q}$. Ta viết $x = (x_1, \dots, x_m)$, và với $I = (i_1, \dots, i_m) \in \mathbb{Z}_{\geq0}^m$, ta viết $x^I = x_1^{i_1}\cdots x_m^{i_m}$ và $\lvert I\rvert = i_1 + \dots + i_m$. Với $J = (j_1, \dots, j_m)$, *đạo hàm chia* là
$$ \partial_JP = \frac1{j_1!\cdots j_m!}\,\frac{\partial^{\lvert J\rvert}P}{\partial x_1^{j_1}\cdots\partial x_m^{j_m}} . $$ {#eq:drot-divided}
Nó biến một đơn thức thành (@eq:dsie-divided là trường hợp $m = 2$)
$$ \partial_Jx^I = \binom{i_1}{j_1}\cdots\binom{i_m}{j_m}\,x^{I-J} , $$ {#eq:drot-divided-monomial}
và biểu thức này bằng $0$ trừ khi $j_h \leq i_h$ với mọi $h$. Công thức Taylor tại một điểm $\beta \in K^m$ là
$$ P(x) = \sum_J\partial_JP(\beta)\,(x_1 - \beta_1)^{j_1}\cdots(x_m - \beta_m)^{j_m} . $$ {#eq:drot-taylor}
Gọi $H(P)$ là giá trị tuyệt đối lớn nhất của một hệ số của $P$, như trong Chương 7, và cho $P$ có bậc không quá $d_h$ theo $x_h$ với mỗi $h$.

1. Nếu $P$ có hệ số nguyên, thì $\partial_JP$ cũng vậy, theo @eq:drot-divided-monomial.
2. Ta có $H(\partial_JP) \leq 2^{d_1+\dots+d_m}H(P)$, vì $\binom{i_h}{j_h} \leq 2^{i_h} \leq 2^{d_h}$ và không có hai đơn thức nào của $P$ cho cùng một đơn thức của $\partial_JP$.

Các đạo hàm thông thường sẽ cho thêm các thừa số $j_1!\cdots j_m!$, và không cận nào có dạng $c^{d_1+\dots+d_m}$ chặn được chúng.

## Chỉ số

::: definition def:drot-index (Chỉ số trong nhiều biến)
Cho $d = (d_1, \dots, d_m)$ với các số thực $d_h > 0$, và cho $\beta \in K^m$. *Chỉ số* của một đa thức $P \neq 0$ trong $K[x_1, \dots, x_m]$ tại $\beta$ với các trọng số $1/d_1, \dots, 1/d_m$ là
$$ i_{(d;\beta)}(P) = \min\Bigl\{\frac{j_1}{d_1} + \dots + \frac{j_m}{d_m} : \partial_JP(\beta) \neq 0\Bigr\} . $$ {#eq:drot-index}
Chỉ số của đa thức $0$ là $\infty$. Nếu $d$ và $\beta$ cố định, ta viết $\operatorname{ind}P$.
:::

Với $m = 2$, đây là [[index-of-polynomial|chỉ số]] của @def:dsie-index. Ta gọi $j_1/d_1 + \dots + j_m/d_m$ là *trọng số* của $J$. Vậy chỉ số là trọng số nhỏ nhất của một hệ số Taylor khác không, và nó bằng $0$ khi và chỉ khi $P(\beta) \neq 0$. Một chỉ số lớn cho biết $P$ nhỏ ở gần $\beta$. Nếu $\lvert x_h - \beta_h\rvert \leq \delta^{1/d_h}$ với mọi $h$ và $0 < \delta < 1$, thì một hạng tử có trọng số $w$ trong @eq:drot-taylor không quá $\lvert\partial_JP(\beta)\rvert\,\delta^w$.

::: example ex:drot-index-box (Mặt phẳng trong hộp)
Cho $m = 3$, $d = (6, 4, 3)$ và $\beta = (0, 0, 0)$. Một đa thức có các bậc không quá $6$, $4$ và $3$ có $7 \cdot 5 \cdot 4 = 140$ hệ số, mỗi điểm $J$ của hộp ứng với một hệ số. Để $\operatorname{ind}P \geq t$, các hệ số với $\frac{j_1}6 + \frac{j_2}4 + \frac{j_3}3 < t$ phải bằng không. Với $t = 1$, đó là $27$ điểm dưới một mặt phẳng đi qua $(6, 0, 0)$, $(0, 4, 0)$ và $(0, 0, 3)$. Với $t = \frac32$, mức ở giữa, đó là $66$ điểm. Phía trên mặt phẳng ứng với mức đó cũng có $66$ điểm, và $8$ điểm thuộc mặt phẳng.
:::

@fig:drot-index cho thấy hộp và mặt phẳng với $t = 1$. Mục 8.3 chứng tỏ rằng với $m$ lớn, một mặt phẳng thấp hơn mức giữa một chút chỉ cắt ra một phần nhỏ.

::: figure fig:drot-index {fig=t8-drot-index width=0.8}
Hộp $0 \leq j_1 \leq 6$, $0 \leq j_2 \leq 4$, $0 \leq j_3 \leq 3$ với $140$ điểm, và mặt phẳng $\frac{j_1}6 + \frac{j_2}4 + \frac{j_3}3 = 1$. Dưới mặt phẳng có $27$ điểm, và chúng là các điểm rỗng.
:::

## Các quy tắc

::: proposition prop:drot-index-rules (Các quy tắc cho chỉ số) {lean="none: Mathlib does not have this index"}
Cho $d$ và $\beta$ cố định, và cho $P, Q \in K[x_1, \dots, x_m]$. Ta dùng $t + \infty = \infty$.

1. $\operatorname{ind}(P + Q) \geq \min(\operatorname{ind}P, \operatorname{ind}Q)$.
2. $\operatorname{ind}(PQ) = \operatorname{ind}P + \operatorname{ind}Q$.
3. $\operatorname{ind}(\partial_JP) \geq \operatorname{ind}P - \frac{j_1}{d_1} - \dots - \frac{j_m}{d_m}$.
4. Nếu $P \neq 0$ có bậc không quá $d_h$ theo $x_h$ với mỗi $h$, thì $\operatorname{ind}P \leq m$.
:::

::: proof
Các quy tắc 1 đến 3 là @prop:dsie-index-rules với $m = 2$, và chứng minh ở đó dùng được cho mỗi $m$ với một thay đổi. Trong quy tắc 2, giữa các số mũ có trọng số nhỏ nhất, ta lấy số mũ nhỏ nhất theo thứ tự từ điển. Thứ tự này là toàn phần. Nếu $e' \geq e_1$ và $e'' \geq e_2$ với $e' + e'' = e_1 + e_2$, thì $e' = e_1$ và $e'' = e_2$. Vậy hệ số của $PQ$ tại $e_1 + e_2$ là một tích duy nhất của các hệ số khác không, như trước.

Với quy tắc 4, ta có thể lấy $\beta = 0$, vì $P(x + \beta)$ có cùng các bậc. Gọi $J$ là số mũ lớn nhất của một đơn thức của $P$ theo thứ tự từ điển. Nếu $\partial_Jx^I \neq 0$ với một đơn thức $x^I$ của $P$, thì $I \geq J$ theo từng tọa độ. Vậy $I \geq J$ theo thứ tự từ điển, và $I = J$. Do đó $\partial_JP$ là một hằng số khác không, tức là hệ số của $x^J$. Trọng số của số mũ này không quá $\frac{d_1}{d_1} + \dots + \frac{d_m}{d_m} = m$.
:::

::: pitfall pit:drot-index-point (Chỉ số phụ thuộc vào điểm và vào các trọng số)
Đa thức $(x - 1)^2(y - 1)$ có chỉ số $2$ tại $(1, 1)$ với $d = (2, 1)$, chỉ số $3$ với $d = (1, 1)$, và chỉ số $1$ với $d = (3, 3)$ (@exr:drot-index-example). Tại $(1, 2)$, nó có chỉ số $\frac2{d_1}$.
:::

::: check chk:drot-index
1. Tìm chỉ số của $x_1x_2x_3 - 1$ tại $(1, 1, 1)$ với $d = (1, 1, 1)$.
2. Cho $P$ có bậc không quá $d_h$ theo $x_h$. Chỉ số của $\partial_JP$ ít nhất bằng bao nhiêu, nếu $\operatorname{ind}P \geq \frac m2$ và $J = (1, 0, \dots, 0)$?
3. Chứng tỏ rằng $\operatorname{ind}P = m$ là có thể với một $P \neq 0$ có bậc không quá $d_h$ theo $x_h$.
:::

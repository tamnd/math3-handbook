---
title: "Chỉ số"
source: content/T8-diophantine-approximation/07-siegels-lemma/03-dsie-index.md
source_hash: "9ade6432"
translator: agent
reviewed_by: ""
---

Với hai biến, cấp của một không điểm phải xử lý $x$ và $y$ khác nhau. Trong chứng minh của Thue, $p_2/q_2$ gần $\alpha$ hơn $p_1/q_1$ rất nhiều, nên một nhân tử $y - \alpha$ có giá trị bằng nhiều nhân tử $x - \alpha$.

Cho $K$ là một trường có đặc số $0$; ở đây, $K = \mathbb{R}$ là đủ. Với $P \in K[x, y]$ và các số nguyên $i, j \geq 0$, đặt
$$ \partial_{ij}P = \frac1{i!\,j!}\,\frac{\partial^{i+j}P}{\partial x^i\,\partial y^j} . $$ {#eq:dsie-divided}
Đây là một *đạo hàm chia* (divided derivative), tức là đạo hàm riêng chia cho các giai thừa. Nó biến $x^ay^b$ thành $\binom ai\binom bjx^{a-i}y^{b-j}$. Vì vậy, các hệ số nguyên vẫn là số nguyên, và chúng lớn lên với một thừa số không quá $2^{a+b}$. Công thức Taylor tại điểm $\beta = (\beta_1, \beta_2)$ là
$$ P = \sum_{i,j}\partial_{ij}P(\beta)\,(x - \beta_1)^i(y - \beta_2)^j . $$ {#eq:dsie-taylor}

::: definition def:dsie-index (Chỉ số)
Cho $d = (d_1, d_2)$ với các số thực $d_1, d_2 > 0$, và cho $\beta \in K^2$. **Chỉ số của một đa thức** $P \neq 0$ tại $\beta$ với các trọng số $1/d_1$ và $1/d_2$ là
$$ i_{(d;\beta)}(P) = \min\Bigl\{\frac i{d_1} + \frac j{d_2} : \partial_{ij}P(\beta) \neq 0\Bigr\} . $$ {#eq:dsie-index}
Chỉ số của đa thức $0$ là $\infty$. Nếu $d$ và $\beta$ cố định, ta viết $\operatorname{ind}P$.
:::

Giá trị nhỏ nhất này tồn tại, vì $P$ có hữu hạn hệ số Taylor và chúng không cùng bằng không. Ta có $\operatorname{ind}P = 0$ khi và chỉ khi $P(\beta) \neq 0$. Với $d_1 = d_2 = 1$, chỉ số là cấp của không điểm.

::: example ex:dsie-index (Hai trọng số)
Cho $P = x^4 - y$ và $\beta = (0, 0)$. Các hệ số khác không ứng với $(4, 0)$ và $(0, 1)$. Với các trọng số $1$ và $1$, chỉ số là $\min(4, 1) = 1$. Với các trọng số $\frac14$ và $1$, mỗi hạng tử được tính là $1$. Với các trọng số $\frac18$ và $1$, chỉ số là $\frac12$, do $x^4$.
:::

## Các quy tắc

::: proposition prop:dsie-index-rules (Các quy tắc cho chỉ số) {lean="none: Mathlib has weighted orders of power series in several variables, but not this index"}
Cho $d$ và $\beta$ cố định, và cho $P, Q \in K[x, y]$. Ta dùng $t + \infty = \infty$.

1. $\operatorname{ind}(P + Q) \geq \min(\operatorname{ind}P, \operatorname{ind}Q)$.
2. $\operatorname{ind}(PQ) = \operatorname{ind}P + \operatorname{ind}Q$.
3. $\operatorname{ind}(\partial_{ij}P) \geq \operatorname{ind}P - \frac i{d_1} - \frac j{d_2}$.
:::

::: proof
Ta có thể lấy $\beta = (0, 0)$, vì một phép tịnh tiến các biến không thay đổi hệ số Taylor nào. Khi đó $P = \sum a_{ij}x^iy^j$ và $Q = \sum b_{ij}x^iy^j$. Gọi $\frac i{d_1} + \frac j{d_2}$ là trọng số của $(i, j)$. Trọng số của một tổng các cặp là tổng các trọng số. Nếu một trong hai đa thức là $0$, thì cả ba quy tắc đều đúng. Vậy ta có thể giả sử $P, Q \neq 0$.

(1) Một hệ số của $P + Q$ chỉ khác không nếu hệ số của $P$ hoặc của $Q$ ở cùng vị trí khác không.

(2) Đặt $s = \operatorname{ind}P$ và $t = \operatorname{ind}Q$. Hệ số của $PQ$ tại một cặp $e$ là tổng các tích $a_{e'}b_{e''}$ với $e' + e'' = e$. Nếu nó khác không, thì có một tích khác không, và trọng số của $e$ ít nhất là $s + t$. Vậy $\operatorname{ind}(PQ) \geq s + t$.

Với bất đẳng thức còn lại, gọi $e_1$ là cặp có trọng số $s$ với $a_{e_1} \neq 0$ và tọa độ thứ nhất nhỏ nhất. Cặp này là duy nhất, vì trọng số và tọa độ thứ nhất xác định một cặp. Chọn $e_2$ cho $Q$ và $t$ theo cùng cách. Cho $e' + e'' = e_1 + e_2$ với $a_{e'}b_{e''} \neq 0$. Các trọng số của $e'$ và $e''$ ít nhất là $s$ và $t$, và có tổng $s + t$, nên chúng là $s$ và $t$. Khi đó, các tọa độ thứ nhất ít nhất bằng các tọa độ thứ nhất của $e_1$ và $e_2$, và có cùng tổng. Vậy $e' = e_1$ và $e'' = e_2$, và hệ số của $PQ$ tại $e_1 + e_2$ là $a_{e_1}b_{e_2} \neq 0$.

(3) Hệ số của $\partial_{ij}P$ tại $(u, v)$ là $\binom{u+i}i\binom{v+j}ja_{u+i,v+j}$. Nếu nó khác không, thì trọng số của $(u + i, v + j)$ ít nhất là $\operatorname{ind}P$. Vậy trọng số của $(u, v)$ ít nhất là $\operatorname{ind}P - \frac i{d_1} - \frac j{d_2}$.
:::

Trong quy tắc 1 và quy tắc 3, bất đẳng thức có thể là ngặt. Với $d = (1, 2)$, các đa thức $x + y$ và $-y$ có chỉ số $\frac12$, và tổng $x$ của chúng có chỉ số $1$. Với $d = (1, 1)$, chỉ số của $x + y^3$ là $1$, và $\partial_{01}(x + y^3) = 3y^2$ có chỉ số $2$.

## Tam giác

Một chỉ số lớn tại một điểm là một danh sách các điều kiện tuyến tính trên các hệ số của $P$: mỗi $\partial_{ij}P(\beta)$ với $\frac i{d_1} + \frac j{d_2} < t$ phải bằng không. Trong mặt phẳng của các cặp $(i, j)$, các điều kiện này lấp đầy một tam giác với các đỉnh $(0, 0)$, $(td_1, 0)$ và $(0, td_2)$. Nếu $P$ có bậc không quá $d_1$ và $d_2$, thì mọi cặp nằm trong một hình chữ nhật có diện tích $d_1d_2$. Với $t \leq 1$, tam giác có diện tích $\frac{t^2}2d_1d_2$. Vậy một chỉ số ít nhất $t$ tốn một phần khoảng $\frac{t^2}2$ của tất cả các hệ số. Trong @fig:dsie-newton-triangle, đó là $25$ trong $77$ cặp.

::: figure fig:dsie-newton-triangle {fig=t8-dsie-newton-triangle width=0.8}
Đây là $77$ đơn thức có bậc không quá $10$ theo $x$ và không quá $6$ theo $y$, tại điểm $(0, 0)$ với $d = (10, 6)$. Một chỉ số ít nhất $\frac45$ loại bỏ $25$ đơn thức ứng với các điểm rỗng, có $\frac i{10} + \frac j6 < \frac45$. Các đơn thức ứng với các điểm đặc có thể ở lại.
:::

Đa thức của Thue dùng một hình dạng khác. Nó có bậc $1$ theo $y$, và $P(x, \alpha)$ có không điểm cấp $m$ tại $\alpha$. Lấy $\beta = (\alpha, \alpha)$ và $d = (m, 1)$. Khi đó
$$ P(x, y) = P_0(x) - yP_1(x) = P(x, \alpha) - (y - \alpha)P_1(x) . $$ {#eq:dsie-split}
Phần thứ nhất có các hạng tử $(x - \alpha)^i$ với $i \geq m$, và mỗi hạng tử của phần thứ hai có một nhân tử $y - \alpha$. Vậy chỉ số của $P$ tại $(\alpha, \alpha)$ ít nhất là $1$. Theo quy tắc 3, đạo hàm $\partial_{j0}P$ có chỉ số ít nhất $1 - \frac jm$. Sự mất mát này là cái giá cho bước 3 trong kế hoạch của Thue.

::: check chk:dsie-index
1. Tính chỉ số của $x^2y + y^3$ tại $(0, 0)$ với $d = (1, 1)$ và với $d = (2, 1)$.
2. Chỉ số của $(x - 1)^2(y - 2)^5$ tại $(1, 2)$ và tại $(1, 1)$ là gì, với $d = (4, 10)$?
3. Cho $\operatorname{ind}P \neq \operatorname{ind}Q$. Chứng tỏ rằng quy tắc 1 là một đẳng thức.
:::

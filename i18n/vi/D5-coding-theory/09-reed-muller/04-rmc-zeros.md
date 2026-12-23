---
title: "Nghiệm của đa thức"
source: content/D5-coding-theory/09-reed-muller/04-rmc-zeros.md
source_hash: "0fee8f2e"
translator: agent
reviewed_by: ""
---

Khoảng cách $2^{m-r}$ là một sự kiện về đa thức: một đa thức rút gọn khác không có bậc nhỏ không thể bằng 0 tại quá nhiều điểm. Bây giờ ta chứng minh điều đó mà không dùng mã, cho mọi trường, rồi cho phép bậc cao hơn theo mỗi biến.

## Các điểm có tọa độ 0 và 1

::: proposition prop:rmc-zeros (Các giá trị khác không trên khối lập phương) {lean="none: chứng minh dùng quy nạp theo số biến của một đa thức đa tuyến tính; chứng minh dài"}
Cho $0 \le r \le m$, và cho $F$ là một trường. Cho $f \ne 0$ là một đa thức trên $F$ theo $m$ biến, có bậc nhiều nhất là 1 theo mỗi biến và bậc toàn phần nhiều nhất là $r$. Khi đó $f$ khác không tại ít nhất $2^{m-r}$ điểm của $\{0, 1\}^m$.
:::

::: proof
Ta quy nạp theo $m$. Với $m = 0$, đa thức là một hằng số khác không, và có một điểm. Cho $m \ge 1$ và viết $f = g + x_m h$ như trong @eq:rmc-split. Các giá trị của $f$ là các giá trị của $g$ tại các điểm có $x_m = 0$, và các giá trị của $g + h$ tại các điểm có $x_m = 1$. Hai đa thức $g$ và $g + h$ không cùng bằng 0.

Xét $r = m$. Một trong hai đa thức $g$ và $g + h$ khác không, có bậc nhiều nhất là $m - 1$ theo $m - 1$ biến. Theo giả thiết quy nạp, nó khác không tại ít nhất một điểm. Đó là điều cần chứng minh.

Xét $r \le m - 1$. Nếu $g$ và $g + h$ đều khác không thì mỗi đa thức có bậc nhiều nhất là $r$, nên mỗi đa thức khác không tại ít nhất $2^{m-1-r}$ điểm. Cộng lại ta được $2^{m-r}$. Nếu đúng một trong hai đa thức bằng 0 thì đa thức còn lại là $h$ hoặc $-h$. Vậy $h \ne 0$, điều này đòi hỏi $r \ge 1$, và $h$ có bậc nhiều nhất là $r - 1$. Khi đó $h$ khác không tại ít nhất $2^{(m-1) - (r-1)} = 2^{m-r}$ điểm.
:::

Đơn thức $x_1 x_2 \cdots x_r$ cho thấy cận này là chặt với mọi trường. Trên $\mathbb{F}_2$, mệnh đề này là một chứng minh thứ hai của @thm:rmc-distance.

## Mọi điểm của một trường lớn hơn

::: proposition prop:rmc-zeros-q (Nghiệm trên $\mathbb{F}_q$)
Cho $m \ge 1$, và cho $f \ne 0$ là một đa thức trên $\mathbb{F}_q$ theo $m$ biến, có bậc toàn phần $d$. Khi đó $f$ có nhiều nhất $d q^{m-1}$ nghiệm trong $\mathbb{F}_q^m$.
:::

::: proof
Ta quy nạp theo $m$. Với $m = 1$, một đa thức bậc $d$ có nhiều nhất $d$ nghiệm (@thm:pring-roots). Cho $m \ge 2$ và sắp xếp $f$ theo các lũy thừa của biến cuối:
$$ f = h_0 + h_1 x_m + \dots + h_t x_m^t , \qquad h_t \ne 0 , $$
với các đa thức $h_j$ theo $x_1, \dots, x_{m-1}$. Khi đó $\deg h_t \le d - t$.

Cố định một điểm $x' \in \mathbb{F}_q^{m-1}$ và đếm các nghiệm $(x', x_m)$. Nếu $h_t(x') = 0$ thì có nhiều nhất $q$ nghiệm như vậy. Theo giả thiết quy nạp, điều này xảy ra với nhiều nhất $(d - t) q^{m-2}$ điểm $x'$. Nếu $h_t(x') \ne 0$ thì $f(x', x_m)$ là một đa thức bậc $t$ theo $x_m$, nên nó có nhiều nhất $t$ nghiệm. Có nhiều nhất $q^{m-1}$ điểm như vậy. Tổng cộng có nhiều nhất $(d - t) q^{m-2} \cdot q + t q^{m-1} = d q^{m-1}$ nghiệm.
:::

::: lean prop:rmc-zeros-q
:::

Với $d \le q$, cận này là chặt. Lấy $d$ phần tử khác nhau $\alpha_1, \dots, \alpha_d$ của $\mathbb{F}_q$ và đa thức $(x_1 - \alpha_1) \cdots (x_1 - \alpha_d)$. Với $d \ge q$, cận này không cho thông tin gì, vì chỉ có $q^m$ điểm. Hơn nữa khi đó một đa thức khác không có thể triệt tiêu ở mọi nơi, như đa thức $x_1^q - x_1$.

::: example ex:rmc-two-bounds (Đặt hai cận cạnh nhau)
Cho $f = x_1 x_2 + x_3 x_4$, với $m = 4$ và bậc toàn phần 2. Theo @prop:rmc-zeros, trên mọi trường, nó khác không tại ít nhất 4 điểm của $\{0, 1\}^4$. Trên $\mathbb{R}$, giá trị bằng 0 chỉ khi cả hai tích bằng 0, và có $16 - 9 = 7$ điểm còn lại. Trên $\mathbb{F}_2$, điểm $(1, 1, 1, 1)$ cũng là một nghiệm, và còn lại 6 điểm. Trên $\mathbb{F}_5$, nó có nhiều nhất $2 \cdot 5^3 = 250$ nghiệm trong tổng số 625 điểm, theo @prop:rmc-zeros-q.
:::

## Mã trên các trường lớn hơn

Định nghĩa của $\operatorname{RM}(r, m)$ vẫn có nghĩa trên $\mathbb{F}_q$. Ta có $x^q = x$ với mọi $x \in \mathbb{F}_q$, nên có thể hạ mỗi số mũ xuống nhiều nhất là $q - 1$. Các đa thức rút gọn khác nhau cho các hàm khác nhau (@exr:rmc-dim-q). Mã Reed-Muller tổng quát bậc $r$ gồm các từ $(f(x))_{x \in \mathbb{F}_q^m}$ với mọi đa thức $f$ có bậc toàn phần nhiều nhất là $r$. Độ dài của nó là $q^m$. Với $q = 2$, nó là $\operatorname{RM}(r, m)$. Với $m = 1$ và $r \le q - 1$, nó là mã Reed-Solomon $\operatorname{RS}_q[q, r + 1]$ của Chương 7.

::: proposition prop:rmc-grm (Khoảng cách của các mã tổng quát) {lean="none: Mathlib không có định lý của Kasami, Lin và Peterson về các mã tổng quát; chứng minh dài"}
Cho $m \ge 1$ và $0 \le r < m(q - 1)$. Viết $r = a(q - 1) + b$ với các số nguyên $a \ge 0$ và $0 \le b < q - 1$. Khi đó mã Reed-Muller tổng quát bậc $r$ trên $\mathbb{F}_q$ theo $m$ biến có khoảng cách tối thiểu
$$ d = (q - b) \, q^{m - a - 1} . $$ {#eq:rmc-grm}
:::

Kết quả này thuộc về Kasami, Lin và Peterson [@kasami1968], và [@ghorpade2024, Section 2] phát biểu nó cùng với lịch sử của nó. Với $r = m(q - 1)$, mọi hàm đều xuất hiện, và khoảng cách bằng 1.

Với $r \le q - 2$ ta có $a = 0$ và $b = r$, và công thức suy ra từ @prop:rmc-zeros-q cùng trường hợp dấu bằng của nó. Với $q = 2$ ta có $b = 0$ và $a = r$, và công thức cho $2^{m-r}$. Chương trình của chương này đã thử mọi đa thức trong tám trường hợp nhỏ với $q = 2, 3, 4, 5$, và lần nào công thức cũng đúng. Chẳng hạn, các mã với $q = 3$, $m = 2$ và $r = 1, 2, 3$ có các khoảng cách 6, 3 và 2.

## Một phép thử ngẫu nhiên cho đa thức 0 {#sec:rmc-link-d3 link=D3}

Lấy một điểm ngẫu nhiên của $\mathbb{F}_q^m$. Theo @prop:rmc-zeros-q, một đa thức khác không bậc $d$ bằng 0 tại điểm đó với xác suất nhiều nhất là $d/q$. D3 chứng minh điều này cho mọi tập giá trị hữu hạn, dưới tên [[schwartz-zippel-lemma|bổ đề Schwartz-Zippel]] (@thm:gmx-schwartz-zippel). Nó dùng bổ đề này để kiểm tra một đồ thị có cặp ghép hoàn hảo hay không.

::: check chk:rmc-zeros
1. Một đa thức khác không trên $\mathbb{F}_7$ theo hai biến có bậc toàn phần 3. @prop:rmc-zeros-q nói gì về các nghiệm của nó?
2. Tìm khoảng cách của mã Reed-Muller tổng quát bậc 4 theo hai biến trên $\mathbb{F}_4$.
3. Vì sao @prop:rmc-zeros cần bậc nhiều nhất là 1 theo mỗi biến?
:::

---
title: q-số nguyên và q-giai thừa
source: content/D2-combinatorics/04-q-analogues/01-qan-integers.md
source_hash: "79e50fb7"
translator: agent
reviewed_by: ""
---

Nhiều phép đếm trong tổ hợp là giá trị của các đa thức tại $q = 1$. Số $n!$ các hoán vị của $[n]$ là giá trị tại $q = 1$ của đa thức nghịch thế ở Chương 3. Đa thức đó mang nhiều thông tin hơn $n!$: các hệ số của nó cho số hoán vị có mỗi số nghịch thế. Mục này đặt tên cho các khối dựng nên những đa thức như vậy.

## Các q-tương tự

Một **q-tương tự** của một số, một công thức hay một định lý là một mệnh đề về các đa thức hoặc chuỗi lũy thừa theo một biến $q$ cho lại mệnh đề ban đầu tại $q = 1$. Không có một quy tắc duy nhất nào sinh ra $q$-tương tự của một mệnh đề cho trước. Một $q$-tương tự tốt có ý nghĩa riêng của nó: các hệ số của nó đếm một thứ gì đó, hoặc giá trị của nó tại một số nguyên tố đếm các đối tượng trên một trường hữu hạn. Các $q$-tương tự của chương này có cả hai ý nghĩa.

Ví dụ đầu tiên là $q$-tương tự của một số nguyên.

::: definition def:qan-q-integer (q-số nguyên)
Với một số nguyên $n \ge 0$, **q-số nguyên** $[n]_q$ là đa thức
$$ [n]_q = 1 + q + q^2 + \dots + q^{n-1} , $$ {#eq:qan-q-integer}
với $[0]_q = 0$.
:::

::: lean def:qan-q-integer
:::

Vậy $[1]_q = 1$, $[2]_q = 1 + q$ và $[3]_q = 1 + q + q^2$. Tại $q = 1$ mỗi số hạng trong $n$ số hạng bằng 1, nên $[n]_1 = n$. Với $q \ne 1$ tổng của cấp số nhân cho
$$ [n]_q = \frac{1 - q^n}{1 - q} = \frac{q^n - 1}{q - 1} . $$ {#eq:qan-q-integer-quotient}
Thương có dạng $0/0$ tại $q = 1$, còn tổng @eq:qan-q-integer không gặp vấn đề gì ở đó. Vì vậy ta định nghĩa $[n]_q$ bằng tổng và dùng thương khi $q \ne 1$.

Các $q$-số nguyên không cộng như các số nguyên. Quy tắc $m + n = (m + n)$ trở thành
$$ [m + n]_q = [m]_q + q^m [n]_q , $$ {#eq:qan-q-add}
vì $m$ số hạng đầu của $[m + n]_q$ tạo thành $[m]_q$ và $n$ số hạng cuối là $q^m (1 + q + \dots + q^{n-1})$. Ta dùng quy tắc này nhiều lần. Một quy tắc nhân cũng đúng: $[mn]_q = [m]_q \, [n]_{q^m}$, theo @exr:qan-small-factorials.

Tại $q = 2$ thương @eq:qan-q-integer-quotient bằng $2^n - 1$, và tại một số nguyên tố $p$ nó bằng $(p^n - 1)/(p - 1)$. @sec:qan-subspaces chứng minh rằng đây là số đường thẳng đi qua gốc trong một không gian số chiều $n$ trên trường có $p$ phần tử.

## Các q-giai thừa

::: definition def:qan-q-factorial (q-giai thừa)
Với một số nguyên $n \ge 0$, **q-giai thừa** là tích
$$ [n]_q! = [1]_q \, [2]_q \cdots [n]_q , $$ {#eq:qan-q-factorial}
với $[0]_q! = 1$.
:::

::: lean def:qan-q-factorial
:::

Các giá trị đầu tiên là
$$ [2]_q! = 1 + q, \qquad [3]_q! = (1 + q)(1 + q + q^2) = 1 + 2q + 2q^2 + q^3 , $$
và $[4]_q! = 1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$. Tại $q = 1$ mỗi thừa số $[j]_1$ bằng $j$, nên $[n]_1! = n!$. Bậc của $[n]_q!$ là $0 + 1 + \dots + (n - 1) = \binom{n}{2}$, và tổng các hệ số của nó bằng $n!$.

Đây là các đa thức của @thm:pst-inversion-gf. Tích $(1)(1 + q) \cdots (1 + q + \dots + q^{n-1})$ của định lý đó theo định nghĩa là $[n]_q!$, nên
$$ [n]_q! = \sum_{w \in S_n} q^{\operatorname{inv}(w)} . $$ {#eq:qan-factorial-inversions}
Hệ số của $q^i$ trong $[n]_q!$ là số hoán vị của $[n]$ có $i$ nghịch thế. Với $n = 4$ các hệ số $1, 3, 5, 6, 5, 3, 1$ là kích thước các hàng của @fig:pst-opening. Giai thừa đếm các cách sắp thứ tự, và $q$-giai thừa đếm các cách sắp thứ tự theo số nghịch thế của chúng.

Dạng thương @eq:qan-q-integer-quotient cho một công thức thứ hai khi $q \ne 1$:
$$ [n]_q! = \frac{(1 - q)(1 - q^2) \cdots (1 - q^n)}{(1 - q)^n} . $$ {#eq:qan-factorial-quotient}
Tử số xuất hiện trong các hàm sinh của phân hoạch ở Chương 7 của D1. @sec:qan-binomial-theorem dùng mối liên hệ này.

## Giá trị tại q = 1

Mỗi $q$-tương tự trong chương này là một đa thức theo $q$ với hệ số nguyên. Giá trị của nó tại $q = 1$ là tổng các hệ số. Vậy một mệnh đề nói rằng các hệ số đếm một họ đối tượng theo một trọng số nào đó cho, tại $q = 1$, một mệnh đề nói rằng cả họ có một kích thước cho trước. Bạn có thể xem mỗi định lý của chương như một sự làm mịn của một phép đếm cổ điển: phép đếm cổ điển cộng các hệ số lại, còn $q$-tương tự giữ chúng tách riêng.

Giá trị tại $q = 1$ của một thương cần cẩn thận. Biểu thức $[n]_q! / [k]_q!$ là một đa thức theo $q$, tức tích $[k + 1]_q \cdots [n]_q$, và giá trị của nó tại $q = 1$ là $n!/k!$. Nhưng biểu thức @eq:qan-factorial-quotient có dạng $0/0$ tại $q = 1$. Ta luôn làm việc với đa thức và thay $q = 1$ vào nó, không bao giờ thay vào một thương của hai đa thức cùng triệt tiêu tại $q = 1$.

::: check chk:qan-integers
1. Khai triển $[5]_q!$ và kiểm tra rằng tổng các hệ số của nó bằng $120$.
2. Kiểm tra @eq:qan-q-add với $m = 2$ và $n = 3$.
3. Tính $[3]_q$ tại $q = 2$, $3$ và $5$.
:::

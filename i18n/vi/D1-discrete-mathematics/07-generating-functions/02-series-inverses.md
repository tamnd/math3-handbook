---
title: Chuỗi hình học và các họ hàng của nó
source: content/D1-discrete-mathematics/07-generating-functions/02-series-inverses.md
source_hash: "94a32487"
translator: agent
reviewed_by: ""
---

Phần lớn các hàm sinh trong chương này là các phân thức như $\frac{1}{1 - 2x}$ hoặc $\frac{x}{1 - x - x^2}$. Mục này nói rõ một phân thức của các chuỗi lũy thừa hình thức nghĩa là gì, và cho chuỗi của các phân thức đơn giản nhất. Chúng đến từ một đẳng thức.

## Chuỗi hình học

::: theorem thm:geometric-series-formal (Chuỗi hình học hình thức)
Với mỗi số $c$,
$$ (1 - cx) \sum_{n \ge 0} c^n x^n = 1 . $$
Đặc biệt $(1 - x)(1 + x + x^2 + \dots) = 1$.
:::

::: proof
Theo @eq:gf-convolution với $a_0 = 1$, $a_1 = -c$ và $a_k = 0$ với $k \ge 2$, hệ số của $x^n$ trong tích là $c^n - c \cdot c^{n-1} = 0$ với $n \ge 1$, và là $1$ với $n = 0$.
:::

::: lean thm:geometric-series-formal
:::

Với các tổng hữu hạn, đây là công thức phổ thông $(1 - c)(1 + c + \dots + c^{n-1}) = 1 - c^n$. Trong thế giới hình thức, số hạng $c^n x^n$ dời lên các lũy thừa ngày càng cao của $x$ và không xuất hiện trong bất kỳ hệ số cố định nào, nên vế phải đúng bằng 1.

## Nghịch đảo

Một chuỗi $B(x)$ với $A(x) B(x) = 1$ là một nghịch đảo của $A(x)$. Theo @thm:geometric-series-formal, $\sum c^n x^n$ là một nghịch đảo của $1 - cx$. Chuỗi $x$ không có nghịch đảo, vì hệ số tự do của $x B(x)$ bằng 0 với mọi $B(x)$.

::: proposition prop:gf-inverse (Chuỗi nào có nghịch đảo)
Một chuỗi lũy thừa hình thức $A(x) = \sum a_n x^n$ có nghịch đảo khi và chỉ khi $a_0 \ne 0$. Khi đó nghịch đảo là duy nhất. Các hệ số của nó là $b_0 = 1/a_0$ và, với $n \ge 1$,
$$ b_n = -\frac{1}{a_0} \sum_{k=1}^{n} a_k b_{n-k} . $$ {#eq:gf-inverse}
:::

::: proof
Hệ số tự do của $A(x) B(x)$ là $a_0 b_0$, nên một nghịch đảo cần $a_0 b_0 = 1$, và $a_0 \ne 0$. Cho $a_0 \ne 0$. Phương trình $A(x) B(x) = 1$ nói rằng $a_0 b_0 = 1$ và $\sum_{k=0}^{n} a_k b_{n-k} = 0$ với $n \ge 1$. Phương trình thứ hai là $a_0 b_n = -\sum_{k=1}^n a_k b_{n-k}$. Vậy các phương trình xác định $b_0, b_1, b_2, \dots$ lần lượt từng số, như trong @eq:gf-inverse, và chuỗi tạo từ các số này là một nghịch đảo. Nếu $B$ và $B^*$ là hai nghịch đảo thì $B = B (A B^*) = (B A) B^* = B^*$ theo @prop:convolution-product.
:::

::: lean prop:gf-inverse
:::

Ta viết nghịch đảo là $\frac{1}{A(x)}$, và viết $\frac{B(x)}{A(x)}$ cho $B(x) \cdot \frac{1}{A(x)}$. Với ký hiệu này, các phân thức của chuỗi lũy thừa hình thức tuân theo các quy tắc của phân số, miễn là mỗi mẫu số có hệ số tự do khác 0. Chẳng hạn $\frac{1}{A(x) B(x)} = \frac{1}{A(x)} \cdot \frac{1}{B(x)}$, vì tích của vế phải với $A(x) B(x)$ bằng 1. Chuỗi hình học bây giờ có dạng
$$ \frac{1}{1 - cx} = \sum_{n \ge 0} c^n x^n . $$ {#eq:gf-geometric}

## Hai phép thế

Cho $A(x) = \sum a_n x^n$. Với một số $c$, chuỗi $A(cx) = \sum a_n c^n x^n$ nhân hệ số của $x^n$ với $c^n$. Với một số nguyên $m \ge 1$, chuỗi $A(x^m) = \sum a_n x^{mn}$ dời hệ số của $x^n$ tới $x^{mn}$ và có các số 0 ở giữa. Cả hai phép thế đều bảo toàn tổng và tích: với $x \mapsto cx$, hệ số của $x^n$ trong $A(cx) B(cx)$ là $\sum_k a_k c^k b_{n-k} c^{n-k} = c^n \sum_k a_k b_{n-k}$, và với $x \mapsto x^m$, tích các số hạng giữ số mũ của chúng tương ứng với nhau. Vậy chúng cũng bảo toàn nghịch đảo. Từ $\frac{1}{1 - x} = \sum x^n$ ta được
$$ \frac{1}{1 + x} = \sum_{n \ge 0} (-1)^n x^n , \qquad \frac{1}{1 - x^m} = \sum_{n \ge 0} x^{mn} = 1 + x^m + x^{2m} + \dots . $$

::: pitfall pit:gf-substitute
Không phải phép thế nào cũng có nghĩa. Biểu thức $\sum_{n \ge 0} (1 + x)^n$ không phải là một chuỗi lũy thừa hình thức: hệ số tự do của nó sẽ là $1 + 1 + 1 + \dots$, một tổng vô hạn số hạng. Có thể thay một chuỗi $B(x)$ vào chỗ $x$ trong $\sum a_n x^n$ chỉ khi $B$ có hệ số tự do bằng 0. Khi đó $B(x)^n$ không có số hạng nào dưới $x^n$, và mỗi hệ số của $\sum a_n B(x)^n$ là một tổng hữu hạn.
:::

## Lũy thừa của chuỗi hình học

Tích của $k$ chuỗi hình học đếm số cách chọn $k$ số $e_1, \dots, e_k \ge 0$ với một tổng cho trước.

::: proposition prop:gf-negative-powers (Lũy thừa của $1/(1 - x)$)
Với mỗi số nguyên $k \ge 1$ và mỗi số $c$,
$$ \frac{1}{(1 - cx)^k} = \sum_{n \ge 0} \binom{n + k - 1}{k - 1} c^n x^n . $$ {#eq:gf-negative-powers}
:::

::: proof
Trước hết lấy $c = 1$. Theo @prop:convolution-product, hệ số của $x^n$ trong tích của $k$ bản sao của $\sum_{e \ge 0} x^e$ là số các bộ $(e_1, \dots, e_k)$ số nguyên $e_i \ge 0$ với $e_1 + \dots + e_k = n$. Theo sao và vạch (@thm:stars-and-bars), số này là $\binom{n + k - 1}{k - 1}$. Với $c$ tổng quát, thay $cx$ vào chỗ $x$.
:::

::: lean prop:gf-negative-powers
:::

Với $k = 2$, công thức có dạng $\frac{1}{(1 - x)^2} = \sum (n + 1) x^n$. Đạo hàm cho cùng kết quả: theo @prop:gf-derivative, đạo hàm của $(1 - x) \cdot \frac{1}{1 - x} = 1$ là $-\frac{1}{1 - x} + (1 - x) \bigl( \frac{1}{1 - x} \bigr)' = 0$, nên $\bigl( \frac{1}{1 - x} \bigr)' = \frac{1}{(1 - x)^2}$, và đạo hàm của $\sum x^n$ là $\sum (n + 1) x^n$.

## Một bảng các chuỗi

Chuỗi hình học, các phép thế, phép dịch bởi $x^m$ và đạo hàm cho chuỗi của nhiều phân thức. Một số trong đó xuất hiện lặp đi lặp lại.

| Dãy $a_n$ | Hàm sinh $\sum a_n x^n$ |
| --- | --- |
| $1$ | $\frac{1}{1 - x}$ |
| $c^n$ | $\frac{1}{1 - cx}$ |
| $1$ nếu $m$ chia hết $n$, ngược lại $0$ | $\frac{1}{1 - x^m}$ |
| $n + 1$ | $\frac{1}{(1 - x)^2}$ |
| $n$ | $\frac{x}{(1 - x)^2}$ |
| $\binom{n + k - 1}{k - 1}$ | $\frac{1}{(1 - x)^k}$ |
| $\binom{m}{n}$ | $(1 + x)^m$ |
| $a_0 + a_1 + \dots + a_n$ | $\frac{A(x)}{1 - x}$ |

Dòng cuối đúng vì hệ số của $x^n$ trong $A(x) \cdot \sum x^j$ là $\sum_{k \le n} a_k \cdot 1$. Nó biến tổng thành tích, như trong ví dụ tiếp theo.

::: example ex:gf-sum-integers (Tổng $1 + 2 + \dots + n$)
Dãy $a_n = n$ có hàm sinh $\frac{x}{(1 - x)^2}$. Vậy các tổng riêng $s_n = 0 + 1 + \dots + n$ có hàm sinh $\frac{x}{(1 - x)^3}$. Theo @eq:gf-negative-powers với $k = 3$, hệ số của $x^n$ trong nó là hệ số của $x^{n-1}$ trong $\frac{1}{(1 - x)^3}$, tức là $\binom{n + 1}{2} = \frac{n(n + 1)}{2}$. @fig:gf-convolution cho thấy lại cùng các tổng này, với chỉ số dịch đi một.
:::

::: check chk:gf-inverses
1. Tìm bốn hệ số đầu tiên của nghịch đảo của $1 - x - x^2$ theo @eq:gf-inverse.
2. Viết hệ số của $x^n$ trong $\frac{1}{(1 + 2x)^2}$.
3. Trong các chuỗi $2 + x$, $x + x^2$ và $-1$, chuỗi nào có nghịch đảo?
:::

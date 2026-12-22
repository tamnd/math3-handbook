---
title: "Một đường cong không có không gian bao quanh"
source: content/G7-algebraic-varieties/12-spaces-with-functions/01-vspc-opening.md
source_hash: "9e890178"
translator: agent
reviewed_by: ""
---

Còn lại gì của một đường cong xạ ảnh bất khả quy khi ta quên đi không gian bao quanh nó? Các điểm vẫn còn. Các tập đóng vẫn còn: đó là các tập hữu hạn và cả đường cong. Và trên mỗi tập mở, các hàm chính quy vẫn còn. Khẳng định của chương này là như thế đã đủ.

## Đường thẳng, từ hai trang

Gọi $U_0$ và $U_1$ là các mảnh afin $x_0 \ne 0$ và $x_1 \ne 0$ của $\mathbb{P}^1$, với các tọa độ $t = x_1/x_0$ và $s = x_0/x_1$. Mọi điểm của $\mathbb{P}^1$ đều nằm trên một trang, và một điểm với $t \ne 0$ nằm trên cả hai trang, với $s = 1/t$. Một hàm chính quy trên $\mathbb{P}^1$ là một cặp đa thức $f(t)$ và $g(s)$ trùng nhau trên phần giao, nên $f(t) = g(1/t)$. Vế trái không có lũy thừa âm nào của $t$, và vế phải không có lũy thừa dương nào. Vậy cả hai là cùng một hằng số. Ta đã chứng minh điều này trong Chương 3 bằng các dạng của $\mathbb{P}^1$ (@cor:mrat-constant). Lần này hai trang và quy tắc $s = 1/t$ là đủ.

::: example ex:vspc-origins (Hai phép dán của đường thẳng)
Lấy hai bản sao $X_1$ và $X_2$ của $\mathbb{A}^1$ với các tọa độ $t$ và $s$. Trong cả hai bản sao, cho tập mở là đường thẳng bỏ đi gốc của nó.

1. Dán theo $s = 1/t$. Một điểm $t \to 0$ trên trang thứ nhất là một điểm $s \to \infty$ trên trang thứ hai. Hai gốc ở xa nhau, và kết quả là $\mathbb{P}^1$.
2. Dán theo $s = t$. Mỗi điểm $t \ne 0$ nằm trên cả hai trang ở cùng một chỗ, và chỉ hai gốc $o_1$ và $o_2$ là khác nhau. Đây là *đường thẳng có hai gốc*.

Trong không gian thứ hai, các hàm chính quy không tách được $o_1$ khỏi $o_2$. Một hàm gần $o_1$ là một thương $a/b$ của các đa thức với $b(0) \ne 0$. Cũng thương đó là một hàm gần $o_2$ với cùng giá trị.
:::

::: check chk:vspc-opening
1. Dán hai bản sao của $\mathbb{A}^1$ bên ngoài các gốc của chúng theo $s = 2/t$, khi $\operatorname{char} k \ne 2$. Kết quả có đẳng cấu với $\mathbb{P}^1$ không?
2. Những cặp đa thức $f(t)$, $g(s)$ nào trùng nhau trên phần giao, đối với đường thẳng có hai gốc?
3. Tìm một hàm chính quy tại các điểm $t = 0$ và $s = 0$ của $\mathbb{P}^1$ và có các giá trị khác nhau tại đó.
:::

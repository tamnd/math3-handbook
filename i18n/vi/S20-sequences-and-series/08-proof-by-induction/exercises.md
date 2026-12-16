---
title: Bài tập
source: content/S20-sequences-and-series/08-proof-by-induction/exercises.md
source_hash: "ffea05a5"
translator: agent
reviewed_by: ""
---

::: exercise exr:dmn-write {level=1}
Với mỗi mệnh đề, viết đầy đủ $P(1)$, $P(n)$ và $P(n + 1)$. (a) $1 + 5 + 9 + \dots + (4n - 3) = n(2n - 1)$. (b) $7^n - 1$ chia hết cho 6. (c) $3^n \ge 2n + 1$.
:::

::: exercise exr:dmn-three-step {level=1}
Chứng minh bằng quy nạp rằng $1 + 4 + 7 + \dots + (3n - 2) = \frac{n(3n - 1)}{2}$ với mọi số tự nhiên $n \ge 1$.
:::

::: exercise exr:dmn-product {level=1}
Tính $\left(1 + \frac11\right)\left(1 + \frac12\right)\left(1 + \frac13\right)$, đoán một công thức cho tích của $n$ thừa số như vậy, và chứng minh nó bằng quy nạp.
:::

::: exercise exr:dmn-find-error {level=1}
Linh muốn chứng minh $2 + 4 + \dots + 2n = n(n + 1)$. Bước quy nạp của bạn ấy như sau: “$2 + 4 + \dots + 2n + 2(n + 1) = (n + 1)(n + 2)$. Trừ $2(n + 1)$ ở cả hai vế: $2 + 4 + \dots + 2n = (n + 1)(n + 2) - 2(n + 1) = n(n + 1)$, điều này đúng.” Chỗ nào sai? Hãy viết một bước quy nạp đúng.
:::

::: exercise exr:dmn-neighbours {level=2}
Chứng minh rằng $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}$ với mọi $n \ge 1$.
:::

::: exercise exr:dmn-guess-thirds {level=2}
Tính $S_n = \frac1{1 \cdot 4} + \frac1{4 \cdot 7} + \dots + \frac1{(3n - 2)(3n + 1)}$ với $n = 1, 2, 3$. Đoán một công thức, như trong @ex:dmn-guess, và chứng minh nó bằng quy nạp.
:::

::: exercise exr:dmn-six {level=2}
Chứng minh rằng $n^3 + 5n$ chia hết cho 6 với mọi $n \ge 1$. Bạn có thể dùng sự kiện $n(n + 1)$ là số chẵn.
:::

::: exercise exr:dmn-cubes {level=2}
Chứng tỏ rằng $2^n > n^3$ sai với $n = 9$ và đúng với $n = 10$. Chứng minh rằng nó đúng với mọi $n \ge 10$. Dùng $\left(\frac{n + 1}{n}\right)^3 < 2$ với $n \ge 10$.
:::

::: exercise exr:dmn-recursive {level=2}
Một dãy số có $a_1 = 2$ và $a_{n + 1} = 3a_n - 2$ với $n \ge 1$. Tính $a_2, a_3, a_4$. Đoán một công thức dạng $a_n = 3^{n - 1} + c$ và chứng minh nó bằng quy nạp.
:::

::: exercise exr:dmn-fib-bound {level=2}
Chứng minh rằng $F_n < 2^n$ với mọi $n \ge 1$, trong đó $F_n$ là các số Fibonacci. Dùng hai bước cơ sở, $n = 1$ và $n = 2$, và một bước quy nạp từ $n$ và $n + 1$ tới $n + 2$.
:::

::: exercise exr:dmn-lines {level=2}
Vẽ $n$ đường thẳng trong mặt phẳng sao cho không có hai đường nào song song và không có ba đường nào đi qua cùng một điểm. Chứng minh rằng chúng chia mặt phẳng thành $1 + \frac{n(n + 1)}{2}$ miền. Ở bước quy nạp, hãy đếm số đoạn mà các đường thẳng cũ cắt đường thẳng mới.
:::

::: exercise exr:dmn-coins {level=2}
Các đồng xu có mệnh giá 3 và 5. Chứng minh rằng mọi số tiền nguyên từ 8 trở lên đều trả được bằng các đồng xu này. Dùng @thm:dmn-strong với ba bước cơ sở, 8, 9 và 10, và đi từ $n - 2$ tới $n + 1$.
:::

::: exercise exr:dmn-binary {level=3}
Chứng minh rằng mọi số tự nhiên $n \ge 1$ là tổng của các lũy thừa khác nhau của 2, chẳng hạn $13 = 8 + 4 + 1$. Dùng @thm:dmn-strong và lũy thừa lớn nhất của 2 không vượt quá $n$.
:::

::: exercise exr:dmn-fib-add {level=3}
Cho $m \ge 1$ cố định, và cho $F_0 = 0$. Chứng minh rằng $F_{m + n} = F_{m - 1}F_n + F_m F_{n + 1}$ với mọi $n \ge 1$. Trước hết hãy kiểm tra với $m = 3$ và $n = 4$.
:::

::: exercise exr:dmn-all-equal {level=3}
Hãy tìm chỗ sai. “Gọi $P(n)$ là: nếu $a$ và $b$ là các số tự nhiên $\ge 1$ và số lớn hơn trong hai số là $n$, thì $a = b$. $P(1)$ đúng, vì khi đó $a = b = 1$. Giả sử $P(n)$, và cho số lớn hơn trong hai số $a$ và $b$ là $n + 1$. Khi đó số lớn hơn trong hai số $a - 1$ và $b - 1$ là $n$, nên $a - 1 = b - 1$ theo $P(n)$, và $a = b$. Vậy mọi số tự nhiên đều bằng nhau.”
:::

::: exercise exr:dmn-squares-bound {level=3}
Hãy thử chứng minh $1 + \frac14 + \frac19 + \dots + \frac1{n^2} < 2$ bằng quy nạp, và xem vì sao bước quy nạp không thành công. Sau đó chứng minh mệnh đề mạnh hơn $1 + \frac14 + \dots + \frac1{n^2} \le 2 - \frac1n$ với mọi $n \ge 1$.
:::

## Cùng trao đổi

1. Vì sao các quân domino cần cả hai điều kiện? Hãy nghĩ ra một hàng quân domino cho một mệnh đề sai có bước cơ sở đúng, và cho một mệnh đề sai có bước quy nạp đúng.
2. Quy nạp chứng minh một công thức nhưng không tìm ra công thức đó. Các công thức trong chương này đến từ đâu?
3. Trong @exr:dmn-squares-bound, mệnh đề mạnh hơn lại dễ chứng minh hơn mệnh đề yếu hơn. Làm sao điều đó có thể xảy ra?

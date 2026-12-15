---
title: Tích của các chuỗi lũy thừa
source: content/N1-calculus/15-power-series/07-ps-products.md
source_hash: "b83a91ec"
translator: agent
reviewed_by: ""
---

Chương 4 đã bình phương chuỗi hình học và tìm được $\sum (n + 1) x^n = 1/(1 - x)^2$ (@ex:ser-cauchy-geometric), cũng chính là chuỗi đạo hàm trong @sec:ps-termwise. Quy tắc đằng sau là tích Cauchy, và với chuỗi lũy thừa nó đúng bên trong cả hai bán kính.

::: proposition prop:ps-product (Tích của các chuỗi lũy thừa)
Cho $f(x) = \sum a_n x^n$ có bán kính $R_1$ và $g(x) = \sum b_n x^n$ có bán kính $R_2$, và đặt
$$ d_n = \sum_{k=0}^n a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0 . $$
Khi đó $\sum d_n x^n$ hội tụ với $|x| < \min(R_1, R_2)$, có tổng $f(x) g(x)$. Bán kính của nó ít nhất là $\min(R_1, R_2)$.
:::

::: proof
Cho $|x| < \min(R_1, R_2)$. Theo @prop:ps-radius, cả hai chuỗi hội tụ tuyệt đối tại $x$. Tích Cauchy của chúng (@def:cauchy-product) có các số hạng
$$ \sum_{k=0}^n a_k x^k \, b_{n-k} x^{n-k} = d_n x^n , $$
và theo @thm:cauchy-product nó hội tụ, có tổng $f(x) g(x)$. Vì nó hội tụ tại mọi $x$ với $|x| < \min(R_1, R_2)$, bán kính ít nhất bằng giá trị nhỏ nhất này.
:::

::: lean prop:ps-product
:::

::: example ex:ps-product-examples (Các tích)
1. Với $a_n = 1$ và $b_n = (-1)^n$: $d_n = \sum_{k=0}^n (-1)^{n-k}$, bằng 1 khi $n$ chẵn và 0 khi $n$ lẻ. Vậy $\frac{1}{1 - x} \cdot \frac{1}{1 + x} = \sum x^{2n}$, chính là chuỗi hình học cho $\frac{1}{1 - x^2}$, đúng như phải thế.
2. Tích của $\sum x^n$ và $\sum_{n \ge 1} x^n/n$ có $d_n = 1 + \frac12 + \dots + \frac1n$, tổng điều hòa $H_n$, với $n \ge 1$. Vậy $\sum H_n x^n = \frac{1}{1 - x} \sum_{n \ge 1} \frac{x^n}{n}$ với $|x| < 1$. Thừa số thứ hai là $-L(-x) = -\ln(1 - x)$ theo @eq:ps-log-series và Chương 16.
:::

Tại một đầu mút, quy tắc có thể sai: bình phương của $\sum (-1)^n x^n/\sqrt{n + 1}$ phân kỳ tại $x = 1$ (@ex:ser-cauchy-fails).

Tích cũng cho chuỗi của một thương. Giả sử $g(x) = \sum b_n x^n$ có $b_0 \ne 0$, và $1/g$ có một chuỗi $\sum e_n x^n$ ở gần 0. Khi đó tích là chuỗi $1$, nên $b_0 e_0 = 1$ và $\sum_{k=0}^n b_k e_{n-k} = 0$ với $n \ge 1$. Điều này cho các hệ số lần lượt từng cái một:
$$ e_0 = \frac{1}{b_0} , \qquad e_n = -\frac{1}{b_0} \sum_{k=1}^n b_k e_{n-k} \quad (n \ge 1) . $$ {#eq:ps-reciprocal}

::: example ex:ps-fibonacci (Một chuỗi có hệ số Fibonacci)
Tìm một chuỗi lũy thừa cho $1/(1 - x - x^2)$.

Ở đây $b_0 = 1$, $b_1 = b_2 = -1$ và $b_n = 0$ với $n \ge 3$. Theo @eq:ps-reciprocal, $e_0 = 1$, $e_1 = e_0 = 1$, và $e_n = e_{n-1} + e_{n-2}$ với $n \ge 2$. Đây là các số Fibonacci: $e_n = F_{n+1}$, với $1, 1, 2, 3, 5, 8, 13, \dots$.

Ta đã giả sử chuỗi tồn tại, nên phải kiểm tra lại. Bằng quy nạp $F_{n+1} \le 2^n$, nên $\sum F_{n+1} x^n$ hội tụ với $|x| < \frac12$ theo so sánh với $\sum (2|x|)^n$. Đa thức $1 - x - x^2$ có bán kính $\infty$, nên theo @prop:ps-product, với $|x| < \frac12$,
$$ (1 - x - x^2) \sum_{n=0}^\infty F_{n+1} x^n = \sum_{n=0}^\infty (F_{n+1} - F_n - F_{n-1}) x^n = 1 , $$
với $F_0 = F_{-1} = 0$, theo hệ thức truy hồi. Vậy $\sum F_{n+1} x^n = 1/(1 - x - x^2)$ với $|x| < \frac12$. @exr:ps-fibonacci chứng minh rằng bán kính là $(\sqrt 5 - 1)/2 \approx 0.618$, nghiệm của $1 - x - x^2$ gần 0 nhất.
:::

::: remark rem:ps-reciprocal
Nếu $g$ là tổng của một chuỗi lũy thừa với $g(0) \ne 0$ thì $1/g$ là tổng của chuỗi trong @eq:ps-reciprocal ở gần 0. Chứng minh rằng bán kính dương thì chặn các $e_n$ như trong @ex:ps-fibonacci, và dễ hơn với số phức (N5). Vậy tổng, tích, thương và hợp của các hàm giải tích là giải tích tại những nơi chúng xác định.
:::

::: pitfall pit:ps-product-not-termwise
Tích của hai chuỗi lũy thừa không phải là $\sum a_n b_n x^n$. Với $\sum x^n$ nhân với chính nó, chuỗi đó lại là $\sum x^n = \frac{1}{1 - x}$, không phải $\frac{1}{(1 - x)^2}$. Mỗi hệ số $d_n$ của tích gom tất cả các cặp $a_k b_{n-k}$ có tổng các số mũ bằng $n$.
:::

::: check chk:ps-product
1. Tìm bốn hệ số đầu của tích của $\sum x^n$ và $\sum x^{2n}$.
2. Dùng @eq:ps-reciprocal để tìm bốn hệ số đầu của chuỗi của $1/(1 - x + x^2)$.
3. Cho $\sum a_n x^n$ và $\sum b_n x^n$ có bán kính 2 và 3. Có thể nói gì về bán kính của tích của chúng?
:::

---
title: Đa thức với hệ số phức
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/01-polynomials.md
source_hash: "cab8c5ef"
translator: agent
reviewed_by: ""
---

Ở các tập trước, đa thức có hệ số thực, và ta tìm các nghiệm thực. Bây giờ các hệ số và các nghiệm có thể là số phức. Phần lớn các quy tắc vẫn giữ nguyên, và các chứng minh chỉ dùng phép cộng và phép nhân, nên chúng cũng đúng trên $\mathbb{C}$.

::: definition def:fta-polynomial (Đa thức và nghiệm)
Một [đa thức]{.idx} với hệ số phức là một biểu thức
$$ p(z) = a_n z^n + a_{n - 1} z^{n - 1} + \dots + a_1 z + a_0, $$ {#eq:fta-polynomial}
trong đó $a_0, a_1, \dots, a_n$ là các số phức, gọi là các [hệ số]{.idx}. Nếu $a_n \ne 0$ thì số $n$ là [bậc]{.idx} của $p$, và $a_n$ là *hệ số cao nhất* của nó. Một số phức $c$ thỏa mãn $p(c) = 0$ là một [nghiệm]{.idx} của $p$.
:::

::: lean def:fta-polynomial
:::

Một hằng số $a_0 \ne 0$ là một đa thức bậc $0$, và nó không có nghiệm. Đa thức không, với mọi hệ số bằng $0$, không có bậc, và mọi số đều là nghiệm của nó. Trong chương này, “một đa thức bậc $n$” luôn có $a_n \ne 0$.

::: example ex:fta-quadratic
Chương 10 đã giải $z^2 - 2z + (1 - 2i) = 0$ bằng công thức nghiệm của phương trình bậc hai. Các nghiệm là $2 + i$ và $-i$. Kiểm tra nghiệm thứ nhất:
$$ (2 + i)^2 - 2(2 + i) + 1 - 2i = (3 + 4i) - (4 + 2i) + 1 - 2i = 0. $$
Bây giờ nhân hai nhân tử ứng với hai nghiệm:
$$ (z - (2 + i))(z + i) = z^2 + iz - (2 + i)z - (2 + i)i = z^2 - 2z + (1 - 2i). $$
Vậy đa thức là tích của $z - (2 + i)$ và $z - (-i)$. Hai nghiệm đối xứng qua trung điểm $1$ của chúng (@fig:fta-quadratic).
:::

::: figure fig:fta-quadratic {fig=s23-fta-quadratic width=0.45}
Các nghiệm $2 + i$ và $-i$ của $z^2 - 2z + (1 - 2i)$. Trung điểm của chúng là $1$, bằng một nửa tổng các nghiệm. Mục 4 giải thích vì sao tổng các nghiệm bằng $2$.
:::

## Định lý về nghiệm và nhân tử

Ví dụ trên cho thấy một sự kiện tổng quát: mỗi nghiệm $c$ cho một nhân tử $z - c$. Chứng minh cần một đẳng thức. Với $k \ge 1$,
$$ z^k - c^k = (z - c)\left(z^{k - 1} + z^{k - 2}c + \dots + z c^{k - 2} + c^{k - 1}\right). $$ {#eq:fta-difference}
Để chứng minh, hãy nhân vế phải ra. Các số hạng $z \cdot z^{k - 1 - j}c^j$ và $c \cdot z^{k - j}c^{j - 1}$ triệt tiêu nhau từng cặp, và chỉ còn lại $z^k - c^k$. Với $k = 2$, đó là quy tắc $z^2 - c^2 = (z - c)(z + c)$.

::: theorem thm:fta-factor (Định lý về nghiệm và nhân tử)
Cho $p$ là một đa thức bậc $n \ge 1$ với hệ số phức, và $c$ là một số phức. Khi đó $p(c) = 0$ khi và chỉ khi
$$ p(z) = (z - c)\,q(z) $$
với một đa thức $q$ bậc $n - 1$ nào đó. Hệ số cao nhất của $q$ bằng hệ số cao nhất của $p$.
:::

::: proof
Nếu $p(z) = (z - c)\,q(z)$ thì $p(c) = 0 \cdot q(c) = 0$.

Ngược lại, giả sử $p(c) = 0$, và viết $p$ như trong @eq:fta-polynomial. Khi đó
$$ p(z) = p(z) - p(c) = a_n(z^n - c^n) + a_{n - 1}(z^{n - 1} - c^{n - 1}) + \dots + a_1(z - c). $$
Số hạng $a_0$ triệt tiêu. Theo @eq:fta-difference, mỗi ngoặc $z^k - c^k$ bằng $z - c$ nhân với một đa thức bậc $k - 1$ có hệ số cao nhất bằng $1$. Đưa $z - c$ ra ngoài mọi số hạng. Phần còn lại là một đa thức $q$, và số hạng bậc $n - 1$ duy nhất của nó là $a_n z^{n - 1}$.
:::

::: lean thm:fta-factor
:::

::: example ex:fta-factor-cubic
Phân tích $p(z) = z^3 - z^2 + z - 1$ thành nhân tử.

Vì $p(1) = 1 - 1 + 1 - 1 = 0$ nên số $1$ là một nghiệm, và $z - 1$ là một nhân tử. Nhóm các số hạng: $p(z) = z^2(z - 1) + (z - 1) = (z - 1)(z^2 + 1)$. Các nghiệm của $z^2 + 1$ là $i$ và $-i$, nên
$$ z^3 - z^2 + z - 1 = (z - 1)(z - i)(z + i). $$
Đa thức thực này có một nghiệm thực và hai nghiệm không thực.
:::

::: pitfall pit:fta-factor-sign (Nhân tử của nghiệm $-c$)
Nghiệm $c$ cho nhân tử $z - c$. Vậy nghiệm $-i$ cho $z - (-i) = z + i$, và nghiệm $-2 + 3i$ cho $z + 2 - 3i$. Một nhân tử sai dấu cho một đa thức có các nghiệm sai. Để kiểm tra một nhân tử $z - c$, hãy thay $z = c$: nhân tử phải bằng $0$.
:::

## Nhiều nhất n nghiệm

::: corollary cor:fta-at-most-n (Nhiều nhất n nghiệm)
Một đa thức bậc $n \ge 1$ với hệ số phức có nhiều nhất $n$ nghiệm phân biệt.
:::

::: proof
Ta quy nạp theo $n$. Đa thức bậc $1$ dạng $a_1 z + a_0$ có đúng một nghiệm $-\frac{a_0}{a_1}$. Cho $n \ge 2$, và giả sử khẳng định đúng với bậc $n - 1$. Nếu $p$ không có nghiệm thì không có gì phải chứng minh. Ngược lại, gọi $c$ là một nghiệm, và viết $p(z) = (z - c)\,q(z)$ theo @thm:fta-factor. Gọi $d \ne c$ là một nghiệm khác. Khi đó $(d - c)\,q(d) = 0$ và $d - c \ne 0$, nên $q(d) = 0$. Tích của hai số phức chỉ bằng $0$ khi một thừa số bằng $0$, vì $|uv| = |u|\,|v|$. Vậy mỗi nghiệm khác $c$ là một nghiệm của $q$. Theo giả thiết quy nạp, $q$ có nhiều nhất $n - 1$ nghiệm phân biệt, nên $p$ có nhiều nhất $n$ nghiệm.
:::

::: lean cor:fta-at-most-n
:::

@cor:fta-at-most-n hoàn tất một phép đếm của Chương 10. Đa thức $z^n - 1$ có bậc $n$, nên nó có nhiều nhất $n$ nghiệm, và $n$ số phân biệt $\omega^k$ là tất cả các nghiệm của nó. Hệ quả cho một giới hạn trên. Nó không nói rằng nghiệm tồn tại. Mục tiếp theo phát biểu rằng nghiệm luôn tồn tại.

::: check chk:fta-polynomials
1. Cho biết bậc và hệ số cao nhất của $(z - i)^2(2z + 1)$.
2. Số $1 + i$ có phải là nghiệm của $z^2 - 2z + 2$ không? Nếu có, hãy viết đa thức dưới dạng $(z - 1 - i)\,q(z)$.
3. Phân tích $z^3 + 4z$ thành các nhân tử bậc $1$.
:::

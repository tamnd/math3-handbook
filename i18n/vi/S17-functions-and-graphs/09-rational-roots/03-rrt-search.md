---
title: "Tìm các nghiệm hữu tỉ"
source: content/S17-functions-and-graphs/09-rational-roots/03-rrt-search.md
source_hash: "84864963"
translator: agent
reviewed_by: ""
---

Hãy tìm tất cả các nghiệm hữu tỉ của
$$ f(x) = 2x^4 - x^3 - 8x^2 + x + 6. $$
Tử số của một nghiệm là ước của 6 và mẫu số là ước của 2. Vậy có mười hai nghiệm khả dĩ: $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$, $\pm\frac{1}{2}$ và $\pm\frac{3}{2}$. Ta có thể tính mười hai giá trị của một đa thức bậc 4. Nhưng sau nghiệm đầu tiên ta có thể chia, và thương có bậc nhỏ hơn. Các giá trị của nó dễ tính hơn, và nó còn ít nghiệm phải tìm hơn. Trong mục này ta tổ chức việc tìm kiếm theo cách đó.

## Nghiệm khả dĩ

::: definition def:rrt-candidate (Nghiệm khả dĩ)
Cho $f(x) = a_nx^n + \cdots + a_0$ là một đa thức với hệ số nguyên, với $n \ge 1$, $a_n \ne 0$ và $a_0 \ne 0$. Một **nghiệm khả dĩ** của $f$ là một số $\frac{p}{q}$ hoặc $-\frac{p}{q}$, trong đó $p$ là một ước dương của $a_0$ và $q$ là một ước dương của $a_n$.
:::

Theo @thm:rrt-rational-root, mỗi nghiệm hữu tỉ của $f$ là một nghiệm khả dĩ. Các cặp khác nhau có thể cho cùng một nghiệm khả dĩ, chẳng hạn $\frac{2}{2} = \frac{1}{1}$, và ta chỉ liệt kê mỗi số một lần.

Hai sự kiện làm cho việc tìm kiếm ngắn hơn. Sự kiện thứ nhất cho ta biết những nghiệm khả dĩ nào ta vẫn cần sau một phép chia.

::: proposition prop:rrt-quotient (Các nghiệm của thương)
Cho $f(x) = (x - a)\,g(x)$. Khi đó mỗi nghiệm của $g$ là một nghiệm của $f$, và mỗi nghiệm của $f$ khác $a$ là một nghiệm của $g$.
:::

::: proof
Nếu $g(b) = 0$, thì $f(b) = (b - a) \cdot 0 = 0$. Nếu $f(b) = 0$ và $b \ne a$, thì $(b - a)\,g(b) = 0$ với $b - a \ne 0$. Theo tính chất tích bằng không (@thm:zp-zero-product), $g(b) = 0$.
:::

Vậy sau khi tìm được một nghiệm $a$ và chia, ta thử các nghiệm khả dĩ của $f$ trên thương $g$. Ta bỏ qua các nghiệm khả dĩ đã không thỏa mãn với $f$, vì một nghiệm của $g$ là một nghiệm của $f$. Nếu $a$ là một số nguyên, thì $g$ cũng có hệ số nguyên, theo @prop:pdiv-integer.

Sự kiện thứ hai loại bỏ tất cả các nghiệm khả dĩ dương hoặc tất cả các nghiệm khả dĩ âm trong một số trường hợp.

::: proposition prop:rrt-positive (Dấu của các hệ số)
Cho $f$ là một đa thức khác đa thức không.

(a) Nếu không hệ số nào của $f$ âm, thì $f$ không có nghiệm dương.

(b) Nếu không hệ số nào của $f(-x)$ âm, thì $f$ không có nghiệm âm.
:::

::: proof
(a) Cho $x > 0$. Mỗi hạng tử $a_kx^k$ là tích của một số $a_k \ge 0$ và một số $x^k > 0$, nên nó không âm. Có ít nhất một hệ số $a_k$ dương, và hạng tử của nó dương. Vậy $f(x) > 0$, và $x$ không phải là một nghiệm.

(b) Đặt $g(x) = f(-x)$. Theo (a), $g$ không có nghiệm dương. Nếu $b < 0$ là một nghiệm của $f$, thì $g(-b) = f(b) = 0$, và $-b > 0$ sẽ là một nghiệm dương của $g$.
:::

Để tìm $f(-x)$, hãy đổi dấu mọi hệ số của các lũy thừa lẻ. Chẳng hạn, nếu $f(x) = 6x^3 - 11x^2 + 6x - 1$, thì
$$ f(-x) = -6x^3 - 11x^2 - 6x - 1. $$
Ở đây mọi hệ số đều âm. Vậy $-f(-x)$ không có hệ số âm, và nó có cùng các nghiệm với $f(-x)$. Do đó $f$ không có nghiệm âm. Tổng quát, $f$ không có nghiệm âm khi dấu của các hệ số đan xen, từ hệ số cao nhất xuống tới hạng tử tự do, và không có hệ số nào bằng 0.

## Hai cuộc tìm kiếm

::: example ex:rrt-search-cubic (Một đa thức bậc ba với ba nghiệm là phân số)
Tìm các nghiệm của $f(x) = 6x^3 - 11x^2 + 6x - 1$.

Tử số là ước của 1 và mẫu số là ước của 6. Vậy các nghiệm khả dĩ là $\pm 1$, $\pm\frac{1}{2}$, $\pm\frac{1}{3}$ và $\pm\frac{1}{6}$. Dấu của các hệ số đan xen, nên theo @prop:rrt-positive không có nghiệm âm. Còn lại bốn nghiệm khả dĩ, như trong @fig:rrt-search.

Ta thử 1: $6 - 11 + 6 - 1 = 0$. Chia cho $x - 1$ bằng sơ đồ Horner cho hàng dưới cùng $6, -5, 1, 0$. Vậy
$$ f(x) = (x - 1)\left(6x^2 - 5x + 1\right) = (x - 1)(2x - 1)(3x - 1). $$
Các nghiệm là 1, $\frac{1}{2}$ và $\frac{1}{3}$. Nghiệm khả dĩ $\frac{1}{6}$ không phải là một nghiệm.
:::

::: figure fig:rrt-search {fig=s17-rrt-search width=0.8}
Các nghiệm khả dĩ của $6x^3 - 11x^2 + 6x - 1$. Dấu của các hệ số đan xen, nên bốn nghiệm khả dĩ âm bị loại. Trong các nghiệm khả dĩ dương, 1, $\frac{1}{2}$ và $\frac{1}{3}$ là nghiệm, còn $\frac{1}{6}$ thì không.
:::

::: example ex:rrt-search-quartic (Đa thức bậc bốn ở đầu mục)
Bây giờ hãy trở lại với $f(x) = 2x^4 - x^3 - 8x^2 + x + 6$ và mười hai nghiệm khả dĩ của nó.

Giá trị tại 1 là $2 - 1 - 8 + 1 + 6 = 0$. Chia các hệ số $2, -1, -8, 1, 6$ cho $x - 1$ bằng sơ đồ Horner cho hàng dưới cùng $2, 1, -7, -6, 0$. Vậy
$$ f(x) = (x - 1)\,g(x), \qquad g(x) = 2x^3 + x^2 - 7x - 6. $$
Ta thử lại 1, bây giờ với $g$: $g(1) = 2 + 1 - 7 - 6 = -10$, nên 1 không phải là một nghiệm của $g$. Tiếp theo ta thử $-1$: $g(-1) = -2 + 1 + 7 - 6 = 0$. Chia $2, 1, -7, -6$ cho $x + 1$ bằng sơ đồ Horner cho $2, -1, -6, 0$. Vậy
$$ g(x) = (x + 1)\left(2x^2 - x - 6\right) = (x + 1)(x - 2)(2x + 3). $$
Bước cuối cùng là phân tích một đa thức bậc hai thành nhân tử, như trong S15. Gộp lại,
$$ 2x^4 - x^3 - 8x^2 + x + 6 = (x - 1)(x + 1)(x - 2)(2x + 3). $$
Các nghiệm là 1, $-1$, 2 và $-\frac{3}{2}$. @fig:rrt-quotient so sánh đồ thị của $f$ và $g$.
:::

::: figure fig:rrt-quotient {fig=s17-rrt-quotient width=1}
(a) Đồ thị của $f(x) = 2x^4 - x^3 - 8x^2 + x + 6$ cắt trục $x$ tại $-\frac{3}{2}$, $-1$, 1 và 2. (b) Thương $g(x) = 2x^3 + x^2 - 7x - 6$ sau phép chia cho $x - 1$ giữ lại ba nghiệm còn lại.
:::

Các bước của việc tìm kiếm như sau:

1. Nếu hạng tử tự do bằng 0, hãy đặt nhân tử $x$ ra ngoài nhiều lần nhất có thể.
2. Liệt kê các nghiệm khả dĩ. Loại bỏ các nghiệm khả dĩ dương hoặc âm bằng @prop:rrt-positive, nếu có thể.
3. Thử các nghiệm khả dĩ, các số nguyên trước, vì giá trị tại chúng dễ tính hơn.
4. Với mỗi nghiệm $a$, chia cho $x - a$ bằng sơ đồ Horner, và tiếp tục với thương. Thử lại nghiệm $a$ trên thương.
5. Khi thương là một đa thức bậc hai, hãy phân tích thành nhân tử hoặc dùng công thức nghiệm của S15.

## Khi việc tìm kiếm không tìm thấy gì

Nếu không nghiệm khả dĩ nào là nghiệm, thì đa thức không có nghiệm hữu tỉ. Với một đa thức bậc ba, điều này còn nói lên nhiều hơn.

::: proposition prop:rrt-cubic-factor (Một đa thức bậc ba không có nghiệm hữu tỉ)
Cho $f$ là một đa thức bậc 3 với hệ số hữu tỉ và không có nghiệm hữu tỉ. Khi đó $f$ không phải là tích của hai đa thức có bậc ít nhất là 1 với hệ số hữu tỉ.
:::

::: proof
Giả sử $f = gh$, trong đó $g$ và $h$ có hệ số hữu tỉ và bậc ít nhất là 1. Theo @prop:poly-degree-product, tổng hai bậc bằng 3. Vậy một trong hai bậc bằng 1, chẳng hạn $g(x) = cx + d$ với $c \ne 0$ và $d$ hữu tỉ. Khi đó $-\frac{d}{c}$ là số hữu tỉ, và $f\left(-\frac{d}{c}\right) = 0 \cdot h\left(-\frac{d}{c}\right) = 0$. Đây là một nghiệm hữu tỉ của $f$, mâu thuẫn.
:::

::: example ex:rrt-no-rational (Một phản ví dụ: việc tìm kiếm không tìm thấy gì)
Cho $f(x) = x^3 - 2$. Các nghiệm khả dĩ là $\pm 1$ và $\pm 2$, với các giá trị
$$ f(1) = -1, \qquad f(-1) = -3, \qquad f(2) = 6, \qquad f(-2) = -10. $$
Không nghiệm khả dĩ nào là nghiệm, nên việc tìm kiếm kết thúc mà không có nhân tử nào. Theo @prop:rrt-cubic-factor, $x^3 - 2$ không phải là tích của các đa thức có bậc nhỏ hơn với hệ số hữu tỉ. Nghiệm thực $\sqrt[3]{2}$ là vô tỉ. Với đa thức này, phương pháp chỉ cho thấy không có nghiệm hữu tỉ nào.
:::

::: pitfall pit:rrt-repeated (Một nghiệm có thể quay lại)
Cho $f(x) = x^3 - 3x - 2$. Các nghiệm khả dĩ là $\pm 1$ và $\pm 2$, và $f(-1) = -1 + 3 - 2 = 0$. Chia $1, 0, -3, -2$ cho $x + 1$ bằng sơ đồ Horner cho $1, -1, -2, 0$, nên thương là $x^2 - x - 2$. Nếu ta gạch $-1$ khỏi danh sách sau lần thành công đầu tiên, ta có thể bỏ sót rằng thương lại có nghiệm $-1$: $x^2 - x - 2 = (x + 1)(x - 2)$. Vậy
$$ x^3 - 3x - 2 = (x + 1)^2(x - 2). $$
Hãy luôn thử lại một nghiệm trên thương. Chương 10 cho thấy đồ thị tiếp xúc với trục tại một nghiệm lặp như vậy.
:::

::: check chk:rrt-search
1. Tìm tất cả các nghiệm hữu tỉ của $3x^3 - 4x^2 - 5x + 2$, và phân tích nó thành nhân tử.
2. Vì sao $x^5 + 3x^3 + x + 7$ không có nghiệm dương?
3. Chứng minh rằng $x^3 - 4x + 2$ không phải là tích của hai đa thức có bậc nhỏ hơn với hệ số hữu tỉ.
:::

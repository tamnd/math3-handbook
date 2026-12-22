---
title: Hệ thức truy hồi tuyến tính và nghiệm phân biệt
source: content/D1-discrete-mathematics/06-recurrence-relations/02-distinct-roots.md
source_hash: "7f1668c6"
translator: agent
reviewed_by: ""
---

Các hệ thức truy hồi $T_n = 2T_{n-1} + 1$, $L_n = L_{n-1} + n$ và $F_n = F_{n-1} + F_{n-2}$ ở Mục 1 có một điểm chung. Mỗi hệ thức cho một số hạng dưới dạng tổng các bội cố định của các số hạng đứng trước nó, có thể cộng thêm một số hạng chỉ phụ thuộc vào $n$. Mục này và hai mục tiếp theo giải mọi hệ thức truy hồi thuộc loại này.

## Hệ thức truy hồi tuyến tính

::: definition def:linear-recurrence (Hệ thức truy hồi tuyến tính)
Cho $k \ge 1$, cho $c_1, \dots, c_k$ là các số với $c_k \ne 0$, và cho $(f(n))_{n \ge k}$ là một dãy. Quy tắc
$$ a_n = c_1 a_{n-1} + c_2 a_{n-2} + \dots + c_k a_{n-k} + f(n) \qquad \text{với } n \ge k $$ {#eq:rec-linear}
là một **hệ thức truy hồi tuyến tính** cấp $k$ với hệ số hằng. Nó thuần nhất khi $f(n) = 0$ với mọi $n$. Một nghiệm là một [[sequence]] $(a_n)_{n \ge 0}$ tuân theo quy tắc với mọi $n \ge k$.
:::

::: lean def:linear-recurrence
:::

Quy tắc Fibonacci thuần nhất cấp 2 với $c_1 = c_2 = 1$. Quy tắc tháp Hà Nội có cấp 1, với $c_1 = 2$ và $f(n) = 1$. Quy tắc $D_n = n D_{n-1} + (-1)^n$ của Chương 5 là tuyến tính, nhưng hệ số $n$ của nó không phải hằng số, nên các phương pháp của chương này không áp dụng cho nó. Quy tắc $a_n = a_{n-1}^2$ không tuyến tính. Điều kiện $c_k \ne 0$ nói rằng quy tắc lùi lại đúng $k$ vị trí.

::: proposition prop:rec-solutions (Nghiệm của một hệ thức truy hồi tuyến tính)
Xét một hệ thức truy hồi tuyến tính cấp $k$.

1. Với mọi số $u_0, \dots, u_{k-1}$, hệ thức truy hồi có đúng một nghiệm với $a_i = u_i$ cho $i = 0, \dots, k - 1$.
2. Nếu hệ thức truy hồi thuần nhất, $(a_n)$ và $(b_n)$ là các nghiệm, và $s$ và $t$ là các số, thì $(s a_n + t b_n)$ là một nghiệm.
:::

::: proof
Phần 1 là một [[recursive-definition|định nghĩa đệ quy]] với $k$ giá trị ban đầu: quy tắc cho mỗi số hạng từ các số hạng trước đó, nên có đúng một dãy như vậy (@prop:recursion-unique). Với phần 2, nhân quy tắc cho $a_n$ với $s$ và quy tắc cho $b_n$ với $t$, rồi cộng lại.
:::

::: lean prop:rec-solutions
:::

Vậy một nghiệm được xác định bởi $k$ số hạng đầu tiên của nó, và giải một hệ thức truy hồi nghĩa là tìm một công thức cho nghiệm với các số hạng đầu đã cho. Phần 2 cho phép ta dựng các nghiệm từ những nghiệm đơn giản.

## Nghiệm cấp số nhân

Những cấp số nhân $a_n = r^n$ nào, với $r \ne 0$, là nghiệm của một hệ thức truy hồi tuyến tính thuần nhất? Thay $r^n$ vào @eq:rec-linear với $f = 0$:
$$ r^n - c_1 r^{n-1} - \dots - c_k r^{n-k} = r^{n-k} \left( r^k - c_1 r^{k-1} - \dots - c_{k-1} r - c_k \right) . $$
Biểu thức này bằng không với mọi $n \ge k$ khi và chỉ khi đa thức trong ngoặc bằng không tại $r$.

::: definition def:recurrence-characteristic-polynomial (Đa thức đặc trưng)
**Đa thức đặc trưng của hệ thức truy hồi** @eq:rec-linear là
$$ p(x) = x^k - c_1 x^{k-1} - c_2 x^{k-2} - \dots - c_{k-1} x - c_k . $$
:::

::: lean def:recurrence-characteristic-polynomial
:::

Hệ số tự do của $p$ là $-c_k \ne 0$, nên 0 không là nghiệm của $p$. Quy tắc $F_n = F_{n-1} + F_{n-2}$ có đa thức đặc trưng $x^2 - x - 1$, và $a_n = 5a_{n-1} - 6a_{n-2}$ có đa thức đặc trưng $x^2 - 5x + 6 = (x - 2)(x - 3)$. Để viết ra $p$, chuyển mọi số hạng của quy tắc sang vế trái, và thay $a_{n-i}$ bằng $x^{k-i}$.

::: proposition prop:rec-geometric-solution (Nghiệm cấp số nhân)
Cho $r \ne 0$. Dãy $(r^n)$ là nghiệm của hệ thức truy hồi thuần nhất có đa thức đặc trưng $p$ khi và chỉ khi $p(r) = 0$.
:::

::: proof
Theo phép tính ở trên, quy tắc sai lệch tại $n$ một lượng $r^{n-k} p(r)$, và $r^{n-k} \ne 0$.
:::

::: lean prop:rec-geometric-solution
:::

Vậy $2^n$ và $3^n$ là nghiệm của $a_n = 5a_{n-1} - 6a_{n-2}$, và theo @prop:rec-solutions, $b_1 2^n + b_2 3^n$ cũng vậy với mọi số $b_1$ và $b_2$. Đây có phải là tất cả các nghiệm không? Đúng vậy, và lý do là có đủ nhiều nghiệm như thế để khớp với hai giá trị ban đầu bất kỳ.

## Định lý

::: theorem thm:distinct-roots-solution (Nghiệm phân biệt)
Xét một hệ thức truy hồi tuyến tính thuần nhất cấp $k$ có đa thức đặc trưng với $k$ nghiệm phân biệt $r_1, \dots, r_k$, thực hoặc phức. Khi đó một dãy $(a_n)$ là một nghiệm khi và chỉ khi có các số $b_1, \dots, b_k$ với
$$ a_n = b_1 r_1^n + b_2 r_2^n + \dots + b_k r_k^n \qquad \text{với mọi } n \ge 0 . $$
:::

::: proof
Các dãy có dạng này là nghiệm, theo @prop:rec-geometric-solution và phần 2 của @prop:rec-solutions. Ta chứng minh chiều ngược lại ở đây cho $k = 2$, và cho mọi $k$ ở Mục 3, như một trường hợp của @thm:repeated-roots-solution.

Cho $k = 2$, với các nghiệm $r_1 \ne r_2$, và cho $(a_n)$ là một nghiệm. Ta tìm $b_1$ và $b_2$ với
$$ b_1 + b_2 = a_0 , \qquad b_1 r_1 + b_2 r_2 = a_1 . $$
Lấy phương trình thứ hai trừ đi $r_1$ lần phương trình thứ nhất: $b_2 (r_2 - r_1) = a_1 - r_1 a_0$. Vì $r_2 \ne r_1$, điều này cho $b_2$, và khi đó $b_1 = a_0 - b_2$. Với các số này, dãy $b_1 r_1^n + b_2 r_2^n$ là một nghiệm có cùng hai số hạng đầu với $(a_n)$. Theo phần 1 của @prop:rec-solutions, hai dãy bằng nhau.
:::

::: lean thm:distinct-roots-solution
:::

Chứng minh cũng chính là phương pháp. Để giải một hệ thức truy hồi thuần nhất:

1. viết ra đa thức đặc trưng và tìm các nghiệm của nó;
2. nếu các nghiệm phân biệt, viết nghiệm dưới dạng $b_1 r_1^n + \dots + b_k r_k^n$ với các $b_i$ chưa biết;
3. tìm các $b_i$ từ các giá trị ban đầu, chúng cho $k$ phương trình tuyến tính.

::: example ex:rec-two-roots (Hai nghiệm)
Giải $a_n = a_{n-1} + 6 a_{n-2}$ với $n \ge 2$, với $a_0 = 1$ và $a_1 = 8$. Đa thức đặc trưng là $x^2 - x - 6 = (x - 3)(x + 2)$, với các nghiệm 3 và $-2$. Vậy $a_n = b_1 3^n + b_2 (-2)^n$, và các giá trị ban đầu cho $b_1 + b_2 = 1$ và $3b_1 - 2b_2 = 8$. Khi đó $5b_1 = 10$, nên $b_1 = 2$, $b_2 = -1$ và
$$ a_n = 2 \cdot 3^n - (-2)^n . $$
Kiểm tra: quy tắc cho $a_2 = 8 + 6 = 14$, và công thức cho $18 - 4 = 14$. Với $n$ lớn, số hạng $2 \cdot 3^n$ lớn hơn nhiều so với số hạng kia, nên $a_n$ tăng như $3^n$.
:::

Nghiệm có giá trị tuyệt đối lớn nhất quyết định một nghiệm của hệ thức tăng nhanh đến mức nào, trừ khi hệ số của nó bằng không. Một nghiệm âm làm cho dấu của số hạng tương ứng đổi luân phiên.

## Nghiệm phức

Các nghiệm của đa thức đặc trưng có thể là số phức, ngay cả khi các hệ số là số thực. Định lý và chứng minh của nó vẫn đúng, vì chứng minh chỉ dùng các quy tắc của phép tính số học, mà số phức cũng tuân theo. Nghiệm của một hệ thức truy hồi với các giá trị ban đầu thực là số thực, ngay cả khi công thức dùng số phức.

::: example ex:rec-complex-roots (Một quy tắc có chu kỳ 6)
Cho $a_n = a_{n-1} - a_{n-2}$, với $a_0 = 0$ và $a_1 = 1$. Các số hạng là
$$ 0, 1, 1, 0, -1, -1, 0, 1, 1, 0, \dots , $$
và chúng lặp lại sau sáu bước: $a_{n+3} = a_{n+2} - a_{n+1} = -a_n$, nên $a_{n+6} = a_n$. Đa thức đặc trưng $x^2 - x + 1$ có các nghiệm $\omega = \frac{1 + i\sqrt{3}}{2}$ và $\bar\omega = \frac{1 - i\sqrt{3}}{2}$. Các giá trị ban đầu cho $b_1 + b_2 = 0$ và $b_1 \omega + b_2 \bar\omega = 1$, nên $b_1 = 1/(\omega - \bar\omega) = 1/(i\sqrt{3})$ và $b_2 = -b_1$. Do đó
$$ a_n = \frac{\omega^n - \bar\omega^n}{i \sqrt{3}} . $$
Các nghiệm nằm trên đường tròn đơn vị, và $\omega^3 = -1$, nên $\omega^6 = 1$, điều này giải thích chu kỳ.
:::

@fig:rec-roots vẽ các nghiệm của ba quy tắc. Các nghiệm của quy tắc Fibonacci là số thực và phân biệt; ta nghiên cứu chúng ở Mục 5. Quy tắc ở giữa có một nghiệm kép, và @thm:distinct-roots-solution không áp dụng cho nó. Mục tiếp theo xét trường hợp này.

::: figure fig:rec-roots {fig=d1-characteristic-roots width=0.9}
Các nghiệm của ba đa thức đặc trưng, vẽ thành các điểm trong mặt phẳng. Trái: $\phi$ và $\psi$ của quy tắc Fibonacci, như ở Mục 5. Giữa: nghiệm kép 2 của $x^2 - 4x + 4$, vẽ bằng một vòng tròn. Phải: các nghiệm $\omega$ và $\bar\omega$ của $x^2 - x + 1$ trên đường tròn đơn vị, cho quy tắc của @ex:rec-complex-roots.
:::

::: check chk:rec-distinct
1. Viết ra đa thức đặc trưng của $a_n = 7a_{n-1} - 12a_{n-2}$ và các nghiệm của nó.
2. Giải hệ thức truy hồi này với $a_0 = 2$ và $a_1 = 7$.
3. Những cấp số nhân $r^n$ nào là nghiệm của $a_n = 4a_{n-2}$?
:::

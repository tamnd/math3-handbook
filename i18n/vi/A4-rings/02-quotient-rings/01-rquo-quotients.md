---
title: Vành thương
source: content/A4-rings/02-quotient-rings/01-rquo-quotients.md
source_hash: "14ba4b43"
translator: agent
reviewed_by: ""
---

Trong chương này một vành có $1$, như trong Chương 1, nhưng không cần giao hoán cho tới @sec:rquo-prime-maximal. Cho $I$ là một [[ideal]] của một [[ring]] $R$. Khi đó $I$ là một nhóm con của nhóm abel $(R, +)$, và mọi nhóm con của một nhóm abel đều chuẩn tắc. Vậy A3 cho [[quotient-group|nhóm thương]] $R/I$. Các phần tử của nó là các lớp kề
$$ a + I = \{a + x : x \in I\}, $$
và phép cộng của nó là $(a + I) + (b + I) = (a + b) + I$. Hai lớp kề $a + I$ và $b + I$ bằng nhau khi và chỉ khi $a - b \in I$. Ta cũng viết $\bar a$ thay cho $a + I$ khi iđêan đã rõ, và gọi $a$ là một đại diện của lớp $\bar a$.

## Tích của hai lớp

Vành $R$ có một phép toán thứ hai, và ta muốn các lớp thừa hưởng phép toán đó. Quy tắc tự nhiên là
$$ (a + I)(b + I) = ab + I . $$ {#eq:rquo-product}
Quy tắc này không được phụ thuộc vào các đại diện. Đây là chỗ iđêan xuất hiện.

::: proposition prop:rquo-well-defined (Tích được xác định tốt)
Cho $I$ là một nhóm con của $(R, +)$. Quy tắc @eq:rquo-product được xác định tốt với mọi $a$ và $b$ trong $R$ khi và chỉ khi $I$ là một iđêan hai phía của $R$.
:::

::: proof
Giả sử $I$ là một iđêan, và cho $a' = a + x$ và $b' = b + y$ với $x$, $y$ thuộc $I$. Khi đó
$$ a'b' = ab + ay + xb + xy . $$
Các số hạng $ay$, $xb$ và $xy$ thuộc $I$, vì $I$ hấp thụ các tích từ cả hai phía. Vậy $a'b' - ab \in I$, và $a'b' + I = ab + I$.

Ngược lại, giả sử quy tắc được xác định tốt, và cho $x \in I$ và $r \in R$. Khi đó $x + I = 0 + I$. Quy tắc cho $(x + I)(r + I) = xr + I$ và cũng cho $(0 + I)(r + I) = 0 + I$, nên $xr \in I$. Tương tự, $(r + I)(x + I) = (r + I)(0 + I)$ cho $rx \in I$. Vậy $I$ là một iđêan.
:::

::: lean prop:rquo-well-defined
:::

Chứng minh này là chứng minh của @prop:hom-quotient-group trong A3, với một tích thay cho luật nhóm. Ở đó, tính chuẩn tắc làm cho tích của các lớp kề được xác định tốt. Ở đây, tính hấp thụ của @def:rng-ideal làm cùng việc đó.

::: definition def:rquo-quotient-ring (Vành thương)
Cho $I$ là một iđêan của $R$. Tập $R/I$ các lớp kề $a + I$, với phép cộng $(a + I) + (b + I) = (a + b) + I$ và phép nhân @eq:rquo-product, là **vành thương** của $R$ theo $I$, đọc là “$R$ modulo $I$”. Ánh xạ $\pi : R \to R/I$, $\pi(a) = a + I$, là ánh xạ thương.
:::

::: lean def:rquo-quotient-ring
:::

Các tiên đề vành đúng trong $R/I$ vì chúng đúng với các đại diện: chẳng hạn, $(\bar a \bar b)\bar c = \overline{(ab)c} = \overline{a(bc)} = \bar a(\bar b \bar c)$. Phần tử không của $R/I$ là $\bar 0 = I$ và phần tử đơn vị của nó là $\bar 1$. Nếu $R$ giao hoán thì $R/I$ cũng giao hoán. Ánh xạ thương $\pi$ là một đồng cấu vành, theo định nghĩa của các phép toán, và nó là toàn ánh. Hạt nhân của nó là tập các $a$ với $a + I = I$, tức là $I$. Vậy mọi iđêan đều là hạt nhân của một đồng cấu vành. Cùng với @thm:rng-kernel-ideal, điều này cho sự kiện sau.

::: proposition prop:rquo-ideals-kernels (Iđêan là hạt nhân)
Một tập con của $R$ là một iđêan khi và chỉ khi nó là [[ring-kernel|hạt nhân]] của một [[ring-homomorphism|đồng cấu vành]] đi từ $R$.
:::

::: lean prop:rquo-ideals-kernels
:::

Thương $R/R$ là vành không, và $R/\{0\}$ là một bản sao của $R$.

## Các số nguyên modulo n

Với $R = \mathbb{Z}$ và $I = n\mathbb{Z}$ với $n \geq 1$, các lớp là các [[residue-class|lớp đồng dư]] modulo $n$ của tập sách đi kèm về chứng minh. Có $n$ lớp như vậy, với các đại diện $0, 1, \dots, n - 1$, và các phép toán của $\mathbb{Z}/n\mathbb{Z}$ là các phép toán của $\mathbb{Z}/n$ trong A3 và trong Chương 1. Vậy vành $\mathbb{Z}/n$ là một vành thương. @fig:rquo-cosets-z vẽ năm lớp khi $n = 5$.

::: figure fig:rquo-cosets-z {fig=a4-rquo-cosets-z width=0.95}
Các số nguyên từ $-7$ tới $12$, mỗi số được đánh dấu bằng lớp của nó modulo 5. Mỗi dòng phía dưới chứa một lớp $r + 5\mathbb{Z}$. Năm dòng phủ kín dòng trên cùng, và không số nguyên nào nằm trên hai dòng.
:::

## Tính toán với các đại diện

Để tính toán trong một thương, ta cần một tập đại diện, mỗi lớp một đại diện, và một cách tìm đại diện của một phần tử bất kỳ. Với $\mathbb{Z}/n$, số dư khi chia cho $n$ làm được cả hai việc. Với đa thức, phép chia có dư làm điều tương tự.

::: example ex:rquo-reals-mod-x2 (Đa thức thực modulo $x^2 + 1$)
Cho $R = \mathbb{R}[x]$ và $I = (x^2 + 1)$, các bội của $x^2 + 1$. Theo phép chia có dư (@prop:minp-division), mỗi $f$ trong $\mathbb{R}[x]$ bằng $q(x^2 + 1) + a + bx$ với đúng một cặp số thực $a$, $b$. Vậy mỗi lớp có đúng một đại diện $a + bx$ bậc nhỏ hơn 2. Viết $\alpha$ cho lớp của $x$. Khi đó $\alpha^2 + 1 = \bar 0$, tức là $\alpha^2 = -1$, và tích của hai lớp là
$$ (a + b\alpha)(c + d\alpha) = ac + (ad + bc)\alpha + bd\alpha^2 = (ac - bd) + (ad + bc)\alpha . $$
Đây là tích của các số phức $a + bi$ và $c + di$. @sec:rquo-first làm điều này chính xác.
:::

Cùng phương pháp đó dùng được cho mọi đa thức $f$ bậc $n \geq 1$ trên một trường $F$. Mỗi lớp của $F[x]/(f)$ có đúng một đại diện bậc nhỏ hơn $n$, là số dư khi chia cho $f$. A2 đã chứng minh điều này trong @prop:quo-polys-mod-p, khi đó $F[x]/(f)$ là một không gian thương: các lớp của $1, x, \dots, x^{n - 1}$ tạo thành một cơ sở. Giờ thương còn có cả một phép nhân.

::: example ex:rquo-gaussian-mod-3 (Số nguyên Gauss modulo 3)
Cho $R = \mathbb{Z}[i]$ và $I = (3)$, các bội $3(c + di) = 3c + 3di$. Vậy $a + bi$ và $a' + b'i$ cùng một lớp khi và chỉ khi $3$ chia hết cả $a - a'$ và $b - b'$. Mỗi lớp có một đại diện $a + bi$ với $a$ và $b$ thuộc $\{0, 1, 2\}$, và $\mathbb{Z}[i]/(3)$ có chín phần tử (@fig:rquo-gaussian-classes). Chẳng hạn, tích $(1 + i)(1 + 2i) = -1 + 3i$ có đại diện $2$. @sec:rquo-adjoin chỉ ra rằng vành này là một trường.
:::

::: figure fig:rquo-gaussian-classes {fig=a4-rquo-gaussian-classes width=0.85}
Chín lớp của $\mathbb{Z}[i]$ modulo 3. Ô tô bóng chứa chín đại diện $a + bi$ với $0 \le a, b \le 2$. Các mũi tên $3$ và $3i$ dời ô này sang các ô bên cạnh, và mỗi ô chứa đúng một điểm của mỗi lớp.
:::

## Iđêan một phía là không đủ

Chứng minh của @prop:rquo-well-defined dùng cả hai phía của iđêan. Một iđêan trái không phải là iđêan phải thì không cho một vành.

::: pitfall pit:rquo-one-sided (Một iđêan trái không cho vành thương)
Trong $M_2(\mathbb{R})$ cho $L$ là tập các ma trận có cột thứ hai bằng không. Khi đó $L$ là một iđêan trái: $AX$ có cột thứ hai bằng không khi $X$ có cột thứ hai bằng không. Nó không phải là một iđêan phải, và tích của các lớp không được xác định tốt. Lấy $E = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ trong $L$, để $E + L = 0 + L$. Với $B = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ ta được $EB = B$, không thuộc $L$, trong khi $0 \cdot B = 0$. Vậy $(E + L)(B + L)$ sẽ vừa là $B + L$ vừa là $0 + L$, là hai lớp khác nhau.
:::

Với một vành giao hoán, iđêan trái, iđêan phải và iđêan hai phía không có gì khác nhau, và lỗi này không thể xảy ra. Theo @prop:rng-matrix-ideals, vành $M_n(F)$ chỉ có các iđêan hai phía $\{0\}$ và $M_n(F)$, nên các thương duy nhất của nó là chính nó và vành không.

::: check chk:rquo-quotients
1. Trong $\mathbb{Z}/7$, tìm $\overline{100} \cdot \overline{45}$ bằng cách rút gọn trước.
2. Trong $\mathbb{R}[x]/(x^2 + 1)$, viết lớp của $x^3 + 2x^2 + 3$ dưới dạng $a + b\alpha$.
3. Trong $\mathbb{Z}[i]/(3)$, tìm đại diện của $(2 + i)^2$.
4. Trong $\mathbb{Q}$, tập $2\mathbb{Z}$ là một nhóm con nhưng không phải là một iđêan. Dùng hai đại diện của cùng một lớp, chứng minh rằng quy tắc $(a + 2\mathbb{Z})(b + 2\mathbb{Z}) = ab + 2\mathbb{Z}$ không được xác định tốt.
:::

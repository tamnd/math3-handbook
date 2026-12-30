---
title: "Các dãy số có cùng một thừa số"
source: content/S20-sequences-and-series/04-geometric-sequences/01-gsq-same-factor.md
source_hash: "8df43ffd"
translator: agent
reviewed_by: ""
---

Hãy nhìn bốn dãy số sau và các tỉ số của hai số hạng liền nhau, tức là mỗi số hạng chia cho số hạng đứng trước nó.

| dãy số | tỉ số |
|---|---|
| $3, 6, 12, 24, 48, \dots$ | $2, 2, 2, 2, \dots$ |
| $81, 27, 9, 3, 1, \dots$ | $\frac13, \frac13, \frac13, \frac13, \dots$ |
| $5, -10, 20, -40, \dots$ | $-2, -2, -2, \dots$ |
| $1, 2, 3, 4, 5, \dots$ | $2, \frac32, \frac43, \frac54, \dots$ |

Trong ba dãy số đầu, mỗi số hạng bằng số hạng đứng trước nhân với một số cố định: nhân 2, nhân $\frac13$, nhân $-2$. Hàng cuối có một bước cố định, không phải một thừa số cố định. @fig:gsq-factors biểu diễn hai hàng đầu.

::: figure fig:gsq-factors {fig=s20-gsq-factors width=0.85}
Hai dãy số có một thừa số cố định. (a) $3, 6, 12, 24, 48$: mỗi mũi tên nhân với 2. (b) $81, 27, 9, 3, 1$: mỗi mũi tên nhân với $\frac13$. Các cột cho thấy độ lớn của mỗi số hạng.
:::

## Định nghĩa

::: definition def:gsq-sequence (Cấp số nhân)
Dãy số $a_1, a_2, a_3, \dots$ là một **cấp số nhân** nếu $a_1 \ne 0$ và có một số $r \ne 0$ sao cho
$$ a_{n+1} = r \cdot a_n \quad \text{với mọi } n \ge 1. $$
Số $r$ là **công bội** của dãy số.
:::

Ta đòi hỏi $a_1 \ne 0$ và $r \ne 0$ để không có số hạng nào bằng 0. Khi đó ta có thể chia cho bất kỳ số hạng nào, và $r = \frac{a_{n+1}}{a_n}$ với mọi $n$.

Một cấp số nhân được xác định bởi số hạng đầu $a_1$ và công bội $r$ của nó. S18 gọi một tỉ số dương là [[growth-factor|hệ số tăng]]. Ở đây công bội cũng có thể âm, và khi đó dấu của các số hạng thay đổi ở mỗi bước.

Chương 2 kiểm tra cấp số cộng bằng các hiệu. Phép thử cho cấp số nhân dùng các thương.

::: proposition prop:gsq-ratio-test (Phép thử tỉ số)
Một dãy các số khác 0 là cấp số nhân khi và chỉ khi thương $\frac{a_{n+1}}{a_n}$ là cùng một số với mọi $n \ge 1$. Số này là công bội.
:::

::: proof
Nếu dãy số là cấp số nhân với công bội $r$ thì $a_{n+1} = r a_n$, và chia cho $a_n \ne 0$ ta được $\frac{a_{n+1}}{a_n} = r$ với mọi $n$. Ngược lại, nếu $\frac{a_{n+1}}{a_n} = r$ với mọi $n$ thì $a_{n+1} = r a_n$ với mọi $n$. Ở đây $a_1 \ne 0$ theo giả thiết, và $r = \frac{a_2}{a_1} \ne 0$ vì $a_2 \ne 0$.
:::

Như ở Chương 2, một phép thử với vài số hạng chỉ có thể chỉ ra rằng một dãy số không phải là cấp số nhân. Để chỉ ra rằng nó là cấp số nhân, ta tính $\frac{a_{n+1}}{a_n}$ với chữ $n$.

::: example ex:gsq-tests (Ba phép thử)
Những dãy số nào sau đây là cấp số nhân?

(a) $a_n = 5 \cdot 3^n$. (b) $a_n = (-1)^n \cdot 4$. (c) $a_n = n \cdot 2^n$.

(a) $\frac{a_{n+1}}{a_n} = \frac{5 \cdot 3^{n+1}}{5 \cdot 3^n} = 3$. Nó là cấp số nhân với $r = 3$ và $a_1 = 15$.

(b) $\frac{a_{n+1}}{a_n} = \frac{(-1)^{n+1} \cdot 4}{(-1)^n \cdot 4} = -1$. Dãy số $-4, 4, -4, 4, \dots$ là cấp số nhân với $r = -1$.

(c) $\frac{a_{n+1}}{a_n} = \frac{(n + 1) 2^{n+1}}{n \cdot 2^n} = \frac{2(n + 1)}{n}$. Thương này phụ thuộc vào $n$: nó bằng 4 khi $n = 1$ và bằng 3 khi $n = 2$. Vậy dãy số $2, 8, 24, 64, \dots$ không phải là cấp số nhân.
:::

::: pitfall pit:gsq-ratio-order (Chia cho số hạng đứng trước)
Công bội là $\frac{a_{n+1}}{a_n}$, số hạng sau chia cho số hạng trước. Với $81, 27, 9, \dots$, công bội là $\frac{27}{81} = \frac13$, không phải 3. Nếu bạn chia theo chiều sai, công thức của mục sau cho $81, 243, 729, \dots$, một dãy số lớn dần thay vì một dãy số nhỏ dần.
:::

## Hình vuông lồng trong hình vuông

@fig:gsq-nested biểu diễn một hình vuông cạnh 1. Nối trung điểm các cạnh của nó để được một hình vuông nhỏ hơn, rồi làm tương tự bên trong hình vuông mới, và cứ thế.

::: figure fig:gsq-nested {fig=s20-gsq-nested width=0.42}
Hình vuông lồng trong hình vuông. Mỗi hình vuông nối trung điểm các cạnh của hình vuông trước nó. Các diện tích là $1, \frac12, \frac14, \frac18, \frac1{16}$.
:::

::: example ex:gsq-nested (Diện tích các hình vuông)
Chứng tỏ rằng diện tích các hình vuông lập thành một cấp số nhân.

Trong một hình vuông cạnh $s$, cạnh mới là cạnh huyền của một tam giác vuông có hai cạnh góc vuông $\frac{s}{2}$ và $\frac{s}{2}$. Độ dài của nó là $\sqrt{\frac{s^2}{4} + \frac{s^2}{4}} = \frac{s}{\sqrt2}$. Vậy các cạnh lập thành một cấp số nhân với công bội $\frac{1}{\sqrt2}$, và các diện tích $1, \frac12, \frac14, \dots$ lập thành một cấp số nhân với công bội $\left(\frac{1}{\sqrt2}\right)^2 = \frac12$.
:::

## Dãy số mới từ dãy số cũ

Chương 2 đã chỉ ra rằng tổng của các cấp số cộng là cấp số cộng. Với cấp số nhân, tích thay thế cho tổng.

::: proposition prop:gsq-combine (Tích, thương và bội)
Cho $a_n$ là một cấp số nhân với công bội $r$, và $b_n$ là một cấp số nhân với công bội $s$. Cho $c \ne 0$ là một số. Khi đó $a_n b_n$ là cấp số nhân với công bội $rs$, $\frac{a_n}{b_n}$ là cấp số nhân với công bội $\frac{r}{s}$, và $c \, a_n$ là cấp số nhân với công bội $r$.
:::

::: proof
Không có số hạng nào của $a_n$ hay $b_n$ bằng 0, nên không có số hạng nào của các dãy số mới bằng 0. Với mọi $n$,
$$ \frac{a_{n+1} b_{n+1}}{a_n b_n} = \frac{a_{n+1}}{a_n} \cdot \frac{b_{n+1}}{b_n} = rs, \qquad \frac{a_{n+1} / b_{n+1}}{a_n / b_n} = \frac{a_{n+1}}{a_n} \cdot \frac{b_n}{b_{n+1}} = \frac{r}{s}, $$
và $\frac{c \, a_{n+1}}{c \, a_n} = r$. Theo @prop:gsq-ratio-test, ba dãy số đều là cấp số nhân.
:::

Tổng của hai cấp số nhân thường không phải là cấp số nhân. Các dãy số $1, 2, 4, 8, \dots$ và $1, 3, 9, 27, \dots$ cộng lại thành $2, 5, 13, 35, \dots$, với các tỉ số $\frac52$ và $\frac{13}{5}$, khác nhau.

Dãy hằng $7, 7, 7, \dots$ vừa là cấp số cộng với công sai 0 vừa là cấp số nhân với công bội 1. Tương tự, mọi dãy hằng trừ dãy $0, 0, 0, \dots$ đều là cả hai. Không có ví dụ nào khác.

::: proposition prop:gsq-both (Vừa là cấp số cộng vừa là cấp số nhân)
Một dãy số vừa là cấp số cộng vừa là cấp số nhân thì là dãy hằng.
:::

::: proof
Cho dãy số có công sai $d$ và công bội $r$. Ba số hạng đầu của nó là $a$, $a + d$, $a + 2d$, và cũng là $a$, $ar$, $ar^2$. Vậy $a + d = ar$ và $a + 2d = ar^2$. Khi đó $(a + d)^2 = a^2 r^2 = a \cdot ar^2 = a(a + 2d)$. Khai triển: $a^2 + 2ad + d^2 = a^2 + 2ad$, nên $d^2 = 0$ và $d = 0$. Một dãy số có công sai 0 là dãy hằng.
:::

::: check chk:gsq-same-factor
1. Dãy số nào sau đây là cấp số nhân? Cho $r$ nếu có. (a) $2, 10, 50, 250, \dots$ với $a_n = 2 \cdot 5^{n-1}$; (b) $1, 4, 9, 16, \dots$ với $a_n = n^2$; (c) $a_n = \frac{3}{(-4)^n}$.
2. Viết năm số hạng đầu của cấp số nhân có $a_1 = 48$ và $r = -\frac12$.
3. Một dãy số bắt đầu bằng $2, 4, 8$. Số hạng tiếp theo của nó có nhất thiết là 16 không? Hãy cho một quy tắc khác bắt đầu bằng ba số hạng này.
4. Dùng @prop:gsq-combine: nếu $a_n$ là cấp số nhân với công bội 3, thì công bội của $a_n^2$ là bao nhiêu? Còn của $\frac{1}{a_n}$?
:::

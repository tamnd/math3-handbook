---
title: "Lũy thừa của mười và ký hiệu khoa học"
source: content/S15-polynomials-and-quadratic-equations/01-exponents/04-exp-scientific.md
source_hash: "cf47d7aa"
translator: agent
reviewed_by: ""
---

Khoảng cách từ Trái Đất đến Mặt Trời là khoảng 150 000 000 000 m. Một tế bào hồng cầu rộng khoảng 0.000 007 m. Những số như vậy khó đọc, và rất dễ bỏ sót một chữ số 0. Với lũy thừa của mười, ta viết chúng thành $1.5 \times 10^{11}$ m và $7 \times 10^{-6}$ m. Số mũ cho biết ngay độ lớn.

## Lũy thừa của mười

Theo @def:exp-power, $10^n$ với $n \ge 1$ là số 1 theo sau bởi $n$ chữ số 0. Theo @def:exp-zero và @def:exp-negative, $10^0 = 1$ và $10^{-n} = \frac{1}{10^n}$, là một số thập phân có $n$ chữ số sau dấu chấm: $10^{-1} = 0.1$, $10^{-2} = 0.01$ và $10^{-3} = 0.001$. Vậy chữ số 1 của $10^{-n}$ nằm ở vị trí thứ $n$ sau dấu chấm thập phân.

Để nhân một số thập phân với $10^n$, hãy dời dấu chấm thập phân $n$ chữ số sang phải. Để nhân với $10^{-n}$, cũng là chia cho $10^n$, hãy dời nó $n$ chữ số sang trái. Ví dụ, $3.7 \times 10^4 = 37\,000$ và $3.7 \times 10^{-4} = 0.000\,37$.

@fig:exp-scale cho thấy các độ dài, từ cỡ của một phân tử đến khoảng cách tới Mặt Trời, trên cùng một đường thẳng. Mỗi bước trên đường thẳng nhân độ dài với 100.

::: figure fig:exp-scale {fig=s15-exp-scale width=1}
Các độ dài tính bằng mét trên một thang đo mà mỗi bước nhân với $10^2 = 100$. Một phân tử nước rộng khoảng $3 \times 10^{-10}$ m. Một tế bào hồng cầu rộng khoảng $7 \times 10^{-6}$ m. Một hạt cát khoảng $10^{-3}$ m, một người $1.7$ m, một cây cầu dài $10^{3}$ m, Trái Đất $1.3 \times 10^{7}$ m, và khoảng cách tới Mặt Trời là $1.5 \times 10^{11}$ m.
:::

## Ký hiệu khoa học

::: definition def:exp-scientific (Ký hiệu khoa học)
Một số dương được viết dưới dạng **ký hiệu khoa học** khi nó có dạng
$$ a \times 10^n, $$
trong đó $1 \le a < 10$ và $n$ là một số nguyên.
:::

Mỗi số dương có đúng một dạng như vậy. Để tìm nó, hãy dời dấu chấm thập phân cho đến khi có đúng một chữ số khác 0 đứng trước nó. Điều này cho $a$. Số chữ số mà dấu chấm đã dời cho $n$: dời sang trái cho $n$ dương, và dời sang phải cho $n$ âm. @fig:exp-sci-line cho thấy $a \times 10^n$ nằm ở đâu: giữa $10^n$ và $10^{n+1}$.

::: figure fig:exp-sci-line {fig=s15-exp-sci-line width=0.95}
Các số từ $10^4$ đến $10^5$ trên một trục số. Số $3.2 \times 10^4 = 32\,000$ nằm giữa $10^4$ và $10^5$, tại $3.2$ trong mười bước bằng nhau, mỗi bước $10^4$. Mỗi số $a \times 10^4$ với $1 \le a < 10$ nằm trong phần này của trục số.
:::

::: example ex:exp-write-sci
(a) $150\,000\,000\,000 = 1.5 \times 10^{11}$: dấu chấm dời 11 chữ số sang trái.

(b) $0.000\,007 = 7 \times 10^{-6}$: dấu chấm dời 6 chữ số sang phải.

(c) $40.3 = 4.03 \times 10^1$ và $8 = 8 \times 10^0$.

(d) $0.052 = 5.2 \times 10^{-2}$.
:::

::: example ex:exp-not-sci
Biểu thức $15 \times 10^{10}$ có cùng giá trị với $1.5 \times 10^{11}$, nhưng nó không được viết dưới dạng ký hiệu khoa học, vì $15 \ge 10$. Biểu thức $0.7 \times 10^{-5}$ cũng không, vì $0.7 < 1$. Dưới dạng ký hiệu khoa học, nó là $7 \times 10^{-6}$.
:::

::: proposition prop:exp-sci-unique (Ký hiệu khoa học là duy nhất)
Mỗi số dương $x$ có đúng một dạng $x = a \times 10^n$ với $1 \le a < 10$ và $n$ là một số nguyên.
:::

::: proof
Ta chứng minh rằng có nhiều nhất một dạng như vậy. Giả sử $x = a \times 10^n = b \times 10^m$, với $1 \le a, b < 10$, và giả sử $n < m$. Khi đó $m - n \ge 1$, và $a = b \times 10^{m-n} \ge 1 \times 10 = 10$, theo @thm:exp-laws-integers. Điều này sai, vì $a < 10$. Tương tự, $m < n$ là sai. Vậy $m = n$, và khi đó $a = b$. Việc có ít nhất một dạng thì ta đã thấy ở trên: ta dời dấu chấm thập phân của $x$ cho đến khi có một chữ số khác 0 đứng trước nó.
:::

## Tính toán với ký hiệu khoa học

Để nhân hay chia các số viết dưới dạng ký hiệu khoa học, ta xử lý riêng các số $a$ và các lũy thừa của mười, theo tính chất giao hoán và các [[laws-of-exponents|quy tắc tính lũy thừa]]. Cuối cùng ta viết lại kết quả dưới dạng ký hiệu khoa học.

::: example ex:exp-sci-product
Ánh sáng đi với vận tốc khoảng $3 \times 10^8$ m/s. Ánh sáng cần bao lâu để đi từ Mặt Trời đến Trái Đất, cách đó $1.5 \times 10^{11}$ m?
$$ \frac{1.5 \times 10^{11}}{3 \times 10^8} = \frac{1.5}{3} \times 10^{11 - 8} = 0.5 \times 10^3 = 500. $$
Vậy ánh sáng cần khoảng 500 s, tức là hơn 8 phút một chút. Dưới dạng ký hiệu khoa học, $500 = 5 \times 10^2$.
:::

::: example ex:exp-sci-cells
Máu của một người lớn chứa khoảng $2.5 \times 10^{13}$ tế bào hồng cầu. Nếu xếp chúng cạnh nhau, mỗi tế bào rộng khoảng $7 \times 10^{-6}$ m, thì chúng tạo thành một hàng dài bao nhiêu?
$$ \left(2.5 \times 10^{13}\right) \times \left(7 \times 10^{-6}\right) = (2.5 \times 7) \times 10^{13 - 6} = 17.5 \times 10^7 = 1.75 \times 10^8 \text{ m}. $$
Đó là $175\,000$ km, hơn bốn lần chu vi Trái Đất.
:::

::: example ex:exp-sci-sum
Để cộng các số viết dưới dạng ký hiệu khoa học, trước hết hãy viết chúng với cùng một lũy thừa của mười:
$$ 3.2 \times 10^5 + 4 \times 10^4 = 3.2 \times 10^5 + 0.4 \times 10^5 = 3.6 \times 10^5. $$
Các quy tắc tính lũy thừa không giúp gì với tổng. Tính chất phân phối thì giúp được.
:::

::: pitfall pit:exp-sci-add-exponents (Cộng các số viết dưới dạng ký hiệu khoa học)
$2 \times 10^3 + 3 \times 10^3$ bằng $5 \times 10^3$, không phải $5 \times 10^6$. Các số mũ chỉ được cộng lại trong một tích: $\left(2 \times 10^3\right) \times \left(3 \times 10^3\right) = 6 \times 10^6$.
:::

Máy tính cầm tay cũng hiển thị các số lớn và các số nhỏ gần 0 dưới dạng ký hiệu khoa học, thường là 1.5E11. Chữ E có nghĩa là “nhân với mười mũ”. Đừng đọc 1.5E11 thành $1.5^{11}$, số này chỉ khoảng 86.5.

## Làm tròn

Các số đo được không chính xác tuyệt đối. Khi ta viết khoảng cách tới Mặt Trời là $1.5 \times 10^{11}$ m, ta nói rằng khoảng cách đó gần $150\,000\,000\,000$ m hơn là gần $140\,000\,000\,000$ m hay $160\,000\,000\,000$ m. Các chữ số của $a$ là các chữ số mà ta tin được. Trong một tích của các số đo được, hãy giữ số chữ số bằng số chữ số của thừa số kém chính xác nhất, và làm tròn ở bước cuối. Trong @ex:exp-sci-cells, hai thừa số có hai chữ số và một chữ số, nên đáp số $1.75 \times 10^8$ m nên được viết là khoảng $2 \times 10^8$ m.

::: check chk:exp-scientific
1. Viết dưới dạng ký hiệu khoa học: $93\,000\,000$, $0.000\,48$ và $602$.
2. Viết dưới dạng số thập phân: $4.1 \times 10^{-3}$ và $7.25 \times 10^{5}$.
3. Tính và viết dưới dạng ký hiệu khoa học: $\left(4 \times 10^{6}\right) \times \left(5 \times 10^{-9}\right)$ và $\frac{9 \times 10^{4}}{3 \times 10^{7}}$.
4. Số nào lớn hơn, $3 \times 10^{-4}$ hay $9 \times 10^{-5}$?
:::

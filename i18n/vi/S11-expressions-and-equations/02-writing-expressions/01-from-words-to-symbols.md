---
title: Từ lời văn đến ký hiệu
source: content/S11-expressions-and-equations/02-writing-expressions/01-from-words-to-symbols.md
source_hash: "154ac05d"
translator: agent
reviewed_by: ""
---

Anh trai của Lena $n$ tuổi, còn Lena kém anh 5 tuổi. Vậy tuổi của Lena là “ít hơn 5 so với $n$”. Trong lời văn, số 5 đứng trước, nhưng trong biểu thức nó đứng sau: Lena $n - 5$ tuổi. Bạn bắt đầu từ tuổi của anh trai rồi bớt đi 5. @fig:wri-less-than vẽ hai thứ tự trên trục số với $n = 8$.

::: figure fig:wri-less-than {fig=s11-wri-less-than width=0.75}
(a) “Ít hơn 5 so với $n$” bắt đầu từ $n$ và đi 5 bước sang trái. Với $n = 8$, ta dừng ở $3$. (b) Biểu thức $5 - n$ bắt đầu từ 5 và đi $n$ bước sang trái. Với $n = 8$, ta dừng ở $-3$.
:::

Nếu anh trai 8 tuổi thì Lena 3 tuổi. Biểu thức $5 - n$ cho $-3$, mà số này không phải là một số tuổi. Chỉ cần thử với một số là thấy $5 - n$ sai ở đây.

## Lời văn cho bốn phép tính

Nhiều cụm từ chỉ cùng một phép tính. Bảng dưới đây liệt kê những cụm từ thường gặp. Trong mỗi dòng, $a$ và $b$ thay cho các số.

| Lời văn | Biểu thức |
| --- | --- |
| tổng của $a$ và $b$; $a$ cộng $b$; nhiều hơn $b$ so với $a$; $a$ tăng thêm $b$ | $a + b$ |
| hiệu của $a$ và $b$; $a$ trừ $b$; ít hơn $b$ so với $a$; $a$ giảm đi $b$; bớt $b$ khỏi $a$ | $a - b$ |
| tích của $a$ và $b$; $a$ nhân $b$ | $ab$ |
| gấp đôi $a$; gấp ba $a$ | $2a$; $3a$ |
| thương của $a$ cho $b$; $a$ chia cho $b$; $a$ chia đều cho $b$ phần | $\frac{a}{b}$ |
| một nửa của $a$; một phần ba của $a$; $\frac{3}{4}$ của $a$ | $\frac{a}{2}$; $\frac{a}{3}$; $\frac{3}{4}a$ |

Trong một tổng và trong một tích, thứ tự không làm thay đổi giá trị: $a + b$ và $b + a$ bằng nhau. Trong một hiệu và trong một thương, thứ tự làm thay đổi giá trị. Với hai phép tính này, hãy tìm số mà bạn bắt đầu, rồi viết số đó trước. Chữ “của” sau một phân số có nghĩa là “nhân”: $\frac{3}{4}$ của 20 là $\frac{3}{4} \cdot 20 = 15$.

Một bảng giá trị giúp ta dễ thấy sự khác nhau giữa $n - 5$ và $5 - n$. @fig:wri-less-table liệt kê cả hai biểu thức với $n = 0$ đến $8$.

::: figure fig:wri-less-table {fig=s11-wri-less-table width=0.8}
Các giá trị của $n - 5$ và $5 - n$ với $n = 0$ đến $8$. Hai hàng chỉ trùng nhau tại $n = 5$, khi cả hai giá trị đều bằng $0$. Ở mọi cột khác, giá trị này là số đối của giá trị kia.
:::

## Ví dụ có lời giải

::: example ex:wri-less-than-triple (Ít hơn ba lần một số)
Viết “ít hơn 7 so với ba lần $n$” thành một biểu thức.

Bước 1. Tìm số bắt đầu. Cụm từ “ít hơn 7” bớt 7 khỏi một số nào đó. Số đó là “ba lần $n$”, tức là $3n$.

Bước 2. Viết phép tính sau số bắt đầu: $3n - 7$.

Bước 3. Thử với một số. Với $n = 4$, ba lần 4 là 12, và ít hơn 7 so với 12 là 5. Biểu thức cho $3 \cdot 4 - 7 = 12 - 7 = 5$. Hai kết quả trùng nhau.
:::

::: example ex:wri-doubled-sum (Gấp đôi tổng)
Viết “tổng của $a$ và $b$, rồi gấp đôi” thành một biểu thức.

Bước 1. Tìm bước đầu tiên. Lời văn tạo ra tổng $a + b$ trước.

Bước 2. Áp dụng bước tiếp theo cho cả tổng. Bạn gấp đôi toàn bộ $a + b$, nên bạn viết $2(a + b)$. Dấu ngoặc cho biết tổng được tính trước.

Bước 3. Thử với các số. Với $a = 3$ và $b = 4$, tổng là 7, và gấp đôi 7 được 14. Biểu thức cho $2(3 + 4) = 2 \cdot 7 = 14$. Cách viết $2a + b$ cho $6 + 4 = 10$, nên $2a + b$ là một biểu thức khác: nó chỉ gấp đôi $a$.
:::

Mục 3 của chương này, @sec:brackets-and-order, đưa ra thêm những cụm từ cần dấu ngoặc.

## Một cụm từ không phải là biểu thức

Cụm từ “ít hơn 5 so với $n$” chỉ một số. Câu “5 là số nhỏ hơn $n$” thì khác: đó là một câu so sánh hai số. Ta viết câu đó là $5 < n$. Câu này đúng với $n = 8$ và sai với $n = 2$. Một câu thì đúng hoặc sai, còn một biểu thức thì có giá trị. Vậy “5 là số nhỏ hơn $n$” không phải là một biểu thức. Hãy để ý chữ nhỏ “là”.

::: pitfall pit:wri-less-than (Thứ tự trong “ít hơn”)
Người học thường viết “ít hơn 5 so với $n$” thành $5 - n$, vì số 5 đứng trước trong lời văn. Cách viết này sai: biểu thức đúng là $n - 5$. Cái bẫy tương tự có trong “bớt 4 khỏi $x$”, tức là $x - 4$, và trong “chia 12 cho $n$”, tức là $\frac{12}{n}$. Hãy thử biểu thức của bạn với một số như 8 hoặc 10. Nếu lời văn và biểu thức cho hai giá trị khác nhau, hãy đổi thứ tự.
:::

::: check chk:wri-words
1. Viết thành biểu thức: nhiều hơn 9 so với $x$; ít hơn 9 so với $x$; ít hơn $x$ so với 9; một nửa của $x$, rồi cộng thêm 1.
2. Viết “ít hơn 4 so với hai lần $n$” thành một biểu thức, và tính giá trị của nó với $n = 10$.
3. “6 là số nhỏ hơn $y$” có phải là một biểu thức không? Giải thích vì sao.
4. Viết “tổng của $a$ và $b$, rồi gấp ba” thành một biểu thức.
:::

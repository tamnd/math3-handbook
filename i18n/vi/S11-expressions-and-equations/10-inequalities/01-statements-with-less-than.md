---
title: Những câu với dấu nhỏ hơn
source: content/S11-expressions-and-equations/10-inequalities/01-statements-with-less-than.md
source_hash: "b9bdbe0d"
translator: agent
reviewed_by: ""
---

Đặt hai hộp $x$ và ba đơn vị lên đĩa cân bên trái, và mười một đơn vị lên đĩa cân bên phải. Với [[equation]] $2x + 3 = 11$, cân thăng bằng, và điều đó chỉ xảy ra khi $x = 4$. Với các số khác, cân nghiêng, như trong @fig:ine-balance. Với $x = 3$, vế trái nặng $9$, nhỏ hơn $11$, nên đĩa cân bên trái nâng lên. Với $x = 5$, vế trái nặng $13$, lớn hơn $11$, nên đĩa cân bên trái hạ xuống.

::: figure fig:ine-balance {fig=s11-ine-balance width=0.85}
Cân $2x + 3$ với $11$. Ở (a), $x = 3$ và đĩa cân bên trái nhẹ hơn. Ở (b), $x = 5$ và đĩa cân bên trái nặng hơn. Một cái cân bị nghiêng cho ta thấy một bất phương trình.
:::

## Bốn dấu

Trên trục số, số nhỏ hơn nằm bên trái số lớn hơn. Ta viết $a < b$ cho “$a$ nhỏ hơn $b$”, và $a > b$ cho “$a$ lớn hơn $b$”. Phía mở của dấu quay về số lớn hơn. Hai dấu nữa cho phép hai số bằng nhau.

| Dấu | Đọc là | Ví dụ đúng |
| --- | --- | --- |
| $a < b$ | $a$ nhỏ hơn $b$ | $3 < 7$, $-5 < -2$ |
| $a > b$ | $a$ lớn hơn $b$ | $7 > 3$, $0 > -1$ |
| $a \le b$ | $a$ nhỏ hơn hoặc bằng $b$ | $3 \le 7$, $4 \le 4$ |
| $a \ge b$ | $a$ lớn hơn hoặc bằng $b$ | $7 \ge 3$, $4 \ge 4$ |

Câu $a < b$ nói cùng một điều với $b > a$. Bạn có thể đọc một bất phương trình từ đầu nào cũng được.

::: definition def:ine-inequality (Bất phương trình)
**Bất phương trình** là một câu trong đó hai biểu thức được nối bởi một trong các dấu $<$, $>$, $\le$ hoặc $\ge$. Một số là nghiệm của bất phương trình nếu câu đó đúng với số ấy. [[solution-set|Tập nghiệm]] của một bất phương trình là tập hợp tất cả các nghiệm của nó.
:::

::: lean def:ine-inequality
:::

Vậy “$2x + 3 < 11$” là một bất phương trình ẩn $x$. Nó đúng với $x = 3$ và sai với $x = 5$. Quy tắc chiều cao trong @fig:ine-opening là bất phương trình $h \ge 120$.

## Tập nghiệm là những tia

Một phương trình như $x = 2$ có một nghiệm. Bất phương trình $x < 2$ có rất nhiều nghiệm: $1$, $0$, $-7$, $1.9$ và $1.999$ đều là nghiệm. Không danh sách nào chứa hết được, nên ta vẽ chúng. @fig:ine-four-signs cho thấy bốn bất phương trình với số $2$.

::: figure fig:ine-four-signs {fig=s11-ine-four-signs width=0.6}
Tập nghiệm của $x < 2$, $x > 2$, $x \le 2$ và $x \ge 2$. Mỗi tập là một tia bắt đầu tại $2$. Chấm rỗng nghĩa là $2$ không phải là nghiệm. Chấm đặc nghĩa là $2$ là nghiệm.
:::

::: example ex:ine-read-set (Đọc một tập nghiệm)
Trong các số $-3$, $0$, $2$, $2.5$ và $10$, số nào là nghiệm của $x \ge 2$?

Bước 1. Thử từng số: $-3 \ge 2$ sai, $0 \ge 2$ sai, $2 \ge 2$ đúng, $2.5 \ge 2$ đúng, $10 \ge 2$ đúng.

Bước 2. Các nghiệm là $2$, $2.5$ và $10$. Chúng nằm trên tia của $x \ge 2$ trong @fig:ine-four-signs, và $2$ nằm dưới chấm đặc.
:::

## Thử các số trong một bảng

Một bảng giá trị cho biết bất phương trình đúng với những số nào. @fig:ine-test-numbers thử các số tự nhiên từ $0$ đến $6$ trong $2x + 1 < 9$.

::: figure fig:ine-test-numbers {fig=s11-ine-test-numbers width=0.75}
Bất phương trình $2x + 1 < 9$ đúng với $0, 1, 2, 3$ và sai với $4, 5, 6$. Sự thay đổi xảy ra tại $4$, nơi $2x + 1 = 9$.
:::

Bảng chỉ thử bảy số. Giữa chúng còn những nghiệm khác, như $3.5$: $2 \cdot 3.5 + 1 = 8 < 9$. Dưới $0$ còn nhiều nghiệm nữa, như $-10$. Trong Mục @sec:solving-inequalities bạn tìm tất cả các nghiệm cùng một lúc: đó là các số $x < 4$.

Những thứ sau không phải là bất phương trình. Câu $2x + 1 = 9$ là một phương trình. Dãy $2x + 1$ là một [[expression]]: nó không có dấu so sánh, nên nó không đúng cũng không sai. Câu $5 < 3$ là một bất phương trình, nhưng nó không có chữ và nó sai.

::: pitfall pit:ine-open-closed (Chấm rỗng hay chấm đặc)
Tập nghiệm của $x < 2$ không chứa $2$, vì $2 < 2$ sai. Hãy vẽ chấm rỗng tại $2$. Tập nghiệm của $x \le 2$ có chứa $2$, vì $2 \le 2$ đúng. Hãy vẽ chấm đặc. Để quyết định, hãy thay số ở đầu mút vào bất phương trình rồi kiểm tra.
:::

::: pitfall pit:ine-read-backward (Đọc từ chữ)
Câu $5 > x$ nói rằng $x$ nhỏ hơn $5$. Tia của nó đi về bên trái $5$, dù dấu $>$ trông như chỉ sang phải. Khi chữ đứng bên phải, hãy đổi chiều câu trước: $5 > x$ cũng là $x < 5$.
:::

::: check chk:ine-statements
1. Mỗi câu sau đúng hay sai: $-4 < -6$, $3 \ge 3$, $0 > -0.1$?
2. Vẽ tập nghiệm của $x > -1$ và của $x \le 4$.
3. Viết $7 \le y$ với chữ ở bên trái.
4. $x = 4$ có phải là nghiệm của $3x - 2 \ge 10$ không?
:::

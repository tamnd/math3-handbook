---
title: "Phép chia phụ thuộc vào thứ tự"
source: content/A7-commutative-algebra/13-groebner-bases/01-grob-opening.md
source_hash: "b6b653a0"
translator: agent
reviewed_by: ""
---

Trong suốt chương này, $k$ là một trường và $P = k[x_1, \dots, x_n]$ với $n \ge 1$. Trong các ví dụ, các biến là $x, y, z$, và ta viết $x > y > z$ cho thứ tự của chúng. Ta theo A4, Chương 11: một *đơn thức* là một tích $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ với $\alpha \in \mathbb{N}^n$, có hệ số $1$. Một *hạng tử* là $c x^\alpha$ với $c \in k$ khác không. Một ví dụ có hệ số khác $0$ và $\pm 1$ là ví dụ trên $\mathbb{Q}$, trừ khi văn bản nói khác.

## Một biến

Trong $k[x]$, mọi iđêan có một phần tử sinh $g$. Nếu $g \ne 0$, phép chia cho $f = qg + r$ với $r = 0$ hoặc $\deg r < \deg g$. Phần dư $r$ là duy nhất, và $f \in (g)$ đúng khi $r = 0$. Mỗi bước của phép chia làm mất hạng tử cao nhất của phần còn lại của $f$.

## Hai biến

Cho $f = x^2y + xy^2 + y^2$, và chia nó cho $f_1 = xy - 1$ và $f_2 = y^2 - 1$ trong $k[x, y]$. Ta so sánh bậc trước, rồi đến lũy thừa của $x$. Vậy $xy$ là hạng tử cao nhất của $f_1$, và $y^2$ là hạng tử cao nhất của $f_2$. Như trong @fig:grob-opening, ta dùng $f_1$ mỗi khi hạng tử cao nhất của nó chia hết hạng tử cao nhất của phần còn lại, và dùng $f_2$ trong trường hợp ngược lại. Nếu không hạng tử nào trong hai hạng tử ấy là ước, thì hạng tử cao nhất được chuyển sang phần dư. Ba phép trừ cho
$$ f = (x + y)(xy - 1) + 1 \cdot (y^2 - 1) + (x + y + 1) . $$ {#eq:grob-first}
Nếu thử $f_2$ trước, hạng tử $xy^2$ được chia cho $f_2$, và kết quả là
$$ f = (x + 1)(y^2 - 1) + x(xy - 1) + (2x + 1) . $$ {#eq:grob-second}
Cả hai phần dư đều không chứa bội nào của $xy$ hay của $y^2$, nên không phép chia nào có thể đi tiếp.

Điều gì đã sai? Hãy trừ hai phương trình cho nhau. Hiệu của hai phần dư là $y - x$, và nó nằm trong $I = (xy - 1, y^2 - 1)$. Thật vậy,
$$ x - y = y(xy - 1) - x(y^2 - 1) . $$ {#eq:grob-hidden}
Hạng tử cao nhất $x$ của phần tử này không chia hết cho $xy$ hay $y^2$. Vậy phép chia không nhận ra rằng $x - y$ nằm trong $I$, và phần dư của nó là chính $x - y$.

Cách chữa là thêm $x - y$ vào danh sách. Với $x - y$ và $y^2 - 1$, phần dư của $f$ là $2y + 1$, theo cả hai thứ tự của hai đa thức chia. Chương này cho thấy vì sao, và làm thế nào để tìm các phần tử còn thiếu cho một iđêan bất kỳ.

::: check chk:grob-opening
1. Kiểm tra @eq:grob-second bằng cách nhân ra.
2. Chia $f = x^2y + xy^2 + y^2$ cho $x - y$ và $y^2 - 1$, và tìm ra phần dư $2y + 1$.
3. Đa thức $2x + 1$ có nằm trong iđêan $(xy - 1, y^2 - 1)$ của $\mathbb{Q}[x, y]$ không? Hãy dùng các điểm mà tại đó cả hai phần tử sinh bằng $0$.
:::

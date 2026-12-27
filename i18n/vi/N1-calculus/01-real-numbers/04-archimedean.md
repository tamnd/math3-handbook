---
title: Tính chất Archimedes và tính trù mật của các số hữu tỉ
source: content/N1-calculus/01-real-numbers/04-archimedean.md
source_hash: "0782242a"
translator: agent
reviewed_by: ""
---

Hệ quả đầu tiên của tính đầy đủ trông hiển nhiên đến mức tưởng như không cần chứng minh: tập các số tự nhiên không bị chặn trên trong $\mathbb{R}$. Nhưng riêng các tiên đề của trường sắp thứ tự thì không cho ta điều đó. Có những trường sắp thứ tự chứa một phần tử lớn hơn mọi số tự nhiên (@rem:reals-non-archimedean), và trong một trường như vậy, dãy $1, \tfrac12, \tfrac13, \dots$ không co về 0. Chứng minh trong $\mathbb{R}$ dùng cận trên đúng.

::: theorem thm:reals-archimedean (Tính chất Archimedes)
Với mỗi số thực $x$ có một số tự nhiên $n$ với $n > x$.
:::

::: proof
Giả sử có một số $x$ không bị vượt qua, tức là $n \le x$ với mọi $n \in \mathbb{N}$. Khi đó $\mathbb{N}$ khác rỗng và bị chặn trên, nên theo tính đầy đủ, nó có cận trên đúng $s$. Số $s - 1$ nhỏ hơn $s$, nên nó không phải là cận trên của $\mathbb{N}$, và có $n \in \mathbb{N}$ với $n > s - 1$. Khi đó $n + 1 > s$, và $n + 1$ là một số tự nhiên. Điều này mâu thuẫn với việc $s$ là một cận trên của $\mathbb{N}$.
:::

::: lean thm:reals-archimedean
:::

Đây là **tính chất Archimedes** của $\mathbb{R}$. Dạng quen thuộc của nó so sánh hai độ dài. Cho $a > 0$ và $b$ là các số thực. Áp dụng định lý cho $x = b / a$, ta được một $n$ với $n > b/a$, nên $na > b$. Dù bước $a$ ngắn đến đâu và $b$ xa đến đâu, đủ nhiều bước độ dài $a$ sẽ vượt qua $b$. Archimedes dùng quy tắc này cho độ dài và diện tích, và @fig:reals-archimedes vẽ nó.

::: figure fig:reals-archimedes {fig=n1-archimedes width=1}
Tính chất Archimedes. Các bước độ dài $a = 0.7$ đặt nối tiếp nhau từ 0 vượt qua điểm $b = 4.5$: sau sáu bước chúng tới $4.2 < b$, và bước thứ bảy tới $4.9 > b$.
:::

Dạng mà giải tích dùng nhiều nhất là dạng với $a = \varepsilon$ và $b = 1$.

::: corollary cor:reals-one-over-n (Nghịch đảo nhỏ)
Với mỗi $\varepsilon > 0$ có một số tự nhiên $n \ge 1$ với $1/n < \varepsilon$. Khi đó $1/m < \varepsilon$ với mọi $m \ge n$.
:::

::: proof
@thm:reals-archimedean cho $n$ với $n > 1/\varepsilon$, và $n \ge 1$ vì $1/\varepsilon > 0$. Phần 5 của @prop:reals-order-rules biến $n > 1/\varepsilon$ thành $1/n < \varepsilon$. Với $m \ge n$, ta có $1/m \le 1/n < \varepsilon$.
:::

::: lean cor:reals-one-over-n
:::

Với $\varepsilon = 0.003$, ta cần $n > 1/0.003 = 333.3$, nên $n = 334$ thỏa mãn, và mọi $n$ lớn hơn cũng vậy. Hệ quả này hoàn tất mục 2 của @ex:reals-sup-examples: $\sup \{1 - 1/n\} = 1$.

## Phần nguyên

::: definition def:reals-integer-part (Phần nguyên)
**Phần nguyên** của một số thực $x$ là số nguyên $k$ lớn nhất với $k \le x$. Ta ký hiệu nó là $\lfloor x \rfloor$. Đó là số nguyên duy nhất thỏa
$$ \lfloor x \rfloor \le x < \lfloor x \rfloor + 1 . $$
:::

::: lean def:reals-integer-part
:::

Vậy $\lfloor 2.7 \rfloor = 2$, $\lfloor 5 \rfloor = 5$ và $\lfloor -2.7 \rfloor = -3$. Trên trục số, $\lfloor x \rfloor$ là số nguyên ở đầu mút trái của khoảng đơn vị chứa $x$.

Định nghĩa này cần một chứng minh rằng số nguyên lớn nhất như vậy tồn tại. Tập $K = \{ k \in \mathbb{Z} : k \le x \}$ bị chặn trên bởi $x$. Nó khác rỗng: theo @thm:reals-archimedean có $m \in \mathbb{N}$ với $m > -x$, và khi đó $-m \in K$. Một tập số nguyên khác rỗng bị chặn trên có phần tử lớn nhất; điều này suy ra từ tính sắp thứ tự tốt của $\mathbb{N}$ ở F1, Chương 7. Gọi $k$ là phần tử lớn nhất của $K$. Khi đó $k \le x$, và $k + 1 \notin K$, nên $x < k + 1$. Hai số nguyên $k$ và $k'$ cùng có tính chất này thì thỏa $\lvert k - k' \rvert < 1$, nên chúng bằng nhau.

## Số hữu tỉ nằm giữa các số thực

Các số hữu tỉ có lỗ hổng, nhưng chúng có mặt ở khắp nơi trong $\mathbb{R}$: mỗi khoảng có độ dài dương, dù ngắn đến đâu, đều chứa một số hữu tỉ.

::: definition def:reals-dense (Tập trù mật)
Một tập con $D$ của $\mathbb{R}$ là **trù mật** trong $\mathbb{R}$ nếu với mọi số thực $x < y$ có một $d \in D$ với $x < d < y$.
:::

::: lean def:reals-dense
:::

::: theorem thm:reals-rationals-dense (Tính trù mật của các số hữu tỉ)
Tập $\mathbb{Q}$ trù mật trong $\mathbb{R}$: với mọi số thực $x < y$ có một số hữu tỉ $q$ với $x < q < y$.
:::

::: proof
Ý tưởng là dùng một lưới bước $1/n$ mịn hơn khoảng cách $y - x$. Theo @cor:reals-one-over-n có $n \ge 1$ với $1/n < y - x$, tức là $nx + 1 < ny$. Đặt $m = \lfloor nx \rfloor + 1$. Khi đó $m - 1 \le nx < m$, nên
$$ nx < m \le nx + 1 < ny . $$
Chia cho $n$: $x < m/n < y$. Vậy $q = m/n$ thỏa mãn.
:::

::: lean thm:reals-rationals-dense
:::

@fig:reals-rational-between vẽ chứng minh này. Các điểm lưới $m/n$ cách nhau $1/n$, còn khoảng cách từ $x$ đến $y$ dài hơn $1/n$, nên các điểm lưới không thể nhảy qua nó.

::: figure fig:reals-rational-between {fig=n1-rational-between width=1}
Một số hữu tỉ nằm giữa $x = 0.41$ và $y = 0.58$. Khoảng cách là $0.17 > 1/6$, nên lưới bước $1/6$ có một điểm nằm trong đó. Điểm lưới đầu tiên bên phải $x$ là $m/n = 3/6 = 1/2$.
:::

::: example ex:reals-rational-between (Một số hữu tỉ trong một khoảng ngắn)
Cho $x = 0.71$ và $y = 0.74$. Khoảng cách là $0.03$, và $1/34 \approx 0.0294 < 0.03$, nên $n = 34$ thỏa mãn. Khi đó $nx = 24.14$, $m = \lfloor 24.14 \rfloor + 1 = 25$, và $q = 25/34 \approx 0.7353$, nằm giữa $0.71$ và $0.74$. Một mẫu số nhỏ hơn cũng có thể dùng được (ở đây $3/4$ không được, nhưng $5/7 \approx 0.714$ thì được); chứng minh cho một số hữu tỉ, không phải số đơn giản nhất.
:::

Áp dụng định lý một lần nữa cho $x < q$ và cho $q < y$. Ta được thêm hai số hữu tỉ, và cứ thế tiếp tục, nên mỗi khoảng có độ dài dương chứa vô số số hữu tỉ. @exr:reals-irrationals-dense chỉ ra rằng các số vô tỉ cũng trù mật.

::: remark rem:reals-non-archimedean (Một trường sắp thứ tự không có tính chất Archimedes)
Cho $F$ là tập các phân thức $p(t)/q(t)$ của các đa thức hệ số thực, $q \neq 0$. Gọi một phân thức như vậy là dương khi hệ số cao nhất của $p$ và của $q$ cùng dấu. Với thứ tự này, $F$ là một trường sắp thứ tự, và $t - n$ dương với mọi $n \in \mathbb{N}$, nên $t > n$ với mọi $n$. Trong $F$, các số tự nhiên bị chặn trên bởi $t$, và $1/t$ là một phần tử dương nhỏ hơn mọi $1/n$. Vậy $F$ là một trường sắp thứ tự trong đó @thm:reals-archimedean không đúng, và theo chứng minh ở trên, nó không đầy đủ. @exr:reals-rational-functions kiểm tra các chi tiết.
:::

::: check chk:archimedean
1. Tìm $n$ nhỏ nhất với $1/n < 0.0007$.
2. Tính $\lfloor -0.5 \rfloor$, $\lfloor 7 \rfloor$ và $\lfloor 10/3 \rfloor$.
3. Làm theo chứng minh của @thm:reals-rationals-dense với $x = 0.2$ và $y = 0.25$. Chứng minh cho $n$ và $m$ nào?
:::

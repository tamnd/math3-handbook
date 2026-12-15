---
title: "Hàm bậc thang và hàm phần nguyên"
source: content/S17-functions-and-graphs/04-absolute-value-functions/05-abs-steps.md
source_hash: "96215324"
translator: agent
reviewed_by: ""
---

Chiếc taxi của @ex:dom-fare tính 10 khi bắt đầu và 2 cho mỗi kilômét đã bắt đầu. Một chuyến đi 3.2 km được tính là 4 kilômét. Quy tắc “làm tròn lên tới số nguyên tiếp theo” là một hàm số cho bởi nhiều công thức với vô số khúc. Trong mục này ta đặt cho nó một cái tên và một công thức, cùng với người bạn đồng hành của nó, quy tắc “làm tròn xuống”.

## Phần nguyên của một số

::: definition def:abs-floor (Phần nguyên)
Phần nguyên của một số thực $x$ là số nguyên lớn nhất nhỏ hơn hoặc bằng $x$. Ta viết nó là $\lfloor x \rfloor$.
:::

Hàm số $x \mapsto \lfloor x \rfloor$ với tập xác định $\mathbb{R}$ là **hàm phần nguyên**. Ví dụ, $\lfloor 3.7 \rfloor = 3$, $\lfloor 5 \rfloor = 5$, $\lfloor \pi \rfloor = 3$ và $\lfloor -3.7 \rfloor = -4$. Giá trị cuối cần cẩn thận. Các số nguyên không vượt quá $-3.7$ là $-4$, $-5$, $-6$, và cứ thế, và số lớn nhất trong chúng là $-4$. Phần nguyên làm tròn xuống, về phía bên trái trên trục số, chứ không làm tròn về phía 0.

Mọi số thực đều có phần nguyên: có những số nguyên không vượt quá $x$, và trong số chúng có một số lớn nhất. Ở đây ta dùng điều này mà không chứng minh. N1, Chương 1 chứng minh nó từ các tiên đề của số thực.

::: proposition prop:abs-floor-char (Phần nguyên qua các bất đẳng thức)
Cho $x$ là một số thực và $n$ là một số nguyên.

1. $\lfloor x \rfloor = n$ khi và chỉ khi $n \le x < n + 1$.
2. $x - 1 < \lfloor x \rfloor \le x$.
3. Với mỗi số nguyên $k$, $k \le x$ khi và chỉ khi $k \le \lfloor x \rfloor$.
:::

::: proof
1. Cho $\lfloor x \rfloor = n$. Khi đó $n \le x$ theo định nghĩa. Số nguyên $n + 1$ lớn hơn $n$, nên nó không nằm trong các số không vượt quá $x$, và $x < n + 1$. Ngược lại, cho $n \le x < n + 1$. Khi đó $n$ là một số nguyên không vượt quá $x$. Mọi số nguyên $m$ với $m \le x$ đều có $m < n + 1$, nên $m \le n$, vì không có số nguyên nào nằm hẳn giữa $n$ và $n + 1$. Vậy $n$ là số lớn nhất, và $\lfloor x \rfloor = n$.
2. Phần 1 với $n = \lfloor x \rfloor$ cho $\lfloor x \rfloor \le x < \lfloor x \rfloor + 1$. Bất đẳng thức bên phải cho $x - 1 < \lfloor x \rfloor$.
3. Nếu $k \le x$ thì $k$ là một trong các số nguyên không vượt quá $x$, nên $k \le \lfloor x \rfloor$. Nếu $k \le \lfloor x \rfloor$ thì $k \le x$ theo phần 2.
:::

Phần 1 biến các phương trình chứa phần nguyên thành các bất phương trình không chứa nó, và phần 3 dùng để đếm các số nguyên.

::: example ex:abs-floor-solve (Một phương trình chứa phần nguyên)
Giải $\lfloor 2x - 1 \rfloor = 3$.

Theo @prop:abs-floor-char, phương trình đúng khi và chỉ khi $3 \le 2x - 1 < 4$, tức là $4 \le 2x < 5$, hay $2 \le x < 2.5$. Vậy tập nghiệm là khoảng $[2, 2.5)$. Kiểm tra: $x = 2.4$ cho $\lfloor 3.8 \rfloor = 3$, và $x = 2.5$ cho $\lfloor 4 \rfloor = 4$.
:::

::: example ex:abs-floor-count (Đếm các bội)
Trong các số $1, 2, \dots, 100$ có bao nhiêu số là bội của 7?

Các bội là $7k$ với một số nguyên $k \ge 1$ và $7k \le 100$, tức là $k \le \frac{100}{7}$. Theo phần 3 của @prop:abs-floor-char, điều này có nghĩa là $k \le \left\lfloor \frac{100}{7} \right\rfloor = 14$, vì $\frac{100}{7} = 14.28\dots$ Vậy $k = 1, 2, \dots, 14$, và có 14 bội. Tổng quát, các số $1, 2, \dots, N$ chứa đúng $\left\lfloor \frac Nd \right\rfloor$ bội của $d$.
:::

## Số nguyên đi ra khỏi phần nguyên

::: proposition prop:abs-floor-shift (Cộng thêm một số nguyên)
Với mọi số thực $x$ và mọi số nguyên $m$, $\lfloor x + m \rfloor = \lfloor x \rfloor + m$.
:::

::: proof
Đặt $n = \lfloor x \rfloor$. Theo @prop:abs-floor-char, $n \le x < n + 1$. Cộng thêm $m$ ta được $n + m \le x + m < (n + m) + 1$. Số $n + m$ là một số nguyên, nên @prop:abs-floor-char cho $\lfloor x + m \rfloor = n + m$.
:::

::: pitfall pit:abs-floor-sum (Phần nguyên của một tổng)
Chỉ có các số nguyên mới đi ra khỏi phần nguyên. Nói chung $\lfloor x + y \rfloor \ne \lfloor x \rfloor + \lfloor y \rfloor$: với $x = y = 0.5$, vế trái là $\lfloor 1 \rfloor = 1$ còn vế phải là $0 + 0 = 0$. Theo cùng cách đó, nói chung $\lfloor -x \rfloor \ne -\lfloor x \rfloor$: $\lfloor -3.7 \rfloor = -4$, nhưng $-\lfloor 3.7 \rfloor = -3$.
:::

## Hàm bậc thang

Đồ thị của hàm phần nguyên là một cầu thang, như trong @fig:abs-floor. Trên mỗi khoảng $[n, n + 1)$, giá trị là hằng số $n$. Tại mỗi số nguyên, đồ thị nhảy lên 1 đơn vị. Chấm đặc nằm ở đầu bên trái của mỗi bậc, và chấm rỗng ở đầu bên phải.

::: figure fig:abs-floor {fig=s17-abs-floor width=0.7}
Đồ thị của $y = \lfloor x \rfloor$ với $-3 \le x < 3$. Mỗi bậc chứa đầu bên trái của nó (chấm đặc) và không chứa đầu bên phải (chấm rỗng).
:::

::: definition def:abs-step (Hàm bậc thang)
Một hàm số là một hàm bậc thang khi tập xác định của nó được chia thành các khoảng không chồng lên nhau, và hàm số là hằng số trên mỗi khoảng.
:::

Đồ thị của **hàm bậc thang** được tạo thành từ các khúc nằm ngang. Hàm phần nguyên là một hàm như vậy, và gói cước điện thoại của mục trước trên $0 \le m \le 100$ cũng vậy. Giá cước taxi cần “làm tròn lên”. Phần nguyên trên $\lceil x \rceil$ của $x$ là số nguyên nhỏ nhất lớn hơn hoặc bằng $x$. Vậy $\lceil 3.2 \rceil = 4$, $\lceil 3 \rceil = 3$ và $\lceil -3.2 \rceil = -3$. Trong @exr:abs-ceiling, bạn chứng minh $\lceil x \rceil = -\lfloor -x \rfloor$.

::: example ex:abs-fare-formula (Giá cước taxi bằng một công thức)
Giá cước cho một chuyến đi $d$ km, với $d > 0$, là $F(d) = 10 + 2\lceil d \rceil$. Với $d = 3$, công thức cho $10 + 6 = 16$, và với $d = 3.2$ nó cho $10 + 8 = 18$, như trong @ex:dom-fare. Trên mỗi khoảng như $3 < d \le 4$, giá cước không đổi, nên $F$ là một hàm bậc thang. Đồ thị của nó là hình (b) của @fig:abs-opening. Ở đây các chấm đặc nằm ở đầu bên phải của các bậc.
:::

## Phần lẻ

Hiệu $x - \lfloor x \rfloor$ là phần lẻ của $x$. Theo phần 2 của @prop:abs-floor-char, nó nằm trong $[0, 1)$. Với $x = 3.7$ nó bằng 0.7, và với $x = -3.7$ nó bằng $-3.7 - (-4) = 0.3$. Theo @prop:abs-floor-shift, $(x + 1) - \lfloor x + 1 \rfloor = x - \lfloor x \rfloor$. Vậy phần lẻ lặp lại sau mỗi bước dài 1, và đồ thị của nó là một hàng răng giống nhau, như trong @fig:abs-frac.

::: figure fig:abs-frac {fig=s17-abs-frac width=0.7}
Đồ thị của phần lẻ $y = x - \lfloor x \rfloor$ với $-2 \le x < 3$. Mỗi răng đi lên từ một chấm đặc ở độ cao 0 tới một chấm rỗng ở độ cao 1.
:::

Phần nguyên cũng làm tròn tới số nguyên gần nhất. Số $\left\lfloor x + \frac12 \right\rfloor$ là số nguyên gần $x$ nhất, trong đó các số có phần lẻ bằng một nửa được làm tròn lên. Với $x = 2.3$ nó là $\lfloor 2.8 \rfloor = 2$, và với $x = 2.6$ nó là $\lfloor 3.1 \rfloor = 3$.

::: check chk:abs-steps
1. Tìm $\lfloor 7.99 \rfloor$, $\lfloor -0.2 \rfloor$, $\lfloor -6 \rfloor$, $\lceil 7.01 \rceil$ và $\lceil -0.2 \rceil$.
2. Giải $\lfloor x \rfloor = -2$ và $\lfloor 3x \rfloor = 4$.
3. Có bao nhiêu bội của 6 nằm trong các số $1, 2, \dots, 250$?
4. Tìm phần lẻ của 5.25, $-5.25$ và $\frac{17}{3}$.
:::

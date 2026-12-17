---
title: "Các bảng và hiệu của chúng"
source: content/S24-precalculus/11-fitting-models/01-fit-differences.md
source_hash: "793f20e5"
translator: agent
reviewed_by: ""
---

Dữ liệu thường đến dưới dạng một bảng: tốc độ và quãng đường dừng xe, thời gian và nhiệt độ, năm và dân số. Trước khi chọn một hàm số, ta xem các giá trị thay đổi thế nào từ hàng này sang hàng khác. Trong S20, các hiệu của một dãy cho ta biết công thức của nó là bậc nhất hay bậc hai. Ở đây cùng phép thử ấy đọc ra một mô hình từ một bảng dữ liệu.

## Bảng có bước đều

Một bảng liệt kê các giá trị $x_1, x_2, \dots, x_n$ của một biến và các giá trị đo được $y_1, y_2, \dots, y_n$. Ta nói bảng có *bước đều* nếu $x_{i+1} - x_i = h$ với mọi $i$, với cùng một bước $h > 0$. Khi đó $x_i = x_1 + (i - 1)h$, và các giá trị $y_1, y_2, \dots$ lập thành một dãy.

::: definition def:fit-differences (Hiệu của một bảng)
Cho một bảng có bước đều. *Hiệu bậc nhất* của nó là các số $y_{i+1} - y_i$, và *hiệu bậc hai* của nó là các hiệu của hiệu bậc nhất. Cũng như thế, hiệu bậc $k$ là các hiệu của hiệu bậc $(k-1)$.
:::

Đây là [[difference-sequence|các hiệu]] và [[second-differences|hiệu bậc hai]] của S20, áp dụng cho cột $y$. Một bảng có $n$ hàng thì có $n - 1$ hiệu bậc nhất và $n - 2$ hiệu bậc hai.

## Hiệu bậc nhất không đổi

::: proposition prop:fit-linear (Đường thẳng từ bảng)
Cho một bảng có bước đều $h$. Các điểm $(x_i, y_i)$ của nó nằm trên một đường thẳng $y = mx + c$ khi và chỉ khi mọi hiệu bậc nhất của nó bằng cùng một số $d$. Khi đó hệ số góc là $m = \frac{d}{h}$.
:::

::: proof
Nếu $y_i = mx_i + c$ với mọi $i$ thì $y_{i+1} - y_i = m(x_i + h) + c - (mx_i + c) = mh$ với mọi $i$. Vậy mọi hiệu bậc nhất đều bằng $d = mh$.

Ngược lại, cho mọi hiệu bậc nhất bằng $d$. Theo @prop:npt-linear của S20, $y_i = y_1 + (i - 1)d$. Vì $i - 1 = \frac{x_i - x_1}{h}$, điều này nói rằng
$$ y_i = y_1 + \frac{d}{h}\,(x_i - x_1), $$
nên mọi điểm nằm trên đường thẳng qua $(x_1, y_1)$ có hệ số góc $\frac{d}{h}$.
:::

## Hiệu bậc hai không đổi

::: theorem thm:fit-quadratic (Parabol từ bảng)
Cho một bảng có bước đều $h$. Các điểm của nó nằm trên đồ thị của một hàm số bậc hai $y = ax^2 + bx + c$ với $a \ne 0$ khi và chỉ khi mọi hiệu bậc hai của nó bằng cùng một số $s \ne 0$. Khi đó $a = \frac{s}{2h^2}$.
:::

::: proof
Cho $y_i = ax_i^2 + bx_i + c$. Khi đó
$$ y_{i+1} - y_i = a(x_i + h)^2 + b(x_i + h) - ax_i^2 - bx_i = 2ah\,x_i + ah^2 + bh. $$
Các hiệu bậc nhất là giá trị của hàm số bậc nhất $2ah\,x + ah^2 + bh$ tại các điểm $x_i$, vốn có bước đều $h$. Theo @prop:fit-linear chúng có các hiệu không đổi $2ah \cdot h = 2ah^2$. Vậy mọi hiệu bậc hai đều bằng $s = 2ah^2$, và $s \ne 0$.

Ngược lại, cho mọi hiệu bậc hai bằng $s$. Theo @thm:npt-second của S20, có các số $q$ và $r$ sao cho $y_i = \frac{s}{2}i^2 + qi + r$ với mọi $i$. Đặt $i = \frac{x_i - x_1}{h} + 1$. Khi đó $y_i$ là một biểu thức bậc hai theo $x_i$, và hệ số của $x_i^2$ trong nó là $\frac{s}{2} \cdot \frac{1}{h^2} = \frac{s}{2h^2}$.
:::

Chứng minh của S20 cũng là một phương pháp. Tìm $a = \frac{s}{2h^2}$, trừ $ax_i^2$ khỏi mỗi $y_i$, và tìm đường thẳng đi qua những gì còn lại.

::: example ex:fit-stopping (Quãng đường dừng xe)
Một trường dạy lái xe in quãng đường dừng xe $d$, tính bằng mét, của một chiếc ô tô ở tốc độ $v$, tính bằng kilômét mỗi giờ.

| $v$ | 20 | 40 | 60 | 80 | 100 | 120 |
|---|---|---|---|---|---|---|
| $d$ | 8 | 20 | 36 | 56 | 80 | 108 |

Các hiệu bậc nhất là 12, 16, 20, 24 và 28, và các hiệu bậc hai đều bằng 4. Bước là $h = 20$, nên $a = \frac{4}{2 \cdot 400} = 0.005$. Trừ $0.005v^2$ khỏi các quãng đường còn lại $6, 12, 18, 24, 30, 36$. Đó là $0.3v$. Vậy
$$ d = 0.3v + 0.005v^2. $$
Hai số hạng có ý nghĩa. Trong một giây, một chiếc ô tô chạy $v$ km/h đi được $\frac{v}{3.6}$ mét, nên $0.3v$ mét là quãng đường đi được trong khoảng 1.1 giây, trong lúc người lái phản ứng. Số hạng $0.005v^2$ là quãng đường phanh. Nó tăng gấp bốn khi tốc độ tăng gấp đôi.
:::

@fig:fit-stopping thể hiện bảng theo cả hai cách. Các quãng đường nằm trên một parabol, và các hiệu bậc nhất của chúng, vẽ tại điểm giữa của mỗi bước, nằm trên một đường thẳng.

::: figure fig:fit-stopping {fig=s24-fit-stopping width=0.9}
(a) Quãng đường dừng xe của @ex:fit-stopping trên parabol $d = 0.3v + 0.005v^2$. (b) Các hiệu bậc nhất, vẽ tại điểm giữa của mỗi bước, nằm trên một đường thẳng tăng thêm 4 sau mỗi bước 20.
:::

## Hiệu bậc cao hơn

Cùng ý tưởng ấy dùng được với mọi đa thức. Hiệu bậc ba của một đa thức bậc ba là không đổi, và tổng quát, hiệu bậc $k$ của một đa thức bậc $k$ là không đổi.

::: proposition prop:fit-degree (Hiệu của một đa thức)
Cho $p(x) = ax^k + \dots$ là một đa thức bậc $k \ge 1$ có hệ số cao nhất $a$, và cho một bảng có bước đều $h$ và $y_i = p(x_i)$. Khi đó mọi hiệu bậc $k$ của bảng đều bằng $k!\,a\,h^k$.
:::

::: proof
Ta dùng [[mathematical-induction|quy nạp]] theo $k$. Với $k = 1$, @prop:fit-linear cho các hiệu bằng $ah$. Cho $k \ge 2$. Theo [[binomial-theorem-school|định lý nhị thức]], $(x + h)^k = x^k + kh\,x^{k-1} + \dots$, trong đó dấu chấm chỉ các lũy thừa thấp hơn của $x$. Vậy $q(x) = p(x + h) - p(x)$ là một đa thức bậc $k - 1$ có hệ số cao nhất $kah$. Các hiệu bậc nhất của bảng là các giá trị $q(x_i)$. Theo giả thiết quy nạp, hiệu bậc $(k-1)$ của chúng bằng $(k - 1)!\,(kah)\,h^{k-1} = k!\,a\,h^k$. Đây là hiệu bậc $k$ của bảng.
:::

Với $k = 2$, mệnh đề cho $2ah^2$, như trong @thm:fit-quadratic.

## Khi các hiệu không ổn định

Có những bảng không bao giờ cho hiệu không đổi. Khoản tiết kiệm 1000 euro với lãi 10 phần trăm mỗi năm cho 1000, 1100, 1210, 1331, với các hiệu 100, 110, 121 rồi 10, 11. Mỗi hàng bằng một phần mười của hàng phía trên, nên không hàng nào không đổi. @sec:fit-ratios chỉ ra cần làm gì thay vào đó.

::: pitfall pit:fit-equal-steps (Hiệu cần bước đều)
Bảng với $x = 0, 1, 2, 4, 8$ và $y = 1, 3, 5, 9, 17$ có các hiệu bậc nhất $2, 2, 4, 8$. Chúng không bằng nhau, thế mà mọi điểm đều nằm trên đường thẳng $y = 2x + 1$. Các bước của $x$ là $1, 1, 2, 4$. Khi các bước khác nhau, hãy so sánh các hệ số góc $\frac{y_{i+1} - y_i}{x_{i+1} - x_i}$ thay vào đó. Ở đây chúng đều bằng 2.
:::

::: pitfall pit:fit-noise (Hiệu đo được dao động)
Các giá trị đo được mang theo sai số nhỏ. Nếu mỗi giá trị lệch nhiều nhất $e$ thì một hiệu bậc nhất lệch nhiều nhất $2e$, và một hiệu bậc hai lệch nhiều nhất $4e$. Hãy tìm các hiệu gần như không đổi, trong phạm vi độ lớn của sai số.
:::

::: check chk:fit-differences
1. Bảng có $x = 0, 1, 2, 3, 4$ và $y = 5, 8, 11, 14, 17$. Tìm một mô hình.
2. Bảng có $x = 0, 2, 4, 6, 8$ và $y = 1, 9, 33, 73, 129$. Tìm một mô hình.
3. Hiệu bậc ba của $y = x^3$ tại $x = 0, 2, 4, 6, 8$ là bao nhiêu?
4. Vì sao các hiệu của $1, 2, 4, 8, 16, \dots$ không bao giờ trở nên không đổi, dù ta lấy hiệu bao nhiêu lần?
:::

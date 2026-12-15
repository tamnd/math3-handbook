---
title: "Nghiệm và bội của nghiệm"
source: content/S17-functions-and-graphs/10-polynomial-graphs/02-pgr-multiplicity.md
source_hash: "4eb68e6b"
translator: agent
reviewed_by: ""
---

Các nghiệm của một đa thức là những điểm mà đồ thị của nó gặp trục $x$. Tại một số nghiệm đồ thị cắt trục, và tại những nghiệm khác nó chỉ tiếp xúc với trục. Sự khác nhau này đến từ số lần nhân tử $x - a$ chia hết đa thức. Trong mục này ta định nghĩa số đó và chứng minh tác động của nó lên đồ thị.

## Bội của một nghiệm

Theo định lí về nghiệm và nhân tử (@thm:rft-factor), $a$ là một nghiệm của $p$ khi và chỉ khi $x - a$ là ước của $p$. Đôi khi một lũy thừa cao hơn của $x - a$ cũng là ước của $p$. Chẳng hạn,
$$ x^4 - 2x^3 + 2x - 1 = (x - 1)^3 (x + 1). $$
Ở đây $(x - 1)^3$ là ước của đa thức, và thương $x + 1$ khác 0 tại $x = 1$.

::: definition def:pgr-multiplicity (Bội của một nghiệm)
Cho $p$ là một đa thức khác đa thức không, và cho $k \ge 1$ là một số tự nhiên. Nghiệm $a$ của $p$ có bội $k$ khi $p(x) = (x - a)^k q(x)$ với một đa thức $q$ thỏa mãn $q(a) \ne 0$.
:::

**Bội** của một nghiệm đếm số lần nhân tử $x - a$ xuất hiện. Một nghiệm bội 1 là một nghiệm đơn, một nghiệm bội 2 là một nghiệm kép, như trong @def:qf-double-root, và một nghiệm bội 3 là một nghiệm bội ba. Trong ví dụ trên, 1 là một nghiệm bội ba và $-1$ là một nghiệm đơn.

Mọi nghiệm đều có một bội. Chia $p$ cho $x - a$, rồi lại chia thương cho $x - a$, và tiếp tục chừng nào thương còn nhận $a$ làm nghiệm. Mỗi bước làm bậc giảm đi 1, nên quá trình dừng lại. Số phép chia chính là bội. Mệnh đề sau cho thấy không có cách viết $p$ nào khác cho một số khác.

::: proposition prop:pgr-mult-unique (Bội là duy nhất)
Nếu $p(x) = (x - a)^k q(x) = (x - a)^m s(x)$ với $q(a) \ne 0$ và $s(a) \ne 0$, thì $k = m$.
:::

::: proof
Giả sử $k < m$. Khi đó $(x - a)^k \big(q(x) - (x - a)^{m - k} s(x)\big)$ là đa thức không. Tích của hai đa thức khác đa thức không thì khác đa thức không, vì theo @prop:pgr-leading-product hệ số cao nhất của nó là tích của hai số khác 0. Vì $(x - a)^k$ khác đa thức không, nên $q(x) = (x - a)^{m - k} s(x)$. Thay $x = a$: vì $m - k \ge 1$, ta được $q(a) = 0$. Điều này mâu thuẫn với $q(a) \ne 0$. Tương tự, $m < k$ là không thể. Vậy $k = m$.
:::

::: example ex:pgr-mult-find (Tìm bội bằng cách chia nhiều lần)
Tìm bội của nghiệm 2 của $p(x) = x^4 - 5x^3 + 6x^2 + 4x - 8$.

Chia cho $x - 2$ theo sơ đồ Horner (@thm:pdiv-synthetic). Các hệ số $1, -5, 6, 4, -8$ cho thương $x^3 - 3x^2 + 4$ và số dư 0. Thương lại nhận 2 làm nghiệm: $8 - 12 + 4 = 0$. Chia tiếp: thương là $x^2 - x - 2$. Giá trị của nó tại 2 là $4 - 2 - 2 = 0$, nên ta chia thêm một lần: thương là $x + 1$, và giá trị của nó tại 2 là $3 \ne 0$. Vậy
$$ p(x) = (x - 2)^3 (x + 1), $$
và 2 là một nghiệm bội ba.
:::

## Đếm nghiệm kể cả bội

Chương 8 đã chứng minh rằng một đa thức bậc $n$ có không quá $n$ nghiệm (@thm:rft-at-most-n). Khi ta đếm mỗi nghiệm số lần bằng bội của nó, cận này vẫn đúng. Trước hết ta cần một bổ đề.

::: lemma lem:pgr-other-root (Một nhân tử tại một nghiệm khác)
Cho $a \ne b$, và cho $(x - b)^j$ là ước của $(x - a)^k q(x)$, trong đó $j \ge 0$ và $k \ge 0$. Khi đó $(x - b)^j$ là ước của $q(x)$.
:::

::: proof
Ta dùng quy nạp theo $j$. Với $j = 0$ không có gì phải chứng minh. Cho $j \ge 1$, và giả sử bổ đề đúng với $j - 1$. Vì $x - b$ là ước của $(x - a)^k q(x)$, số $b$ là một nghiệm của đa thức này: $(b - a)^k q(b) = 0$. Vì $b - a \ne 0$, ta được $q(b) = 0$. Theo định lí về nghiệm và nhân tử, $q(x) = (x - b) q_1(x)$. Khi đó $(x - b)^j u(x) = (x - a)^k (x - b) q_1(x)$ với một đa thức $u$ nào đó. Giản ước một nhân tử $x - b$, như trong chứng minh của @prop:pgr-mult-unique: $(x - b)^{j - 1} u(x) = (x - a)^k q_1(x)$. Theo giả thiết quy nạp, $(x - b)^{j - 1}$ là ước của $q_1(x)$. Vậy $(x - b)^j$ là ước của $(x - b) q_1(x) = q(x)$.
:::

::: theorem thm:pgr-count (Đếm nghiệm kể cả bội)
Cho $p$ có bậc $n \ge 1$, và cho $a_1, \dots, a_m$ là các nghiệm khác nhau của $p$ với các bội $k_1, \dots, k_m$. Khi đó
$$ p(x) = (x - a_1)^{k_1} (x - a_2)^{k_2} \cdots (x - a_m)^{k_m} \, s(x) $$
với một đa thức $s$, và $k_1 + k_2 + \dots + k_m \le n$.
:::

::: proof
Ta chứng minh bằng quy nạp theo $i$ rằng $(x - a_1)^{k_1} \cdots (x - a_i)^{k_i}$ là ước của $p$. Với $i = 1$ đây là định nghĩa của $k_1$. Giả sử $p = (x - a_1)^{k_1} \cdots (x - a_i)^{k_i} t(x)$. Nhân tử $(x - a_{i + 1})^{k_{i + 1}}$ là ước của $p$. Áp dụng @lem:pgr-other-root $i$ lần, mỗi lần cho một trong các số $a_1, \dots, a_i$: nhân tử này là ước của $t$. Phép quy nạp hoàn tất. So sánh bậc trong tích cuối cùng: $k_1 + \dots + k_m + \deg s = n$, nên $k_1 + \dots + k_m \le n$.
:::

Chẳng hạn, $x^4 - 5x^3 + 6x^2 + 4x - 8$ có nghiệm bội ba 2 và nghiệm đơn $-1$, và $3 + 1 = 4$ là bậc của nó.

## Cắt và tiếp xúc

Gần một số mà tại đó một đa thức khác 0, đa thức giữ nguyên dấu. Đây là công cụ cho định lí chính của mục.

::: lemma lem:pgr-near (Một đa thức giữ nguyên dấu gần một điểm)
Cho $q$ là một đa thức với $q(a) \ne 0$. Khi đó có một số $\delta > 0$ sao cho $q(x)$ cùng dấu với $q(a)$ với mọi $x$ có $|x - a| < \delta$.
:::

::: proof
Đặt $x = a + t$ và nhân ra. Cách này viết $q(x) - q(a)$ thành một đa thức theo $t$ có hạng tử tự do bằng 0, vì $t = 0$ cho giá trị 0:
$$ q(x) - q(a) = c_1 t + c_2 t^2 + \dots + c_d t^d. $$
Đặt $B = |c_1| + |c_2| + \dots + |c_d|$. Nếu $B = 0$, thì $q$ là hằng số $q(a)$, và mọi $\delta$ đều dùng được. Nếu không, gọi $\delta$ là số nhỏ hơn trong hai số 1 và $\frac{|q(a)|}{B}$. Với $|t| < \delta$ ta có $|t|^i \le |t|$ với mỗi $i \ge 1$, nên
$$ |q(x) - q(a)| \le B |t| < B \delta \le |q(a)|. $$
Một số khác $q(a)$ ít hơn $|q(a)|$ thì cùng dấu với $q(a)$.
:::

::: theorem thm:pgr-cross-touch (Cắt và tiếp xúc)
Cho $a$ là một nghiệm của $p$ với bội $k$.

1. Nếu $k$ lẻ, thì $p$ đổi dấu tại $a$: ở một phía của $a$, gần $a$, các giá trị dương, và ở phía kia chúng âm. Đồ thị cắt trục $x$ tại $a$.
2. Nếu $k$ chẵn, thì $p$ có cùng một dấu ở cả hai phía của $a$, gần $a$. Đồ thị tiếp xúc với trục $x$ tại $a$ rồi quay lại.
:::

::: proof
Viết $p(x) = (x - a)^k q(x)$ với $q(a) \ne 0$. Theo @lem:pgr-near có một số $\delta > 0$ sao cho $q(x)$ cùng dấu với $q(a)$ khi $|x - a| < \delta$. Với những $x$ như vậy mà $x \ne a$, dấu của $p(x)$ là dấu của $q(a)$ nhân với dấu của $(x - a)^k$. Với $x > a$ lũy thừa $(x - a)^k$ dương. Với $x < a$ nó âm khi $k$ lẻ, và dương khi $k$ chẵn. Điều này cho cả hai phần.
:::

Bội còn làm thay đổi hình dạng của đồ thị gần nghiệm. @fig:pgr-mult cho thấy $y = (x + 1)(x - 1)^k$ với $k = 1, 2, 3$. Tại một nghiệm đơn đồ thị cắt trục theo một góc, như một đường thẳng. Tại một nghiệm kép nó tiếp xúc với trục như một parabol. Tại một nghiệm bội ba nó cắt trục, nhưng ở đó nó dẹt, như đồ thị của $y = x^3$ tại 0. Trong mỗi trường hợp, đồ thị gần $a$ trông giống đồ thị của $q(a)(x - a)^k$, một bản sao đã dịch chuyển của lũy thừa $x^k$.

::: figure fig:pgr-mult {fig=s17-pgr-mult width=1}
Các đồ thị của $y = (x + 1)(x - 1)^k$ gần nghiệm 1. (a) Với $k = 1$ đồ thị cắt trục theo một góc. (b) Với $k = 2$ nó tiếp xúc với trục rồi quay lại. (c) Với $k = 3$ nó cắt trục và dẹt tại chỗ cắt.
:::

::: example ex:pgr-cross-touch (Đọc các nghiệm)
Với $p(x) = (x + 3)^2 (x - 1)(x - 4)^3$: tại $-3$ đồ thị tiếp xúc với trục, tại 1 nó cắt trục theo một góc, và tại 4 nó cắt trục và dẹt ở đó. Bậc là $2 + 1 + 3 = 6$, và hạng tử cao nhất là $x^6$, nên đồ thị hướng lên ở cả hai đầu.
:::

::: pitfall pit:pgr-flat-cross (Cắt dẹt vẫn là cắt)
Gần một nghiệm bội ba, đồ thị dẹt đến mức một hình vẽ vội có thể cho thấy nó nằm trên trục, hoặc tiếp xúc với trục. Nhưng dấu thay đổi tại một nghiệm có bội lẻ. Với $y = x^3$, giá trị tại $-0.1$ là $-0.001$, một số âm. Đồ thị nằm dưới trục ở bên trái 0 và nằm trên trục ở bên phải.
:::

::: check chk:pgr-multiplicity
1. Tìm các nghiệm và bội của chúng: $x^3 (x - 2)^2$, $x^3 - 3x - 2$ và $x^4 - 8x^2 + 16$.
2. Tại những nghiệm nào đồ thị của $(x - 1)^4 (x + 2)^5 (x - 3)$ cắt trục $x$?
3. Tìm một đa thức bậc 5 có nghiệm kép 0 và nghiệm bội ba 1, và có hệ số cao nhất $-2$.
:::

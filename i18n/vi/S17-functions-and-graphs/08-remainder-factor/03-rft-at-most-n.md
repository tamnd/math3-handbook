---
title: "Nhiều nhất n nghiệm"
source: content/S17-functions-and-graphs/08-remainder-factor/03-rft-at-most-n.md
source_hash: "87cba77b"
translator: agent
reviewed_by: ""
---

Trong S15, Chương 6 ta đã chứng minh rằng một phương trình bậc hai có nhiều nhất hai nghiệm (@prop:zp-at-most-two). Có đa thức bậc ba nào có bốn nghiệm, hay đa thức bậc 5 nào có sáu nghiệm không? Hãy thử xây dựng một đa thức như vậy. Theo @cor:rft-distinct-roots, một đa thức có bốn nghiệm khác nhau 1, 2, 3 và 4 là một bội của $(x - 1)(x - 2)(x - 3)(x - 4)$, và tích này đã có bậc 4. Một bội khác 0 có bậc 4 hoặc lớn hơn. Vậy không có đa thức bậc ba nào có bốn nghiệm này. Trong mục này ta biến lập luận này thành một chứng minh cho mọi bậc.

## Đa thức không

Đa thức 0 có giá trị 0 tại mọi số, nên mọi số đều là nghiệm của nó. Ta phải tách nó ra khỏi mọi đa thức khác.

::: definition def:rft-zero-polynomial (Đa thức không)
**Đa thức không** là đa thức 0, có mọi hệ số đều bằng 0. Nó không có bậc. Mọi đa thức khác đều có một bậc $n \ge 0$, vì ở dạng chuẩn nó có một hệ số khác 0.
:::

Một số khác 0 như 5 là một đa thức bậc 0. Nó không có nghiệm nào cả. Đa thức không nhận mọi số làm nghiệm. Vậy các đa thức bậc 0 và đa thức không hành xử theo hai cách trái ngược nhau, và định lí dưới đây cần cụm từ “không phải là đa thức không”.

## Định lí

::: theorem thm:rft-at-most-n (Nhiều nhất n nghiệm)
Cho $p$ là một đa thức bậc $n \ge 0$, nên $p$ không phải là đa thức không. Khi đó $p$ có nhiều nhất $n$ nghiệm khác nhau.
:::

::: proof
Giả sử $p$ có $k$ nghiệm khác nhau $a_1, \ldots, a_k$. Ta chứng minh rằng $k \le n$. Theo @cor:rft-distinct-roots, có một đa thức $s$ sao cho
$$ p(x) = (x - a_1)(x - a_2) \cdots (x - a_k)\,s(x). $$
Vì $p$ khác 0, đa thức $s$ cũng khác 0. Tích $(x - a_1) \cdots (x - a_k)$ có bậc $k$, theo @prop:poly-degree-product. Gọi $m \ge 0$ là bậc của $s$. Lại theo @prop:poly-degree-product, bậc của $p$ là $k + m$. Vậy $n = k + m \ge k$.
:::

Với $n = 2$, đây lại chính là @prop:zp-at-most-two của S15. Chứng minh đó dùng tính chất tích bằng không cho hai nhân tử. Chứng minh ở trên dùng cùng tính chất đó, thông qua @cor:rft-distinct-roots, cho bất kỳ số nhân tử nào.

Định lí cho một chặn trên. Nó không nói có bao nhiêu nghiệm. @fig:rft-root-counts cho thấy ba đa thức bậc ba: một đa thức có ba nghiệm, một đa thức có hai nghiệm và một đa thức chỉ có một nghiệm. Đa thức $x^2 + 1$ bậc 2 không có nghiệm nào cả.

::: figure fig:rft-root-counts {fig=s17-rft-root-counts width=1}
Ba đa thức bậc ba và các nghiệm của chúng. (a) $x^3 - x = x(x - 1)(x + 1)$ có ba nghiệm $-1$, 0 và 1. (b) $(x - 1)^2(x + 1)$ có hai nghiệm $-1$ và 1, và đồ thị tiếp xúc với trục tại 1. (c) $x^3 + x = x\left(x^2 + 1\right)$ chỉ có nghiệm 0.
:::

::: example ex:rft-count-roots
(a) Đa thức $x^5 - x$ có bậc 5, nên nó có nhiều nhất năm nghiệm. Ta tìm được ba nghiệm: $x^5 - x = x\left(x^4 - 1\right) = x\left(x^2 - 1\right)\left(x^2 + 1\right)$, với các nghiệm 0, 1 và $-1$. Nhân tử $x^2 + 1$ không có nghiệm, nên có đúng ba nghiệm.

(b) Phương trình $x^4 - 5x^2 + 4 = 0$ có nhiều nhất bốn nghiệm. Đặt $x^2 = t$, ta được $t^2 - 5t + 4 = (t - 1)(t - 4)$, nên $x^2 = 1$ hoặc $x^2 = 4$. Bốn nghiệm là $\pm 1$ và $\pm 2$, và chặn trên đạt được.
:::

## Đường thẳng nằm ngang

Các nghiệm của $p(x) - c$ là các số $x$ sao cho $p(x) = c$. Đó là hoành độ của các điểm mà đường thẳng $y = c$ cắt đồ thị của $p$.

::: corollary cor:rft-horizontal (Một đường thẳng nằm ngang cắt đồ thị nhiều nhất n lần)
Cho $p$ là một đa thức bậc $n \ge 1$ và $c$ là một số. Khi đó đường thẳng $y = c$ cắt đồ thị của $y = p(x)$ nhiều nhất $n$ lần.
:::

::: proof
Đa thức $p(x) - c$ chỉ khác $p$ ở hạng tử tự do. Vì $n \ge 1$, hạng tử tự do không phải là hạng tử cao nhất, nên $p(x) - c$ có cùng bậc $n$ và khác 0. Đường thẳng cắt đồ thị tại các điểm $(x, c)$ với $p(x) = c$, tức là tại các nghiệm của $p(x) - c$. Theo @thm:rft-at-most-n, có nhiều nhất $n$ điểm như vậy.
:::

::: example ex:rft-horizontal
Đa thức $p(x) = x^4 - 5x^2 + 4$ có bậc 4 (@fig:rft-horizontal). Đường thẳng $y = 2$ cắt đồ thị bốn lần: $x^4 - 5x^2 + 2 = 0$ cho $x^2 = \frac{5 \pm \sqrt{17}}{2}$, và cả hai giá trị đều dương. Đường thẳng $y = 5$ cắt nó hai lần: $x^4 - 5x^2 - 1 = 0$ cho $x^2 = \frac{5 + \sqrt{29}}{2}$, vì giá trị kia âm. Đường thẳng $y = -3$ không gặp đồ thị: $p(x) = \left(x^2 - \frac{5}{2}\right)^2 - \frac{9}{4} \ge -\frac{9}{4}$.
:::

::: figure fig:rft-horizontal {fig=s17-rft-horizontal width=0.8}
Đồ thị của $y = x^4 - 5x^2 + 4$ và ba đường thẳng nằm ngang. Số ở bên phải mỗi đường thẳng đếm các giao điểm: 4 với $y = 2$, 2 với $y = 5$ và 0 với $y = -3$. Không có đường thẳng nằm ngang nào cắt đồ thị này nhiều hơn 4 lần.
:::

Hệ quả cho ta một cách kiểm tra rằng một đồ thị không phải là đồ thị của một đa thức có bậc nhỏ. Một đường lượn sóng cắt trục $x$ hai mươi lần không thể là đồ thị của một đa thức bậc 10.

## Quá nhiều nghiệm

Đôi khi ta biết một đa thức có nhiều nghiệm, nhưng không biết chính xác bậc của nó. Ta chỉ biết một chặn trên. Khi đó định lí nói rằng đa thức bằng 0.

::: corollary cor:rft-zero (Quá nhiều nghiệm cho đa thức không)
Cho $p$ là một đa thức bằng 0 hoặc có bậc nhiều nhất là $n$. Nếu $p$ có nhiều hơn $n$ nghiệm khác nhau, thì $p$ là đa thức không: mọi hệ số của nó đều bằng 0.
:::

::: proof
Giả sử $p$ không phải là đa thức không. Khi đó $p$ có một bậc $m \le n$, và theo @thm:rft-at-most-n nó có nhiều nhất $m \le n$ nghiệm khác nhau. Điều này mâu thuẫn với giả thiết. Vậy $p$ là đa thức không.
:::

::: example ex:rft-zero-test
Hãy chứng minh $(x + 1)^2 - (x - 1)^2 - 4x$ là đa thức không mà không khai triển. Nó bằng 0 hoặc có bậc nhiều nhất là 2. Các giá trị của nó tại 0, 1 và 2 là $1 - 1 - 0 = 0$, $4 - 0 - 4 = 0$ và $9 - 1 - 8 = 0$. Vậy nó có ít nhất ba nghiệm, nhiều hơn 2, và theo @cor:rft-zero nó bằng 0. Vậy $(x + 1)^2 - (x - 1)^2 = 4x$ với mọi $x$.
:::

Đây là một chứng minh bằng các giá trị, và nó đúng. S15, Chương 3 đã cảnh báo rằng một phép kiểm tra bằng các giá trị không chứng minh được một phép khai triển. Sự khác biệt nằm ở số lượng: ở đây ta đã kiểm tra nhiều giá trị hơn số nghiệm mà chặn trên của bậc cho phép.

::: example ex:rft-hundred-roots
Đây là một phản ví dụ. Đa thức $(x - 1)(x - 2)(x - 3) \cdots (x - 100)$ có 100 nghiệm $1, 2, \ldots, 100$, và nó không phải là đa thức không: giá trị của nó tại 0 là $100 \cdot 99 \cdots 1$, khác 0. Không có mâu thuẫn nào, vì bậc của nó là 100. Riêng việc có nhiều nghiệm không chứng minh được gì: ta cần nhiều nghiệm hơn bậc.
:::

::: pitfall pit:rft-exactly-n
Định lí nói “nhiều nhất $n$ nghiệm”, không phải “đúng $n$ nghiệm”. Đa thức bậc ba $x^3 + x$ có một nghiệm thực, và đa thức bậc hai $x^2 + 1$ không có nghiệm nào. Một đa thức bậc $n$ có thể có ít hơn $n$ nghiệm, nên một danh sách ít hơn $n$ nghiệm có thể đã đầy đủ. Nhưng khi bạn đã tìm được $n$ nghiệm thì không còn nghiệm nào nữa.
:::

::: check chk:rft-at-most-n
1. Một đa thức bậc 6 có thể có bao nhiêu nghiệm? Hãy cho một đa thức bậc 6 không có nghiệm nào.
2. Tìm mọi nghiệm của $x^3 - 4x$. Vì sao không có thêm nghiệm nào?
3. Đa thức $p$ bằng 0 hoặc có bậc nhiều nhất là 3, và $p(1) = p(2) = p(3) = p(4) = 0$. $p$ là đa thức nào?
4. Đường thẳng $y = 7$ có thể cắt đồ thị của một đa thức bậc ba bốn lần không? Hãy giải thích.
:::

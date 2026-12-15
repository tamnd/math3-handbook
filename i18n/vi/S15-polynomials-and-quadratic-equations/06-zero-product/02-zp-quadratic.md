---
title: "Phương trình bậc hai"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/02-zp-quadratic.md
source_hash: "f661c04b"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương đã giải $x(x + 2) = 24$ bằng ba bước: chuyển mọi hạng tử sang vế trái, phân tích thành nhân tử, và dùng tính chất tích bằng không. Mục này đặt tên cho các đối tượng của phương pháp đó và chứng minh rằng nó tìm được mọi nghiệm.

## Phương trình bậc hai và nghiệm của nó

Phương trình $x^2 + 2x - 24 = 0$ là một ví dụ về loại phương trình mà phần còn lại của tập sách này nghiên cứu.

::: definition def:zp-quadratic-equation (Phương trình bậc hai)
Một **phương trình bậc hai** với ẩn $x$ là một phương trình mà ta có thể viết dưới dạng
$$ ax^2 + bx + c = 0, $$ {#eq:zp-standard}
trong đó $a$, $b$ và $c$ là các số và $a \ne 0$. Các số $a$, $b$ và $c$ là các hệ số của phương trình, và @eq:zp-standard là dạng chuẩn của nó.
:::

Vế trái của @eq:zp-standard là một đa thức bậc hai, như ở Chương 3. Điều kiện $a \ne 0$ là quan trọng. Nếu $a = 0$, phương trình là $bx + c = 0$, một phương trình bậc nhất, và S11 đã giải nó.

::: definition def:zp-root (Nghiệm)
Một số $r$ là một **nghiệm của đa thức** $p$ khi $p(r) = 0$. Các nghiệm của $p$ là các nghiệm của phương trình $p(x) = 0$, và ta cũng gọi chúng là các nghiệm của phương trình này.
:::

Vậy với một phương trình có dạng $p(x) = 0$, nghiệm của đa thức $p$ và nghiệm của phương trình là một. Ví dụ, 4 và $-6$ là các nghiệm của $x^2 + 2x - 24$, vì $16 + 8 - 24 = 0$ và $36 - 12 - 24 = 0$. Số 1 không phải là một nghiệm, vì $1 + 2 - 24 = -21$. Từ tiếng Anh “root” (rễ, gốc) đến từ các sách đại số cổ, trong đó ẩn là “gốc” của bình phương của nó (xem phần Ghi chú).

::: example ex:zp-which
Phương trình nào sau đây là phương trình bậc hai? Với mỗi phương trình bậc hai, hãy cho dạng chuẩn và các hệ số.

(a) $3x^2 - 5x + 2 = 0$. Phương trình này đã ở dạng chuẩn, với $a = 3$, $b = -5$ và $c = 2$.

(b) $x^2 = 7x$. Trừ $7x$ ở hai vế: $x^2 - 7x = 0$. Đây là phương trình bậc hai, với $a = 1$, $b = -7$ và $c = 0$.

(c) $(x - 1)(x + 3) = 5$. Khai triển và trừ 5: $x^2 + 2x - 8 = 0$. Đây là phương trình bậc hai, với $a = 1$, $b = 2$ và $c = -8$.

(d) $(x + 1)^2 = x^2 + 4$. Khai triển: $x^2 + 2x + 1 = x^2 + 4$. Khi trừ $x^2$ ở hai vế, bình phương mất đi và ta được $2x - 3 = 0$. Phương trình này là bậc nhất, không phải bậc hai, mặc dù lúc đầu nó có $x^2$. Nghiệm duy nhất của nó là $x = \frac{3}{2}$.

(e) $x^3 - x = 0$ không phải là phương trình bậc hai: nó có lập phương của ẩn. Mục 5 giải phương trình này.
:::

## Giải bằng cách phân tích thành nhân tử

Ví dụ mở đầu cho thấy một phương pháp. Ta viết nó thành một danh sách các bước.

1. Chuyển mọi hạng tử sang một vế, để vế kia bằng 0. Viết phương trình ở dạng chuẩn.
2. Phân tích vế trái thành các nhân tử bậc 1.
3. Dùng tính chất tích bằng không: một trong các nhân tử bằng 0.
4. Giải từng phương trình bậc nhất.
5. Thử lại mỗi nghiệm trong phương trình ban đầu.

Bước 5 không cần cho lập luận, vì mỗi bước đều cho một phương trình tương đương. Nhưng nó tìm ra các lỗi tính toán, và tốn ít công.

::: example ex:zp-factor-1
Giải $x^2 - x - 6 = 0$.

Ta cần hai số có tích $-6$ và tổng $-1$: đó là $-3$ và 2. Vậy
$$ x^2 - x - 6 = (x - 3)(x + 2) = 0, $$
và $x = 3$ hoặc $x = -2$. Thử lại: $9 - 3 - 6 = 0$ và $4 + 2 - 6 = 0$.
:::

Các nghiệm có một hình ảnh. Đồ thị của hàm số $y = x^2 - x - 6$ là tập hợp các điểm $(x, y)$ có $y = x^2 - x - 6$. Một nghiệm là một số $x$ tại đó $y = 0$, nên nó là một điểm mà đồ thị gặp trục $x$ (@fig:zp-roots-graph). Chương 9 nghiên cứu các đồ thị như vậy, các parabol.

::: figure fig:zp-roots-graph {fig=s15-zp-roots-graph width=0.5}
Đồ thị của $y = x^2 - x - 6$ gặp trục $x$ tại hai nghiệm, $-2$ và 3. Nó gặp trục $y$ tại hạng tử tự do, $-6$.
:::

::: example ex:zp-factor-2
Giải $2x^2 + 5x = 3$.

Bước 1: $2x^2 + 5x - 3 = 0$. Bước 2: theo phương pháp của Chương 5, ta tìm hai số có tích $2 \cdot (-3) = -6$ và tổng 5. Đó là 6 và $-1$, nên
$$ 2x^2 + 5x - 3 = 2x^2 + 6x - x - 3 = 2x(x + 3) - (x + 3) = (2x - 1)(x + 3). $$
Bước 3 và 4: $2x - 1 = 0$ hoặc $x + 3 = 0$, nên $x = \frac{1}{2}$ hoặc $x = -3$.

Bước 5: $2 \cdot \frac{1}{4} + \frac{5}{2} = \frac{1}{2} + \frac{5}{2} = 3$, và $2 \cdot 9 - 15 = 3$.
:::

::: example ex:zp-factor-3
Giải $x^2 = 16$ và $9x^2 - 4 = 0$.

Cả hai vế trái đều là hiệu hai bình phương (Chương 4). Thứ nhất, $x^2 - 16 = (x - 4)(x + 4) = 0$, nên $x = 4$ hoặc $x = -4$. Thứ hai, $9x^2 - 4 = (3x - 2)(3x + 2) = 0$, nên $x = \frac{2}{3}$ hoặc $x = -\frac{2}{3}$.
:::

::: example ex:zp-factor-4
Giải $x^2 - 10x + 25 = 0$.

Vế trái là một đa thức chính phương: $(x - 5)^2 = 0$. Cả hai nhân tử đều cho $x = 5$, nên 5 là nghiệm duy nhất. Ta nói 5 là một nghiệm kép, vì nhân tử $x - 5$ xuất hiện hai lần. Chương 8 quay lại với nghiệm kép.
:::

::: example ex:zp-factor-5
Giải $6x^2 = 15x$.

Chuyển các hạng tử sang một vế: $6x^2 - 15x = 0$. Nhân tử chung là $3x$, nên $3x(2x - 5) = 0$. Thừa số 3 không bao giờ bằng 0. Vậy $x = 0$ hoặc $x = \frac{5}{2}$.
:::

## Không quá hai nghiệm

Một số phương trình bậc hai có hai nghiệm, như trong @ex:zp-factor-1. Một số có một nghiệm, như trong @ex:zp-factor-4. Một số không có nghiệm nào: với mỗi số thực $x$ ta có $x^2 \ge 0$, nên $x^2 + 1 \ge 1$, và phương trình $x^2 + 1 = 0$ không có nghiệm thực. Một phương trình bậc hai có thể có ba nghiệm không? Mệnh đề sau nói là không.

::: proposition prop:zp-at-most-two (Nhiều nhất hai nghiệm)
Một phương trình bậc hai $ax^2 + bx + c = 0$ với $a \ne 0$ có nhiều nhất hai nghiệm khác nhau.
:::

::: proof
Giả sử phương trình có hai nghiệm khác nhau $r$ và $s$. Ta chỉ ra rằng mỗi nghiệm $t$ bằng $r$ hoặc bằng $s$.

Vì $r$ và $s$ là các nghiệm, nên
$$ ar^2 + br + c = 0 \qquad \text{và} \qquad as^2 + bs + c = 0. $$
Trừ phương trình thứ hai khỏi phương trình thứ nhất. Các hạng tử $c$ triệt tiêu:
$$ a(r^2 - s^2) + b(r - s) = 0. $$
Theo hiệu hai bình phương, $r^2 - s^2 = (r - s)(r + s)$, nên ta có thể đặt nhân tử chung $r - s$ ra ngoài:
$$ (r - s)\bigl(a(r + s) + b\bigr) = 0. $$
Vì $r \ne s$, nên nhân tử thứ nhất khác 0. Theo @thm:zp-zero-product, nhân tử thứ hai bằng 0: $a(r + s) + b = 0$. Vì $a \ne 0$, ta có thể chia cho $a$:
$$ r + s = -\frac{b}{a}. $$ {#eq:zp-sum-of-roots}
Bây giờ cho $t$ là một nghiệm, và giả sử $t \ne r$. Cùng phép tính đó với hai nghiệm khác nhau $r$ và $t$ cho $r + t = -\frac{b}{a}$. Vậy $r + t = r + s$, và $t = s$. Do đó mỗi nghiệm là $r$ hoặc $s$, và phương trình không có nghiệm thứ ba.
:::

Chứng minh cho nhiều hơn điều nó hứa. Đẳng thức @eq:zp-sum-of-roots nói rằng tổng của hai nghiệm khác nhau luôn bằng $-\frac{b}{a}$. Với $x^2 - x - 6 = 0$, các nghiệm 3 và $-2$ có tổng $1 = -\frac{-1}{1}$. Chương 11 nói về tổng này và về tích của các nghiệm.

Vậy khi ta đã tìm được hai nghiệm khác nhau của một phương trình bậc hai, ta đã tìm được tất cả các nghiệm. Đây là lí do phần mở đầu của chương chỉ có một hình chữ nhật.

::: pitfall pit:zp-half-answer (Một nửa đáp số)
Từ $x^2 = 16$, nhiều học sinh chỉ viết $x = 4$. Nhưng $(-4)^2 = 16$ cũng đúng. Hãy phân tích thành nhân tử, như trong @ex:zp-factor-3, và bạn sẽ được cả hai nghiệm. Chương 2 đã viết hai nghiệm của $x^2 = c$ với $c > 0$ là $\pm\sqrt{c}$.
:::

::: pitfall pit:zp-standard-first (Phân tích dạng chuẩn thành nhân tử)
Trong $x^2 + 2x = 24$, vế trái phân tích được thành $x(x + 2)$, nhưng điều này không giúp ích: vế phải là 24, không phải 0. Luôn đưa về dạng "đa thức $= 0$" trước khi phân tích thành nhân tử. Mục 3 chỉ ra điều gì sai nếu không làm vậy.
:::

::: check chk:zp-quadratic
1. Viết $x(2x - 1) = 3$ ở dạng chuẩn, và cho biết $a$, $b$ và $c$.
2. $(x - 2)^2 = x^2 + 1$ có phải là phương trình bậc hai không? Hãy giải nó.
3. Giải $x^2 + 3x - 10 = 0$ và $3x^2 = 12$.
4. $-1$ có phải là một nghiệm của $x^2 + 4x + 3$ không? 1 có phải là một nghiệm không?
:::

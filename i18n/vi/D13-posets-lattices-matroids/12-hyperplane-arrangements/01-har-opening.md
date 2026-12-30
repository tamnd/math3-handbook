---
title: "Ba nhát cắt trên một chiếc bánh"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/01-har-opening.md
source_hash: "35e9aa54"
translator: agent
reviewed_by: ""
---

Cắt một chiếc bánh dẹt bằng ba nhát cắt thẳng, mỗi nhát chạy ngang qua cả chiếc bánh. Bạn được bao nhiêu phần? Điều đó phụ thuộc vào các nhát cắt, và @fig:har-cuts cho thấy bốn trường hợp. Trong chương này, mọi tập gồm các đường thẳng, các mặt phẳng hay các siêu phẳng đều hữu hạn. Mục này chỉ đếm và tính; phần còn lại của chương đưa ra các chứng minh.

## Bốn vị trí của ba đường thẳng

Hãy coi chiếc bánh là mặt phẳng thực $\mathbb{R}^2$ và các nhát cắt là ba đường thẳng $a$, $b$, $c$. Nếu không kể đến hình dạng của các phần, có bốn trường hợp.

1. Không có hai đường thẳng nào song song, và không có điểm nào nằm trên cả ba đường thẳng. Các đường thẳng cắt nhau tại ba điểm $ab$, $ac$ và $bc$, và chúng chia mặt phẳng thành $7$ phần.
2. Ba đường thẳng đi qua cùng một điểm $abc$. Chúng chia mặt phẳng thành $6$ phần.
3. Hai đường thẳng $a$ và $b$ song song, còn $c$ cắt chúng tại các điểm $ac$ và $bc$. Lần này cũng có $6$ phần.
4. Ba đường thẳng song song. Chúng không cắt nhau ở đâu cả và cho $4$ phần.

Số phần không phụ thuộc vào các góc hay các khoảng cách giữa các đường thẳng. Nó chỉ phụ thuộc vào việc những đường thẳng nào cắt nhau và có bao nhiêu đường thẳng đi qua mỗi giao điểm.

## Thứ tự của các giao

Trong từng trường hợp, lấy tập $L$ gồm mặt phẳng $\mathbb{R}^2$, ba đường thẳng và các điểm mà tại đó có ít nhất hai đường thẳng cắt nhau. Sắp tập này theo quan hệ bao hàm ngược: $x \le y$ khi $y \subseteq x$. Mặt phẳng là phần tử nhỏ nhất, tiếp theo là các đường thẳng, còn các điểm ở trên cùng. Hàng dưới của @fig:har-cuts cho thấy bốn tập sắp thứ tự này.

Bây giờ hãy tính hàm Möbius $\mu(x) = \mu(\mathbb{R}^2, x)$ bằng hệ thức truy hồi @eq:mob-recursion. Mặt phẳng có $\mu = 1$. Mỗi đường thẳng chỉ phủ mặt phẳng, nên nó có $\mu = -1$. Một điểm $x$ nằm trên $k$ đường thẳng thì nằm phía trên mặt phẳng và $k$ đường thẳng này trong thứ tự, nên
$$ \mu(x) = -(1 - k) = k - 1 . $$
Gán cho mỗi phần tử $x$ của $L$ trọng số $t^{\dim x}$, trong đó $\dim x$ là $2$, $1$ hoặc $0$, rồi cộng lại:
$$ \sum_{x \in L} \mu(x) \, t^{\dim x} = t^2 - 3t + \sum_{\text{điểm } x} \bigl(k(x) - 1\bigr) , $$
trong đó $k(x)$ là số đường thẳng đi qua điểm $x$. Bốn trường hợp cho bảng sau.

| Trường hợp | Các điểm | Đa thức | Giá trị tại $t = -1$ | Số phần |
| --- | --- | --- | --- | --- |
| 1 | $ab$, $ac$, $bc$ | $t^2 - 3t + 3$ | $7$ | $7$ |
| 2 | $abc$ | $t^2 - 3t + 2$ | $6$ | $6$ |
| 3 | $ac$, $bc$ | $t^2 - 3t + 2$ | $6$ | $6$ |
| 4 | không có | $t^2 - 3t$ | $4$ | $4$ |

Trong từng trường hợp, giá trị tại $t = -1$ là số phần. Các trường hợp 2 và 3 có hai tập sắp thứ tự khác nhau nhưng cùng một đa thức. @sec:har-intersections gọi đa thức này là đa thức đặc trưng, và @sec:har-supersolvable nêu tên định lý đứng sau hai cột cuối.

## Các điểm trên một trường hữu hạn

Thay $\mathbb{R}$ bằng trường $\mathbb{F}_p$ có $p$ phần tử, với $p$ là một số nguyên tố, và giữ nguyên phương trình của các đường thẳng. Trong trường hợp 1, lấy các đường thẳng $x = 0$, $y = 0$ và $x + y = 1$. Một điểm $(x, y)$ của $\mathbb{F}_p^2$ không nằm trên đường thẳng nào trong số đó khi $x \neq 0$, $y \neq 0$ và $y \neq 1 - x$. Với $x = 1$, còn lại $p - 1$ giá trị $y \neq 0$. Với mỗi giá trị trong $p - 2$ giá trị $x \notin \{0, 1\}$, còn lại $p - 2$ giá trị của $y$. Vậy số điểm không nằm trên đường thẳng nào là
$$ (p - 1) + (p - 2)^2 = p^2 - 3p + 3 , $$
tức là đa thức của trường hợp 1 tại $t = p$. @sec:har-finite-field chứng minh rằng điều này đúng với mọi hệ phương trình có hệ số nguyên và mọi số nguyên tố đủ lớn.

::: check chk:har-opening

1. Hai đường thẳng cắt nhau tại một điểm. Tìm tập sắp thứ tự $L$, các giá trị của $\mu$, đa thức và số phần.
2. Lấy ba đường thẳng của trường hợp 1 và thêm một đường thẳng thứ tư đi qua điểm $ab$ và không song song với $c$. Tìm các điểm, đa thức và giá trị của nó tại $t = -1$.
3. Trong trường hợp 4, lấy các đường thẳng $x = 0$, $x = 1$ và $x = 2$ trong $\mathbb{F}_p^2$ với $p \ge 3$. Đếm các điểm không nằm trên đường thẳng nào, và so sánh với đa thức của trường hợp 4 tại $t = p$.
:::

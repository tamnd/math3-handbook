---
title: "Cộng và trừ"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/03-poly-adding.md
source_hash: "fbc1bdf1"
translator: agent
reviewed_by: ""
---

Một khung ảnh được cắt ra từ một tấm gỗ. Viền ngoài của khung là một hình chữ nhật $x + 6$ cm nhân $x + 4$ cm, và lỗ để đặt ảnh là $x$ cm nhân $x - 2$ cm. Sau này ta sẽ thấy các diện tích là $x^2 + 10x + 24$ và $x^2 - 2x$ cm². Diện tích phần gỗ là hiệu
$$ \left(x^2 + 10x + 24\right) - \left(x^2 - 2x\right) = 12x + 24. $$
Hai diện tích là đa thức bậc hai, nhưng hiệu của chúng là đa thức bậc nhất: các hạng tử $x^2$ triệt tiêu nhau. Trong mục này ta học cách cộng và trừ các đa thức, và ta xem khi nào bậc giảm xuống.

## Tổng của hai đa thức

Để cộng hai đa thức, ta viết mọi hạng tử của chúng trong một tổng, rồi thu gọn các hạng tử đồng dạng.

::: example ex:poly-add
Cho $p = 2x^2 + 3x + 1$ và $q = x^2 - 5x + 4$. Khi đó
$$ p + q = 2x^2 + 3x + 1 + x^2 - 5x + 4 = (2 + 1)x^2 + (3 - 5)x + (1 + 4) = 3x^2 - 2x + 5. $$
:::

Việc viết các đa thức thành cột, mỗi cột cho một lũy thừa của $x$, sẽ giúp ích, giống như ta viết các số thành cột để cộng chúng. Một lũy thừa bị thiếu thì có hệ số 0.

$$ \begin{array}{rrrrr} & 3x^3 & +\,0x^2 & -\,4x & +\,7 \\ + & x^3 & +\,2x^2 & +\,4x & -\,1 \\ \hline & 4x^3 & +\,2x^2 & +\,0x & +\,6 \end{array} $$

Vậy $\left(3x^3 - 4x + 7\right) + \left(x^3 + 2x^2 + 4x - 1\right) = 4x^3 + 2x^2 + 6$. Các hạng tử chứa $x$ triệt tiêu nhau, và dạng chuẩn không có hạng tử chứa $x$.

Ở dạng cột, một đa thức là một danh sách các hệ số, và ta cộng các danh sách theo từng vị trí. @fig:poly-degree-drop cho thấy điều này dưới dạng một bảng, với các cột cho $x^3$, $x^2$, $x$ và 1.

::: figure fig:poly-degree-drop {fig=s15-poly-degree-drop width=0.9}
Bảng hệ số của hai tổng. (a) $p = 2x^3 + x - 3$ và $q = x^2 - x + 5$ có bậc 3 và 2. Tổng giữ hệ số cao nhất 2 của $p$, nên bậc của nó là 3. (b) $p = 2x^3 + x - 3$ và $r = -2x^3 + 4x^2 + 1$ có cùng bậc 3, và tổng các hệ số cao nhất của chúng bằng 0. Cột tô màu của tổng bằng 0, và bậc giảm xuống 2.
:::

## Đa thức đối và hiệu

*Đa thức đối* của một đa thức $q$ là đa thức $-q$, có các hệ số là các số đối của các hệ số của $q$. Chẳng hạn $-\left(x^2 - 5x + 4\right) = -x^2 + 5x - 4$. Tổng $q + (-q)$ bằng 0, vì mỗi cặp hệ số có tổng bằng 0.

Để trừ $q$ khỏi $p$, ta cộng với đa thức đối: $p - q = p + (-q)$. Vậy ta đổi dấu mọi hạng tử của $q$ rồi cộng. Dấu ngoặc quanh $q$ là quan trọng: dấu trừ tác động lên toàn bộ $q$.

::: example ex:poly-subtract
(a) $\left(3x^2 + 2x - 1\right) - \left(x^2 - 4x + 5\right) = 3x^2 + 2x - 1 - x^2 + 4x - 5 = 2x^2 + 6x - 6$.

(b) Diện tích của khung ảnh ở đầu mục: $\left(x^2 + 10x + 24\right) - \left(x^2 - 2x\right) = x^2 + 10x + 24 - x^2 + 2x = 12x + 24$.

(c) $\left(x^3 - 1\right) - \left(x^3 - x\right) = x - 1$.
:::

::: pitfall pit:poly-subtract
Lỗi thường gặp nhất với đa thức là mất dấu trong một phép trừ. Dấu trừ trước một dấu ngoặc đổi dấu mọi hạng tử trong ngoặc, không chỉ hạng tử đầu tiên.

| Sai | Đúng |
| --- | --- |
| $(5x + 3) - (2x + 1) = 3x + 4$ | $(5x + 3) - (2x + 1) = 5x + 3 - 2x - 1 = 3x + 2$ |
| $x^2 - (x - 4) = x^2 - x - 4$ | $x^2 - (x - 4) = x^2 - x + 4$ |
:::

## Bậc của một tổng

Trong @fig:poly-degree-drop, tổng của một đa thức bậc 3 và một đa thức bậc 2 có bậc 3. Tổng của hai đa thức bậc 3 có thể có bậc 2. Đây là quy tắc tổng quát.

::: proposition prop:poly-degree-sum (Bậc của một tổng)
Cho $p$ và $q$ là các đa thức khác 0, có bậc $m$ và $n$.

1. Nếu $p + q \ne 0$ thì bậc của $p + q$ nhiều nhất bằng số lớn hơn trong hai số $m$ và $n$.
2. Nếu $m \ne n$ thì bậc của $p + q$ bằng số lớn hơn trong hai số $m$ và $n$.
3. Nếu $m = n$ thì bậc của $p + q$ nhỏ hơn $n$ khi và chỉ khi tổng các hệ số cao nhất của $p$ và $q$ bằng 0.
:::

::: proof
Giả sử $m \ge n$. Trường hợp kia cũng như vậy, với $p$ và $q$ đổi thứ tự. Viết $p$ và $q$ ở dạng chuẩn, và thêm một hạng tử có hệ số 0 cho mỗi lũy thừa bị thiếu. Khi đó
$$ p = a_mx^m + \cdots + a_1x + a_0, \qquad q = b_mx^m + \cdots + b_1x + b_0, $$
trong đó $a_m \ne 0$. Nếu $n < m$ thì các hệ số $b_k$ của $q$ với $k > n$ bằng 0; nếu $n = m$ thì $b_m \ne 0$. Ta thu gọn các hạng tử đồng dạng trong $p + q$:
$$ p + q = \left(a_m + b_m\right)x^m + \cdots + \left(a_1 + b_1\right)x + \left(a_0 + b_0\right). $$
Tổng này không có lũy thừa nào của $x$ cao hơn $x^m$. Vậy nếu $p + q \ne 0$ thì bậc của nó nhiều nhất là $m$. Điều này chứng minh khẳng định 1.

Nếu $m > n$ thì $b_m = 0$, và hệ số của $x^m$ trong $p + q$ là $a_m + 0 = a_m \ne 0$. Vậy bậc của $p + q$ là $m$. Điều này chứng minh khẳng định 2.

Nếu $m = n$ thì hệ số của $x^m$ trong $p + q$ là $a_m + b_m$. Khi $a_m + b_m \ne 0$, bậc của $p + q$ là $m$. Khi $a_m + b_m = 0$, hạng tử chứa $x^m$ mất đi, và bậc nhỏ hơn $m$, hoặc $p + q = 0$. Điều này chứng minh khẳng định 3.
:::

Điều tương tự đúng với một hiệu, vì $p - q = p + (-q)$, và $-q$ có cùng bậc với $q$. Trong một hiệu của hai đa thức cùng bậc, bậc giảm xuống khi và chỉ khi các hệ số cao nhất bằng nhau. Khung ảnh ở đầu mục là một ví dụ: cả hai diện tích đều có hệ số cao nhất 1, nên bậc của hiệu nhỏ hơn 2.

::: example ex:poly-degree-sum
(a) $\left(x^4 + 3x\right) + \left(2x^2 - 1\right)$ có bậc 4, theo khẳng định 2.

(b) $\left(3x^2 + x\right) + \left(-3x^2 + 5\right) = x + 5$ có bậc 1. Bậc giảm đi 1.

(c) $\left(x^2 + x\right) - \left(x^2 + x - 7\right) = 7$ có bậc 0. Bậc giảm đi 2.

(d) $\left(2x - 1\right) + \left(1 - 2x\right) = 0$. Ở đây tổng không có bậc.
:::

::: pitfall pit:poly-degree-sum-add
Đừng cộng các bậc khi lấy tổng. Tổng $\left(x^2 + 1\right) + \left(x^3 + 1\right) = x^3 + x^2 + 2$ có bậc 3, không phải 5. Các bậc cộng lại khi lấy tích, như ta sẽ thấy trong Mục 4.
:::

## Các tấm ghép có dấu

Các tấm ghép cũng có thể biểu diễn phép trừ. Ta dùng các tấm màu nhạt cho các hạng tử dương và các tấm màu đậm cho các hạng tử âm. Một tấm màu nhạt và một tấm màu đậm cùng loại tạo thành một cặp triệt tiêu: gộp lại chúng biểu thị 0, và ta có thể bỏ chúng đi. @fig:poly-tiles-sum cho thấy tổng $\left(2x^2 + x - 3\right) + \left(-x^2 + 2x + 1\right)$.

::: figure fig:poly-tiles-sum {fig=s15-poly-tiles-sum width=0.9}
Tổng $\left(2x^2 + x - 3\right) + \left(-x^2 + 2x + 1\right)$ bằng các tấm ghép. Các tấm màu nhạt là dương và các tấm màu đậm là âm. Các vòng tròn đánh dấu các cặp triệt tiêu: một cặp tấm $x^2$ và một cặp hình vuông nhỏ. Các tấm còn lại biểu diễn $x^2 + 3x - 2$.
:::

Vì ta cộng các hệ số, và các hệ số là các số, nên phép cộng đa thức có các tính chất của phép cộng các số: $p + q = q + p$, $(p + q) + r = p + (q + r)$, $p + 0 = p$ và $p + (-p) = 0$.

::: check chk:poly-adding
1. Tính $\left(4x^3 - x + 2\right) + \left(x^2 + x - 5\right)$ và $\left(4x^3 - x + 2\right) - \left(x^2 + x - 5\right)$.
2. Tìm lỗi: $\left(x^2 - 3x\right) - \left(2x^2 - x + 1\right) = -x^2 - 4x + 1$.
3. Các đa thức $p$ và $q$ có bậc 5. Bậc của $p + q$ có thể là bao nhiêu?
4. Tìm một đa thức $q$ sao cho $\left(3x^2 - x\right) + q = x + 4$.
:::

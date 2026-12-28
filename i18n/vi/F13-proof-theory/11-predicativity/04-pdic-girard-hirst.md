---
title: "Một lũy thừa của ω tốn một bước nhảy"
source: content/F13-proof-theory/11-predicativity/04-pdic-girard-hirst.md
source_hash: "f321b048"
translator: agent
reviewed_by: ""
---

Giả sử bạn tin vào một thứ tự $X$: không dãy vô hạn nào giảm trong nó. Khi đó bạn có tin vào cả $\omega^X$ không? Trong Chương 4, những bước như vậy, hết bước này đến bước khác, đã dẫn từ $\omega$ đến mọi số thứ tự dưới $\varepsilon_0$. Bây giờ ta hỏi một bước có giá bao nhiêu. Ta tìm những tập hợp mà một chứng minh của “nếu $X$ là thứ tự tốt thì $\omega^X$ cũng vậy” phải có, và ta tìm chúng trên lý thuyết yếu $\mathsf{RCA}_0$ của Chương 10.

## Hai dạng của thứ tự tốt

Một thứ tự của một tập $A$ các số được cho dưới dạng một tập các cặp, và ta viết $x <_X y$. Thứ tự ấy là *tuyến tính* nếu hai phần tử khác nhau bất kỳ của $A$ so sánh được với nhau. Trong @sec:soar-five, nó là một thứ tự tốt nếu mỗi tập con khác rỗng của $A$ có một phần tử đầu tiên. Trong Chương 3, thay vào đó, ta đã xét các dãy giảm. Trong $\mathsf{RCA}_0$, hai dạng này nói cùng một điều, nhưng một trong hai chiều cần cẩn thận đôi chút.

::: lemma lem:pdic-well-order-forms (Hai dạng của thứ tự tốt) {lean="none: Mathlib có chính định lý này, nhưng không có các lý thuyết về số và tập hợp với hai loại biến"}
Với mỗi thứ tự tuyến tính $X$ của một tập $A$ các số, $\mathsf{RCA}_0$ chứng minh: mỗi tập khác rỗng $Z \subseteq A$ có một phần tử đầu tiên khi và chỉ khi không có hàm $g$ nào sao cho $g(i + 1) <_X g(i)$ với mọi $i$.
:::

::: proof
Ta làm việc trong $\mathsf{RCA}_0$. Cho $Z$ là một tập khác rỗng không có phần tử đầu tiên. Gọi $g(0)$ là số nhỏ nhất trong $Z$, và gọi $g(i + 1)$ là số $z$ nhỏ nhất trong $Z$ có $z <_X g(i)$. Hàm này tồn tại theo @lem:soar-recursion, và nó giảm.

Bây giờ cho $g$ là một hàm giảm. Ta muốn lấy tập giá trị của nó làm tập $Z$. Nhưng trong $\mathsf{RCA}_0$, một đơn ánh không nhất thiết có tập giá trị (@ex:soar-range-of-f). Vì vậy ta chuyển sang một phần của dãy. Các phần tử của dãy là những số khác nhau. Chỉ có $b + 1$ số không vượt quá $b$, nên trong $b + 2$ phần tử bất kỳ có một phần tử lớn hơn $b$ *xét như một số*. Đặt $h(0) = g(0)$, và gọi $h(n + 1)$ là phần tử tiếp theo của dãy sau $h(n)$ mà xét như một số thì lớn hơn $h(n)$. Hàm $h$ vẫn giảm trong $X$, nhưng các số của nó tăng, nên $h(n) \ge n$. Vậy $z$ thuộc tập giá trị của $h$ khi và chỉ khi $h(n) = z$ với một $n \le z$ nào đó. Đây là một điều kiện bị chặn, nên tập giá trị là một tập hợp. Nó không có phần tử đầu tiên.
:::

::: definition def:pdic-omega-power (Thứ tự $\omega^X$) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Cho $X$ là một thứ tự tuyến tính của một tập hợp số. Các phần tử của $\omega^X$ là các tổng hữu hạn $\omega^{x_1} + \dots + \omega^{x_l}$ với các phần tử $x_1 \ge x_2 \ge \dots \ge x_l$ của $X$. Để so sánh hai tổng, hãy lấy vị trí đầu tiên mà chúng khác nhau. Tổng có số mũ nhỏ hơn ở đó thì nhỏ hơn. Nếu không có vị trí nào như vậy thì tổng ngắn hơn là tổng nhỏ hơn.
:::

Đây là phép so sánh của @def:onot-code. Một tổng là một danh sách hữu hạn các số, nên $\mathsf{RCA}_0$ lập được tập $\omega^X$ và thứ tự của nó, và chứng minh rằng thứ tự này tuyến tính. Ta viết $\omega^x \cdot n$ thay cho $n$ số hạng bằng nhau.

::: example ex:pdic-omega-three (Một thứ tự có ba phần tử)
Cho $X$ có các phần tử $a < b < c$. Mỗi phần tử của $\omega^X$ là $\omega^c \cdot i + \omega^b \cdot j + \omega^a \cdot k$ với các số tự nhiên $i, j, k$, và ta so sánh trước hết $i$, rồi $j$, rồi $k$. Vậy $\omega^X$ có kiểu $\omega^3$. Một dãy giảm là
$$ \omega^c , \quad \omega^b \cdot 2 + \omega^a , \quad \omega^b \cdot 2 , \quad \omega^b + \omega^a \cdot 1000 , \quad \omega^b + \omega^a \cdot 999 , \quad \dots $$
Dãy này phải kết thúc, vì $X$ không có dãy giảm nào. Nhưng hãy nhìn các số mũ đầu tiên. Đó là $c, b, b, b, \dots$, và chúng chỉ thỉnh thoảng mới giảm. Số mũ đầu tiên có thay đổi thêm một lần nữa không? Không giai đoạn nào cho bạn thấy điều này từ các tổng đã có đến lúc đó.
:::

::: theorem thm:pdic-girard-hirst (Một lũy thừa, một bước nhảy) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Trên $\mathsf{RCA}_0$, các điều sau đây tương đương.

1. Lý thuyết $\mathsf{ACA}_0$.
2. Với mỗi thứ tự tuyến tính $X$ của một tập hợp số: nếu $X$ là thứ tự tốt thì $\omega^X$ là thứ tự tốt.
:::

*Từ 1 đến 2.* Đây là @exr:onot-descent-back. Cho $M_0 > M_1 > M_2 > \dots$ là một dãy giảm trong $\omega^X$. Nếu số mũ ở một vị trí nào đó thay đổi hết lần này đến lần khác trong khi mọi số mũ đứng trước nó đứng yên thì các số mũ này cho ta một dãy giảm trong $X$. Nếu không thì ở mỗi vị trí $p$ có một số mũ cuối cùng $c_p$, và dãy $c_1, c_2, \dots$ giảm ngặt vô hạn lần. Bước phải trả giá là dãy $(c_p)$. Câu hỏi của ví dụ, “số mũ ở vị trí $p$ có thay đổi nữa không?”, được đặt ra cho mỗi $p$. Tiên đề nội hàm số học trả lời tất cả các câu hỏi này cùng một lúc, và $\mathsf{ACA}_0$ có phép quy nạp mà chứng minh dùng đến.

Chiều kia mới là chiều khó. Nguyên lý này chỉ nói về các thứ tự, mà ta phải lấy được các tập hợp từ nó.

## Kế hoạch

Ta làm việc trong $\mathsf{RCA}_0$ và thừa nhận 2. Theo @lem:soar-range, chỉ cần chỉ ra rằng mỗi đơn ánh $f$ có một tập giá trị. Ta đi theo con đường sau đây.

1. Từ $f$, ta làm ra một thứ tự tuyến tính $X$ của các số.
2. Mỗi dãy giảm trong $X$ sẽ cho ta biết tập giá trị của $f$.
3. Ta không nhìn thấy một dãy giảm nào trong $X$. Nhưng ta viết ra được một dãy như vậy trong $\omega^{X'}$, trong đó $X'$ là $X$ với một thay đổi nhỏ.
4. Theo nguyên lý, $X'$ có một dãy giảm, và dãy ấy cho ta một dãy giảm trong $X$.

Từ mà cả chứng minh dựa vào là từ sau đây. Cho $n \le s$. Ta nói rằng $n$ *đúng tại $s$* nếu $f(k) > f(n)$ với mọi $k$ có $n < k \le s$, và $n$ là một số *đúng* nếu nó đúng tại mọi $s \ge n$. Vậy $n$ là số đúng nếu không giá trị nào về sau nhỏ hơn $f(n)$. Mỗi số $s$ đúng tại $s$. Nếu $n$ là số đúng thì câu hỏi một số $v \le f(n)$ có phải là một giá trị của $f$ hay không được quyết định bởi $f(0), \dots, f(n)$. Vậy các số đúng chính là những gì ta muốn có. Nhưng nói rằng $n$ là số đúng là nói một điều về *mọi* giai đoạn về sau.

::: example ex:pdic-true-numbers (Hàm của Chương 10)
Lấy hàm của @ex:soar-range-of-f: $f(0) = 2$, $f(1) = 0$, $f(2) = 5$, $f(3) = 3$, và $f(j) = 2j$ với $j \ge 4$. Số 0 không phải là số đúng, vì $f(1) < f(0)$. Số 2 đúng tại 2, nhưng không đúng tại 3, vì $f(3) < f(2)$. Các số đúng là $1, 3, 4, 5, \dots$
:::

*Thứ tự $X$.* Với $n < m$, ta đặt $m <_X n$ nếu $n$ đúng tại $m$, và $n <_X m$ trong trường hợp còn lại. Hãy hình dung các số đến từng số một. Số mới $m$ được đặt ở dưới mọi số đúng tại $m$, và ở trên mọi số khác. Trong ví dụ, điều này cho ta

$$ 0 <_X 2 <_X \dots <_X 6 <_X 5 <_X 4 <_X 3 <_X 1 . $$ {#eq:pdic-order-example}

Các số đúng tạo thành một dãy giảm bắt đầu từ trên cùng. @fig:pdic-girard-hirst cho thấy hàm này và thứ tự này.

::: figure fig:pdic-girard-hirst {fig=f13-pdic-girard-hirst width=0.95}
Ở trên là các giá trị của $f$ trong @ex:pdic-true-numbers. Một chấm đặc là một số đúng: không chấm nào ở bên phải nó nằm thấp hơn. Ở dưới là cùng những số ấy theo thứ tự $X$, từ nhỏ đến lớn. Các số đúng giảm từ đầu bên phải, còn các số 0 và 2 đứng ở bên trái.
:::

## Chứng minh từ thứ tự đến tập hợp

::: proof {of=thm:pdic-girard-hirst}
Ta chứng minh trong $\mathsf{RCA}_0$ rằng từ 2 suy ra 1. Cho $f$ là một đơn ánh.

*Bước 1: $X$ là một thứ tự tuyến tính.* Định nghĩa là một công thức bị chặn với tham số $f$, nên $X$ là một tập hợp. Trong hai số khác nhau có đúng một số nhỏ hơn. Cho $a <_X b$ và $b <_X c$. Khi đó $a$, $b$ và $c$ là những số khác nhau, và ta chỉ ra $a <_X c$. Ta xét số lớn nhất trong ba số này.

- *Số ấy là $a$.* Khi đó $b$ đúng tại $a$. Nếu $b < c$ thì $b <_X c$ nói rằng $b$ không đúng tại $c$. Nhưng $c < a$, mâu thuẫn. Vậy $c < b$, và $c$ đúng tại $b$. Nói riêng, $f(c) < f(b)$. Mọi giá trị ở các số lớn hơn $b$ và không vượt quá $a$ đều lớn hơn $f(b)$, nên $c$ đúng tại $a$, và $a <_X c$.
- *Số ấy là $b$.* Khi đó $a$ không đúng tại $b$, và $c$ đúng tại $b$. Nếu $c < a$ thì $c$ đúng tại $a$, nên $a <_X c$. Nếu $a < c$, lấy $k$ với $a < k \le b$ và $f(k) < f(a)$. Nếu $k \le c$ thì $a$ không đúng tại $c$. Nếu $k > c$ thì $f(c) < f(k) < f(a)$, và $a$ lại không đúng tại $c$. Vậy $a <_X c$.
- *Số ấy là $c$.* Khi đó $b$ không đúng tại $c$, và ta chỉ ra rằng $a$ không đúng tại $c$. Nếu $a < b$ thì $a$ không đúng tại $b$, nên cũng không đúng tại $c$. Nếu $b < a$ thì $b$ đúng tại $a$, nhưng có một $k$ với $a < k \le c$ mà $f(k) < f(b)$. Vì $f(b) < f(a)$, số $a$ không đúng tại $c$.

*Bước 2: một dãy giảm trong $X$ cho ta tập giá trị của $f$.* Cho $x_0 >_X x_1 >_X x_2 >_X \dots$ là một hàm giảm trong $X$.

- Mỗi $x_i$ là một số đúng. Giả sử $n = x_i$ không phải là số đúng, và lấy $k > n$ với $f(k) < f(n)$. Khi đó $n$ không đúng tại bất kỳ $m \ge k$ nào, nên $n <_X m$ với mọi $m$ như vậy. Do đó chỉ các số nhỏ hơn $k$ mới đứng trước $n$ trong $X$. Nhưng $k + 1$ số $x_{i + 1}, \dots, x_{i + k + 1}$ khác nhau và đều đứng trước $n$, mâu thuẫn.
- Ta có $x_i < x_{i + 1}$. Nếu $x_{i + 1} < x_i$ thì $x_{i + 1} <_X x_i$ nói rằng $x_{i + 1}$ không đúng tại $x_i$, nhưng nó là số đúng.
- Vậy $f(x_i) < f(x_{i + 1})$, vì $x_i$ là số đúng, và do đó $f(x_i) \ge i$.

Bây giờ cho $v$ là một số. Với $k > x_v$, ta có $f(k) > f(x_v) \ge v$. Vậy $v$ là một giá trị của $f$ khi và chỉ khi $f(k) = v$ với một $k \le x_v$ nào đó. Đây là một điều kiện bị chặn với các tham số $f$ và $(x_i)$, và vì vậy tập giá trị của $f$ tồn tại.

*Bước 3: một dãy giảm trong $\omega^{X'}$.* Gọi $n_1 < n_2 < \dots < n_k = s$ là các số đúng tại $s$. Khi đó
$$ n_k <_X \dots <_X n_2 <_X n_1 , \qquad f(n_1) < f(n_2) < \dots < f(n_k) . $$
Vậy ở mỗi giai đoạn, ta có một dãy giảm hữu hạn trong $X$. Dãy này thay đổi thế nào khi $s + 1$ đến? Một số không đúng tại $s$ thì vẫn ở ngoài. Trong các số còn lại, những số có $f(n_j) < f(s + 1)$ ở lại. Đó là một phần đầu $n_1, \dots, n_i$, với $0 \le i \le k$. Sau đó $s + 1$ được thêm vào làm số cuối cùng. Vậy hoặc danh sách dài ra, hoặc nó mất một vài số ở cuối và nhận một số cuối cùng mới. Ta biến danh sách thành một tổng nhỏ đi trong cả hai trường hợp.

Thứ tự $X'$ có hai bản sao $(n, 0) < (n, 1)$ của mỗi số $n$. Các bản sao của những số khác nhau được sắp như các số ấy trong $X$. Và $X'$ có một phần tử mới $T$ ở trên mọi phần tử khác. Đặt
$$ a_s = \omega^T \cdot (f(n_1) + 1) + \sum_{j < k} \omega^{(n_j, 0)} \cdot \bigl( f(n_{j + 1}) - f(n_j) \bigr) + \omega^{(s, 1)} . $$ {#eq:pdic-falling-sum}
Các số mũ giảm, và mỗi hệ số là một số dương, nên đây là một phần tử của $\omega^{X'}$. Ta so sánh $a_{s + 1}$ với $a_s$. Viết $v = f(s + 1)$. Hai tổng có cùng các số hạng ở trước vị trí mà ta nêu ra.

- *Mọi số ở lại, $i = k$.* Tổng $a_s$ kết thúc bằng $\omega^{(s, 1)}$. Trong $a_{s + 1}$, ở vị trí này là $\omega^{(s, 0)} \cdot (v - f(s)) + \omega^{(s + 1, 1)}$. Số mũ $(s, 0)$ nhỏ hơn $(s, 1)$, nên $a_{s + 1} < a_s$.
- *Một số ở lại và một số ra đi, $0 < i < k$.* Cả hai tổng có số mũ $(n_i, 0)$, trong $a_s$ với hệ số $f(n_{i + 1}) - f(n_i)$ và trong $a_{s + 1}$ với hệ số $v - f(n_i)$. Vì $n_i$ ở lại và $n_{i + 1}$ ra đi, $f(n_i) < v < f(n_{i + 1})$. Vậy hệ số giảm, và $a_{s + 1} < a_s$.
- *Mọi số ra đi, $i = 0$.* Khi đó $v < f(n_1)$, và hệ số của $\omega^T$ giảm từ $f(n_1) + 1$ xuống $v + 1$.

*Bước 4: kết thúc.* Dãy $(a_s)$ được tính từ $f$, nên nó tồn tại, và $\omega^{X'}$ không phải là thứ tự tốt. Theo 2, $X'$ không phải là thứ tự tốt. Theo @lem:pdic-well-order-forms, có một dãy giảm trong $X'$. Hãy bỏ $T$ đi, vì nó chỉ có thể là phần tử đầu tiên của dãy. Mỗi số có hai bản sao. Vậy nếu trong phần còn lại, cứ hai phần tử ta lấy một và quên đi bản sao nào đã được dùng, thì ta được một dãy giảm trong $X$. Theo bước 2, hàm $f$ có một tập giá trị.
:::

::: example ex:pdic-falling-sums (Các tổng cho hàm của Chương 10)
Đối với hàm của @ex:pdic-true-numbers, các tổng đầu tiên là

| $s$ | đúng tại $s$ | $a_s$ |
| --- | --- | --- |
| 0 | 0 | $\omega^T \cdot 3 + \omega^{(0, 1)}$ |
| 1 | 1 | $\omega^T + \omega^{(1, 1)}$ |
| 2 | 1, 2 | $\omega^T + \omega^{(1, 0)} \cdot 5 + \omega^{(2, 1)}$ |
| 3 | 1, 3 | $\omega^T + \omega^{(1, 0)} \cdot 3 + \omega^{(3, 1)}$ |
| 4 | 1, 3, 4 | $\omega^T + \omega^{(1, 0)} \cdot 3 + \omega^{(3, 0)} \cdot 5 + \omega^{(4, 1)}$ |

Cả ba trường hợp đều xảy ra. Từ 0 sang 1, mọi số ra đi. Từ 2 sang 3, số 2 ra đi, và hệ số giảm từ 5 xuống 3. Từ 3 sang 4, danh sách dài ra. Dãy $x_i$ của bước 2 có thể là $1, 3, 4, 5, \dots$ Số 1 có phải là một giá trị của $f$ không? Hãy nhìn $f(k)$ với $k \le x_1 = 3$: không. Số 2 có phải là một giá trị không? Hãy nhìn $k \le x_2 = 4$: có, $f(0) = 2$.
:::

## Các hàm lớn hơn có giá cao hơn

Nguyên lý trong mục này có một dạng tổng quát. Với một hàm $F$ biến mỗi thứ tự thành một thứ tự lớn hơn, mệnh đề “nếu $X$ là thứ tự tốt thì $F(X)$ là thứ tự tốt” là **nguyên lý thứ tự tốt cho một hàm số thứ tự** $F$. Ta biết rằng $\omega^X$ có giá đúng bằng bước nhảy của một tập. Các hàm Veblen tiếp theo có giá bao nhiêu?

Gọi $\varepsilon_X$ là thứ tự của các biểu thức mà các tổng và các lũy thừa của $\omega$ làm ra từ những ký hiệu mới $\varepsilon_x$, một ký hiệu cho mỗi $x$ thuộc $X$. Gọi $\varphi_X(0)$ là thứ tự của các biểu thức của @sec:pdic-codes với các chỉ số lấy từ $X$ thay cho các mã. (Phép so sánh là phép so sánh tự nhiên. Marcone và Montalbán trình bày các chi tiết.)

::: theorem thm:pdic-well-ordering-principles (Các nguyên lý cho ε và φ) {lean="none: phát biểu không kèm chứng minh"}
Trên $\mathsf{RCA}_0$:

1. mệnh đề “nếu $X$ là thứ tự tốt thì $\varepsilon_X$ là thứ tự tốt” tương đương với “với mỗi tập $Y$, có tập gồm mọi cặp $(n, i)$ mà $n$ thuộc bước nhảy thứ $i$ của $Y$”;
2. mệnh đề “nếu $X$ là thứ tự tốt thì $\varphi_X(0)$ là thứ tự tốt” tương đương với $\mathsf{ATR}_0$.
:::

Ta không chứng minh điều này ở đây. Các chứng minh nằm trong bài báo của A. Marcone và A. Montalbán [@marcone2011], Định lý 1.7 và Định lý 1.2. Kết quả thứ hai là của H. Friedman. Vậy một lũy thừa của $\omega$ tốn một bước nhảy, hàm $\varepsilon$ tốn $\omega$ bước nhảy, như trong @ex:soar-all-jumps, và các hàm có chỉ số lấy từ $X$ tốn những bước nhảy được lặp lại dọc theo các thứ tự tốt. Trong @exr:pdic-epsilon-descent, bạn thấy $\omega$ bước nhảy ấy từ đâu mà ra.

::: check chk:pdic-girard-hirst

1. Cho $f$ có các giá trị $4, 1, 6, 3, 9$ tại $0, \dots, 4$, và $f(j) = 2j$ với $j \ge 5$. Sắp các số $0, \dots, 4$ theo thứ tự $X$.
2. Với cùng hàm $f$ ấy, viết ra $a_3$ và $a_4$.
3. Bước 2 của chứng minh chỉ ra rằng một phần tử của một dãy giảm là số đúng. Vì sao như vậy chưa đủ để nói rằng $\mathsf{RCA}_0$ chứng minh rằng có một dãy giảm?
:::

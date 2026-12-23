---
title: Thứ tự tốt
source: content/F3-set-theory/03-well-orders-ordinals/01-wo-well-orders.md
source_hash: "102bc993"
translator: agent
reviewed_by: ""
---

Hãy viết các số tự nhiên thành một hàng: $0, 1, 2, 3$, v.v. Bây giờ đặt một điểm mới $\infty$ ở cuối hàng, sau tất cả các số đó. Thứ tự mới vẫn có một phần tử đầu tiên, và mỗi phần tử trừ phần tử cuối đều có một phần tử tiếp theo. Mỗi phần khác rỗng của nó có một phần tử nhỏ nhất, như trong $\mathbb{N}$. Vậy thứ tự này hành xử giống $\mathbb{N}$, nhưng dài hơn. Mục này định nghĩa các thứ tự có tính chất đó, tức là các thứ tự tốt, và đưa ra những ví dụ đầu tiên.

## Thứ tự tuyến tính ngặt

Trong F1, Mục 6.6, một thứ tự bộ phận (@def:partial-order) là một quan hệ $\le$ có tính phản xạ, phản đối xứng và bắc cầu. Trong chương này làm việc với quan hệ ngặt $<$ thì dễ hơn.

Một *thứ tự tuyến tính ngặt* trên một tập $W$ là một quan hệ $<$ trên $W$ có ba tính chất, với mọi $x, y, z \in W$:

1. nó không phản xạ: $x \not< x$;
2. nó bắc cầu: nếu $x < y$ và $y < z$ thì $x < z$;
3. hai phần tử bất kỳ đều so sánh được: $x < y$ hoặc $x = y$ hoặc $y < x$.

Từ một thứ tự toàn phần $\le$ của F1 (@def:total-order) bạn nhận được một thứ tự tuyến tính ngặt: $x < y$ khi $x \le y$ và $x \ne y$. Theo chiều ngược lại, $x \le y$ khi $x < y$ hoặc $x = y$. Vậy hai dạng này mang cùng một thông tin, và ta dùng cả hai. Do tính không phản xạ và tính bắc cầu, nhiều nhất một trong ba trường hợp của tính chất 3 xảy ra.

## Thứ tự tốt

::: definition def:wo-well-order (Thứ tự tốt)
Một **thứ tự tốt** trên một tập $W$ là một thứ tự tuyến tính ngặt $<$ trên $W$ sao cho mỗi tập con khác rỗng của $W$ có một phần tử nhỏ nhất. Khi đó cặp $(W, <)$ là một *tập được sắp tốt*.
:::

::: lean def:wo-well-order
:::

Phần tử nhỏ nhất của một tập con $S$ là một phần tử $m \in S$ với $m \le s$ với mỗi $s \in S$ (@def:least-element). Nhờ tính so sánh được, nó cũng là một phần tử $m \in S$ mà không có $s \in S$ nào nằm dưới nó. Phần tử nhỏ nhất của $S$ là duy nhất.

::: example ex:wo-first-examples (Các thứ tự tốt)
1. Mỗi thứ tự tuyến tính ngặt trên một tập hữu hạn là một thứ tự tốt. Một tập con hữu hạn khác rỗng có một phần tử nhỏ nhất: hãy so sánh lần lượt từng phần tử của nó.
2. Tập $\mathbb{N}$ với thứ tự thông thường là một thứ tự tốt. Đây là nguyên lý sắp thứ tự tốt của F1 (@thm:well-ordering).
3. Đặt $W = \mathbb{N} \cup \{\infty\}$, trong đó $n < \infty$ với mỗi $n \in \mathbb{N}$. Một tập con khác rỗng $S$ của $W$ hoặc chứa một số tự nhiên, và khi đó số tự nhiên nhỏ nhất của nó là phần tử nhỏ nhất của nó, hoặc $S = \{\infty\}$. Vậy $W$ là một thứ tự tốt.
4. Đặt $W = \{0, 1\} \times \mathbb{N}$, trong đó $(i, m) < (j, n)$ khi $i < j$, hoặc $i = j$ và $m < n$. Đây là hai bản sao của $\mathbb{N}$, bản này nối tiếp bản kia. Một tập con khác rỗng $S$ có một phần tử nhỏ nhất: nếu $S$ giao với bản sao thứ nhất thì lấy phần tử nhỏ nhất ở đó; nếu không thì lấy phần tử nhỏ nhất của $S$ trong bản sao thứ hai.
:::

Ta vẽ một thứ tự tốt thành một hàng điểm đi từ trái sang phải. Một bản sao của $\mathbb{N}$ được vẽ với điểm $n$ ở vị trí $1 - 2^{-n}$ của một khoảng có độ dài 1. Khi đó các điểm dồn dần về đầu bên phải của khoảng, và mỗi điểm có một điểm tiếp theo. @fig:wo-opening ở đầu chương vẽ bốn thứ tự tốt theo cách này. Đó là $\mathbb{N}$, rồi $\mathbb{N}$ với một điểm sau nó, rồi hai bản sao của $\mathbb{N}$, và cuối cùng là một bản sao của $\mathbb{N}$ cho mỗi số tự nhiên, bản này nối tiếp bản kia.

## Các thứ tự không phải là thứ tự tốt

::: example ex:wo-not-well (Các thứ tự không phải là thứ tự tốt)
1. Các số nguyên $\mathbb{Z}$ với thứ tự thông thường. Tập các số nguyên âm không có phần tử nhỏ nhất: dưới $-n$ có $-n - 1$.
2. Các số hữu tỉ trong $[0, 1]$ với thứ tự thông thường. Tập $\{1, \tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{8}, \dots\}$ không có phần tử nhỏ nhất. Ở đây toàn bộ tập có một phần tử nhỏ nhất là 0, nhưng một tập con thì không.
3. Tập $\mathbb{N}$ với thứ tự ngược, trong đó $m$ đứng trước $n$ khi $m > n$. Toàn bộ tập không có phần tử nhỏ nhất theo thứ tự này.
:::

@fig:wo-not-well vẽ hai ví dụ đầu.

::: figure fig:wo-not-well {fig=f3-wo-not-well width=0.95}
Hai thứ tự tuyến tính không phải là thứ tự tốt. Trên: trong $\mathbb{Z}$, các số nguyên âm, tô màu, không có phần tử nhỏ nhất. Dưới: trong các số hữu tỉ của $[0, 1]$, các điểm $1, \tfrac{1}{2}, \tfrac{1}{4}$, v.v., tô màu, dồn dần về 0 và không có phần tử nhỏ nhất, mặc dù 0 là phần tử nhỏ nhất của toàn bộ tập.
:::

Ví dụ 2 cho thấy kiểm tra toàn bộ tập là chưa đủ: định nghĩa đòi hỏi một phần tử nhỏ nhất cho mỗi tập con khác rỗng.

::: pitfall
Một thứ tự tốt không giống với một thứ tự trong đó mỗi phần tử chỉ có hữu hạn phần tử nằm dưới nó. Trong $\mathbb{N} \cup \{\infty\}$, phần tử $\infty$ có vô hạn phần tử nằm dưới nó, và thứ tự vẫn là một thứ tự tốt. Điều mà một thứ tự tốt cấm là một dãy đi xuống vô hạn, không phải một dãy đi lên vô hạn.
:::

## Các tính chất của thứ tự tốt

::: proposition prop:wo-basic-facts (Các tính chất của thứ tự tốt)
Cho $(W, <)$ là một tập được sắp tốt.

1. Mỗi tập con $A$ của $W$ được sắp tốt bởi thu hẹp của $<$ trên $A$.
2. Nếu $W$ khác rỗng thì nó có một phần tử nhỏ nhất.
3. Mỗi phần tử $x$ không phải là phần tử lớn nhất của $W$ có một phần tử liền sau: một phần tử $x' > x$ mà không có phần tử nào nằm thực sự giữa $x$ và $x'$.
4. Không có dãy $x_0 > x_1 > x_2 > \dots$ nào trong $W$.
:::

::: proof
1. Thu hẹp là một thứ tự tuyến tính ngặt, và một tập con khác rỗng của $A$ là một tập con khác rỗng của $W$, nên nó có một phần tử nhỏ nhất.
2. Lấy $S = W$ trong định nghĩa.
3. Tập $\{y \in W : y > x\}$ khác rỗng, vì $x$ không phải là phần tử lớn nhất. Phần tử nhỏ nhất $x'$ của nó lớn hơn $x$, và một phần tử $y$ với $x < y < x'$ sẽ thuộc tập này và nằm dưới phần tử nhỏ nhất của nó.
4. Tập $\{x_0, x_1, x_2, \dots\}$ sẽ có một phần tử nhỏ nhất $x_k$, mà $x_{k+1} < x_k$ cũng thuộc tập này.
:::

::: lean prop:wo-basic-facts
:::

Phần 3 không có phiên bản tương ứng cho phần tử liền trước. Trong $\mathbb{N} \cup \{\infty\}$, phần tử $\infty$ không có phần tử liền trước: nằm dưới nó là các số tự nhiên, và không có số lớn nhất. Các điểm loại này là các giới hạn của @sec:wo-burali-forti.

Chiều ngược lại của phần 4 cũng đúng: một thứ tự tuyến tính không có dãy giảm vô hạn là một thứ tự tốt. Chứng minh của nó chọn lần lượt các số hạng của một dãy giảm, và nó dùng một dạng yếu của tiên đề chọn, mà Chương 7 phát biểu (@exr:wo-descending).

## Tích từ điển

Ví dụ 4 ở trên là một trường hợp của một quy tắc chung. Cho $(A, <_A)$ và $(B, <_B)$ là các thứ tự tuyến tính ngặt. *Thứ tự từ điển* trên $A \times B$ là
$$ (a, b) < (a', b') \iff a <_A a', \text{ hoặc } a = a' \text{ và } b <_B b' . $$ {#eq:wo-lex}
Nó so sánh các tọa độ thứ nhất, và chỉ nhìn tới các tọa độ thứ hai khi các tọa độ thứ nhất bằng nhau, như cách một cuốn từ điển xử lý các chữ cái của hai từ.

::: proposition prop:wo-lex-product (Tích của các thứ tự tốt)
Nếu $A$ và $B$ được sắp tốt thì $A \times B$ với thứ tự từ điển được sắp tốt.
:::

::: proof
Thứ tự này là một thứ tự tuyến tính ngặt: mỗi tính chất suy ra từ cùng tính chất đó của $<_A$ và $<_B$. Cho $S \subseteq A \times B$ khác rỗng. Gọi $a_0$ là phần tử nhỏ nhất của tập các tọa độ thứ nhất $\{a : (a, b) \in S \text{ với một } b \text{ nào đó}\}$. Gọi $b_0$ là phần tử nhỏ nhất của $\{b : (a_0, b) \in S\}$, một tập khác rỗng. Khi đó $(a_0, b_0) \in S$. Mỗi $(a, b) \in S$ có $a_0 \le a$, và nếu $a = a_0$ thì $b_0 \le b$. Vậy $(a_0, b_0)$ là phần tử nhỏ nhất của $S$.
:::

::: lean prop:wo-lex-product
:::

Với $\mathbb{N} \times \mathbb{N}$, thứ tự đi qua toàn bộ hàng các $(0, n)$ trước khi tới $(1, 0)$, như @fig:wo-lex-plane cho thấy. Điểm $(1, 0)$ có vô hạn điểm nằm dưới nó, và mỗi điểm $(m, 0)$ với $m \ge 1$ không có phần tử liền trước. Đây là hàng thứ tư của @fig:wo-opening.

::: figure fig:wo-lex-plane {fig=f3-wo-lex-plane width=0.8}
Tập $\mathbb{N} \times \mathbb{N}$ với thứ tự từ điển. Cặp $(m, n)$ nằm ở cột $n$ của hàng $m$. Thứ tự chạy dọc hàng 0 qua vô hạn điểm, và chỉ sau đó mới đi sang hàng 1, theo mũi tên nét đứt. Mỗi hàng là một bản sao của $\mathbb{N}$, và các hàng nối tiếp nhau.
:::

## Kiểm tra một thứ tự tốt hữu hạn

Với một quan hệ trên một tập hữu hạn, định nghĩa cho ta một phép kiểm tra. Một thứ tự tuyến tính ngặt trên một tập hữu hạn liệt kê các phần tử của tập theo thứ tự tăng dần, và một thứ tự tốt cũng vậy. Vì thế ta tìm một phần tử nhỏ nhất, bỏ nó đi, và lặp lại.

::: algorithm alg:wo-check (Một quan hệ hữu hạn có phải là thứ tự tốt không?)
1. cho $R$ là một quan hệ trên tập hữu hạn $W$, và cho $L$ là một danh sách rỗng
2. trong khi $W$ khác rỗng
3. | tìm $x \in W$ với $x \mathrel{R} y$ và không có $y \mathrel{R} x$ với mỗi $y \in W$ mà $y \ne x$, và không có $x \mathrel{R} x$
4. | nếu không có $x$ như vậy: trả về “không phải thứ tự tốt”
5. | thêm $x$ vào cuối $L$, và bỏ $x$ khỏi $W$
6. trả về $L$, các phần tử theo thứ tự tăng dần
:::

Nếu thuật toán trả về một danh sách thì $R$ đúng chính xác từ mỗi phần tử của danh sách tới mỗi phần tử đứng sau nó: đó là thứ tự của danh sách, một thứ tự tốt. Nếu $R$ là một thứ tự tốt thì bước 3 tìm được phần tử nhỏ nhất của phần còn lại, nên thuật toán trả về một danh sách. Mỗi vòng kiểm tra nhiều nhất $n^2$ cặp, nên thời gian nhiều nhất là $n^3$ bước với $n$ phần tử. Gói `examples/F3/wellorder` lưu một quan hệ trên $\{0, 1, \dots, N - 1\}$ dưới dạng một bảng boolean `Less`. Vòng lặp là:

```go file=examples/F3/wellorder/wellorder.go region=check
rest := make([]int, r.N)
for i := range rest {
    rest[i] = i
}
var list []int
for len(rest) > 0 {
    x, ok := r.least(rest)
    if !ok {
        return nil, false // this nonempty set has no least element
    }
    list = append(list, x)
    next := rest[:0]
    for _, y := range rest {
        if y != x {
            next = append(next, y)
        }
    }
    rest = next
}
```

Vị trí của một phần tử trong danh sách $L$ là số phần tử nằm dưới nó. @sec:wo-order-types gọi số này là kiểu thứ tự của đoạn nằm dưới phần tử đó.

::: check chk:wo-well-orders
1. Tập $\{1 - \tfrac{1}{n} : n \ge 1\}$ với thứ tự thông thường của $\mathbb{Q}$ có phải là một thứ tự tốt không? Còn $\{\tfrac{1}{n} : n \ge 1\}$ thì sao?
2. Trong $\{0, 1\} \times \mathbb{N}$ với thứ tự từ điển, phần tử nào là phần tử liền sau của $(0, 5)$? Những phần tử nào không có phần tử liền trước?
3. Hãy chạy @alg:wo-check bằng tay trên quan hệ $2 \mathrel{R} 0$, $2 \mathrel{R} 1$, $0 \mathrel{R} 1$ trên $\{0, 1, 2\}$.
:::

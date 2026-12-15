---
title: Định nghĩa đệ quy
source: content/F1-proofs/07-induction/05-recursive-definitions.md
source_hash: "9539254e"
translator: agent
reviewed_by: ""
---

Một trò đố có một chồng đĩa trên một cái cọc, và bạn phải chuyển cả chồng sang một cọc khác, mỗi lần một đĩa. Gọi $a_n$ là số lần chuyển cho một chồng $n$ đĩa. Giả sử luật chơi cho $a_0 = 0$ và $a_{n+1} = 2a_n + 1$: để chuyển $n + 1$ đĩa, bạn chuyển $n$ đĩa trên cùng ra chỗ khác, chuyển đĩa lớn nhất, rồi chuyển $n$ đĩa kia trở lại lên trên nó. Hai dòng này xác định từng giá trị của dãy, giá trị này sau giá trị kia:
$$ a_0 = 0, \quad a_1 = 1, \quad a_2 = 3, \quad a_3 = 7, \quad a_4 = 15, \quad a_5 = 31 . $$
Các giá trị đều nhỏ hơn các lũy thừa của 2 một đơn vị, và quy nạp chứng minh điều đó. Bước cơ sở: $a_0 = 0 = 2^0 - 1$. Bước quy nạp: nếu $a_k = 2^k - 1$ thì $a_{k+1} = 2(2^k - 1) + 1 = 2^{k+1} - 1$. Vậy $a_n = 2^n - 1$ với mỗi $n$.

Ở đây dãy đến trước, dưới dạng một quy tắc cho mỗi giá trị từ giá trị đứng trước nó, còn công thức đến sau, cùng với một chứng minh bằng quy nạp. Mục này nghiên cứu những quy tắc như vậy. Chúng định nghĩa hầu hết các dãy trong cuốn sách này, và quy nạp là công cụ để chứng minh các sự kiện về chúng.

## Định nghĩa bằng đệ quy

Một **định nghĩa đệ quy** của một dãy $(a_n)_{n \in \mathbb{N}}$ (@def:sequence) cho hai thứ:

1. giá trị ban đầu $a_0$, và
2. một quy tắc cho $a_{k+1}$ từ $k$ và $a_k$, với mỗi $k \in \mathbb{N}$.

Một số định nghĩa đệ quy dùng nhiều hơn một giá trị đứng trước, như các số Fibonacci ở dưới đây. Khi đó chúng cho số giá trị ban đầu bằng số vị trí mà quy tắc lùi lại.

Một quy tắc như vậy có định nghĩa một dãy không? Ở đây ẩn hai câu hỏi. Có một dãy tuân theo quy tắc không, và có phải chỉ có một dãy như vậy không? Câu hỏi thứ hai có câu trả lời ngắn.

::: proposition prop:recursion-unique (Định nghĩa đệ quy có một nghiệm duy nhất)
Cho $(a_n)$ và $(b_n)$ là hai dãy với $a_0 = b_0$. Cho $g$ là một hàm, và giả sử $a_{k+1} = g(k, a_k)$ và $b_{k+1} = g(k, b_k)$ với mỗi $k \in \mathbb{N}$. Khi đó $a_n = b_n$ với mỗi $n \in \mathbb{N}$.
:::

::: proof
Quy nạp theo $n$. Bước cơ sở $a_0 = b_0$ là một giả thiết. Nếu $a_k = b_k$ thì $a_{k+1} = g(k, a_k) = g(k, b_k) = b_{k+1}$.
:::

::: lean prop:recursion-unique
:::

Câu hỏi thứ nhất, về sự tồn tại, có vẻ không cần chứng minh: tính $a_0$, rồi $a_1$, rồi $a_2$, và cứ tiếp tục. Nhưng “cứ tiếp tục” là phần cần cẩn thận, vì một hàm trên $\mathbb{N}$ là một tập các cặp (@def:function), và ta phải chỉ ra rằng có một tập chứa tất cả các cặp cùng một lúc. Chương 11 xây dựng tập này từ các tiên đề của lý thuyết tập hợp. Cho đến lúc đó, ta dùng các định nghĩa đệ quy một cách tự do, và ta biết rằng mỗi định nghĩa cho nhiều nhất một dãy.

## Tổng, tích và lũy thừa

Dấu ba chấm trong “$1 + 2 + \dots + n$” đòi người đọc đoán quy luật. Một định nghĩa đệ quy loại bỏ việc đoán.

::: definition def:sum-notation
Cho $a_1, a_2, a_3, \dots$ là các số. **Ký hiệu tổng** $\sum_{i=1}^{n} a_i$ được định nghĩa bằng đệ quy theo $n$:
$$ \sum_{i=1}^{0} a_i = 0, \qquad \sum_{i=1}^{k+1} a_i = \left( \sum_{i=1}^{k} a_i \right) + a_{k+1} . $$
Ta đọc nó là “tổng các $a_i$ với $i$ từ 1 đến $n$”.
:::

Vậy $\sum_{i=1}^{3} a_i = ((0 + a_1) + a_2) + a_3$, tức là $a_1 + a_2 + a_3$. Tổng không có số hạng nào bằng 0, gọi là tổng rỗng. Với tổng rỗng, đẳng thức $\sum_{i=1}^{n} i = n(n + 1)/2$ cũng đúng với $n = 0$. Chữ $i$ là một biến ràng buộc, giống như biến của một lượng từ: $\sum_{i=1}^{n} i^2$ và $\sum_{j=1}^{n} j^2$ là cùng một số. Cùng định nghĩa đó dùng được với các cận khác, chẳng hạn $\sum_{i=0}^{n}$ hay $\sum_{i=m}^{n}$. Với ký hiệu này, @prop:finite-geometric-sum được viết là $\sum_{i=0}^{n} r^i = (r^{n+1} - 1)/(r - 1)$.

::: definition def:product-notation
**Ký hiệu tích** $\prod_{i=1}^{n} a_i$ được định nghĩa bởi
$$ \prod_{i=1}^{0} a_i = 1, \qquad \prod_{i=1}^{k+1} a_i = \left( \prod_{i=1}^{k} a_i \right) \cdot a_{k+1} . $$
:::

Tích rỗng bằng 1, không phải 0, vì cùng lý do mà tổng rỗng bằng 0: nhân với 1 không thay đổi gì, cũng như cộng với 0 không thay đổi gì. Lũy thừa cũng theo cùng khuôn mẫu: $x^0 = 1$ và $x^{k+1} = x^k \cdot x$. Các quy tắc $x^{m+n} = x^m x^n$ và $(x^m)^n = x^{mn}$ suy ra bằng quy nạp theo $n$ (@exr:ind-power-laws).

::: definition def:factorial
**Giai thừa** của $n \in \mathbb{N}$ được định nghĩa bởi $0! = 1$ và $(k + 1)! = (k + 1) \cdot k!$. Vậy $n! = \prod_{i=1}^{n} i$.
:::

Các giá trị đầu tiên là $1, 1, 2, 6, 24, 120, 720$. Chúng tăng nhanh: $10! = 3628800$, và $20!$ xấp xỉ $2.4 \cdot 10^{18}$. Một từ máy 64 bit chứa được $20!$ nhưng không chứa được $21!$. Trong Go, định nghĩa trở thành một vòng lặp giữ giá trị $k!$ và nhân nó với $k$ tiếp theo:

```go file=examples/F1/recursion/recursion.go region=factorial
f := uint64(1) // 0! = 1
for k := 1; k <= n; k++ {
    f *= uint64(k) // k! = k * (k-1)!
}
return f
```

## Các số Fibonacci

Năm 1202, Leonardo xứ Pisa, về sau được gọi là Fibonacci, đưa một câu đố về thỏ vào cuốn sách số học của ông. Mỗi cặp thỏ sinh ra một cặp mới mỗi tháng, kể từ tháng thứ hai của nó. Sau $n$ tháng có bao nhiêu cặp thỏ? Câu trả lời là dãy tiếp theo.

::: definition def:fibonacci
Các **số Fibonacci** $F_n$ được định nghĩa bởi
$$ F_0 = 0, \qquad F_1 = 1, \qquad F_{k+2} = F_{k+1} + F_k \text{ với mỗi } k \in \mathbb{N} . $$
:::

Quy tắc lùi lại hai vị trí, nên định nghĩa cho hai giá trị ban đầu. Các giá trị đầu tiên là

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $F_n$ | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 |

Một quy tắc dùng hai giá trị đứng trước cũng định nghĩa nhiều nhất một dãy: nếu hai dãy tuân theo nó và bằng nhau tại 0 và 1, thì quy nạp mạnh cho thấy chúng bằng nhau ở mọi chỗ. Các sự kiện về số Fibonacci có được nhờ quy nạp, và thường là quy nạp mạnh, vì quy tắc dùng hai giá trị đứng trước. Sau đây là một sự kiện có kèm hình vẽ, @fig:fibonacci-squares.

::: proposition prop:fibonacci-squares (Một tổng các bình phương của số Fibonacci)
Với mỗi $n \in \mathbb{N}$,
$$ F_1^2 + F_2^2 + \dots + F_n^2 = F_n F_{n+1} . $$
:::

::: proof
Quy nạp theo $n$. Với $n = 0$, vế trái là tổng rỗng 0 và vế phải là $F_0 F_1 = 0$. Giả sử khẳng định đúng với $k$. Khi đó
$$ \sum_{i=1}^{k+1} F_i^2 = F_k F_{k+1} + F_{k+1}^2 = F_{k+1} (F_k + F_{k+1}) = F_{k+1} F_{k+2} , $$
và đó là khẳng định với $k + 1$.
:::

::: figure fig:fibonacci-squares {fig=f1-fibonacci-squares width=0.56}
Các hình vuông có cạnh $1, 1, 2, 3, 5, 8$ lấp đầy một hình chữ nhật 8 nhân 13, nên $1 + 1 + 4 + 9 + 25 + 64 = 8 \cdot 13 = 104$. Mỗi hình vuông mới đặt lên cạnh dài của hình chữ nhật trước nó.
:::

Hình vẽ cho thấy bước quy nạp. Một hình chữ nhật $F_k$ nhân $F_{k+1}$, cùng với một hình vuông cạnh $F_{k+1}$ đặt trên cạnh dài của nó, tạo thành một hình chữ nhật $F_{k+1}$ nhân $F_k + F_{k+1} = F_{k+2}$.

Bảng gợi ý rằng các số Fibonacci tăng lên, nhưng chậm hơn các lũy thừa của 2. Chứng minh của chặn tiếp theo dùng quy nạp mạnh với hai bước cơ sở.

::: proposition prop:fibonacci-bound (Một chặn cho các số Fibonacci)
Với mỗi $n \in \mathbb{N}$, $F_n < 2^n$.
:::

::: proof
Bằng quy nạp mạnh. Các bước cơ sở: $F_0 = 0 < 1 = 2^0$ và $F_1 = 1 < 2 = 2^1$. Bước quy nạp: cho $k \geq 1$ và giả sử $F_j < 2^j$ với mỗi $j \leq k$. Khi đó
$$ F_{k+1} = F_k + F_{k-1} < 2^k + 2^{k-1} < 2^k + 2^k = 2^{k+1} . $$
Bước này dùng $k - 1$, và $k - 1$ nằm trong phạm vi vì $k \geq 1$. Vậy nó bao quát mỗi $n \geq 2$, còn các bước cơ sở bao quát 0 và 1.
:::

## Tính toán bằng đệ quy

Một định nghĩa đệ quy cũng là một chương trình. Viết nguyên như vậy, định nghĩa của $F_n$ trở thành một hàm gọi chính nó hai lần:

```go file=examples/F1/recursion/recursion.go region=fib-rec
*calls++
if n < 2 {
    return uint64(n) // F_0 = 0, F_1 = 1
}
return FibRec(n-1, calls) + FibRec(n-2, calls)
```

Hàm này đúng, theo @prop:recursion-unique: nó tuân theo quy tắc và các giá trị ban đầu, nên nó trả về $F_n$. Nhưng nó chậm. Lời gọi cho $F_5$ gọi $F_4$ và $F_3$, lời gọi cho $F_4$ lại gọi $F_3$ lần nữa, và cứ thế. Bộ đếm `calls` đếm số lời gọi. Gọi $c_n$ là số lời gọi cho $F_n$. Khi đó $c_0 = c_1 = 1$ và $c_{k+2} = 1 + c_{k+1} + c_k$.

::: proposition prop:ind-fib-calls (Chi phí của phép đệ quy)
Với mỗi $n \in \mathbb{N}$, hàm đệ quy thực hiện $c_n = 2F_{n+1} - 1$ lời gọi.
:::

::: proof
Bằng quy nạp mạnh. Với $n = 0$ và $n = 1$: $2F_1 - 1 = 1$ và $2F_2 - 1 = 1$. Với $k + 2$, trong đó $k \in \mathbb{N}$, giả sử khẳng định đúng với $k$ và $k + 1$. Khi đó
$$ c_{k+2} = 1 + (2F_{k+2} - 1) + (2F_{k+1} - 1) = 2(F_{k+2} + F_{k+1}) - 1 = 2F_{k+3} - 1 . $$
:::

Vậy hàm này thực hiện nhiều lời gọi hơn cả độ lớn của đáp số: với $F_{30} = 832040$, nó thực hiện $2F_{31} - 1 = 2692537$ lời gọi. Một phương pháp tốt hơn giữ hai giá trị cuối cùng và đi dọc theo dãy.

::: algorithm alg:fib-iter (Tính số Fibonacci bằng phép lặp)
1. cho $n \in \mathbb{N}$
2. đặt $(a, b) = (0, 1)$
3. lặp lại $n$ lần
4. | đặt $(a, b) = (b, a + b)$
5. trả về $a$
:::

Sau $k$ vòng lặp, $(a, b) = (F_k, F_{k+1})$. Đây là một khẳng định về mỗi $k$, và quy nạp theo $k$ chứng minh nó: nó đúng với $k = 0$, và một vòng lặp biến $(F_k, F_{k+1})$ thành $(F_{k+1}, F_k + F_{k+1}) = (F_{k+1}, F_{k+2})$. Một mệnh đề luôn đúng ở mỗi vòng của một vòng lặp là một bất biến vòng lặp, và quy nạp là cách chứng minh một bất biến như vậy. Trong Go:

```go file=examples/F1/recursion/recursion.go region=fib-iter
a, b := uint64(0), uint64(1) // (F_0, F_1)
for k := 0; k < n; k++ {
    a, b = b, a+b // (F_k, F_{k+1}) becomes (F_{k+1}, F_{k+2})
}
return a
```

Vòng lặp thực hiện $n$ phép cộng. Với các từ máy 64 bit, nó tính được $F_n$ cho đến $F_{93} = 12200160415121876738$; $F_{94}$ không vừa.

::: pitfall pit:ind-bad-recursion
Một quy tắc chỉ định nghĩa một dãy bằng đệ quy nếu nó cho mỗi giá trị từ các giá trị đứng trước, và nếu nó có đủ giá trị ban đầu. Quy tắc $a_{k+2} = a_{k+1} + a_k$ với một giá trị ban đầu duy nhất $a_0 = 0$ không xác định một dãy: dãy toàn số 0 tuân theo nó, và $(F_n)$ và $(2F_n)$ cũng vậy. Quy tắc $a_n = a_{2n} - n$ cho $a_n$ từ một giá trị đứng sau. Nó nói $a_2 = a_1 + 1$ và $a_4 = a_2 + 2$, nhưng không có gì xác định $a_1$, $a_3$ hay $a_5$, nên có nhiều dãy tuân theo nó. Trước khi dùng một định nghĩa đệ quy, hãy viết nó sao cho mỗi giá trị đến từ các giá trị đứng trước, và đếm số giá trị ban đầu mà quy tắc cần.
:::

::: check chk:ind-recursion
1. Hãy tính $\sum_{i=1}^{4} i^3$ và $\prod_{i=1}^{4} (2i - 1)$.
2. Theo quy ước về tổng rỗng, $\sum_{i=5}^{4} i$ bằng bao nhiêu?
3. Hãy tính $F_{11}$ và $F_{12}$, và kiểm tra @prop:fibonacci-squares với $n = 6$.
4. Hàm đệ quy thực hiện bao nhiêu lời gọi để tính $F_{10}$?
:::

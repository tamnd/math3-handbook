---
title: Ước chung lớn nhất
source: content/F1-proofs/08-integers/04-gcd.md
source_hash: "78fd8d65"
translator: agent
reviewed_by: ""
---

Bạn muốn lát một nền nhà 30 nhân 12 đơn vị bằng các viên gạch vuông cùng một cỡ, không cắt viên nào. Cạnh của viên gạch phải chia hết 30, để một hàng gạch vừa khít bức tường dài, và nó phải chia hết 12, để một cột gạch vừa khít bức tường ngắn. Các cỡ chia hết cả hai số là 1, 2, 3 và 6, và viên gạch lớn nhất có cạnh 6. Số này, ước chung lớn nhất của 30 và 12, là chủ đề của mục này. Với các số nhỏ, bạn có thể liệt kê các ước. Với các số có năm mươi chữ số, không ai liệt kê nổi, và ta cần một phương pháp tốt hơn. Euclid đã mô tả một phương pháp như vậy vào khoảng năm 300 trước Công nguyên, và đó vẫn là phương pháp mà máy tính dùng.

## Ước chung

::: definition def:gcd (Ước chung lớn nhất)
Cho $a$ và $b$ là các số nguyên. Một số nguyên $d$ với $d \mid a$ và $d \mid b$ là một **ước chung** của $a$ và $b$. Nếu $a$ và $b$ không đồng thời bằng 0, thì **ước chung lớn nhất** $\gcd(a, b)$ là số lớn nhất trong các ước chung của chúng. Ta cũng đặt $\gcd(0, 0) = 0$.
:::

::: lean def:gcd
:::

Ước chung lớn nhất tồn tại. Số 1 là một ước chung, nên tập các ước chung khác rỗng. Chẳng hạn nếu $a \neq 0$, thì mỗi ước chung $d$ thỏa mãn $d \leq \lvert a \rvert$ theo @prop:divides-rules, phần 4, nên tập này hữu hạn, và một tập hữu hạn khác rỗng các số nguyên có một phần tử lớn nhất. Vì 1 là một ước chung, nên $\gcd(a, b) \geq 1$ khi $a$ và $b$ không đồng thời bằng 0. Mọi số nguyên đều chia hết 0, nên $0$ và $0$ không có ước chung lớn nhất; giá trị $\gcd(0, 0) = 0$ là một quy ước giúp các định lý về sau đúng mà không có ngoại lệ.

::: example ex:div-gcd-small (Một vài ước chung lớn nhất)
1. Các ước dương của 12 là 1, 2, 3, 4, 6, 12, và các ước dương của 18 là 1, 2, 3, 6, 9, 18. Các ước chung là 1, 2, 3, 6, nên $\gcd(12, 18) = 6$.
2. $\gcd(-12, 18)$ cũng bằng 6, vì $d \mid -12$ khi và chỉ khi $d \mid 12$. Tổng quát, $\gcd(a, b) = \gcd(\lvert a \rvert, \lvert b \rvert)$, nên ta có thể giả sử $a, b \geq 0$.
3. $\gcd(7, 0) = 7$, vì mỗi ước của 7 đều chia hết 0. Tổng quát, $\gcd(a, 0) = \lvert a \rvert$.
4. $\gcd(1, b) = 1$ và $\gcd(a, a) = \lvert a \rvert$.
5. $\gcd(15, 28) = 1$: các ước dương của 15 là 1, 3, 5, 15, và trong số đó chỉ có 1 chia hết 28.
:::

## Bước Euclid

Phương pháp của Euclid dựa trên một nhận xét. Nếu bạn trừ $a$ đi một bội của $b$, thì các ước chung với $b$ không thay đổi.

::: lemma lem:gcd-step (Bước Euclid)
Cho $a$, $b$, $q$ và $r$ là các số nguyên với $a = qb + r$. Khi đó các ước chung của $a$ và $b$ cũng chính là các ước chung của $b$ và $r$. Đặc biệt $\gcd(a, b) = \gcd(b, r)$.
:::

::: proof
Cho $d$ là một ước chung của $a$ và $b$. Khi đó $d$ chia hết $r = a - qb$, theo @prop:divides-rules, phần 3, nên $d$ là một ước chung của $b$ và $r$. Ngược lại, cho $d$ là một ước chung của $b$ và $r$. Khi đó $d$ chia hết $a = qb + r$, theo cùng quy tắc đó. Vậy hai cặp có cùng tập các ước chung, và cùng phần tử lớn nhất. Nếu $b = r = 0$ thì $a = 0$, và cả hai vế của đẳng thức đều là $\gcd(0, 0) = 0$.
:::

::: lean lem:gcd-step
:::

Lấy $a = 30$ và $b = 12$: $30 = 2 \cdot 12 + 6$, nên $\gcd(30, 12) = \gcd(12, 6)$. Rồi $12 = 2 \cdot 6 + 0$, nên $\gcd(12, 6) = \gcd(6, 0) = 6$. Hai phép chia đã cho đáp số, và ta không liệt kê ước nào.

## Thuật toán Euclid

Hãy lặp lại bước đó: thay cặp $(a, b)$ bằng cặp $(b, a \bmod b)$, cho đến khi số thứ hai bằng 0. Khi đó số thứ nhất là đáp số. Đây là **thuật toán Euclid**.

::: algorithm alg:euclid (Thuật toán Euclid)
1. cho $a, b \in \mathbb{N}$
2. trong khi $b \neq 0$
3. | đặt $(a, b) = (b, a \bmod b)$
4. trả về $a$
:::

::: lean alg:euclid
:::

@fig:euclid-table cho thấy thuật toán với $a = 252$ và $b = 198$. Nó thực hiện bốn phép chia, và số dư khác 0 cuối cùng, 18, là $\gcd(252, 198)$.

::: figure fig:euclid-table {fig=f1-euclid-table width=0.5}
Thuật toán Euclid với 252 và 198. Mỗi hàng là một phép chia $a = q \cdot b + r$. Số chia và số dư của một hàng trở thành hai số của hàng tiếp theo, như các mũi tên chỉ ra. Số dư khác 0 cuối cùng là $\gcd(252, 198) = 18$.
:::

Hãy kiểm tra đáp số: $252 = 18 \cdot 14$ và $198 = 18 \cdot 11$, nên 18 là một ước chung. Việc 18 là ước chung lớn nhất là điều mà định lý sau chứng minh.

::: theorem thm:euclid-algorithm (Tính đúng của thuật toán Euclid)
Cho $a, b \in \mathbb{N}$. @alg:euclid dừng sau nhiều nhất $b$ phép chia, và nó trả về $\gcd(a, b)$.
:::

::: lean thm:euclid-algorithm
:::

Một chứng minh rằng một thuật toán đúng có hai phần. Phần thứ nhất chỉ ra rằng thuật toán dừng. Phần thứ hai chỉ ra rằng đáp số đúng khi thuật toán dừng. Với phần thứ hai, ta dùng một bất biến vòng lặp, như ở Chương 7: một mệnh đề đúng trước vòng lặp và vẫn đúng sau mỗi vòng.

::: proof
Thuật toán dừng. Đặt $b_0 = b$, và gọi $b_k$ là số thứ hai của cặp sau $k$ vòng. Mỗi vòng thay $b_k$ bằng một số dư khi chia cho $b_k$, nên $0 \leq b_{k+1} < b_k$, chừng nào $b_k \neq 0$. Một dãy giảm ngặt các số tự nhiên bắt đầu từ $b$ đạt tới 0 sau nhiều nhất $b$ vòng: bằng quy nạp theo $k$, $b_k \leq b - k$ với mỗi vòng $k$ được thực hiện. Vậy vòng lặp kết thúc sau nhiều nhất $b$ vòng.

Đáp số đúng. Gọi $(a_k, b_k)$ là cặp sau $k$ vòng, với $(a_0, b_0) = (a, b)$. Bất biến là $\gcd(a_k, b_k) = \gcd(a, b)$. Nó đúng với $k = 0$. Nếu nó đúng sau vòng $k$ và $b_k \neq 0$, thì $a_k = q b_k + b_{k+1}$ với thương $q$, nên theo @lem:gcd-step,
$$ \gcd(a_{k+1}, b_{k+1}) = \gcd(b_k, b_{k+1}) = \gcd(a_k, b_k) = \gcd(a, b) . $$
Theo quy nạp, bất biến đúng sau mỗi vòng. Khi vòng lặp dừng, sau vòng $m$, ta có $b_m = 0$, và thuật toán trả về $a_m = \gcd(a_m, 0) = \gcd(a, b)$. (Nếu $a_m = 0$ thì $a = b = 0$, và đáp số là $0 = \gcd(0, 0)$.)
:::

Thuật toán có một hình ảnh. Một hình chữ nhật $a$ nhân $b$ với $a \geq b$ chứa được $q$ hình vuông cạnh $b$ dọc theo cạnh dài, và còn thừa một dải $b$ nhân $r$. Lặp lại việc cắt với dải đó. Cạnh của hình vuông cuối cùng là ước chung lớn nhất, như ở @fig:euclid-rectangle: nó lát kín mỗi hình vuông trước nó, nên nó lát kín cả hình chữ nhật, và không hình vuông nào lớn hơn làm được điều đó.

::: figure fig:euclid-rectangle {fig=f1-euclid-rectangle width=0.95}
Thuật toán Euclid dưới dạng các nhát cắt. (a) Một hình chữ nhật 30 nhân 12 chứa hai hình vuông cạnh 12, và dải 12 nhân 6 còn lại chứa hai hình vuông cạnh 6, nên $\gcd(30, 12) = 6$. (b) Với 21 nhân 13, các hình vuông có cạnh 13, 8, 5, 3, 2, 1 và 1, nên $\gcd(21, 13) = 1$. Các hình vuông đậm nhất có cạnh bằng ước chung lớn nhất.
:::

Trong Go, thuật toán là một vòng lặp ba dòng. Biến `steps` đếm số phép chia.

```go file=examples/F1/euclid/euclid.go region=gcd
for b != 0 {
    a, b = b, a%b // gcd(a, b) = gcd(b, a mod b)
    steps++
}
return a, steps
```

## Thuật toán chạy nhanh đến đâu?

Mỗi phép chia làm số thứ hai nhỏ đi, nên @thm:euclid-algorithm cho nhiều nhất $b$ phép chia. Cận đó rất kém: với các số có 50 chữ số, nó cho phép $10^{49}$ phép chia, nhiều hơn mọi máy tính có thể làm. Thực tế tốt hơn nhiều, vì các số nhỏ đi rất nhanh.

::: proposition prop:div-euclid-halving (Hai bước làm số giảm một nửa)
Cho $a \geq b \geq 1$. Khi đó $a \bmod b < a / 2$. Vì vậy, trong @alg:euclid, số thứ nhất của cặp sau thêm hai vòng nhỏ hơn một nửa giá trị hiện tại của nó.
:::

::: proof
Đặt $r = a \bmod b$. Nếu $b \leq a/2$ thì $r < b \leq a/2$. Nếu $b > a/2$ thì $a < 2b$, nên thương bằng 1 và $r = a - b < a - a/2 = a/2$. Với khẳng định thứ hai: sau một vòng, cặp là $(b, r)$, và sau hai vòng, cặp là $(r, s)$, mà $r < a/2$.
:::

::: lean prop:div-euclid-halving
:::

Sau $2k$ vòng, số thứ nhất nhỏ hơn $a / 2^k$, và một số tự nhiên nhỏ hơn 1 thì bằng 0. Vậy số phép chia nhiều nhất vào khoảng $2 \log_2 a$. Với $a$ có 50 chữ số, $a < 10^{50} < 2^{167}$, và thuật toán thực hiện nhiều nhất khoảng 334 phép chia. @fig:gcd-steps-cost cho thấy số phép chia thực sự với các số nhỏ.

::: figure fig:gcd-steps-cost {fig=f1-gcd-steps-cost width=1.0}
Số phép chia của thuật toán Euclid. (a) Mỗi ô $(a, b)$ với $1 \leq b < a \leq 40$ được tô đậm nhạt theo số phép chia; các chấm đánh dấu các cặp số Fibonacci liên tiếp như $(34, 21)$. (b) Số phép chia lớn nhất trên các cặp $a > b \geq 1$ với $a \leq n$. Nó tăng thêm một tại mỗi số Fibonacci.
:::

Các cặp tệ nhất là các cặp số Fibonacci liên tiếp ở Chương 7 (@def:fibonacci). Trên cặp $(F_{n+1}, F_n)$, mỗi thương đều bằng 1, vì $F_{n+1} = 1 \cdot F_n + F_{n-1}$, và các số dư đi xuống dọc theo các số Fibonacci, mỗi lần một số: $(21, 13) \to (13, 8) \to (8, 5) \to \dots$, như ở @fig:euclid-rectangle. Năm 1844, Gabriel Lamé chứng minh rằng các cặp này là chậm nhất, và số phép chia không vượt quá năm lần số chữ số thập phân của số nhỏ hơn. @exr:div-lame dẫn bạn qua chứng minh của ông.

::: pitfall pit:div-euclid-wrong-pair
Sau phép chia $a = qb + r$, cặp tiếp theo là $(b, r)$, không phải $(a, r)$. Cặp $(a, r)$ có thể cho đáp số sai. Lấy $a = 8$ và $b = 3$: $8 = 2 \cdot 3 + 2$, và $\gcd(3, 2) = 1 = \gcd(8, 3)$, nhưng $\gcd(8, 2) = 2$. @lem:gcd-step cần đến số chia $b$, vì một ước chung của $a$ và $r$ chia hết $qb$, nhưng nó không nhất thiết chia hết $b$.
:::

::: check chk:div-gcd
1. Hãy tính $\gcd(84, 36)$ bằng cách liệt kê các ước và bằng @alg:euclid.
2. Hãy chạy @alg:euclid trên $(13, 21)$, với số nhỏ hơn đứng trước. Điều gì xảy ra ở vòng đầu tiên?
3. Thuật toán thực hiện bao nhiêu phép chia trên $(55, 34)$? Trên $(55, 33)$?
4. Hãy chứng minh rằng $\gcd(n, n + 1) = 1$ bằng @lem:gcd-step.
:::

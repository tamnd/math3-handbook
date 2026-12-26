---
title: Biểu diễn theo cơ số b
source: content/F1-proofs/08-integers/06-base-representation.md
source_hash: "7887eb28"
translator: agent
reviewed_by: ""
---

Khi bạn viết 2026, bạn muốn nói hai nghìn, không trăm, hai chục và sáu đơn vị:
$$ 2026 = 2 \cdot 10^3 + 0 \cdot 10^2 + 2 \cdot 10 + 6 . $$
Mỗi chữ số là một trong các số $0, 1, \dots, 9$, và vị trí của nó cho biết nó đếm lũy thừa nào của 10. Ý tưởng này không đòi hỏi gì ở số 10. Máy tính dùng các lũy thừa của 2 và chỉ dùng các chữ số 0 và 1; đồng hồ dùng 60 cho phút và giây. Mục này chứng minh rằng mọi cơ số $b \geq 2$ đều dùng được, và các chữ số là duy nhất, với thuật toán chia làm công cụ.

## Các chữ số trong cơ số b

::: definition def:base-representation (Biểu diễn theo cơ số b)
Cho $b \geq 2$ là một số nguyên, và cho $n \geq 1$. Một **biểu diễn theo cơ số** $b$ của $n$ là một đẳng thức
$$ n = d_k b^k + d_{k-1} b^{k-1} + \dots + d_1 b + d_0 $$
với các số nguyên $d_i$, gọi là các chữ số, sao cho $0 \leq d_i < b$ với mỗi $i$ và $d_k \neq 0$. Ta viết $n = (d_k d_{k-1} \dots d_0)_b$.
:::

::: lean def:base-representation
:::

Điều kiện $d_k \neq 0$ loại bỏ các chữ số 0 ở đầu, vì chúng sẽ làm cho các chữ số không duy nhất. Trong cơ số 10, ta bỏ chỉ số dưới và viết 2026. Trong cơ số 2, các chữ số là 0 và 1, gọi là các bit. @fig:base-two-blocks biểu diễn 13 trong cơ số 2: với các khối 8, 4, 2 và 1, số 13 dùng khối 8, khối 4 và khối 1, nên $13 = (1101)_2$.

::: figure fig:base-two-blocks {fig=f1-base-two-blocks width=0.6}
Mười ba trong cơ số 2. Các khối có $2^3 = 8$, $2^2 = 4$, 2 và 1 ô vuông; khối nét đứt không được dùng. Các chữ số, từ trái sang, là 1, 1, 0 và 1, nên $13 = 1 \cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = (1101)_2$.
:::

Làm sao tìm được các chữ số? Hãy nhìn chữ số cuối cùng. Mọi số hạng của tổng, trừ $d_0$, đều là bội của $b$:
$$ n = (d_k b^{k-1} + \dots + d_1) \, b + d_0 , \qquad 0 \leq d_0 < b . $$
Đây là một phép chia $n$ cho $b$, nên theo @thm:division-algorithm, chữ số cuối $d_0$ là số dư $n \bmod b$, và thương là số $(d_k \dots d_1)_b$ đã bỏ đi chữ số cuối. Lại chia thương cho $b$ để được $d_1$, và cứ thế, cho đến khi thương bằng 0.

::: example ex:div-to-base (Đổi cơ số)
1. 13 trong cơ số 2: $13 = 6 \cdot 2 + 1$, $6 = 3 \cdot 2 + 0$, $3 = 1 \cdot 2 + 1$, $1 = 0 \cdot 2 + 1$. Các số dư, đọc từ số cuối lên số đầu, cho $13 = (1101)_2$.
2. 100 trong cơ số 3: $100 = 33 \cdot 3 + 1$, $33 = 11 \cdot 3 + 0$, $11 = 3 \cdot 3 + 2$, $3 = 1 \cdot 3 + 0$, $1 = 0 \cdot 3 + 1$. Vậy $100 = (10201)_3$. Kiểm tra: $81 + 0 + 18 + 0 + 1 = 100$.
3. 255 trong cơ số 16, với các chữ số $0, \dots, 9, A, \dots, F$ cho 0 đến 15: $255 = 15 \cdot 16 + 15$, nên $255 = (FF)_{16}$.
4. 1000 trong cơ số 7: $1000 = 142 \cdot 7 + 6$, $142 = 20 \cdot 7 + 2$, $20 = 2 \cdot 7 + 6$, $2 = 0 \cdot 7 + 2$. Vậy $1000 = (2626)_7$.
:::

::: algorithm alg:to-base (Các chữ số trong cơ số b)
1. cho $n \in \mathbb{N}$ và một cơ số $b \geq 2$
2. đặt $d_0 = n \bmod b$, thay $n$ bằng thương của $n$ khi chia cho $b$, và đặt $i = 0$
3. trong khi $n \neq 0$
4. | đặt $i = i + 1$ và $d_i = n \bmod b$, và thay $n$ bằng thương của $n$ khi chia cho $b$
5. trả về các chữ số $d_i, d_{i-1}, \dots, d_0$
:::

::: lean alg:to-base
:::

Hàm Go `ToBase` làm theo thuật toán. Nó thu các chữ số từ phải sang và đảo ngược chúng ở cuối.

```go file=examples/F1/base/base.go region=to-base
digits := []uint64{n % b}
for n >= b {
    n /= b
    digits = append(digits, n%b) // the next digit, from the right
}
// reverse, so that the most significant digit comes first
for i, j := 0, len(digits)-1; i < j; i, j = i+1, j-1 {
    digits[i], digits[j] = digits[j], digits[i]
}
return digits
```

Chiều ngược lại, từ các chữ số ra số, là quy tắc Horner. Đọc các chữ số từ trái sang. Bắt đầu với 0, và với mỗi chữ số, nhân với $b$ rồi cộng chữ số đó. Với $(1101)_2$, quy tắc cho $0 \to 1 \to 3 \to 6 \to 13$. Quy tắc dùng $k$ phép nhân cho $k + 1$ chữ số, và không cần lũy thừa nào của $b$.

```go file=examples/F1/base/base.go region=from-base
var n uint64
for _, d := range digits {
    n = n*b + d // shift one place left, then add the digit
}
return n
```

## Sự tồn tại và tính duy nhất

Chương 7 đã chứng minh rằng mỗi $n \geq 1$ là một tổng của các lũy thừa khác nhau của 2 (@ex:ind-powers-of-two). Đó là sự tồn tại của biểu diễn theo cơ số 2. Sau đây là định lý đầy đủ, cho mọi cơ số.

::: proposition prop:base-representation-unique (Biểu diễn theo cơ số)
Cho $b \geq 2$. Mỗi số nguyên $n \geq 1$ có đúng một biểu diễn theo cơ số $b$.
:::

::: proof
Ta dùng quy nạp mạnh theo $n$ (@thm:strong-induction), bắt đầu từ $n = 1$. Gọi $P(n)$ là mệnh đề “$n$ có đúng một biểu diễn theo cơ số $b$”.

Cho $n \geq 1$, và giả sử $P(m)$ đúng với mỗi $m$ thỏa mãn $1 \leq m < n$. Ta chia: $n = qb + r$ với $0 \leq r < b$. Vì $b \geq 2$, ta có $0 \leq q \leq n/2 < n$.

Sự tồn tại. Nếu $q = 0$ thì $n = r$ với $1 \leq r < b$, và $n = (r)_b$ là một biểu diễn có một chữ số. Nếu $q \geq 1$ thì theo giả thiết quy nạp $q = (e_j \dots e_0)_b$, và
$$ n = qb + r = e_j b^{j+1} + \dots + e_0 b + r , $$
đây là một biểu diễn $n = (e_j \dots e_0 r)_b$, vì $0 \leq r < b$ và $e_j \neq 0$.

Tính duy nhất. Cho $n = (d_k \dots d_0)_b$ là một biểu diễn bất kỳ. Như ta đã thấy ở trên định lý, $n = (d_k b^{k-1} + \dots + d_1) b + d_0$ với $0 \leq d_0 < b$, nên theo tính duy nhất trong @thm:division-algorithm, $d_0 = r$, và $d_k b^{k-1} + \dots + d_1 = q$. Nếu $k = 0$ thì $q = 0$. Nếu $k \geq 1$ thì $q = (d_k \dots d_1)_b$ là một biểu diễn của $q$, nên $q \geq 1$. Theo giả thiết quy nạp, $q$ có một biểu diễn duy nhất, nên các chữ số $d_k, \dots, d_1$ được xác định bởi $q$. Trong cả hai trường hợp, mọi chữ số đều được xác định bởi $n$, nên $n$ chỉ có một biểu diễn.
:::

::: lean prop:base-representation-unique
:::

Chứng minh không có bước cơ sở riêng. Với $n = 1$, hay với mọi $n < b$, giả thiết quy nạp không được dùng đến: thương bằng 0, và lập luận đi thẳng tới kết luận.

Một hệ quả là cách đếm số chữ số. Số $n$ có $k + 1$ chữ số trong cơ số $b$ đúng khi $b^k \leq n < b^{k+1}$. Số lớn nhất có $k + 1$ chữ số là $(b - 1)(b^k + \dots + b + 1) = b^{k+1} - 1$, theo tổng cấp số nhân (@prop:finite-geometric-sum), và số nhỏ nhất là $(10 \dots 0)_b = b^k$. Vậy một số có 30 chữ số thập phân có khoảng $30 / \log_{10} 2 \approx 100$ chữ số nhị phân. Theo @prop:div-euclid-halving, thuật toán Euclid trên các số có $k$ chữ số thực hiện nhiều nhất khoảng $2 \log_2 10 \cdot k < 7k$ phép chia: chi phí của nó tăng theo số chữ số, không tăng theo độ lớn của các số.

::: example ex:div-parity-last-digit (Đọc tính chia hết từ các chữ số)
Trong cơ số 10, $n = 10 m + d_0$, trong đó $m$ là số đã bỏ đi chữ số cuối. Vì $2 \mid 10$ và $5 \mid 10$, nên số $n$ chia hết cho 2 khi và chỉ khi $d_0$ chia hết cho 2, theo @prop:divides-rules, phần 3; điều tương tự đúng với 5 và với 10. Trong cơ số 2, chữ số cuối là $n \bmod 2$, nên $n$ chẵn đúng khi bit cuối của nó bằng 0. Chương 9 tìm các dấu hiệu chia hết cho 3, 9 và 11 bằng đồng dư.
:::

::: pitfall pit:div-digit-order
Các phép chia lặp lại của @alg:to-base sinh ra các chữ số từ phải sang: số dư đầu tiên là chữ số cuối cùng. Viết chúng theo thứ tự xuất hiện sẽ cho các chữ số bị đảo ngược, và $13$ sẽ thành $(1011)_2 = 11$. Cũng hãy kiểm tra rằng mỗi chữ số nhỏ hơn $b$: “$(132)_3$” không phải là một biểu diễn theo cơ số 3, vì 3 không phải là một chữ số trong cơ số 3.
:::

::: check chk:div-bases
1. Hãy viết 45 trong cơ số 2 và trong cơ số 5.
2. Hãy đổi $(2101)_3$ và $(777)_8$ sang cơ số 10 bằng quy tắc Horner.
3. $2^{20}$ có bao nhiêu chữ số trong cơ số 2? Trong cơ số 4?
:::

---
title: Công thức nghịch đảo Lagrange
source: content/D2-combinatorics/12-lagrange-inversion/02-lgi-formula.md
source_hash: "c1bf2c53"
translator: agent
reviewed_by: ""
---

Mục này phát biểu công thức của Lagrange cho các hệ số của $T$ và của các lũy thừa của nó, và chứng minh nó bằng chuỗi Laurent hình thức. Chứng minh ngắn, nhưng không gợi ý gì về lý do thừa số $1/n$ xuất hiện. Chứng minh bằng cây trong @sec:lgi-plane-trees giải thích điều đó.

::: theorem thm:lgi-lagrange-inversion (Công thức nghịch đảo Lagrange) {lean="none: needs residues of formal Laurent series, not in Mathlib"}
Cho $\phi$ là một chuỗi lũy thừa hình thức, và cho $T$ là nghiệm của $T = x \, \phi(T)$ với $T(0) = 0$. Khi đó với $n \ge 1$,
$$ [x^n] \, T = \frac{1}{n} [w^{n-1}] \, \phi(w)^n . $$ {#eq:lgi-lagrange}
:::

Đẳng thức này cho mỗi hệ số của $T$ từ các hệ số của một lũy thừa của chuỗi đã biết $\phi$. Đây là **công thức nghịch đảo Lagrange**. Các lũy thừa của $T$ có một công thức cùng loại.

::: theorem thm:lgi-lagrange-powers (Nghịch đảo Lagrange cho các lũy thừa) {lean="none: rests on Lagrange inversion"}
Với $\phi$ và $T$ như trong @thm:lgi-lagrange-inversion, với $k \ge 1$ và $n \ge 1$,
$$ [x^n] \, T^k = \frac{k}{n} [w^{n-k}] \, \phi(w)^n . $$ {#eq:lgi-powers}
Với $n < k$, cả hai vế đều bằng 0.
:::

Trường hợp $k = 1$ là @thm:lgi-lagrange-inversion. Trước khi chứng minh, đây là hai ví dụ.

::: example ex:lgi-catalan-motzkin (Số Catalan và số Motzkin)
Với các cây phẳng, $\phi(w) = 1/(1 - w)$. Hệ số của $w^m$ trong $(1 - w)^{-n}$ là $\binom{m + n - 1}{n - 1}$ theo @eq:gf-negative-powers của D1. Vậy
$$ [x^n] \, P = \frac{1}{n} \binom{2n - 2}{n - 1} = C_{n-1} , \qquad [x^n] \, P^k = \frac{k}{n} \binom{2n - k - 1}{n - 1} . $$
Các cây phẳng có $n$ nút được đếm bởi $C_{n-1}$, như Chương 1 đã tìm ra bằng đường viền của cây. Công thức thứ hai đếm các dãy gồm $k$ cây phẳng có tổng cộng $n$ nút.

Các cây phẳng trong đó mỗi nút có nhiều nhất hai con có $\phi(w) = 1 + w + w^2$. Theo Chương 7, chúng được đếm bởi các số Motzkin: có $M_{n-1}$ cây như vậy với $n$ nút. Vậy
$$ M_{n-1} = \frac{1}{n} [w^{n-1}] \, (1 + w + w^2)^n . $$
Với $n = 4$, các hệ số của $(1 + w + w^2)^4$ là $1, 4, 10, 16, 19, \dots$, và $16/4 = 4 = M_3$.
:::

## Chuỗi Laurent hình thức

Một [chuỗi Laurent hình thức]{.idx} theo $w$ là một chuỗi $F = \sum_{n \ge -m} a_n w^n$ chỉ có hữu hạn số hạng bậc âm. Tổng và tích được định nghĩa như với chuỗi lũy thừa, và mỗi hệ số của một tích vẫn là một tổng hữu hạn. Một chuỗi Laurent $F \ne 0$ có một bậc nhỏ nhất $m$ với $a_m \ne 0$. Khi đó $F = w^m U(w)$, trong đó $U$ là một chuỗi lũy thừa với $U(0) \ne 0$, và $F$ có nghịch đảo $w^{-m} U(w)^{-1}$. Đạo hàm $F' = \sum n a_n w^{n-1}$ tuân theo quy tắc tổng và quy tắc tích, như với chuỗi lũy thừa.

Hệ số $[w^{-1}] F$ là [thặng dư hình thức]{.idx} của $F$. Hai sự kiện về nó là nền tảng của chứng minh.

::: proposition prop:lgi-residue (Hai thặng dư) {lean="none: needs the derivative of formal Laurent series, not in Mathlib"}
1. Với mỗi chuỗi Laurent hình thức $F$, $[w^{-1}] \, F' = 0$.
2. Nếu $F = w^m U(w)$ với một số nguyên $m$ và một chuỗi lũy thừa $U$ có $U(0) \ne 0$, thì $[w^{-1}] \, F'/F = m$.
:::

::: proof
1. Số hạng $w^{-1}$ của $F'$ đến từ số hạng $a_0 w^0$ của $F$, và hệ số của nó là $0 \cdot a_0 = 0$.
2. Theo quy tắc tích, $F' = m w^{m-1} U + w^m U'$, nên $F'/F = m/w + U'/U$. Vì $U(0) \ne 0$, thương $U'/U$ là một chuỗi lũy thừa, không có số hạng $w^{-1}$.
:::

## Chứng minh bằng thặng dư

::: proof
Ta chứng minh @thm:lgi-lagrange-powers. Trước hết giả sử $\phi_0 \ne 0$. Khi đó $\psi(w) = w/\phi(w)$ là một chuỗi lũy thừa với $\psi(0) = 0$ và hệ số $1/\phi_0 \ne 0$ của $w$. Vì $T = x \, \phi(T)$ có nghĩa là $\psi(T) = x$, chuỗi $T$ là nghịch đảo hợp của $\psi$. Theo @thm:lgi-unique-solution, nó cũng là nghịch đảo ở phía bên kia: $T(\psi(w)) = w$.

Viết $T^k = \sum_m a_m x^m$ và đặt $x = \psi(w)$. Khi đó
$$ w^k = \sum_{m \ge k} a_m \, \psi(w)^m . $$
Lấy đạo hàm bằng quy tắc tích, rồi chia cho $\psi^n$:
$$ \frac{k \, w^{k-1}}{\psi(w)^n} = \sum_{m \ge k} m \, a_m \, \psi^{m-n-1} \psi' . $$
Với $m \ne n$, số hạng $\psi^{m-n-1} \psi'$ là đạo hàm của $\psi^{m-n}/(m - n)$, nên thặng dư của nó bằng 0 theo @prop:lgi-residue. Với $m = n$, nó là $\psi'/\psi$, có thặng dư 1, vì $\psi = w \cdot (1/\phi)$. Số hạng ứng với $m$ không có số hạng nào dưới $w^{m-n-1}$, nên mỗi hệ số của tổng là một tổng hữu hạn, và ta có thể lấy thặng dư từng số hạng một. Vậy
$$ n \, a_n = [w^{-1}] \, k \, w^{k-1} \psi(w)^{-n} = k \, [w^{-1}] \, w^{k-1-n} \phi(w)^n = k \, [w^{n-k}] \, \phi(w)^n . $$

Nếu $\phi_0 = 0$ thì $T = 0$, và vế trái của @eq:lgi-powers bằng 0. Chuỗi $\phi^n$ không có số hạng nào dưới $w^n$, nên vế phải cũng bằng 0.
:::

Chứng minh đã tìm ra hệ số dưới dạng một thặng dư,
$$ [x^n] \, T^k = \frac{k}{n} [w^{-1}] \, \frac{w^{k-1}}{\psi(w)^n} . $$ {#eq:lgi-residue-form}
Dạng này chỉ cần chuỗi $\psi$, và nó là dạng tự nhiên khi cho trước một chuỗi $\psi$ và cần tìm nghịch đảo của nó. Tập N5 Giải tích phức đọc $[w^{-1}]$ như một tích phân trên một chu tuyến quanh 0, và khi đó cùng phép tính này là phép đổi biến $x = \psi(w)$ trong tích phân.

::: example ex:lgi-inverse-series (Nghịch đảo của một chuỗi)
Cho $\psi(w) = w - w^3$, và cho $G$ là nghịch đảo hợp của nó. Theo @eq:lgi-residue-form với $k = 1$,
$$ [x^n] \, G = \frac{1}{n} [w^{-1}] \, w^{-n} (1 - w^2)^{-n} = \frac{1}{n} [w^{n-1}] \, (1 - w^2)^{-n} . $$
Giá trị này bằng 0 với $n$ chẵn. Với $n = 2j + 1$, nó bằng $\frac{1}{2j + 1}\binom{3j}{j}$, nên $G = x + x^3 + 3x^5 + 12x^7 + \dots$. Đây là các cây tam phân của mục tiếp theo.
:::

## Thuật toán

@eq:lgi-powers cần các lũy thừa $\phi^m$ với $m < N$ để tìm $N$ hệ số đầu tiên. Mỗi lũy thừa là một tích chuỗi, tính từ lũy thừa trước nó.

::: algorithm alg:lgi-lagrange (Nghịch đảo Lagrange)
1. đầu vào: $\phi_0, \dots, \phi_{N-1}$ và một số nguyên $k \ge 1$
2. $p \leftarrow 1$, chuỗi $\phi^0$
3. với $m = 1, 2, \dots, N - 1$:
4. | $p \leftarrow p \, \phi$, cắt sau $w^{N-1}$
5. | nếu $m \ge k$: $t_m \leftarrow \frac{k}{m} \, p_{m-k}$
6. trả về $t_k, \dots, t_{N-1}$, các hệ số của $T^k$
:::

Vòng lặp thực hiện $N - 1$ phép nhân các chuỗi độ dài $N$, nên nó cần $O(N^3)$ phép toán trên số. Phép lặp thực hiện $N$ phép hợp, mỗi phép gồm $N$ phép nhân, nên nó cần $O(N^4)$. Hàm Go `Powers` làm theo thuật toán với các số hữu tỉ chính xác, và `Coeffs` là trường hợp $k = 1$. Phép kiểm thử của `examples/D2/lagrange` so sánh kết quả với phép lặp của @prop:lgi-iteration cho sáu chuỗi $\phi$, và kiểm tra $T = x \, \phi(T)$ đến $x^{15}$.

```go file=examples/D2/lagrange/lagrange.go region=formula
p := series.One(n) // p = phi^m, known modulo w^n
for m := 1; m < n; m++ {
    p = series.Mul(p, ph)
    if m >= k {
        t[m].Mul(p[m-k], big.NewRat(int64(k), int64(m)))
    }
}
```

::: check chk:lgi-formula
1. Tìm $[x^n] \, T$ cho $T = x \, (1 + T)^2$ bằng @eq:lgi-lagrange, và so sánh với @chk:lgi-equations.
2. Tìm $[x^5] \, P^2$ cho các cây phẳng bằng @eq:lgi-powers, và kiểm tra lại bằng cách bình phương $x + x^2 + 2x^3 + 5x^4$.
3. Tìm $[w^{-1}] \, (1 + w)^5/w^3$ và $[w^{-1}] \, \bigl((1 + w)^5\bigr)'$.
:::

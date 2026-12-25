---
title: "Phép nhân nhanh"
source: content/N8-fourier-analysis/09-finite-abelian-groups/07-fagr-multiplication.md
source_hash: "420c5f89"
translator: agent
reviewed_by: ""
---

Cho $a(x) = \sum_{i=0}^{r-1} a_i x^i$ và $b(x) = \sum_{j=0}^{s-1} b_j x^j$ là các đa thức có $r$ và $s$ hệ số. Tích của chúng có $r + s - 1$ hệ số
$$ c_l = \sum_{i + j = l} a_i b_j , \qquad l = 0, \dots, r + s - 2 . $$ {#eq:fagr-coefficients}
Cách trực tiếp cần $rs$ phép nhân. Nhưng @eq:fagr-coefficients trông giống một tích chập, và một biến đổi biến tích chập thành tích.

Hãy thêm các số không vào hai danh sách cho tới độ dài $N$, và cho $A_k$ và $B_k$ là các tổng không có thừa số của chúng trên $\mathbb{Z}/N\mathbb{Z}$. Nhân chúng với nhau:
$$ A_k B_k = \sum_{i, j} a_i b_j \, \omega_N^{-(i + j)k} . $$
Vậy các số $A_k B_k$ là các tổng không có thừa số của danh sách có các phần tử $\sum a_i b_j$ trên mọi $i, j$ với $i + j \equiv l \pmod N$. Đây là $N$ lần tích chập của Mục 9.3. Nó trùng với $c_l$ nếu không tổng $i + j$ nào vượt quá $N - 1$, tức là nếu $N \ge r + s - 1$. Nếu $N$ nhỏ hơn, các hệ số cuối được cộng vào các hệ số đầu.

::: corollary cor:fagr-multiplication (Phép nhân bằng ba biến đổi) {lean="none: Mathlib has no fast Fourier transform and no fast multiplication"}
Cho $N = 2^n \ge r + s - 1$. Khi đó các hệ số của $a(x) b(x)$ là
$$ c_l = \frac1N \sum_{k=0}^{N-1} A_k B_k \, \omega_N^{lk} , \qquad 0 \le l \le r + s - 2 . $$ {#eq:fagr-product-coefficients}
Ba biến đổi cơ số 2 và $N$ tích $A_k B_k$ tính chúng bằng $\frac{3N}{2} \log_2 N + N$ phép nhân phức, và $N$ phép chia cho $N$. Với hai đa thức bậc $d \ge 2$, đây là $O(d \log d)$ phép toán.
:::

::: proof
Với $0 \le i < r$ và $0 \le j < s$ ta có $i + j \le r + s - 2 < N$. Vậy $i + j \equiv l \pmod N$ với $0 \le l < N$ nghĩa là $i + j = l$, và các số $A_k B_k$ là các tổng không có thừa số của danh sách $c_0, \dots, c_{r+s-2}, 0, \dots, 0$. Công thức nghịch đảo cho @eq:fagr-product-coefficients. Theo @thm:fagr-fft, các biến đổi của $a$, của $b$ và biến đổi ngược mỗi cái cần $\frac N2 \log_2 N$ phép nhân. Với bậc $d$ ta có $r = s = d + 1$, và lũy thừa nhỏ nhất của $2$ có $N \ge 2d + 1$ thỏa mãn $N < 2(2d + 1) \le 6d$.
:::

::: algorithm alg:fagr-multiply (Tích của các đa thức)
1. đầu vào: các hệ số $a_0, \dots, a_{r-1}$ và $b_0, \dots, b_{s-1}$.
2. cho $N$ là lũy thừa nhỏ nhất của $2$ có $N \ge r + s - 1$. Thêm các số không vào cả hai danh sách cho tới độ dài $N$.
3. tính các biến đổi $A$ và $B$ bằng @alg:fagr-fft, và thay $A_k$ bằng $A_k B_k$.
4. đầu ra: $r + s - 1$ phần tử đầu của biến đổi ngược của $A$.
:::

```go file=examples/N8/fft/fft.go region=multiply
size := len(a) + len(b) - 1
N := 1
for N < size {
    N *= 2
}
A, B := make([]complex128, N), make([]complex128, N)
copy(A, a)
copy(B, b)
InPlace(A)
InPlace(B)
for k := range A {
    A[k] *= B[k]
}
return Inverse(A)[:size]
```

::: example ex:fagr-multiply (Tích của hai đa thức và của hai số nguyên)
Cho $a(x) = 1 + 2x + 3x^2$ và $b(x) = 4 + 5x + x^2$. Tích có năm hệ số, nên $N = 8$. Biến đổi ngược của $A_k B_k$ cho $4, 13, 23, 17, 3$ và ba số không (@fig:fagr-multiplication). Với $N = 4$, hệ số cuối $3$ sẽ được cộng vào hệ số đầu, và kết quả sẽ là $7, 13, 23, 17$.

Bây giờ đặt $x = 10$. Khi đó $a(10) = 321$ và $b(10) = 154$, và $a(10) b(10)$ có các “chữ số” $4, 13, 23, 17, 3$ tính từ bên phải. Hãy nhớ các chục: $4$; $13$ cho $3$ và nhớ $1$; $24$ cho $4$ và nhớ $2$; $19$ cho $9$ và nhớ $1$; $4$. Vậy $321 \cdot 154 = 49434$.
:::

::: figure fig:fagr-multiplication {fig=n8-fagr-multiplication width=1.0}
Tích của $1 + 2x + 3x^2$ và $4 + 5x + x^2$ với $N = 8$. Trên: các hệ số của hai thừa số và của tích. Dưới: các môđun của hai biến đổi và của tích $A_k B_k$ của chúng, mà biến đổi ngược của nó là danh sách $c_j$ ở phía trên.
:::

## Các số nguyên có 1000 chữ số

Các chữ số của một số nguyên là các hệ số của một đa thức tại $x = 10$. Với hai số nguyên có $1000$ chữ số, đa thức tích có $1999$ hệ số, nên $N = 2048$. Ba biến đổi cần $3 \cdot 11264 = 33792$ phép nhân phức, và các tích $A_k B_k$ cần thêm $2048$. Phương pháp học ở trường cần $10^6$ tích của các chữ số.

Máy tính thực hiện các biến đổi với các số đã làm tròn. Các hệ số $c_l$ là số nguyên, nên việc làm tròn tới số nguyên gần nhất cho chúng một cách chính xác miễn là mỗi sai số nhỏ hơn $\frac12$. Ở đây $c_l \le 81 \cdot 1000$. Trong phép thử của chúng tôi với hai mươi tích như vậy, mọi sai số đều dưới $10^{-9}$, với các số có $53$ chữ số nhị phân. Nói chung, biến đổi cơ số 2 là chính xác. Nếu các lũy thừa của $\omega_N$ được tính tốt, sai số tương đối của vectơ $A$ tính được, theo chuẩn Euclid, không vượt quá một hằng số nhân với $u \log_2 N$, trong đó $u = 2^{-53}$ là đơn vị làm tròn [@higham2002, Section 24.1].

::: check chk:fagr-multiplication
1. @alg:fagr-multiply chọn $N$ nào cho hai đa thức bậc $100$?
2. Phương pháp trả về gì cho $(1 + x)(1 - x)$ nếu dùng nhầm $N = 2$?
3. Vì sao phải làm tròn các kết quả trước khi nhớ?
:::

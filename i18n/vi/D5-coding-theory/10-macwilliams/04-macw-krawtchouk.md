---
title: "Đa thức Krawtchouk"
source: content/D5-coding-theory/10-macwilliams/04-macw-krawtchouk.md
source_hash: "3637c06f"
translator: agent
reviewed_by: ""
---

Các hệ số của đồng nhất thức MacWilliams cho một phương trình tuyến tính ứng với mỗi trọng số, với một bảng số nguyên cố định.

::: definition def:macw-krawtchouk (Đa thức Krawtchouk)
Cho $n \ge 1$, $q \ge 2$ và $0 \le k \le n$ là các số nguyên. **Đa thức Krawtchouk** bậc $k$ là
$$ K_k(X) = \sum_{j=0}^{k} (-1)^j (q - 1)^{k-j} \binom{X}{j} \binom{n - X}{k - j} , $$ {#eq:macw-krawtchouk}
trong đó $\binom{X}{j} = X(X - 1) \cdots (X - j + 1)/j!$.
:::

::: lean def:macw-krawtchouk
:::

Ký hiệu này không ghi $n$ và $q$. Hệ số cao nhất của $K_k$ là $(-q)^k/k!$. Với một số nguyên $i$ thỏa $0 \le i \le n$, định lý nhị thức cho
$$ \sum_{k=0}^{n} K_k(i) \, z^k = \bigl( 1 + (q - 1)z \bigr)^{n-i} (1 - z)^i . $$ {#eq:macw-generating}

::: theorem thm:macw-krawtchouk (Phân bố trọng số của mã đối ngẫu)
Cho $C$ là một mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$ có phân bố trọng số $(A_i)$, và gọi $(A'_k)$ là phân bố trọng số của $C^{\perp}$. Khi đó
$$ A'_k = \frac{1}{|C|} \sum_{i=0}^{n} A_i K_k(i) \qquad (0 \le k \le n) . $$ {#eq:macw-transform}
:::

::: proof
Đặt $x = 1$ và $y = z$ trong @eq:macw-identity. Vế phải là $|C|^{-1} \sum_i A_i (1 + (q - 1)z)^{n-i} (1 - z)^i$. So sánh các hệ số của $z^k$ và dùng @eq:macw-generating.
:::

::: lean thm:macw-krawtchouk
:::

Cũng phép so sánh đó trong @eq:macw-word-transform, áp dụng cho một từ $u$ có trọng số $i$, cho
$$ \sum_{\operatorname{wt}(v) = k} \chi(u \cdot v) = K_k(i) $$ {#eq:macw-sphere-sum}
với mỗi đặc trưng cộng tính không tầm thường $\chi$ của $\mathbb{F}_q$. Vậy $K_k(i)$ là một tổng các căn của đơn vị, lấy trên mọi từ có trọng số $k$ (@fig:macw-krawtchouk).

::: figure fig:macw-krawtchouk {fig=d5-macw-krawtchouk width=1}
Các giá trị $K_k(i)$ với $n = 12$, $q = 2$ và $k = 1, 2, 3, 4$ tại các số nguyên $i = 0, \dots, 12$, chia cho $K_k(0) = \binom{12}{k}$. Các đường cong mảnh vẽ các đa thức giữa các số nguyên.
:::

::: proposition prop:macw-k1 (Các giá trị đầu tiên)
Ta có $K_0 = 1$, $K_1(X) = (q - 1)n - qX$ và $K_k(0) = \binom{n}{k} (q - 1)^k$.
:::

::: proof
Với $k = 1$, định nghĩa cho $(q - 1)(n - X) - X$. Với $X = 0$, chỉ có số hạng $j = 0$ là khác 0.
:::

::: lean prop:macw-k1
:::

::: proposition prop:macw-orthogonality (Hệ thức trực giao và hệ thức truy hồi) {lean="none: chứng minh cần hàm sinh của các đa thức Krawtchouk theo hai biến; chứng minh dài"}
1. Với $0 \le k, l \le n$,
$$ \sum_{i=0}^{n} \binom{n}{i} (q - 1)^i K_k(i) K_l(i) = \begin{cases} q^n \binom{n}{k} (q - 1)^k & \text{nếu } k = l , \\ 0 & \text{nếu } k \ne l . \end{cases} $$ {#eq:macw-orthogonality}
2. Với $1 \le k \le n - 1$ và $0 \le i \le n$,
$$ (k + 1) K_{k+1}(i) = \bigl( k + (q - 1)(n - k) - qi \bigr) K_k(i) - (q - 1)(n - k + 1) K_{k-1}(i) . $$ {#eq:macw-recurrence}
:::

::: proof
1. Nhân vế trái với $z^k w^l$ rồi lấy tổng theo $k$ và $l$. Theo @eq:macw-generating và định lý nhị thức, kết quả là
$$ \bigl[ (1 + (q - 1)z)(1 + (q - 1)w) + (q - 1)(1 - z)(1 - w) \bigr]^n = \bigl[ q + q(q - 1)zw \bigr]^n . $$
Chỉ có các tích $z^k w^k$ xuất hiện, với hệ số $q^n \binom{n}{k} (q - 1)^k$.

2. Gọi $G$ là vế phải của @eq:macw-generating. Đạo hàm của nó thỏa $(1 + (q - 1)z)(1 - z) \, G' = \bigl( (q - 1)n - qi - (q - 1)nz \bigr) G$. Hệ số của $z^k$ ở vế trái là $(k + 1)K_{k+1} + (q - 2)kK_k - (q - 1)(k - 1)K_{k-1}$, tất cả đều lấy tại $i$. Ở vế phải, hệ số đó là $((q - 1)n - qi)K_k - (q - 1)nK_{k-1}$. Giải ra $(k + 1)K_{k+1}$.
:::

Mọi số trong hệ thức truy hồi đều là số nguyên, và mỗi phép chia cho $k + 1$ đều chia hết.

::: algorithm alg:macw-krawtchouk (Bảng các giá trị Krawtchouk)
1. đầu vào: $n \ge 1$ và $q \ge 2$
2. với $i = 0, \dots, n$: đặt $K_0(i) = 1$ và $K_1(i) = (q - 1)n - qi$
3. với $k = 1, \dots, n - 1$: tính $K_{k+1}(i)$ từ @eq:macw-recurrence
:::

::: algorithm alg:macw-transform (Phép biến đổi MacWilliams)
1. đầu vào: một danh sách số nguyên $(A_0, \dots, A_n)$ với $A_0 = 1$ và $A_i \ge 0$, và $q$
2. tính bảng $K_k(i)$ và $b_k = \sum_i A_i K_k(i)$ với $0 \le k \le n$
3. chia mỗi $b_k$ cho $M = \sum_i A_i$; nếu có một thương âm hoặc không nguyên, báo rằng không có mã tuyến tính nào trên $\mathbb{F}_q$ có các trọng số này
4. đầu ra: các thương $A'_k = b_k / M$
:::

```go file=examples/D5/weights/weights.go region=transform
t := Krawtchouk(n, q)
b := make([]*big.Int, n+1)
for k := range b {
    b[k] = new(big.Int)
    for i := range a {
        b[k].Add(b[k], new(big.Int).Mul(a[i], t[k][i]))
    }
}
```

Một danh sách vượt qua phép thử này chưa chắc là phân bố trọng số của một mã. Với các mã của các Chương 3, 6 và 7, kết quả khớp với việc liệt kê các mã đối ngẫu.

## Các đa thức của Lloyd

Mục 3.7 đã dùng một đa thức của S. P. Lloyd để loại trừ các mã hoàn hảo. Đa thức đó là $L_t = K_0 + K_1 + \dots + K_t$. Chia @eq:macw-generating cho $1 - z$. Với $1 \le i \le n$, ta thấy $L_t(i)$ là hệ số của $z^t$ trong $(1 + (q - 1)z)^{n-i} (1 - z)^{i-1}$. Đây là giá trị tại $i - 1$ của đa thức Krawtchouk bậc $t$ ứng với độ dài $n - 1$. Với $n = 23$, $t = 3$ và $q = 2$, các nghiệm là 8, 12 và 16, như Mục 3.7 đã nói. @exr:macw-lloyd chứng minh điều kiện Lloyd cho các mã tuyến tính.

## Các mã MDS

Các tham số $n$, $k$ và $q$ xác định mọi trọng số của một mã MDS.

::: theorem thm:macw-mds-weights (Các trọng số của một mã MDS) {lean="none: chứng minh cần số từ mã bằng 0 trên mỗi tập vị trí và một phép đảo các tổng nhị thức; chứng minh dài"}
Cho $C$ là một mã MDS tuyến tính độ dài $n$ và số chiều $k \ge 1$ trên $\mathbb{F}_q$, và đặt $d = n - k + 1$. Với $d \le w \le n$,
$$ A_w = \binom{n}{w} \sum_{j=0}^{w-d} (-1)^j \binom{w}{j} \bigl( q^{w-d+1-j} - 1 \bigr) . $$ {#eq:macw-mds}
:::

::: proof
Với một tập $S$ gồm $s$ vị trí, gọi $N(S)$ là số từ mã bằng 0 ở ngoài $S$. Nếu $s < d$ thì $N(S) = 1$. Nếu $s \ge d$ thì có $n - s \le k - 1$ vị trí ở ngoài $S$. Chúng nằm trong một tập thông tin của $C$ (@prop:cbd-mds-columns). Trên tập này, một từ mã có thể có $k$ chữ cái tùy ý và được xác định bởi chúng. Vậy $N(S) = q^{k-(n-s)} = q^{s-d+1}$.

Cho $|S| = w \ge d$. Áp dụng nguyên lý bao hàm và loại trừ (@thm:inclusion-exclusion) cho các vị trí của $S$ mang chữ cái 0, ta được số từ mã khác không tại đúng các vị trí của $S$ là
$$ \sum_{T \subseteq S} (-1)^{w - |T|} N(T) = \sum_{T \subseteq S} (-1)^{w - |T|} \bigl( N(T) - 1 \bigr) . $$
Dạng thứ hai đúng vì $\sum_T (-1)^{w - |T|} = 0$ với $w \ge 1$. Bây giờ chỉ các tập có $|T| = w - j \ge d$ là đóng góp. Với mỗi $j$ có $\binom{w}{j}$ tập như vậy, với $N(T) - 1 = q^{w-j-d+1} - 1$. Cuối cùng, có $\binom{n}{w}$ tập $S$.
:::

Với $k = n$, công thức cho $\binom{n}{w} (q - 1)^w$, là các trọng số của toàn không gian. Với $k = 1$, nó cho $A_n = q - 1$.

::: example ex:macw-rs (Một mã Reed-Solomon)
Với $\operatorname{RS}_{16}[15, 5]$ ta có $d = 11$ và $A_{11} = 15 \binom{15}{11} = 20475$. Các số còn lại là $A_{12} = 34125$, $A_{13} = 204750$, $A_{14} = 389250$ và $A_{15} = 399975$ (@fig:macw-mds). Cùng với $A_0 = 1$, tổng của chúng là $16^5 = 1048576$.
:::

::: figure fig:macw-mds {fig=d5-macw-mds width=0.9}
Phân bố trọng số của $\operatorname{RS}_{16}[15, 5]$. Các điểm cho các số trung bình ứng với $16^5$ từ ngẫu nhiên độ dài 15.
:::

## Các mômen lũy thừa

Với $r$ nhỏ, tổng $\sum_i i^r A_i$ chỉ phụ thuộc vào một vài từ của mã đối ngẫu.

::: proposition prop:macw-pless (Các mômen lũy thừa) {lean="none: chứng minh cần đổi thứ tự các tổng nhị thức của cả hai phân bố trọng số; chứng minh dài"}
Với $C$, $(A_i)$ và $(A'_j)$ như trong @thm:macw-krawtchouk, và với $0 \le r \le n$,
$$ \sum_{i=0}^{n} \binom{i}{r} A_i = \frac{|C|}{q^r} \sum_{j=0}^{r} (-1)^j \binom{n - j}{r - j} (q - 1)^{r-j} A'_j . $$ {#eq:macw-binomial-moments}
Đặc biệt, với $n \ge 2$,
$$ \begin{aligned} \sum_i A_i &= |C| , \qquad \sum_i i A_i = \frac{|C|}{q} \bigl( (q - 1)n - A'_1 \bigr) , \\ \sum_i i^2 A_i &= \frac{|C|}{q^2} \bigl( (q - 1)n((q - 1)n + 1) - (2(q - 1)n - q + 2) A'_1 + 2A'_2 \bigr) . \end{aligned} $$ {#eq:macw-power-moments}
:::

::: proof
Áp dụng đồng nhất thức cho $C^{\perp}$, với $|C^{\perp}| = q^n/|C|$, rồi đặt $x = 1$ và $y = 1 + t$. Khi đó $x + (q - 1)y = q + (q - 1)t$ và $x - y = -t$, nên
$$ \sum_i A_i (1 + t)^i = \frac{|C|}{q^n} \sum_j A'_j \bigl( q + (q - 1)t \bigr)^{n-j} (-t)^j . $$
Hệ số của $t^r$ cho @eq:macw-binomial-moments. Các trường hợp đặc biệt suy ra từ $i^2 = 2\binom{i}{2} + i$.
:::

Mỗi lũy thừa $i^r$ là một tổ hợp tuyến tính của $\binom{i}{0}, \dots, \binom{i}{r}$ với các hệ số $v! \, S(r, v)$, trong đó $S(r, v)$ là một [[stirling-second-kind|số Stirling loại hai]]. Vậy $\sum_i i^r A_i$ là một tổ hợp tuyến tính của $A'_0, \dots, A'_r$ với mọi $r \le n$. Các công thức này là **các mômen lũy thừa Pless**.

Nếu không có vị trí nào bằng 0 trong mọi từ mã thì $A'_1 = 0$, và trọng số trung bình của một từ mã là $(1 - 1/q)n$. Nếu $C^{\perp}$ có khoảng cách tối thiểu ít nhất là 3 thì phương sai của trọng số là $(q - 1)n/q^2$. Cả hai đều là các giá trị ứng với một từ ngẫu nhiên đều của $\mathbb{F}_q^n$.

::: check chk:macw-krawtchouk
1. Có mã tuyến tính nhị phân nào độ dài 4 có bốn từ với các trọng số $0, 3, 3, 3$ không? Dùng $k = 1$ trong @eq:macw-transform.
2. Với $q = 2$, những $i$ nào thỏa $K_1(i) = 0$? Điều này nói gì về các trọng số của mã $\{0, u\}$ với $\operatorname{wt}(u) = n/2$ và của mã đối ngẫu của nó?
3. Cho $C$ là một mã MDS tuyến tính trên $\mathbb{F}_q$ với $n = 4$ và $k = 2$. Tính $A_3$ và $A_4$.
:::

---
title: "Mã thặng dư bậc hai"
source: content/D5-coding-theory/06-cyclic-codes/06-cycc-qr.md
source_hash: "ae944ce5"
translator: agent
reviewed_by: ""
---

Mã Golay độ dài 23 có tập xác định $K_1$, và đây đúng là các bình phương khác không modulo 23. Các bình phương cho ta gì với những số nguyên tố khác?

## Các bình phương modulo một số nguyên tố

Cho $p$ là một số nguyên tố lẻ. Gọi $Q$ là tập các bình phương khác không modulo $p$, và $N$ là tập các thặng dư khác không còn lại. Nhóm $\mathbb{F}_p^\times$ là nhóm cyclic cấp chẵn $p - 1$ (@prop:ffld-generators). Các bình phương là các lũy thừa chẵn của một phần tử sinh. Vậy

- mỗi tập $Q$ và $N$ có $(p - 1)/2$ phần tử;
- tích của hai phần tử của $Q$, hoặc của hai phần tử của $N$, nằm trong $Q$, còn tích của một phần tử của mỗi tập nằm trong $N$;
- phần tử $-1$, tức lũy thừa bậc $(p - 1)/2$ của phần tử sinh, nằm trong $Q$ đúng khi $p \equiv 1 \pmod 4$.

Với một mã nhị phân, ta cần $2 \in Q$. Khi nào điều này đúng? Cho $\beta$ là một phần tử cấp 8 trong $\mathbb{F}_{p^2}$. Phần tử này tồn tại, vì 8 chia hết $p^2 - 1$. Đặt $\gamma = \beta + \beta^{-1}$. Vì $\beta^4 = -1$, ta có $\beta^2 + \beta^{-2} = \beta^{-2}(\beta^4 + 1) = 0$. Vậy $\gamma^2 = 2$, và 2 là một bình phương modulo $p$ đúng khi $\gamma \in \mathbb{F}_p$, tức là khi $\gamma^p = \gamma$. Ta có $\gamma^p = \beta^p + \beta^{-p}$. Với $p \equiv \pm 1 \pmod 8$, giá trị này bằng $\gamma$. Với $p \equiv \pm 3 \pmod 8$, nó bằng $\beta^3 + \beta^{-3} = \beta^4 (\beta^{-1} + \beta) = -\gamma \ne \gamma$. Vậy $2 \in Q$ đúng khi $p \equiv \pm 1 \pmod 8$.

## Các mã

::: definition def:cycc-qr (Mã thặng dư bậc hai)
Cho $p \equiv \pm 1 \pmod 8$ là một số nguyên tố, và cho $\alpha$ có cấp $p$ trong một mở rộng của $\mathbb{F}_2$. Một **mã thặng dư bậc hai** nhị phân độ dài $p$ là một mã cyclic nhị phân độ dài $p$ với tập xác định $Q$ hoặc $N$ đối với $\alpha$.
:::

::: lean def:cycc-qr
:::

::: proposition prop:cycc-qr-dimension (Số chiều và tính tương đương) {lean="none: dựa trên thm:cycc-zeros"}
Cho $p \equiv \pm 1 \pmod 8$ là một số nguyên tố. Các tập $Q$ và $N$ là hợp của các lớp kề chia đường tròn của 2 modulo $p$. Hai mã thặng dư bậc hai độ dài $p$ có số chiều $(p + 1)/2$, tương đương với nhau, và chứa từ $11 \dots 1$. Một cách chọn $\alpha$ khác cho cùng hai mã đó.
:::

::: proof
Vì $2 \in Q$, các tích $2Q$ và $2N$ bằng $Q$ và $N$. Vậy cả hai đều là hợp của các lớp kề, và theo @thm:cycc-zeros, số chiều bằng $p - (p - 1)/2$. Từ $11 \dots 1$ có biến đổi bằng 0 tại mọi $j \ne 0$. Vì $0 \notin Q \cup N$, từ này thuộc cả hai mã.

Cho $C$ có tập xác định $Q$ và cho $u \in N$. Chuyển chữ cái tại mỗi vị trí $i$ tới vị trí $ui$. Từ $c$ trở thành $c'(x) = \sum_i c_i x^{ui}$, và biến đổi của nó là
$$ C'_j = \sum_i c_i \alpha^{uij} = C_{uj} . $$ {#eq:cycc-multiplier}
Với $j \in N$, ta có $uj \in Q$, nên $C'_j = 0$. Vậy $c'$ thuộc mã có tập xác định $N$. Hai mã có cùng số chiều, nên phép hoán vị biến mã này lên mã kia.

Nếu $\alpha' = \alpha^u$ thì tập xác định $Q$ đối với $\alpha$ trở thành $u^{-1} Q$ đối với $\alpha'$. Tập này bằng $Q$ hoặc $N$.
:::

Với $p = 7$, ta có $Q = \{1, 2, 4\} = K_1$, và các mã là hai mã Hamming $[7, 4]$. Với $p = 23$, tập $Q$ là $K_1$ (@fig:cycc-qr), và các mã là mã Golay cyclic của @eq:cycc-golay-g và mã có đa thức sinh đảo ngược. Với $p = 31$, cấp của 2 là 5, nên $Q$ là hợp của ba lớp kề.

::: figure fig:cycc-qr {fig=d5-cycc-qr width=0.6}
Các thặng dư modulo 23 trên một đường tròn. Các điểm tô đậm là 11 bình phương khác không, và đường đi theo phép nhân với 2. Nó đi qua mọi bình phương.
:::

## Cận căn bậc hai

Cả hai mã đều có từ trọng số lẻ, vì $11 \dots 1$ có trọng số $p$.

::: theorem thm:cycc-square-root (Cận căn bậc hai) {lean="none: dựa trên prop:cycc-qr-dimension"}
Cho $C$ là một mã thặng dư bậc hai nhị phân có độ dài nguyên tố $p$, và gọi $d$ là trọng số lẻ nhỏ nhất của một từ mã. Khi đó $d^2 \ge p$. Nếu $p \equiv 3 \pmod 4$ thì ta còn có $d^2 - d + 1 \ge p$.
:::

::: proof
Giả sử $C$ có tập xác định $Q$; với $N$, hãy đổi vai trò của hai tập trong lập luận dưới đây. Cho $c \in C$ có trọng số lẻ $d$, cho $u \in N$, và gọi $c'$ là từ với $c'(x) = \sum_i c_i x^{ui}$ trong $R_p$. Theo @eq:cycc-multiplier, biến đổi của nó bằng 0 trên $N$. Vậy tích $w = c c'$ trong $R_p$ có biến đổi $W_j = C_j C'_j = 0$ với mọi $j \ne 0$ (@prop:ffc-convolution). Tại $j = 0$, ta có $W_0 = c(1) c'(1) = d^2 = 1$ trong $\mathbb{F}_2$. Từ $11 \dots 1$ có cùng biến đổi, vì $p$ lẻ. Vậy theo @thm:ffc-fourier-inverse,
$$ c(x) \, c'(x) = 1 + x + \dots + x^{p-1} \quad \text{trong } R_p . $$
Vế trái là tổng của $d^2$ lũy thừa của $x$. Cả $p$ số mũ đều xuất hiện, nên $d^2 \ge p$.

Nếu $p \equiv 3 \pmod 4$ thì $-1 \in N$ và ta có thể lấy $u = -1$. Khi đó $d^2$ số mũ là các hiệu $i - i'$ của các vị trí với $c_i = c_{i'} = 1$. Cả $d$ cặp với $i = i'$ đều cho số mũ 0. Vậy có nhiều nhất $1 + d^2 - d$ số mũ khác nhau xuất hiện.
:::

Định lý nói về trọng số lẻ nhỏ nhất. Mục 6.7 chứng tỏ rằng trọng số này chính là khoảng cách tối thiểu.

Với $p = 23$, giá trị $d = 5$ cho $5^2 - 5 + 1 = 21 < 23$. Vậy $d \ge 6$, và vì $d$ lẻ nên $d \ge 7$. Đây là khoảng cách tối thiểu của mã Golay.

## Các chương trình

Hàm `Residue` trong `examples/D5/cyclic` tìm các mã mà không cần một mở rộng trường.

::: algorithm alg:cycc-qr (Hai mã thặng dư bậc hai)
1. đầu vào: một số nguyên tố $p \equiv \pm 1 \pmod 8$
2. tính tập $Q$ các bình phương $i^2 \bmod p$ với $1 \le i < p$, và tập $N$ các thặng dư khác không còn lại
3. $\varepsilon \leftarrow 1$ nếu $p \equiv 1 \pmod 8$, và $\varepsilon \leftarrow 0$ nếu $p \equiv 7 \pmod 8$
4. với $B = Q$ và $B = N$: xuất $\gcd \bigl( \varepsilon + \sum_{i \in B} x^i, \ x^p - 1 \bigr)$
:::

Vì sao thuật toán này đúng? Đặt $a(x) = \sum_{i \in Q} x^i$ và $b(x) = \sum_{i \in N} x^i$. Vì $2Q = Q$, ta có $a(\alpha^j)^2 = a(\alpha^{2j}) = a(\alpha^j)$, nên mọi giá trị đều nằm trong $\mathbb{F}_2$. Giá trị chỉ phụ thuộc vào tập $Q$, $N$ hay $\{0\}$ chứa $j$. Với $j \ne 0$, ta có $a(\alpha^j) + b(\alpha^j) = \sum_{i \ne 0} \alpha^{ij} = 1$, và phép nhân với $u \in N$ đổi chỗ $a$ và $b$. Vậy $a$ bằng 0 trên một trong hai tập $Q$, $N$ và bằng 1 trên tập kia. Tại $j = 0$, giá trị $\varepsilon + (p - 1)/2$ bằng 1 trong $\mathbb{F}_2$. Vậy $\varepsilon + a$ là lũy đẳng sinh của một trong hai mã, $\varepsilon + b$ là lũy đẳng sinh của mã kia, và @eq:cycc-gcd cho các đa thức sinh.

Để tìm các trọng số nhỏ nhất, hàm `MinWeights` duyệt qua cả $2^k$ từ mã theo thứ tự của một mã Gray. Với $p = 47$, đó là $2^{24}$ từ. Phép thử `TestResidue` cho bảng sau.

| $p$ | $k$ | $d$ lẻ nhỏ nhất theo cận | trọng số lẻ nhỏ nhất | trọng số chẵn nhỏ nhất lớn hơn 0 |
| --- | --- | --- | --- | --- |
| 7 | 4 | 3 | 3 | 4 |
| 17 | 9 | 5 | 5 | 6 |
| 23 | 12 | 7 | 7 | 8 |
| 31 | 16 | 7 | 7 | 8 |
| 41 | 21 | 7 | 9 | 10 |
| 47 | 24 | 9 | 11 | 12 |

Cận là chính xác với bốn số nguyên tố đầu tiên, nhưng không chính xác với 41 và 47 (@fig:cycc-sqrt).

::: figure fig:cycc-sqrt {fig=d5-cycc-sqrt width=0.85}
Cận căn bậc hai, làm tròn lên thành một số lẻ, và khoảng cách tối thiểu thực sự của các mã thặng dư bậc hai nhị phân với $p \le 47$. Đường cong là $\sqrt{p}$.
:::

Cách dựng này cũng dùng được trên $\mathbb{F}_q$ với mỗi số nguyên tố $q \ne p$ là một bình phương modulo $p$. Với $q = 3$ và $p = 11$, ta có $3 \equiv 5^2$, và tập xác định $Q = \{1, 3, 4, 5, 9\}$ cho một mã $[11, 6]_3$. Phép thử `TestTernaryGolay` tìm được khoảng cách tối thiểu 5. Theo định lý của Pless [@pless1968], mã này tương đương với mã Golay tam phân $\mathcal{G}_{11}$.

::: check chk:cycc-qr
1. Với những số nguyên tố $p < 100$ nào có $p > 47$ thì có các mã thặng dư bậc hai nhị phân?
2. Số nguyên tố $p = 103$ đồng dư với 7 modulo 8. Cận căn bậc hai nói gì về trọng số lẻ nhỏ nhất?
3. Chứng minh của $d^2 \ge p$ dùng giả thiết $d$ lẻ ở đâu?
:::

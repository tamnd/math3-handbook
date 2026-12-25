---
title: Đa tập, tập và vòng
source: content/D2-combinatorics/07-symbolic-method/03-smb-multiset.md
source_hash: "31cecef8"
translator: agent
reviewed_by: ""
---

Một dãy giữ thứ tự các số hạng của nó. Một phân hoạch của một số nguyên là một hợp thành khi bỏ qua thứ tự, và một vòng cổ là một dãy các hạt được đọc quanh một vòng tròn, không có hạt đầu tiên. Mục này cho các phép dựng của những đối tượng này: đa tập, tập các đối tượng khác nhau và vòng. Các phép toán của chúng trên các hàm sinh dùng các chuỗi $B(x^k)$ với mọi $k$, cùng hàm mũ và lôgarit hình thức.

## Hàm mũ và lôgarit hình thức

Cho $A(x)$ là một chuỗi lũy thừa hình thức có số hạng tự do 0. Khi đó $A^k$ không có số hạng nào dưới $x^k$, nên các tổng
$$ \exp A = \sum_{k \ge 0} \frac{A^k}{k!} , \qquad \log \frac{1}{1 - A} = \sum_{k \ge 1} \frac{A^k}{k} $$ {#eq:smb-exp-log}
là các chuỗi lũy thừa hình thức, và hệ số của $x^n$ trong mỗi tổng là một tổng hữu hạn trên $k \le n$. Với $A = x$, tổng thứ nhất là chuỗi $E(x)$ của @prop:gf-exp-add.

::: lemma lem:smb-exp-log (Quy tắc cho exp và log) {lean="none: needs `exp` and `log` of power series under `subst`; `log` is not in Mathlib"}
Cho $A$ và $B$ là các chuỗi lũy thừa hình thức có số hạng tự do 0.

1. $\exp(A + B) = \exp A \cdot \exp B$.
2. $(\exp A)' = A' \exp A$.
3. $\exp \bigl( \log \frac{1}{1 - A} \bigr) = \frac{1}{1 - A}$.
:::

::: proof
1. Theo định lý nhị thức trong vành giao hoán các chuỗi hình thức, $(A + B)^n/n! = \sum_{k=0}^{n} \frac{A^k}{k!} \frac{B^{n-k}}{(n-k)!}$. Lấy tổng theo $n$, và so sánh các hệ số của mỗi $x^m$, đều là các tổng hữu hạn.
2. Theo quy tắc tích của @prop:gf-derivative, $(A^k)' = k A^{k-1} A'$. Vậy $(\exp A)' = \sum_{k \ge 1} A^{k-1} A'/(k-1)! = A' \exp A$.
3. Đặt $L = \log \frac{1}{1 - A}$. Khi đó $L' = \sum_{k \ge 1} A^{k-1} A' = A'/(1 - A)$. Đặt $G = (1 - A) \exp L$. Theo phần 2, $G' = -A' \exp L + (1 - A) L' \exp L = 0$. Một chuỗi có đạo hàm 0 bằng số hạng tự do của nó, vì $n g_n = 0$ với $n \ge 1$. Vậy $G = 1$.
:::

## Đa tập

::: definition def:smb-multiset (Phép dựng đa tập)
Cho $\mathcal{B}$ là một lớp với $b_0 = 0$. **Phép dựng đa tập** $\operatorname{MSET}(\mathcal{B})$ là lớp các đa tập hữu hạn gồm các đối tượng của $\mathcal{B}$. Một đa tập như vậy là một cách chọn một bội $m_\beta \ge 0$ cho mỗi $\beta \in \mathcal{B}$, chỉ với hữu hạn $m_\beta \ne 0$, và kích thước của nó là $\sum_\beta m_\beta \lvert \beta \rvert$.
:::

::: lean def:smb-multiset
:::

Một đa tập là một [[multiset-selection|đa tập]] theo nghĩa của D1, một tập hợp trong đó một đối tượng có thể lặp lại và thứ tự không được tính. @fig:smb-multiset cho thấy một đa tập các cây.

::: figure fig:smb-multiset {fig=d2-smb-multiset width=0.85}
Một đa tập cỡ 10 từ một lớp các cây có gốc, với kích thước là số đỉnh. Các cây được nhóm theo loại, mỗi loại một màu, với bội $m_\beta$ của nó dưới nhóm. Mỗi loại $\beta$ cho thừa số $1/(1 - x^{\lvert \beta \rvert})$ của @eq:smb-multiset, và đa tập lấy số hạng $x^{m_\beta \lvert \beta \rvert}$ từ thừa số đó.
:::

::: theorem thm:smb-multiset (Phép dựng đa tập) {lean="none: needs Euler products over an infinite class, and `exp`/`log`"}
Cho $\mathcal{B}$ là một lớp với $b_0 = 0$. Khi đó $\operatorname{MSET}(\mathcal{B})$ là một lớp, và hàm sinh của nó là
$$ \operatorname{MSET}(\mathcal{B})(x) = \prod_{n \ge 1} \frac{1}{(1 - x^n)^{b_n}} = \exp \Bigl( \sum_{k \ge 1} \frac{B(x^k)}{k} \Bigr) . $$ {#eq:smb-multiset}
:::

::: proof
Cố định $N$. Một đa tập cỡ nhiều nhất $N$ có $m_\beta = 0$ với mỗi $\beta$ có $\lvert \beta \rvert > N$. Vậy nó là một cách chọn các bội của hữu hạn $\beta$ có $\lvert \beta \rvert \le N$, mỗi bội nhiều nhất $N$, và có hữu hạn đa tập ở mỗi kích thước.

Với một đối tượng $\beta$, các cách chọn $m_\beta$ tạo thành một lớp, đẳng cấu với $\operatorname{SEQ}(\{\beta\})$, với chuỗi $1/(1 - x^{\lvert \beta \rvert})$. Một đa tập cỡ nhiều nhất $N$ là một bộ các bội, mỗi bội ứng với một $\beta$ có $\lvert \beta \rvert \le N$. Theo @thm:smb-sum-product, chuỗi của các đa tập trùng với tích hữu hạn các $1/(1 - x^{\lvert \beta \rvert})$ đến $x^N$. Có $b_n$ thừa số $1/(1 - x^n)$, và các thừa số với $n > N$ không làm thay đổi các số hạng đến $x^N$. Vì $N$ tùy ý, điều này cho tích trong @eq:smb-multiset.

Với dạng thứ hai, phần 3 của @lem:smb-exp-log với $A = x^n$ cho $1/(1 - x^n) = \exp \bigl( \sum_{k \ge 1} x^{nk}/k \bigr)$. Theo phần 1, tích các thừa số này đến $n = N$ là hàm mũ của
$$ \sum_{n=1}^{N} b_n \sum_{k \ge 1} \frac{x^{nk}}{k} = \sum_{k \ge 1} \frac{1}{k} \sum_{n=1}^{N} b_n x^{nk} , $$
và tổng này trùng với $\sum_k B(x^k)/k$ đến $x^N$.
:::

Chuỗi ở vế phải của @eq:smb-multiset là [hàm mũ Pólya]{.idx} của $B$. Nó không phải là $\exp B(x)$. Các số hạng với $k \ge 2$ hiệu chỉnh cho các đối tượng lặp lại, và Chương 8 cho thấy chuỗi $\exp B(x)$ đơn thuần đếm các tập gồm các đối tượng có nhãn. Các phân hoạch số nguyên là ví dụ đầu tiên.

::: corollary cor:smb-partitions-again (Phân hoạch là đa tập) {lean="none: rests on the log derivative of the Euler product"}
Cho $\mathcal{I}$ là lớp các số nguyên dương. Khi đó $\operatorname{MSET}(\mathcal{I})$ là lớp các phân hoạch số nguyên, và chuỗi của nó là tích Euler @eq:gf-euler-product. Hơn nữa
$$ n \, p(n) = \sum_{k=1}^{n} \sigma(k) \, p(n - k) \qquad (n \ge 1) , $$ {#eq:smb-sigma-recurrence}
trong đó $\sigma(k)$ là tổng các ước của $k$.
:::

::: proof
Một phân hoạch của $n$ là một đa tập các số nguyên dương có tổng $n$. Ở đây $b_n = 1$ với mọi $n \ge 1$, nên @eq:smb-multiset là $\prod_n 1/(1 - x^n)$. Hệ thức truy hồi là trường hợp $b_d = 1$ của @alg:smb-polya-exp dưới đây, trong đó $c_k = \sum_{d \mid k} d = \sigma(k)$.
:::

Với $n = 4$, @eq:smb-sigma-recurrence là $4 \cdot 5 = 1 \cdot 3 + 3 \cdot 2 + 4 \cdot 1 + 7 \cdot 1$. Dạng tích của @eq:smb-multiset tốt cho các chứng minh, còn dạng mũ cho một hệ thức truy hồi nhanh cho các hệ số.

::: algorithm alg:smb-polya-exp (Hàm mũ Pólya)
1. đầu vào: các số $b_1, \dots, b_N$ của một lớp $\mathcal{B}$
2. với $k = 1, \dots, N$:
3. | $c_k \gets \sum_{d \mid k} d \, b_d$
4. $a_0 \gets 1$
5. với $n = 1, \dots, N$:
6. | $a_n \gets \frac{1}{n} \sum_{k=1}^{n} c_k \, a_{n-k}$
7. trả về các số $a_0, \dots, a_N$ của $\operatorname{MSET}(\mathcal{B})$
:::

Đặt $L = \sum_k B(x^k)/k$, để các đa tập có chuỗi $M = \exp L$. Khi đó
$$ x L'(x) = \sum_{k \ge 1} x^k B'(x^k) = \sum_{k \ge 1} \sum_{d \ge 1} d \, b_d \, x^{dk} = \sum_{n \ge 1} c_n x^n , $$
và $x M' = (x L') M$ theo phần 2 của @lem:smb-exp-log. Hệ số của $x^n$ ở hai vế chính là dòng 6. Thuật toán dùng khoảng $N^2$ phép toán trên số nguyên, và mỗi $a_n$ ra là một số nguyên. Trong `examples/D2/symbolic`, vòng lặp đầu cộng $d \, b_d$ vào mỗi bội của $d$:

```go file=examples/D2/symbolic/symbolic.go region=polyaexp
c := zeros(len(b))
for d := 1; d < len(b); d++ {
    db := new(big.Int).Mul(big.NewInt(int64(d)), b[d])
    for k := d; k < len(b); k += d {
        c[k].Add(c[k], db) // c_k is the sum of d b_d over d | k
    }
}
return eulerTransform(c) // n a_n = c_1 a_{n-1} + ... + c_n a_0
```

## Tập các đối tượng khác nhau

::: definition def:smb-powerset (Phép dựng tập con)
Cho $\mathcal{B}$ là một lớp với $b_0 = 0$. **Phép dựng tập con** $\operatorname{PSET}(\mathcal{B})$ là lớp các tập con hữu hạn của $\mathcal{B}$, với kích thước của một tập con là tổng các kích thước của các phần tử của nó.
:::

::: lean def:smb-powerset
:::

Một tập con là một đa tập với mỗi $m_\beta \in \{0, 1\}$. Vậy thừa số của $\beta$ là $1 + x^{\lvert \beta \rvert}$, và cùng chứng minh đó cho định lý tiếp theo, như @exr:smb-powerset-proof yêu cầu bạn kiểm tra.

::: theorem thm:smb-powerset (Phép dựng tập con) {lean="none: thư viện này chỉ có tích cho các lớp có hữu hạn đối tượng, chưa có công thức tổng quát"}
Cho $\mathcal{B}$ là một lớp với $b_0 = 0$. Khi đó
$$ \operatorname{PSET}(\mathcal{B})(x) = \prod_{n \ge 1} (1 + x^n)^{b_n} = \exp \Bigl( \sum_{k \ge 1} \frac{(-1)^{k-1}}{k} B(x^k) \Bigr) . $$ {#eq:smb-powerset}
:::

Với $\mathcal{B} = \mathcal{I}$, đây là chuỗi $\prod_n (1 + x^n)$ của các phân hoạch thành các phần phân biệt, @eq:gf-distinct-product. Với từ điển này, định lý Euler nói rằng các phần lẻ và các phần phân biệt cho cùng số đếm (@thm:odd-equals-distinct) có nghĩa là $\operatorname{MSET}$ của các số nguyên lẻ và $\operatorname{PSET}$ của mọi số nguyên là các lớp đẳng cấu.

## Vòng

::: definition def:smb-cycle (Phép dựng vòng)
Cho $\mathcal{B}$ là một lớp với $b_0 = 0$. Một vòng của $\mathcal{B}$ là một dãy $(\beta_1, \dots, \beta_k)$ với $k \ge 1$, sai khác một phép quay: các dãy $(\beta_1, \dots, \beta_k)$ và $(\beta_{j+1}, \dots, \beta_k, \beta_1, \dots, \beta_j)$ cho cùng một vòng. **Phép dựng vòng** $\operatorname{CYC}(\mathcal{B})$ là lớp các vòng này, với kích thước của dãy.
:::

::: lean def:smb-cycle
:::

::: theorem thm:smb-cycle (Phép dựng vòng) {lean="none: needs `log` of power series and the Möbius computation"}
Cho $\mathcal{B}$ là một lớp với $b_0 = 0$, và gọi $\varphi$ là hàm phi Euler. Khi đó
$$ \operatorname{CYC}(\mathcal{B})(x) = \sum_{k \ge 1} \frac{\varphi(k)}{k} \log \frac{1}{1 - B(x^k)} . $$ {#eq:smb-cycle}
:::

::: proof
Cố định $k \ge 1$, và cho phép quay $\rho$ gửi $(\beta_1, \dots, \beta_k)$ thành $(\beta_2, \dots, \beta_k, \beta_1)$. Các vòng có $k$ số hạng là các lớp dãy dưới các lũy thừa của $\rho$. Với một dãy $s$, tập các $j \in \{0, \dots, k-1\}$ với $\rho^j s = s$ đóng với phép cộng modulo $k$. Gọi $d$ là phần tử dương nhỏ nhất của tập này, hoặc $d = k$ nếu tập này là $\{0\}$. Khi đó $d$ là một ước của $k$, và tập này gồm các bội của $d$. Vậy $s, \rho s, \dots, \rho^{d-1} s$ khác nhau, và vòng của $s$ có $d$ dãy, mỗi dãy được giữ cố định bởi $k/d$ phép quay. Vậy mỗi vòng cho đúng $k$ cặp $(s, j)$ với $\rho^j s = s$, và số vòng có $k$ số hạng bằng $1/k$ lần số cặp này.

Đếm các cặp theo $j$. Đặt $g = \gcd(j, k)$. Một dãy được giữ cố định bởi $\rho^j$ đúng khi $\beta_i = \beta_{i+g}$ với mọi $i$, với chỉ số lấy modulo $k$, vì các bội của $j$ modulo $k$ là các bội của $g$. Một dãy như vậy là một khối $g$ số hạng lặp lại $k/g$ lần, với chuỗi $B(x^{k/g})^g$. Các $j$ với $\gcd(j, k) = g$ là $g j'$ với $\gcd(j', k/g) = 1$, và có $\varphi(k/g)$ số như vậy. Với $d = k/g$, các vòng có $k$ số hạng có chuỗi
$$ \frac{1}{k} \sum_{d \mid k} \varphi(d) \, B(x^d)^{k/d} . $$
Lấy tổng theo $k$ và đặt $k = dm$. Điều này cho $\sum_{d \ge 1} \frac{\varphi(d)}{d} \sum_{m \ge 1} \frac{B(x^d)^m}{m}$, chính là @eq:smb-cycle theo @eq:smb-exp-log.
:::

Đoạn đầu của chứng minh là một trường hợp của [bổ đề Burnside]{.idx}, mà Chương 10 chứng minh cho mọi nhóm hữu hạn. Với các [vòng cổ]{.idx} nhị phân, $\operatorname{CYC}(\mathcal{Z} + \mathcal{Z})$ với $B(x) = 2x$, hệ số của $x^n$ trong @eq:smb-cycle là
$$ \frac{1}{n} \sum_{d \mid n} \varphi(d) \, 2^{n/d} , $$ {#eq:smb-necklaces}
bằng $(64 + 8 + 2 \cdot 4 + 2 \cdot 2)/6 = 14$ với $n = 6$. Chương 10 đếm các vòng cổ sai khác phép quay và phép phản xạ, và với các hạt nhiều màu.

::: check chk:smb-multiset
1. Dùng @alg:smb-polya-exp để tìm số phân hoạch của 5 từ $p(0), \dots, p(4)$.
2. Một lớp $\mathcal{B}$ có hai đối tượng cỡ 1 và không có đối tượng ở các cỡ khác. $\operatorname{MSET}(\mathcal{B})$ có bao nhiêu đối tượng cỡ 3, và $\operatorname{PSET}(\mathcal{B})$ có bao nhiêu?
3. Dùng @eq:smb-necklaces để đếm các vòng cổ nhị phân độ dài 4, và liệt kê chúng.
:::

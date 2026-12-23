---
title: "Dãy ma trận và cây tìm kiếm"
source: content/D12-algorithms/08-dynamic-programming/05-dyp-chains.md
source_hash: "486361ac"
translator: agent
reviewed_by: ""
---

## Thứ tự của một tích ma trận

Tích của một ma trận $p \times q$ và một ma trận $q \times r$ theo cách nhân ở trường phổ thông cần $pqr$ phép nhân số. Phép nhân ma trận có tính kết hợp, nên một tích $A_1 A_2 \cdots A_n$ có cùng giá trị với mọi cách đặt ngoặc, nhưng chi phí có thể khác nhau rất nhiều. Cho $A_i$ là một ma trận $d_{i-1} \times d_i$. Với $d = (10, 100, 5, 50)$, thứ tự $(A_1 A_2) A_3$ tốn $10 \cdot 100 \cdot 5 + 10 \cdot 5 \cdot 50 = 7500$, và $A_1 (A_2 A_3)$ tốn $100 \cdot 5 \cdot 50 + 10 \cdot 100 \cdot 50 = 75000$, gấp mười lần.

Bài toán **thứ tự nhân dãy ma trận** tìm một cách đặt ngoặc có tổng chi phí nhỏ nhất. Một cách đặt ngoặc là một cây nhị phân đầy đủ với các lá $A_1, \dots, A_n$ theo thứ tự. Theo D1, có $C_{n-1}$ cây như vậy, trong đó $C_k$ là số Catalan (@def:catalan-number, @thm:catalan-formula). Vì $C_{n-1}$ tăng như $4^n / n^{3/2}$, việc tìm qua mọi cây là vô vọng khi $n$ lớn. Gốc của cây là tích cuối cùng, $(A_1 \cdots A_k)(A_{k+1} \cdots A_n)$ với một $k$ nào đó, và hai cây con là các thứ tự cho hai phần. Đây là cùng phép tách cho hệ thức truy hồi của các số Catalan, và ở đây các bài toán con là các khoảng $i \le j$.

::: proposition prop:dyp-matrix-chain (Hệ thức truy hồi cho dãy ma trận) {lean="none: thư viện này chưa phát biểu chi phí của một cách đặt ngoặc cho một dãy ma trận"}
Cho $m(i, j)$ là chi phí nhỏ nhất của tích $A_i \cdots A_j$. Khi đó $m(i, i) = 0$, và với $i < j$,
$$
m(i, j) = \min_{i \le k < j} \bigl(m(i, k) + m(k + 1, j) + d_{i-1} d_k d_j\bigr).
$$
Bảng của mọi $m(i, j)$ mất $O(n^3)$ bước và bộ nhớ $O(n^2)$.
:::

::: proof
Một tích của $A_i \cdots A_j$ với $i < j$ kết thúc bằng một phép nhân các tích $A_i \cdots A_k$ và $A_{k+1} \cdots A_j$, với một $k$ nào đó. Đây là một ma trận $d_{i-1} \times d_k$ và một ma trận $d_k \times d_j$, nên bước cuối tốn $d_{i-1} d_k d_j$. Phần còn lại của chi phí là chi phí của hai cây con, ít nhất là $m(i, k) + m(k+1, j)$, và cả hai cận đều đạt được bởi các cây con tối ưu. Có $O(n^2)$ cặp $(i, j)$ và mỗi cặp thử $O(n)$ giá trị của $k$. Các cặp phải được tính theo thứ tự tăng dần của $j - i$, vì $m(i, j)$ chỉ dùng các khoảng ngắn hơn.
:::

::: algorithm alg:dyp-matrix-chain (Thứ tự nhân dãy ma trận)
Đầu vào: các kích thước $d_0, d_1, \dots, d_n$.

1. đặt $m(i, i) = 0$ với $i = 1, \dots, n$
2. với $\ell = 2, \dots, n$, với $i = 1, \dots, n - \ell + 1$:
3. $\quad$ đặt $j = i + \ell - 1$, tính $m(i, j)$ theo @prop:dyp-matrix-chain, và cho $s(i, j)$ là một $k$ cho giá trị nhỏ nhất
4. trả về $m(1, n)$, và thứ tự: tách $A_1 \cdots A_n$ tại $s(1, n)$, và tách mỗi phần theo cùng cách
:::

```go file=examples/D12/dynprog/chain.go region=matrix-chain
for l := 2; l <= n; l++ { // the length of the chain
    for i := 1; i+l-1 <= n; i++ {
        j := i + l - 1
        m[i][j] = -1
        for k := i; k < j; k++ { // split as (A_i ... A_k)(A_k+1 ... A_j)
            q := m[i][k] + m[k+1][j] + d[i-1]*d[k]*d[j]
            if m[i][j] < 0 || q < m[i][j] {
                m[i][j], s[i][j] = q, k
            }
        }
    }
}
```

@fig:dyp-matrix-chain cho thấy bảng cho sáu ma trận với $d = (20, 5, 40, 10, 30, 5, 15)$. Hàng đầu là $0, 4000, 3000, 6500, 4250, 5625$, nên chi phí tốt nhất là 5625, với thứ tự $A_1(((A_2 A_3)(A_4 A_5))A_6)$. Tích từ trái sang phải tốn 22500, và thứ tự tệ nhất tốn 51250.

::: figure fig:dyp-matrix-chain {fig=d12-dyp-matrix-chain width=0.95}
Bảng chi phí $m(i, j)$ cho sáu ma trận với $d = (20, 5, 40, 10, 30, 5, 15)$, và cây của thứ tự tốt nhất. Các ô của các cây con của cây tốt nhất có màu nhấn. Mỗi nút trong của cây là một tích, được ghi chi phí của nó.
:::

## Cây tìm kiếm nhị phân tối ưu

Một cây tìm kiếm nhị phân trên các khóa $1 < 2 < \dots < n$ (@def:dst-bst) tìm thấy khóa $k$ sau số phép so sánh bằng độ sâu của $k$, với gốc ở độ sâu 1. Nếu khóa $k$ được tìm với xác suất $p_k$, thì số phép so sánh kỳ vọng là
$$
\operatorname{cost}(T) = \sum_{k=1}^{n} p_k \operatorname{depth}_T(k).
$$
Một **cây tìm kiếm nhị phân tối ưu** cho $p_1, \dots, p_n$ là một cây tìm kiếm nhị phân có chi phí nhỏ nhất. Cây cân bằng không phải lúc nào cũng tối ưu. Với ba khóa có $p = (0.5, 0.1, 0.4)$, cây có gốc 2 tốn $0.1 + 2 \cdot 0.9 = 1.9$. Cây có gốc 1, rồi 3, rồi 2, tốn $0.5 + 2 \cdot 0.4 + 3 \cdot 0.1 = 1.6$, và đây là chi phí nhỏ nhất.

Các bài toán con lại là các khoảng. Cho $e(i, j)$ là chi phí nhỏ nhất của một cây trên các khóa $i, \dots, j$ với các trọng số $p_i, \dots, p_j$, cho $e(i, i - 1) = 0$ với cây rỗng, và cho $w(i, j) = p_i + \dots + p_j$.

::: theorem thm:dyp-optimal-bst (Cây tìm kiếm nhị phân tối ưu) {lean="none: thư viện này chưa phát biểu chi phí kỳ vọng của một lần tìm kiếm trong cây tìm kiếm nhị phân"}
Với $1 \le i \le j \le n$,
$$
e(i, j) = w(i, j) + \min_{i \le r \le j} \bigl(e(i, r - 1) + e(r + 1, j)\bigr).
$$
Vậy @alg:dyp-optimal-bst tìm một cây tìm kiếm nhị phân tối ưu trong $O(n^3)$ bước.
:::

::: proof
Một cây tìm kiếm trên $i, \dots, j$ có một gốc $r$, và theo thứ tự tìm kiếm, cây con trái của nó chứa các khóa $i, \dots, r - 1$ và cây con phải chứa các khóa $r + 1, \dots, j$. Mỗi khóa trong một cây con có độ sâu trong cả cây lớn hơn một so với trong cây con. Vậy chi phí của cây là $p_r + \operatorname{cost}(L) + w(i, r-1) + \operatorname{cost}(R) + w(r+1, j)$, tức là $w(i, j) + \operatorname{cost}(L) + \operatorname{cost}(R)$. Với một gốc cố định, đại lượng này nhỏ nhất khi $L$ và $R$ tối ưu, và mỗi cặp cây tìm kiếm trên hai khoảng cho một cây tìm kiếm có gốc $r$. Khi đó giá trị nhỏ nhất theo $r$ là $e(i, j)$. Có $O(n^2)$ khoảng, mỗi khoảng có $O(n)$ gốc.
:::

::: algorithm alg:dyp-optimal-bst (Cây tìm kiếm nhị phân tối ưu)
Đầu vào: các trọng số $p_1, \dots, p_n \ge 0$.

1. đặt $e(i, i - 1) = 0$ và $w(i, i - 1) = 0$ với $i = 1, \dots, n + 1$
2. với $\ell = 1, \dots, n$, với $i = 1, \dots, n - \ell + 1$:
3. $\quad$ đặt $j = i + \ell - 1$ và $w(i, j) = w(i, j - 1) + p_j$
4. $\quad$ tính $e(i, j)$ theo @thm:dyp-optimal-bst, và cho $\rho(i, j)$ là một gốc $r$ cho giá trị nhỏ nhất
5. trả về $e(1, n)$, và cây có gốc $\rho(1, n)$ với các cây con được dựng theo cùng cách
:::

```go file=examples/D12/dynprog/chain.go region=optimal-bst
for l := 1; l <= n; l++ {
    for i := 1; i+l-1 <= n; i++ {
        j := i + l - 1
        w[i][j] = w[i][j-1] + p[j]
        e[i][j] = -1
        for r := i; r <= j; r++ { // the root r: each key goes one level deeper
            q := e[i][r-1] + e[r+1][j] + w[i][j]
            if e[i][j] < 0 || q < e[i][j] {
                e[i][j] = q
            }
        }
    }
}
```

Knuth nghiên cứu bài toán này với các trọng số cho cả các lần tìm kiếm thất bại, giữa hai khóa. Cùng hệ thức truy hồi đó vẫn đúng khi các trọng số này được cộng vào $w(i, j)$. Ông chứng minh rằng các gốc có thể được chọn sao cho $\rho(i, j - 1) \le \rho(i, j) \le \rho(i + 1, j)$. Khi đó bước 4 chỉ thử các gốc giữa hai cận này. Với một giá trị của $\ell$, các miền này cộng lại thành $O(n)$, nên toàn bộ bảng mất $O(n^2)$ bước [@knuth1971].

::: check chk:dyp-chains
1. Tìm thứ tự tốt nhất và chi phí của nó với $d = (5, 10, 3, 12, 5)$.
2. Một dãy sáu ma trận có bao nhiêu thứ tự?
3. Tìm một cây tìm kiếm tối ưu cho các trọng số $p = (0.2, 0.2, 0.6)$.
:::

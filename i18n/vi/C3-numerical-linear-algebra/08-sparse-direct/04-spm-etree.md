---
title: Cây khử
source: content/C3-numerical-linear-algebra/08-sparse-direct/04-spm-etree.md
source_hash: "7b2a51a5"
translator: agent
reviewed_by: ""
---

Một chương trình cần mẫu của toàn bộ các hàng và các cột của $L$, tìm được nhanh, và một thứ tự cho công việc. Cả hai đều đến từ một cây.

::: definition def:spm-elimination-tree (Cây khử)
Cho $A = LL^{\mathsf T}$. Với mỗi cột $j$ có một phần tử khác không bên dưới đường chéo, cha của $j$ là

$$\operatorname{parent}(j) = \min \{ i > j : l_{ij} \ne 0 \}.$$

Một cột không có phần tử khác không nào bên dưới đường chéo là một gốc. **Cây khử** của $A$ là đồ thị trên các đỉnh $1, \dots, n$ với một cạnh từ mỗi $j$ tới cha của nó.
:::

::: lean def:spm-elimination-tree
:::

Vì $\operatorname{parent}(j) > j$, cây khử là một rừng. Nếu $G(A)$ liên thông, lấy một đường đi từ $j < n$ tới $n$. Đỉnh đầu tiên $i > j$ của nó cho một đường đi lấp đầy từ $j$ tới $i$, nên $j$ có cha, và cây có gốc $n$. Các đỉnh trên đường đi từ $j$ lên tới gốc, kể cả $j$, là các tổ tiên của $j$.

Ví dụ: @fig:spm-etree cho thấy các cây của lưới $3 \times 3$ theo hai thứ tự. Trong (b), cha của $1, \dots, 8$ là $3, 3, 7, 6, 6, 7, 8, 9$.

::: figure fig:spm-etree {fig=c3-spm-etree width=0.95}
Các cây khử của lưới $3 \times 3$ theo hai thứ tự. (a) Theo thứ tự tự nhiên, cây là đường đi $1, 2, \dots, 9$, và $L$ có 29 phần tử khác không. (b) Theo một thứ tự chia cắt lồng nhau, cột giữa đứng cuối (7, 8, 9 từ trên xuống), sau các điểm giữa 3 và 6 của hai bên. Cây có 5 tầng thay vì 9, và $L$ có 26 phần tử khác không.
:::

## Cấu trúc của các hàng

::: lemma lem:spm-etree-climb (Leo lên cây) {lean="none: phát biểu nói về cấu trúc của L khi không có triệt tiêu, giả thiết của thm:spm-fill-path, mà bài để ở mức không hình thức"}
Cho $i > j$ với $l_{ij} \ne 0$, và cho $p = \operatorname{parent}(j)$. Khi đó $p \le i$, và nếu $p < i$ thì $l_{ip} \ne 0$.
:::

::: proof
$p \le i$ theo định nghĩa của cha. Cho $p < i$. Cả $i$ và $p$ đều là đỉnh kề của $j$ trong $G_{j-1}$, nên bước $j$ nối chúng với nhau. Các bước $j + 1, \dots, p - 1$ không bỏ cạnh nào giữa $i$ và $p$. Vậy $\{i, p\}$ là một cạnh của $G_{p-1}$, nghĩa là $l_{ip} \ne 0$.
:::

::: corollary cor:spm-etree-ancestor (Các phần tử khác không nằm trên đường đi lên) {lean="none: kết quả suy ra từ lem:spm-etree-climb, cũng chưa được phát biểu"}
Nếu $l_{ij} \ne 0$ với $i > j$, thì $i$ là một tổ tiên của $j$.
:::

::: proof
Cho $p_0 = j$ và $p_{s+1} = \operatorname{parent}(p_s)$. Theo @lem:spm-etree-climb, chừng nào $p_s < i$ ta có $l_{i p_s} \ne 0$ và $p_{s+1} \le i$. Các số $p_s$ tăng và luôn không lớn hơn $i$, nên chúng tới được $i$.
:::

::: theorem thm:spm-etree-rows (Các hàng của L là các cây con) {lean="none: chứng minh dùng định lý đường lấp đầy và bổ đề leo cây, thm:spm-fill-path và lem:spm-etree-climb, cũng chưa được phát biểu"}
Cho $i$ là một hàng. Các cột $j \le i$ với $l_{ij} \ne 0$ là $i$ và các đỉnh trên các đường đi trong cây khử từ mỗi $k < i$ với $a_{ik} \ne 0$ lên tới $i$. Chúng tạo thành một cây con có gốc $i$.
:::

::: proof
Cho $a_{ik} \ne 0$ với $k < i$. Khi đó $l_{ik} \ne 0$, và $i$ là một tổ tiên của $k$ theo @cor:spm-etree-ancestor. Theo @lem:spm-etree-climb, áp dụng cho $k$, cha của nó, và cứ thế, hàng $i$ có một phần tử khác không ở mỗi cột trên đường đi từ $k$ lên tới $i$.

Tiếp theo, giả sử $G(A)$ có một đường đi $k = w_0, w_1, \dots, w_r = j$ với $w_s < j$ khi $s < r$. Ta chứng minh bằng quy nạp theo $r$ rằng $j$ là một tổ tiên của $k$. Với $r = 1$, $l_{jk} \ne 0$, và @cor:spm-etree-ancestor áp dụng được. Với $r \ge 2$, cho $m$ là số lớn nhất trong $w_0, \dots, w_{r-1}$. Phần từ $m$ tới $j$ là một đường đi lấp đầy, nên $j$ là một tổ tiên của $m$. Nếu $m \ne k$, phần từ $k$ tới $m$ là một đường đi ngắn hơn cùng loại, nên $m$ là một tổ tiên của $k$.

Bây giờ cho $l_{ij} \ne 0$ với $j < i$. Theo @thm:spm-fill-path, có một đường đi $i, v_1, \dots, v_t = j$ với $v_s < j$ khi $s < t$. Khi đó $k = v_1$ có $a_{ik} \ne 0$, và $j$ là một tổ tiên của $k$ theo bước trên. Ngoài ra $i$ là một tổ tiên của $j$. Vậy $j$ nằm trên đường đi từ $k$ lên tới $i$.
:::

Ta gọi tập này là cây con hàng của $i$. Để tìm nó, hãy leo lên cây từ mỗi $k$ với $a_{ik} \ne 0$ cho tới khi bạn tới $i$ hoặc một đỉnh đã đánh dấu. Ví dụ: trong @fig:spm-etree (b), hàng 9 của $A$ có các phần tử khác không ở các cột 2, 5 và 8. Các đường đi $2, 3, 7, 8, 9$ và $5, 6, 7, 8, 9$ cho hàng 9 của $L$ 7 phần tử khác không của nó.

## Tìm cây

Thuật toán của Liu tìm cây từ mẫu của $A$, theo từng hàng [@liu1990]. Cây của $i - 1$ đỉnh đầu tiên là một phần của cây của $A$. Theo @thm:spm-etree-rows, đường đi từ một đỉnh kề $k < i$ của $i$ đi lên tới gốc của cây chứa nó trong rừng này, và gốc này nhận cha $i$. Một mảng thứ hai `anc` gồm các lối tắt làm các lần leo ngắn lại.

::: algorithm alg:spm-etree (Cây khử, thuật toán của Liu với nén đường đi)
1. với $i = 1, \dots, n$
2. | $\mathrm{parent}(i) \leftarrow 0$, $\mathrm{anc}(i) \leftarrow 0$
3. | với mỗi $k < i$ có $a_{ik} \ne 0$
4. | | $r \leftarrow k$
5. | | trong khi $r \ne 0$ và $r < i$
6. | | | $t \leftarrow \mathrm{anc}(r)$, $\mathrm{anc}(r) \leftarrow i$
7. | | | nếu $t = 0$ thì $\mathrm{parent}(r) \leftarrow i$
8. | | | $r \leftarrow t$
:::

Ở đây 0 có nghĩa là “không có”. Trong chương trình, các đỉnh được đếm từ 0, và $-1$ có nghĩa là không có.

```go file=examples/C3/sparse/sparse.go region=etree
for i := 0; i < n; i++ {
    parent[i], anc[i] = -1, -1
    for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
        for r := A.Col[p]; r != -1 && r < i; {
            next := anc[r]
            anc[r] = i
            if next == -1 {
                parent[r] = i
            }
            r = next
        }
    }
}
```

Thời gian là $O(\operatorname{nnz}(A) \log n)$, và trong thực tế nó gần với $\operatorname{nnz}(A)$ [@liu1990].

## Phân tích ký hiệu

Một chương trình Cholesky thưa chạy theo hai giai đoạn. **Phân tích ký hiệu** tìm cấu trúc của $L$ từ mẫu của $A$, và cấp phát bộ nhớ. Sau đó phép phân tích số tính các giá trị. Với nhiều hệ có cùng một mẫu, giai đoạn ký hiệu chỉ chạy một lần.

::: proposition prop:spm-symbolic (Các cột từ các con) {lean="none: cấu trúc của L là cấu trúc ký hiệu khi không có triệt tiêu, mà bài để ở mức không hình thức, và phép đếm số phép toán không có mô hình trong Lean"}
Với mỗi cột $j$, cấu trúc của cột $j$ của $L$ bên dưới đường chéo là

$$\{ i > j : a_{ij} \ne 0 \} \cup \bigcup_{c :\, \operatorname{parent}(c) = j} \{ i > j : l_{ic} \ne 0 \}.$$

Vậy cấu trúc của $L$ có thể được tìm trong $O(\operatorname{nnz}(A) + \operatorname{nnz}(L))$ phép toán.
:::

::: proof
Nếu $c$ là một con của $j$ và $l_{ic} \ne 0$ với $i > j$, thì @lem:spm-etree-climb cho $l_{ij} \ne 0$. Ngược lại, cho $l_{ij} \ne 0$ với $i > j$ và $a_{ij} = 0$. Theo @thm:spm-etree-rows, $j$ nằm trên đường đi từ một $k \ne j$ nào đó với $a_{ik} \ne 0$ lên tới $i$. Đỉnh đứng trước $j$ trên đường đi đó là một con $c$ với $l_{ic} \ne 0$. Mỗi danh sách của một con được đọc một lần, bởi cha của nó.
:::

::: algorithm alg:spm-symbolic (Số phần tử của các cột của nhân tử)
1. tìm cây khử bằng @alg:spm-etree
2. với $j = 1, \dots, n$
3. | $S_j \leftarrow \{ i > j : a_{ij} \ne 0 \}$
4. | với mỗi con $c$ của $j$: $S_j \leftarrow S_j \cup (S_c \setminus \{j\})$, và giải phóng $S_c$
5. | $c_j \leftarrow \lvert S_j \rvert + 1$
:::

Các phương pháp nhanh hơn tìm các số đếm này trong thời gian gần với $\operatorname{nnz}(A)$ [@davis2006, Chapter 4].

## Cây như một lịch làm việc

Cột $j$ của $L$ chỉ cần các cột $t < j$ với $l_{jt} \ne 0$, và đó là các hậu duệ của $j$. Vậy các cây con rời nhau có thể được tính cùng lúc, và chiều cao của cây chặn số bước song song. Trên lưới $30 \times 30$, thứ tự tự nhiên và Cuthill-McKee ngược cho một đường đi gồm 900 tầng. Bậc nhỏ nhất cho 109 tầng, và chia cắt lồng nhau cho 82.

## Cholesky nhìn lên

Viết khối đầu cấp $k$ dưới dạng

$$\begin{pmatrix} A_{11} & a_{12} \\ a_{12}^{\mathsf T} & a_{kk} \end{pmatrix} = \begin{pmatrix} L_{11} & 0 \\ \ell_{12}^{\mathsf T} & l_{kk} \end{pmatrix} \begin{pmatrix} L_{11}^{\mathsf T} & \ell_{12} \\ 0 & l_{kk} \end{pmatrix}.$$

Khi đó $L_{11} \ell_{12} = a_{12}$ và $l_{kk} = \sqrt{a_{kk} - \ell_{12}^{\mathsf T} \ell_{12}}$. Mẫu của $\ell_{12}$ là cây con hàng của $k$, và chương trình chỉ giải tìm các ẩn này.

::: algorithm alg:spm-sparse-cholesky (Cholesky thưa nhìn lên)
1. với $k = 1, \dots, n$
2. | $S \leftarrow$ các đỉnh trên các đường đi từ mỗi $j < k$ có $a_{kj} \ne 0$ lên tới $k$, không kể $k$
3. | $x_j \leftarrow a_{kj}$ với $j \in S$
4. | $d \leftarrow a_{kk}$
5. | với $j \in S$ theo thứ tự tăng dần
6. | | $l_{kj} \leftarrow x_j / l_{jj}$, $d \leftarrow d - l_{kj}^{2}$
7. | | với mỗi $i$ có $j < i < k$ và $l_{ij} \ne 0$: $x_i \leftarrow x_i - l_{ij} l_{kj}$
8. | $l_{kk} \leftarrow \sqrt{d}$
:::

```go file=examples/C3/sparse/sparse.go region=sparse-cholesky
for k := 0; k < n; k++ {
    // the pattern of row k: climb the tree from each a_ik, i < k
    mark[k] = k
    s := []int{}
    d := 0.0
    for p := A.RowPtr[k]; p < A.RowPtr[k+1]; p++ {
        i := A.Col[p]
        if i > k {
            continue
        }
        if i == k {
            d = A.Val[p]
            continue
        }
        x[i] = A.Val[p]
        for ; mark[i] != k; i = parent[i] {
            mark[i] = k
            s = append(s, i)
        }
    }
    sort.Ints(s) // children come before their parents
    // solve with the rows above for row k of L
    for _, j := range s {
        lkj := x[j] / vals[j][0]
        x[j] = 0
        for q := 1; q < len(cols[j]); q++ {
            x[cols[j][q]] -= vals[j][q] * lkj
        }
        d -= lkj * lkj
        cols[j] = append(cols[j], k)
        vals[j] = append(vals[j], lkj)
    }
    if d <= 0 {
        return nil, ErrNotPositive
    }
    cols[k] = append(cols[k], k)
    vals[k] = append(vals[k], math.Sqrt(d))
}
```

Chương trình lưu $L$ theo các cột, và hàng $k$ thêm một phần tử vào cuối mỗi cột $j \in S$.

::: check chk:spm-etree
1. Cây khử của một ma trận đường chéo là gì?
2. Trong @fig:spm-etree (b), hàng 8 của $L$ có những phần tử nào?
3. Một cây có chiều cao 12 và 1,000 đỉnh. Với số bộ xử lý không giới hạn, phép phân tích cần ít nhất bao nhiêu bước, nếu mỗi cột tốn một bước?
:::

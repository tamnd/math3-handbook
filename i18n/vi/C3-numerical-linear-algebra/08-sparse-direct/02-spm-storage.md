---
title: Lưu trữ
source: content/C3-numerical-linear-algebra/08-sparse-direct/02-spm-storage.md
source_hash: "c59512f7"
translator: agent
reviewed_by: ""
---

Một chương trình thưa chỉ lưu các phần tử có thể khác không. Tập các vị trí $(i, j)$ của chúng là **mẫu thưa** của ma trận, và $\operatorname{nnz}(A)$ là số các vị trí đó. Một phần tử được lưu vẫn có thể mang giá trị 0.

## Ba định dạng

Định dạng tọa độ, hay [định dạng bộ ba]{.idx}, lưu ba mảng `Row`, `Col` và `Val` có độ dài $\operatorname{nnz}(A)$, theo thứ tự bất kỳ. Đây là định dạng dễ dựng nhất, vì một chương trình phần tử hữu hạn thêm mỗi đóng góp thành một bộ ba mới. Nhưng nó không có cách nhanh để tìm một hàng hay một cột.

::: definition def:spm-csr (Định dạng hàng thưa nén)
Cho $A$ là một ma trận $n \times n$, với các hàng và các cột được đếm từ 0. **Định dạng hàng thưa nén** của $A$ gồm ba mảng. `Val` chứa các giá trị được lưu theo từng hàng, và `Col[p]` là cột của `Val[p]`. `RowPtr` có độ dài $n + 1$, với `RowPtr[0]` $= 0$, và các phần tử của hàng $i$ là các phần tử có $\mathrm{RowPtr}[i] \le p < \mathrm{RowPtr}[i + 1]$. Vậy `RowPtr[n]` $= \operatorname{nnz}(A)$. Trong mỗi hàng, các cột được xếp theo thứ tự tăng dần.
:::

::: lean def:spm-csr
:::

Tên ngắn là CSR. @fig:spm-csr cho thấy các mảng của một ma trận cấp 5.

::: figure fig:spm-csr {fig=c3-spm-csr width=0.95}
Một ma trận cấp 5 với 13 phần tử khác không và dạng hàng thưa nén của nó, đếm từ 0. Các mảng `Col` và `Val` liệt kê các phần tử theo từng hàng. Các mũi tên từ `RowPtr` $= (0, 2, 4, 7, 11, 13)$ chỉ tới phần tử đầu tiên của mỗi hàng, và con trỏ cuối là số phần tử.
:::

Ví dụ: trong @fig:spm-csr, hàng 3 là $(1, 0, 2, 7, 3)$. Đó là các phần tử 7 tới 10 của các mảng: các giá trị 1, 2, 7, 3 ở các cột 0, 2, 3, 4.

**Định dạng cột thưa nén**, hay CSC, lưu ma trận theo các cột theo cùng cách, với `ColPtr`, `Row` và `Val`. Nó là dạng CSR của $A^{\mathsf T}$. Một chương trình chuyển dạng này sang dạng kia trong $O(n + \operatorname{nnz}(A))$ phép toán bằng cách đếm các phần tử của mỗi cột (@exr:spm-transpose). Các chương trình Cholesky thưa lưu tam giác dưới của $A$ và nhân tử $L$ theo các cột.

## Tích với một vectơ

Tích $y = Ax$ là phép toán thường gặp nhất trên một ma trận thưa. Các phương pháp lặp của các Chương 9 tới 13 không cần gì khác từ $A$.

::: algorithm alg:spm-csr-matvec (Tích y = Ax ở dạng hàng thưa nén)
1. với $i = 0, \dots, n - 1$
2. | $s \leftarrow 0$
3. | với $p = \mathrm{RowPtr}[i], \dots, \mathrm{RowPtr}[i + 1] - 1$
4. | | $s \leftarrow s + \mathrm{Val}[p] \cdot x[\mathrm{Col}[p]]$
5. | $y[i] \leftarrow s$
:::

```go file=examples/C3/sparse/sparse.go region=csr-matvec
for i := 0; i < A.N; i++ {
    s := 0.0
    for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
        s += A.Val[p] * x[A.Col[p]]
    }
    y[i] = s
}
```

::: proposition prop:spm-csr-matvec (Chi phí của phép nhân) {lean="none: một phép đếm flop và số các số được lưu, và cuốn sách không có mô hình chi phí của thuật toán trong Lean"}
@alg:spm-csr-matvec tính $y = Ax$. Nó đọc mỗi phần tử được lưu một lần và tốn $2 \operatorname{nnz}(A)$ flop. Dạng hàng thưa nén chiếm $\operatorname{nnz}(A)$ số, $\operatorname{nnz}(A)$ chỉ số cột và $n + 1$ con trỏ.
:::

::: proof
Các khoảng $\mathrm{RowPtr}[i] \le p < \mathrm{RowPtr}[i + 1]$ cắt các chỉ số $0, \dots, \operatorname{nnz}(A) - 1$ thành các mảnh rời nhau, mỗi mảnh ứng với một hàng. Vậy vòng lặp trong đi qua mỗi phần tử được lưu một lần, cho hàng của chính nó, và cộng thêm $a_{ij} x_j$. Các phần tử khác của hàng bằng 0, nên $s = (Ax)_i$. Mỗi lần đi qua tốn một phép nhân và một phép cộng.
:::

Việc truy cập $x$ đi qua `Col`, nên mỗi flop cần một giá trị và một chỉ số từ bộ nhớ. Điều này làm phép nhân chậm hơn nhiều tính theo mỗi flop so với các phép toán dày đặc.

## Hình ảnh của một mẫu

Một **biểu đồ mẫu thưa** của một ma trận có một dấu chấm tại vị trí $(i, j)$ cho mỗi phần tử được lưu, với hàng $i$ được đếm từ trên xuống. @fig:spm-opening là một ví dụ. Nó cho thấy cấu trúc, chẳng hạn một dải băng, các khối hay các hàng dày đặc, nhưng không cho thấy các giá trị.

Cấu trúc đơn giản nhất là một dải băng. Với một ma trận đối xứng có $a_{ij} = 0$ khi $\lvert i - j \rvert > \beta$, ta gọi $\beta$ là nửa độ rộng băng (@def:dls-band). Cholesky giữ nguyên dải băng (@prop:dls-band-lu), nên nhân tử vừa trong $n(\beta + 1)$ số và tốn khoảng $n \beta^{2}$ flop.

Ví dụ: ma trận 5 điểm của lưới $k \times k$ theo thứ tự tự nhiên có $\beta = k$, vì điểm lân cận bên dưới điểm $v$ là $v + k$ (@exr:spm-half-bandwidth). Cholesky băng lưu khoảng $k^{3}$ số và tốn khoảng $k^{4}$ flop. Nhưng một hàng của $A$ chỉ có 5 phần tử khác không trong $2k + 1$ vị trí của nó trong dải băng. Phần còn lại của chương hỏi những phần tử nào của dải băng bị lấp đầy, và các thứ tự khác làm tốt hơn như thế nào.

::: pitfall pit:spm-insert
Đừng dựng một ma trận CSR bằng cách chèn từng phần tử một. Mỗi lần chèn dời tất cả các phần tử phía sau, nên $\operatorname{nnz}(A)$ lần chèn có thể tốn $O(\operatorname{nnz}(A)^{2})$ phép toán. Hãy gom các bộ ba, và chuyển đổi chúng một lần ở cuối.
:::

::: check chk:spm-storage
1. Viết các mảng CSR của ma trận đường chéo $\operatorname{diag}(1, 2, 3)$, đếm từ 0.
2. Một ma trận cấp $10^{6}$ có 7 phần tử khác không trên mỗi hàng. Dạng CSR của nó chiếm bao nhiêu byte, với 8 byte cho mỗi số và mỗi chỉ số?
3. Bạn sẽ dùng định dạng nào trong ba định dạng để tìm mọi phần tử của cột 5? Định dạng nào để thêm một phần tử mới?
:::

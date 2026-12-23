---
title: Ma trận thưa và phần tử lấp đầy
source: content/C1-numerical-analysis/07-direct-methods/06-dls-sparse.md
source_hash: "9eb43050"
translator: agent
reviewed_by: ""
---

Phương trình nhiệt trên một hình vuông, được rời rạc hóa trên một lưới $1{,}000 \times 1{,}000$ điểm, cho một hệ tuyến tính với $n = 10^{6}$ ẩn. Mỗi phương trình liên kết một điểm với bốn điểm lân cận của nó, nên ma trận có khoảng $5 \cdot 10^{6}$ phần tử khác không trên tổng số $10^{12}$. Lưu dưới dạng một mảng dày đặc, nó sẽ chiếm 8 terabyte, và LU dày đặc sẽ tốn khoảng $7 \cdot 10^{17}$ flop. Lưu theo các phần tử khác không, nó chiếm ít hơn 100 megabyte. Câu hỏi của mục này là bao nhiêu phần của lợi thế này còn lại sau phép khử.

## Lưu trữ một ma trận thưa

Một **ma trận thưa** là một ma trận có nhiều phần tử bằng không đến mức đáng để chỉ lưu và dùng các phần tử khác không. Không có ngưỡng cố định nào; trong thực tế số phần tử khác không là $O(n)$, vài phần tử mỗi hàng. Định dạng phổ biến nhất là hàng thưa nén (CSR). Nó dùng ba mảng. `Val` chứa các giá trị khác không theo từng hàng, và `Col` chứa cột của mỗi giá trị. `RowPtr[i]` là vị trí trong `Val` nơi hàng $i$ bắt đầu, và `RowPtr[n]` là số phần tử khác không. Kiểu Go `CSR` lưu một ma trận ở dạng này, và phép nhân với một vectơ đi qua mỗi phần tử khác không đúng một lần:

```go file=examples/C1/linsys/linsys.go region=csr
y := make([]float64, m.N)
for i := 0; i < m.N; i++ {
    s := 0.0
    for k := m.RowPtr[i]; k < m.RowPtr[i+1]; k++ {
        s += m.Val[k] * x[m.Col[k]]
    }
    y[i] = s
}
return y
```

Ví dụ: ma trận $\begin{pmatrix} 4 & 0 & -1 \\ 0 & 3 & 0 \\ -1 & 2 & 5 \end{pmatrix}$ có `Val` $= (4, -1, 3, -1, 2, 5)$, `Col` $= (0, 2, 1, 0, 1, 2)$ và `RowPtr` $= (0, 2, 3, 6)$, đếm từ 0 như Go. Phép nhân tốn $2 \cdot 6$ flop thay vì $2 \cdot 9$.

Phép nhân $Ax$ tốn $2 \operatorname{nnz}(A)$ flop, trong đó $\operatorname{nnz}(A)$ là số phần tử khác không. Đây là tất cả những gì các phương pháp lặp của Chương 8 cần từ $A$. Các phương pháp trực tiếp cần nhiều hơn, vì phép khử tạo ra các phần tử khác không mới.

## Phần tử lấp đầy

::: definition def:dls-fill-in (Phần tử lấp đầy)
Cho $A = LU$ được tính bằng phép khử. Một phần tử $(i, j)$ với $a_{ij} = 0$ và $l_{ij} \ne 0$ hoặc $u_{ij} \ne 0$ là một **phần tử lấp đầy**. Phần lấp đầy của phép phân tích là tập các phần tử này.
:::

::: lean def:dls-fill-in
:::

Phần lấp đầy phụ thuộc mạnh vào thứ tự của các ẩn. @fig:dls-arrow cho thấy trường hợp cực đoan.

::: figure fig:dls-arrow {fig=c1-dls-arrow width=0.8}
Ma trận mũi tên cấp 8, với các phần tử khác không trên đường chéo và ở một hàng và một cột đầy đủ, theo hai thứ tự. Trong (a), hàng và cột dày đặc đứng đầu: bước đầu tiên của phép khử làm mọi phần tử của khối còn lại khác không, và $L + U$ có 42 phần tử lấp đầy (màu nhấn), tức là toàn bộ các số không của ma trận. Trong (b), cùng các ẩn đó được đánh số theo thứ tự ngược lại: hàng và cột dày đặc đứng cuối, và hoàn toàn không có phần tử lấp đầy nào.
:::

Ví dụ: trong @fig:dls-arrow (a), bước 1 trừ các bội của hàng đầu tiên đầy đủ khỏi mọi hàng khác, nên mọi số không bị mất ngay lập tức. Trong (b), mỗi bước trong bảy bước đầu có đúng một phần tử khác không bên dưới phần tử trụ, ở hàng cuối. Bước đó trừ một bội của một hàng có hai phần tử khác không, và chỉ thay đổi phần tử cuối của hàng cuối.

Phản ví dụ: một ma trận băng không chọn trụ chỉ có phần tử lấp đầy bên trong băng của nó (@prop:dls-band-lu), và một ma trận ba đường chéo hoàn toàn không có phần tử lấp đầy.

## Đồ thị của phép khử

Với một ma trận có mẫu phần tử khác không đối xứng, chẳng hạn một ma trận xác định dương, phần lấp đầy được thấy rõ nhất trên một đồ thị. Đồ thị $G(A)$ có các đỉnh $1, \dots, n$ và một cạnh $\{i, j\}$ mỗi khi $i \ne j$ và $a_{ij} \ne 0$.

::: proposition prop:dls-graph-elimination (Phép khử trên đồ thị) {lean="none: phát biểu dùng giả thiết không có số nào triệt tiêu chính xác, mà đây không phải là một tính chất của riêng ma trận"}
Cho $A$ có mẫu đối xứng, và khử ẩn $k$ trước. Trừ khi các số triệt tiêu chính xác, đồ thị của khối còn lại thu được từ $G(A)$ bằng cách xóa đỉnh $k$ và nối mọi cặp đỉnh kề của $k$ bằng một cạnh. Các cạnh mới là phần lấp đầy của bước đó.
:::

::: proof
Các phần tử mới là $a'_{ij} = a_{ij} - a_{ik} a_{kj} / a_{kk}$ với $i, j \ne k$. Nếu $a_{ij} \ne 0$, phần tử đó vẫn khác không trừ khi hai số hạng triệt tiêu chính xác. Nếu $a_{ij} = 0$, nó trở thành khác không đúng khi $a_{ik} \ne 0$ và $a_{kj} \ne 0$, tức là khi $i$ và $j$ đều là đỉnh kề của $k$.
:::

@fig:dls-graph-elimination cho thấy một bước. Mỗi bước biến các đỉnh kề của đỉnh bị khử thành một clique, một tập các đỉnh được nối với nhau từng đôi một. Vậy một đỉnh có ít đỉnh kề tạo ra ít phần tử lấp đầy. Thứ tự [bậc nhỏ nhất]{.idx} ở mỗi bước khử một đỉnh có ít đỉnh kề nhất trong đồ thị hiện tại. Đây là một quy tắc tham lam, nói chung nó không cho phần lấp đầy ít nhất, và việc tìm thứ tự có phần lấp đầy ít nhất là một bài toán tổ hợp khó. Nhưng nó hoạt động tốt trong thực tế, và các phiên bản cải tiến của nó là mặc định trong các bộ giải trực tiếp cho ma trận thưa [@golubvanloan2013, Section 11.1].

::: figure fig:dls-graph-elimination {fig=c1-dls-graph-elimination width=0.8}
(a) Đồ thị của một ma trận đối xứng cấp 6, một lục giác với cạnh thêm $\{1, 4\}$. (b) Sau khi khử đỉnh 1 (rỗng), các đỉnh kề 2, 4 và 6 của nó được nối với nhau. Ba cạnh màu nhấn $\{2, 4\}$, $\{2, 6\}$ và $\{4, 6\}$ là phần lấp đầy của bước đó.
:::

Ví dụ: trong @fig:dls-arrow (a), đỉnh đầu tiên có 7 đỉnh kề, các đỉnh khác có 1. Thứ tự bậc nhỏ nhất khử các đỉnh khác trước, đó chính là thứ tự (b).

@fig:dls-laplacian-fill so sánh thứ tự tự nhiên của một lưới với thứ tự bậc nhỏ nhất. Trong thứ tự tự nhiên, đánh số theo từng hàng, ma trận là một ma trận băng với $p = q = m$ cho một lưới $m \times m$, và băng bị lấp đầy hoàn toàn: nhân tử có khoảng $n m = n^{3/2}$ phần tử. Thứ tự bậc nhỏ nhất cho ít hơn khoảng 40 phần trăm số phần tử ngay với $m = 12$, và lợi ích tăng theo $m$.

::: figure fig:dls-laplacian-fill {fig=c1-dls-laplacian-fill width=0.9}
Mẫu phần tử khác không của nhân tử Cholesky $L$ của toán tử Laplace năm điểm trên một lưới $12 \times 12$, $n = 144$, có 408 phần tử khác không trong tam giác dưới. Các chấm đen là các phần tử của $A$, các chấm màu nhấn là phần tử lấp đầy. (a) Trong thứ tự tự nhiên, băng có độ rộng 12 bị lấp đầy hoàn toàn: 1,739 phần tử. (b) Trong thứ tự bậc nhỏ nhất: 1,026 phần tử, phần lớn ở các hàng cuối.
:::

::: pitfall pit:dls-sparse-inverse
Ma trận nghịch đảo của một ma trận thưa nói chung là dày đặc: với toán tử Laplace năm điểm, có đồ thị liên thông, mọi phần tử của $A^{-1}$ đều khác không. Tính $A^{-1}$ của một ma trận thưa phá hủy toàn bộ phần tiết kiệm. Hãy giữ các nhân tử thưa và giải.
:::

::: check chk:dls-sparse
1. Viết các mảng CSR của ma trận đơn vị $3 \times 3$.
2. Khử đỉnh 2 trước trong đồ thị của @fig:dls-graph-elimination (a). Những cạnh lấp đầy nào xuất hiện?
3. Vì sao thứ tự bậc nhỏ nhất khử các lá của một cây trước, và nó tạo ra bao nhiêu phần tử lấp đầy trên một cây?
:::

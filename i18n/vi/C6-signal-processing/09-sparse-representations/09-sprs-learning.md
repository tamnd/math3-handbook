---
title: "Học một từ điển từ dữ liệu"
source: content/C6-signal-processing/09-sparse-representations/09-sprs-learning.md
source_hash: "eece2ca9"
translator: agent
reviewed_by: ""
---

Nếu có nhiều tín hiệu cùng loại, chẳng hạn các mảnh nhỏ của các bức ảnh, ta có thể tìm một từ điển phù hợp với chúng.

Cho $y_1, \dots, y_n \in \mathbb{R}^m$ là dữ liệu, và $Y$ là ma trận $m \times n$ có các cột này. Ta tìm một ma trận $D$ cỡ $m \times N$ có các cột đơn vị và một ma trận $X$ cỡ $N \times n$ có các cột $k$-thưa sao cho $DX$ gần $Y$. Đây là việc **học từ điển**:
$$ \text{cực tiểu hóa } \lVert Y - DX \rVert_F \quad \text{với ràng buộc} \quad \lVert d_j \rVert = 1 , \ \lVert x_i \rVert_0 \le k . $$ {#eq:sprs-learning}
Ở đây $\lVert \cdot \rVert_F$ là chuẩn Frobenius, tức căn bậc hai của tổng bình phương của mọi phần tử. Cột $x_i$ của $X$ là *mã* của $y_i$. Ở đây các cột của $D$ không nhất thiết sinh ra $\mathbb{R}^m$. Vì vậy phép theo đuổi cũng dừng khi phần dư trực giao với mọi cột.

Với $D$ cố định, mỗi mã là một xấp xỉ thưa của một vectơ $y_i$. Với $X$ cố định, $D$ tốt nhất là nghiệm của một bài toán bình phương tối thiểu. Phương pháp học luân phiên giữa hai việc này.

1. *Mã hóa thưa.* Chạy theo đuổi khớp trực giao với $k$ bước trên mỗi $y_i$. Chỉ lấy mã mới nếu sai số của nó nhỏ hơn sai số của mã cũ.
2. *Cập nhật từ điển.* Thay $D$ bằng một ma trận làm cho $\lVert Y - DX \rVert_F$ nhỏ nhất với các mã $X$. Nếu $XX^{\mathsf T}$ khả nghịch, ma trận đó là
$$ D = Y X^{\mathsf T} (X X^{\mathsf T})^{-1} . $$ {#eq:sprs-update}
3. *Chuẩn hóa.* Chia mỗi cột $d_j \ne 0$ cho chuẩn của nó, và nhân hàng $j$ của $X$ với cùng số đó. Nếu $d_j = 0$, đặt cột cũ vào chỗ của nó và đặt hàng $j$ của $X$ bằng $0$.

Công thức của bước 2 đến từ hệ phương trình chuẩn. Hàng $i$ của $Y - DX$ chỉ chứa hàng $i$ của $D$, nên bài toán tách thành $m$ bài toán bình phương tối thiểu với ma trận $X^{\mathsf T}$. Nếu $XX^{\mathsf T}$ không khả nghịch, một số cột của $D$ không được xác định, chẳng hạn một cột mà không mã nào dùng. Chương trình giữ giá trị cũ của các cột này và giải để tìm các cột còn lại.

::: proposition prop:sprs-dictionary-learning (Sai số không bao giờ tăng) {lean="none: the method of dictionary learning is an algorithm with sparse coding and a least squares update in each round, which the Lean files do not model"}
Cho $E_t = \lVert Y - DX \rVert_F$ sau vòng $t$ của phương pháp. Khi đó $E_1 \ge E_2 \ge \dots \ge 0$, nên dãy $E_t$ hội tụ.
:::

::: proof
Bình phương của sai số là $\sum_i \lVert y_i - D x_i \rVert^2$. Trong bước 1, mỗi số hạng giữ nguyên hoặc nhỏ đi, vì mã cũ được giữ trừ khi mã mới tốt hơn. Trong bước 2, $D$ cũ là một trong các ứng viên, nên giá trị nhỏ nhất không lớn hơn sai số trước đó. Trong bước 3, tích $DX = \sum_j d_j x^{(j)}$, với $x^{(j)}$ là hàng $j$ của $X$, không thay đổi. Các mã vẫn $k$-thưa trong mọi bước. Một dãy giảm gồm các số không âm thì hội tụ.
:::

Mệnh đề không hứa điều gì về giới hạn. Sai số có thể dừng ở một giá trị lớn hơn giá trị nhỏ nhất, và kết quả phụ thuộc vào điểm bắt đầu. Ngoài ra $D$ không bao giờ là duy nhất: một hoán vị các cột, hay một phép đổi dấu, cùng với thay đổi tương ứng trên các hàng của $X$, cho cùng một tích (@exr:sprs-symmetry).

::: algorithm alg:sprs-dictionary-learning (Học từ điển)
Các mã là các phần tử `x[i]`, và `errs` gom các sai số sau mỗi vòng. Hàm `leastSquares` giải hệ phương trình chuẩn cho bước 2.

```go file=examples/C6/sparse/learning.go region=learn
x = make([][]complex128, len(y))
for i := range x {
    x[i] = make([]complex128, len(d))
}
for range rounds {
    for i := range y { // sparse coding: a new code must be better than the old
        if z := Pursuit(d, y[i], k, 1e-9); Misfit(d, [][]complex128{z}, y[i:i+1]) < Misfit(d, x[i:i+1], y[i:i+1]) {
            x[i] = z
        }
    }
    for j, col := range leastSquares(x, y, d) { // the columns for fixed codes
        n := complex(Norm(col), 0) // unit columns, with the same product DX
        for i := range x {
            x[i][j] *= n
        }
        if real(n) > 1e-9 {
            for l := range col {
                d[j][l] = col[l] / n
            }
        }
    }
    errs = append(errs, Misfit(d, x, y))
}
return x, errs
```
:::

::: example ex:sprs-bars (Học các vạch)
Dữ liệu là $200$ bức ảnh gồm $4 \times 4$ điểm, nên $m = 16$. Mỗi bức ảnh là tổng của $2$ trong $8$ vạch, gồm $4$ hàng và $4$ cột, với dấu ngẫu nhiên và trọng số từ $1$ đến $2$. Phương pháp nhận được các bức ảnh, $N = 8$ và $k = 2$, nhưng không nhận được các vạch.

Nó bắt đầu với $8$ bức ảnh đầu tiên, được chuẩn hóa để có chuẩn $1$. Sau vòng đầu, sai số bằng $0.512$ chuẩn của $Y$. Sau $4$ vòng nó là $0.044$, và sau $9$ vòng nó nhỏ hơn $0.001$. $8$ cột học được chính là $8$ vạch, sai khác thứ tự và dấu.

Từ một điểm bắt đầu khác, các bức ảnh thứ $17$ đến thứ $24$, sai số dừng ở $0.271$. Sáu cột gần với các vạch, và hai cột kia là hỗn hợp của các vạch (@fig:sprs-learning).
:::

::: figure fig:sprs-learning {fig=c6-sprs-learning width=0.95}
Bên trái: $8$ cột học được, vẽ thành các bức ảnh gồm $4 \times 4$ điểm, từ điểm bắt đầu thứ nhất (trên) và từ điểm bắt đầu thứ hai (dưới). Bên phải: sai số $\lVert Y - DX \rVert_F$ chia cho $\lVert Y \rVert_F$ sau mỗi vòng, nét liền cho điểm bắt đầu thứ nhất và nét đứt cho điểm bắt đầu thứ hai.
:::

Trong thực tế người ta giữ kết quả tốt nhất của nhiều lần bắt đầu. Phương pháp với phép cập nhật @eq:sprs-update được gọi là phương pháp các hướng tối ưu [@engan1999]. Phương pháp K-SVD cập nhật từng cột một, cùng với hàng hệ số của nó, bằng một phân tích giá trị kỳ dị [@aharonelad2006]. Phép cập nhật này cũng không làm tăng sai số.

Ở đây sai số có thể đạt $0$ vì các vạch có độ kết hợp $\frac14$. Vì $2 < \frac12(1 + 4)$, bước mã hóa tìm ra các mã chính xác một khi $D$ chứa các vạch. Đây là @thm:sprs-pursuit, áp dụng trong bao tuyến tính của các vạch.

::: check chk:sprs-learning
1. Vì sao ta yêu cầu các cột đơn vị trong @eq:sprs-learning?
2. $D$ và $X$ tốt nhất là gì nếu $N = n$ và $k = 1$?
3. Bước nào của phương pháp có thể làm tăng sai số nếu ta luôn lấy mã mới?
:::

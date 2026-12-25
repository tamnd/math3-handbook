---
title: "Liên kết: chi phí của một phép xoay"
source: content/C4-optimization/05-linear-programming/08-lpsx-link-c3.md
source_hash: "e56e3f57"
translator: agent
reviewed_by: ""
---

Bảng đơn hình của @sec:lpsx-simplex tốt cho các bài toán nhỏ và cho các chứng minh. Các chương trình cho bài toán lớn không bao giờ lưu nó. Mục này đọc một phép xoay như vài lần giải hệ với ma trận cơ sở, làm bằng các phân tích LU của C1 và phép khử thưa của C3. Các chương sau không phụ thuộc vào mục này.

## Phương pháp đơn hình hiệu chỉnh {#sec:lpsx-link-revised link=C3,C1}

Một bước của @alg:lpsx-tableau chỉ dùng một phần nhỏ của bảng: hàng các chi phí rút gọn, cột $d$ của biến vào cơ sở, và cột cuối $x_B$. Mỗi phần là nghiệm của một hệ với ma trận cơ sở $A_B$:
$$ A_B x_B = b , \qquad A_B^{\mathsf T} y = c_B , \qquad \bar c_j = c_j - \langle y, A_j \rangle , \qquad A_B d = A_s . $$ {#eq:lpsx-revised}
Phương pháp đơn hình hiệu chỉnh giữ cơ sở $B$ và một phân tích của $A_B$, và tính các vectơ này khi cần đến. Nó không bao giờ lập $A_B^{-1} A$.

::: algorithm alg:lpsx-revised (Phương pháp đơn hình hiệu chỉnh) {lean="none: thủ tục làm việc với các nhân tử dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $A$, $b$, $c$, một cơ sở chấp nhận được $B$, một quy tắc xoay và một ngưỡng sai số $\tau > 0$.
1. phân tích $A_B = LU$ với chọn trụ một phần
2. giải $A_B x_B = b$ và $A_B^{\mathsf T} y = c_B$ bằng các nhân tử phân tích
3. tính $\bar c_j = c_j - \langle y, A_j \rangle$ cho các cột $j \notin B$
4. nếu $\bar c_j \ge -\tau$ với mọi $j$: dừng, $x$ tối ưu và $y$ tối ưu đối ngẫu
5. chọn $s$ với $\bar c_s < -\tau$ theo quy tắc xoay, và giải $A_B d = A_s$
6. nếu $d_i \le \tau$ với mọi $i$: dừng, $p^* = -\infty$
7. chọn $r$ bằng phép thử tỉ số trên các hàng có $d_i > \tau$, đặt $B(r) \leftarrow s$, và quay lại bước 1
:::

Chương trình lập $A_B$ và phân tích nó bằng [[lu-factorization|phân tích LU]] của gói `linsys` của C1, gói này chọn trụ theo hàng. Gói đó chỉ giải với $A_B$, nên chương trình cũng phân tích $A_B^{\mathsf T}$. Một chương trình thực tế dùng lại một phân tích duy nhất, vì $A_B^{\mathsf T} y = c_B$ là $U^{\mathsf T} L^{\mathsf T} y = c_B$ cùng với phép hoán vị các hàng. Bước đi từ phân tích đến việc chọn $s$:

```go file=examples/C4/simplex/simplex.go region=revised-step
AB := make([][]float64, m)  // the basis matrix
ABt := make([][]float64, m) // and its transpose
cB := make([]float64, m)
for i := range AB {
    AB[i], ABt[i] = make([]float64, m), make([]float64, m)
}
for k, j := range basis {
    for i := 0; i < m; i++ {
        AB[i][k], ABt[k][i] = A[i][j], A[i][j]
    }
    cB[k] = c[j]
}
lu, e1 := linsys.Factor(AB, true)
lut, e2 := linsys.Factor(ABt, true)
if e1 != nil || e2 != nil {
    return nil, nil, Limit, pivots, ErrBasis
}
xB, y := lu.Solve(b), lut.Solve(cB)
s, best := -1, -tol
for j := 0; j < n; j++ { // price the columns: c_j − ⟨y, A_j⟩
    d := c[j]
    for i := 0; i < m; i++ {
        d -= y[i] * A[i][j]
    }
    if d < best {
        s, best = j, d
        if rule == Bland {
            break
        }
    }
}
```

Phép kiểm `TestDualityAndRevised` giải 100 bài toán ngẫu nhiên hai lần, bằng bảng đơn hình trong số học chính xác và bằng phương pháp hiệu chỉnh trong số học dấu phẩy động với $\tau = 10^{-11}$. Các giá trị tối ưu khớp nhau tới sai số tương đối $10^{-9}$. Cùng phép kiểm đó kiểm tra định lý đối ngẫu trong số học chính xác: $\langle b, y \rangle = \langle c, x \rangle$, $A^{\mathsf T} y \le c$, và điều kiện bù.

Hãy so sánh các chi phí. Một phép xoay trên bảng cập nhật cả $(m + 1)(n + 1)$ phần tử. Một bước của @alg:lpsx-revised như đã viết phân tích lại $A_B$ từ đầu, với chi phí khoảng $\frac23 m^3$ phép toán, và việc định giá ở bước 3 tốn một tích vô hướng cho mỗi cột. Với $A$ đặc và $n$ gần $m$ thì cách này tệ hơn. Nhưng nó mở ra hai cách tiết kiệm mà bảng đơn hình không dùng được.

### Cập nhật các nhân tử phân tích

Các cơ sở $B$ và $B'$ của một phép xoay khác nhau ở một cột, và
$$ A_{B'} = A_B E , \qquad E = I + (d - e_r) e_r^{\mathsf T} , $$ {#eq:lpsx-eta}
vì $A_B E e_r = A_B d = A_s$ và các cột khác của $E$ là các vectơ đơn vị. Ma trận $E$ là ma trận đơn vị với cột $r$ thay bằng $d$, một ma trận eta. Nghịch đảo của nó cũng là một ma trận eta, $E^{-1} = I - (d - e_r) e_r^{\mathsf T} / d_r$, và có $d_r \ne 0$ ở mẫu số, chính là phần tử trục của bảng. Sau $k$ phép xoay,
$$ A_{B_k}^{-1} = E_k^{-1} \cdots E_2^{-1} E_1^{-1} A_{B_0}^{-1} , $$
nên một lần giải với $A_{B_k}$ là một lần giải với các nhân tử ban đầu rồi $k$ bước rẻ, mỗi bước $O(m)$ phép toán cho các phần tử khác không của một cột. Dạng tích của nghịch đảo này là của Dantzig và W. Orchard-Hays, và đó là phương pháp của các chương trình đầu tiên [@dantzig1963].

Các nhân tử eta có thể tăng lên khi $d_r$ nhỏ, và các lần giải mất độ chính xác. R. Bartels và G. Golub cập nhật chính các nhân tử $L$ và $U$ [@bartels1969]. Cột của biến ra khỏi cơ sở được bỏ khỏi $U$, cột mới $L^{-1} A_s$ được đặt ở cuối, và ma trận trở thành ma trận Hessenberg trên. Các phép khử những phần tử dưới đường chéo, với các phép đổi hàng ở nơi cần, khôi phục dạng tam giác. Đây là phép chọn trụ một phần của A1 áp dụng cho việc cập nhật, và nó giữ cho các lần giải ổn định. Các biến thể sau này giữ độ thưa tốt hơn. Mọi chương trình cũng phân tích lại $A_B$ từ đầu sau một số cố định lần cập nhật, chẳng hạn $50$ hay $100$, để xóa sai số và sự tăng trưởng của các nhân tử.

### Độ thưa

Các bài toán từ thực tế là thưa. Một cột của bài toán vận tải có $2$ phần tử khác không, bất kể số nhà máy và số thị trường, và một cột của một bài toán với hàng nghìn hàng thường có ít hơn $10$. Khi đó ma trận $A$ được lưu như một [[sparse-matrix|ma trận thưa]], chẳng hạn ở dạng nén của @def:spm-csr, và việc định giá ở bước 3 tốn một phép toán cho mỗi phần tử khác không của $A$.

Bảng đơn hình đánh mất điều này. Các cột $A_B^{-1} A_j$ của nó nói chung là đặc, ngay cả khi $A$ và $A_B$ thưa, vì nghịch đảo của một ma trận thưa thường là đặc. Một bảng với $10^4$ hàng và $10^5$ cột có $10^9$ phần tử, trong khi $A$ có thể chỉ có $5 \cdot 10^5$. Đó là lý do các chương trình không bao giờ lưu bảng đơn hình.

Các nhân tử $L$ và $U$ của $A_B$ có thể vẫn thưa, nếu thứ tự khử được chọn tốt. Phép khử tạo ra [[fill-in|phần tử lấp đầy]], và thứ tự quyết định có bao nhiêu. Với các ma trận không đối xứng của phương pháp đơn hình, lựa chọn kinh điển là quy tắc của H. Markowitz [@markowitz1957], được trình bày ở @sec:spm-min-degree. Ở mỗi bước nó lấy phần tử trụ làm cực tiểu $(r_i - 1)(c_j - 1)$, trong đó $r_i$ và $c_j$ là số phần tử khác không trong hàng và cột của nó. Điều đó chặn lượng lấp đầy của bước. Markowitz đưa ra quy tắc này cho đúng mục đích đó, cho các ma trận cơ sở của các bài toán quy hoạch tuyến tính. Một phần tử trụ chỉ được chấp nhận nếu nó không nhỏ hơn nhiều so với phần tử lớn nhất của cột nó, theo một hệ số như $0.1$. Đây là [[threshold-pivoting|chọn trụ ngưỡng]], một sự dung hòa giữa độ thưa và độ ổn định.

Một số bài toán không cần sắp thứ tự nào cả. Với bài toán vận tải, một cơ sở tương ứng với một cây khung của mạng các nhà máy và thị trường, và ma trận của nó có thể hoán vị về dạng tam giác. Khi đó phân tích LU không có phần tử lấp đầy, và mỗi lần giải là một lượt đi dọc theo cây. Đây là phương pháp bảng vận tải của các sách giáo khoa.

::: check chk:lpsx-link-c3
Với bảng đơn hình của bài toán khẩu phần ở @sec:lpsx-simplex, lấy $B = (x_1, s_1, s_2)$ và $s = x_2$. Viết ma trận eta $E$ của phép xoay, với $d = (3, 5, 2)$ và $r = 3$, và kiểm tra rằng $A_B E$ có các cột của $x_1$, $s_1$ và $x_2$.
:::

---
title: "Liên hệ: đại số tuyến tính của một bước điểm trong"
source: content/C4-optimization/09-interior-point/08-ipm-link-c3.md
source_hash: "f8701a0f"
translator: agent
reviewed_by: ""
---

Mỗi bước của các phương pháp trong @sec:ipm-path-following và @sec:ipm-primal-dual giải hệ @eq:ipm-newton-system cấp $2n + m$, và phép giải này chiếm gần như toàn bộ khối lượng công việc. C3 giải các hệ như vậy. Mục này cho thấy những ma trận nào xuất hiện và cấu trúc của chúng được dùng như thế nào. Các chương sau không phụ thuộc vào nó.

## Hệ Newton và nghiệm của nó {#sec:ipm-link-newton-system link=C3}

### Ba dạng của hệ Newton

Ma trận của @eq:ipm-newton-system không đối xứng, và phần lớn các phần tử của nó bằng không. Hai phép khử làm nó nhỏ lại. Hàng thứ ba cho $\Delta s = X^{-1}(r_c - S \Delta x)$, và với $D = X S^{-1}$ hàng thứ hai trở thành hệ tăng cường
$$ \begin{bmatrix} -D^{-1} & A^{\mathsf T} \\ A & 0 \end{bmatrix} \begin{bmatrix} \Delta x \\ \Delta y \end{bmatrix} = \begin{bmatrix} r_d - X^{-1} r_c \\ r_p \end{bmatrix} . $$
Ma trận của nó là đối của một hệ điểm yên ngựa @eq:pcd-saddle của C3, với khối xác định dương $D^{-1}$ và $B = -A$. Nó có $n$ trị riêng âm và $m$ trị riêng dương, nên nó cần một phân tích $LDL^{\mathsf T}$ với chọn trụ đối xứng (@def:luc-ldlt, @thm:luc-bunch-kaufman-growth) hoặc một phương pháp lặp cho ma trận không xác định. Hàng thứ nhất cho $\Delta x = D(A^{\mathsf T} \Delta y - r_d + X^{-1} r_c)$. Thay biểu thức này vào $A \Delta x = r_p$ để được hệ phương trình chuẩn
$$ A D A^{\mathsf T} \Delta y = r_p - A S^{-1} (r_c - X r_d) . $$ {#eq:ipm-normal-equations}
Ma trận $A D A^{\mathsf T}$ là phần bù Schur của hệ điểm yên ngựa, và nó xác định dương khi $A$ có hạng $m$ (@thm:luc-schur-spd). Chương trình của chương này phân tích nó bằng Cholesky (@def:cholesky-factorization) rồi tìm $\Delta s$ và $\Delta x$:

```go file=examples/C4/interior/primaldual.go region=normal-equations
u := make([]float64, n) // S⁻¹ (rc − X rd)
for j := range u {
    u[j] = (rc[j] - x[j]*rd[j]) / s[j]
}
r := mulVec(A, u)
for i := range r {
    r[i] = rp[i] - r[i]
}
dy = newton.CholSolve(L, r) // A D Aᵀ Δy = r
ds = mulTVec(A, dy)
dx = make([]float64, n)
for j := range ds {
    ds[j] = rd[j] - ds[j]               // Δs = rd − Aᵀ Δy
    dx[j] = (rc[j] - x[j]*ds[j]) / s[j] // Δx = S⁻¹ (rc − X Δs)
}
```

### Tính điều kiện

Gần một nghiệm của một quy hoạch tuyến tính, ta có $x_j \to 0$ hoặc $s_j \to 0$ với mỗi $j$, nên các phần tử $x_j / s_j$ của $D$ dần tới $0$ hoặc tới $\infty$. Ở bước cuối trên bài toán khẩu phần, chúng trải từ khoảng $10^{-12}$ đến $10^{12}$. Dù vậy, số điều kiện của $A D A^{\mathsf T}$ ở đó chỉ là $416$ (`TestDiet`). Nghiệm $(1, 2)$ là một đỉnh không suy biến, và đúng $m = 3$ phần tử của $D$ là lớn, đó là các phần tử ứng với các cột cơ sở. Vậy $A D A^{\mathsf T}$ gần với $A_B D_B A_B^{\mathsf T}$, với ma trận cơ sở khả nghịch $A_B$ của Chương 5, và chỉ tỉ số giữa các phần tử lớn đi vào số điều kiện của nó. Trên các bài toán suy biến, ma trận này quả thật trở nên có điều kiện xấu. Khi đó sai số của $\Delta y$ tính được nằm chủ yếu theo các hướng vô hại, và trong thực tế các phương pháp vẫn hội tụ [@wright1997].

### Tính thưa và chi phí

Mẫu các phần tử không của $A D A^{\mathsf T}$ giống như của $A A^{\mathsf T}$ với mọi $D$ dương. Vì thế thứ tự giảm lấp đầy và phân tích ký hiệu của C3 (@thm:spm-fill-path, @thm:spm-nested-dissection-grid) được tính một lần, và mỗi bước chỉ lặp lại phân tích số với cùng mẫu đó. Một cột đặc của $A$ làm cho $A A^{\mathsf T}$ đặc, và các chương trình xử lý riêng những cột như vậy.

Một phép xoay của phương pháp đơn hình cập nhật một phân tích của ma trận cơ sở, việc này rẻ hơn nhiều so với một phân tích mới. Một bước của phương pháp điểm trong cần một phân tích mới của $A D A^{\mathsf T}$. Phương pháp đơn hình làm nhiều phép xoay rẻ, thường là một bội nhỏ của $m$, còn phương pháp điểm trong làm ít bước đắt, từ $10$ đến $50$ bước trên phần lớn các bài toán. Phương pháp nào nhanh hơn phụ thuộc vào lượng lấp đầy của nhân tử Cholesky.

::: check chk:ipm-link-c3
Với bài toán của @fig:ipm-short-step tại $x = (\frac12, \frac12)$, $y = -1$, $s = (2, 3)$, lấy $\sigma = 1$. Tính $D$, số $A D A^{\mathsf T}$, và bước từ @eq:ipm-normal-equations. Tìm các tích mới $x_j s_j$.
:::

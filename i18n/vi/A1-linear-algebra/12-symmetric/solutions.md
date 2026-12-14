---
title: Lời giải
source: content/A1-linear-algebra/12-symmetric/solutions.md
source_hash: "566bfc8d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sym-real
1. Đa thức đặc trưng là $(1 - \lambda)^2 - 9$, với các nghiệm 4 và $-2$. Các vectơ riêng là $(1, 1)$ ứng với 4 và $(1, -1)$ ứng với $-2$, và $(1, 1) \cdot (1, -1) = 0$.
2. $\bar{\mathbf{x}}^{\mathsf T}\mathbf{x} = |1 + i|^2 + |2i|^2 = 2 + 4 = 6$.
3. Hai trị riêng khác nhau, nên theo phần 2 của @thm:symmetric-real-eigenvalues, các vectơ riêng trực giao: $2 + 2a - 2 = 0$, nên $a = 0$.
:::

::: answer chk:sym-spectral
1. $Q = \frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ và $\Lambda = \begin{bmatrix} 4 & 0 \\ 0 & -2 \end{bmatrix}$.
2. $2\mathbf{e}_1\mathbf{e}_1^{\mathsf T} + 5\mathbf{e}_2\mathbf{e}_2^{\mathsf T}$, với $P_1 = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ và $P_2 = \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$, các phép chiếu lên hai trục tọa độ.
3. $2\mathbf{q}_1\mathbf{q}_1^{\mathsf T} - \mathbf{q}_2\mathbf{q}_2^{\mathsf T} = \frac{2}{25}\begin{bmatrix} 9 & 12 \\ 12 & 16 \end{bmatrix} - \frac{1}{25}\begin{bmatrix} 16 & -12 \\ -12 & 9 \end{bmatrix} = \frac{1}{25}\begin{bmatrix} 2 & 36 \\ 36 & 23 \end{bmatrix}$.
:::

::: answer chk:sym-principal
1. $A = \begin{bmatrix} 3 & -1 \\ -1 & 3 \end{bmatrix}$, với trị riêng 4 theo phương $(1, -1)/\sqrt2$ và trị riêng 2 theo phương $(1, 1)/\sqrt2$. Đường cong là $4u^2 + 2v^2 = 1$, một elip có các bán trục $\tfrac12$ theo phương $(1, -1)/\sqrt2$ và $1/\sqrt2$ theo phương $(1, 1)/\sqrt2$.
2. Ma trận thứ nhất là $\begin{bmatrix} 1 & 3 \\ 3 & 2 \end{bmatrix}$ với định thức $-7 < 0$, nên các trị riêng trái dấu và đường cong là một hypebol. Ma trận thứ hai là $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ với định thức 3 và vết 4, nên cả hai trị riêng đều dương và đường cong là một elip.
3. $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 2 & -1 \\ 2 & -1 & -1 \end{bmatrix}$. Mỗi số hạng chéo $c\,x_ix_j$ đặt $c/2$ vào hai phần tử $(i, j)$ và $(j, i)$.
:::

::: answer chk:sym-tests
1. Phần tử đầu tiên 4 dương, và định thức $36 - b^2$ dương khi và chỉ khi $|b| < 6$.
2. Phép khử cho các hàng $(1, 2, 0)$, $(0, 1, 3)$ và $(0, 0, 1)$, nên các phần tử trụ là $1, 1, 1$ và ma trận xác định dương. Năng lượng là $(x_1 + 2x_2)^2 + (x_2 + 3x_3)^2 + x_3^2$.
3. Định thức bằng 0 và vết bằng 5, nên các trị riêng là 5 và 0. Ma trận nửa xác định dương, và $(2, -1)$ có năng lượng bằng 0.
:::

::: answer chk:sym-cholesky
1. $l_{11} = 3$, $l_{21} = 1$ và $l_{22} = \sqrt{5 - 1} = 2$, nên $L = \begin{bmatrix} 3 & 0 \\ 1 & 2 \end{bmatrix}$.
2. $l_{11} = 1$ và $l_{21} = 2$. Với $j = 2$, số $d = 3 - 4 = -1$ âm, nên thuật toán dừng ở bước 3. Ma trận không xác định dương; định thức của nó bằng $-1$, nên nó không xác định dấu.
3. Bốn phép nhân: các bình phương $l_{21}^2$, $l_{31}^2$ và $l_{32}^2$ ở bước 2, và tích $l_{31}l_{21}$ ở bước 5. Ngoài ra còn ba phép chia và ba phép khai căn.
:::

::: answer chk:sym-rayleigh
1. $R(1, 0) = 2$, $R(1, 1) = 6/2 = 3$ và $R(1, -1) = 2/2 = 1$. Các giá trị 3 và 1 là các trị riêng, đạt tại các vectơ riêng $(1, 1)$ và $(1, -1)$.
2. $R(1, 1, 1) = 12/3 = 4$, nên $\lambda_1 \ge 4$. Cận này chặt: $(1, 1, 1)$ là một vectơ riêng và $\lambda_1 = 4$.
3. Với ma trận cỡ $2 \times 2$, một phép quay cho một ma trận đường chéo có cùng các trị riêng. Vết bằng 3 và định thức bằng $-4$, nên các trị riêng là 4 và $-1$, và kết quả là $\begin{bmatrix} 4 & 0 \\ 0 & -1 \end{bmatrix}$. Góc quay không quá $45^\circ$, nên trị riêng lớn hơn nằm ở vị trí của phần tử lớn hơn trên đường chéo.
:::

## Bài tập

::: solution exr:sym-diagonalize-two
1. Các trị riêng là 3 và $-1$, với các vectơ riêng đơn vị $(1, 1)/\sqrt2$ và $(1, -1)/\sqrt2$. Vậy $Q = \frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ và $\Lambda = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}$.
2. Định thức bằng 0 và vết bằng 5, nên các trị riêng là 5 và 0, với các vectơ riêng đơn vị $(2, -1)/\sqrt5$ và $(1, 2)/\sqrt5$. Vậy $Q = \frac{1}{\sqrt5}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}$ và $\Lambda = \begin{bmatrix} 5 & 0 \\ 0 & 0 \end{bmatrix}$. Ma trận bằng $5\mathbf{q}_1\mathbf{q}_1^{\mathsf T}$, có hạng 1.
:::

::: solution exr:sym-diagonalize-three
Vectơ $\mathbf{e}_2$ là một vectơ riêng ứng với 1. Trên mặt phẳng của $x_1$ và $x_3$, ma trận tác động như $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, với các trị riêng 2 và 0. Vậy các trị riêng là 2, 1, 0, với các vectơ riêng trực chuẩn $(1, 0, 1)/\sqrt2$, $(0, 1, 0)$ và $(1, 0, -1)/\sqrt2$. Tổng phổ là
$$ A = 2 \cdot \tfrac12\begin{bmatrix} 1 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 1 \end{bmatrix} + 1 \cdot \begin{bmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix} + 0 \cdot \tfrac12\begin{bmatrix} 1 & 0 & -1 \\ 0 & 0 & 0 \\ -1 & 0 & 1 \end{bmatrix} . $$
:::

::: solution exr:sym-classify-forms
1. $\begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ có các phần tử trụ 2 và $\tfrac12$: xác định dương. Năng lượng là $2(x + y/2)^2 + y^2/2$.
2. $\begin{bmatrix} 1 & -3 \\ -3 & 1 \end{bmatrix}$ có các trị riêng 4 và $-2$: không xác định dấu.
3. Dạng này là $(2x + y)^2$, và ma trận $\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ có các trị riêng 5 và 0: nửa xác định dương.
4. Dạng này là $-(x - y)^2 - 2y^2$, âm trừ tại $(0, 0)$: xác định âm.
:::

::: solution exr:sym-real-condition
1. Đa thức đặc trưng là $(1 - \lambda)^2 - ab$, với các nghiệm $1 \pm \sqrt{ab}$. Chúng là số thực khi và chỉ khi $ab \ge 0$.
2. Khi và chỉ khi $a = b$. Nếu $ab > 0$, các vectơ riêng là $(a, \sqrt{ab})$ và $(a, -\sqrt{ab})$, với tích vô hướng $a^2 - ab = a(a - b)$, bằng 0 chỉ khi $a = b$. Nếu $a = b = 0$ thì $A = I$ và mọi cặp vectơ trực giao đều thỏa mãn. Nếu một trong hai số $a$, $b$ bằng 0 còn số kia khác 0 thì 1 là trị riêng kép và $A - I$ có hạng 1, nên chỉ có một đường thẳng các vectơ riêng. Nếu $ab < 0$ thì không có vectơ riêng thực.
:::

::: solution exr:sym-five-tests
Các định thức con chính góc là $1$, $2 - 1 = 1$ và $\det A = 1$, tất cả đều dương (tiêu chuẩn 4). Phép khử cho các hàng $(1, 1, 1)$, $(0, 1, 1)$, $(0, 0, 1)$, nên các phần tử trụ là $1, 1, 1$ (tiêu chuẩn 5). Phần tử $(i, j)$ của $A$ là $\min(i, j)$, và ma trận tam giác trên gồm các số 1 $R = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$ thỏa mãn $R^{\mathsf T}R = A$. Vậy
$$ \mathbf{x}^{\mathsf T}A\mathbf{x} = |R\mathbf{x}|^2 = (x_1 + x_2 + x_3)^2 + (x_2 + x_3)^2 + x_3^2 . $$
Tích các trị riêng là $\det A = 1$ và tổng của chúng là vết, bằng 6.
:::

::: solution exr:sym-conic
1. $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$ có trị riêng 4 theo phương $(1, 1)/\sqrt2$ và trị riêng 2 theo phương $(-1, 1)/\sqrt2$. Đường cong là $4u^2 + 2v^2 = 8$, hay $u^2/2 + v^2/4 = 1$: một elip có các bán trục $\sqrt2$ theo phương $(1, 1)/\sqrt2$ và 2 theo phương $(-1, 1)/\sqrt2$.
2. $A = \begin{bmatrix} 2 & -2 \\ -2 & -1 \end{bmatrix}$ có trị riêng 3 theo phương $(2, -1)/\sqrt5$ và trị riêng $-2$ theo phương $(1, 2)/\sqrt5$. Đường cong là $3u^2 - 2v^2 = 6$, hay $u^2/2 - v^2/3 = 1$: một hypebol cắt trục $u$ tại $u = \pm\sqrt2$. Các tiệm cận là các đường thẳng mà trên đó dạng bằng 0, $v = \pm\sqrt{3/2}\,u$; trong hệ tọa độ cũ, $2x^2 - 4xy - y^2 = 0$ cho $y = (-2 \pm \sqrt6)x$.
:::

::: solution exr:sym-cholesky-hand
1. Cột 1: $l_{11} = 1$, $l_{21} = 2$, $l_{31} = 3$. Cột 2: $l_{22} = \sqrt{8 - 4} = 2$ và $l_{32} = (10 - 3 \cdot 2)/2 = 2$. Cột 3: $l_{33} = \sqrt{22 - 9 - 4} = 3$. Vậy $L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 2 & 0 \\ 3 & 2 & 3 \end{bmatrix}$.
2. $L\mathbf{y} = (4, 12, 25)$ cho $\mathbf{y} = (4, 2, 3)$, và $L^{\mathsf T}\mathbf{x} = \mathbf{y}$ cho $\mathbf{x} = (1, 0, 1)$. Kiểm tra: $A(1, 0, 1) = (4, 12, 25)$.
3. $l_{11} = 1$, $l_{21} = 1$, $l_{31} = 1$, rồi $d = 1 - 1 = 0$ với $j = 2$. Thuật toán dừng ở bước 3: định thức con chính góc cỡ $2 \times 2$ bằng 0, nên ma trận không xác định dương. Vectơ $(1, -2, 1)$ có $A\mathbf{x} = (0, 1, 0)$ và năng lượng $\mathbf{x} \cdot A\mathbf{x} = -2$, nên ma trận không xác định dấu.
:::

::: solution exr:sym-spectral-powers
1. $\mathbf{q}_1 = (2, 1)/\sqrt5$ và $\mathbf{q}_2 = (-1, 2)/\sqrt5$, nên
$$ A = \frac65\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \frac15\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix} . $$
2. $P_1^2 = P_1$, $P_2^2 = P_2$ và $P_1P_2 = P_2P_1 = 0$, nên $A^m = 6^mP_1 + P_2$. Với $m = -1$, $A^{-1} = \tfrac16P_1 + P_2 = \frac16\begin{bmatrix} 2 & -2 \\ -2 & 5 \end{bmatrix}$, khớp với công thức nghịch đảo của ma trận cỡ $2 \times 2$.
3. $B = \sqrt6\,P_1 + P_2 = \frac15\begin{bmatrix} 4\sqrt6 + 1 & 2\sqrt6 - 2 \\ 2\sqrt6 - 2 & \sqrt6 + 4 \end{bmatrix}$.
:::

::: solution exr:sym-skew
1. Số $\mathbf{x}^{\mathsf T}A\mathbf{x}$ bằng chuyển vị của nó $\mathbf{x}^{\mathsf T}A^{\mathsf T}\mathbf{x} = -\mathbf{x}^{\mathsf T}A\mathbf{x}$, nên nó bằng 0.
2. Cho $A\mathbf{x} = \lambda\mathbf{x}$ với $\mathbf{x} \neq \mathbf{0}$ phức, và đặt $z = \bar{\mathbf{x}}^{\mathsf T}A\mathbf{x} = \lambda\,\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$. Vì $A$ thực nên $\bar z = \mathbf{x}^{\mathsf T}A\bar{\mathbf{x}}$, và số này bằng chuyển vị của nó $\bar{\mathbf{x}}^{\mathsf T}A^{\mathsf T}\mathbf{x} = -z$. Vậy $z$ có phần thực bằng 0. Theo @eq:sym-complex-length, số $\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$ là số thực dương, nên $\lambda = z/\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$ cũng có phần thực bằng 0.
3. Đa thức đặc trưng là $\lambda^2 + 1$, với các nghiệm $i$ và $-i$.
:::

::: solution exr:sym-rayleigh-bounds
Tại $(1, -1, 1)$: $K\mathbf{x} = (3, -4, 3)$, nên $R = 10/3 \approx 3.333$, một cận dưới của $\lambda_1$. Tại $(1, 1.4, 1)$: $K\mathbf{x} = (0.6, 0.8, 0.6)$, nên $R = 2.32/3.96 \approx 0.58586$, một cận trên của $\lambda_3$. Các trị riêng là $2 + \sqrt2 \approx 3.414$, $2$ và $2 - \sqrt2 \approx 0.58579$. Vectơ thứ hai gần vectơ riêng $(1, \sqrt2, 1)$, lệch một góc khoảng $0.007$, và sai số của $R$ có cỡ bình phương của góc đó, như @sec:rayleigh giải thích.
:::

::: solution exr:sym-hessian
1. $H = \begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}$ có định thức $-5$, nên nó không xác định dấu và $(0, 0)$ là một điểm yên ngựa. Trên đường thẳng $y = -x$, hàm số bằng $-x^2$, và trên $y = x$, nó bằng $5x^2$.
2. $H = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$; số hạng $x^4$ không đóng góp gì vào các đạo hàm cấp hai tại 0. $H$ xác định dương, nên $(0, 0)$ là một cực tiểu địa phương.
3. $H = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ có các trị riêng $-1$ và $-3$. Nó xác định âm, nên $(0, 0)$ là một cực đại địa phương.
:::

::: solution exr:sym-jacobi-rotation
1. $\tau = (3 - 4)/2 = -\tfrac12$ và $t = -1/(\tfrac12 + \sqrt{5}/2) = -(\sqrt5 - 1)/2 \approx -0.618$. Khi đó $c \approx 0.851$ và $s \approx -0.526$.
2. $J^{\mathsf T}AJ \approx \begin{bmatrix} 4.618 & 0 & 0.526 \\ 0 & 2.382 & 0.851 \\ 0.526 & 0.851 & 2 \end{bmatrix}$. Trước phép quay, $\operatorname{off}(A)^2 = 2(1^2 + 1^2) = 4$. Sau phép quay, nó bằng $2(0.526^2 + 0.851^2) = 2(s^2 + c^2) = 2$, giảm đi $2a_{12}^2 = 2$.
3. Nó bằng $-s \cdot a_{23} \approx 0.526$. Phép quay trộn hàng 1 với hàng 2, và hàng 2 có phần tử khác không $a_{23} = 1$ ở cột 3. Đó là lý do phương pháp cần nhiều vòng quét.
:::

::: solution exr:sym-cholesky-tridiagonal
1. Theo @eq:pivot-minors, các phần tử trụ là $d_k = \det K_k / \det K_{k-1} = (k + 1)/k$, nên $l_{kk} = \sqrt{d_k} = \sqrt{(k + 1)/k}$. Quy nạp theo các cột, hàng $k + 1$ của $L$ có các số 0 trước cột $k$: các phần tử $a_{k+1,j}$ với $j < k$ bằng 0, và các tổng ở bước 5 của @alg:cholesky chỉ gồm các số hạng bằng không. Vậy $l_{k+1,k} = a_{k+1,k}/l_{kk} = -\sqrt{k/(k + 1)}$, và mọi phần tử khác nằm dưới đường chéo đều bằng 0.
2. Phép kiểm thử lập $K_{100}$ và so sánh từng phần tử của $L$ với công thức.

```go file=examples/A1/chol/chol_test.go region=k100
n := 100
a := make(Matrix, n)
for i := range a {
    a[i] = make([]float64, n)
    a[i][i] = 2
    if i > 0 {
        a[i][i-1], a[i-1][i] = -1, -1
    }
}
l, err := Cholesky(a)
if err != nil {
    t.Fatal(err)
}
for i := range l {
    k := float64(i + 1) // rows and columns count from 1 in the text
    for j := range l[i] {
        want := 0.0
        switch {
        case j == i:
            want = math.Sqrt((k + 1) / k)
        case j == i-1:
            want = -math.Sqrt((k - 1) / k)
        }
        if !near(l[i][j], want, 1e-14) {
            t.Fatalf("L[%d][%d] = %v, want %v", i, j, l[i][j], want)
        }
    }
}
```

Ở hàng $i$ của chương trình, đánh số từ 0, văn bản có $k = i + 1$, và phần tử bên trái đường chéo là $l_{k,k-1} = -\sqrt{(k - 1)/k}$. Phép kiểm thử thành công: việc làm tròn chỉ làm các phần tử này thay đổi nhiều nhất vài đơn vị ở chữ số cuối.
:::

::: solution exr:sym-ata
1. $\mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = (A\mathbf{x}) \cdot (A\mathbf{x}) = |A\mathbf{x}|^2 \ge 0$, và $A^{\mathsf T}A$ đối xứng.
2. Năng lượng $|A\mathbf{x}|^2$ bằng 0 khi và chỉ khi $A\mathbf{x} = \mathbf{0}$. Vậy nó dương với mọi $\mathbf{x} \neq \mathbf{0}$ khi và chỉ khi không gian null của $A$ là $\{\mathbf{0}\}$, tức là khi các cột của $A$ độc lập tuyến tính.
3. Theo phần 2 với $A^{\mathsf T}$ thay cho $A$, $AA^{\mathsf T}$ xác định dương khi và chỉ khi các hàng của $A$ độc lập tuyến tính. Cả hai cùng xác định dương chỉ khi hạng đồng thời bằng $n$ và bằng $m$, tức là chỉ khi $m = n$.
:::

::: solution exr:sym-sum-pd
1. $\mathbf{x}^{\mathsf T}(A + B)\mathbf{x} = \mathbf{x}^{\mathsf T}A\mathbf{x} + \mathbf{x}^{\mathsf T}B\mathbf{x} > 0$ với $\mathbf{x} \neq \mathbf{0}$.
2. $A^{-1}$ đối xứng. Nếu $A = Q\Lambda Q^{\mathsf T}$ thì $A^{-1} = Q\Lambda^{-1}Q^{\mathsf T}$, với các trị riêng dương $1/\lambda_k$.
3. $C^{\mathsf T}AC$ đối xứng, và $\mathbf{x}^{\mathsf T}C^{\mathsf T}AC\mathbf{x} = (C\mathbf{x})^{\mathsf T}A(C\mathbf{x})$. Số này dương mỗi khi $C\mathbf{x} \neq \mathbf{0}$, nên nó dương với mọi $\mathbf{x} \neq \mathbf{0}$ khi và chỉ khi các cột của $C$ độc lập tuyến tính.
4. Không: $AB = \begin{bmatrix} 2 & 1 \\ 4 & 4 \end{bmatrix}$ không đối xứng, nên nó không xác định dương. Tuy vậy, các trị riêng $3 \pm \sqrt5$ của nó đều dương. Điều này luôn xảy ra: gọi $S$ là ma trận xác định dương với $S^2 = A$ của @exr:sym-square-root. Khi đó $S^{-1}(AB)S = SBS$, ma trận này xác định dương theo phần 3, nên $AB$ có các trị riêng dương của $SBS$.
:::

::: solution exr:sym-square-root
Sự tồn tại: nếu $A = Q\Lambda Q^{\mathsf T}$ thì $B = Q\sqrt\Lambda Q^{\mathsf T}$ nửa xác định dương và $B^2 = A$.

Tính duy nhất: cho $C$ nửa xác định dương với $C^2 = A$, và viết $C = \sum_k \mu_k\mathbf{p}_k\mathbf{p}_k^{\mathsf T}$ với $\mu_k \ge 0$. Khi đó $A\mathbf{p}_k = C^2\mathbf{p}_k = \mu_k^2\mathbf{p}_k$. Vậy mỗi $\mathbf{p}_k$ nằm trong không gian riêng của $A$ ứng với $\lambda = \mu_k^2$, và $C\mathbf{p}_k = \sqrt\lambda\,\mathbf{p}_k$, vì $\mu_k \ge 0$. Các vectơ $\mathbf{p}_k$ nằm trong một không gian riêng của $A$ sinh ra không gian riêng đó, vì chúng trực chuẩn và các không gian riêng của $A$ cộng lại thành $\mathbb{R}^n$. Vậy trên mỗi không gian riêng của $A$ ứng với $\lambda$, ma trận $C$ nhân với $\sqrt\lambda$. Điều tương tự đúng với $B$, nên $B$ và $C$ trùng nhau trên một cơ sở của $\mathbb{R}^n$, và $B = C$.
:::

::: solution exr:sym-courant-fischer
Cho $V$ có số chiều $k$, và gọi $W$ là bao tuyến tính của $\mathbf{q}_k, \dots, \mathbf{q}_n$, có số chiều $n - k + 1$. Tổng các số chiều bằng $n + 1$, nên $V \cap W$ chứa một vectơ $\mathbf{x} \neq \mathbf{0}$. Trong cơ sở gồm các vectơ riêng, $\mathbf{x} = c_k\mathbf{q}_k + \dots + c_n\mathbf{q}_n$, và
$$ R(\mathbf{x}) = \frac{\lambda_kc_k^2 + \dots + \lambda_nc_n^2}{c_k^2 + \dots + c_n^2} \le \lambda_k . $$
Vậy giá trị nhỏ nhất của $R$ trên $V$ không vượt quá $\lambda_k$. Với $V$ là bao tuyến tính của $\mathbf{q}_1, \dots, \mathbf{q}_k$, phép tính tương tự cho $R(\mathbf{x}) \ge \lambda_k$ trên $V$, với dấu bằng tại $\mathbf{q}_k$. Vậy giá trị lớn nhất theo mọi $V$ là $\lambda_k$.

Với khẳng định về nhiễu, gọi $\rho$ là $|\lambda|$ lớn nhất của $E$. Theo @thm:rayleigh, $|\mathbf{x}^{\mathsf T}E\mathbf{x}| \le \rho\,\mathbf{x}^{\mathsf T}\mathbf{x}$, nên tại mọi $\mathbf{x}$, thương Rayleigh của $A + E$ không vượt quá thương Rayleigh của $A$ cộng $\rho$. Lấy giá trị nhỏ nhất trên $V$ rồi lấy giá trị lớn nhất theo $V$: $\lambda_k(A + E) \le \lambda_k(A) + \rho$. Cùng lập luận đó với $A = (A + E) + (-E)$ cho $\lambda_k(A) \le \lambda_k(A + E) + \rho$.
:::

::: solution exr:sym-sylvester-semidefinite
1. Gọi $P$ là ma trận cỡ $n \times k$ có các cột $\mathbf{e}_{i_1}, \dots, \mathbf{e}_{i_k}$. Ma trận con là $P^{\mathsf T}AP$, và $\mathbf{y}^{\mathsf T}P^{\mathsf T}AP\mathbf{y} = (P\mathbf{y})^{\mathsf T}A(P\mathbf{y}) \ge 0$. Vậy ma trận con nửa xác định dương, các trị riêng của nó không âm, và định thức của nó, bằng tích các trị riêng đó, cũng không âm.
2. $A = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$ có các định thức con chính góc $0, 0, 0$, và $\mathbf{e}_3$ có năng lượng $-1$. Định thức con chính ứng với hàng 3 và cột 3 bằng $-1$.
3. Giả sử mọi định thức con chính đều không âm. Khi đó mọi $E_k \ge 0$, nên $\det(tI + A) \ge t^n > 0$ với mọi $t > 0$. Nếu $A$ có một trị riêng $\lambda < 0$ thì $t = -\lambda > 0$ sẽ cho $\det(tI + A) = \det(A - \lambda I) = 0$. Vậy mọi trị riêng đều không âm, và $A$ nửa xác định dương.
:::

::: hint exr:sym-real-condition
Tìm các vectơ riêng ứng với $1 + \sqrt{ab}$ và $1 - \sqrt{ab}$ rồi lấy tích vô hướng của chúng. Xét riêng các trường hợp $ab = 0$.
:::

::: hint exr:sym-five-tests
Hãy nhìn các phần tử của $A$: phần tử $(i, j)$ là số nhỏ hơn trong hai số $i$ và $j$. Thử một ma trận tam giác $R$ có mọi phần tử khác không đều bằng 1.
:::

::: hint exr:sym-skew
So sánh $z = \bar{\mathbf{x}}^{\mathsf T}A\mathbf{x}$ với liên hợp của nó, như trong chứng minh phần 1 của @thm:symmetric-real-eigenvalues.
:::

::: hint exr:sym-jacobi-rotation
Chỉ các hàng và các cột 1 và 2 thay đổi. Cột 3 của $AJ$ là cột 3 của $A$, rồi hàng 1 của $J^{\mathsf T}(AJ)$ bằng $c$ nhân hàng 1 trừ $s$ nhân hàng 2.
:::

::: hint exr:sym-cholesky-tridiagonal
Với phần 1, chứng minh bằng quy nạp theo $j$ rằng cột $j$ của $L$ chỉ có các phần tử khác không ở hàng $j$ và hàng $j + 1$. Với phần 2, gói đã có sẵn hàm phụ `near` để so sánh.
:::

::: hint exr:sym-ata
Năng lượng của $A^{\mathsf T}A$ tại $\mathbf{x}$ là bình phương độ dài của một vectơ.
:::

::: hint exr:sym-sum-pd
Với phần 4, hãy tính tích rồi xem ma trận chuyển vị của nó.
:::

::: hint exr:sym-square-root
Viết một căn bậc hai thứ hai dưới dạng $C = \sum_k \mu_k\mathbf{p}_k\mathbf{p}_k^{\mathsf T}$ và xét xem $A = C^2$ tác động thế nào lên mỗi $\mathbf{p}_k$.
:::

::: hint exr:sym-courant-fischer
Trong $\mathbb{R}^n$, một không gian con $k$ chiều và một không gian con $n - k + 1$ chiều luôn có chung một vectơ khác không. Hãy chọn không gian con thứ hai là bao tuyến tính của $n - k + 1$ vectơ riêng cuối cùng.
:::

::: hint exr:sym-sylvester-semidefinite
Với phần 1, một ma trận con chính có dạng $P^{\mathsf T}AP$ với $P$ là một ma trận có các cột là một số vectơ $\mathbf{e}_i$. Với phần 3, một trị riêng $\lambda < 0$ của $A$ làm cho $\det(tI + A)$ bằng không tại một $t$ dương.
:::

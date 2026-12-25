---
title: Toán tử dương và căn bậc hai
source: content/A2-advanced-linear-algebra/09-spectral/06-spec-positive.md
source_hash: "26dd4e88"
translator: agent
reviewed_by: ""
---

Một số phức $z$ là số thực không âm khi và chỉ khi $z = \overline{w}w$ với một $w$ nào đó, và khi đó nó có đúng một căn bậc hai không âm. Các toán tử có dạng $R^*R$ đóng vai trò của những số này. A1 đã gặp chúng dưới dạng các ma trận [[positive-semidefinite|nửa xác định dương]].

## Toán tử dương

::: definition def:spec-positive-operator (Toán tử dương)
Một toán tử $T$ trên một không gian tích trong hữu hạn chiều là một **toán tử dương** khi $T$ tự liên hợp và $\langle v, Tv \rangle \ge 0$ với mọi vectơ $v$. Nó là [xác định dương]{.idx} khi thêm vào đó $\langle v, Tv \rangle > 0$ với mọi $v \neq 0$.
:::

::: lean def:spec-positive-operator
:::

Trên một không gian phức điều kiện $T = T^*$ tự động đúng: nếu mọi $\langle v, Tv \rangle$ đều thực thì $T$ tự liên hợp theo @thm:cip-self-adjoint-real. Trên một không gian thực điều kiện này là cần thiết, vì phép quay một phần tư vòng có $\langle v, Rv \rangle = 0$ với mọi $v$. Một toán tử dương chính là cái mà A1 gọi là nửa xác định dương. Nhiều sách cũng nói "nửa xác định dương" ở đây, và dành chữ "dương" cho xác định dương.

::: definition def:spec-square-root (Căn bậc hai)
Một **căn bậc hai của toán tử** $T$ là một toán tử $R$ với $R^2 = T$.
:::

::: lean def:spec-square-root
:::

::: theorem thm:spec-square-root (Toán tử dương và căn bậc hai) {lean="none: thư viện này chỉ có ba trong các bước, chưa có sự tồn tại và duy nhất của căn bậc hai dương"}
Cho $T$ là một toán tử tự liên hợp trên một không gian tích trong hữu hạn chiều $V$. Các điều sau tương đương:

1. $T$ dương;
2. mọi trị riêng của $T$ đều không âm;
3. $T$ có một căn bậc hai dương;
4. $T = R^*R$ với một toán tử $R$ nào đó trên $V$.

Một toán tử dương có đúng một căn bậc hai dương, ký hiệu là $\sqrt{T}$.
:::

::: proof
(1) suy ra (2): nếu $Tv = \lambda v$ với $v \neq 0$ thì $\lambda\lVert v \rVert^2 = \langle v, Tv \rangle \ge 0$. (2) suy ra (3): viết $T = \sum_k \lambda_kP_k$ như trong @eq:spec-decomposition và đặt $R = \sum_k \sqrt{\lambda_k}\,P_k$. Khi đó $R$ tự liên hợp, $R^2 = \sum_k \lambda_kP_k = T$, và $\langle v, Rv \rangle = \sum_k \sqrt{\lambda_k}\,\lVert P_kv \rVert^2 \ge 0$. (3) suy ra (4): một toán tử dương $R$ với $R^2 = T$ có $R^* = R$, nên $T = R^*R$. (4) suy ra (1): $(R^*R)^* = R^*R$ và $\langle v, R^*Rv \rangle = \lVert Rv \rVert^2 \ge 0$.

Về tính duy nhất, cho $R$ là một căn bậc hai dương bất kỳ của $T$, với phân tích phổ $R = \sum_j \mu_jQ_j$, trong đó các $\mu_j \ge 0$ phân biệt. Khi đó $T = R^2 = \sum_j \mu_j^2Q_j$. Các số $\mu_j^2$ cũng phân biệt, nên đây là phân tích phổ của $T$. Do đó các $Q_j$ là các phép chiếu $P_k$ lên các không gian riêng của $T$, và $\mu_j$ là căn bậc hai của trị riêng tương ứng. Vậy $R = \sum_k \sqrt{\lambda_k}\,P_k$, chính là toán tử của phần đầu.
:::

Chứng minh cho luôn phương pháp: tìm phân tích phổ rồi lấy căn bậc hai của các trị riêng. Một toán tử dương $R^*R$ là xác định dương khi và chỉ khi $R$ đơn ánh, vì $\langle v, R^*Rv \rangle = \lVert Rv \rVert^2$.

::: example ex:spec-square-root (Các căn bậc hai của một ma trận cấp 2)
Cho $P = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$. Các trị riêng của nó là 9 trên $(1, 1)$ và 1 trên $(1, -1)$, nên $P = 9P_1 + P_2$ với $P_1 = \frac12\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ và $P_2 = \frac12\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$. Do đó
$$ \sqrt{P} = 3P_1 + P_2 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} . $$
Còn có những căn bậc hai khác. Các lựa chọn $\pm3P_1 \pm P_2$ cho bốn căn bậc hai tự liên hợp, trong đó có $3P_1 - P_2 = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, với trị riêng $-1$. Chỉ một trong bốn căn đó là dương.
:::

@fig:spec-square-root vẽ tác động của $P$ và $\sqrt{P}$ lên đường tròn đơn vị.

::: figure fig:spec-square-root {fig=a2-spec-square-root width=0.6}
Đường tròn đơn vị (màu xám), ảnh của nó qua $R = \sqrt{P} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ (tô màu) và ảnh của nó qua $P = R^2 = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ (màu đen). Dọc theo đường thẳng riêng của $(1, 1)$ ba đường cong đạt các khoảng cách 1, 3 và 9. Dọc theo đường thẳng riêng kia cả ba đều đạt 1.
:::

Ma trận $I$ cấp 2 cho thấy một căn bậc hai không dương có thể rất không duy nhất. Mọi phép phản xạ $R$ qua một đường thẳng đi qua 0 có $R^2 = I$, nên $I$ có vô số căn bậc hai tự liên hợp. Căn bậc hai dương duy nhất của nó là $I$.

## Tính căn bậc hai

Hàm Go `Sqrt` của gói `normal` làm theo chứng minh. Nó tìm các trị riêng và một cơ sở trực chuẩn gồm các vectơ riêng bằng phương pháp Jacobi, rồi cộng các số hạng $\sqrt{\lambda_k}\,u_ku_k^*$.

```go file=examples/A2/normal/normal.go region=sqrt
r := cmat.Zero(n, n) // r = V diag(sqrt(lambda_k)) V^*
for k, x := range vals {
    if x < -tol*scale {
        return nil, ErrNotPositive
    }
    s := complex(math.Sqrt(math.Max(x, 0)), 0)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            r[i][j] += s * v[i][k] * cmplx.Conj(v[j][k])
        }
    }
}
```

Một ma trận Hermite có trị riêng âm sẽ nhận một lỗi. Các phép thử kiểm tra @ex:spec-square-root và một ma trận dương ngẫu nhiên không khả nghịch.

Trong xác suất, ma trận hiệp phương sai $\Sigma$ của một vectơ ngẫu nhiên là dương (P1, Chương 7). Nếu $Z$ có các phần tử độc lập với phân phối chuẩn tắc thì $X = \sqrt{\Sigma}\,Z$ có ma trận hiệp phương sai $\sqrt{\Sigma}\,I\,\sqrt{\Sigma} = \Sigma$. Mỗi phân tích $\Sigma = LL^*$ đều dùng được theo cùng cách với $X = LZ$, và nhân tử Cholesky của A1 là cách rẻ nhất để tính.

::: check chk:spec-positive
Ma trận nào trong các ma trận sau là dương? $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, $\begin{pmatrix} 1 & i \\ -i & 1 \end{pmatrix}$, $\begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$.
:::

---
title: Các toán tử chuẩn tắc giao hoán
source: content/A2-advanced-linear-algebra/09-spectral/05-spec-commuting.md
source_hash: "81f7bdbe"
translator: agent
reviewed_by: ""
---

Chương 4 đã chỉ ra rằng hai toán tử chéo hóa được có một cơ sở chung gồm các vectơ riêng khi và chỉ khi chúng giao hoán (@thm:inv-simultaneous-diagonal). Với các toán tử chuẩn tắc cơ sở chung đó có thể chọn trực chuẩn. Điều này cho một cách chéo hóa một ma trận chuẩn tắc chỉ bằng các công cụ dành cho ma trận Hermite.

## Một cơ sở trực chuẩn cho cả một họ

::: theorem thm:spec-commuting (Các toán tử chuẩn tắc giao hoán) {lean="none: Mathlib có một cơ sở vectơ riêng chung cho các toán tử đối xứng giao hoán, nhưng không có cơ sở như vậy cho các toán tử chuẩn tắc giao hoán trên một không gian phức"}
Cho $\mathcal{F}$ là một tập các toán tử chuẩn tắc trên một không gian tích trong phức hữu hạn chiều $V$, với $ST = TS$ với mọi $S$ và $T$ trong $\mathcal{F}$. Khi đó $V$ có một cơ sở trực chuẩn gồm các vectơ là vectơ riêng của mọi toán tử trong $\mathcal{F}$. Ngược lại, các toán tử có một cơ sở trực chuẩn chung gồm các vectơ riêng thì chuẩn tắc và giao hoán với nhau.
:::

::: proof
Chiều ngược lại đúng vì các ma trận chéo giao hoán với nhau, và theo @thm:spec-complex. Với phát biểu chính ta dùng quy nạp theo $\dim V$. Nếu mỗi toán tử của $\mathcal{F}$ là một bội của $I$ thì cơ sở trực chuẩn nào cũng được. Trường hợp còn lại, lấy $S$ trong $\mathcal{F}$ không phải là một bội của $I$. Các không gian riêng $E_1, \dots, E_m$ của nó trực giao, tổng của chúng là $V$, và mỗi không gian có số chiều nhỏ hơn $\dim V$.

Cho $T$ thuộc $\mathcal{F}$. Vì $ST = TS$, mỗi $E_k$ bất biến dưới $T$ (@prop:inv-commuting-eigenspaces). Các toán tử liên hợp thỏa mãn $T^*S^* = S^*T^*$, và theo @eq:spec-decomposition các không gian riêng của $S^*$ chính là các $E_k$ đó. Vậy mỗi $E_k$ cũng bất biến dưới $T^*$. Do đó thu hẹp của $T$ lên $E_k$ có toán tử liên hợp $T^*|_{E_k}$, và nó chuẩn tắc. Các thu hẹp lên $E_k$ của các toán tử thuộc $\mathcal{F}$ giao hoán với nhau. Theo giả thiết quy nạp, $E_k$ có một cơ sở trực chuẩn gồm các vectơ riêng chung. Ghép các cơ sở này lại với $k = 1, \dots, m$.
:::

@fig:spec-commuting minh họa định lý cho hai ma trận đối xứng cấp 2.

::: figure fig:spec-commuting {fig=a2-spec-commuting width=0.95}
Đường tròn đơn vị (màu xám) và ảnh của nó qua các ma trận đối xứng. Bên trái: $S = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ (tô màu) và $T = \frac14\begin{pmatrix} 5 & -3 \\ -3 & 5 \end{pmatrix}$ giao hoán, và cả hai hình elip đều có trục nằm trên hai đường chéo. Bên phải: $R = \operatorname{diag}(2.5, 0.8)$ không giao hoán với $S$, và các trục của nó là các trục tọa độ.
:::

Tổng và tích của hai toán tử chuẩn tắc giao hoán là chuẩn tắc: trong cơ sở chung cả hai đều là ma trận chéo. Điều này sửa lại @pit:spec-normal-sum.

## Chéo hóa qua các phần Hermite

Cho $T = A + iB$ là phân tích Descartes của một toán tử chuẩn tắc. Theo @sec:spec-normal, $A$ và $B$ giao hoán. @thm:spec-commuting cho một cơ sở trực chuẩn $u_1, \dots, u_n$ với $Au_k = a_ku_k$ và $Bu_k = b_ku_k$, và khi đó $Tu_k = (a_k + ib_k)u_k$. Vậy chỉ cần chéo hóa đồng thời hai ma trận Hermite $A$ và $B$.

Có một cách ngắn để làm điều này. Cố định một số thực $c$ và đặt $H = A + cB$, một ma trận Hermite. Mỗi $u_k$ là một vectơ riêng của $H$ ứng với trị riêng $a_k + cb_k$. Hai trị riêng khác nhau $a_k + ib_k \neq a_l + ib_l$ của $T$ cho cùng một trị riêng của $H$ chỉ khi $c = (a_k - a_l)/(b_l - b_k)$. Chọn $c$ tránh xa các giá trị này. Khi đó mỗi không gian riêng của $H$ là một không gian riêng của $T$, và mọi cơ sở trực chuẩn gồm các vectơ riêng của $H$ đều chéo hóa $T$.

::: algorithm alg:spec-normal-diag (Chéo hóa unita một ma trận chuẩn tắc)
1. đầu vào: một ma trận chuẩn tắc $T$ cỡ $n \times n$ và một số thực $c$
2. $A \leftarrow (T + T^*)/2$ và $B \leftarrow (T - T^*)/(2i)$
3. $H \leftarrow A + cB$
4. tìm một ma trận unita $U$ với $U^*HU$ chéo, bằng phương pháp Jacobi cho ma trận Hermite
5. với $k = 1, \dots, n$:
6. | $\lambda_k \leftarrow \langle u_k, Tu_k \rangle$, trong đó $u_k$ là cột $k$ của $U$
7. trả về $U$ và $\lambda_1, \dots, \lambda_n$
:::

Bước 4 dùng phương pháp Jacobi của A1 (@alg:jacobi-eigen), với một thay đổi cho các phần tử phức. Trước mỗi phép quay phẳng, một hệ số $e^{-i\varphi}$ trên một tọa độ làm cho phần tử $h_{pq} = re^{i\varphi}$ trở thành số thực. Gói Go `normal` lấy số vô tỉ $c = 0.618\dots$, số này tránh được các giá trị xấu với các ma trận trong các phép thử của nó.

```go file=examples/A2/normal/normal.go region=diagonalize
ts := cmat.ConjTranspose(t)
h := cmat.Zero(n, n) // h = A + cB
for j := 0; j < n; j++ {
    for k := 0; k < n; k++ {
        a := (t[j][k] + ts[j][k]) / 2  // the entry of A
        b := (t[j][k] - ts[j][k]) / 2i // the entry of B
        h[j][k] = a + Mix*b
    }
}
_, u, err := EigHermitian(h, tol)
if err != nil {
    return nil, nil, err
}
tu, _ := cmat.Mul(t, u)
lambda := make([]complex128, n)
for k := range lambda {
    col := make([]complex128, n)
    for i := range col {
        col[i] = u[i][k]
    }
    tcol := make([]complex128, n)
    for i := range tcol {
        tcol[i] = tu[i][k]
    }
    lambda[k] = cmat.Inner(col, tcol) // <u_k, T u_k>
}
```

Các phép thử chéo hóa @ex:spec-complex-2, các ma trận chuẩn tắc ngẫu nhiên có trị riêng lặp, và ma trận Fourier $U$ cấp 8 của @sec:cip-fourier. Ma trận cuối chỉ có các trị riêng $1$, $-1$, $i$ và $-i$, với các bội 3, 2, 2 và 1.

## Ma trận tuần hoàn

Một [ma trận tuần hoàn]{.idx} có mỗi hàng bằng hàng phía trên nó dịch sang phải một vị trí, theo vòng:
$$ C = \begin{pmatrix} c_0 & c_1 & c_2 & c_3 \\ c_3 & c_0 & c_1 & c_2 \\ c_2 & c_3 & c_0 & c_1 \\ c_1 & c_2 & c_3 & c_0 \end{pmatrix} = c_0I + c_1S + c_2S^2 + c_3S^3 , $$
trong đó $S$ là ma trận tuần hoàn với $c_1 = 1$ và các hệ số còn lại $c_j = 0$. Phép dịch $S$ là unita, nên nó chuẩn tắc, và mọi ma trận tuần hoàn là một đa thức của $S$. Vậy mọi ma trận tuần hoàn cấp $N$ đều chuẩn tắc và giao hoán với nhau. Theo @thm:spec-commuting chúng có chung một cơ sở trực chuẩn gồm các vectơ riêng. Cơ sở này là cơ sở Fourier của @sec:cip-fourier, như @exr:spec-circulant chỉ ra. Biến đổi Fourier rời rạc chéo hóa mọi ma trận tuần hoàn cùng một lúc, và đây là lý do biến đổi Fourier nhanh nhân đa thức nhanh.

::: check chk:spec-commuting
Hai ma trận $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ và $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ có giao hoán không? Nếu có, hãy tìm một cơ sở trực chuẩn gồm các vectơ riêng chung.
:::

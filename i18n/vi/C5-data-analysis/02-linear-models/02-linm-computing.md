---
title: "Tính mô hình khớp"
source: content/C5-data-analysis/02-linear-models/02-linm-computing.md
source_hash: "6f35312b"
translator: agent
reviewed_by: ""
---

A1 đã đưa ra hai cách tính $\hat\beta$. Cách thứ nhất lập $X^{\mathsf T} X$ và $X^{\mathsf T} y$ rồi giải hệ phương trình chuẩn bằng Cholesky. Cách thứ hai phân tích $X = QR$, với $Q \in \mathbb{R}^{n \times p}$ có các cột trực chuẩn và $R$ tam giác trên, rồi giải hệ tam giác $R \hat\beta = Q^{\mathsf T} y$ (@thm:least-squares-qr). Trong số học chính xác hai cách cho cùng kết quả. Trong số học dấu phẩy động thì không, và [[condition-number|số điều kiện]] $\kappa_2(X) = \sigma_1/\sigma_p$ của thiết kế cho biết chênh lệch bao nhiêu.

## Vì sao dùng QR

Ma trận $X^{\mathsf T} X$ có các giá trị kỳ dị $\sigma_j^2$, nên $\kappa_2(X^{\mathsf T} X) = \kappa_2(X)^2$ (@prop:dls-normal-equations-condition). Lập ma trận này trong số học dấu phẩy động gây ra một sai số có độ lớn tương đối cỡ [[unit-roundoff|đơn vị làm tròn]] $u = 2^{-53}$. Trong một ma trận có số điều kiện $\kappa^2$, sai số này có thể làm nghiệm thay đổi một lượng tương đối cỡ $u \kappa^2$. QR Householder không lập $X^{\mathsf T} X$. C3 đã chứng minh rằng nghiệm của nó là nghiệm bình phương tối thiểu chính xác cho dữ liệu bị thay đổi vài đơn vị làm tròn (@thm:qrl-ls-backward-stable). Kết hợp với độ nhạy của bài toán (@thm:qrl-ls-perturbation), sai số của nó không vượt quá một bội số vừa phải của
$$ u \Bigl( \frac{\kappa}{\cos\theta} + \kappa^2 \tan\theta \Bigr) , $$ {#eq:linm-qr-error}
trong đó $\theta$ là góc giữa $y$ và không gian cột của $X$. Khi mô hình khớp sát, $\theta$ nhỏ và QR mất khoảng $\log_{10} \kappa$ chữ số, bằng một nửa so với hệ phương trình chuẩn.

Với các xe và thiết kế $[\mathbf{1} \ \text{weight} \ \text{hp}]$, khối lượng tính bằng pound, $\kappa_2(X) = 11474$. Mô hình khớp không sát: $\sin\theta = \lVert r \rVert / \lVert y \rVert = 0.171$. Khi đó $u \kappa / \cos\theta = 1.3 \cdot 10^{-12}$ và $u \kappa^2 \tan\theta = 2.5 \cdot 10^{-9}$, nên số hạng thứ hai của @eq:linm-qr-error chiếm ưu thế, và cả hai phương pháp đều có cận cỡ $u\kappa^2$. Phép kiểm thử `TestQRNormalAgree` kiểm tra rằng hai mô hình khớp trùng nhau đến sai số tương đối $10^{-9}$, và trong chương trình Go chúng trùng nhau đến $6.6 \cdot 10^{-16}$.

Sự khác biệt trở nên quan trọng khi $\kappa$ lớn. @sec:linm-basis gặp các thiết kế với $\kappa > 10^{10}$, khi đó hệ phương trình chuẩn không cho chữ số đúng nào, nên gói chương trình khớp bằng QR.

::: algorithm alg:linm-qr-fit (Bình phương tối thiểu bằng QR Householder)
**Đầu vào:** $X \in \mathbb{R}^{n \times p}$ có hạng $p$, với $n \ge p$, và $y \in \mathbb{R}^n$.

1. Phân tích $X = QR$ bằng các phép phản xạ Householder (@alg:qrl-householder-qr), và giữ lại các phép phản xạ.
2. Áp dụng các phép phản xạ lên $y$ để được $c = Q^{\mathsf T} y$.
3. Giải $R \hat\beta = c$, với $p$ hàng đầu của $R$ và $c$, bằng phép thế ngược.
4. Trả về $\hat\beta$, các phần dư $r = y - X\hat\beta$, $\mathrm{RSS} = \lVert r \rVert^2$ và các giá trị mũ $h_{ii} = \lVert q_i \rVert^2$, với $q_i^{\mathsf T}$ là hàng $i$ của nhân tử $Q$ cỡ $n \times p$.

**Đầu ra:** mô hình khớp. Chi phí khoảng $2np^2 - \frac23 p^3$ flop cho phép phân tích và $O(np)$ cho phần còn lại.
:::

Các giá trị mũ có được miễn phí, vì $H = Q Q^{\mathsf T}$. Hàm Go gọi `examples/C3/qr`.

```go file=examples/C5/linmodel/linmodel.go region=qr-fit
h := qr.HouseholderQR(X)
c := h.QTVec(y) // Qᵀy; its last n - p entries are the residual in the rotated basis
p := X.Cols
beta := make([]float64, p)
for i := p - 1; i >= 0; i-- { // back substitution with R
    s := c[i]
    for j := i + 1; j < p; j++ {
        s -= h.R.At(i, j) * beta[j]
    }
    beta[i] = s / h.R.At(i, i)
}
```

## Quy tâm

Số điều kiện 11474 đến từ đơn vị đo và vị trí của dữ liệu. Khối lượng nằm giữa 1613 và 5140 pound, xa 0, nên cột của nó gần như là một bội của cột toàn số một.

::: theorem thm:linm-centring (Quy tâm và số điều kiện)
Cho $x \in \mathbb{R}^n$ không là hằng, với trung bình $m = \frac1n \sum_i x_i$ và $v = \frac1n \sum_i (x_i - m)^2$, và cho $X = [\mathbf{1} \ x]$. Khi đó
$$ \kappa_2(X) + \frac{1}{\kappa_2(X)} = \frac{1 + v + m^2}{\sqrt{v}} . $$ {#eq:linm-centring}
Trong các cột dịch chuyển $x - c \mathbf{1}$, số điều kiện nhỏ nhất khi $c = m$, và khi đó $\kappa_2(X) = \max(\sqrt{v}, 1/\sqrt{v})$. Nếu cột còn được co giãn để $v = 1$, thì $\kappa_2(X) = 1$.
:::

::: proof
Ma trận $X^{\mathsf T} X$ có các phần tử $n$, $\sum_i x_i = nm$ và $\sum_i x_i^2 = n(v + m^2)$, nên
$$ X^{\mathsf T} X = n \begin{bmatrix} 1 & m \\ m & v + m^2 \end{bmatrix} . $$
Vết của nó là $T = n(1 + v + m^2)$ và định thức của nó là $D = n^2 (v + m^2 - m^2) = n^2 v > 0$. Các trị riêng $\lambda_1 \ge \lambda_2 > 0$ của nó là $\sigma_1^2$ và $\sigma_2^2$, nên $\kappa^2 = \lambda_1/\lambda_2$ với $\kappa = \kappa_2(X)$. Khi đó
$$ \Bigl( \kappa + \frac1\kappa \Bigr)^2 = \frac{\lambda_1}{\lambda_2} + 2 + \frac{\lambda_2}{\lambda_1} = \frac{(\lambda_1 + \lambda_2)^2}{\lambda_1 \lambda_2} = \frac{T^2}{D} = \frac{(1 + v + m^2)^2}{v} . $$
Cả hai vế của @eq:linm-centring đều dương, nên @eq:linm-centring được suy ra.

Phép dịch $x - c\mathbf{1}$ giữ nguyên $v$ và đổi $m$ thành $m - c$, nên vế phải nhỏ nhất khi $c = m$. Vì $t \mapsto t + 1/t$ tăng trên $[1, \infty)$ và $\kappa \ge 1$, $\kappa$ cũng nhỏ nhất tại đó. Với $m = 0$, phương trình $\kappa + 1/\kappa = \sqrt{v} + 1/\sqrt{v}$ cho $\kappa = \max(\sqrt{v}, 1/\sqrt{v})$.
:::

Với khối lượng tính bằng pound, $m = 2977.6$ và $\sqrt{v} = 848.3$, và @eq:linm-centring cho $\kappa_2([\mathbf{1} \ x]) = 11299.6$. Sau khi quy tâm, $\kappa_2 = 848.3$: đơn vị đo vẫn có ảnh hưởng. Theo đơn vị 1000 pound, $\kappa_2 = 12.40$, và sau khi quy tâm $\kappa_2 = 1/0.8483 = 1.179$. @exr:linm-centring đưa ra một chứng minh thứ hai.

Một phép dịch $x$ chỉ thay đổi hệ số chặn, mà sau khi quy tâm bằng mức tiết kiệm nhiên liệu trung bình 23.446.

Với $[\mathbf{1} \ \text{weight} \ \text{hp}]$, $\kappa_2$ giảm từ 11474 xuống 849.0 khi cả hai cột được quy tâm, và xuống 3.71 khi chúng còn được co giãn về phương sai 1. Phần còn lại không mất đi. Với hai cột chuẩn hóa có hệ số tương quan $\rho$, ma trận $X^{\mathsf T} X$ bằng $n$ nhân với ma trận đường chéo khối có các khối $1$ và $\begin{bmatrix} 1 & \rho \\ \rho & 1 \end{bmatrix}$. Các trị riêng của nó là $n$, $n(1 + \rho)$ và $n(1 - \rho)$, nên
$$ \kappa_2(X) = \sqrt{\frac{1 + \rho}{1 - \rho}} = \sqrt{\frac{1.8645}{0.1355}} = 3.71 $$
với $\rho = 0.8645$, hệ số tương quan giữa khối lượng và mã lực. Không phép đổi đơn vị hay gốc tọa độ nào loại bỏ được nó, và Chương 4 xét các thiết kế như vậy.

::: check chk:linm-computing
1. Vì sao ma trận $X^{\mathsf T} X$ có số điều kiện $\kappa_2(X)^2$?
2. Dùng @eq:linm-centring để tìm $\kappa_2([\mathbf{1} \ x])$ với $x = (0, 2)$.
3. Trong $\hat\beta_0$, $\hat\beta_1$ và các phần dư, đại lượng nào thay đổi khi ta quy tâm khối lượng?
:::

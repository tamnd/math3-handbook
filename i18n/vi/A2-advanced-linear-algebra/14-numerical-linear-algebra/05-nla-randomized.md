---
title: Các phương pháp ngẫu nhiên
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/05-nla-randomized.md
source_hash: "2e3258de"
translator: agent
reviewed_by: ""
---

Theo định lý Eckart và Young (@thm:eckart-young), xấp xỉ hạng $k$ tốt nhất của một ma trận $A$ cỡ $m \times n$ đến từ phân tích giá trị kỳ dị của nó và có sai số $\sigma_{k + 1}$ theo chuẩn 2. Một phân tích giá trị kỳ dị đầy đủ tốn khoảng $mn^2$ phép toán, quá nhiều khi $A$ có hàng triệu hàng và ta chỉ muốn $k = 20$ số hạng. A1 đã gặp một cách nhanh hơn trong @exr:svd-randomized. Ở đây ta xem vì sao nó hoạt động.

Ý tưởng là lấy mẫu không gian ảnh của $A$. Rút một ma trận $\Omega$ cỡ $n \times \ell$ với các phần tử độc lập có phân phối chuẩn tắc, $\ell = k + p$ với một lượng lấy mẫu dư $p$ nhỏ, và lập $Y = A \Omega$. Các cột của nó là các tổ hợp ngẫu nhiên của các cột của $A$, và chúng nghiêng về các hướng mà $A$ kéo giãn nhiều nhất. Cho $Q$ là một ma trận cỡ $m \times \ell$ có các cột trực chuẩn và có cùng không gian cột với $Y$. Khi đó $A \approx Q Q^{\mathsf T} A$, và phân tích giá trị kỳ dị của ma trận nhỏ $B = Q^{\mathsf T} A = \tilde{U} \Sigma V^{\mathsf T}$ cỡ $\ell \times n$ cho $A \approx (Q \tilde{U}) \Sigma V^{\mathsf T}$. Chi phí là hai phép nhân với $A$ và thêm $O((m + n) \ell^2)$.

```go file=examples/A2/rsvd/rsvd.go region=range
n := len(a[0])
omega := make(svd.Matrix, n) // n x l, independent N(0, 1) entries
for i := range omega {
    omega[i] = make([]float64, l)
    for j := range omega[i] {
        omega[i][j] = rng.NormFloat64()
    }
}
y := orth(mul(a, omega)) // l samples of the range of a
at := svd.Transpose(a)
for step := 0; step < q; step++ { // y = orth(a a^T y)
    y = orth(mul(a, orth(mul(at, y))))
}
```

::: proposition prop:nla-range-exact (Hạng chính xác) {lean="none: phát biểu dùng một ma trận ngẫu nhiên có các phần tử độc lập với phân phối chuẩn tắc, và Mathlib không có định lý về hạng của một ma trận như vậy"}
Nếu $A$ có hạng $k$ và $\Omega$ có cỡ $n \times k$ với các phần tử độc lập có phân phối chuẩn tắc, thì với xác suất 1, không gian cột của $A \Omega$ là không gian cột của $A$, và $Q Q^{\mathsf T} A = A$.
:::

::: proof
Viết phân tích giá trị kỳ dị rút gọn $A = U_k \Sigma_k V_k^{\mathsf T}$ với $U_k$ cỡ $m \times k$ và $V_k$ cỡ $n \times k$. Khi đó $A \Omega = U_k \Sigma_k (V_k^{\mathsf T} \Omega)$. Các phần tử của ma trận $V_k^{\mathsf T} \Omega$ cỡ $k \times k$ cũng độc lập và có phân phối chuẩn tắc, vì $V_k$ có các cột trực chuẩn. Định thức của nó là một đa thức khác không theo các phần tử này, nên nó triệt tiêu với xác suất 0. Vậy $V_k^{\mathsf T} \Omega$ khả nghịch, và $A \Omega$ có không gian cột của $U_k$, cũng là không gian cột của $A$. Khi đó $QQ^{\mathsf T}$ là phép chiếu trực giao lên không gian đó, và nó giữ nguyên mọi cột của $A$.
:::

Một ma trận hạng đầy đủ có các giá trị kỳ dị giảm nhanh thì gần một ma trận hạng $k$, và khi đó cùng cách lấy mẫu gần như hoạt động. N. Halko, P.-G. Martinsson và J. Tropp đã chứng minh [@halko2011], Theorem 10.6, rằng với $p \ge 2$, sai số trung bình trên $\Omega$ ngẫu nhiên thỏa
$$ \mathbb{E} \, \lVert A - Q Q^{\mathsf T} A \rVert_2 \le \left( 1 + \sqrt{\frac{k}{p - 1}} \right) \sigma_{k + 1} + \frac{e \sqrt{k + p}}{p} \left( \sum_{j > k} \sigma_j^2 \right)^{1/2} . $$ {#eq:nla-halko}
Vậy một vài mẫu thêm đưa sai số về trong phạm vi một thừa số vừa phải của giá trị tốt nhất có thể $\sigma_{k + 1}$, trừ khi phần đuôi $\sum_{j > k} \sigma_j^2$ lớn. Khi các giá trị kỳ dị giảm chậm, $q$ bước lũy thừa sẽ giúp ích: lấy mẫu $(A A^{\mathsf T})^q A$ thay cho $A$. Các giá trị kỳ dị của nó là $\sigma_j^{2q + 1}$, nên phần đuôi co lại nhanh hơn nhiều. Mỗi bước lũy thừa tốn thêm hai phép nhân, và đoạn mã trực chuẩn hóa giữa chúng để các giá trị kỳ dị nhỏ không bị mất do làm tròn. @fig:nla-rsvd-error cho thấy sai số với $k = 10$ khi $p$ tăng.

::: figure fig:nla-rsvd-error {fig=a2-nla-rsvd-error width=0.95}
Sai số $\lVert A - QQ^{\mathsf T} A \rVert_2$ chia cho $\sigma_{11}$ với một ma trận cỡ $200 \times 150$ có $\sigma_j = 0.85^{j - 1}$, hạng mục tiêu $k = 10$ và lượng lấy mẫu dư $p$, lấy trung bình trên 20 lần rút $\Omega$. Chấm: không có bước lũy thừa. Vòng tròn: một bước lũy thừa. Nét đứt: cận @eq:nla-halko. Nét liền: $\sigma_{k + p + 1} / \sigma_{11}$, sai số nhỏ nhất của $k + p$ cột bất kỳ.
:::

Các phương pháp của mục này cho một đáp số đúng với xác suất cao, chứ không chắc chắn. Sai số có thể được ước lượng rẻ sau khi tính, từ các chuẩn của $(I - QQ^{\mathsf T}) A \omega$ với một vài vectơ ngẫu nhiên $\omega$ nữa, nên một chương trình có thể tự kiểm tra đáp số của mình và lấy thêm mẫu nếu cần.

::: check chk:nla-randomized
1. Một ma trận cỡ $10^6 \times 10^4$ có hạng 30. @prop:nla-range-exact cần bao nhiêu mẫu ngẫu nhiên?
2. Vì sao không có cách chọn $Q$ với $\ell$ cột nào làm $\lVert A - QQ^{\mathsf T} A \rVert_2$ nhỏ hơn $\sigma_{\ell + 1}$?
3. Các giá trị kỳ dị của $(A A^{\mathsf T})^2 A$ là gì nếu các giá trị kỳ dị của $A$ là $1, 0.9, 0.8$?
:::

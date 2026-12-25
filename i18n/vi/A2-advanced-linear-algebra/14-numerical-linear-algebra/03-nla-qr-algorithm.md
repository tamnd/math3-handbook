---
title: Thuật toán QR
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/03-nla-qr-algorithm.md
source_hash: "1ebccca7"
translator: agent
reviewed_by: ""
---

Phương pháp lũy thừa của A1 (@alg:power-method) tìm một trị riêng, trị riêng có độ lớn lớn nhất. Thuật toán QR của J. Francis [@francis1961] và V. Kublanovskaya [@kublanovskaya1962] tìm tất cả các trị riêng, và nó là phương pháp đứng sau các thủ tục tính trị riêng của mọi thư viện số. Thuật toán chạy theo hai pha. Một pha hữu hạn đưa ma trận về một dạng có nhiều số không, rồi một phép lặp đẩy các phần tử còn lại nằm dưới đường chéo về 0.

## Dạng Hessenberg

::: definition def:nla-hessenberg (Ma trận Hessenberg)
Một ma trận vuông $H$ là một **ma trận Hessenberg** trên nếu $h_{ij} = 0$ mỗi khi $i > j + 1$. Nó là không rút gọn nếu thêm vào đó $h_{j + 1, j} \neq 0$ với mọi $j$.
:::

::: lean def:nla-hessenberg
:::

Vậy mọi phần tử nằm dưới đường chéo phụ dưới đều bằng 0. Một ma trận tam giác còn tốt hơn nữa, nhưng nói chung một quá trình hữu hạn gồm các phép toán hữu tỉ và phép khai căn bậc hai không thể đạt tới nó, vì nếu được thì nó sẽ cho các nghiệm của mọi đa thức thông qua ma trận đồng hành. Dạng Hessenberg là dạng tốt nhất mà một quá trình hữu hạn cho ra.

::: theorem thm:nla-hessenberg (Đưa về dạng Hessenberg) {lean="none: chứng minh dài: quy nạp trên các cột với một phép phản xạ Householder cho mỗi cột"}
Với mọi ma trận thực $A$ cỡ $n \times n$ tồn tại một ma trận trực giao $Q$, là tích của $n - 2$ phép phản xạ Householder, sao cho $Q^{\mathsf T} A Q$ là ma trận Hessenberg trên.
:::

::: proof
Ta lần lượt xử lý các cột $k = 1, \dots, n - 2$, và giả sử rằng các cột trước $k$ đã có các số không nằm dưới đường chéo phụ dưới. Theo @prop:orth-householder-target, có một phép phản xạ $P_k$ chỉ tác động lên các tọa độ $k + 1, \dots, n$ và biến các phần tử $k + 1, \dots, n$ của cột $k$ thành một bội của $e_{k + 1}$. Phép nhân bên trái với $P_k$ làm các phần tử $k + 2, \dots, n$ của cột $k$ bằng không và giữ nguyên các hàng $1, \dots, k$. Phép nhân bên phải với $P_k = P_k^{\mathsf T}$ chỉ trộn các cột $k + 1, \dots, n$, nên các số không của các cột $1, \dots, k$ vẫn còn. Sau $n - 2$ bước, $Q = P_1 P_2 \cdots P_{n - 2}$.
:::

Một phép phản xạ làm cột 1 bằng không bên dưới đường chéo sẽ tác động lên mọi hàng, và tích của nó ở bên phải sẽ lấp đầy cột 1 trở lại. Đó là lý do phép đưa về dừng ở một hàng thấp hơn. Nó tốn khoảng $\frac{10}{3} n^3$ phép toán, và `Hessenberg` trong `examples/A2/qralg` thực hiện nó.

## Bước QR

::: theorem thm:nla-qr-step (Một bước QR)
Cho $H$ là một ma trận Hessenberg trên cỡ $n \times n$ và $s$ là một số thực. Cho $G_1, \dots, G_{n - 1}$ là các phép quay mặt phẳng, $G_k$ trên các tọa độ $k$ và $k + 1$, đưa $H - sI$ về một ma trận tam giác trên $R = G_{n - 1}^{\mathsf T} \cdots G_1^{\mathsf T} (H - sI)$, và cho $Q = G_1 \cdots G_{n - 1}$. Khi đó
$$ H' = RQ + sI = Q^{\mathsf T} H Q , $$ {#eq:nla-qr-step}
nên $H'$ có các trị riêng của $H$, và $H'$ là ma trận Hessenberg trên.
:::

::: proof
Từ $H - sI = QR$ ta được $R = Q^{\mathsf T}(H - sI)$, nên $RQ + sI = Q^{\mathsf T}(H - sI) Q + sI = Q^{\mathsf T} H Q$. Một phép đồng dạng giữ nguyên các trị riêng. Về hình dạng, $RQ = R G_1 \cdots G_{n - 1}$, và phép nhân bên phải với $G_k$ tổ hợp các cột $k$ và $k + 1$. Bên dưới đường chéo nó chỉ có thể lấp đầy vị trí $(k + 1, k)$. Xuất phát từ ma trận tam giác $R$, $n - 1$ phép nhân lấp đầy nhiều nhất là đường chéo phụ dưới.
:::

::: lean thm:nla-qr-step
:::

Nếu $s$ không phải là một trị riêng thì $H - sI$ khả nghịch, và phân tích QR của nó là duy nhất sai khác dấu của các cột của $Q$. Vậy điều tương tự đúng với mọi phân tích QR. Một bước tốn khoảng $6n^2$ phép nhân, so với $n^3$ cho một ma trận đặc. Trong Go, bước này lưu các phép quay, áp dụng chúng lên các hàng, rồi lên các cột của $R$:

```go file=examples/A2/qralg/qralg.go region=step
c := make([]float64, n)
sn := make([]float64, n)
for k := 0; k < n-1; k++ { // rotate rows k, k+1 to zero r[k+1][k]
    x, y := r[k][k], r[k+1][k]
    d := math.Hypot(x, y)
    c[k], sn[k] = 1, 0
    if d > 0 {
        c[k], sn[k] = x/d, y/d
    }
    for j := k; j < n; j++ {
        a, b := r[k][j], r[k+1][j]
        r[k][j] = c[k]*a + sn[k]*b
        r[k+1][j] = -sn[k]*a + c[k]*b
    }
}
for k := 0; k < n-1; k++ { // R Q: rotate columns k, k+1 back
    top := k + 2
    if top > n {
        top = n
    }
    for i := 0; i < top; i++ {
        a, b := r[i][k], r[i][k+1]
        r[i][k] = c[k]*a + sn[k]*b
        r[i][k+1] = -sn[k]*a + c[k]*b
    }
}
for i := 0; i < n; i++ {
    r[i][i] += s
}
```

## Vì sao các bước hội tụ

Lấy $s = 0$ và viết $H_0 = A$ và $H_{k - 1} = Q_k R_k$, $H_k = R_k Q_k$. Bằng quy nạp, $A^k = (Q_1 \cdots Q_k)(R_k \cdots R_1)$ (@exr:nla-qr-power), đây là một phân tích QR của $A^k$. Vậy cột đầu tiên của $Q_1 \cdots Q_k$ là $A^k e_1$ được co giãn về độ dài 1, chính là vectơ của phương pháp lũy thừa. $j$ cột đầu tiên sinh ra ảnh qua $A^k$ của bao tuyến tính của $e_1, \dots, e_j$. Nếu các trị riêng có độ lớn phân biệt $\lvert \lambda_1 \rvert > \cdots > \lvert \lambda_n \rvert$ thì các bao tuyến tính này hội tụ về các không gian con bất biến, và phần tử $(j + 1, j)$ của $H_k$ tiến về 0 như $\lvert \lambda_{j + 1} / \lambda_j \rvert^k$. @fig:nla-opening cho thấy điều này với tỉ số $1/2$.

Một tỉ số gần 1 làm quá trình này chậm, và một phép dịch khắc phục điều đó. Từ $A^{-k} = (R_k \cdots R_1)^{-1} (Q_1 \cdots Q_k)^{\mathsf T}$, cột cuối của $Q_1 \cdots Q_k$ là $(A^{\mathsf T})^{-k} e_n$ sau khi co giãn, nên nó thực hiện phép lặp nghịch đảo. Với một phép dịch $s$, nó thực hiện phép lặp nghịch đảo với $(A^{\mathsf T} - sI)^{-1}$, và phần tử $(n, n - 1)$ co lại theo thừa số $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$ ở mỗi bước, trong đó $\lambda_n$ là trị riêng gần $s$ nhất và $\lambda_{n - 1}$ là trị riêng gần thứ nhì. Một phép dịch gần $\lambda_n$ làm thừa số này rất nhỏ. Phép dịch Rayleigh $s = h_{nn}$ là ước lượng hiện tại của $\lambda_n$, và nó nhân đôi số chữ số đúng sau mỗi bước. Phép dịch Wilkinson, tức trị riêng của khối $2 \times 2$ cuối cùng của $H$ gần $h_{nn}$ hơn, cũng làm tốt như vậy và tránh được các trường hợp mà phép dịch Rayleigh bị đứng lại (@exr:nla-qr-by-hand). @fig:nla-qr-convergence so sánh ba lựa chọn này.

::: figure fig:nla-qr-convergence {fig=a2-nla-qr-convergence width=0.95}
Độ lớn của phần tử $(6, 5)$ của $H_k$ với ma trận của @fig:nla-opening. Khi không dịch (vòng tròn), nó giảm theo thừa số $\lambda_6 / \lambda_5 = 1/2$ sau mỗi bước. Với phép dịch Rayleigh $s = h_{nn}$ và với phép dịch Wilkinson, nó giảm xuống dưới $10^{-15}$ trong vòng sáu bước.
:::

Khi $\lvert h_{n, n - 1} \rvert$ nhỏ hơn một ngưỡng sai số nhân với $\lvert h_{n - 1, n - 1} \rvert + \lvert h_{nn} \rvert$, ta đặt nó bằng 0. Khi đó $h_{nn}$ là một trị riêng của một ma trận cách $H$ trong phạm vi ngưỡng sai số, và ta tiếp tục với $n - 1$ hàng và cột đầu tiên. Đây là phép hạ bậc.

::: algorithm alg:nla-qr (Thuật toán QR có dịch)
1. đưa $A$ về dạng Hessenberg $H$ theo @thm:nla-hessenberg
2. lặp khi $H$ còn lớn hơn $1 \times 1$
3. | nếu $\lvert h_{n, n - 1} \rvert$ nhỏ hơn ngưỡng sai số, ghi lại $h_{nn}$ và bỏ hàng và cột cuối cùng
4. | ngược lại, lấy phép dịch Wilkinson $s$ và thay $H$ bởi $RQ + sI$ theo @thm:nla-qr-step
5. ghi lại phần tử cuối cùng
:::

Trong thực tế, khoảng hai bước cho mỗi trị riêng là đủ, nên toàn bộ thuật toán tốn khoảng $10 n^3$ phép toán, phần lớn trong số đó nằm ở phép đưa về dạng Hessenberg. Mọi bước đều trực giao, nên theo lập luận của @prop:nla-householder-stable, các trị riêng tính được là các trị riêng chính xác của một ma trận $A + E$ với $\lVert E \rVert_2$ là một bội vừa phải của $u \lVert A \rVert_2$. Một ma trận thực có thể có các trị riêng phức, và các phép dịch thực không thể hội tụ tới chúng. Phép dịch kép của Francis xử lý chúng trong số học thực (@exr:nla-francis). Với một ma trận đối xứng, dạng Hessenberg là ba đường chéo, và một bước chỉ tốn $O(n)$ (@exr:nla-tridiagonal).

::: check chk:nla-qr-algorithm
1. Những phần tử nào của một ma trận Hessenberg trên cỡ $5 \times 5$ phải bằng 0?
2. Vì sao bước QR giữ nguyên các trị riêng?
3. Với các trị riêng $10$, $9.9$ và $1$ và không dịch, phần tử nào trên đường chéo phụ dưới tiến về 0 một cách chậm chạp?
:::

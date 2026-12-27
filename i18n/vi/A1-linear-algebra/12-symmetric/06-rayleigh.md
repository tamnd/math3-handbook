---
title: Thương Rayleigh và phương pháp Jacobi
source: content/A1-linear-algebra/12-symmetric/06-rayleigh.md
source_hash: "65633ff0"
translator: agent
reviewed_by: ""
---

Năng lượng $\mathbf{x}^{\mathsf T}A\mathbf{x}$ tăng theo độ dài của $\mathbf{x}$: nhân đôi $\mathbf{x}$ thì năng lượng được nhân với 4. Chia cho bình phương độ dài, phần còn lại chỉ phụ thuộc vào hướng của $\mathbf{x}$.

::: definition def:rayleigh-quotient (Thương Rayleigh)
**Thương Rayleigh** của ma trận đối xứng $A$ tại vectơ $\mathbf{x} \neq \mathbf{0}$ là
$$ R(\mathbf{x}) = \frac{\mathbf{x}^{\mathsf T}A\mathbf{x}}{\mathbf{x}^{\mathsf T}\mathbf{x}} . $$
:::

::: lean def:rayleigh-quotient
:::

Tại một vectơ riêng, $A\mathbf{q} = \lambda\mathbf{q}$ cho $R(\mathbf{q}) = \lambda\,\mathbf{q}^{\mathsf T}\mathbf{q}/\mathbf{q}^{\mathsf T}\mathbf{q} = \lambda$. Ở giữa các vectơ riêng, $R$ nhận các giá trị nằm giữa các trị riêng.

::: theorem thm:rayleigh (Rayleigh)
Cho $A$ đối xứng với các trị riêng $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ và các vectơ riêng trực chuẩn $\mathbf{q}_1, \dots, \mathbf{q}_n$. Với mọi $\mathbf{x} \neq \mathbf{0}$,
$$ \lambda_n \le R(\mathbf{x}) \le \lambda_1 . $$
Giá trị lớn nhất $\lambda_1$ đạt được tại $\mathbf{x} = \mathbf{q}_1$, và giá trị nhỏ nhất $\lambda_n$ đạt được tại $\mathbf{x} = \mathbf{q}_n$.
:::

::: proof
Với $\mathbf{y} = Q^{\mathsf T}\mathbf{x}$, @cor:principal-axes cho $\mathbf{x}^{\mathsf T}A\mathbf{x} = \sum_k \lambda_ky_k^2$, và $\mathbf{x}^{\mathsf T}\mathbf{x} = \mathbf{y}^{\mathsf T}\mathbf{y} = \sum_k y_k^2$ vì $Q$ giữ nguyên độ dài. Vậy
$$ R(\mathbf{x}) = \frac{\lambda_1y_1^2 + \dots + \lambda_ny_n^2}{y_1^2 + \dots + y_n^2} , $$
một trung bình có trọng số của các trị riêng với các trọng số $y_k^2 \ge 0$ không đồng thời bằng 0. Một giá trị trung bình nằm giữa số nhỏ nhất và số lớn nhất trong các số được lấy trung bình. Tại $\mathbf{x} = \mathbf{q}_1$, vectơ $\mathbf{y}$ là $\mathbf{e}_1$, và $R = \lambda_1$; tại $\mathbf{q}_n$, $R = \lambda_n$.
:::

::: lean thm:rayleigh
:::

Định lý biến trị riêng lớn nhất thành đáp số của một bài toán cực đại: $\lambda_1$ là năng lượng lớn nhất của một vectơ đơn vị. Trên mặt cầu đơn vị, $R$ chính là năng lượng. @fig:rayleigh-sphere tô màu mặt cầu theo $R$ với $A = \operatorname{diag}(3, 2, 1)$. Các điểm sẫm nhất là $\pm\mathbf{e}_1$ và các điểm nhạt nhất là $\pm\mathbf{e}_3$. Tại $\mathbf{e}_2$, thương không đạt cực đại cũng không đạt cực tiểu: nó tăng khi đi về phía $\mathbf{e}_1$ và giảm khi đi về phía $\mathbf{e}_3$. Trị riêng ở giữa là một giá trị yên ngựa, và @exr:sym-courant-fischer chỉ ra cách đạt tới nó bằng cách kết hợp một phép lấy cực đại với một phép lấy cực tiểu.

::: figure fig:rayleigh-sphere {fig=a1-rayleigh-sphere width=0.5}
Thương Rayleigh $3x^2 + 2y^2 + z^2$ của $A = \operatorname{diag}(3, 2, 1)$ trên mặt cầu đơn vị, giá trị càng lớn thì màu càng sẫm. Thương đạt giá trị lớn nhất tại vectơ riêng $\mathbf{e}_1$, nhỏ nhất tại $\mathbf{e}_3$, và có một điểm yên ngựa tại $\mathbf{e}_2$.
:::

Định lý cho các cận của trị riêng mà không cần biết vectơ riêng nào. Mọi vectơ đều cho một cận dưới của $\lambda_1$ và một cận trên của $\lambda_n$. Với ma trận $K$ của @ex:sym-second-difference, $\mathbf{x} = (1, 1, 1)$ cho $R = (2 + 2 + 2 - 2 - 2)/3 = \tfrac23$, nên $\lambda_3 \le 0.667$, còn giá trị đúng là $2 - \sqrt2 \approx 0.586$. Các phần tử trên đường chéo là các giá trị $R(\mathbf{e}_i) = a_{ii}$, nên mọi phần tử trên đường chéo đều nằm giữa $\lambda_n$ và $\lambda_1$.

Thương này là một ước lượng tốt ngay cả khi xuất phát từ một vectơ thô. Cho $\mathbf{x} = \mathbf{q}_1 + \varepsilon\mathbf{w}$ với $\mathbf{w}$ là một vectơ đơn vị trực giao với $\mathbf{q}_1$. Khi đó $\mathbf{x}^{\mathsf T}A\mathbf{x} = \lambda_1 + \varepsilon^2\mathbf{w}^{\mathsf T}A\mathbf{w}$, vì các số hạng chéo là $2\varepsilon\,\mathbf{w}^{\mathsf T}A\mathbf{q}_1 = 2\varepsilon\lambda_1\,\mathbf{w} \cdot \mathbf{q}_1 = 0$, và $\mathbf{x}^{\mathsf T}\mathbf{x} = 1 + \varepsilon^2$. Vậy
$$ R(\mathbf{x}) - \lambda_1 = \frac{\varepsilon^2\,(R(\mathbf{w}) - \lambda_1)}{1 + \varepsilon^2} . $$
Sai số $\varepsilon$ ở vectơ cho sai số cỡ $\varepsilon^2$ ở trị riêng: một vectơ đúng đến 3 chữ số cho một trị riêng đúng đến khoảng 6 chữ số.

## Phương pháp Jacobi

Năm 1846, Jacobi tính các trị riêng của những ma trận đối xứng nảy sinh từ quỹ đạo các hành tinh, bằng một dãy các phép quay [@jacobi1846]. Mỗi phép quay tác động trong mặt phẳng của hai tọa độ $p < q$ và làm cho phần tử $a_{pq}$ bằng không. Ma trận quay $J$ trùng với ma trận đơn vị trừ ở bốn phần tử,
$$ j_{pp} = j_{qq} = c , \qquad j_{pq} = s , \qquad j_{qp} = -s , \qquad c^2 + s^2 = 1 , $$
và phương pháp thay $A$ bằng $J^{\mathsf T}AJ$, ma trận có cùng các trị riêng và vẫn đối xứng. Phần tử mới ở vị trí $(p, q)$ là $cs(a_{pp} - a_{qq}) + (c^2 - s^2)a_{pq}$. Chia cho $c^2a_{pq}$ và đặt $t = s/c$ và $\tau = (a_{qq} - a_{pp})/(2a_{pq})$. Phần tử này bằng không khi
$$ t^2 + 2\tau t - 1 = 0 , \qquad t = \frac{\operatorname{sign}\tau}{|\tau| + \sqrt{\tau^2 + 1}} , $$ {#eq:jacobi-angle}
nghiệm có độ lớn nhỏ hơn, nghiệm này giữ cho góc quay không quá $45^\circ$. Khi đó $c = 1/\sqrt{t^2 + 1}$ và $s = tc$.

Gọi $\operatorname{off}(A)$ là căn bậc hai của tổng bình phương các phần tử nằm ngoài đường chéo. Một phép quay chỉ thay đổi các hàng và các cột $p$ và $q$. Góc $\begin{bmatrix} a_{pp} & a_{pq} \\ a_{pq} & a_{qq} \end{bmatrix}$ cỡ $2 \times 2$ trở thành ma trận đường chéo với cùng các trị riêng, nên theo @eq:sym-sum-squares, đường chéo của nó nhận thêm $2a_{pq}^2$ trong tổng bình phương. Toàn bộ ma trận giữ nguyên tổng bình phương, cũng theo @eq:sym-sum-squares, vì các trị riêng của nó không đổi. Vậy mỗi phép quay làm $\operatorname{off}(A)^2$ giảm đúng $2a_{pq}^2$. Các phép quay sau làm một số số 0 lại khác không, nhưng $\operatorname{off}(A)$ giảm ở mọi bước, và nó tiến tới 0. Đường chéo tiến tới các trị riêng, và tích các phép quay tiến tới ma trận $Q$ của các vectơ riêng.

::: algorithm alg:jacobi-eigen (Phương pháp Jacobi tuần hoàn)
1. đặt $V = I$
2. khi $\operatorname{off}(A)$ còn lớn hơn ngưỡng sai số
3. | với mỗi cặp $p < q$, lần lượt theo từng hàng
4. | | nếu $a_{pq} \neq 0$, tìm $c$ và $s$ theo @eq:jacobi-angle
5. | | thay $A$ bằng $J^{\mathsf T}AJ$ và $V$ bằng $VJ$
6. trả về đường chéo của $A$ và $V$
:::

Một lượt đi qua mọi cặp là một [vòng quét]{.idx}. Phép quay viết bằng Go thay đổi hai cột rồi hai hàng của $A$ và hai cột của $V$, mà không lập ma trận $J$. Việc này tốn khoảng $12n$ phép nhân.

```go file=examples/A1/jacobi/jacobi.go region=rotation
if a[p][q] == 0 {
    return
}
theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1)) // tan of the angle
if theta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
s := t * c
for k := range a { // columns p and q of a J
    akp, akq := a[k][p], a[k][q]
    a[k][p], a[k][q] = c*akp-s*akq, s*akp+c*akq
}
for k := range a { // rows p and q of J^T (a J)
    apk, aqk := a[p][k], a[q][k]
    a[p][k], a[q][k] = c*apk-s*aqk, s*apk+c*aqk
}
a[p][q], a[q][p] = 0, 0 // zero in exact arithmetic
for k := range v {      // the eigenvectors collect the rotations
    vkp, vkq := v[k][p], v[k][q]
    v[k][p], v[k][q] = c*vkp-s*vkq, s*vkp+c*vkq
}
```

Các vòng quét lặp lại cho đến khi phần nằm ngoài đường chéo là không đáng kể so với độ lớn của ma trận:

```go file=examples/A1/jacobi/jacobi.go region=sweep
n := len(a0)
a := clone(a0)
v = make(Matrix, n)
for i := range v {
    v[i] = make([]float64, n)
    v[i][i] = 1
}
size := 0.0
for i := range a {
    for j := range a[i] {
        size += a[i][j] * a[i][j]
    }
}
size = math.Sqrt(size)
for sweeps = 0; sweeps < 30 && Off(a) > tol*size; sweeps++ {
    for p := 0; p < n-1; p++ { // one sweep: every pair p < q once
        for q := p + 1; q < n; q++ {
            rotate(a, v, p, q)
        }
    }
}
vals = make([]float64, n)
for i := range vals {
    vals[i] = a[i][i]
}
return vals, v, sweeps
```

@fig:jacobi-sweeps theo dõi $\operatorname{off}(A)$ với hai ma trận ngẫu nhiên. Các vòng quét đầu tiến chậm. Sau đó độ lớn giảm nhanh: một khi các phần tử ngoài đường chéo đã nhỏ, mỗi vòng quét gần như bình phương độ lớn của chúng, nên số chữ số đúng tăng gấp đôi sau mỗi vòng quét. Các phép kiểm thử của gói kiểm tra $A = V\Lambda V^{\mathsf T}$ và $V^{\mathsf T}V = I$ với một ma trận đối xứng ngẫu nhiên cấp 50, ma trận này cần 8 vòng quét để đưa $\operatorname{off}(A)$ xuống dưới $10^{-15}$ lần độ lớn của $A$.

::: figure fig:jacobi-sweeps {fig=a1-jacobi-sweeps width=0.8}
$\log_{10}$ của $\operatorname{off}(A)/\operatorname{off}(A_0)$ sau mỗi vòng quét của phương pháp Jacobi tuần hoàn, với các ma trận đối xứng ngẫu nhiên cấp 10 (nét đứt) và cấp 50 (nét liền). Sau điểm cuối cùng, giá trị tính được đúng bằng 0, được đánh dấu bằng các mũi tên chấm chấm: các phần tử còn lại ngoài đường chéo đã mất đi khi làm tròn.
:::

Một vòng quét có khoảng $n^2/2$ phép quay và tốn khoảng $6n^3$ phép nhân, và một ma trận cần từ 6 đến 10 vòng quét. Các chương trình cho ma trận lớn dùng một phương pháp nhanh hơn: trước hết chúng đưa $A$ về một ma trận ba đường chéo bằng các bước trực giao, rồi chạy thuật toán QR trên ma trận đó [@trefethenbau1997, Lectures 26 to 29]. Phương pháp Jacobi vẫn được dùng vì nó lập trình ngắn gọn và chạy song song tốt: các phép quay trên những cặp tọa độ rời nhau có thể chạy cùng lúc.

::: check chk:sym-rayleigh
1. Tính $R(\mathbf{x})$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ tại $\mathbf{x} = (1, 0)$, $(1, 1)$ và $(1, -1)$. Những giá trị nào là trị riêng?
2. Dùng $\mathbf{x} = (1, 1, 1)$ để tìm một cận dưới cho trị riêng lớn nhất của ma trận trong @ex:sym-three-eigen. Cận này có chặt không?
3. Áp dụng một phép quay Jacobi cho $\begin{bmatrix} 3 & 2 \\ 2 & 0 \end{bmatrix}$. Không tính $c$ và $s$, hãy cho biết kết quả là gì.
:::

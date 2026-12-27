---
title: "Dạng chuẩn của một ellipsoid"
source: content/G16-symplectic-geometry/01-linear-algebra/07-slin-williamson.md
source_hash: "54fdf334"
translator: agent
reviewed_by: ""
---

Các ánh xạ trực giao đưa một dạng toàn phương xác định dương về một tổng các bình phương, và các bán trục của ellipsoid của nó là các bất biến. Với các ánh xạ symplectic, các bất biến là diện tích, không phải độ dài.

## Diện tích thay cho bán trục

::: theorem thm:slin-williamson (Williamson) {lean="none: planned for the Lean file of this chapter"}
Cho $Q$ là một dạng toàn phương xác định dương trên $\mathbb{R}^{2n}$. Có một ma trận $P \in \operatorname{Sp}(2n)$ và các số $0 < r_1 \le \dots \le r_n$ với
$$ Q(Pz) = \sum_{j=1}^n \frac{|z_j|^2}{r_j^2} , \qquad |z_j|^2 = q_j^2 + p_j^2 . $$ {#eq:slin-williamson}
Các số $r_j$ là duy nhất. Nếu $Q(z) = \langle Sz, z \rangle$, thì các trị riêng của $J_0S$ là $\pm i/r_j^2$.
:::

::: proof
Cho $S$ là ma trận đối xứng của $Q$, và cho $B = S^{1/2}J_0S^{1/2}$. Ma trận này phản đối xứng và khả nghịch. Một trị riêng của một ma trận phản đối xứng có phần thực $0$, nên $B$ không có trị riêng thực. Theo @cor:spec-real-normal-form, có một cơ sở trực chuẩn $x_1, \dots, x_n, y_1, \dots, y_n$ và các số $d_1 \ge \dots \ge d_n > 0$ với $Bx_j = d_jy_j$ và $By_j = -d_jx_j$. Cho $R$ là ma trận trực giao có các cột này, và cho $D = \operatorname{diag}(d_1, \dots, d_n, d_1, \dots, d_n)$. Khi đó $R^{\mathsf T}BR = DJ_0 = J_0D$. Đặt
$$ P = S^{-1/2}RD^{1/2} . $$ {#eq:slin-williamson-map}
Ta được $P^{\mathsf T}SP = D^{1/2}R^{\mathsf T}RD^{1/2} = D$, chính là @eq:slin-williamson với $r_j^2 = 1/d_j$. Hơn nữa $B^{-1} = -S^{-1/2}J_0S^{-1/2}$, và do đó
$$ P^{\mathsf T}J_0P = -D^{1/2}(R^{\mathsf T}BR)^{-1}D^{1/2} = -D^{1/2}(DJ_0)^{-1}D^{1/2} = J_0 . $$
Vậy $P$ là symplectic.

Bây giờ cho $P$ là một ma trận symplectic bất kỳ với $P^{\mathsf T}SP = D$ có dạng như trên. Theo @eq:slin-matrix-tests, $J_0P^{\mathsf T} = P^{-1}J_0$, nên $J_0D = P^{-1}(J_0S)P$. Ma trận $J_0D$ có các trị riêng $\pm id_j$, và $J_0S$ có cùng các trị riêng đó. Vậy $Q$ xác định các $d_j$ cùng với bội của chúng.
:::

Vế phải của @eq:slin-williamson là **dạng chuẩn Williamson** của $Q$. Tập $E = \{ Q < 1 \}$ là một ellipsoid mở. Trong các tọa độ mới, nó là $E(\pi r_1^2, \dots, \pi r_n^2)$, trong đó
$$ E(a_1, \dots, a_n) = \Bigl\{ z \in \mathbb{C}^n : \sum_{j=1}^n \frac{\pi|z_j|^2}{a_j} < 1 \Bigr\} . $$ {#eq:slin-ellipsoid}
Số $a_j = \pi r_j^2$ là diện tích của đĩa mà ellipsoid này cắt ra trên mặt phẳng của $z_j$. Dòng của $Q$ quay mặt phẳng của $z_j$ theo $z_j \mapsto e^{-2it/r_j^2}z_j$, với chu kỳ $\pi r_j^2$. Vậy các diện tích là các chu kỳ của các dao động chuẩn.

::: example ex:slin-half-axes (Các bán trục 1, 2, 3, 4)
Cho $Q = \sum_j (q_j^2/s_j^2 + p_j^2/t_j^2)$, nên ellipsoid có các bán trục $s_j$ và $t_j$ dọc theo các tọa độ. Ánh xạ $q_j \mapsto \sqrt{s_j/t_j}\,q_j$, $p_j \mapsto \sqrt{t_j/s_j}\,p_j$ là symplectic và cho $Q = \sum_j |z_j|^2/(s_jt_j)$. Vậy $r_j^2 = s_jt_j$. Trong $\mathbb{R}^4$ lấy các bán trục $1, 2, 3, 4$. Nếu $1$ và $2$ thuộc cặp thứ nhất còn $3$ và $4$ thuộc cặp thứ hai, thì $r_1^2 = 2$ và $r_2^2 = 12$. Với các cặp $(1, 3)$ và $(2, 4)$, chúng là $3$ và $8$. Một ánh xạ trực giao biến một trong hai ellipsoid này thành ellipsoid kia, nhưng không ánh xạ tuyến tính symplectic nào làm được điều đó.
:::

::: example ex:slin-tilted (Một dạng có số hạng hỗn hợp)
Cho $Q = 2q_1^2 + 2q_1q_2 + 2q_2^2 + p_1^2 + p_2^2$. Ma trận $K = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ của phần theo $q$ có các trị riêng $3$ và $1$. Phép quay $45$ độ, dùng đồng thời cho $q$ và cho $p$, thuộc $U(2)$. Nó cho $3q_1^2 + p_1^2 + q_2^2 + p_2^2$. Vậy các bán trục của cặp thứ nhất là $1/\sqrt3$ và $1$, và $r_1^2 = 1/\sqrt3 = .577$ và $r_2^2 = 1$. @fig:slin-williamson cho thấy các thiết diện của ellipsoid này. Thiết diện với mặt phẳng của $q_1$ và $p_1$ có diện tích $\pi/\sqrt2 = 2.221$, không bằng $\pi r_1^2 = 1.814$ mà cũng không bằng $\pi r_2^2 = 3.142$.
:::

::: figure fig:slin-williamson {fig=g16-slin-williamson width=1.0}
Các thiết diện của ellipsoid $2q_1^2 + 2q_1q_2 + 2q_2^2 + p_1^2 + p_2^2 < 1$ qua tâm của nó. (a) Mặt phẳng của $q_1$ và $q_2$: các trục của hình elip không phải là các trục tọa độ. (b) Mặt phẳng của $q_1$ và $p_1$. (c), (d) Sau một ánh xạ symplectic đưa về dạng chuẩn, các thiết diện với các mặt phẳng của $z_1$ và $z_2$ là các đĩa có diện tích $\pi r_1^2$ và $\pi r_2^2$.
:::

Chương trình tìm các $r_j$ từ các trị riêng của ma trận đối xứng $-B^2 = B^{\mathsf T}B$. Chúng là các số $1/r_j^4$, mỗi số hai lần.

```go file=examples/G16/linear/linear.go region=williamson
// Williamson returns the numbers r_1^2 <= ... <= r_n^2 of the form
// Q(z) = <Sz, z>. The areas of the normal form are pi r_j^2.
func Williamson(s Mat) []float64 {
    root := Power(s, 0.5)
    b := Mul(root, J0(len(s)/2), root)
    m, _ := Eigen(Mul(T(b), b))
    sort.Sort(sort.Reverse(sort.Float64Slice(m)))
    var r2 []float64
    for j := 0; j < len(m); j += 2 {
        r2 = append(r2, 1/math.Sqrt(m[j]))
    }
    return r2
}
```

## Các số này tăng theo ellipsoid

::: corollary cor:slin-williamson-monotone (Các diện tích đơn điệu) {lean="none: rests on the theorem of Williamson"}
Cho $Q$ và $Q'$ là các dạng toàn phương xác định dương trên $\mathbb{R}^{2n}$ với $\{ Q < 1 \} \subseteq \{ Q' < 1 \}$. Khi đó $r_j \le r_j'$ với mỗi $j$.
:::

::: proof
Bao hàm thức này có nghĩa là $Q' \le Q$, vì cả hai dạng tỉ lệ theo bình phương. Mở rộng $Q$ lên $\mathbb{C}^{2n}$ bằng $Q(x + iy) = Q(x) + Q(y)$, và mở rộng $Q'$ theo cùng cách. Cho $h(y) = \langle iJ_0y, y \rangle$ là dạng Hermite của ma trận Hermite $iJ_0$. Ma trận $T = S^{-1/2}(iJ_0)S^{-1/2} = -iB^{-1}$ là Hermite và có các trị riêng $\pm r_j^2$. Vậy trị riêng thứ $k \le n$ của nó theo thứ tự giảm dần là $r_{n+1-k}^2$. Trong @thm:man-courant-fischer ta đặt $x = S^{1/2}y$. Khi đó $\langle Tx, x \rangle = h(y)$ và $|x|^2 = Q(y)$, nên
$$ r_{n+1-k}^2 = \max_{\dim X = k}\ \min_{0 \ne y \in X}\ \frac{h(y)}{Q(y)} , \qquad 1 \le k \le n , $$ {#eq:slin-minimax}
trong đó $X$ chạy trên các không gian con phức của $\mathbb{C}^{2n}$. Lấy một $X$ mà tại đó giá trị lớn nhất ứng với $Q$ đạt được. Giá trị này dương, nên $h > 0$ trên $X$ bỏ đi $0$. Ở đó $h/Q \le h/Q'$. Vậy giá trị nhỏ nhất ứng với $Q'$ trên $X$ này ít nhất là $r_{n+1-k}^2$, và giá trị lớn nhất ứng với $Q'$ cũng vậy.
:::

Nếu $Q$ không xác định dấu, các trị riêng của $J_0S$ đi theo các nhóm $\lambda, -\lambda, \bar\lambda, -\bar\lambda$, và $J_0S$ không nhất thiết chéo hóa được. Williamson [@williamson1936] đã tìm ra các dạng chuẩn của mọi hàm Hamilton toàn phương thực. Điều này được phát biểu mà không chứng minh, và ta không dùng đến nó.

::: check chk:slin-williamson
1. Tìm $r_1$ của $Q = q^2 + 9p^2$ trên $\mathbb{R}^2$, và một ma trận symplectic $P$ cho dạng chuẩn.
2. Trong các số $r_1$, $r_2$, $r_1r_2$ của một ellipsoid trong $\mathbb{R}^4$, bạn đọc được số nào từ thể tích $\frac12\pi^2r_1^2r_2^2$ của nó?
3. Một ellipsoid $E \subset \mathbb{R}^4$ nằm trong hình cầu $B^4(2)$ và chứa $B^4(1)$. Bạn biết gì về $r_1$ và $r_2$?
:::

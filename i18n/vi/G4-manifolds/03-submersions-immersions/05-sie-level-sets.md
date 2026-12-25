---
title: Giá trị chính quy và tập mức
source: content/G4-manifolds/03-submersions-immersions/05-sie-level-sets.md
source_hash: "ae03eb25"
translator: agent
reviewed_by: ""
---

N2 đã chứng minh rằng một tập mức $\mathbf{G} = \mathbf{c}$ của một ánh xạ trơn trên $\mathbb{R}^m$ là một mặt trơn gần mỗi điểm chính quy (@def:regular-value, @prop:tangent-space-kernel). Mục này chứng minh điều tương tự cho các ánh xạ trơn giữa các đa tạp, với kết luận rằng tập mức là một đa tạp con nhúng. Đây là nguồn ví dụ chính: các mặt cầu, các nhóm trực giao và nhóm tuyến tính đặc biệt đều suy ra từ nó chỉ trong vài dòng.

## Điểm tới hạn và giá trị chính quy

::: definition def:sie-critical-point (Điểm tới hạn và giá trị tới hạn)
Cho $F \colon M \to N$ là một ánh xạ trơn. Một điểm $p \in M$ là một **điểm tới hạn của ánh xạ trơn** $F$ khi $dF_p \colon T_pM \to T_{F(p)}N$ không là toàn ánh, và là một điểm chính quy của $F$ khi $dF_p$ là toàn ánh. Một điểm $c \in N$ là một **giá trị tới hạn của ánh xạ trơn** $F$ khi tập mức $F^{-1}(c)$ chứa một điểm tới hạn.
:::

::: lean def:sie-critical-point
:::

::: definition def:sie-regular-value (Giá trị chính quy)
Một điểm $c \in N$ là một **giá trị chính quy của ánh xạ trơn** $F \colon M \to N$ khi mỗi điểm của $F^{-1}(c)$ là một điểm chính quy của $F$. Tập mức $F^{-1}(c)$ của một giá trị chính quy là một **tập mức chính quy**.
:::

::: lean def:sie-regular-value
:::

Vậy $F$ là một phép ngập khi và chỉ khi mỗi điểm của $M$ là một điểm chính quy. Một điểm $c$ nằm ngoài ảnh $F(M)$ là một giá trị chính quy, vì điều kiện đặt lên $F^{-1}(c) = \varnothing$ không đòi hỏi gì. Nếu $\dim M < \dim N$ thì không có $dF_p$ nào là toàn ánh, nên mỗi điểm của $M$ là điểm tới hạn, và các giá trị chính quy là các điểm nằm ngoài $F(M)$. Với một hàm $f \colon M \to \mathbb{R}$, điểm $p$ là điểm tới hạn khi và chỉ khi $df_p = 0$, vì một ánh xạ tuyến tính vào $\mathbb{R}$ là toàn ánh trừ khi nó bằng không. Trên mặt xuyến của @ex:sie-torus-height, hàm độ cao có bốn điểm tới hạn, và các giá trị tới hạn của nó là $3, 1, -1, -3$.

## Định lý tập mức chính quy

::: theorem thm:sie-regular-level-set (Tập mức chính quy) {lean="none: chứng minh cần định lý hàm ngược cho đa tạp, mà Mathlib không có"}
Cho $F \colon M \to N$ là một ánh xạ trơn, với $m = \dim M$ và $n = \dim N$, và cho $c \in N$ là một giá trị chính quy của $F$ với $F^{-1}(c) \ne \varnothing$. Khi đó $S = F^{-1}(c)$ là một đa tạp con nhúng đóng của $M$ có số chiều $m - n$, và với mỗi $p \in S$
$$ T_pS = \ker dF_p . $$ {#eq:sie-kernel}
:::

::: proof
Tập $S$ đóng, vì nó là nghịch ảnh của một điểm qua một ánh xạ liên tục.

Cho $W$ là tập các điểm chính quy của $F$, tức là nơi hạng của $F$ bằng $n$. Tập này mở: theo @prop:sie-rank-semicontinuous, hạng ít nhất bằng $n$ gần mỗi điểm của $W$, và hạng không vượt quá $n$. Vậy $F|_W$ là một phép ngập, và $S \subseteq W$. Lấy $p \in S$. Theo @cor:sie-local-forms, có các bản đồ $(U, \varphi)$ tại $p$ và $(V, \psi)$ tại $c$, với $U \subseteq W$ và $F(U) \subseteq V$, trong đó $\psi \circ F \circ \varphi^{-1}(x^1, \dots, x^m) = (x^1, \dots, x^n)$. Sau khi trừ hằng số $\psi(c)$ khỏi $\psi$ và trừ điểm $(\psi(c), \mathbf{0})$ khỏi $\varphi$, ta có thể giả sử $\psi(c) = \mathbf{0}$. Khi đó
$$ \varphi(U \cap S) = \{ \mathbf{x} \in \varphi(U) : x^1 = \dots = x^n = 0 \} . $$
Sau khi chuyển $n$ tọa độ đầu tiên xuống cuối, đây là một bản đồ lát cắt cho $S$ có số chiều $m - n$. Theo @thm:sie-slice-chart, $S$ là một đa tạp con nhúng có số chiều $m - n$.

Ánh xạ $F \circ \iota \colon S \to N$ là hằng, nên theo quy tắc dây chuyền $dF_p \circ d\iota_p = 0$, và $T_pS \subseteq \ker dF_p$. Ánh xạ $dF_p$ là toàn ánh lên $T_cN$, không gian có số chiều $n$, nên hạt nhân của nó có số chiều $m - n = \dim T_pS$. Vậy hai không gian bằng nhau.
:::

Chứng minh chỉ dùng các điểm chính quy gần $S$. Vậy kết luận vẫn đúng nếu ta thay $F^{-1}(c)$ bằng giao của nó với một tập mở mà trên đó mỗi điểm của tập mức đều chính quy.

Mặt cầu là ví dụ đầu tiên. Hàm $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$ trên $\mathbb{R}^{n+1}$ có vi phân $df_{\mathbf{x}}(\mathbf{v}) = 2\, \mathbf{x} \cdot \mathbf{v}$, là toàn ánh lên $\mathbb{R}$ khi $\mathbf{x} \ne \mathbf{0}$. Vậy $1$ là một giá trị chính quy, và $S^n = f^{-1}(1)$ là một đa tạp con nhúng đóng có số chiều $n$ với $T_{\mathbf{p}} S^n = \mathbf{p}^\perp$. Theo @thm:sie-slice-chart chỉ có một cấu trúc như vậy, nên nó là cấu trúc của @thm:smf-sphere, như @sec:sie-submanifolds cũng đã chỉ ra bằng đồ thị.

## Một mặt nón

Cho $g(x, y, z) = x^2 + y^2 - z^2$ trên $\mathbb{R}^3$. Vi phân của nó có ma trận $(2x, 2y, -2z)$, chỉ bằng không tại gốc tọa độ. Vậy điểm tới hạn duy nhất là $\mathbf{0}$, và giá trị tới hạn duy nhất là $g(\mathbf{0}) = 0$. @fig:sie-level-sets vẽ ba tập mức.

::: figure fig:sie-level-sets {fig=g4-sie-level-sets width=1.0}
Các tập mức của $g(x, y, z) = x^2 + y^2 - z^2$. (a) Tập mức chính quy $g = 1$, một hyperboloid một tầng. (b) Tập mức chính quy $g = -1$, một hyperboloid hai tầng. (c) Tập mức $g = 0$ của giá trị tới hạn, một mặt nón kép, với điểm tới hạn ở đỉnh.
:::

Với $c \ne 0$, tập mức $g^{-1}(c)$ là một mặt nhúng, theo @thm:sie-regular-level-set. Mặt nón $C = g^{-1}(0)$ không là một đa tạp con nhúng với bất kỳ số chiều nào gần $\mathbf{0}$. Giả sử nó là một đa tạp con nhúng có số chiều $k$. Với mỗi góc $u$, đường thẳng $t \mapsto t(\cos u, \sin u, 1)$ là một đường cong trơn trong $\mathbb{R}^3$ có giá trị trong $C$. Theo @prop:sie-tangent-subspace, vận tốc $(\cos u, \sin u, 1)$ của nó nằm trong $T_{\mathbf{0}}C$. Các vectơ này sinh ra $\mathbb{R}^3$, nên $k = 3$. Một đa tạp con nhúng có đối chiều $0$ là một tập mở, vì trong một bản đồ lát cắt nó lấp đầy miền bản đồ. Nhưng $C$ không chứa quả cầu mở nào. Vậy $C$ không là một đa tạp con nhúng.

Định lý cho một điều kiện đủ, không phải một điều kiện cần. Hàm $h(x, y) = y^2$ trên $\mathbb{R}^2$ có giá trị tới hạn $0$, và mỗi điểm của $h^{-1}(0)$ là điểm tới hạn, nhưng $h^{-1}(0)$ là trục $x$, một đa tạp con nhúng.

## Các nhóm ma trận

Cho $M(n, \mathbb{R})$ là không gian các ma trận thực cỡ $n \times n$, một không gian vectơ có số chiều $n^2$, và $\mathrm{Sym}(n)$ là không gian con các ma trận đối xứng, có số chiều $n(n+1)/2$. Nhóm trực giao $O(n)$ là tập các ma trận $A$ với $A^{\mathsf{T}} A = I$.

::: proposition prop:sie-orthogonal-group (Nhóm trực giao) {lean="none: chứng minh cần định lý tập mức chính quy, mà thư viện này chưa phát biểu"}
Nhóm trực giao $O(n)$ là một đa tạp con nhúng compact của $M(n, \mathbb{R})$ có số chiều $n(n-1)/2$. Không gian tiếp xúc của nó tại $I$ là không gian các ma trận phản đối xứng, $T_I O(n) = \{ B : B^{\mathsf{T}} = -B \}$.
:::

::: proof
Cho $F \colon M(n, \mathbb{R}) \to \mathrm{Sym}(n)$, $F(A) = A^{\mathsf{T}} A$. Các giá trị của nó là ma trận đối xứng, và $O(n) = F^{-1}(I)$. Với một ma trận $B$,
$$ dF_A(B) = \frac{d}{dt}\Big|_{t=0} (A + tB)^{\mathsf{T}} (A + tB) = B^{\mathsf{T}} A + A^{\mathsf{T}} B . $$
Cho $A \in O(n)$ và $C \in \mathrm{Sym}(n)$, và đặt $B = AC/2$. Khi đó $B^{\mathsf{T}} A + A^{\mathsf{T}} B = C^{\mathsf{T}} A^{\mathsf{T}} A/2 + A^{\mathsf{T}} A C/2 = C$. Vậy $dF_A$ là toàn ánh, và $I$ là một giá trị chính quy của $F$. Theo @thm:sie-regular-level-set, $O(n)$ là một đa tạp con nhúng đóng có số chiều $n^2 - n(n+1)/2 = n(n-1)/2$, và $T_I O(n) = \ker dF_I = \{ B : B^{\mathsf{T}} + B = 0 \}$. Các cột của $A \in O(n)$ là vectơ đơn vị, nên các phần tử của $A$ nằm trong $[-1, 1]$, và $O(n)$ bị chặn. Là tập đóng và bị chặn trong $\mathbb{R}^{n^2}$, nó compact.
:::

Với $n = 2$, số chiều bằng $1$. Các ma trận của $O(2)$ là các phép quay $\begin{pmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{pmatrix}$ và các phép phản xạ $\begin{pmatrix} \cos t & \sin t \\ \sin t & -\cos t \end{pmatrix}$, tạo thành hai đường tròn. Vectơ tiếp xúc tại $I$ của đường cong các phép quay là $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, một ma trận phản đối xứng. @fig:sie-orthogonal vẽ chúng.

::: figure fig:sie-orthogonal {fig=g4-sie-orthogonal width=1.0}
Nhóm trực giao $O(2)$. (a) Ảnh của nó qua $A \mapsto (a_{11}, a_{21}, \det A)$: các phép quay tạo thành đường tròn ở độ cao $1$ và các phép phản xạ tạo thành đường tròn ở độ cao $-1$, cùng với ma trận đơn vị $I$ và vectơ tiếp xúc phản đối xứng của nó. (b) Một ma trận của $O(2)$ gồm một cột thứ nhất đơn vị $\mathbf{a}_1$ và, làm cột thứ hai, một trong hai vectơ đơn vị trực giao với cột đó.
:::

Định thức của một ma trận trong $O(n)$ bằng $\pm 1$. Vậy nhóm trực giao đặc biệt $SO(n) = \{ A \in O(n) : \det A = 1 \}$ vừa mở vừa đóng trong $O(n)$, và nó là một đa tạp con nhúng của $M(n, \mathbb{R})$ có cùng số chiều, với cùng không gian tiếp xúc tại $I$.

::: proposition prop:sie-so3 (Hai cấu trúc trên nhóm các phép quay trùng nhau) {lean="none: phát biểu dùng tập bản đồ Cayley của nhóm các phép quay, mà thư viện này chưa định nghĩa"}
Cấu trúc trơn của $SO(3)$ cho bởi các bản đồ Cayley của @thm:smf-so3 là cấu trúc của một đa tạp con nhúng của $M(3, \mathbb{R}) = \mathbb{R}^9$. Vậy nó trùng với cấu trúc từ @prop:sie-orthogonal-group, có số chiều $3$.
:::

::: proof
Ánh xạ ngược của bản đồ Cayley, $\mathbf{w} \mapsto (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1}$, trơn khi xem là ánh xạ vào $\mathbb{R}^9$. Bản thân bản đồ, $A \mapsto (I - A)(I + A)^{-1}$ hợp với ánh xạ từ các ma trận phản đối xứng vào $\mathbb{R}^3$, là thu hẹp của một ánh xạ trơn trên tập mở $\{ \det(I + A) \ne 0 \}$ của $M(3, \mathbb{R})$. Điều tương tự đúng cho các bản đồ $c_B(A) = c(B^{-1}A)$. Vậy các bản đồ Cayley thỏa mãn các điều kiện của @prop:tgt-level-set, và $d\iota_A$ là đơn ánh tại mỗi $A$. Tôpô của Chương 1 là tôpô con, nên phép bao hàm là một phép nhúng trơn. Theo tính duy nhất trong @thm:sie-slice-chart, hai cấu trúc bằng nhau.
:::

Nhóm tuyến tính đặc biệt $SL(n, \mathbb{R}) = \{ A : \det A = 1 \}$ là một tập mức chính quy khác. Hàm $\det$ thuần nhất bậc $n$, nên $\det\big( (1 + t)A \big) = (1 + t)^n \det A$, và $d\det_A(A) = n \det A$. Khi $\det A = 1$ giá trị này bằng $n \ne 0$, nên $d\det_A$ là toàn ánh lên $\mathbb{R}$. Vậy $SL(n, \mathbb{R})$ là một đa tạp con nhúng đóng có số chiều $n^2 - 1$. Khai triển $\det(I + tB) = 1 + t \operatorname{tr} B + O(t^2)$ cho $d\det_I(B) = \operatorname{tr} B$, nên $T_I SL(n, \mathbb{R})$ là không gian các ma trận có vết bằng $0$.

Cách làm này cũng dùng được cho nhóm bảo toàn dạng $x^2 + y^2 - z^2$ của mặt nón ở trên. Cho $J = \operatorname{diag}(1, 1, -1)$ và $O(2, 1) = \{ A \in M(3, \mathbb{R}) : A^{\mathsf{T}} J A = J \}$.

::: proposition prop:sie-lorentz (Một nhóm của mặt nón) {lean="none: chứng minh cần định lý tập mức chính quy, mà thư viện này chưa phát biểu"}
Nhóm $O(2, 1)$ là một đa tạp con nhúng đóng của $M(3, \mathbb{R})$ có số chiều $3$, và nó không compact. Tập $O^+(2, 1)$ gồm các ma trận của nó có $a_{33} \ge 1$ vừa mở vừa đóng trong $O(2, 1)$.
:::

::: proof
Cho $F(A) = A^{\mathsf{T}} J A$, từ $M(3, \mathbb{R})$ vào $\mathrm{Sym}(3)$. Khi đó $dF_A(B) = B^{\mathsf{T}} J A + A^{\mathsf{T}} J B$. Với $A \in O(2, 1)$ và $C \in \mathrm{Sym}(3)$, đặt $B = AJC/2$. Vì $J^2 = I$ và $A^{\mathsf{T}} J A = J$,
$$ B^{\mathsf{T}} J A + A^{\mathsf{T}} J B = \tfrac12 C J A^{\mathsf{T}} J A + \tfrac12 A^{\mathsf{T}} J A J C = \tfrac12 C J^2 + \tfrac12 J^2 C = C . $$
Vậy $J$ là một giá trị chính quy của $F$, và $O(2, 1) = F^{-1}(J)$ có số chiều $9 - 6 = 3$. Không gian tiếp xúc của nó tại $I$ là hạt nhân của $dF_I$, tức là không gian các ma trận $B$ với $B^{\mathsf{T}} J + J B = 0$. Các ma trận
$$ \begin{pmatrix} \cosh s & 0 & \sinh s \\ 0 & 1 & 0 \\ \sinh s & 0 & \cosh s \end{pmatrix} $$
nằm trong $O(2, 1)$ với mọi $s$, nên nhóm này không bị chặn. Cột thứ ba của $A \in O(2, 1)$ thỏa mãn $a_{13}^2 + a_{23}^2 - a_{33}^2 = -1$, nên $a_{33}^2 \ge 1$. Vậy $O(2, 1)$ là hợp của hai tập đóng $\{ a_{33} \ge 1 \}$ và $\{ a_{33} \le -1 \}$, hai tập này rời nhau, và mỗi tập mở trong $O(2, 1)$.
:::

Các ma trận của $O(2, 1)$ biến mỗi tập mức $g = c$ của @fig:sie-level-sets thành chính nó, và $O^+(2, 1)$ giữ nguyên mỗi tầng của $g = -1$. Nhóm này giữ nguyên dạng $x^2 + y^2 - z^2$ trên $\mathbb{R}^3$, và G2 nghiên cứu nó với tư cách nhóm Lorentz của dạng đó.

## Tính hạng

Máy tính tìm hạng của $dF_p$ từ ma trận Jacobi trong bản đồ. Hạng của một ma trận tính bằng số học dấu phẩy động không phải là một số nguyên được xác định tốt, vì sai số làm tròn biến một ma trận hạng $1$ thành một ma trận hạng $2$. Các giá trị kỳ dị đo khoảng cách từ một ma trận đến các ma trận có mỗi hạng nhỏ hơn, nên ta đếm các giá trị kỳ dị lớn hơn một ngưỡng sai số.

::: algorithm alg:sie-rank (Hạng số của một ánh xạ trơn)
Đầu vào: một ánh xạ trơn $F$ trong tọa độ, một điểm $\mathbf{x}$, một bước $h$ và một ngưỡng sai số $\tau$.

1. Tính ma trận Jacobi $A$ của $F$ tại $\mathbf{x}$ bằng sai phân trung tâm, như trong @alg:tgt-pushforward.
2. Tính các trị riêng của $A^{\mathsf{T}} A$ bằng phương pháp Jacobi tuần hoàn, và lấy căn bậc hai của chúng $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, các giá trị kỳ dị của $A$.
3. Đếm các $\sigma_i$ có $\sigma_i > \tau \max(\sigma_1, 1)$.

Đầu ra: số đếm được, tức là hạng số của $F$ tại $\mathbf{x}$.
:::

```go file=examples/G4/rank/rank.go region=rank
// Rank returns the numerical rank of a: the number of its singular values above tol times the larger of 1 and the
// largest singular value.
func Rank(a [][]float64, tol float64) int {
    sv := SingularValues(a)
    r := 0
    for _, s := range sv {
        if s > tol*math.Max(sv[0], 1) {
            r++
        }
    }
    return r
}

// RankAt returns the numerical rank of the Jacobian matrix of f at x, by central differences with the step h.
func RankAt(f tangent.Map, x []float64, h, tol float64) int {
    return Rank(tangent.Jacobian(f, x, h), tol)
}
```

Các phép thử kiểm tra ánh xạ $(x, y) \mapsto (x^2, y)$ của @chk:sie-rank: hạng số của nó bằng $2$ tại $(0.5, 1)$ và bằng $1$ tại $(0, 1)$. Hàm `Critical` của cùng gói quét một lưới trên hình vuông các góc để tìm các điểm có gradient nhỏ nhất, rồi làm chính xác chúng bằng phương pháp Newton. Với hàm độ cao trên mặt xuyến của @ex:sie-torus-height, nó tìm được bốn điểm tới hạn $(\pm\pi/2, 0)$ và $(\pm\pi/2, -\pi)$, với các giá trị tới hạn $-3, -1, 1, 3$. Mỗi giá trị khác trong $(-3, 3)$ là chính quy, và tập mức của nó trên mặt xuyến là một đa tạp con nhúng compact có số chiều $1$.

::: check chk:sie-level-sets
1. $0$ có phải là một giá trị chính quy của $f(x, y) = x^2 - y^2$ không? Còn $1$ thì sao?
2. Số chiều của $O(4)$ là bao nhiêu? Của $SL(3, \mathbb{R})$ là bao nhiêu?
3. Từ @eq:sie-kernel, hãy chứng minh rằng $T_{\mathbf{p}} S^2 = \mathbf{p}^\perp$.
:::

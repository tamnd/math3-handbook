---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/02-maschke/solutions.md
source_hash: "ec7ab8b0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:msk-opening
1. Có. Ở đây $s\pi s^{-1}(x, y) = s\pi(y, x) = (x, x)$, nên $\bar{\pi}(x, y) = \left(\tfrac{x + y}{2}, \tfrac{x + y}{2}\right)$, cùng ánh xạ như trước.
2. Nó bằng $0$ trên $W$. Mỗi liên hợp $A^j\pi A^{-j}$ là ánh xạ đồng nhất trên đường thẳng bất biến $W$, nên tổng bằng $3 \cdot \mathrm{id} = 0$ trên $W$ trong $\mathbb{F}_3$.
3. Có. Nó có bậc $1$, nên nó bất khả quy, và nó là một tổng trực tiếp với một hạng tử.
:::

::: answer chk:msk-maschke
1. Hai lần: $\rho(g)$ chuyển $W$ vào $W$, nên ảnh của $\bar{\pi}$ nằm trong $W$; và $\rho(g)^{-1}w \in W$, nên $\pi$ giữ nguyên nó và $\bar{\pi}w = w$.
2. Có, vì $2 \nmid 3$. Phần bù là mặt phẳng $x_1 + x_2 + x_3 = 0$. Nó bất biến dưới phép dịch, và nó không chứa $(1, 1, 1)$, vì $1 + 1 + 1 = 1$ trong $\mathbb{F}_2$.
3. $N^2 = 6N = 0$, vì $6 = 0$ trong $\mathbb{F}_3$. Do $hN = N$ với mọi $h$, đường thẳng $kN$ là biểu diễn tầm thường.
:::

::: answer chk:msk-averaging
1. $\rho(e) = \frac{1}{6}\sum_g \operatorname{sgn}(g) = \frac{3 - 3}{6} = 0$, nên $V^G = 0$.
2. Có $6$ chuyển vị, $3$ chuyển vị kép, $8$ chu trình độ dài ba và $6$ chu trình độ dài bốn, nên số đếm là $(12 + 6 \cdot 2)/24 = 1$. Tác động là bắc cầu.
3. $\rho(e)$ chiếu lên $V^G$, một biểu diễn con. Nếu $V^G = V$, thì mọi $g \in G$ tác động như ánh xạ đồng nhất và $V$ là biểu diễn tầm thường. Vậy $V^G = 0$, và $\rho(e) = 0$.
:::

::: answer chk:msk-unitary
1. $\rho(g)^*\rho(g) = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$, nên $H = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 3/2 \end{pmatrix}$.
2. Các căn bậc sáu của đơn vị $e^{2\pi ij/6}$, $j = 0, \dots, 5$, vì $\rho(g)^6 = I$.
3. Một ma trận trực giao là chuẩn tắc, nên nó chéo hóa được trên $\mathbb{C}$. Phép trượt có $1$ là giá trị riêng duy nhất và không bằng $I$, nên nó không chéo hóa được. Ngoài ra nó thay đổi độ dài: $Ae_2 = (1, 1)$.
:::

::: answer chk:msk-isotypic
1. $V \oplus V$ có một thành phần đẳng hình với bội $2$, nên $\operatorname{End}_G(V \oplus V) \cong M_2(\mathbb{C})$ có số chiều $4$.
2. $\dim\operatorname{End}_G(\mathbb{C}^3) = 2 = 1 + 1$, nên $\mathbb{C}^3$ là tổng của hai biểu diễn bất khả quy không tương đương: đường thẳng tầm thường và $V_0$.
3. $2 = 1^2 + 1^2$ là cách duy nhất viết $2$ thành tổng các bình phương. Vậy $V$ là tổng của hai biểu diễn bất khả quy không tương đương.
:::

::: answer chk:msk-group-algebra
1. Một bậc $3$ sẽ cộng thêm $9 > 6$ vào tổng các bình phương.
2. Phần còn lại của tổng là $8 - 4 = 4$, và mỗi bậc tiếp theo ít nhất là $2$. Vậy còn đúng một biểu diễn nữa, có bậc $2$.
3. $\hat{f}(\rho) = \rho(1) = I$.
:::

::: answer chk:msk-fields
1. Đa thức đặc trưng $x^2 + 1$ của nó không có nghiệm thực, nên nó bất khả quy trên $\mathbb{R}$. Trên $\mathbb{C}$ nó có các giá trị riêng $i$ và $-i$, và nó tách thành hai đường thẳng.
2. $s_3$ đổi chỗ $v_1$ và $v_2$, nên $av_1 + bv_2$ được giữ nguyên khi $a = b$: các bội của $v_1 + v_2$.
3. Có, vì $-1 = 2 \neq 1$ trong $\mathbb{F}_3$.
:::

## Bài tập

::: solution exr:msk-swap-average
1. Viết $(x, y) = a(1, 1) + b(1, 2)$. Khi đó $b = y - x$ và $a = 2x - y$, nên $\pi(x, y) = (2x - y)(1, 1)$.
2. Vì $s$ giữ nguyên $(1, 1)$, ta có $s\pi s(x, y) = (2y - x)(1, 1)$. Vậy $\bar{\pi}(x, y) = \tfrac{1}{2}(x + y)(1, 1)$, cùng ánh xạ như trong @sec:msk-opening. Hạt nhân của nó là $x + y = 0$, đường thẳng của $(1, -1)$.
:::

::: solution exr:msk-nilpotent-f3
$gN = g + g^2 + g^3 = N$, và $N^2 = (1 + g + g^2)N = 3N = 0$. Vậy $kN$ là một biểu diễn con với tác động tầm thường. Nếu $k[C_3] = kN \oplus L$ với $L$ bất biến, thì $L$ là một iđêan trái. Viết $1 = cN + l$ và nhân với $N$: $N = cN^2 + Nl = Nl \in L$. Điều này mâu thuẫn với $kN \cap L = 0$, như trong @prop:msk-converse.
:::

::: solution exr:msk-regular-invariants
Cho $v = \sum_x a_x x$ với $hv = v$ với mọi $h$. Hệ số của $hx$ trong $hv$ là $a_x$, nên $a_{hx} = a_x$ với mọi $h$ và $x$. Vì $G$ tác động bắc cầu lên chính nó, mọi $a_x$ bằng nhau, và $v = aN$. Ngược lại $hN = N$. Lập luận này không dùng phép chia, nên nó đúng ở mọi đặc số. Khi $\operatorname{char} k \nmid |G|$, ta có $\rho(e)1 = e = N/|G|$.
:::

::: solution exr:msk-square-vertices
Đánh số các đỉnh $1, 2, 3, 4$ quanh hình vuông. Phần tử đơn vị giữ nguyên $4$ đỉnh. Các phép quay $90^\circ$, $180^\circ$ và $270^\circ$ không giữ nguyên đỉnh nào. Hai phép đối xứng qua các đường chéo mỗi phép giữ nguyên $2$ đỉnh, và hai phép đối xứng qua các đường thẳng nối trung điểm hai cạnh đối không giữ nguyên đỉnh nào. Vậy có $(4 + 2 + 2)/8 = 1$ quỹ đạo trên các đỉnh và $(16 + 4 + 4)/8 = 3$ quỹ đạo trên các cặp có thứ tự. Theo @sec:msk-isotypic, $\dim\operatorname{End}_G(\mathbb{C}^4) = 3 = 1 + 1 + 1$, nên $\mathbb{C}^4$ là tổng của ba biểu diễn bất khả quy không tương đương, mỗi biểu diễn xuất hiện một lần.
:::

::: solution exr:msk-converse-augmentation
Vì $\varepsilon(ha) = \varepsilon(a)$, $I$ là một biểu diễn con, có số chiều $|G| - 1$. Cho $L$ là một phần bù bất biến, đường thẳng của $l$. Khi đó $\varepsilon(l) \neq 0$, vì $l \notin I$. Với $h \in G$, ta có $hl = c_hl$ với một $c_h \in k$ nào đó, và $\varepsilon(l) = \varepsilon(hl) = c_h\varepsilon(l)$ cho $c_h = 1$. Vậy $l$ bất biến, và $l = aN$ theo @exr:msk-regular-invariants. Nhưng $\varepsilon(N) = |G| = 0$, nên $l \in I$, mâu thuẫn. Theo A6, @thm:ssm-equivalent, $k[G]$ không nửa đơn.
:::

::: solution exr:msk-invariants-dim
1. Mỗi $v$ bằng $Pv + (v - Pv)$, với $P(v - Pv) = Pv - P^2v = 0$. Nếu $v = Pw$ và $Pv = 0$, thì $v = P^2w = Pv = 0$. Vậy $V = \operatorname{im} P \oplus \ker P$. Lấy một cơ sở của $\operatorname{im} P$ rồi tiếp theo là một cơ sở của $\ker P$. Trong cơ sở đó $P$ có dạng chéo với $\operatorname{rank} P$ số một, nên $\operatorname{tr} P = \operatorname{rank} P$ trong $k$.
2. Theo @prop:msk-diagonalizable, $\rho(g)$ có các giá trị riêng $\lambda_j$ với $|\lambda_j| = 1$, và $\rho(g^{-1})$ có các giá trị riêng $\lambda_j^{-1} = \bar{\lambda}_j$. Vậy $\operatorname{tr}\rho(g^{-1}) = \overline{\operatorname{tr}\rho(g)}$. Theo @eq:msk-hom-dim, $\dim\operatorname{Hom}_G(W, V)$ là liên hợp phức của $\dim\operatorname{Hom}_G(V, W)$. Cả hai đều là số nguyên, nên chúng bằng nhau.
:::

::: solution exr:msk-diagonalizable
Theo @sec:msk-unitary có một cơ sở trong đó $U = \rho(g)$ là unita. Khi đó $U^*U = I = UU^*$, nên $U$ chuẩn tắc, và định lý phổ phức (A2, @thm:spec-complex) cho một cơ sở trực chuẩn gồm các vectơ riêng. Từ $U^n = I$, mỗi giá trị riêng thỏa $\lambda^n = 1$. Trên $\mathbb{F}_2$ phép trượt thỏa $A^2 = I$ nhưng có $1$ là giá trị riêng duy nhất và không bằng $I$, nên nó không chéo hóa được. Trên $\mathbb{R}$ phép quay $120^\circ$ thỏa $r^3 = I$ nhưng không có giá trị riêng thực.
:::

::: solution exr:msk-unitary-subgroup
$G$ tác động lên $\mathbb{C}^n$ bằng chính các ma trận của nó. Theo @thm:msk-invariant-inner-product, $H = \frac{1}{|G|}\sum_{g} g^*g$ xác định dương và $g^*Hg = H$. Viết $H = LL^*$ và $P = L^*$ như trong @alg:msk-unitarize. Khi đó $(PgP^{-1})^*(PgP^{-1}) = P^{-*}g^*HgP^{-1} = P^{-*}HP^{-1} = I$. Trên $\mathbb{R}$ lấy $H = \frac{1}{|G|}\sum_g g^{\mathsf{T}}g$, nhân tử Cholesky thực của A1, @thm:cholesky, và dùng chuyển vị thay cho liên hợp. Khi đó $PgP^{-1} \in O(n)$.
:::

::: solution exr:msk-integers
1. $\rho(m)\rho(n) = \begin{pmatrix} 1 & m + n \\ 0 & 1 \end{pmatrix} = \rho(m + n)$ và $\rho(0) = I$. Một đường thẳng bất biến là một đường thẳng riêng của $\rho(1)$, mà giá trị riêng duy nhất là $1$ với không gian riêng là đường thẳng của $e_1$. Vậy đường thẳng đó là đường thẳng bất biến duy nhất.
2. Một phần bù của đường thẳng của $e_1$ sẽ là một đường thẳng bất biến thứ hai, nên không có phần bù nào. Một tích trong bất biến sẽ làm phần bù trực giao bất biến, như trong @cor:msk-unitary-complement. Ngoài ra $\lVert\rho(n)e_2\rVert$ sẽ không đổi, nhưng $\rho(n)e_2 = (n, 1)$ không bị chặn.
3. Bước đầu tiên: không có trung bình $\frac{1}{|G|}\sum_g$ trên nhóm vô hạn $\mathbb{Z}$, và tổng $\sum_n \rho(n)\pi\rho(n)^{-1}$ không hội tụ.
:::

::: solution exr:msk-c2-reps
1. $e_+ + e_- = 1$, $e_+e_- = \tfrac{1}{4}(1 - g^2) = 0$ và $e_{\pm}^2 = \tfrac{1}{4}(1 \pm 2g + g^2) = \tfrac{1}{2}(1 \pm g) = e_{\pm}$.
2. Đặt $V_{\pm} = e_{\pm}V$. Khi đó $v = e_+v + e_-v$, và $ge_{\pm} = \pm e_{\pm}$, nên $g$ tác động như $\pm 1$ trên $V_{\pm}$. Nếu $v \in V_+ \cap V_-$, thì $v = e_+v$ và $v = e_-v$, nên $v = e_+e_-v = 0$.
3. Ánh xạ $a + bg \mapsto (a + b, a - b)$ là tích của biểu diễn tầm thường và biểu diễn dấu, nên nó là một đồng cấu đại số. Nó song ánh, với nghịch đảo $(c, d) \mapsto \tfrac{c + d}{2} + \tfrac{c - d}{2}g$.
:::

::: solution exr:msk-s4-complement
Phép kiểm thử `TestS4ProjectionAverage` trong `examples/A8/maschke/maschke_test.go` làm việc này. Nó dựng $24$ ma trận bằng `PermMat`, đặt cột cuối của $\pi$ bằng $(1, 1, 1, 1)$, và gọi `Conjugate`. Kết quả có mọi phần tử bằng $1/4$, nên $\bar{\pi}(x) = \frac{x_1 + x_2 + x_3 + x_4}{4}(1, 1, 1, 1)$. `Kernel` trả về ba vectơ có tổng tọa độ bằng $0$, một cơ sở của $V_0$. Tính tay: $\rho(g)\pi\rho(g)^{-1}x = x_{g(4)}(1, 1, 1, 1)$, và $g(4)$ nhận mỗi giá trị $6$ lần.
:::

::: solution exr:msk-lean
```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [Finite G] [NeZero (Nat.card G : k)]
    [AddCommGroup V] [Module (MonoidAlgebra k G) V] (p : Submodule (MonoidAlgebra k G) V) :
    ∃ q : Submodule (MonoidAlgebra k G) V, IsCompl p q := by
  exact MonoidAlgebra.Submodule.exists_isCompl p
```
`IsCompl p q` nói rằng $p \cap q = 0$ và $p + q = V$, nên $q$ là một phần bù bất biến. Mathlib chứng minh định lý bằng cách lấy trung bình một phép chiếu, như trong @thm:msk-maschke, và nó cung cấp instance `IsSemisimpleModule (MonoidAlgebra k G) V`.
:::

::: solution exr:msk-regular-wedderburn
Cho $A = M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C}) \cong \mathbb{C}[G]$. Phép nhân bên trái tác động riêng rẽ lên từng cột của một ma trận, nên $M_n(\mathbb{C})$ là tổng của $n$ cột của nó, mỗi cột là một bản sao của $\mathbb{C}^n$. Cho $S_i = \mathbb{C}^{n_i}$, với $A$ tác động qua nhân tử thứ $i$ của nó. Với $v \neq 0$ và mọi $w$ có một ma trận $X$ với $Xv = w$, nên $S_i$ bất khả quy. Đơn vị $\varepsilon_i$ của nhân tử thứ $i$ tác động như $1$ trên $S_i$ và như $0$ trên $S_j$ với $j \neq i$, nên các $S_i$ không tương đương. Nếu $W$ bất khả quy và $w \neq 0$, thì $a \mapsto aw$ ánh xạ $A = \bigoplus_i S_i^{n_i}$ toàn ánh lên $W$. Ánh xạ này khác không trên một $S_i$ nào đó, và theo bổ đề Schur $W \cong S_i$. Vậy $\mathbb{C}[G] \cong \bigoplus_i S_i^{\dim S_i}$.
:::

::: solution exr:msk-maschke-hom
1. Cho $G$ tác động lên $\operatorname{Hom}(V, W)$ bởi $g \cdot f = \rho(g)f\rho(g)^{-1}$, và lên $\operatorname{End}(W)$ theo cùng cách. Vì $\rho(g)^{-1}$ chuyển $W$ vào $W$, ta có $(g \cdot f)|_W = g \cdot (f|_W)$. Mỗi $h \in \operatorname{End}(W)$ là thu hẹp của $hq$, nên phép thu hẹp là toàn ánh.
2. Cho $\bar{q} = \frac{1}{|G|}\sum_g g \cdot q$. Nó bất biến, nên nó là một ánh xạ đan xen theo @thm:rgal-hom-invariants. Thu hẹp của nó là $\frac{1}{|G|}\sum_g g \cdot \mathrm{id}_W = \mathrm{id}_W$, vì $\mathrm{id}_W$ bất biến. Khi xem $\pi = q$ là một ánh xạ vào $V$, thì $\bar{\pi}$ của @eq:msk-average-projection là $\bar{q}$ rồi đến phép nhúng của $W$. Vậy $\ker\bar{q}$ là một phần bù bất biến.
:::

::: solution exr:msk-multiplicity
1. Viết $V = \bigoplus_i W_i^{m_i}$ và $V' = \bigoplus_j W_j^{m'_j}$. Khi đó $\operatorname{Hom}_G(V, V')$ là tổng của $m_im'_j$ bản sao của $\operatorname{Hom}_G(W_i, W_j)$, không gian này có số chiều $1$ khi $i = j$ và $0$ trong các trường hợp khác, theo A6, @thm:ssm-schur và @prop:ssm-schur-closed. Vậy số chiều là $\sum_i m_im'_i$.
2. Theo @prop:msk-multiplicity-hom điều kiện nói rằng $m_i = m'_i$ với mọi $i$. Khi đó $V \cong \bigoplus_i W_i^{m_i} \cong V'$. Chiều ngược lại là hiển nhiên.
3. Theo @thm:msk-regular, $m_i = \dim W_i$, nên $\dim\operatorname{End}_G(\mathbb{C}[G]) = \sum_i (\dim W_i)^2 = |G|$.
:::

::: solution exr:msk-quadrics
Dùng cơ sở $x_1^2, x_2^2, x_3^2, x_1x_2, x_1x_3, x_2x_3$. Phần tử đơn vị có vết $6$. Một chuyển vị như $(1\ 2)$ giữ nguyên $x_3^2$ và $x_1x_2$ và đổi chỗ bốn phần tử còn lại theo từng cặp, nên vết của nó là $2$. Một chu trình độ dài $3$-cycle di chuyển cả sáu phần tử, với vết $0$. Biểu diễn mặt phẳng có các vết $2, 0, -1$ trên các lớp này, có cỡ $1, 3, 2$. Theo @prop:msk-multiplicity-hom và @eq:msk-hom-dim, các bội là $(6 + 3 \cdot 2)/6 = 2$ cho biểu diễn tầm thường, $(6 - 3 \cdot 2)/6 = 0$ cho biểu diễn dấu, và $(6 \cdot 2)/6 = 2$ cho biểu diễn mặt phẳng. Thành phần tầm thường được sinh bởi $x_1^2 + x_2^2 + x_3^2$ và $x_1x_2 + x_1x_3 + x_2x_3$. Các bình phương và các tích mỗi loại tạo thành một biểu diễn hoán vị trên $3$ điểm, nên thành phần mặt phẳng là tổng của $\{\sum_i a_ix_i^2 : \sum_i a_i = 0\}$ và $\{a_3x_1x_2 + a_2x_1x_3 + a_1x_2x_3 : \sum_i a_i = 0\}$, có số chiều $4$.
:::

::: solution exr:msk-maschke1899
1. Nhân các khối của $\rho(g)\rho(h)$ cho $A(gh) = A(g)A(h)$, $D(gh) = D(g)D(h)$ và $B(gh) = A(g)B(h) + B(g)D(h)$. Vì $\det\rho(g) = \det A(g)\det D(g) \neq 0$, các khối $A(g)$ và $D(g)$ khả nghịch.
2. Theo phần 1, $A(g)B(h) = B(gh) - B(g)D(h)$, và $D(h)^{-1} = D(gh)^{-1}D(g)$. Vậy
$$ A(g)X = \frac{1}{|G|}\sum_h B(gh)D(gh)^{-1}D(g) - B(g) = XD(g) - B(g) , $$
vì $gh$ chạy khắp $G$ khi $h$ chạy khắp nhóm.
3. $P^{-1} = \begin{pmatrix} I & X \\ 0 & I \end{pmatrix}$, và khối phía trên bên phải của $P\rho(g)P^{-1}$ là $A(g)X + B(g) - XD(g) = 0$ theo phần 2. Như vậy khối không ở phía dưới bên trái của Maschke buộc phải có thêm một khối không thứ hai.
:::

::: solution exr:msk-weyl-compact
1. Với $w = e^{i\varphi}$, phép thế $\theta \mapsto \theta + \varphi$ và chu kỳ $2\pi$ cho $\int f(zw)\,dz = \int f(z)\,dz$.
2. Đặt $\langle u, v \rangle_T = \int \langle \rho(z)u, \rho(z)v \rangle\,dz$. Hàm dưới dấu tích phân liên tục. Dạng này là Hermite, và $\langle v, v \rangle_T > 0$ với $v \neq 0$, vì nó là tích phân của một hàm liên tục dương. Theo phần 1 nó bất biến. Khi đó chứng minh của @cor:msk-unitary-complement cho thấy các phần bù trực giao là bất biến, và quy nạp theo số chiều tách $\rho$ thành các mảnh bất khả quy.
3. Vì $T$ abel, mỗi $\rho(w)$ giao hoán với mọi $\rho(z)$, nên nó là một ánh xạ đan xen của một $V$ bất khả quy. Theo A6, @prop:ssm-schur-closed, nó là một vô hướng. Khi đó mọi đường thẳng đều bất biến, nên $\dim V = 1$.
4. $\mathbb{Z}$ không có trung bình bất biến hữu hạn: tổng $\sum_n \langle \rho(n)u, \rho(n)v \rangle$ phân kỳ, chẳng hạn $\lVert\rho(n)e_2\rVert^2 = n^2 + 1$. Theo @exr:msk-integers không tồn tại tích trong bất biến nào.
:::

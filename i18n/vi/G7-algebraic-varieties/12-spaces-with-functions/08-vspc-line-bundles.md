---
title: "Phân thớ đường"
source: content/G7-algebraic-varieties/12-spaces-with-functions/08-vspc-line-bundles.md
source_hash: "711af3d2"
translator: agent
reviewed_by: ""
---

Một dạng bậc $d$ không phải là một hàm trên $\mathbb{P}^n$, vì $F(cx) = c^dF(x)$. Nhưng trên mỗi trang $x_i \ne 0$, thương $F/x_i^d$ là một hàm. Trên phần giao của hai trang, hai hàm sai khác nhau một nhân tử $(x_j/x_i)^d$. Vậy một dạng là một hàm mà giá trị thay đổi theo một quy tắc đã biết khi ta lật trang.

## Hàm chuyển

::: definition def:vspc-line-bundle (Phân thớ đường) {lean="none: Mathlib has no varieties as spaces with functions with morphisms between them, so algebraic line bundles have no statement there"}
Cho $X$ là một đa tạp. Một **phân thớ đường đại số** trên $X$ là một đa tạp $\mathcal{L}$ với một cấu xạ $\pi : \mathcal{L} \to X$ sao cho mỗi thớ $\mathcal{L}_p = \pi^{-1}(p)$ là một không gian vectơ trên $k$ có số chiều $1$. Ngoài ra phải có một phủ hữu hạn của $X$ bởi các tập mở khác rỗng $U_i$ và các đẳng cấu $\Phi_i : \pi^{-1}(U_i) \to U_i \times \mathbb{A}^1$ biến mỗi $\mathcal{L}_p$ một cách tuyến tính lên $\{ p \} \times k$.

Một *lát cắt* của $\mathcal{L}$ là một cấu xạ $s : X \to \mathcal{L}$ với $\pi \circ s = \mathrm{id}_X$. Một đẳng cấu giữa các phân thớ đường trên $X$ là một đẳng cấu giữa các đa tạp biến $\mathcal{L}_p$ một cách tuyến tính lên $\mathcal{L}'_p$ với mỗi $p$.
:::

Trên $U_i \cap U_j$ ta có
$$ \Phi_i \circ \Phi_j^{-1}(p, v) = (p, g_{ij}(p) \, v) $$ {#eq:vspc-transition}
với một hàm $g_{ij}$ không có không điểm. Hàm này là chính quy, vì $g_{ij}(p)$ là tọa độ thứ hai của ảnh của $(p, 1)$. Các $g_{ij}$ là các *hàm chuyển*, và chúng thỏa mãn
$$ g_{ii} = 1 , \qquad g_{ij} \, g_{jl} = g_{il} \quad \text{trên } U_i \cap U_j \cap U_l . $$ {#eq:vspc-cocycle}
Một lát cắt $s$ được cho trên $U_i$ bởi một hàm chính quy $s_i$, với $\Phi_i(s(p)) = (p, s_i(p))$. Vậy các lát cắt của $\mathcal{L}$ là các họ $s_i \in \mathcal{O}_X(U_i)$ với
$$ s_i = g_{ij} \, s_j \quad \text{trên } U_i \cap U_j . $$ {#eq:vspc-section}
Chúng lập thành một không gian vectơ trên $k$. Phân thớ *tầm thường* $X \times \mathbb{A}^1$ có mọi $g_{ij} = 1$, và các lát cắt của nó là các hàm chính quy trên $X$.

::: proposition prop:vspc-transition (Phân thớ từ các hàm chuyển) {lean="none: Mathlib has no algebraic line bundles on varieties, so bundles from transition functions have no statement there"}
Cho $U_1, \dots, U_r$ là một phủ của đa tạp $X$ bởi các tập mở khác rỗng.

1. Các hàm chính quy $g_{ij}$ không có không điểm trên $U_i \cap U_j$ với @eq:vspc-cocycle là các hàm chuyển của một phân thớ đường.
2. Các phân thớ đường với các hàm chuyển $g_{ij}$ và $g_{ij}'$ là đẳng cấu khi và chỉ khi có các hàm chính quy $h_i$ không có không điểm trên $U_i$ với $g_{ij}' = h_i \, g_{ij} \, h_j^{-1}$ với mọi $i, j$.
:::

::: proof
1. Dán các đa tạp $U_j \times \mathbb{A}^1$ theo $\varphi_{ji}(p, v) = (p, g_{ij}(p)v)$ từ trang $j$ đến trang $i$. Điều kiện @eq:vspc-triple là @eq:vspc-cocycle. Theo phần 2 của @thm:vspc-gluing các phép chiếu lên $U_j$ cho một cấu xạ $\pi : \mathcal{L} \to X$. Cấu trúc tuyến tính trên một thớ không phụ thuộc vào trang. Tiền đa tạp $\mathcal{L}$ là tách theo lập luận mà ta đã dùng cho $\tilde{X}$ trong @thm:vspc-normalization: trên mỗi $U_i$ không gian $U_i \times \mathbb{A}^1$ là tách, và $X$ là tách.
2. Một đẳng cấu $\theta$ được cho trên $U_i$ bởi $\Phi_i' \circ \theta \circ \Phi_i^{-1}(p, v) = (p, h_i(p)v)$ với một hàm chính quy $h_i$ không có không điểm. Từ $\Phi_i' \circ \Phi_j'^{-1} = (\Phi_i' \theta \Phi_i^{-1})(\Phi_i \Phi_j^{-1})(\Phi_j' \theta \Phi_j^{-1})^{-1}$ ta đọc ra công thức. Ngược lại, các hàm $h_i$ với công thức này xác định trên các trang những ánh xạ trùng nhau trên các phần giao.
:::

Hai phân thớ đường bất kỳ trên $X$ có một phủ chung: lấy giao các tập của hai phủ. Trên một phủ chung, các tích $g_{ij}g_{ij}'$ lại thỏa mãn @eq:vspc-cocycle, và chúng xác định *tích tensor* $\mathcal{L} \otimes \mathcal{L}'$. Theo phần 2 lớp của nó không phụ thuộc vào các lựa chọn. Các lớp lập thành một nhóm: phân thớ tầm thường là phần tử đơn vị, và $g_{ij}^{-1}$ cho phần tử nghịch đảo. Đây là **nhóm Picard của một đa tạp** $X$, viết là $\operatorname{Pic}(X)$.

## Các phân thớ trên không gian xạ ảnh

::: definition def:vspc-twist (Phân thớ $\mathcal{O}(d)$)
Cho $n \ge 1$ và $d \in \mathbb{Z}$. Phân thớ đường $\mathcal{O}(d)$ trên $\mathbb{P}^n$ có phủ bởi các tập $U_i = \{ x_i \ne 0 \}$ và các hàm chuyển $g_{ij} = (x_j/x_i)^d$.
:::

::: lean def:vspc-twist
:::

Trên $\mathbb{P}^1$ với $t = x_1/x_0$ và $s = 1/t$, hàm chuyển duy nhất mà ta cần là $g_{01} = t^d$. Một lát cắt của $\mathcal{O}(1)$ là một cặp đa thức với $s_0(t) = t \, s_1(1/t)$. Vậy $s_0(t) = a + bt$ và $s_1(s) = as + b$, và có hai lát cắt độc lập. Nếu $(a, b) \ne (0, 0)$ thì lát cắt có đúng một không điểm, là điểm $[b : -a]$.

::: proposition prop:vspc-sections (Các lát cắt là các dạng) {lean="none: thư viện này chỉ có quy tắc dán cho các lát cắt từ các dạng, chưa có đẳng cấu"}
Cho $n \ge 1$ và $d \in \mathbb{Z}$. Với $F \in S_d$, các hàm $s_i = F/x_i^d$ là một lát cắt của $\mathcal{O}(d)$ trên $\mathbb{P}^n$, và điều này cho một đẳng cấu từ $S_d$ đến không gian các lát cắt. Nói riêng, $\mathcal{O}(d)$ không có lát cắt nào ngoài $0$ nếu $d < 0$.
:::

::: proof
Các hàm $F/x_i^d$ chính quy trên $U_i$, và chúng thỏa mãn @eq:vspc-section. Nếu tất cả bằng $0$ thì $F = 0$. Ngược lại, cho $(s_i)$ là một lát cắt. Trong trường $k(x_0, \dots, x_n)$ ta có $x_i^ds_i = x_i^d(x_j/x_i)^ds_j = x_j^ds_j$. Vậy $F = x_i^ds_i$ không phụ thuộc vào $i$. Các hàm chính quy trên $U_i$ là các thương của một dạng và một lũy thừa của $x_i$ có cùng bậc. Vậy $F$ là một thương của một đa thức và một lũy thừa của $x_0$, và cũng là một thương với mẫu là một lũy thừa của $x_1$. Vì $x_0$ và $x_1$ là các phần tử nguyên tố khác nhau của miền phân tích duy nhất $S$, $F$ là một đa thức. Nó thuần nhất bậc $d$, nên $F \in S_d$, và $F = 0$ nếu $d < 0$.
:::

Với $n = 1$ không gian này có số chiều $d + 1$ khi $d \ge 0$. Một lát cắt của $\mathcal{O}(d)$ khác $0$ có $d$ không điểm, đếm kể cả bội (@fig:vspc-bundles).

::: figure fig:vspc-bundles {fig=g7-vspc-bundles width=0.95}
Các lát cắt của $\mathcal{O}(1)$ và $\mathcal{O}(2)$ trên $\mathbb{P}^1$, trên cả hai trang, với các điểm thực. Ở trên, $s_0 = 1 - t$ và $s_1 = s - 1$ có không điểm chung $t = s = 1$. Ở dưới, $s_0 = t - t^2$ và $s_1 = s - 1$.
:::

Ta có thể đếm các lát cắt một lần nữa mà không dùng mệnh đề. Cho trang $U_0$ mang một đa thức $\sum p_et^e$ và trang $U_1$ mang một đa thức $\sum q_es^e$, cả hai có bậc nhiều nhất là $M$. Quy tắc $s_0(t) = t^ds_1(1/t)$ là một hệ phương trình tuyến tính cho các hệ số: lũy thừa $t^e$ cho $p_e = q_{d - e}$, trong đó một hệ số có chỉ số nằm ngoài $0, \dots, M$ là $0$.

::: algorithm alg:vspc-sections (Các lát cắt từ hàm chuyển)
Đầu vào: $d$, một cận $M \ge d$ với $M \ge 0$, và một số nguyên tố $p$. Viết một phương trình trên $\mathbb{F}_p$ cho mỗi lũy thừa của $t$ xuất hiện. Trả về số chiều $2(M + 1) - r$ của không gian nghiệm, trong đó $r$ là hạng của hệ.
:::

```go file=examples/G7/gluing/gluing.go region=sections
var rows [][]int
for e := min(0, d-M); e <= max(M, d); e++ { // the power t^e
    row := make([]int, 2*(M+1))
    if 0 <= e && e <= M {
        row[e] = 1 // the coefficient p_e
    }
    if i := d - e; 0 <= i && i <= M {
        row[M+1+i] = p - 1 // minus the coefficient q_i
    }
    rows = append(rows, row)
}
return 2*(M+1) - rank(rows, p)
```

Với $M = 10$ và $p = 7$, chương trình trả về $d + 1 = \dim S_d$ với $0 \le d \le 6$, và $0$ với $-6 \le d < 0$.

## Các phân thớ đường trên một đường cong

Cho $C$ là một đường cong xạ ảnh trơn và $D$ là một ước trên $C$. Cho $u$ là một phần tử đơn trị hóa tại $p \in C$. Khi đó $D$ là ước của $u^{n_p(D)}$ gần $p$, trong đó $n_p(D)$ là hệ số của $p$ trong $D$. Thật vậy, hãy bỏ đi hữu hạn các không điểm và cực điểm khác của $u$ và các điểm khác của $D$. Vậy có một phủ mở hữu hạn $U_i$ và các phần tử khác không $f_i \in k(C)$ với $\operatorname{div} f_i = D$ trên $U_i$. Các $f_i$ là các *phương trình địa phương* của $D$. Hàm $f_i/f_j$ có cấp $0$ tại mọi điểm của $U_i \cap U_j$, nên ở đó nó chính quy và không có không điểm. Phân thớ đường $\mathcal{O}(D)$ có các hàm chuyển
$$ g_{ij} = \frac{f_i}{f_j} . $$ {#eq:vspc-divisor-bundle}
Các lát cắt của nó là không gian $L(D)$ của Chương 8. Thật vậy, $s_i = g_{ij}s_j$ nghĩa là $f = s_i/f_i$ là cùng một phần tử của $k(C)$ với mọi $i$, và $s_i = ff_i$ chính quy trên $U_i$ đúng khi $\operatorname{div} f + D \ge 0$ trên $U_i$.

::: theorem thm:vspc-picard (Các phân thớ đường là các lớp ước) {lean="none: Mathlib has no algebraic line bundles on smooth projective curves and no map from divisors to them, so this isomorphism has no statement there"}
Cho $C$ là một đường cong xạ ảnh trơn. Ánh xạ $D \mapsto \mathcal{O}(D)$ cảm sinh một đẳng cấu nhóm $\operatorname{Cl}(C) \to \operatorname{Pic}(C)$.
:::

::: proof
*Được xác định tốt, và là một đồng cấu.* Hai hệ phương trình địa phương của $D$ có thể được so sánh trên một phủ chung. Ở đó $f_i' = h_if_i$ với $h_i$ chính quy không có không điểm, nên $g_{ij}' = h_ig_{ij}h_j^{-1}$, và các phân thớ là đẳng cấu. Nếu $f_i$ và $e_i$ là các phương trình địa phương của $D$ và $E$ thì $f_ie_i$ là các phương trình địa phương của $D + E$. Vậy $\mathcal{O}(D + E) \cong \mathcal{O}(D) \otimes \mathcal{O}(E)$.

*Hạt nhân.* Nếu $D = \operatorname{div} f$ thì ta có thể lấy $f_i = f$ với mọi $i$, và $\mathcal{O}(D)$ là tầm thường. Ngược lại, cho $\mathcal{O}(D)$ là tầm thường. Khi đó $1 = h_i(f_i/f_j)h_j^{-1}$ với các hàm chính quy $h_i$ không có không điểm trên $U_i$. Vậy $h_if_i = h_jf_j$ là cùng một phần tử $f \in k(C)$ với mọi $i$, và $\operatorname{div} f = \operatorname{div} f_i = D$ trên $U_i$. Vậy $D$ là một ước chính. Điều này chứng tỏ ánh xạ được xác định trên $\operatorname{Cl}(C)$ và là đơn ánh.

*Toàn ánh.* Cho $\mathcal{L}$ có các hàm chuyển $g_{ij}$ đối với phủ $U_1, \dots, U_r$. Vì $C$ bất khả quy, mọi giao đều khác rỗng, và các $g_{ij}$ là các phần tử khác không của $k(C)$. Đặt $f_i = g_{i1}$. Theo @eq:vspc-cocycle ta có $g_{ij}f_j = g_{ij}g_{j1} = g_{i1} = f_i$ trên một tập mở khác rỗng, nên cả trong $k(C)$. Do đó $f_i/f_j = g_{ij}$ không có không điểm và không có cực điểm trên $U_i \cap U_j$, và $\operatorname{div} f_i = \operatorname{div} f_j$ ở đó. Vậy có một ước $D$ với $D = \operatorname{div} f_i$ trên $U_i$ với mọi $i$. Phân thớ $\mathcal{O}(D)$ có các hàm chuyển $f_i/f_j = g_{ij}$, và $\mathcal{O}(D) \cong \mathcal{L}$.
:::

Trên $\mathbb{P}^1$, cho $D = d \, q$ với $q = [0 : 1]$, điểm $x_0 = 0$. Các phương trình địa phương là $f_0 = 1$ trên $U_0$ và $f_1 = (x_0/x_1)^d$ trên $U_1$. Vậy $f_0/f_1 = (x_1/x_0)^d$, và $\mathcal{O}(D) = \mathcal{O}(d)$. Theo @prop:cdiv-line-classes mọi ước trên $\mathbb{P}^1$ đều tương đương với một $D$ như thế. Vậy mọi phân thớ đường trên $\mathbb{P}^1$ đẳng cấu với đúng một $\mathcal{O}(d)$, và $\operatorname{Pic}(\mathbb{P}^1) \cong \mathbb{Z}$. Điều tương tự đúng cho $\mathbb{P}^n$ với $n \ge 1$ (@exr:vspc-picard-pn).

::: check chk:vspc-line-bundles
1. Một lát cắt của $\mathcal{O}(3)$ trên $\mathbb{P}^1$ có $s_0 = t^2 - t$ trên trang thứ nhất. Tìm $s_1$. Các không điểm của lát cắt là gì?
2. Chứng tỏ rằng $\mathcal{O}(d) \otimes \mathcal{O}(e) \cong \mathcal{O}(d + e)$.
3. Một phân thớ đường có một lát cắt không có không điểm. Chứng tỏ rằng nó là tầm thường.
:::

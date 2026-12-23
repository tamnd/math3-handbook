---
title: "Đường cong, và tính cấp bằng máy"
source: content/G13-schemes/09-line-bundles-and-divisors/10-lbd-computing.md
source_hash: "8e6bd9bd"
translator: agent
reviewed_by: ""
---

## Ước trên các đường cong

Cho $X$ là một đường cong chuẩn tắc trên một trường $k$ như trong Chương 6: nguyên, chuẩn tắc, tách, kiểu hữu hạn và có số chiều $1$. Các ước nguyên tố của nó là các điểm đóng. Vành địa phương tại một điểm đóng là một vành định giá rời rạc, nên $X$ là phân tích duy nhất địa phương và $\operatorname{Pic}(X) \cong \operatorname{Cl}(X)$. Nếu $k$ đóng đại số và $X$ là xạ ảnh thì đây là nhóm lớp của G7 (@def:cdiv-class-group).

Trên một trường $k$ tổng quát, một điểm đóng $x$ có trường thặng dư bậc hữu hạn trên $k$. *Bậc* của một ước là
$$ \deg \sum_x n_x x = \sum_x n_x\,[\kappa(x) : k] . $$ {#eq:lbd-degree}
Nếu $X$ là riêng trên $k$ thì các ước chính có bậc $0$. Với $k$ đóng đại số, đây là @cor:cdiv-degree-zero. Với $\mathbb{P}^1_k$, đây là @thm:lbd-class-pn với $n = 1$, vì điểm $V_+(F)$ có bậc $\deg F$. Trường hợp tổng quát là [@stacksproject2026, Tag 02RU], và ta không chứng minh nó. Vậy với một đường cong chuẩn tắc riêng, bậc là một đồng cấu $\operatorname{Pic}(X) \to \mathbb{Z}$.

::: example ex:lbd-elliptic (Một đường bậc ba trên các số hữu tỉ)
Cho $E$ là đường cong $y^2 = x^3 - x$ của @ex:lbd-ample-elliptic trên $k = \mathbb{Q}$, với điểm $Q$ ở vô cực và $P = (0, 0)$. Tại $P$, hàm $y$ sinh ra iđêan tối đại, vì $x(x^2 - 1) = y^2$ và $x^2 - 1$ khả nghịch. Vậy $v_P(x) = 2$ và
$$ \operatorname{div} x = 2P - 2Q . $$
Giả sử $P - Q = \operatorname{div} g$. Khi đó $g$ sẽ có một cực điểm cấp $1$ tại $Q$ và không có cực điểm nào khác. Trong @ex:lbd-ample-elliptic, ta đã thấy rằng không có $g$ nào như vậy. Vậy lớp của $P - Q$ có cấp $2$ trong $\operatorname{Cl}(E)$, và bậc của nó là $0$. Nói riêng, $\deg : \operatorname{Cl}(E) \to \mathbb{Z}$ không phải là đơn ánh, trái với trường hợp $\mathbb{P}^1$.

Hàm $x - 2$ chỉ có một không điểm. Đó là điểm đóng $R$ với $x = 2$ và $y^2 = 6$, và $\kappa(R) = \mathbb{Q}(\sqrt{6})$. Vậy $\operatorname{div}(x - 2) = R - 2Q$, và bậc là $2 - 2 = 0$.
:::

## Cấp dọc theo một đường thẳng

Với một hàm hữu tỉ $f/g$ trên $\mathbb{A}^2$ trên $\mathbb{F}_p$, cấp dọc theo đường thẳng $\ell = 0$ là số nhân tử $\ell$ trong $f$ trừ đi số nhân tử ấy trong $g$. Ta đếm được mà không cần phép chia đa thức nào.

::: algorithm alg:lbd-order (Cấp dọc theo một đường thẳng)
*Đầu vào:* một số nguyên tố $p$, một đa thức $f \neq 0$ trên $\mathbb{F}_p$ theo $x$ và $y$, và một đường thẳng $\ell = ax + by + c = 0$ với $(a, b) \neq (0, 0)$. *Đầu ra:* cấp của $f$ dọc theo đường thẳng ấy.

1. Nếu $a = 0$, đổi chỗ $x$ và $y$.
2. Tính $h(x, y) = f(x - (by + c)/a, y)$.
3. Trả về số mũ nhỏ nhất của $x$ trong các đơn thức của $h$.
:::

*Vì sao thuật toán đúng.* Phép thế này là một tự đẳng cấu của $\mathbb{F}_p[x, y]$ và gửi $\ell$ đến $ax$. Vậy cấp của $f$ dọc theo $\ell = 0$ là cấp của $h$ dọc theo $x = 0$, tức là $n$ lớn nhất mà $x^n$ chia hết $h$.

```go file=examples/G13/divisors/divisors.go region=order
// Order returns the order of the polynomial f along the line ax + by + c = 0 over F_p, for f and (a, b) not 0.
func Order(f Poly, a, b, c, p int) int {
    x, y := Poly{{1, 0}: 1}, Poly{{0, 1}: 1}
    if a == 0 {
        f, a, b = f.Compose(y, x, p), b, a // exchange x and y
    }
    r := inverse(a, p)
    x[[2]int{0, 1}] = (p - b) * r % p // x becomes x - (by + c)/a
    x[[2]int{0, 0}] = (p - c) * r % p
    n := -1
    for e := range f.Compose(x, y, p) {
        if n < 0 || e[0] < n {
            n = e[0]
        }
    }
    return n
}
```

Đường thẳng ở vô cực của $\mathbb{P}^2$ không cần chương trình: ở đó $f/g$ có cấp $\deg g - \deg f$, theo chứng minh của @thm:lbd-class-pn. Điều này cho một phép thử. Nếu $f$ và $g$ là các tích của các đa thức tuyến tính thì tổng các cấp dọc theo $p^2 + p$ đường thẳng trên $\mathbb{F}_p$ và dọc theo đường thẳng ở vô cực là $0$. Với các $f$ khác, có những ước nguyên tố không phải là đường thẳng, và tổng các cấp dọc theo các đường thẳng không nhất thiết là $0$.

## Nhóm lớp từ một ma trận

::: proposition prop:lbd-class-open (Phần tử sinh và quan hệ) {lean="none: phát biểu dùng nhóm lớp của một lược đồ, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ Noether nguyên chuẩn tắc và $U$ là một tập con mở khác rỗng với $\operatorname{Cl}(U) = 0$. Gọi $Z_1, \dots, Z_r$ là các thành phần bất khả quy có đối chiều $1$ của $X \setminus U$. Khi đó $\operatorname{Cl}(X)$ là thương của $\bigoplus_i \mathbb{Z}Z_i$ theo nhóm con gồm các ước $\operatorname{div} f$ với $f \in \mathcal{O}_X(U)^\times$.
:::

::: proof
Theo @prop:lbd-open, nhóm $\bigoplus_i \mathbb{Z}Z_i$ ánh xạ lên $\operatorname{Cl}(X)$. Một phần tử của nó nằm trong hạt nhân nếu nó là $\operatorname{div} f$ với một $f$ nào đó trong trường hàm. Khi đó $f$ có cấp $0$ dọc theo mỗi ước nguyên tố cắt $U$. Vậy $f$ là phần tử khả nghịch trên $U$ theo @cor:lbd-codim-one. Ngược lại, với một phần tử khả nghịch $f$ trên $U$, chỉ các $Z_i$ xuất hiện trong $\operatorname{div} f$.
:::

Giả sử hữu hạn phần tử khả nghịch $f_1, \dots, f_m$ cùng với các phần tử khả nghịch có ước $0$ sinh ra $\mathcal{O}_X(U)^\times$. Khi đó $\operatorname{Cl}(X)$ là thương của $\mathbb{Z}^r$ theo các hàng của ma trận $(v_{Z_j}(f_i))$. Các bước với những phép biến đổi nguyên trên hàng và cột đưa nó về dạng đường chéo.

::: algorithm alg:lbd-class-group (Các ước theo môđun các ước chính)
*Đầu vào:* một số $r$ và hữu hạn hàng trong $\mathbb{Z}^r$. *Đầu ra:* thương của $\mathbb{Z}^r$ theo các hàng, dưới dạng $\mathbb{Z}^s \oplus \mathbb{Z}/d_1 \oplus \mathbb{Z}/d_2 \oplus \cdots$ với $1 < d_1 \mid d_2 \mid \cdots$.

1. Chuyển một phần tử $d \neq 0$ có giá trị tuyệt đối nhỏ nhất đến vị trí đầu tiên.
2. Trừ đi các bội của hàng đầu và của cột đầu để làm cho các phần tử khác của cột đầu và hàng đầu nhỏ nhất có thể. Nếu một trong số chúng khác $0$, trở lại bước 1.
3. Nếu $d$ không chia hết một phần tử nào đó ở một hàng sau, cộng hàng này vào hàng đầu và trở lại bước 2.
4. Ghi lại $|d|$, rồi tiếp tục với ma trận bỏ đi hàng đầu và cột đầu, cho đến khi ma trận bằng $0$ hoặc rỗng.
5. Các số $|d| > 1$ là các $d_i$, và $s$ là $r$ trừ đi số lượng của tất cả các $d$.
:::

*Vì sao thuật toán đúng.* Các phép biến đổi hàng không làm thay đổi nhóm con, và các phép biến đổi cột làm thay đổi cơ sở của $\mathbb{Z}^r$. Sau mỗi lần trở lại bước 1 hoặc bước 2, giá trị tuyệt đối nhỏ nhất trở nên nhỏ hơn trong vòng hai lượt. Vậy thuật toán dừng. Kết quả là dạng chuẩn Smith. Hàm `pivot` thực hiện các bước từ 1 đến 3.

```go file=examples/G13/divisors/divisors.go region=classgroup
// ClassGroup returns the quotient of Z^r by the rows as Z^free + Z/d_1 + Z/d_2 + ..., where 1 < d_1 | d_2 | ...
func ClassGroup(r int, rows [][]int) (free int, d []int) {
    free = r
    for t := 0; t < min(r, len(rows)) && pivot(rows, t); t++ {
        free--
        if rows[t][t] > 1 {
            d = append(d, rows[t][t])
        }
    }
    return free, d
}

// pivot looks at the rows and columns from t on. It makes the entry at (t, t) positive, the rest of its row and
// column 0, and all later entries multiples of it. It returns false if there are only zeros.
func pivot(a [][]int, t int) bool {
    for {
        i0, j0 := -1, -1 // the place of the smallest absolute value that is not 0
        for i := t; i < len(a); i++ {
            for j := t; j < len(a[i]); j++ {
                if a[i][j] != 0 && (i0 < 0 || abs(a[i][j]) < abs(a[i0][j0])) {
                    i0, j0 = i, j
                }
            }
        }
        if i0 < 0 {
            return false
        }
        a[t], a[i0] = a[i0], a[t]
        for _, row := range a {
            row[t], row[j0] = row[j0], row[t]
        }
        if clear(a, t) {
            a[t][t] = abs(a[t][t])
            return true
        }
    }
}
```

::: example ex:lbd-cone-n (Các nón uv = w^n)
Cho $X_n = \operatorname{Spec} k[u, v, w]/(uv - w^n)$ với $n \geq 1$. Nó là nguyên và chuẩn tắc (@exr:lbd-cone-n). Trên $U = D(w)$ ta có $v = w^n/u$. Vậy $U = \operatorname{Spec} k[u, u^{-1}, w, w^{-1}]$, là phổ của một miền phân tích duy nhất. Các phần tử khả nghịch của vành này là các $cu^aw^b$ với $c \in k^\times$. Phần bù $w = 0$ có hai thành phần $L = V(u, w)$ và $M = V(v, w)$. Gần một điểm tổng quát của $L$, hàm $v$ khả nghịch và $u = w^n/v$. Vậy
$$ \operatorname{div} u = nL, \qquad \operatorname{div} w = L + M, \qquad \operatorname{div} v = nM . $$ {#eq:lbd-cone-n}
Ma trận với các hàng $(n, 0)$ và $(1, 1)$ cho $\operatorname{Cl}(X_n) = \mathbb{Z}/n$, sinh bởi $L$ với $M \sim -L$. Với $n = 1$, lược đồ này là mặt phẳng, và với $n = 2$, ta lại được @prop:lbd-cone (@fig:lbd-classes vẽ trường hợp $n = 3$). Chương trình tìm được $\mathbb{Z}/n$ với $n = 1, \dots, 12$. Nó cũng tìm được $\mathbb{Z}$ cho nón xạ ảnh của @ex:lbd-projective-cone, với các phần tử sinh $L$, $M$, $H$ và các hàng $(2, 0, -1)$ và $(1, 1, -1)$ của $u/z$ và $w/z$.
:::

::: figure fig:lbd-classes {fig=g13-lbd-classes width=0.8}
Các ước $aL + bM$ trên nón $uv = w^3$ như các điểm của một dàn. Các điểm tô đặc là các ước chính, sinh bởi $\operatorname{div} u = 3L$ và $\operatorname{div} w = L + M$. Hình bình hành tô bóng có diện tích $3$. Vậy có ba lớp, và $0$, $L$ và $2L$ là các đại diện của chúng.
:::

::: check chk:lbd-computing
1. Tìm bậc của điểm đóng $V_+(x_0^2 + x_0x_1 + x_1^2)$ của $\mathbb{P}^1_{\mathbb{F}_2}$, và một hàm có điểm này là không điểm duy nhất, với cấp $1$.
2. Với đường cong $E$ của ví dụ, tìm các ước của $y$ và của $(x - 1)/x$.
3. Dùng @prop:lbd-class-open cho $X = \mathbb{P}^n_k$ và $U = D_+(x_0 \cdots x_n)$. Bạn được ma trận nào, và nhóm nào?
4. @alg:lbd-class-group trả về gì với các hàng $(2, 4)$ và $(6, 8)$?
:::

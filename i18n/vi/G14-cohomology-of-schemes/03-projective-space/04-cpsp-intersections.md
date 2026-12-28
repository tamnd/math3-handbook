---
title: "Giao đầy đủ"
source: content/G14-cohomology-of-schemes/03-projective-space/04-cpsp-intersections.md
source_hash: "2aef4671"
translator: agent
reviewed_by: ""
---

## Từng phương trình một

Cho $k$ là một trường và $S = k[x_0, \dots, x_n]$. Một mặt bậc hai và một mặt bậc ba trong $\mathbb{P}^3$ không có thành phần chung cắt nhau theo một đường cong (@fig:cpsp-intersection). Iđêan của đường cong này được sinh bởi hai dạng, và dạng thứ hai không phải là ước của không modulo dạng thứ nhất. Nhờ vậy mà ta tính được: mỗi phương trình mới cho ta một dãy khớp ngắn.

::: figure fig:cpsp-intersection {fig=g14-cpsp-intersection width=0.7}
Một mặt bậc hai và một mặt bậc ba trong $\mathbb{P}^3$, được vẽ trong một phần afin trên $\mathbb{R}$, và đường cong mà theo đó hai mặt cắt nhau. Đường cong này là một giao đầy đủ kiểu $(2, 3)$. Theo @ex:cpsp-space-curves, nó có $h^1(\mathcal{O}) = 4$.
:::

Một dãy $f_1, \dots, f_r$ trong $S$ là chính quy nếu mỗi $f_j$ tác động như một ánh xạ đơn ánh trên $S/(f_1, \dots, f_{j-1})$ (A10, Mục 5.6).

::: definition def:cpsp-intersection (Giao đầy đủ xạ ảnh) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $0 \leq r < n$, và cho $f_1, \dots, f_r \in S$ là một dãy chính quy gồm các dạng có bậc $d_1, \dots, d_r \geq 1$. Lược đồ con đóng $X = V_+(f_1, \dots, f_r)$ của $\mathbb{P}^n_k$ là một **lược đồ giao đầy đủ xạ ảnh** *kiểu* $(d_1, \dots, d_r)$.
:::

Vậy $\mathcal{O}_X$ là bó của môđun phân bậc $R = S/(f_1, \dots, f_r)$, và $\mathcal{O}_X(m)$ là bó của $R(m)$. Điều kiện $r < n$ bảo đảm rằng số chiều có thể dương.

::: lemma lem:cpsp-dimension (Số chiều của một giao đầy đủ) {lean="none: phát biểu dùng các lược đồ con đóng của không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $X$ như trong định nghĩa. Tại mỗi điểm đóng $x$ của $X$, vành địa phương $\mathcal{O}_{X,x}$ có số chiều $n - r$. Vậy $\dim X = n - r$ nếu $X$ khác rỗng.
:::

::: proof
Cho $x \in U_i$. Vành $A_i = k[x_0/x_i, \dots, x_n/x_i]$ là phần bậc $0$ của $S_{x_i}$. Phép địa phương hóa là khớp, nên $f_j/x_i^{d_j}$ tác động như một ánh xạ đơn ánh trên $A_i/(f_1/x_i^{d_1}, \dots, f_{j-1}/x_i^{d_{j-1}})$, và cả trên địa phương hóa của vành này tại $x$. Vành địa phương của $\mathbb{P}^n_k$ tại $x$ có số chiều $n$ (@prop:mph-dimension). Mọi $f_j/x_i^{d_j}$ đều thuộc iđêan cực đại của nó. Theo phần 3 của @prop:hsam-hypersurface, mỗi phần tử này làm số chiều giảm đi $1$. Mỗi điểm của một lược đồ kiểu hữu hạn trên $k$ có một điểm đóng trong bao đóng của nó, nên khẳng định cuối suy ra từ @prop:mph-dimension-local.
:::

Định lý tiếp theo cho thấy $X$ không bao giờ rỗng.

## Đối đồng điều

Với $J \subseteq \{1, \dots, r\}$, gọi $d_J$ là tổng của các $d_j$ với $j \in J$. Ký hiệu $\binom{m+n}{n}$ là đa thức @eq:cpsp-euler. Ta viết $\chi$ cho tổng đan dấu của các $h^i$, như trong @cor:cpsp-numbers.

::: theorem thm:cpsp-intersection (Đối đồng điều của một giao đầy đủ) {lean="none: phát biểu dùng đối đồng điều của các bó xoắn Serre trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $X \subseteq \mathbb{P}^n_k$ là một giao đầy đủ kiểu $(d_1, \dots, d_r)$ với $r < n$, đặt $D = n - r$ và $R = S/(f_1, \dots, f_r)$. Khi đó với mọi $m \in \mathbb{Z}$:

1. Phép thu hẹp $S_m \to H^0(X, \mathcal{O}_X(m))$ là toàn ánh, và nó cho ta một đẳng cấu $R_m \cong H^0(X, \mathcal{O}_X(m))$.
2. Ta có $H^i(X, \mathcal{O}_X(m)) = 0$ với mọi $i \neq 0, D$.
3. Ta có $\displaystyle\chi(\mathcal{O}_X(m)) = \sum_{J \subseteq \{1, \dots, r\}} (-1)^{|J|}\binom{m - d_J + n}{n}$, nên $h^D(\mathcal{O}_X(m)) = (-1)^D\bigl(\chi(\mathcal{O}_X(m)) - \dim_k R_m\bigr)$.
:::

::: proof
Ta dùng quy nạp theo $r$. Với $r = 0$, ta có $X = \mathbb{P}^n_k$, và các khẳng định là @thm:cpsp-cohomology và @cor:cpsp-numbers. Cho $r \geq 1$. Gọi $X'$ là giao đầy đủ của $f_1, \dots, f_{r-1}$ và $R'$ là vành của nó. Số chiều của $X'$ là $D + 1 \geq 2$. Vì $f_r$ tác động đơn ánh trên $R'$, dãy các môđun phân bậc
$$ 0 \to R'(-d_r) \xrightarrow{\ f_r\ } R' \to R \to 0 $$
là khớp. Hàm tử từ các môđun phân bậc đến các bó là khớp, vì phép địa phương hóa là khớp và phép lấy phần bậc $0$ cũng vậy (@def:qcoh-graded). Vậy với mỗi $m$, ta được một dãy khớp các bó trên $\mathbb{P}^n_k$:
$$ 0 \to \mathcal{O}_{X'}(m - d_r) \xrightarrow{\ f_r\ } \mathcal{O}_{X'}(m) \to \mathcal{O}_X(m) \to 0 . $$ {#eq:cpsp-cut}
Đối đồng điều của các bó này trên $\mathbb{P}^n_k$ là đối đồng điều của chúng trên $X'$ và trên $X$ (@eq:shfc-closed). Dãy khớp dài chứa
$$ H^i(X', \mathcal{O}_{X'}(m)) \to H^i(X, \mathcal{O}_X(m)) \to H^{i+1}(X', \mathcal{O}_{X'}(m - d_r)) . $$

Với $0 < i < D$, các số $i$ và $i + 1$ nằm hoàn toàn giữa $0$ và $D + 1$. Vậy cả hai nhóm ở hai đầu bằng $0$ theo giả thiết quy nạp, và nhóm ở giữa bằng $0$. Với $i > D$, nhóm này bằng $0$ theo @lem:cpsp-dimension và @thm:shfc-vanishing. Đây là phần 2. Với $i = 0$, ta có $H^1(X', \mathcal{O}_{X'}(m - d_r)) = 0$, vì $1 < D + 1$. Vậy $H^0(X, \mathcal{O}_X(m))$ là đối hạt nhân của $f_r : R'_{m - d_r} \to R'_m$, tức là $R_m$. Đây là phần 1.

Cũng theo phép quy nạp này, mọi nhóm đều có số chiều hữu hạn trên $k$. Vậy $\chi$ được xác định, và nó cộng tính trong các dãy khớp. Do đó $\chi(\mathcal{O}_X(m)) = \chi(\mathcal{O}_{X'}(m)) - \chi(\mathcal{O}_{X'}(m - d_r))$. Trong tổng của phần 3, số hạng thứ nhất là tổng trên các $J$ có $r \notin J$, và số hạng thứ hai là tổng trên các $J$ có $r \in J$. Theo phần 2, chỉ còn lại $h^0$ và $h^D$, và điều này cho ta công thức cuối.
:::

::: corollary cor:cpsp-connected (Các giao đầy đủ là liên thông) {lean="none: phát biểu dùng các lược đồ con đóng của không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Một giao đầy đủ $X$ có số chiều ít nhất là $1$ thì có $H^0(X, \mathcal{O}_X) = k$. Lược đồ này khác rỗng và liên thông. Với mỗi trường $K \supseteq k$, lược đồ $X \times_k K$ cũng liên thông.
:::

::: proof
Mọi $d_j$ đều ít nhất là $1$, nên $R_0 = k$. Trên lược đồ rỗng, nhóm này sẽ bằng $0$. Nếu $X$ là hợp rời của hai tập mở khác rỗng thì hàm bằng $1$ trên tập thứ nhất và bằng $0$ trên tập thứ hai sẽ là một phần tử lũy đẳng khác $0$ và khác $1$. Trường $k$ không có phần tử nào như vậy. Một ánh xạ đơn ánh vẫn là đơn ánh sau phép $\otimes_k K$. Vậy các $f_j$ tạo thành một dãy chính quy trong $K[x_0, \dots, x_n]$, và $X \times_k K$ là một giao đầy đủ trên $K$.
:::

Trường hợp $\dim X = 0$ thì khác. Hai đường conic trong mặt phẳng có thể cắt nhau tại bốn điểm, và tập này không liên thông.

Chứng minh này cũng là một thuật toán. Phần sau đây của chương trình tính $h^0, \dots, h^D$ từ các số của $X'$ (`big`) và của phép xoắn của nó với $-d_r$ (`twisted`):

```go file=examples/G14/projective/projective.go region=intersection
// Intersection returns h^0, h^1, ... of O(m) on a complete intersection of dimension at least 1 in P^n whose equations
// have the given degrees.
func Intersection(n int, degrees []int, m int) []int {
    if len(degrees) == 0 {
        return LineBundle(n, m)
    }
    last := len(degrees) - 1
    d := degrees[last]
    big, twisted := Intersection(n, degrees[:last], m), Intersection(n, degrees[:last], m-d)
    top := len(big) - 1                 // the dimension before the last equation
    h := make([]int, top)               // the last equation makes the dimension smaller by 1
    h[0] = big[0] - twisted[0]          // the forms modulo the multiples of the last equation
    h[top-1] += twisted[top] - big[top] // the kernel on the top cohomology
    return h
}
```

## Siêu mặt và đường cong

::: proposition prop:cpsp-hypersurface (Siêu mặt) {lean="none: phát biểu dùng đối đồng điều của các bó xoắn Serre trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $n \geq 2$, cho $F \in k[x_0, \dots, x_n]$ là một dạng khác không, có bậc $d \geq 1$, và đặt $Y = V_+(F)$. Khi đó $h^i(\mathcal{O}_Y) = 0$ với $i \neq 0, n - 1$, và
$$ h^0(\mathcal{O}_Y) = 1 , \qquad h^{n-1}(\mathcal{O}_Y) = \binom{d-1}{n} . $$ {#eq:cpsp-hypersurface}
Với $n = 1$, ta có $h^0(\mathcal{O}_Y) = d$, và mọi nhóm khác bằng $0$.
:::

::: proof
Vành $S$ là một miền nguyên, nên $F$ là một dãy chính quy có một phần tử. Dãy @eq:cpsp-cut với $X' = \mathbb{P}^n_k$ và $m = 0$ cho ta
$$ H^{n-1}(\mathcal{O}) \to H^{n-1}(\mathcal{O}_Y) \xrightarrow{\ \delta\ } H^n(\mathcal{O}(-d)) \to H^n(\mathcal{O}) = 0 . $$
Với $n \geq 2$, nhóm thứ nhất bằng $0$. Vậy $\delta$ là một đẳng cấu, và $h^n(\mathcal{O}(-d)) = \binom{d-1}{n}$ theo @cor:cpsp-numbers. Các khẳng định khác nằm trong @thm:cpsp-intersection. Với $n = 1$, lược đồ $Y$ có số chiều $0$, và $H^0(\mathcal{O}(-d)) = 0$. Vậy $h^0(\mathcal{O}_Y) = h^0(\mathcal{O}) + h^1(\mathcal{O}(-d)) = 1 + (d - 1)$.
:::

Một nhóm khác không lại ứng với các đơn thức còn thiếu: $H^{n-1}(\mathcal{O}_Y)$ có một phần tử cơ sở cho mỗi đơn thức bậc $-d$ có mọi số mũ âm.

| $Y$ | $d$ | $\binom{d-1}{n}$ |
| --- | --- | --- |
| đường cong phẳng bậc ba, đường cong phẳng bậc bốn | $3$, $4$ | $h^1(\mathcal{O}_Y) = 1$, $3$ |
| mặt trong $\mathbb{P}^3$ | $3$, $4$, $5$ | $h^2(\mathcal{O}_Y) = 0$, $1$, $4$ |
| siêu mặt ba chiều trong $\mathbb{P}^4$ | $5$ | $h^3(\mathcal{O}_Y) = 1$ |

Với $n = 2$, số này là $\frac{(d-1)(d-2)}{2}$. Với một đường cong phẳng trơn trên một trường đóng đại số, số này là giống của đường cong trong G7 (@thm:cdiv-plane-genus). Công thức của mệnh đề đúng cho mọi đường cong phẳng, kể cả khi có các điểm kỳ dị hoặc các thành phần bội, trên mọi trường. Công thức này phù hợp với phép đếm trên hai mảnh afin trong @ex:cech-plane-curve.

::: example ex:cpsp-space-curves (Các đường cong là giao đầy đủ)
Cho $X \subset \mathbb{P}^3$ là một đường cong kiểu $(a, b)$. Phần 3 của định lý với $m = 0$ cho ta $\chi(\mathcal{O}_X) = 1 - \binom{3-a}{3} - \binom{3-b}{3} + \binom{3-a-b}{3}$. Ở đây $\binom{3-a}{3} = \frac{(3-a)(2-a)(1-a)}{6} = -\binom{a-1}{3}$. Với $h^0(\mathcal{O}_X) = 1$, ta được
$$ h^1(\mathcal{O}_X) = \binom{a+b-1}{3} - \binom{a-1}{3} - \binom{b-1}{3} . $$ {#eq:cpsp-space-curve}
Với các kiểu $(2, 3)$ và $(3, 3)$, số này là $4$ và $\binom{5}{3} = 10$. Với kiểu $(2, 2, 2)$ trong $\mathbb{P}^4$, ta có $\chi = 1 - 3\binom{2}{4} + 3\binom{0}{4} - \binom{-2}{4} = 1 - 5 = -4$, nên $h^1 = 5$.

Với kiểu $(2, 3)$, sau đây là mọi số ở gần $m = 0$. Công thức trong phần 3 là $\chi(\mathcal{O}_X(m)) = 6m - 3$.

| $m$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- | --- |
| $h^0(\mathcal{O}_X(m))$ | $0$ | $0$ | $1$ | $4$ | $9$ | $15$ |
| $h^1(\mathcal{O}_X(m))$ | $15$ | $9$ | $4$ | $1$ | $0$ | $0$ |

Bảng này cũng đối xứng, qua $m = \frac{1}{2}$. Lý do là một phép ghép cặp trên $X$, mà @exr:cpsp-hypersurface-pairing tìm ra cho các siêu mặt.
:::

::: example ex:cpsp-twisted-cubic (Đường bậc ba xoắn không phải là giao đầy đủ)
Cho $C \subset \mathbb{P}^3$ là đường bậc ba xoắn của @ex:lbd-twisted-cubic, tức là ảnh của $\mathbb{P}^1$ với $\mathcal{O}_C(1) = \mathcal{O}_{\mathbb{P}^1}(3)$. Vậy $\chi(\mathcal{O}_C(m)) = 3m + 1$ và $h^1(\mathcal{O}_C) = 0$. Một giao đầy đủ có số chiều $1$ trong $\mathbb{P}^3$ có hai phương trình (@lem:cpsp-dimension). Với một giao đầy đủ kiểu $(a, b)$, tổng trong phần 3 là một đa thức theo $m$ có số hạng đầu $ab\,m$. Thật vậy, tổng này áp dụng $f(m) \mapsto f(m) - f(m - a)$ và $f(m) \mapsto f(m) - f(m - b)$ vào một đa thức có số hạng đầu $\frac{m^3}{6}$. Vậy $ab = 3$, và kiểu là $(1, 3)$ sai khác thứ tự. Nhưng khi đó $h^1 = \binom{3}{3} = 1$ theo @eq:cpsp-space-curve. Do đó $C$ không phải là giao đầy đủ.
:::

::: check chk:cpsp-intersections

1. Tính $h^0(\mathcal{O}_X(2))$ và $h^2(\mathcal{O}_X)$ với một giao đầy đủ kiểu $(2, 2)$ trong $\mathbb{P}^4$.
2. Chứng minh phần 1 của @thm:cpsp-intersection dùng $r < n$ ở đâu?
3. Cho $X = V_+(x_0x_1, x_0x_2) \subset \mathbb{P}^3_k$. Dãy $x_0x_1, x_0x_2$ có là chính quy không? Số $\dim X$ là bao nhiêu?
4. Những $d$ nào có $h^2(\mathcal{O}_Y) = 10$ đối với một mặt $Y \subset \mathbb{P}^3$ bậc $d$?
:::

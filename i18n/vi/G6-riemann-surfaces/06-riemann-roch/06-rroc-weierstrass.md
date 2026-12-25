---
title: "Các điểm Weierstrass"
source: content/G6-riemann-surfaces/06-riemann-roch/06-rroc-weierstrass.md
source_hash: "08b639fc"
translator: agent
reviewed_by: ""
---

Với $n$ lớn, có một hàm chỉ có một cực điểm tại $p$, với cấp đúng bằng $n$. Với $n$ nhỏ, một số cấp bị thiếu. Những cấp nào bị thiếu có thể phụ thuộc vào $p$, và điều này làm nổi bật hữu hạn điểm của $X$.

## Các khoảng trống

::: definition def:rroc-gap (Khoảng trống)
Cho $p \in X$. Một số nguyên $n \geq 1$ là một **khoảng trống Weierstrass** tại $p$ nếu $l(np) = l((n - 1)p)$. Nói cách khác, không có hàm phân hình nào trên $X$ có cực điểm cấp đúng bằng $n$ tại $p$ mà không có cực điểm nào khác. Danh sách tăng dần các khoảng trống tại $p$ là **dãy khoảng trống** tại $p$.
:::

::: lean def:rroc-gap
:::

Tích của hai hàm có cực điểm cấp $m$ và $n$ tại $p$ có cực điểm cấp $m + n$ tại đó. Vậy các số $n \geq 0$ không phải khoảng trống đóng kín với phép cộng. Chúng lập thành *nửa nhóm các cấp cực điểm* tại $p$. Tại $\infty$ trên $y^2 = x^5 - 1$, nửa nhóm này được sinh bởi $2$ và $5$, là các cấp cực điểm của $x$ và $y$ (@fig:rroc-semigroup).

::: figure fig:rroc-semigroup {fig=g6-rroc-semigroup width=0.85}
Các cấp cực điểm tại $\infty$ của các hàm trên $y^2 = x^5 - 1$ không có cực điểm nào khác. Các chấm đặc là các cấp xuất hiện, kèm một hàm cho mỗi cấp. Hai chấm rỗng là các khoảng trống $1$ và $3$.
:::

::: proposition prop:rroc-gaps (Khoảng trống và vi phân) {lean="none: chứng minh dùng định lý Riemann-Roch, mà Mathlib không có"}
Cho $p \in X$.

1. Một số nguyên $n \geq 1$ là một khoảng trống tại $p$ khi và chỉ khi có một vi phân chỉnh hình trên $X$ có cấp $n - 1$ tại $p$.
2. Có đúng $g$ khoảng trống tại $p$, và chúng nằm giữa $1$ và $2g - 1$. Nếu $g \geq 1$ thì $1$ là một khoảng trống.
:::

::: proof
1. Hiệu của @eq:rroc-riemann-roch cho $np$ và cho $(n - 1)p$ là
$$ \big( l(np) - l((n - 1)p) \big) + \big( l(K - (n - 1)p) - l(K - np) \big) = 1 . $$ {#eq:rroc-gap-step}
Cả hai ngoặc đều bằng $0$ hoặc $1$. Vậy $n$ là một khoảng trống khi và chỉ khi ngoặc thứ hai bằng $1$. Theo @eq:rroc-omega-dimension, điều này có nghĩa là $\Omega((n - 1)p) \neq \Omega(np)$. Vì $n \geq 1$, một vi phân thuộc không gian thứ nhất mà không thuộc không gian thứ hai thì chỉnh hình và có cấp $n - 1$ tại $p$.
2. Như trong @lem:rroc-products, các phần tử khác không của $\Omega(X)$ có đúng $\dim \Omega(X) = g$ cấp khác nhau tại $p$. Mỗi cấp ít nhất bằng $0$ và nhiều nhất bằng $2g - 2$, vì một vi phân chỉnh hình khác không có $2g - 2$ không điểm, tính cả bội. Với $g \geq 1$, cấp $0$ xuất hiện theo @prop:rroc-canonical.
:::

Chẳng hạn, tại $\infty$ trên $y^2 = x^5 - 1$, vi phân $x \, dx/y$ có cấp $0$ và $dx/y$ có cấp $2$ theo @ex:rroc-pairing. Điều này lại cho các khoảng trống $1$ và $3$.

Danh sách khoảng trống thường gặp là $1, 2, \dots, g$.

::: definition def:rroc-weierstrass-point (Điểm Weierstrass) {lean="none: định nghĩa so sánh các khoảng trống với các số từ 1 đến g, với g là giống, mà Mathlib không có"}
Một điểm $p \in X$ là một **điểm Weierstrass** nếu các khoảng trống của nó không phải là các số $1, 2, \dots, g$.
:::

::: definition def:rroc-weight (Trọng số)
Cho $n_1 < n_2 < \dots < n_g$ là các khoảng trống tại $p$. *Trọng số* của $p$ là
$$ w(p) = \sum_{i = 1}^{g} (n_i - i) = \sum_{i = 1}^{g} n_i - \frac{g(g + 1)}{2} . $$ {#eq:rroc-weight}
:::

::: lean def:rroc-weight
:::

Vì $n_i \geq i$ nên $w(p) \geq 0$, và $w(p) > 0$ khi và chỉ khi $p$ là một điểm Weierstrass. Với $g = 0$ không có khoảng trống nào, và với $g = 1$ khoảng trống duy nhất là $1$. Vậy các mặt giống $0$ và $1$ không có điểm Weierstrass. Với $g \geq 2$, điểm $p$ là một điểm Weierstrass đúng khi $l(gp) \geq 2$, nghĩa là khi có một hàm khác hằng chỉ có một cực điểm tại $p$, với cấp nhiều nhất là $g$. Tại mọi điểm khác, cấp $g + 1$ của @thm:hodg-functions-exist là tốt nhất có thể.

## Tổng trọng số

::: theorem thm:rroc-weierstrass-weight (Tổng trọng số của các điểm Weierstrass) {lean="none: chứng minh dùng định lý Riemann-Roch và một định thức Wronski của các vi phân chỉnh hình, mà Mathlib không có"}
Trên một mặt Riemann compact $X$ giống $g$, chỉ có hữu hạn điểm là điểm Weierstrass, và
$$ \sum_{p \in X} w(p) = g^3 - g . $$ {#eq:rroc-total-weight}
Đặc biệt, mỗi mặt giống $g \geq 2$ đều có một điểm Weierstrass.
:::

::: proof
Với $g = 0$, cả hai vế đều bằng $0$. Cho $g \geq 1$, và cho $\omega_1, \dots, \omega_g$ là một cơ sở của $\Omega(X)$. Trong một bản đồ $z$, viết $\omega_j = h_j \, dz$, và đặt
$$ W_z = \det \big( h_j^{(i - 1)} \big)_{1 \leq i, j \leq g} , $$ {#eq:rroc-wronskian}
là định thức Wronski của $h_1, \dots, h_g$, với các đạo hàm theo $z$. Nó là một hàm chỉnh hình trên miền của bản đồ. Một cơ sở khác nhân nó với một hằng số khác không.

*Bước 1. Cấp của $W_z$ tại $p$ là $w(p)$.* Cho $z$ có tâm tại $p$. Theo @prop:rroc-gaps, ta có thể chọn cơ sở sao cho $h_j$ có cấp $n_j - 1$ tại $p$ và bắt đầu bằng $z^{n_j - 1}$. Khi đó
$$ h_j^{(i - 1)} = z^{n_j - i} \, e_{ij}(z) , \qquad e_{ij}(0) = (n_j - 1)(n_j - 2) \cdots (n_j - i + 1) , $$
với các $e_{ij}$ chỉnh hình. Khi $n_j < i$, tích này bằng $0$, và khẳng định chỉ nói rằng $h_j^{(i - 1)}$ chỉnh hình. Rút các lũy thừa của $z$ ra khỏi các cột và các hàng, ta được
$$ W_z = z^{\sum n_j - \sum i} \det(e_{ij}(z)) = z^{w(p)} \det(e_{ij}(z)) . $$
Số $e_{ij}(0)$ là giá trị tại $n_j$ của một đa thức bậc $i - 1$ với hệ số cao nhất bằng $1$. Bằng các phép biến đổi hàng, $\det(e_{ij}(0))$ trở thành định thức Vandermonde $\prod_{j < k} (n_k - n_j)$, và số này khác $0$. Vậy $W_z$ có cấp $w(p)$ tại $p$. Đặc biệt, $W_z$ không phải hàm $0$, và các không điểm của nó là các điểm Weierstrass trong bản đồ. Chúng không có điểm tụ, và $X$ compact, nên chỉ có hữu hạn điểm như vậy.

*Bước 2. Đổi bản đồ.* Cho $t$ là một bản đồ khác, viết $\omega_j = k_j \, dt$, và đặt $t' = dt/dz$. Khi đó $h_j = k_j \, t'$ và $\frac{d}{dz} = t' \, \frac{d}{dt}$. Bằng quy nạp,
$$ h_j^{(i - 1)} = (t')^i \, \frac{d^{\,i - 1} k_j}{dt^{\,i - 1}} + (\text{các số hạng với đạo hàm cấp thấp hơn của } k_j) , $$
trong đó các hệ số của các số hạng cấp thấp hơn không phụ thuộc vào $j$. Các phép biến đổi hàng khử các số hạng này. Vậy
$$ W_z = (t')^N \, W_t , \qquad N = 1 + 2 + \dots + g = \frac{g(g + 1)}{2} . $$ {#eq:rroc-wronskian-change}

*Bước 3. Phép đếm.* Cho $\omega_0$ là một vi phân phân hình khác không trên $X$, với $\omega_0 = h_0 \, dz$ trong bản đồ $z$. Trong một bản đồ khác, $\omega_0 = k_0 \, dt$ với $h_0 = k_0 \, t'$. Vậy $W_z/h_0^N = W_t/k_0^N$, và các thương này tạo thành một hàm phân hình trên $X$, khác $0$. Ước của nó có bậc $0$. Kết hợp với bước 1 và @thm:sdf-degree, ta được
$$ \sum_{p \in X} w(p) = N \sum_{p \in X} \operatorname{ord}_p \omega_0 = \frac{g(g + 1)}{2} \, (2g - 2) = g^3 - g . $$
Với $g \geq 2$, số này dương, nên có một $w(p)$ dương.
:::

Theo ngôn ngữ của Chương 5, $W$ là một lát cắt chỉnh hình của phân thớ đường $O(NK)$, có bậc $N(2g - 2)$.

## Các mặt siêu eliptic

::: proposition prop:rroc-genus-two (Giống 2) {lean="none: chứng minh dùng định lý Riemann-Roch và phương trình siêu eliptic của một mặt giống 2, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $2$, với một cơ sở $\omega_1, \omega_2$ của $\Omega(X)$. Hàm phân hình $f = \omega_1/\omega_2$ là một ánh xạ chỉnh hình $X \to \mathbb{P}^1$ bậc $2$. Vậy $X$ là siêu eliptic. Ánh xạ $f$ có sáu điểm phân nhánh. Chúng là các điểm Weierstrass của $X$, mỗi điểm có các khoảng trống $1, 3$ và trọng số $1$. Tại các điểm này, $f$ nhận sáu giá trị khác nhau, đó là các điểm rẽ nhánh của nó.
:::

::: proof
Đặt $K = \operatorname{div} \omega_2$. Theo @prop:rroc-canonical, $\omega_1$ và $\omega_2$ không có không điểm chung. Vậy $f$ khác hằng, và tại mỗi không điểm $p$ của $\omega_2$, nó có một cực điểm cấp $\operatorname{ord}_p \omega_2$. Do đó $\deg f = \deg K = 2$. Phần còn lại là trường hợp $g = 2$ của mệnh đề tiếp theo. Các điểm rẽ nhánh khác nhau, vì mỗi thớ của $f$ chứa nhiều nhất một điểm phân nhánh.
:::

@fig:rroc-genus-two minh họa ánh xạ $f$ và sáu điểm đó.

::: figure fig:rroc-genus-two {fig=g6-rroc-genus-two width=0.9}
Ánh xạ $f = \omega_1/\omega_2$ từ một mặt giống $2$ vào $\mathbb{P}^1$. Nó đồng nhất các điểm mà phép quay nửa vòng quanh trục đứt nét hoán đổi. Sáu điểm bất động trên trục (phía trên) là các điểm phân nhánh của $f$, và chúng là các điểm Weierstrass. Ảnh của chúng (phía dưới) là sáu điểm rẽ nhánh.
:::

::: proposition prop:rroc-hyperelliptic-weierstrass (Các điểm Weierstrass của một mặt siêu eliptic) {lean="none: chứng minh dùng định lý Riemann-Roch và cơ sở của các hàm trên y² = h(x) chỉ có cực điểm ở vô cực, mà Mathlib không có"}
Cho $f \colon X \to \mathbb{P}^1$ là một ánh xạ chỉnh hình bậc $2$ từ một mặt giống $g \geq 2$. Các điểm Weierstrass của $X$ là $2g + 2$ điểm phân nhánh của $f$. Tại mỗi điểm đó, các khoảng trống là $1, 3, 5, \dots, 2g - 1$, và trọng số là $g(g - 1)/2$.
:::

::: proof
Theo công thức Riemann-Hurwitz, $2g - 2 = 2 \cdot (-2) + b$, trong đó $b$ là số điểm phân nhánh, vì mỗi điểm có bội $2$. Vậy $b = 2g + 2$. Cho $p$ là một trong các điểm đó. Hàm $1/(f - f(p))$, hoặc chính $f$ nếu $f(p) = \infty$, chỉ có một cực điểm tại $p$, cấp $2$. Vậy $2$ không phải khoảng trống, và không số chẵn nào là khoảng trống. Theo @prop:rroc-gaps, $g$ khoảng trống nằm trong số $g$ số lẻ từ $1$ đến $2g - 1$, nên chúng chính là tất cả các số này. Trọng số là
$$ (1 + 3 + \dots + (2g - 1)) - \frac{g(g + 1)}{2} = g^2 - \frac{g(g + 1)}{2} = \frac{g(g - 1)}{2} . $$
Gộp lại, các điểm phân nhánh có trọng số $(2g + 2) \, g(g - 1)/2 = g^3 - g$. Đây là tổng trọng số, nên không có điểm Weierstrass nào khác.
:::

Vậy trên $y^2 = x^5 - 1$, các điểm Weierstrass là $\infty$ và năm điểm với $y = 0$. Tại mọi điểm khác, các khoảng trống là $1, 2$, và một hàm khác hằng không có cực điểm nào khác có cấp ít nhất $3$ tại đó, như Mục 4.7 đã báo trước.

## Hai đường bậc bốn phẳng

Cho $C$ là một đường bậc bốn phẳng trơn, nên $g = 3$ và tổng trọng số là $24$. Cho $p \in C$, và chọn tọa độ sao cho $p$ nằm trong phần afin $Z \neq 0$. Theo @prop:rroc-plane-differentials, các vi phân chỉnh hình là các $P \, dx/f_y$ với $\deg P \leq 1$. Vì $dx/f_y$ không có không điểm trong phần afin, cấp của $P \, dx/f_y$ tại $p$ bằng cấp của $P$ trên $C$ tại $p$. Cấp này bằng $0$ nếu $P$ là hằng hoặc đường thẳng $P = 0$ không đi qua $p$. Nó bằng $1$ nếu đường thẳng cắt $C$ tại $p$ mà không tiếp xúc. Với tiếp tuyến, nó là cấp tiếp xúc $m \geq 2$. Vậy các khoảng trống và trọng số là
$$ 1, \ 2, \ m + 1 , \qquad w(p) = m - 2 . $$ {#eq:rroc-quartic-weight}
Các điểm Weierstrass của $C$ là các *điểm uốn* của nó, tức là các điểm với $m \geq 3$.

::: example ex:rroc-fermat (Đường bậc bốn Fermat)
Cho $C$ là đường cong $x^4 + y^4 + z^4 = 0$. Tại một điểm $(0 : b : c)$ của $C$, tiếp tuyến là $b^3 y + c^3 z = 0$. Các điểm của nó là $(x : t c^3 : -t b^3)$, và tại đó $x^4 + y^4 + z^4 = x^4 + t^4 (c^{12} + b^{12}) = x^4$, vì $c^4 = -b^4$. Vậy $m = 4$ và trọng số là $2$. Có bốn điểm như vậy, và theo tính đối xứng, có $12$ điểm có một tọa độ bằng $0$. Tổng trọng số của chúng là $24$. Vậy đường bậc bốn Fermat có đúng $12$ điểm Weierstrass, mỗi điểm có trọng số $2$.
:::

::: example ex:rroc-klein (Đường bậc bốn Klein)
Cho $C$ là đường cong $x^3 y + y^3 z + z^3 x = 0$. Tại $(0 : 1 : 0)$, trong bản đồ $y = 1$, ta có $z = -x^3 + \cdots$, nên tiếp tuyến $z = 0$ có $m = 3$. Theo phép đối xứng $\beta$ của @eq:brc-klein-maps, ba điểm tọa độ là các điểm uốn có trọng số $1$. Các điểm khác có tổng trọng số $21$.

Các ánh xạ song chỉnh hình bảo toàn trọng số. Theo @prop:brc-klein-automorphisms, $C$ có một nhóm $G$ gồm $21$ tự đẳng cấu, sinh bởi $\alpha$ cấp $7$ và $\beta$ cấp $3$ với $\beta \alpha \beta^{-1} = \alpha^4$. Các phần tử của $\langle \alpha \rangle$, trừ phần tử đơn vị, chỉ giữ cố định các điểm tọa độ. Do $\alpha^k \beta \alpha^{-k} = \alpha^{-3k} \beta$, $14$ phần tử còn lại liên hợp với $\beta$ hoặc với $\beta^{-1}$, hai phần tử có cùng các điểm bất động. Các điểm bất động của $\beta$ trên $C$ là $(1 : \lambda : \lambda^2)$ với $\lambda^2 + \lambda + 1 = 0$. Tại đó gradient của phương trình là $(1 + 3 \lambda)(1, 1, 1)$, nên tiếp tuyến là $x + y + z = 0$. Với $z = -x - y$, phương trình trở thành $-(x^2 + xy + y^2)^2 = 0$. Vậy đường thẳng này tiếp xúc với $C$ tại cả hai điểm bất động với $m = 2$, và chúng không phải điểm uốn.

Vì $G$ biến điểm uốn thành điểm uốn, không phần tử nào của $G$ ngoài phần tử đơn vị giữ cố định một điểm uốn nằm ngoài các điểm tọa độ. Các điểm uốn này lập thành các quỹ đạo gồm $21$ điểm có cùng trọng số. Vì tổng là $21$, chỉ có một quỹ đạo, với trọng số $1$. Đường bậc bốn Klein có đúng $24$ điểm Weierstrass, mỗi điểm có trọng số $1$ (@fig:rroc-flexes).
:::

::: figure fig:rroc-flexes {fig=g6-rroc-flexes width=0.6}
Các điểm thực của đường bậc bốn Klein trong mặt phẳng $x + y + z = 1$, được vẽ sao cho phép quay $\beta$ là phép quay một phần ba vòng. Các chấm là sáu điểm uốn thực, do máy tính tìm ra từ các đạo hàm cấp hai. Ba trong số đó là các điểm tọa độ, có vẽ kèm các tiếp tuyến. Còn $18$ điểm uốn kia không thực.
:::

## Tính khoảng trống bằng máy tính

::: algorithm alg:rroc-semigroup (Khoảng trống và trọng số từ các cấp cực điểm)
Đầu vào: các số nguyên dương $s_1, \dots, s_k$ có ước chung lớn nhất bằng $1$, sinh ra nửa nhóm các cấp cực điểm tại $p$.

Đầu ra: các khoảng trống tại $p$ và trọng số của $p$.

1. Đánh dấu $0$ là đạt được. Với $n = 1, 2, \dots$, đánh dấu $n$ là đạt được nếu $n - s_i$ đạt được với một $s_i \leq n$ nào đó. Nếu không, $n$ là một khoảng trống.
2. Dừng lại khi đã có $\min_i s_i$ số liên tiếp đạt được.
3. Cho $g$ là số khoảng trống. Trọng số bằng tổng của chúng trừ đi $g(g + 1)/2$.
:::

::: lean alg:rroc-semigroup
:::

Bước 2 đúng, vì mọi số lớn hơn đều bằng một trong các số liên tiếp đó cộng với một bội của $\min_i s_i$. Với $2$ và $5$, đầu ra là $1, 3$ và trọng số $1$.

::: algorithm alg:rroc-table (Bảng của định lý)
Đầu vào: một giống $g \geq 0$ và một số nguyên $N$.

Đầu ra: với $n = 0, 1, \dots, N$, các số $l(D)$, $l(K - D)$ và $\deg D + 1 - g$ cho $D = n \infty$ trên $y^2 = h(x)$, trong đó $h$ có các nghiệm phân biệt và $\deg h = 2g + 1$.

1. Tìm các khoảng trống của nửa nhóm sinh bởi $2$ và $2g + 1$ bằng @alg:rroc-semigroup.
2. Với $m \geq 0$, cho $l(m)$ là số các số nguyên từ $0$ đến $m$ không phải khoảng trống. Với $m < 0$, đặt $l(m) = 0$.
3. Với mỗi $n$, xuất ra $l(n)$, $l(2g - 2 - n)$ và $n + 1 - g$.
:::

::: lean alg:rroc-table
:::

Bước 3 dùng $K = (2g - 2) \infty$, ước của $dx/y$. Với $g = 0$, các phần tử sinh là $2$ và $1$, và $x$, $y$ là các hàm trên $\mathbb{P}^1$ có các cấp cực điểm này. Các hàm `Gaps` và `Table` của gói Go `riemannroch` thực hiện điều này.

```go file=examples/G6/riemannroch/riemannroch.go region=gaps
// Gaps returns the gaps of the semigroup generated by the positive integers
// gens, whose greatest common divisor must be 1, in increasing order.
func Gaps(gens []int) []int {
    least := slices.Min(gens)
    reached := []bool{true}
    var gaps []int
    for n, run := 1, 1; run < least; n++ {
        ok := false
        for _, s := range gens {
            ok = ok || s <= n && reached[n-s]
        }
        reached = append(reached, ok)
        if ok {
            run++
        } else {
            run = 0
            gaps = append(gaps, n)
        }
    }
    return gaps
}

// Weight returns the sum of the gaps minus g(g+1)/2, where g is their number.
func Weight(gaps []int) int {
    w := 0
    for i, n := range gaps {
        w += n - (i + 1)
    }
    return w
}
```

::: check chk:rroc-weierstrass
1. Tìm các khoảng trống và trọng số tại một điểm có nửa nhóm các cấp cực điểm sinh bởi $3$ và $4$. Điều này ứng với giống nào?
2. Chứng minh rằng $n = 2g - 1$ là một khoảng trống tại $p$ khi và chỉ khi $K \sim (2g - 2) p$.
3. Mặt $y^2 = x^7 - 1$ có bao nhiêu điểm Weierstrass, và trọng số của mỗi điểm bằng bao nhiêu?
:::

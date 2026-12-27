---
title: "Các nghiệm xem như hàm"
source: content/N15-several-complex-variables/07-weierstrass-preparation/07-wprp-puiseux.md
source_hash: "28f8d7f5"
translator: agent
reviewed_by: ""
---

Các hệ số của một đa thức Weierstrass chỉnh hình theo $z'$. Các không điểm của nó thì không nhất thiết như vậy. Ở đâu ta có thể chọn chúng là các hàm chỉnh hình, và điều gì xảy ra tại các điểm khác?

::: proposition prop:wprp-discriminant (Biệt thức) {lean="none: thư viện có biệt thức của đa thức; phát biểu về các mầm là mới"}
Cho $W$ là một đa thức Weierstrass theo $z_n$ có bậc $k \ge 1$, cho $P = P' \times D$ tốt đối với $W$, và gọi $w_1(z'), \dots, w_k(z')$ là các không điểm của $W(z', \cdot)$ với $z' \in P'$. Đặt
$$ \Delta(z') = \prod_{i < j} (w_i(z') - w_j(z'))^2 . $$ {#eq:wprp-discriminant}

1. Hàm $\Delta$ chỉnh hình trên $P'$.
2. Hàm $\Delta$ không đồng nhất bằng $0$ khi và chỉ khi $W$ không có nhân tử bội trong $\mathcal{O}_n$: không có $p \in \mathcal{O}_n$ nào với $p(0) = 0$ sao cho $p^2$ chia hết $W$.
3. Cho $c' \in P'$ với $\Delta(c') \ne 0$. Khi đó có một lân cận $U'$ của $c'$ và các hàm chỉnh hình $h_1, \dots, h_k$ trên $U'$ với $W = \prod_i (z_n - h_i(z'))$ trên $U' \times \mathbb{C}$. Các giá trị của chúng tại mỗi điểm của $U'$ khác nhau.
:::

::: proof
1. Tích $\prod_{i < j}(w_j - w_i)$ là định thức của ma trận có các phần tử $w_j^{i - 1}$. Nhân ma trận này với chuyển vị của nó: $\Delta = \det (s_{i + j - 2})_{i, j = 1, \dots, k}$ với các tổng lũy thừa $s_m = \sum_l w_l^m$. Các tổng này chỉnh hình theo @eq:wprp-power-sums.
2. Giả sử $p^2$ chia hết $W$ với $p(0) = 0$. Khi đó $p$ chính quy theo $z_n$ với cấp $\ge 1$. Vậy $W(z', \cdot)$ có một không điểm cấp ít nhất là 2 với mỗi $z'$ nhỏ, và $\Delta = 0$ ở gần $0$, do đó trên $P'$. Theo chiều ngược lại, giả sử $W$ không có nhân tử bội. Như trong chứng minh của @prop:wprp-coprime, $W$ là một tích của các đa thức monic bất khả quy trong $\mathcal{O}_{n - 1}[z_n]$. Chúng khác nhau, và chúng bất khả quy trên trường các thương $K$. Trong đặc số 0, một đa thức bất khả quy không có nghiệm bội trong một mở rộng của $K$, theo @thm:sepn-multiple-root, và hai đa thức monic bất khả quy khác nhau không có nghiệm chung. Vậy $W$ có $k$ nghiệm khác nhau trong một mở rộng của $K$, và biệt thức của nó (@def:cgal-discriminant) khác $0$. Các hằng đẳng thức Newton và định thức biểu diễn biệt thức này qua các hệ số của $W$ theo cùng một cách như $\Delta$. Vậy biệt thức này là mầm của $\Delta$.
3. Tại $(c', w_i(c'))$, ta có $W = 0$ và $\partial_nW \ne 0$. Theo định lý hàm ẩn (@thm:hsev-inverse), có một hàm chỉnh hình $h_i$ ở gần $c'$ với $h_i(c') = w_i(c')$ và $W(z', h_i(z')) = 0$. Ở gần $c'$, $k$ giá trị $h_i(z')$ khác nhau, nên chúng là tất cả các không điểm của $W(z', \cdot)$.
:::

Với $W = w^2 + a_1w + a_2$, biệt thức là $a_1^2 - 4a_2$. Với hàm $e^w - 1 - w + z$ trong @sec:wprp-opening, biệt thức là
$$ \Delta(z) = -8z + \frac{8}{9}z^2 - \frac{16}{405}z^3 + \cdots . $$
Vậy ở gần $z = 0$, hai không điểm khác nhau với $z \ne 0$. Với $w^3 + aw + b$ trên $\mathcal{O}_2$, với các tọa độ $(a, b)$, biệt thức là $-4a^3 - 27b^2$ theo @prop:cgal-cubic-formula.

Đa thức $w^3 - 3w + 2z$ không phải là một đa thức Weierstrass, vì với $z = 0$ nó là $w^3 - 3w$. Nhưng @eq:wprp-discriminant có nghĩa với mỗi đa thức monic theo $z_n$ có các hệ số là hàm chỉnh hình của $z'$. Phần 1 của @prop:wprp-discriminant cũng đúng, vì theo các hằng đẳng thức Newton, các tổng lũy thừa là các đa thức của các hệ số. Phần 3 đúng với cùng chứng minh. @fig:wprp-discriminant cho thấy ví dụ này.

::: figure fig:wprp-discriminant {fig=n15-wprp-discriminant width=0.95}
Các không điểm của $w^3 - 3w + 2z$ với $z$ thực, vẽ thành một đường cong trên đường thẳng $z$. Biệt thức là $108(1 - z^2)$. Trên $z = 1$ và $z = -1$, hai không điểm gặp nhau. Trên mỗi điểm khác, các không điểm khác nhau, và ở gần điểm đó chúng là các hàm chỉnh hình của $z$. Với $|z| > 1$, hai trong số chúng không phải là số thực.
:::

## Một vòng quanh gốc

Bây giờ cho $n = 2$. Biệt thức của một đa thức $W$ không có nhân tử bội là một hàm của một biến $z$ và không đồng nhất bằng $0$. Vậy có $R > 0$ sao cho $\Delta(z) \ne 0$ với $0 < |z| < R$. Trên đĩa thủng này, các không điểm về mặt địa phương là các hàm chỉnh hình. Ta theo dõi chúng trên một đường tròn quanh $0$. Sau một vòng, ta có cùng tập không điểm, nhưng mỗi không điểm có thể đã chuyển tới chỗ của một không điểm khác.

Lấy $W = w^3 - z^2$. Với $z = re^{i\theta}$, các không điểm là $r^{2/3}e^{2i\theta/3}$ nhân với ba căn bậc ba của 1. Sau một vòng, mỗi không điểm được nhân với $e^{4\pi i/3}$. Vậy ba không điểm đổi chỗ theo một chu trình, xem @fig:wprp-loop. Sau ba vòng, mỗi không điểm trở về chỗ của mình, và đã đi hai lần quanh $0$. Với $z = t^3$, không điểm là $t^2$, một hàm chỉnh hình của $t$.

::: figure fig:wprp-loop {fig=n15-wprp-loop width=1.0}
Các không điểm của $w^3 - z^2$ trong một vòng. Bên trái: $z$ đi một vòng trên đường tròn. Bên phải: mỗi không điểm đi $\frac23$ của một vòng đầy đủ, và kết thúc tại chỗ của một không điểm khác. Đường đi của các không điểm được vẽ thành các đường xoắn ốc cạnh đường tròn.
:::

::: definition def:wprp-puiseux (Chuỗi Puiseux) {lean="none: thư viện không có các chuỗi Puiseux hội tụ"}
Một **chuỗi Puiseux** theo $z$ là một biểu thức $\sum_{j \ge m} c_jz^{j/d}$ với $d \ge 1$, $m \in \mathbb{Z}$ và $c_j \in \mathbb{C}$, trong đó $\sum_{j \ge m} c_jt^j$ hội tụ với $t \ne 0$ nhỏ. Ta đồng nhất $z^{1/d}$ với $(z^{1/(de)})^e$ với mỗi $e \ge 1$. *Cấp* của chuỗi là số $j/d$ nhỏ nhất với $c_j \ne 0$, và là $\infty$ đối với chuỗi $0$.
:::

Vậy một chuỗi Puiseux là $h(z^{1/d})$ với một hàm $h$ chỉnh hình ở gần $0$ hoặc có một cực điểm tại đó. Tại một điểm $z \ne 0$ có $d$ giá trị của căn $z^{1/d}$. Chúng cho các giá trị $h(\zeta t)$ với $t^d = z$ và $\zeta^d = 1$.

::: theorem thm:wprp-puiseux (Định lý Puiseux) {lean="none: dựa trên prop:wprp-discriminant"}
Cho $W \in \mathcal{O}_1[w]$ là một đa thức Weierstrass có bậc $d \ge 1$ và bất khả quy trong $\mathcal{O}_2$.

1. Có một hàm $h$ chỉnh hình ở gần $0 \in \mathbb{C}$, với $h(0) = 0$ và
$$ W(t^d, w) = \prod_{\zeta^d = 1} (w - h(\zeta t)) $$ {#eq:wprp-puiseux}
với mọi $t$ gần $0$ và mọi $w \in \mathbb{C}$. Vậy các không điểm của $W$ là các giá trị của chuỗi Puiseux $h(z^{1/d})$. Với $t \ne 0$ gần $0$, $d$ số $h(\zeta t)$ khác nhau.
2. Nếu $h_1$ cũng có tính chất @eq:wprp-puiseux, thì $h_1(t) = h(\zeta t)$ với một $\zeta$ nào đó thỏa mãn $\zeta^d = 1$.
:::

Kế hoạch của chứng minh: ánh xạ $z = e^s$ trải đĩa thủng thành một nửa mặt phẳng, và trên đó các không điểm là $d$ hàm chỉnh hình toàn cục. Một vòng là phép tịnh tiến $s \mapsto s + 2\pi i$, và phép này hoán vị các hàm đó. Một chu trình của hoán vị này cho một nhân tử của $W$. Vậy chỉ có một chu trình. Các hàm của nó có chu kỳ $2\pi i d$, và chúng là các hàm của $e^{s/d}$.

::: proof
*Nửa mặt phẳng.* Cho $\{|z| < R\} \times D(0, \rho)$ tốt đối với $W$, với $\Delta(z) \ne 0$ khi $0 < |z| < R$. Điều này làm được theo @prop:wprp-discriminant, vì $W$ bất khả quy. Đặt $H = \{s : \operatorname{Re} s < \log R\}$. Với $s \in H$, $d$ không điểm của $W(e^s, \cdot)$ khác nhau, và ở gần mỗi $s \in H$ chúng là các giá trị của $d$ hàm chỉnh hình $h_i$ theo $s$ có các giá trị khác nhau. Bắt đầu tại một điểm $s_0$ với một trong các hàm này. Hàm này có thể thác triển dọc mỗi đường trong $H$. Để thấy điều đó, ta phủ đường này bằng hữu hạn đĩa có các hàm như vậy. Phần chung của hai đĩa là liên thông, nên trên đó mỗi hàm của đĩa thứ nhất trùng với đúng một hàm của đĩa thứ hai. Tập $H$ lồi, nên đơn liên. Theo @thm:gz-monodromy, có các hàm chỉnh hình $\varphi_1, \dots, \varphi_d$ trên $H$ bắt đầu tại $s_0$ với $d$ không điểm. Theo định lý đồng nhất, $W(e^s, \varphi_i(s)) = 0$ trên $H$. Ở đâu $\varphi_i$ và $\varphi_j$ có cùng giá trị, thì ở gần đó chúng trùng nhau, và do đó trùng nhau khắp nơi. Vậy với $i \ne j$, các giá trị của chúng khác nhau trên toàn bộ $H$, và
$$ W(e^s, w) = \prod_{i = 1}^{d} (w - \varphi_i(s)) , \qquad s \in H . $$

*Phép tịnh tiến.* Hàm $\varphi_i(s + 2\pi i)$ lại là một không điểm liên tục của $W(e^s, \cdot)$, nên nó là $\varphi_{\tau(i)}(s)$ với một chỉ số $\tau(i)$ không phụ thuộc vào $s$. Ánh xạ $\tau$ là một hoán vị của $\{1, \dots, d\}$. Gọi $T$ là quỹ đạo của $1$ dưới $\tau$. Các hệ số của
$$ V(s, w) = \prod_{i \in T} (w - \varphi_i(s)) $$
chỉnh hình trên $H$ và có chu kỳ $2\pi i$. Vậy chúng là các hàm của $z = e^s$. Ở gần mỗi điểm, chúng chỉnh hình theo $z$, vì về mặt địa phương $s$ là một lôgarit chỉnh hình của $z$. Chúng bị chặn, vì $|\varphi_i| < \rho$. Theo @thm:laur-riemann-removable, chúng thác triển chỉnh hình tới $z = 0$. Vậy $V$ là một đa thức monic trong $\mathcal{O}_1[w]$. Điều tương tự đúng với tích theo các chỉ số còn lại, nên $V$ chia hết $W$ trong $\mathcal{O}_1[w]$. Theo @lem:wprp-factors, $W$ bất khả quy trong vành này, nên $V = W$, và $T$ có $d$ phần tử.

*Chuỗi.* Bây giờ $\varphi_1(s + 2\pi i j) = \varphi_{\tau^j(1)}(s)$ chạy qua mọi không điểm khi $j = 0, \dots, d - 1$, và $\varphi_1$ có chu kỳ $2\pi i d$. Vậy $\varphi_1(s) = h(e^{s/d})$ với một hàm $h$ chỉnh hình và bị chặn với $0 < |t| < R^{1/d}$. Hàm này thác triển tới $t = 0$. Với $t = e^{s/d}$, ta được $\varphi_1(s + 2\pi i j) = h(e^{2\pi i j/d}t)$, và đây là @eq:wprp-puiseux với $t \ne 0$. Theo tính liên tục, đẳng thức đúng với $t = 0$. Khi đó $w^d = W(0, w) = (w - h(0))^d$, nên $h(0) = 0$.

*Tính duy nhất.* Với $t \ne 0$ nhỏ, số $h_1(t)$ là một không điểm của $W(t^d, \cdot)$, nên nó là $h(\zeta t)$ với đúng một $\zeta$. Các tập gồm những $t$ thuộc về các $\zeta$ khác nhau là đóng trong đĩa thủng, rời nhau và có số lượng hữu hạn. Đĩa thủng là liên thông, nên chỉ một $\zeta$ xuất hiện.
:::

Một đa thức Weierstrass không bất khả quy là một tích của các đa thức bất khả quy, và mỗi nhân tử có số $d$ riêng của nó. Vậy mọi không điểm của đa thức ban đầu là các chuỗi Puiseux theo $z$.

## Đa giác Newton

Làm thế nào để tìm số hạng đầu tiên của một chuỗi Puiseux? Lấy $W = w^3 - 3zw + z^2$. Nếu $w \sim cz^\lambda$ với $c \ne 0$, thì ba số hạng có các cấp $3\lambda$, $1 + \lambda$ và $2$. Hai cấp nhỏ nhất phải bằng nhau, vì nếu không thì số hạng có cấp nhỏ nhất không có gì để triệt tiêu nó. Có hai khả năng, $\lambda = \frac12$ và $\lambda = 1$. Đa giác Newton cho thấy điều này với mỗi đa thức. Vẽ các điểm $(i, \operatorname{ord} b_i)$ ứng với các hệ số $b_i(z)$ của $w^i$. Một hệ số $b_i = 0$ không cho điểm nào. Biên dưới của bao lồi của chúng là *đa giác Newton*, xem @fig:wprp-newton.

::: figure fig:wprp-newton {fig=n15-wprp-newton width=1.0}
Bên trái: đa giác Newton của $w^3 - 3zw + z^2$. Cạnh có hệ số góc $-\frac12$ ứng với hai không điểm cấp $\frac12$, và cạnh có hệ số góc $-1$ ứng với một không điểm cấp 1. Bên phải: đa giác của $w^4 - 2z^3w^2 - 4z^5w + z^6 - z^7$ có một cạnh có hệ số góc $-\frac32$. Điểm $(1, 5)$ nằm phía trên cạnh này.
:::

::: proposition prop:wprp-newton (Các số hạng đầu tiên từ đa giác Newton) {lean="none: dựa trên thm:wprp-puiseux"}
Cho $W = \sum_{i = 0}^{k} b_i(z)w^i$ là một đa thức Weierstrass trong $\mathcal{O}_1[w]$ với $b_k = 1$ và $b_0 \ne 0$. Gọi $\alpha_1, \dots, \alpha_k$ là các không điểm của nó dưới dạng các chuỗi Puiseux, lặp lại theo cấp của chúng. Cho $\lambda > 0$.

1. Số không điểm có cấp $\lambda$ là độ dài $i_2 - i_1$ của cạnh có hệ số góc $-\lambda$ của đa giác Newton, từ $(i_1, \operatorname{ord} b_{i_1})$ tới $(i_2, \operatorname{ord} b_{i_2})$. Nếu không có cạnh nào như vậy, thì không có không điểm nào có cấp $\lambda$.
2. Các hệ số đầu tiên $c$ của những không điểm $cz^\lambda + \cdots$ này là $i_2 - i_1$ không điểm, lặp lại theo cấp của chúng, của $\sum_i \beta_iX^{i - i_1}$. Tổng lấy theo các điểm trên cạnh, và $\beta_i$ là hệ số đầu tiên của $b_i$.
:::

::: proof
Sắp thứ tự các không điểm sao cho các cấp của chúng thỏa mãn $\lambda_1 \le \dots \le \lambda_k$, và gọi $c_1, \dots, c_k$ là các hệ số đầu tiên của chúng. Sai khác dấu, $b_{k - j}$ là đa thức đối xứng sơ cấp $e_j$ của các không điểm. Mỗi số hạng của nó có cấp ít nhất là $m_j = \lambda_1 + \dots + \lambda_j$. Nếu $j = k$ hoặc $\lambda_j < \lambda_{j + 1}$, thì đúng một số hạng có cấp này, nên $\operatorname{ord} b_{k - j} = m_j$. Với $j = 0$, ta có $b_k = 1$ và $m_0 = 0$. Nối các điểm $(k - j, m_j)$ với $j = 0, \dots, k$. Ta được một đường gấp khúc lồi, vì các $\lambda_j$ không giảm. Các đỉnh của nó nằm trong số các điểm với $j = 0$, $j = k$ hoặc $\lambda_j < \lambda_{j + 1}$. Độ dài của cạnh có hệ số góc $-\lambda$ của nó là số các $j$ với $\lambda_j = \lambda$. Mọi điểm $(i, \operatorname{ord} b_i)$ nằm trên đường này hoặc ở phía trên nó, và các đỉnh của đường này nằm trong số các điểm đó. Vậy đường này là đa giác Newton.

Với phần 2, gọi $\lambda_{q + 1} = \dots = \lambda_{q + l} = \lambda$ ứng với các không điểm có cấp $\lambda$. Với $0 \le j \le l$, hệ số ứng với cấp $m_{q + j}$ trong $e_{q + j}$ là $c_1 \cdots c_q$ nhân với đa thức đối xứng sơ cấp $e_j(c_{q + 1}, \dots, c_{q + l})$. Kể cả dấu, tổng trong phần 2 là một hằng số nhân với $\prod_{j = 1}^{l} (X - c_{q + j})$.
:::

::: example ex:wprp-cubic (Hai số hạng của mỗi không điểm)
Với $w^3 - 3zw + z^2$, cạnh có hệ số góc $-\frac12$ cho $X^2 - 3 = 0$, và cạnh có hệ số góc $-1$ cho $-3X + 1 = 0$. Vậy các không điểm bắt đầu bằng $\pm\sqrt3 \, z^{1/2}$ và $\frac13z$. Ta viết phương trình thành $w = \frac{z}{3} + \frac{w^3}{3z}$ và thay số hạng đầu tiên của không điểm nhỏ vào vế phải:
$$ w_1 = \frac{z}{3} + \frac{z^2}{81} + \cdots . $$
Có đúng một không điểm loại này, nên $w - w_1$ là một nhân tử của $W$. Với các không điểm còn lại, đặt $w = \pm\sqrt3 \, z^{1/2} + bz + \cdots$. Hệ số của $z^2$ trong $W$ là $3 \cdot 3b - 3b + 1$, nên $b = -\frac16$ và
$$ w_{2, 3} = \pm\sqrt3 \, z^{1/2} - \frac{z}{6} + \cdots . $$
Tổng của ba không điểm phải bằng $0$, và $\frac13 - \frac16 - \frac16 = 0$. Với $z = 0.001$, hai số hạng cho $0.054606$, $-0.054939$ và $0.000333346$. Một lời giải số cho $0.054605$, $-0.054938$ và $0.000333346$.
:::

Đoạn mã sau tìm các cạnh. Nó bắt đầu ở đầu mút bên phải $(k, 0)$. Trong các đường thẳng nối điểm này với các điểm ở bên trái, nó chọn đường đi lên ít nhất sau mỗi bước sang trái, rồi đi tiếp từ điểm xa nhất trên đường đó.

```go file=examples/N15/weierstrass/weierstrass.go region=polygon
// Polygon returns the edges of the lower boundary of the convex hull of the
// points (i, order[i]), from the right to the left. Here order[i] is the
// order of the coefficient of w^i, and it is negative if that is 0.
func Polygon(order []int) []Edge {
    var edges []Edge
    for i := len(order) - 1; i > 0; {
        next, best := -1, new(big.Rat)
        for j := i - 1; j >= 0; j-- {
            if order[j] < 0 {
                continue
            }
            slope := big.NewRat(int64(order[j]-order[i]), int64(i-j))
            if next < 0 || slope.Cmp(best) <= 0 {
                next, best = j, slope
            }
        }
        if next < 0 { // the other coefficients are 0, and so are i roots
            break
        }
        edges = append(edges, Edge{i - next, best})
        i = next
    }
    sort.Slice(edges, func(a, b int) bool {
        return edges[a].Order.Cmp(edges[b].Order) < 0
    })
    return edges
}
```

::: check chk:wprp-puiseux
1. Hoán vị nào của các không điểm của $w^4 - z^2$ ứng với một vòng? Đa thức này có bất khả quy không?
2. Đa giác Newton của $w^2 - z^3$ có một cạnh. Hệ số góc và độ dài của cạnh này là gì, và cạnh này cho chuỗi Puiseux nào?
:::

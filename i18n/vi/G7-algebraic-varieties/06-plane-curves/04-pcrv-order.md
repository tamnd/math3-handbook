---
title: "Điểm trơn"
source: content/G7-algebraic-varieties/06-plane-curves/04-pcrv-order.md
source_hash: "0972e683"
translator: agent
reviewed_by: ""
---


## Cấp trên một đường tròn

Xét đường tròn $x^2 + y^2 = 1$ gần điểm $(1, 0)$, với $\operatorname{char} k \ne 2$. Các hàm $y$ và $x - 1$ đều triệt tiêu ở đó. Trên đường tròn $(x - 1)(x + 1) = -y^2$. Vậy $x - 1$ là $y^2$ nhân với phần tử khả nghịch $-1/(x + 1)$ của vành địa phương, và tập không điểm của nó là tiếp tuyến. Tại một điểm trơn mọi hàm đều có thể được so sánh với một hàm theo cách này.

::: theorem thm:pcrv-dvr (Vành địa phương tại một điểm trơn) {lean="none: Mathlib has discrete valuation rings, but no local ring of a plane curve at a smooth point to compare with them"}
Cho $F$ là một dạng khác hằng trong $k[x, y, z]$, hoặc cho $f$ là một đa thức khác hằng trong $k[x, y]$, không có nhân tử bội. Cho $C$ là đa tạp $V(F)$ hoặc $V(f)$, và cho $p$ là một điểm trơn của $C$. Khi đó vành địa phương $\mathcal{O}_{C, p}$ là một vành định giá rời rạc. Phương trình của mọi đường thẳng đi qua $p$ khác tiếp tuyến là một phần tử đơn trị hóa.
:::

Với một dạng ta dùng một phần afin chứa $p$. Đặc số của $k$ là tùy ý.

::: proof
Dời $p$ về gốc tọa độ của một phần afin, và cho $f$ là phương trình ở đó. Nó không có nhân tử bội, và chỉ một thành phần đi qua $p$ (@prop:tspc-one-component). Theo @prop:pcrv-local-ring $\mathcal{O}_{C, p} = R/(f)$ với $R = k[x, y]_{(x, y)}$. Vành $R$ là chính quy có số chiều $2$ (@prop:rlr-polynomial-local). Đặt $\mathfrak{n} = (x, y)R$ là iđêan tối đại của nó. Theo @prop:pcrv-simple phần thấp nhất $f_1$ của $f$ có bậc $1$. Lớp của $f$ trong $\mathfrak{n}/\mathfrak{n}^2 = kx \oplus ky$ là $f_1 \ne 0$, vậy $f \notin \mathfrak{n}^2$. Theo @cor:rlr-hypersurface vành $R/(f)$ là chính quy. Số chiều của nó là $1$ (@prop:hsam-plane-curve). Vậy nó là một vành định giá rời rạc theo @prop:rlr-dimension-one.

Cho $\ell = \alpha x + \beta y$ là phương trình của một đường thẳng không phải là tiếp tuyến $f_1 = 0$. Khi đó $\ell$ và $f_1$ lập thành một cơ sở của $\mathfrak{n}/\mathfrak{n}^2$. Theo bổ đề Nakayama (@thm:jrad-nakayama) $\ell$ và $f$ sinh ra $\mathfrak{n}$. Vậy lớp của $\ell$ sinh ra iđêan tối đại $\mathfrak{m}_p$ của $R/(f)$. Một phần tử sinh của iđêan tối đại của một vành định giá rời rạc có giá trị $1$, theo @lem:dede-powers và @def:dede-uniformizer.
:::

Cho $\operatorname{ord}_p$ là định giá của $\mathcal{O}_{C, p}$, và đặt $\operatorname{ord}_p(0) = \infty$. Nếu $t$ là một phần tử đơn trị hóa thì $\operatorname{ord}_p(g) = n$ nghĩa là $g = ut^n$ với $u(p) \ne 0$. Ta gọi $\operatorname{ord}_p(g)$ là *cấp* của $g$ tại $p$. Cấp của các tích cộng lại. Một dạng không phải là một hàm trên $C$, nhưng nó cũng có một cấp.

::: definition def:pcrv-order (Cấp của một dạng) {lean="none: Mathlib has no local ring of a plane curve at a smooth point as a discrete valuation ring, so the order of a form has no statement there"}
Cho $F$ là một đường cong không có nhân tử bội và $p$ là một điểm trơn của $C = V(F)$. Cho $G \in k[x, y, z]$ là $0$ hoặc là một dạng bậc $e$. *Cấp* của $G$ tại $p$ là $\operatorname{ord}_p(G) = \operatorname{ord}_p(G/L^e)$, trong đó $L$ là một dạng tuyến tính với $L(p) \ne 0$.
:::

Cách chọn $L$ không quan trọng. Với một cách chọn khác $L'$ thương $(L/L')^e$ là một phần tử khả nghịch của $\mathcal{O}_{C, p}$, vậy cấp của nó là $0$.

Cấp có thể vô hạn. Cho $F_1$ là thành phần của $F$ đi qua $p$. Chỉ có một thành phần như vậy theo @prop:pcrv-simple. Khi đó $\operatorname{ord}_p(G) = \infty$ khi và chỉ khi $F_1$ chia hết $G$. Để thấy điều này, lưu ý rằng các nhân tử bất khả quy khác của $f$ là các phần tử khả nghịch của $R$. Vậy $R/(f) = R/(f_1)$ với đa thức bất khả quy $f_1$ của $F_1$, và $g$ bằng $0$ trong vành này khi và chỉ khi $f_1$ chia hết $g$.

::: example ex:pcrv-order-infinity (Một điểm ở vô cực)
Cho $\operatorname{char} k \ne 2$ và $F = y^2z - x^3 + xz^2$, đường cong của $y^2 = x^3 - x$. Điểm duy nhất của nó với $z = 0$ là $p = [0 : 1 : 0]$. Trong phần afin $y = 1$ phương trình là $z = x^3 - xz^2$. Phần tuyến tính là $z$, vậy $p$ là một điểm trơn với tiếp tuyến $z = 0$, và $x$ là một phần tử đơn trị hóa. Từ $z(1 + xz) = x^3$ ta được $\operatorname{ord}_p(z) = 3$.
:::

## Các đường thẳng đi qua một điểm

Tại mọi điểm, kể cả một điểm kỳ dị, ta có thể hạn chế phương trình trên một đường thẳng.

::: proposition prop:pcrv-lines (Các đường thẳng đi qua một điểm) {lean="none: Mathlib has no restriction of a form to a line of P^2 with the order of its zero, so the comparison with the multiplicity has no statement there"}
Cho $F$ là một đường cong bậc $d$, $p \in \mathbb{P}^2$, và $L$ là một đường thẳng đi qua $p$. Nếu $L$ không phải là một thành phần của $F$, đặt $r$ là cấp của không điểm của dạng $F|_L$ tại $p$, với $r = 0$ nếu $F(p) \neq 0$.

1. Nếu $L$ không phải là một thành phần của $F$ thì $m_p(F) \le r \le d$. Ta có $r = m_p(F)$ khi và chỉ khi $L$ không phải là một tiếp tuyến của $F$ tại $p$.
2. Nếu $L$ là một thành phần của $F$ thì $L$ là một tiếp tuyến của $F$ tại mỗi điểm của nó.
3. Nếu $q \ne p$ là một điểm thứ hai của $L$ và $m_p(F) + m_q(F) > d$ thì $L$ là một thành phần của $F$.
4. Nếu $p$ là một điểm trơn của $F$, $F$ không có nhân tử bội và $L$ không phải là một thành phần thì $r = \operatorname{ord}_p(L)$, cấp của dạng tuyến tính $L$ trên $V(F)$.
:::

::: proof
Đặt $p$ tại gốc tọa độ của một phần afin và cho $L$ gồm các điểm $(t\alpha, t\beta)$. Với $m = m_p(F)$ hạn chế là
$$ f(t\alpha, t\beta) = t^m f_m(\alpha, \beta) + t^{m + 1} f_{m + 1}(\alpha, \beta) + \cdots . $$
Vậy cấp của nó tại $t = 0$ ít nhất là $m$, và bằng $m$ khi và chỉ khi $f_m(\alpha, \beta) \ne 0$, tức là khi $L$ không phải là một tiếp tuyến. Một dạng khác không bậc $d$ theo hai biến có không điểm với cấp nhiều nhất là $d$. Điều này chứng minh 1. Nếu $L$ là một thành phần thì mọi $f_j(\alpha, \beta)$ bằng $0$, nói riêng $f_m(\alpha, \beta)$. Điều này chứng minh 2. Trong 3, nếu $L$ không phải là một thành phần thì dạng $F|_L$ bậc $d$ sẽ có các không điểm với tổng cấp lớn hơn $d$.

Với 4 cho $\ell$ là phương trình của $L$ tại gốc tọa độ. Vành $R/(f, \ell)$ là thương của $R/(\ell) \cong k[t]_{(t)}$ theo lớp $f(t\alpha, t\beta)$, vậy số chiều của nó trên $k$ là $r$. Nó cũng là thương của vành định giá $R/(f)$ theo $\ell = u\pi^n$ với $n = \operatorname{ord}_p(\ell)$, một phần tử khả nghịch $u$ và một phần tử đơn trị hóa $\pi$. Số chiều của nó là $n$, vì mỗi thương $\mathfrak{m}_p^i/\mathfrak{m}_p^{i + 1}$ có số chiều $1$. Vậy $r = n$.
:::

Vậy $m_p(F)$ là cấp nhỏ nhất mà một đường thẳng đi qua $p$ gặp đường cong (@fig:pcrv-line-order).

::: figure fig:pcrv-line-order {fig=g7-pcrv-line-order width=0.62}
Các đường thẳng đi qua điểm lùi của $y^2 = x^3$. Một đường thẳng $y = cx$ với $c \neq 0$ có một không điểm cấp $2$ tại điểm lùi và gặp đường cong thêm một lần tại $(c^2, c^3)$. Tiếp tuyến $y = 0$ có một không điểm cấp $3$ và không có điểm nào khác.
:::

Phần thứ tư đếm cùng một số một lần trên đường thẳng và một lần trên đường cong. Chương 7 gắn một số như vậy với hai đường cong bất kỳ không có thành phần chung.

::: check chk:pcrv-order
1. Cho $C$ là parabol $y = x^2$ và $p$ là gốc tọa độ. Tìm cấp của $x$, $y$, $y - x$ và $y^3 - x^5$ tại $p$.
2. Một đường cong $F$ có bậc $4$ và hai điểm bội ba. Chứng tỏ rằng $F$ có một đường thẳng là thành phần.
3. Chứng minh của @thm:pcrv-dvr thất bại ở đâu với điểm lùi $y^2 = x^3$ tại gốc tọa độ?
:::

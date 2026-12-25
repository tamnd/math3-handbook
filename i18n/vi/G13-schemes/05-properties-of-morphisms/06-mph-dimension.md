---
title: "Số chiều"
source: content/G13-schemes/05-properties-of-morphisms/06-mph-dimension.md
source_hash: "135a3c00"
translator: agent
reviewed_by: ""
---

## Các xích của những tập đóng

Trong mặt phẳng có những xích như điểm, đường cong, mặt phẳng. Số bước là $2$. Cách này dùng được trong mọi không gian tôpô.

::: definition def:mph-dimension (Số chiều và đối chiều)
Cho $X$ là một lược đồ. **Số chiều của một lược đồ** $X$ là cận trên đúng $\dim X$ của các số $n$ mà với chúng có một xích $Z_0 \subsetneq Z_1 \subsetneq \dots \subsetneq Z_n$ gồm các tập con đóng bất khả quy của $X$. Ta đặt $\dim\varnothing = -\infty$.

Cho $Z \subseteq X$ là một tập con đóng bất khả quy. **Đối chiều của một tập con đóng** $Z$ trong $X$ là cận trên đúng $\operatorname{codim}(Z, X)$ của các số $n$ mà với chúng có một xích như vậy với $Z_0 = Z$.
:::

::: lean def:mph-dimension
:::

::: proposition prop:mph-dimension-local (Số chiều và các vành địa phương) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ.

1. Ta có $\dim\operatorname{Spec} A = \dim A$, chiều Krull của vành.
2. Nếu $X = \bigcup_i U_i$ là một phủ mở thì $\dim X = \sup_i \dim U_i$.
3. Cho $Z = \overline{\{x\}}$. Khi đó $\operatorname{codim}(Z, X) = \dim\mathcal{O}_{X,x}$. Vậy $\dim X = \sup_{x \in X}\dim\mathcal{O}_{X,x}$.
:::

::: proof
1. Các tập con đóng bất khả quy của $\operatorname{Spec} A$ là các tập $V(\mathfrak{p})$ (@thm:prsp-irreducible), và các iđêan nguyên tố lớn hơn cho các tập nhỏ hơn.
2. Cho $U$ là mở trong $X$. Ánh xạ $Z \mapsto Z \cap U$ là một song ánh từ các tập con đóng bất khả quy của $X$ có giao với $U$ đến các tập con đóng bất khả quy của $U$. Ánh xạ ngược lấy bao đóng. Vậy $\dim U \le \dim X$. Nếu $Z_0 \subsetneq \dots \subsetneq Z_n$ là một xích trong $X$ thì một $U_i$ nào đó giao với $Z_0$, và mọi $Z_j \cap U_i$ tạo thành một xích trong $U_i$.
3. Theo cùng song ánh đó, ta có thể thay $X$ bằng một tập mở afin $\operatorname{Spec} A$ chứa $x$. Khi đó $x$ là một iđêan nguyên tố $\mathfrak{p}$, và các xích phía trên $V(\mathfrak{p})$ là các xích iđêan nguyên tố kết thúc ở $\mathfrak{p}$. Cận trên đúng của chúng là $\operatorname{ht}\mathfrak{p} = \dim A_{\mathfrak{p}}$ (@prop:lclz-height). Số chiều của $X$ là cận trên đúng theo mọi $Z_0$.
:::

Vậy $\dim\operatorname{Spec}\mathbb{Z} = 1$ và $\dim\mathbb{A}^1_{\mathbb{Z}} = 2$ (@prop:prsp-dim-zx). Các hàm lũy linh không làm thay đổi số chiều: $\dim\operatorname{Spec} k[\varepsilon] = 0$. Nếu $X \to Y$ là hữu hạn và toàn ánh thì $\dim X = \dim Y$ theo @cor:intx-dimension.

::: pitfall pit:mph-dense-open (Một tập mở trù mật có thể có số chiều nhỏ hơn)
Lược đồ $\operatorname{Spec}\mathbb{Z}_{(p)}$ có số chiều $1$. Điểm tổng quát của nó là một tập con mở trù mật có số chiều $0$. Theo mệnh đề tiếp theo, điều này không xảy ra với các lược đồ kiểu hữu hạn trên một trường.
:::

## Các lược đồ kiểu hữu hạn trên một trường

::: proposition prop:mph-dimension (Số chiều trên một trường) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ bất khả quy kiểu hữu hạn trên một trường $k$, và cho $K$ là trường hàm của $X_{\mathrm{red}}$.

1. Với mỗi tập mở khác rỗng $U$ ta có $\dim U = \dim X = \operatorname{trdeg}_k K$. Nói riêng, $\dim X$ là hữu hạn.
2. Với mỗi điểm $x \in X$
$$ \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x) = \dim X . $$ {#eq:mph-dimension}
Nói riêng, $\dim\mathcal{O}_{X,x} = \dim X$ với một điểm đóng $x$.
3. Với mỗi tập con đóng bất khả quy $Z$ ta có $\dim Z + \operatorname{codim}(Z, X) = \dim X$.
:::

::: proof
Mọi con số ở đây chỉ phụ thuộc vào không gian, hoặc vào các vành modulo các phần tử lũy linh, nên ta cho $X$ là rút gọn. Khi đó $X$ là nguyên.

1. Cho $U = \operatorname{Spec} A$ là một tập mở afin khác rỗng. Khi đó $A$ là một miền afin với trường các thương $K$ (@prop:schm-function-field), và $\dim A = \operatorname{trdeg}_k K$ theo @thm:nlst-dimension. Mọi tập mở afin khác rỗng đều có cùng số chiều. Bây giờ ta dùng phần 2 của @prop:mph-dimension-local.
2. Gọi $\mathfrak{p}$ là iđêan nguyên tố của $A$ ứng với $x$, với một tập mở afin $U$ quanh $x$. Theo @prop:nlst-catenary ta có $\operatorname{ht}\mathfrak{p} + \dim A/\mathfrak{p} = \dim A$. Ở đây $\operatorname{ht}\mathfrak{p} = \dim\mathcal{O}_{X,x}$, và $\dim A/\mathfrak{p}$ là bậc siêu việt của trường các thương $\kappa(x)$ của $A/\mathfrak{p}$. Với một điểm đóng, bậc này là $0$ theo @prop:mph-closed-points.
3. Cho $x$ là điểm tổng quát của $Z$. Với cấu trúc rút gọn, $Z$ là một lược đồ nguyên với trường hàm $\kappa(x)$. Vậy $\dim Z = \operatorname{trdeg}_k\kappa(x)$ theo phần 1, và phần 3 của @prop:mph-dimension-local cho điều còn lại.
:::

Một lược đồ tổng quát $X$ kiểu hữu hạn trên $k$ là Noether, nên nó là một hợp hữu hạn của các thành phần bất khả quy $X_1, \dots, X_r$ (@thm:prsp-components). Số chiều của nó là số $\dim X_i$ lớn nhất. Với một điểm $x$ ta viết
$$ \dim_x X = \max\{ \dim X_i : x \in X_i \} . $$ {#eq:mph-local-dimension}
Với hợp của trục $x$, trục $y$ và mặt phẳng $z = 1$ trong $\mathbb{A}^3_k$, số này là $1$ tại gốc tọa độ và là $2$ trên mặt phẳng. Theo @eq:mph-dimension ta có
$$ \dim_x X = \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x) , $$ {#eq:mph-dimension-at-point}
vì $\dim\mathcal{O}_{X,x}$ là số lớn nhất trong các số $\dim\mathcal{O}_{X_i,x}$ với $x \in X_i$.

Phần 2 cần đến trường. Lược đồ $\operatorname{Spec}\mathbb{Z}_{(p)}[x]$ có số chiều $2$ và có một điểm đóng mà vành địa phương tại đó có chiều $1$ (@exr:mph-dimension-closed-point).

## Số chiều của các thớ

Với một ánh xạ tuyến tính giữa các không gian vectơ, mọi thớ khác rỗng đều có cùng số chiều. Với một cấu xạ, điều này chỉ đúng trên một tập mở.

::: example ex:mph-blow-up (Phép nổ mặt phẳng tại gốc tọa độ)
Cho $\beta : X \to \mathbb{A}^2_k$ là [[blow-up-at-point|phép nổ]] mặt phẳng tại gốc tọa độ. Nó được dán từ hai mặt phẳng. Mặt phẳng thứ nhất có các tọa độ $x, t$ và ánh xạ $(x, t) \mapsto (x, xt)$, và đây là ánh xạ của phần mở đầu. Mặt phẳng thứ hai có các tọa độ $s, y$ và ánh xạ $(s, y) \mapsto (sy, y)$. Chúng được dán dọc theo $t \ne 0$ và $s \ne 0$ bởi $s = 1/t$ và $y = xt$. Thớ trên một điểm khác gốc tọa độ là một điểm. Thớ trên gốc tọa độ là hợp của đường thẳng $t$ và đường thẳng $s$, dán bởi $s = 1/t$, nên nó là $\mathbb{P}^1_k$. Các thớ có số chiều $0$ và $1$ (@fig:mph-semicontinuity). Các điểm của $X$ nằm trong một thớ có số chiều $1$ tạo thành tập đóng $\beta^{-1}(0)$.
:::

::: figure fig:mph-semicontinuity {fig=g13-mph-semicontinuity width=0.95}
Phép nổ mặt phẳng tại gốc tọa độ. Trái: mặt $X$ với đường cong $\beta^{-1}(0)$. Các đường thẳng qua gốc tọa độ theo những hướng khác nhau được tách ra. Đường thẳng cao nhất và đường thẳng thấp nhất là cùng một đường thẳng của $X$. Phải: mặt phẳng, với số chiều của thớ tại mỗi điểm: $1$ tại gốc tọa độ và $0$ ở những chỗ khác.
:::

::: theorem thm:mph-fibre-dimension (Số chiều của các thớ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ và $Y$ là các lược đồ kiểu hữu hạn trên một trường $k$ và $f : X \to Y$ là một $k$-cấu xạ. Với $x \in X$, gọi $X_{f(x)}$ là thớ đi qua $x$, một lược đồ kiểu hữu hạn trên $\kappa(f(x))$.

1. Cho $X$ và $Y$ là nguyên, cho $f(X)$ trù mật trong $Y$, và cho $e = \dim X - \dim Y$. Khi đó $\dim_x X_{f(x)} \ge e$ với mọi $x \in X$. Có một tập mở khác rỗng $V \subseteq Y$ sao cho $\dim_x X_{f(x)} = e$ với mọi $x \in f^{-1}(V)$.
2. Với mọi $X$, $Y$ và $n$, tập $\{ x \in X : \dim_x X_{f(x)} \ge n \}$ là đóng trong $X$.
:::

::: proof
1. *Cận dưới.* Cho $x \in X$ và $y = f(x)$. Vành địa phương của $X_y$ tại $x$ là $\mathcal{O}_{X,x}/\mathfrak{m}_y\mathcal{O}_{X,x}$. Vậy @prop:kpit-fibre-dimension cho
$$ \dim\mathcal{O}_{X_y,x} \ge \dim\mathcal{O}_{X,x} - \dim\mathcal{O}_{Y,y} . $$ {#eq:mph-fibre-bound}
Theo @eq:mph-dimension, vế phải là $\dim X - \operatorname{trdeg}_k\kappa(x) - \dim Y + \operatorname{trdeg}_k\kappa(y)$. Các bậc siêu việt cộng lại với nhau trong tháp $k \subseteq \kappa(y) \subseteq \kappa(x)$. Vậy vế phải là $e - \operatorname{trdeg}_{\kappa(y)}\kappa(x)$. Bây giờ @eq:mph-dimension-at-point cho lược đồ $X_y$ trên $\kappa(y)$ cho $\dim_x X_y \ge e$.

   *Cận trên đối với một tập mở.* Ta có thể thay $Y$ bằng một tập mở afin khác rỗng $\operatorname{Spec} A$. Phủ $X$ bằng hữu hạn tập mở afin khác rỗng $U_i = \operatorname{Spec} B_i$. Vì $f(U_i)$ trù mật nên $A \to B_i$ là đơn ánh. Theo @lem:mph-generic-structure có một phần tử khác không $a_i \in A$ và các phần tử độc lập đại số sao cho $(B_i)_{a_i}$ hữu hạn trên $A_{a_i}[t_1, \dots, t_{e_i}]$. Trường các thương của $B_i$ là $K(X)$. Vậy $e_i$ là bậc siêu việt của $K(X)$ trên $K(Y)$, và đây là $\dim X - \dim Y = e$. Cho $a$ là tích của các $a_i$ và cho $y \in V = D(a)$. Vành của thớ $(U_i)_y$ hữu hạn trên một thương của $\kappa(y)[t_1, \dots, t_e]$, nên số chiều của nó nhiều nhất là $e$ theo @cor:intx-dimension. Các tập $(U_i)_y$ là một phủ mở của $X_y$. Vậy $\dim_x X_y \le \dim X_y \le e$ với mọi $x$ trên $y$.

2. Gọi $F_n(X/Y)$ là tập trong định lý. Ta dùng quy nạp theo $\dim Y$, cho mọi $X$ và $n$. Với $Y = \varnothing$ thì không có gì phải chứng minh. Số $\dim_x X_{f(x)}$ chỉ phụ thuộc vào các không gian, nên ta có thể lấy các cấu trúc rút gọn.

   *Chỉ cần xét các lược đồ bất khả quy.* Cho $X_1, \dots, X_r$ là các thành phần của $X$. Thớ $X_y$ là hợp của các tập con đóng $(X_i)_y$. Vậy $\dim_x X_y$ là số lớn nhất trong các số $\dim_x (X_i)_y$ với $x \in X_i$. Do đó $F_n(X/Y)$ là hợp của các $F_n(X_i/Y)$, và ta có thể giả sử rằng $X$ là nguyên. Cho $Y'$ là bao đóng của $f(X)$ với cấu trúc rút gọn. Khi đó $f$ phân tích qua $Y'$, và các thớ vẫn như cũ. Vậy ta có thể giả sử rằng $Y$ là nguyên và $f(X)$ trù mật.

   *Bước quy nạp.* Nếu $n \le e$ thì $F_n(X/Y) = X$ theo phần 1. Nếu $n > e$, lấy $V$ như trong phần 1. Mọi điểm của $F_n(X/Y)$ nằm trên $Y'' = Y \setminus V$. Vậy $F_n(X/Y) = F_n(f^{-1}(Y'')/Y'')$. Theo phần 3 của @prop:mph-dimension ta có $\dim Y'' < \dim Y$. Theo giả thiết quy nạp, tập này đóng trong $f^{-1}(Y'')$, và tập sau đóng trong $X$.
:::

Ta nói rằng hàm $x \mapsto \dim_x X_{f(x)}$ là *nửa liên tục trên*: nó có thể nhảy lên trên một tập đóng. Với các đa tạp trên một trường đóng đại số, đây là @cor:vdim-semicontinuous. Phần 2 đúng cho mọi cấu xạ có kiểu hữu hạn địa phương, không cần một trường và không cần tính hữu hạn của $Y$ [@grothendieck1966, Theorem 13.1.3]. Ta không chứng minh dạng tổng quát này. Phần 1 cần đến trường: phép bao hàm của điểm tổng quát $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}_{(p)}$ có kiểu hữu hạn với $e = -1$, và thớ của nó có số chiều $0$.

::: pitfall pit:mph-semicontinuity-target (Bước nhảy ở nguồn, không phải ở đích)
Định lý nói về một tập con đóng của $X$. Tập các điểm $y \in Y$ với $\dim X_y \ge n$ không nhất thiết đóng. Cho $X$ là hợp rời của $D(t) \times_k \mathbb{A}^1_k$ và một điểm, với phép chiếu lên đường thẳng $t$ gửi điểm thêm vào đến $0$. Thớ là một đường thẳng với $t \ne 0$ và là một điểm với $t = 0$. Nếu $f$ là một ánh xạ đóng thì tập ấy là đóng, vì nó là ảnh của $F_n(X/Y)$.
:::

::: check chk:mph-dimension
1. Tìm số chiều của $\operatorname{Spec}\mathbb{Z}[x, y]/(xy - 5)$ và của các thớ của nó trên $\operatorname{Spec}\mathbb{Z}$.
2. Cho $X = \mathbb{A}^3_k$ và $Z$ là một đường thẳng trong đó. Tìm $\operatorname{codim}(Z, X)$ và một xích cho thấy điều này.
3. Tìm số chiều của mọi thớ của $(x, y, z) \mapsto (xz, yz)$. Ở đâu thì số chiều của thớ tại $(x, y, z)$ ít nhất là $2$?
4. Cho $X$ và $Y$ là các lược đồ kiểu hữu hạn trên $k$ và $f : X \to Y$ là một $k$-cấu xạ toàn ánh. Chứng tỏ rằng $\dim X \ge \dim Y$.
:::

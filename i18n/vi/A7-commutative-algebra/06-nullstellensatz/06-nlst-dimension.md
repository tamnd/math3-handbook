---
title: "Số chiều của một đại số afin"
source: content/A7-commutative-algebra/06-nullstellensatz/06-nlst-dimension.md
source_hash: "e3ef43f9"
translator: agent
reviewed_by: ""
---

Với một miền afin, số chiều tính bằng các xích iđêan nguyên tố (Chương 1) bằng bậc siêu việt của trường các thương của nó (A5). Trong mục này $A = k[a_1, \dots, a_n]$ là một miền afin trên một trường $k$, và $K = k(a_1, \dots, a_n)$ là trường các thương của nó. Theo A5, @thm:aclo-degree-invariant, một số phần tử $a_i$ tạo thành một cơ sở siêu việt của $K$ trên $k$. Vậy $d = \operatorname{trdeg}_k K$ không vượt quá $n$.

## Hai bổ đề

::: lemma lem:nlst-dimension-drop (Bậc siêu việt giảm xuống)
Cho $A$ là một miền afin trên $k$ và $\mathfrak{p} \neq (0)$ là một iđêan nguyên tố của $A$. Trường các thương của $A/\mathfrak{p}$ có bậc siêu việt trên $k$ nhỏ hơn bậc siêu việt của trường các thương của $A$.
:::

::: proof
Cho $d$ và $e$ là các bậc siêu việt ứng với $A$ và với $A/\mathfrak{p}$. Chọn $g_1, \dots, g_e \in A$ sao cho các lớp của chúng modulo $\mathfrak{p}$ tạo thành một cơ sở siêu việt cho $A/\mathfrak{p}$. Một quan hệ đa thức giữa $g_1, \dots, g_e$ trong $A$ cho cùng quan hệ đó giữa các lớp của chúng. Vậy $g_1, \dots, g_e$ độc lập đại số trên $k$, và $e \leq d$.

Giả sử $e = d$. Khi đó $g_1, \dots, g_d$ tạo thành một cơ sở siêu việt của $K$ trên $k$. Lấy $h \in \mathfrak{p}$ với $h \neq 0$. Phần tử này đại số trên $k(g_1, \dots, g_d)$. Sau khi khử mẫu số, ta có một quan hệ
$$ c_0 + c_1 h + \dots + c_s h^s = 0 , \qquad c_i \in k[g_1, \dots, g_d] , $$
với $c_s \neq 0$. Chọn một quan hệ như vậy với $s$ nhỏ nhất có thể. Khi đó $s \geq 1$. Ngoài ra $c_0 \neq 0$, vì nếu không ta có thể chia cho $h$ trong miền nguyên $A$. Modulo $\mathfrak{p}$, quan hệ này nói rằng lớp của $c_0$ bằng $0$. Nhưng $c_0$ là một đa thức khác không theo $g_1, \dots, g_d$, và các lớp của chúng độc lập đại số, mâu thuẫn. Vậy $e < d$.
:::

::: lean lem:nlst-dimension-drop
:::

::: lemma lem:nlst-height-one (Iđêan nguyên tố có độ cao một)
Cho $A$ là một miền afin trên $k$ mà trường các thương có bậc siêu việt $d$ trên $k$. Cho $\mathfrak{p}$ là một iđêan nguyên tố có độ cao $1$. Khi đó trường các thương của $A/\mathfrak{p}$ có bậc siêu việt $d - 1$ trên $k$.
:::

::: proof
Theo @prop:nlst-finite-field-normalization, $A$ hữu hạn trên một vành đa thức $P = k[y_1, \dots, y_r]$. Vì $K$ đại số trên $k(y_1, \dots, y_r)$ nên $r = d$. Đặt $\mathfrak{q} = \mathfrak{p} \cap P$.

Trước hết ta chứng minh rằng $\mathfrak{q}$ có độ cao $1$. Nếu $\mathfrak{q} = (0)$ thì cả $(0)$ và $\mathfrak{p}$ đều nằm trên $(0)$, điều mà @prop:intx-incomparability không cho phép. Giả sử có một iđêan nguyên tố $\mathfrak{q}'$ của $P$ với $(0) \subsetneq \mathfrak{q}' \subsetneq \mathfrak{q}$. Vành $P$ là một miền phân tích duy nhất (A4, @cor:pring-z-ufd), nên nó đóng nguyên, theo @prop:intx-ufd-normal. Theo @thm:intx-going-down, có một iđêan nguyên tố $\mathfrak{p}' \subsetneq \mathfrak{p}$ của $A$ với $\mathfrak{p}' \cap P = \mathfrak{q}'$. Khi đó $\mathfrak{p}' \neq (0)$, mâu thuẫn với việc $\mathfrak{p}$ có độ cao $1$.

Iđêan nguyên tố $\mathfrak{q}$ chứa một đa thức khác không, do đó chứa một nhân tử bất khả quy $f$ của đa thức đó. Iđêan $(f)$ là một iđêan nguyên tố khác không nằm trong $\mathfrak{q}$, nên $\mathfrak{q} = (f)$. Đa thức $f$ khác hằng. Giả sử $y_d$ xuất hiện trong nó. Một bội khác không của $f$ có bậc dương theo $y_d$, nên không có đa thức khác không nào theo $y_1, \dots, y_{d-1}$ nằm trong $(f)$. Do đó các lớp của $y_1, \dots, y_{d-1}$ trong $P/\mathfrak{q}$ độc lập đại số. Bậc siêu việt ứng với $P/\mathfrak{q}$ ít nhất là $d - 1$, và theo @lem:nlst-dimension-drop nó nhỏ hơn $d$. Cuối cùng, $A/\mathfrak{p}$ nguyên trên $P/\mathfrak{q}$, nên trường các thương của nó đại số trên trường các thương của $P/\mathfrak{q}$ và có cùng bậc siêu việt.
:::

::: lean lem:nlst-height-one
:::

## Định lý

Một xích iđêan nguyên tố là tối đại nếu không thể thêm vào nó một iđêan nguyên tố nào, dù ở giữa hay ở một đầu. Trong một miền nguyên, một xích tối đại bắt đầu bằng $(0)$ và kết thúc bằng một iđêan tối đại.

::: theorem thm:nlst-dimension (Số chiều của một miền afin)
Cho $A$ là một miền afin trên một trường $k$ với trường các thương $K$. Khi đó
$$ \dim A = \operatorname{trdeg}_k K , $$
và mọi xích tối đại các iđêan nguyên tố của $A$ đều có độ dài này.
:::

::: proof
Đặt $d = \operatorname{trdeg}_k K$, và cho $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_m$ là một xích iđêan nguyên tố của $A$. Theo @lem:nlst-dimension-drop, áp dụng cho các miền afin $A/\mathfrak{p}_i$, các bậc siêu việt ứng với $A/\mathfrak{p}_0, \dots, A/\mathfrak{p}_m$ giảm ngặt. Chúng là các số nguyên nằm giữa $0$ và $d$. Vậy $m \leq d$. Đặc biệt, mọi xích đều mở rộng được thành một xích tối đại.

Giả sử xích là tối đại. Ta chứng minh $m = d$ bằng quy nạp theo $d$. Nếu $d = 0$ thì $A$ đại số, do đó nguyên, trên trường $k$. Vậy $A$ là một trường theo @prop:intx-field, và $m = 0$. Cho $d \geq 1$. Ta có $\mathfrak{p}_0 = (0)$. Nếu $m = 0$ thì $(0)$ là một iđêan tối đại và $A$ là một trường. Theo @thm:nlst-zariski, nó là một mở rộng hữu hạn của $k$, nên $d = 0$, mâu thuẫn. Vậy $m \geq 1$, và $\mathfrak{p}_1$ có độ cao $1$, vì không có iđêan nguyên tố nào nằm ngặt giữa $(0)$ và $\mathfrak{p}_1$. Theo @lem:nlst-height-one, miền afin $A/\mathfrak{p}_1$ có bậc siêu việt $d - 1$. Các iđêan nguyên tố $\mathfrak{p}_1/\mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_m/\mathfrak{p}_1$ tạo thành một xích tối đại trong miền này. Theo giả thiết quy nạp, $m - 1 = d - 1$.
:::

::: lean thm:nlst-dimension
:::

Với một đa tạp bất khả quy $X$ trên một trường đóng đại số, $\dim k[X]$ là số lớn nhất các hàm độc lập đại số trên $X$.

::: corollary cor:nlst-polynomial-dimension (Số chiều của một vành đa thức)
Cho $k$ là một trường và $P = k[x_1, \dots, x_n]$.

1. Ta có $\dim P = n$, và mọi iđêan tối đại của $P$ đều có độ cao $n$.
2. Các iđêan nguyên tố có độ cao $1$ trong $P$ là các iđêan $(f)$ với $f$ bất khả quy, và $\dim P/(f) = n - 1$ với mọi $f$ như vậy.
3. Nếu một đại số afin $A \neq 0$ trên $k$ hữu hạn trên một vành đa thức $k[y_1, \dots, y_d]$ thì $\dim A = d$. Đặc biệt, $d$ chỉ phụ thuộc vào $A$, và $\dim A \leq n$ nếu $A$ được sinh bởi $n$ phần tử.
:::

::: proof
1. Trường $k(x_1, \dots, x_n)$ có cơ sở siêu việt $x_1, \dots, x_n$. Một xích iđêan nguyên tố từ $(0)$ tới một iđêan tối đại $\mathfrak{m}$, có độ dài lớn nhất có thể, là một xích tối đại của $P$, nên độ dài của nó là $n$.
2. Cho $\mathfrak{p}$ có độ cao $1$. Nó chứa một đa thức bất khả quy $f$, và $(0) \subsetneq (f) \subseteq \mathfrak{p}$ với $(f)$ nguyên tố. Vậy $\mathfrak{p} = (f)$. Ngược lại, cho $f$ bất khả quy, và cho $\mathfrak{q}$ là một iđêan nguyên tố với $(0) \neq \mathfrak{q} \subseteq (f)$. Khi đó $\mathfrak{q}$ chứa một đa thức bất khả quy $g$, và $f$ chia hết $g$. Vậy $(g) = (f)$ và $\mathfrak{q} = (f)$. Số chiều của $P/(f)$ suy ra từ @lem:nlst-height-one và định lý trên.
3. Theo @cor:intx-dimension, $\dim A = \dim k[y_1, \dots, y_d]$, và số này bằng $d$ theo phần 1. Theo @prop:nlst-finite-field-normalization, có một số $d$ như vậy không vượt quá $n$.
:::

::: lean cor:nlst-polynomial-dimension
:::

@fig:nlst-chain vẽ xích của @eq:prsp-poly-chain với $n = 3$, với các biến theo thứ tự $z$, $y$, $x$.

::: figure fig:nlst-chain {fig=a7-nlst-chain width=0.8}
Một xích tối đại các iđêan nguyên tố trong $k[x, y, z]$ và các đa tạp ứng với nó. Các iđêan nguyên tố $(0) \subsetneq (z) \subsetneq (y, z) \subsetneq (x, y, z)$ lớn dần, và các đa tạp nhỏ dần từ cả không gian xuống một mặt phẳng, một đường thẳng và một điểm. Xích có độ dài $3$.
:::

::: example ex:nlst-plane-primes (Mọi iđêan nguyên tố của $k[x, y]$)
Theo hệ quả, một iđêan nguyên tố của $k[x, y]$ có độ cao $0$, $1$ hoặc $2$. Các iđêan nguyên tố có độ cao $0$ và $1$ là $(0)$ và các iđêan $(f)$ với $f$ bất khả quy. Một iđêan nguyên tố có độ cao $2$ là tối đại, vì $\dim k[x, y] = 2$. Nếu $k$ đóng đại số thì nó là $(x - a, y - b)$ với một điểm $(a, b)$. Vậy @fig:prsp-spec-plane cho thấy mọi điểm của $\operatorname{Spec} k[x, y]$, như Chương 1 đã khẳng định. Đó là mặt phẳng, các đường cong bất khả quy và các điểm đóng.
:::

## Xích giữa hai iđêan nguyên tố

::: proposition prop:nlst-catenary (Xích trong một miền afin)
Cho $A$ là một miền afin trên một trường.

1. Với mọi iđêan nguyên tố $\mathfrak{p}$ của $A$,
$$ \operatorname{ht}\mathfrak{p} + \dim A/\mathfrak{p} = \dim A . $$ {#eq:nlst-height-dim}
2. Cho $\mathfrak{p} \subseteq \mathfrak{q}$ là các iđêan nguyên tố. Mọi xích iđêan nguyên tố từ $\mathfrak{p}$ tới $\mathfrak{q}$ mà không thể thêm vào đó một iđêan nguyên tố nào đều có độ dài $\dim A/\mathfrak{p} - \dim A/\mathfrak{q}$.
:::

::: proof
Ta chứng minh phần 2 trước. Cho $s$ là độ dài của một xích như vậy từ $\mathfrak{p}$ tới $\mathfrak{q}$. Nối dài nó bằng một xích từ $\mathfrak{q}$ tới một iđêan tối đại, cũng không còn chỗ cho một iđêan nguyên tố nào khác. Modulo $\mathfrak{q}$, phần được thêm vào là một xích tối đại của $A/\mathfrak{q}$, nên theo @thm:nlst-dimension độ dài của nó là $\dim A/\mathfrak{q}$. Modulo $\mathfrak{p}$, cả xích là một xích tối đại của $A/\mathfrak{p}$, có độ dài $\dim A/\mathfrak{p}$. Vậy $s = \dim A/\mathfrak{p} - \dim A/\mathfrak{q}$.

Với phần 1, lấy một xích từ $(0)$ tới $\mathfrak{p}$ có độ dài $\operatorname{ht}\mathfrak{p}$. Không thể thêm một iđêan nguyên tố nào vào xích này, nên phần 2 cho $\operatorname{ht}\mathfrak{p} = \dim A - \dim A/\mathfrak{p}$.
:::

::: lean prop:nlst-catenary
:::

Một vành mà trong đó mọi xích như vậy giữa hai iđêan nguyên tố cho trước đều có cùng một độ dài hữu hạn được gọi là vành *catenary*. Mệnh đề trên biến bất đẳng thức @eq:prsp-height-dim thành một đẳng thức cho các miền afin.

Điều kiện miền nguyên là cần thiết. Vành $k[x, y, z]/(xy, xz)$ của một mặt phẳng và một đường thẳng có các xích tối đại với độ dài $2$ và $1$, và @eq:nlst-height-dim sai tại các điểm của đường thẳng nằm ngoài mặt phẳng (@exr:nlst-plane-line).

Với một iđêan $I$ của một đại số afin $A$, ta có $\dim A/I \leq \dim A$, vì các iđêan nguyên tố của $A/I$ là các iđêan nguyên tố của $A$. Theo phần 3 của hệ quả, một đại số afin $A \neq 0$ có số chiều $0$ đúng khi nó là một đại số hữu hạn trên $k$.

::: check chk:nlst-dimension
1. Số chiều của $k[x, y, z]/(xz - y^2)$ là bao nhiêu? Hãy chỉ ra một xích tối đại các iđêan nguyên tố trong vành này bắt đầu bằng $(0)$ và chứa lớp của $(x, y)$.
2. Cho $X \subseteq \mathbb{C}^3$ là một đa tạp bất khả quy với $\dim \mathbb{C}[X] = 0$. Đa tạp $X$ là gì?
3. Cho $A$ là một miền afin có số chiều $5$ và $\mathfrak{p}$ là một iđêan nguyên tố có độ cao $2$. Một xích tối đại các iđêan nguyên tố của $A/\mathfrak{p}$ dài bao nhiêu?
:::

---
title: "Các cấu xạ trơn"
source: content/G13-schemes/10-smooth-morphisms/06-smo-smooth.md
source_hash: "507d95eb"
translator: agent
reviewed_by: ""
---

## Dạng chuẩn

Cho $f = (f_1, \dots, f_r)$ là $r$ hàm của $n$ biến. Trong giải tích, tập $f = c$ là một đa tạp có số chiều $n - r$ ở nơi ma trận các đạo hàm có hạng $r$. Ta biến điều này thành một định nghĩa. Ma trận có hạng $r$ nếu một định thức con cỡ $r \times r$ nào đó khác $0$. Ta sắp thứ tự các biến sao cho định thức con này là định thức con đầu tiên.

::: definition def:smo-smooth (Cấu xạ trơn)
Một đại số $B$ trên $A$ là *trơn chuẩn* nếu nó đẳng cấu với
$$ A[x_1, \dots, x_n]/(f_1, \dots, f_r) \quad\text{với}\quad 0 \le r \le n \quad\text{và}\quad \det\Bigl(\frac{\partial f_i}{\partial x_j}\Bigr)_{1 \le i, j \le r} \in B^\times . $$ {#eq:smo-standard}
Một cấu xạ $f : X \to S$ của các lược đồ là *trơn* tại $x \in X$ nếu có các tập mở afin $U = \operatorname{Spec} B \ni x$ và $V = \operatorname{Spec} A$ với $f(U) \subseteq V$ sao cho $B$ là trơn chuẩn trên $A$. Số $n - r$ là **số chiều tương đối** của $f$ tại $x$. Nó là một **cấu xạ trơn các lược đồ** nếu nó trơn tại mỗi điểm. Nó là *trơn với số chiều tương đối $d$* nếu thêm vào đó $n - r = d$ tại mỗi điểm.
:::

::: lean def:smo-smooth
:::

Tập các điểm mà tại đó $f$ trơn là mở. Mệnh đề tiếp theo cho thấy $n - r$ không phụ thuộc vào cách trình bày. Định nghĩa trong [@grothendieck1967] thì khác: $f$ trình bày hữu hạn địa phương và có tính chất nâng của @sec:smo-lifting. Một dạng tương đương ở đó là “phẳng, trình bày hữu hạn địa phương, với các thớ chính quy hình học”. Việc các cấu xạ trơn là phẳng là @thm:flm-smooth trong Chương 11, và ta không dùng điều này trước đó.

::: proposition prop:smo-locally-free (Vi phân của một cấu xạ trơn)
1. Cho $B$ là trơn chuẩn trên $A$ như trong @eq:smo-standard. Khi đó $\Omega_{B/A}$ là tự do với cơ sở $dx_{r + 1}, \dots, dx_n$. Vậy nếu $f : X \to S$ trơn tại $x$ thì $\Omega_{X/S}$ là tự do gần $x$, và hạng của nó là số chiều tương đối tại $x$.
2. Cho $f : X \to Y$ là một cấu xạ trơn của các lược đồ trên $S$. Khi đó
$$ 0 \to f^\ast\Omega_{Y/S} \to \Omega_{X/S} \to \Omega_{X/Y} \to 0 $$ {#eq:smo-smooth-sequence}
là khớp, và nó chẻ ra trên các tập mở nhỏ.
:::

::: proof
1. Theo @prop:smo-jacobian, các quan hệ là $\sum_j (\partial f_i/\partial x_j)dx_j = 0$ với $i = 1, \dots, r$. Trong hệ này, $r$ cột đầu tiên tạo thành một ma trận khả nghịch (A6, @prop:talg-det-unit). Vậy ta có thể giải ra $dx_1, \dots, dx_r$, và không còn quan hệ nào cho các $dx_j$ khác. Thớ thặng dư của $\Omega_{X/S}$ tại $x$ có số chiều $n - r$, với mỗi cách trình bày.
2. Câu hỏi có tính địa phương. Vậy theo @def:smo-smooth ta có thể lấy $S = \operatorname{Spec} A$, $Y = \operatorname{Spec} B$ và $X = \operatorname{Spec} C$, với $C = B[x_1, \dots, x_n]/(f_1, \dots, f_r)$ trơn chuẩn trên $B$. Cho $D : B \to M$ là một $A$-phép suy dẫn vào một $C$-môđun. Với $D(x_{r + 1}) = \dots = D(x_n) = 0$, các phần tử $D(x_1), \dots, D(x_r)$ phải là nghiệm của
$$ f_i^D(x) + \sum_{j = 1}^{r} \frac{\partial f_i}{\partial x_j}\,D(x_j) = 0 \qquad (i = 1, \dots, r), $$
trong đó $f_i^D$ có các hệ số của $f_i$ sau khi áp dụng $D$. Ma trận khả nghịch trên $C$, nên có một nghiệm, và $D$ mở rộng được lên $C$. Theo @thm:smo-sequences, ánh xạ thứ nhất là đơn ánh và chẻ ra.
:::

::: lean prop:smo-locally-free
:::

Chỉ cần một định thức con khác $0$ tại một điểm là đủ, vì ta có thể làm cho nó khả nghịch.

::: lemma lem:smo-minor (Một định thức con tại một điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$ và $x \in \operatorname{Spec} B$. Giả sử một định thức con cỡ $r \times r$ nào đó của ma trận $(\partial f_i/\partial x_j)$ khác $0$ trong $\kappa(x)$. Khi đó $\operatorname{Spec} B \to \operatorname{Spec} A$ là trơn tại $x$ với số chiều tương đối $n - r$. Nếu $B$ là trơn chuẩn trên $A$ và $b \in B$ thì $B_b$ là trơn chuẩn trên $A$.
:::

::: proof
Sắp thứ tự các biến sao cho định thức con ấy là $h = \det(\partial f_i/\partial x_j)_{i, j \le r}$. Với $b \in B$ bất kỳ và một phép nâng $g \in A[x_1, \dots, x_n]$ của nó, ta có
$$ B_b = A[y, x_1, \dots, x_n]/(gy - 1, f_1, \dots, f_r) . $$
Định thức con của cách trình bày này ứng với các biến $y, x_1, \dots, x_r$ là $g \cdot h$, vì $y$ không xuất hiện trong các $f_i$. Trong khẳng định thứ nhất, lấy $b = h$. Trong khẳng định thứ hai, $h$ là một phần tử khả nghịch trong $B$. Trong cả hai trường hợp, $gh$ là một phần tử khả nghịch trong $B_b$, và số chiều tương đối là $(n + 1) - (r + 1)$.
:::

## Ví dụ

Các không gian $\mathbb{A}^n_S$ và $\mathbb{P}^n_S$ là trơn trên $S$ với số chiều tương đối $n$, với $r = 0$. Các phép nhúng mở là trơn với số chiều tương đối $0$.

::: example ex:smo-circles (Các đường tròn)
Cho $q : \mathbb{A}^2_k \to \mathbb{A}^1_k$ là $(x, y) \mapsto x^2 + y^2$, và cho đặc số của $k$ khác $2$. Với tọa độ $c$ trên đích, nguồn là $\operatorname{Spec} k[c][x, y]/(x^2 + y^2 - c)$. Các đạo hàm là $2x$ và $2y$. Vậy $q$ là trơn với số chiều tương đối $1$ tại mỗi điểm trừ gốc tọa độ (@fig:smo-standard). Tại gốc tọa độ, thớ thặng dư của $\Omega_{\mathbb{A}^2/\mathbb{A}^1}$ có số chiều $2$, và ở các điểm gần đó nó có số chiều $1$. Vậy bó này không tự do gần gốc tọa độ, và $q$ không trơn ở đó. Trong đặc số $2$, bó này tự do hạng $2$, nhưng các thớ của $q$ là các đường cong. Theo @thm:smo-regular, $q$ không trơn ở điểm nào.
:::

::: figure fig:smo-standard {fig=g13-smo-standard width=0.65}
Các điểm thực của một vài thớ của $(x, y) \mapsto x^2 + y^2$. Tại mỗi điểm trừ gốc tọa độ, vectơ $(2x, 2y)$ của các đạo hàm có hạng $1$. Thớ trơn ở đó, và tiếp tuyến của nó vuông góc với vectơ này. Các vectơ được vẽ bằng một phần tư độ dài của chúng.
:::

::: example ex:smo-good-reduction (Một đường cong trên $\mathbb{Z}[1/2]$)
Cho $B = \mathbb{Z}[x, y]/(y^2 - x^3 + x)$ và $X = \operatorname{Spec} B$. Phép tính của @ex:smo-tangent-line dùng được trong mỗi trường thặng dư. Hai đạo hàm $2y$ và $1 - 3x^2$ chỉ có không điểm chung trên $X$ tại các điểm có đặc số $2$. Vậy $X$ là trơn với số chiều tương đối $1$ trên $\mathbb{Z}[1/2]$, theo @lem:smo-minor. Thớ trên $2$ là đường cong $y^2 = x^3 - x$ trên $\mathbb{F}_2$. Các đạo hàm của nó là $0$ và $(1 + x)^2$. Vậy $X \to \operatorname{Spec}\mathbb{Z}$ là trơn tại mỗi điểm trừ $z = (2, x - 1, y)$. Tại $z$, thớ thặng dư của $\Omega_{X/\mathbb{Z}}$ có số chiều $2$. Nếu $X$ trơn tại $z$ thì số chiều tương đối sẽ là $2$ gần $z$. Nhưng nó là $1$ tại các điểm khác, và mỗi lân cận của $z$ chứa một số điểm như thế.
:::

## Đổi cơ sở và hợp thành

::: proposition prop:smo-permanence (Đổi cơ sở và hợp thành)
1. Nếu $X \to S$ là trơn với số chiều tương đối $d$ và $S' \to S$ là một cấu xạ bất kỳ thì $X \times_S S' \to S'$ là trơn với số chiều tương đối $d$. Nói riêng, các thớ $X_s$ là trơn trên các trường $\kappa(s)$.
2. Nếu $f : X \to Y$ trơn tại $x$ và $g : Y \to S$ trơn tại $f(x)$ thì $g \circ f$ trơn tại $x$. Các số chiều tương đối cộng lại với nhau.
:::

::: lean prop:smo-permanence
:::

Chứng minh của phần 1 rất ngắn. Một cách trình bày @eq:smo-standard của $B$ trên $A$ là một cách trình bày của $B \otimes_A A'$ trên $A'$, và một đồng cấu vành gửi phần tử khả nghịch đến phần tử khả nghịch. Chứng minh của phần 2 là @exr:smo-composition.

Các thớ trơn chưa đủ để có một cấu xạ trơn. Phép nhúng đóng của gốc tọa độ trong $\mathbb{A}^1_k$ có các thớ $\operatorname{Spec} k$ và $\varnothing$, và chúng đều trơn. Nhưng cấu xạ này không trơn. Nếu nó trơn, cấu xạ đồng nhất của $\operatorname{Spec} k$ sẽ nâng được thành một cấu xạ $\operatorname{Spec} k[t]/(t^2) \to \operatorname{Spec} k$ trên đường thẳng, theo @thm:smo-lifting. Khi đó $t = 0$ trong $k[t]/(t^2)$, và điều này sai. Tính chất còn thiếu là tính phẳng (Chương 11).

::: check chk:smo-smooth
1. Với những vành $A$ nào thì $\operatorname{Spec} A[x]/(x^2 - 2)$ trơn trên $\operatorname{Spec} A$? Kiểm tra với $A = \mathbb{Z}$, $\mathbb{Z}[1/2]$ và $\mathbb{F}_2$.
2. Chứng tỏ rằng $\mathbb{G}_{m, S}$ là trơn trên $S$. Bạn dùng cách trình bày nào?
3. Phép chiếu của đường cong có điểm nút $xy = 0$ lên trục $x$ trơn ở đâu? Dùng số chiều của các thớ thặng dư của $\Omega$.
4. Cho $X \to S$ là trơn với số chiều tương đối $d$ và $S' \to S$ là một cấu xạ. Tích $X \times_S S'$ có thể rỗng không? Khi đó số chiều tương đối của nó là gì?
:::

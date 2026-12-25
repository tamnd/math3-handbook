---
title: "Các đại số quaternion"
source: content/T5-local-fields/11-hilbert-symbol/08-lqfm-quaternion.md
source_hash: "0fc7fa24"
translator: agent
reviewed_by: ""
---

Dạng không đẳng hướng duy nhất hạng $4$ là chuẩn của một đại số. Ta viết $\mathsf A_{a, b}$ cho [[quaternion-algebra|đại số quaternion]] trong @def:csa-quaternion-algebra, vì trong chương này $(a, b)$ là ký hiệu. Nó có cơ sở $1, i, j, ij$ với $i^2 = a$, $j^2 = b$ và $ji = -ij$. Theo @eq:csa-norm, chuẩn của nó là dạng toàn phương
$$ N(x_0 + x_1i + x_2j + x_3ij) = x_0^2 - ax_1^2 - bx_2^2 + abx_3^2 , \qquad N \cong \langle 1, -a, -b, ab \rangle . $$ {#eq:lqfm-quaternion-norm}
Chuẩn này có tính nhân, tức là $N(xy) = N(x)N(y)$ (@prop:csa-quaternion-norm). Theo @prop:csa-quaternion-simple, có hai trường hợp. Nếu $N$ đẳng hướng thì $\mathsf A_{a, b} \cong M_2(K)$, đại số ma trận. Nếu $N$ không đẳng hướng thì $\mathsf A_{a, b}$ là một đại số chia.

Một quaternion $x_0 + v$ với $v = x_1i + x_2j + x_3ij$ có *phần thuần ảo* $v$. Một quaternion là *thuần ảo* nếu $x_0 = 0$. Với $v$ thuần ảo, ta có $N(v) = -v^2$.

::: lemma lem:lqfm-quaternion-norm (Chuẩn quyết định đại số) {lean="none: Mathlib có đại số quaternion, nhưng không có liên hệ giữa đẳng cấu của chúng và các dạng chuẩn của chúng"}
Cho $K$ là một trường có đặc số khác $2$. Hai đại số quaternion trên $K$ đẳng cấu với nhau khi và chỉ khi các chuẩn của chúng là các dạng toàn phương tương đương.
:::

::: proof
*Từ đại số đến chuẩn.* Ta có thể mô tả các quaternion thuần ảo mà không cần cơ sở. Từ $(x_0 + v)^2 = x_0^2 + v^2 + 2x_0v$ và $v^2 = -N(v) \in K$, ta thấy rằng $x^2 \in K$ khi và chỉ khi $x_0 = 0$ hoặc $v = 0$. Vậy $x \neq 0$ là thuần ảo khi và chỉ khi $x^2 \in K$ và $x \notin K$. Do đó một đẳng cấu $\varphi : \mathsf A \to \mathsf A'$ giữa các đại số biến các quaternion thuần ảo thành các quaternion thuần ảo. Nó là ánh xạ đồng nhất trên $K$. Vậy $N(\varphi(x_0 + v)) = x_0^2 - \varphi(v)^2 = x_0^2 - v^2 = N(x_0 + v)$, và các chuẩn tương đương.

*Từ chuẩn đến đại số.* Giả sử $\mathsf A = \mathsf A_{a, b}$ và $\mathsf A'$ có các chuẩn tương đương. Gọi $N_0$ và $N_0'$ là các chuẩn trên các không gian $V$ và $V'$ gồm các quaternion thuần ảo. Khi đó $N \cong \langle 1 \rangle \perp N_0$ và $N' \cong \langle 1 \rangle \perp N_0'$. Theo @thm:lqfm-cancellation, ta có $N_0 \cong N_0'$. Vậy có một song ánh tuyến tính $f : V \to V'$ với $N_0'(f(v)) = N_0(v)$. Đặt $u = f(i)$ và $w = f(j)$. Khi đó $u^2 = -N_0'(u) = -N_0(i) = a$, và tương tự $w^2 = b$. Mặt khác, $i$ và $j$ trực giao đối với $N_0$, nên $u$ và $w$ trực giao đối với $N_0'$. Vậy $N_0'(u + w) = N_0'(u) + N_0'(w)$, tức là $(u + w)^2 = u^2 + w^2$. Điều này có nghĩa là $uw + wu = 0$. Theo @lem:csa-quaternion-maps, có một đồng cấu $\varphi : \mathsf A_{a, b} \to \mathsf A'$ với $\varphi(i) = u$ và $\varphi(j) = w$. Hạt nhân của nó là một iđêan và không chứa $1$. Vì $\mathsf A_{a, b}$ là đại số đơn nên $\varphi$ là đơn ánh. Cả hai đại số đều có số chiều $4$, nên $\varphi$ là một đẳng cấu.
:::

::: theorem thm:lqfm-quaternion (Các đại số quaternion trên một trường địa phương) {lean="none: chứng minh cần ký hiệu Hilbert như một điều kiện chuẩn và các dạng chuẩn của đại số quaternion, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương có đặc số khác $2$.

1. Với $a, b \in K^\times$, ta có $\mathsf A_{a, b} \cong M_2(K)$ khi và chỉ khi $(a, b) = 1$.
2. Sai khác một đẳng cấu, có đúng một đại số quaternion $D$ trên $K$ là đại số chia. Vậy $\mathsf A_{a, b} \cong D$ khi và chỉ khi $(a, b) = -1$.
3. Sai khác một phép tương đương, chuẩn của $D$ là dạng toàn phương không đẳng hướng duy nhất hạng $4$ trên $K$.
:::

::: proof
1. Ta chứng tỏ rằng $N$ đẳng hướng khi và chỉ khi $(a, b) = 1$. Giả sử $(a, b) = 1$ và $z^2 = ax^2 + by^2$ với $(x, y, z) \neq 0$. Khi đó $z + xi + yj \neq 0$ có chuẩn $z^2 - ax^2 - by^2 = 0$. Để chứng minh chiều ngược lại, giả sử $N(x) = 0$ với $x \neq 0$. Điều này có nghĩa là $x_0^2 - ax_1^2 = b\,(x_2^2 - ax_3^2)$. Nếu $a$ là một bình phương thì $(a, b) = 1$. Nếu không, vế trái là chuẩn của $\alpha = x_0 + x_1\sqrt a$, còn vế phải là $b$ nhân với chuẩn của $\beta = x_2 + x_3\sqrt a$. Nếu một trong hai số $\alpha$ và $\beta$ bằng $0$ thì số kia cũng vậy, và $x = 0$. Vậy cả hai đều khác $0$, và $b = N(\alpha/\beta)$. Theo @prop:lqfm-norm, ta có $(a, b) = 1$.

2. Theo @thm:lqfm-symbol, có $a, b$ với $(a, b) = -1$, nên có một đại số chia. Chuẩn của nó không đẳng hướng và có hạng $4$. Theo @cor:lqfm-anisotropic, mọi dạng không đẳng hướng hạng $4$ đều tương đương. Vậy chuẩn của hai đại số chia như vậy tương đương với nhau, và các đại số đẳng cấu với nhau theo @lem:lqfm-quaternion-norm.

3. Đây lại là hệ quả đó.
:::

Phần thứ nhất đúng trên mỗi trường, nếu ta hiểu $(a, b) = 1$ là điều kiện trong @prop:lqfm-norm. Hai phần còn lại thì đặc biệt. Trên $\mathbb{Q}$, có vô hạn đại số quaternion là đại số chia. Trên $\mathbb{R}$, định lý đúng, và $D$ là đại số của Hamilton. Đối với phần 3 trên $\mathbb{R}$, ta phải thêm “sai khác dấu”, vì dạng $-N$ cũng không đẳng hướng.

Định lý này giải thích biệt thức. Chuẩn $\langle 1, -a, -b, ab \rangle$ luôn có biệt thức $1$, và $\varepsilon = (-1, -1)(a, b)$ theo một phép tính ngắn với @eq:lqfm-rules. Vậy điều kiện $\varepsilon = (-1, -1)$ để có nghiệm trong @thm:lqfm-isotropy chính là điều kiện $(a, b) = 1$.

::: example ex:lqfm-hamilton (Các quaternion Hamilton tại mỗi chỗ)
Cho $a = b = -1$. Ký hiệu $(-1, -1)_v$ bằng $-1$ với $v = 2$ và $v = \infty$, và bằng $1$ với $p$ lẻ. Vậy các quaternion có hệ số trong $\mathbb{Q}_p$ lập thành đại số $M_2(\mathbb{Q}_p)$ với $p$ lẻ, và lập thành một đại số chia với $p = 2$. Đây lại là @ex:lqfm-sums-of-squares với $n = 4$.

Trên $\mathbb{Q}_2$, ta cũng có $(5, 2) = -1$. Vậy $\mathsf A_{5, 2} \cong \mathsf A_{-1, -1}$. Để thấy điều này, ta tìm trong $\mathsf A_{-1, -1}$ một phần tử thuần ảo $u = xi + yj + zij$ với $u^2 = 5$, tức là $x^2 + y^2 + z^2 = -5$. Một nghiệm là $u = i + j + \sqrt{-7}\,ij$, vì $1 + 1 - 7 = -5$.
:::

## Đại số chia nhìn từ bên trong

Đại số chia $D$ có một định giá, giống như một mở rộng trường bậc $4$. Để thấy nó, ta lấy một cơ sở tốt. Cho $L = K(\sqrt\eta)$ là mở rộng bậc hai không phân nhánh, với một phần tử khả nghịch $\eta$ thích hợp. Với $K = \mathbb{Q}_2$, ta lấy $\eta = 5$. Theo @prop:lunr-norm-units, ta có $(\eta, \pi) = -1$. Vậy $D \cong \mathsf A_{\eta, \pi}$. Các phần tử $x_0 + x_1i$ lập thành một bản sao của $L$, và mỗi $x \in D$ là $x = \alpha + \beta j$ với $\alpha, \beta \in L$. Ở đây $j\alpha = \bar\alpha j$, trong đó $\bar\alpha$ là phần tử liên hợp, và $j^2 = \pi$. Khi đó @eq:lqfm-quaternion-norm trở thành
$$ N(\alpha + \beta j) = N_{L/K}(\alpha) - \pi N_{L/K}(\beta) . $$ {#eq:lqfm-norm-pair}

::: proposition prop:lqfm-quaternion-valuation (Định giá của đại số chia) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $D = \mathsf A_{\eta, \pi}$ như trên, và đặt $w(x) = v_K(N(x))$ với $x \in D$, trong đó $w(0) = \infty$. Khi đó
$$ w(\alpha + \beta j) = \min\bigl( 2v_L(\alpha),\ 2v_L(\beta) + 1 \bigr) , $$ {#eq:lqfm-quaternion-valuation}
và $w(xy) = w(x) + w(y)$ và $w(x + y) \geq \min( w(x), w(y) )$ với mọi $x, y \in D$. Tập hợp $\mathcal{O}_D = \{ x : w(x) \geq 0 \}$ là vành $\mathcal{O}_L \oplus \mathcal{O}_Lj$. Các phần tử với $w(x) \geq 1$ lập thành iđêan $j\mathcal{O}_D$, và $\mathcal{O}_D/j\mathcal{O}_D$ là trường có $q^2$ phần tử.
:::

::: proof
Vì $L/K$ không phân nhánh nên $v_K(N_{L/K}(\alpha)) = 2v_L(\alpha)$. Vậy số hạng thứ nhất trong @eq:lqfm-norm-pair có định giá chẵn, còn số hạng thứ hai có định giá lẻ. Hai định giá này khác nhau, nên định giá của tổng là số nhỏ hơn. Đây chính là @eq:lqfm-quaternion-valuation. Quy tắc cho tích đúng vì $N$ có tính nhân. Quy tắc cho tổng suy ra từ @eq:lqfm-quaternion-valuation, vì $v_L$ có tính chất này đối với các tọa độ $\alpha$ và $\beta$.

Theo @eq:lqfm-quaternion-valuation, $w(x) \geq 0$ có nghĩa là $v_L(\alpha) \geq 0$ và $v_L(\beta) \geq 0$. Hai quy tắc trên chứng tỏ rằng $\mathcal{O}_D$ là một vành. Các phần tử với $w(x) \geq 1$ là các phần tử với $v_L(\alpha) \geq 1$. Vì $w(j) = 1$ nên đó là các phần tử $jy$ với $w(y) \geq 0$. Thương là $\mathcal{O}_L/\pi\mathcal{O}_L$, trường thặng dư của $L$.
:::

@fig:lqfm-quaternion biểu diễn các mức của các vectơ cơ sở với $K = \mathbb{Q}_2$.

::: figure fig:lqfm-quaternion {fig=t5-lqfm-quaternion width=0.8}
Cơ sở $1, i, j, ij$ của đại số chia $\mathsf A_{5, 2}$ trên $\mathbb{Q}_2$, với $i^2 = 5$ và $j^2 = 2$, và các bội của nó với các lũy thừa của $2$. Độ cao là định giá $w$ của chuẩn. Phép nhân với $j$ đi lên một mức, và phép nhân với $2$ đi lên hai mức.
:::

::: example ex:lqfm-quaternion-levels (Các mức trên $\mathbb{Q}_2$)
Trong $\mathsf A_{5, 2}$, chuẩn của $1, i, j, ij$ lần lượt là $1, -5, -2, 10$. Vậy các mức của chúng là $0, 0, 1, 1$, như trong hình. Các mức trong một cơ sở trực giao không cho thấy toàn bộ $\mathcal{O}_D$. Phần tử $1 + i$ có chuẩn $1 - 5 = -4$ và mức $2$, mặc dù $1$ và $i$ có mức $0$. Vậy $\frac{1 + i}2$ có mức $0$ và thuộc $\mathcal{O}_D$. Trong $L$, đó là $\frac{1 + \sqrt5}2$, một nghiệm của $x^2 - x - 1$.
:::

Theo ngôn ngữ của Chương 6, $D$ có bậc thặng dư $2$ và chỉ số phân nhánh $2$ trên $K$, và $2 \cdot 2 = 4$ là số chiều của nó. Điều mới trong $D$ là hệ thức $j\alpha = \bar\alpha j$: phép liên hợp bởi $j$ tác động lên trường thặng dư như ánh xạ Frobenius $c \mapsto c^q$. Trong một trường, phép liên hợp là ánh xạ đồng nhất.

::: corollary cor:lqfm-quaternion-fields (Mọi mở rộng bậc hai trong một đại số) {lean="none: chứng minh cần tính duy nhất của đại số chia quaternion, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương có đặc số khác $2$, cho $D$ là đại số quaternion chia của nó, và cho $c \in K^\times$ không phải là một bình phương. Khi đó có một $u \in D$ với $u^2 = c$. Vậy $D$ chứa một bản sao của mỗi mở rộng bậc hai của $K$.
:::

::: proof
Cho $D \cong \mathsf A_{a, b}$. Với một quaternion thuần ảo $u$, ta có $u^2 = ax_1^2 + bx_2^2 - abx_3^2$. Dạng hạng $3$ này có biệt thức $-1$. Theo @cor:lqfm-values, nó biểu diễn mỗi lớp, có thể trừ lớp $-(-1) = 1$. Vậy nó biểu diễn $c$. Các phần tử $x + yu$ với $x, y \in K$ lập thành một trường đẳng cấu với $K(\sqrt c)$.
:::

Trên $\mathbb{Q}_2$, một đại số có số chiều $4$ chứa cả bảy trường bậc hai. Trong T6, các lớp của các đại số chia tâm trên $K$ lập thành một nhóm, gọi là nhóm Brauer. Đối với một trường địa phương, nhóm này là $\mathbb{Q}/\mathbb{Z}$, và lớp của $D$ là phần tử duy nhất cấp $2$ của nó.

::: check chk:lqfm-quaternion
1. Với những chỗ $v$ nào của $\mathbb{Q}$ thì $\mathsf A_{-1, 3}$ trên $\mathbb{Q}_v$ là một đại số chia?
2. Tìm mức $w(x)$ của $x = 2 + i + 3j$ và của $x = 3 + i + 2j$ trong $\mathsf A_{5, 2}$ trên $\mathbb{Q}_2$.
3. Cho $D$ là đại số quaternion chia trên một trường địa phương $K$. Chứng tỏ rằng mỗi $c \in K^\times$ là chuẩn của một phần tử của $D$.
:::

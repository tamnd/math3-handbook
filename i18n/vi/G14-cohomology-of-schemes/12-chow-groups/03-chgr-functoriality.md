---
title: "Phép đẩy tới và phép kéo lùi"
source: content/G14-cohomology-of-schemes/12-chow-groups/03-chgr-functoriality.md
source_hash: "a9f097e4"
translator: agent
reviewed_by: ""
---

## Phép đẩy tới

Ánh xạ $s \mapsto s^2$ gập đôi một đường thẳng, và nó phải biến $[a] + [-a]$ thành $2[a^2]$. Một đa tạp con cũng có thể phủ ảnh của nó nhiều lần.

::: definition def:chgr-push-forward (Phép đẩy tới chu trình) {lean="none: Mathlib có một phép đẩy tới chu trình dưới tên AlgebraicGeometry.AlgebraicCycle.map, với các hàm trọng số thay cho số chiều"}
Cho $f : X \to Y$ là một cấu xạ riêng và $V$ là một đa tạp con của $X$ có số chiều $k$. Ảnh $f(V)$ là đóng. Với cấu trúc rút gọn, nó là một đa tạp con của $Y$. Nếu $\dim f(V) = k$ thì $K(V)$ là một mở rộng hữu hạn của $K(f(V))$, và ta đặt $f_\ast[V] = [K(V) : K(f(V))]\,[f(V)]$. Nếu $\dim f(V) < k$, ta đặt $f_\ast[V] = 0$. **Phép đẩy tới chu trình** là đồng cấu $f_\ast : Z_k(X) \to Z_k(Y)$ với các giá trị này.
:::

Mở rộng này hữu hạn vì cả hai trường đều hữu hạn sinh với bậc siêu việt $k$ trên $K$. Với một cấu xạ riêng $g : Y \to Z$, ta có $(gf)_\ast = g_\ast f_\ast$, vì bậc của các mở rộng trường nhân với nhau. Với một phép nhúng đóng $i : Z \to X$, ánh xạ $i_\ast$ đọc một chu trình trên $Z$ như một chu trình trên $X$.

::: theorem thm:chgr-push-forward (Phép đẩy tới và tương đương hữu tỉ) {lean="none: được để lại cho một lượt sau"}
Cho $f : X \to Y$ là một cấu xạ riêng.

1. Ta có $f_\ast\operatorname{Rat}_k(X) \subseteq \operatorname{Rat}_k(Y)$. Vậy $f_\ast$ được xác định như một đồng cấu $A_k(X) \to A_k(Y)$.
2. Cho $X$ và $Y$ là các đa tạp, $f(X) = Y$ và $r \in K(X)^\times$. Nếu $\dim Y = \dim X$ thì
$$ f_\ast\operatorname{div}_X(r) = \operatorname{div}_Y(N_{K(X)/K(Y)}(r)) . $$ {#eq:chgr-norm}
Nếu $\dim Y < \dim X$ thì $f_\ast\operatorname{div}_X(r) = 0$.
:::

::: proof
Phần 1 suy ra từ phần 2 áp dụng cho các cấu xạ riêng $W \to f(W)$, trong đó $W \subseteq X$ là một đa tạp con có số chiều $k + 1$. Đối với phần 2, đặt $\dim X = k + 1$.

*Hai số chiều bằng nhau.* Cho $V' \subset Y$ là một đa tạp con có đối chiều $1$, $A = \mathcal{O}_{Y,V'}$ và $\kappa = K(V')$. Lược đồ $X' = X \times_Y \operatorname{Spec} A$ gồm các điểm $x \in X$ được biến thành điểm tổng quát của $Y$ hoặc của $V'$. Trong trường hợp thứ nhất, $\overline{\{x\}}$ được biến lên toàn bộ $Y$, nên nó có số chiều $k + 1$, và $x$ là điểm tổng quát của $X$. Trong trường hợp thứ hai, $\overline{\{x\}}$ được biến lên toàn bộ $V'$ và không phải là $X$. Vậy nó có số chiều $k$, và $\kappa(x)$ hữu hạn trên $\kappa$. Thớ trên $V'$ có kiểu hữu hạn trên $\kappa$. Mọi điểm của nó đều đóng, nên nó hữu hạn. Do đó $X' \to \operatorname{Spec} A$ là riêng với các thớ hữu hạn, và nó hữu hạn theo @cor:cohb-finite. Vậy $X' = \operatorname{Spec} B$ với một $A$-môđun hữu hạn $B$. Vành $B$ là một miền nguyên với trường các thương $K(X)$, và $A \subseteq B$ vì $f$ có ảnh trù mật. Các iđêan tối đại của nó ứng với các đa tạp con $V$ có đối chiều $1$ với $f(V) = V'$, trong đó $B_{\mathfrak{m}} = \mathcal{O}_{X,V}$ và $B/\mathfrak{m} = K(V)$. Vậy @eq:chgr-norm-order nói rằng $[V']$ có cùng hệ số ở hai vế của @eq:chgr-norm.

*Số chiều giảm một đơn vị.* Cho $\dim Y = k$ và $F = K(Y)$. Thớ tổng quát $C$ của $f$ là một đa tạp trên $F$ có số chiều $1$, riêng trên $F$, với trường hàm $K(X)$. Các điểm đóng $P$ của nó ứng với các đa tạp con $V$ của $X$ có số chiều $k$ với $f(V) = Y$, và $\mathcal{O}_{C,P} = \mathcal{O}_{X,V}$. Vậy ta phải chỉ ra rằng $\sum_P\operatorname{ord}_P(r)[\kappa(P) : F] = 0$. Nếu $r$ là đại số trên $F$ thì mọi cấp đều bằng $0$ theo @prop:chgr-order. Nếu không, $r$ xác định một cấu xạ từ một phần mở khác rỗng của $C$ đến $\mathbb{P}^1_F$. Gọi $C' \subset C \times_F \mathbb{P}^1_F$ là bao đóng của đồ thị của nó, với các phép chiếu $p : C' \to C$ và $q : C' \to \mathbb{P}^1_F$. Cả hai đều riêng. Ánh xạ $p$ là song hữu tỉ và toàn ánh. Ánh xạ $q$ cũng toàn ánh, vì $r$ không đại số, và $r = q^\ast t$ với tọa độ $t$ của $\mathbb{P}^1_F$. Ta áp dụng trường hợp thứ nhất trên trường $F$. Đối với $p$, nó cho ta $p_\ast\operatorname{div}_{C'}(r) = \operatorname{div}_C(r)$. Đối với $q$, ta có $N(t) = t^d$ với $d = [K(C') : F(t)]$ (@prop:fext-norm-multiplicative), nên $q_\ast\operatorname{div}_{C'}(r) = d([0] - [\infty])$. Với một $0$-chu trình $\sum n_P[P]$, số $\sum n_P[\kappa(P) : F]$ không thay đổi dưới $p_\ast$ và $q_\ast$, vì bậc của các trường nhân với nhau. Số này bằng $0$ với $d([0] - [\infty])$. Vậy nó bằng $0$ với $\operatorname{div}_{C'}(r)$ và với $\operatorname{div}_C(r)$.

*Số chiều giảm ít nhất hai đơn vị.* Không có đa tạp con nào có số chiều $k$ mà ảnh cũng có số chiều $k$.
:::

::: example ex:chgr-norm (Một phủ kép)
Cho $f : \mathbb{A}^1 \to \mathbb{A}^1$ là ánh xạ hữu hạn $x = s^2$ trên $\mathbb{R}$, và đặt $r = s(s - 1)^2(s + 1)/(s - 2)$ (@fig:chgr-norm). Liên hợp của $s$ trên $\mathbb{R}(x)$ là $-s$, nên $N(s - a) = (s - a)(-s - a) = a^2 - x$. Do đó $N(r) = -x(1 - x)^3/(4 - x)$. Mặt khác, $\operatorname{div}(r) = [0] + 2[1] + [-1] - [2]$, và phép đẩy tới của nó là $[0] + 3[1] - [4]$. Đây là ước của $N(r)$. Với $r = s^2 + 1$, ước là một điểm có trường thặng dư $\mathbb{C}$. Ảnh của nó là $2[-1]$, và $N(r) = (x + 1)^2$.
:::

::: figure fig:chgr-norm {fig=g14-chgr-norm width=0.9}
Đường cong $x = s^2$ nằm phía trên trục $x$, với các cấp của $r$ trên đường cong và các cấp của chuẩn của $r$ ở bên dưới. Mỗi cấp ở dưới là tổng của các cấp ở trên nó.
:::

## Bậc của một 0-chu trình

Cho $X$ là riêng trên $K$ và $p : X \to \operatorname{Spec}K$. Ta có $A_0(\operatorname{Spec}K) = \mathbb{Z}$. Vậy $p_\ast$ là một đồng cấu
$$ \deg : A_0(X) \to \mathbb{Z} , \qquad \deg\Bigl(\sum_P n_P[P]\Bigr) = \sum_P n_P[\kappa(P) : K] . $$ {#eq:chgr-degree}
Đây là **bậc của 0-chu trình**. Một cấu xạ $f : X \to Y$ giữa các lược đồ riêng thỏa mãn $\deg f_\ast\alpha = \deg\alpha$. Trên một lược đồ riêng, các $0$-chu trình tương đương có cùng bậc. Điều này sai trên $\mathbb{A}^1$, nơi $[0] = \operatorname{div}(t)$.

## Các họ trên đường thẳng xạ ảnh

Cho $W \subseteq X \times \mathbb{P}^1$ là một đa tạp con có ảnh trù mật trong $\mathbb{P}^1$. Các thớ $W(0)$ và $W(\infty)$ của $W \to \mathbb{P}^1$ là các lược đồ con đóng của $X$ (@fig:chgr-family). Nếu $X$ không riêng, một thớ có thể rỗng, và khi đó chu trình của nó là $0$.

::: figure fig:chgr-family {fig=g14-chgr-family width=0.85}
Một đường cong $W$ trong $X \times \mathbb{P}^1$ với $X = \mathbb{P}^1$. Nó là đồ thị của một hàm có hai không điểm kép và hai cực điểm kép. Trục thẳng đứng cho thấy phần của $\mathbb{P}^1$ từ $0$ đến $\infty$.
:::

::: proposition prop:chgr-families (Tương đương hữu tỉ qua các họ) {lean="none: được để lại cho một lượt sau"}

1. Cho $W \subseteq X \times \mathbb{P}^1$ là một đa tạp con có số chiều $k + 1$ với ảnh trù mật trong $\mathbb{P}^1$. Mỗi thớ trong hai thớ $W(0)$ và $W(\infty)$ hoặc là rỗng, hoặc gồm các thành phần bất khả quy đều có số chiều $k$. Ta có $[W(0)] \sim [W(\infty)]$ trong $Z_k(X)$.
2. Với một $k$-chu trình $\alpha$ trên $X$, ta có $\alpha \sim 0$ khi và chỉ khi $\alpha = \sum_i([W_i(0)] - [W_i(\infty)])$ với hữu hạn đa tạp con $W_i$ như trong phần 1.
:::

::: proof

1. Gọi $t$ là tọa độ của $\mathbb{P}^1$, xem như một hàm trên $W$. Hàm này khác hằng. Gần $t = 0$, thớ $W(0)$ được cho bởi một phương trình duy nhất $t = 0$ trong đa tạp $W$. Vậy các thành phần của nó, nếu có, có đối chiều $1$ (@thm:kpit-principal). Tại một thành phần $V$ như vậy, hệ số của $[W(0)]$ là $\ell(\mathcal{O}_{W,V}/(t)) = \operatorname{ord}_V(t)$. Theo cùng cách, $1/t$ cho ta $[W(\infty)]$. Ở mọi nơi khác, $t$ là một phần tử khả nghịch. Vậy $\operatorname{div}_W(t)$ là hiệu của hai thớ, xem như các chu trình trên $X \times \mathbb{P}^1$. Phép chiếu $p : X \times \mathbb{P}^1 \to X$ là riêng, và nó biến $X \times \{0\}$ và $X \times \{\infty\}$ đẳng cấu lên $X$. Do đó $p_\ast\operatorname{div}_W(t) = [W(0)] - [W(\infty)]$, và theo @thm:chgr-push-forward chu trình này tương đương với $0$.

2. Cho $\alpha = \sum_i\operatorname{div}_{U_i}(r_i)$ với các đa tạp con $U_i$ có số chiều $k + 1$. Ta bỏ đi các $r_i$ đại số trên $K$, vì ước của chúng là $0$. Mỗi $r_i$ còn lại xác định một cấu xạ từ một phần mở khác rỗng của $U_i$ đến $\mathbb{P}^1$. Gọi $W_i \subseteq X \times \mathbb{P}^1$ là bao đóng của đồ thị của nó. Đây là một đa tạp con có số chiều $k + 1$. Ảnh của nó trong $\mathbb{P}^1$ là trù mật, vì $r_i$ siêu việt trên $K$. Phép chiếu $W_i \to U_i$ là riêng và song hữu tỉ, và $t$ trên $W_i$ là $r_i$. Vậy phần 2 của @thm:chgr-push-forward cho ta $\operatorname{div}_{U_i}(r_i) = p_\ast\operatorname{div}_{W_i}(t) = [W_i(0)] - [W_i(\infty)]$.
:::

## Phép kéo lùi phẳng

Ta nói $f : X \to Y$ là *phẳng với số chiều tương đối $n$* nếu $f$ phẳng và mọi thành phần bất khả quy của mọi thớ khác rỗng đều có số chiều $n$. Ví dụ là các phép nhúng mở với $n = 0$, và các phép chiếu $Y \times \mathbb{A}^n \to Y$ và $Y \times \mathbb{P}^n \to Y$. Theo @cor:flm-equal-dimension, một cấu xạ phẳng giữa các lược đồ bất khả quy có một số chiều tương đối.

Cho $f$ thuộc loại này, và cho $V \subseteq Y$ là một đa tạp con có số chiều $k$. *Mỗi thành phần bất khả quy $T$ của $f^{-1}(V)$ có số chiều $k + n$ và được biến thành một tập con trù mật của $V$.* Thật vậy, $f^{-1}(V) \to V$ là phẳng. Theo tính đi xuống (@thm:flt-going-down), điểm tổng quát $x$ của $T$ được biến thành điểm tổng quát của $V$. Vậy $x$ là điểm tổng quát của một thành phần của thớ trên điểm đó, và $\kappa(x)$ có bậc siêu việt $n$ trên $K(V)$, do đó $k + n$ trên $K$. Vậy $f^\ast[V] = [f^{-1}(V)]$ xác định một đồng cấu $f^\ast : Z_k(Y) \to Z_{k+n}(X)$, gọi là **phép kéo lùi phẳng của chu trình**. Với một phép nhúng mở, $f^\ast$ thu hẹp một chu trình vào tập mở.

::: lemma lem:chgr-length (Độ dài và các thành phần) {lean="none: được để lại cho một lượt sau"}
Cho $B$ là một vành địa phương Noether có số chiều $1$, $M$ là một $B$-môđun hữu hạn sinh, và $a \in B$ là một phần tử không thuộc iđêan nguyên tố tối tiểu nào. Đặt $M[a] = \{x \in M : ax = 0\}$. Khi đó $M/aM$ và $M[a]$ có độ dài hữu hạn, và
$$ \ell(M/aM) - \ell(M[a]) = \sum_{\mathfrak{p}}\ell(M_{\mathfrak{p}})\operatorname{ord}_{B/\mathfrak{p}}(a) , $$ {#eq:chgr-length}
trong đó $\mathfrak{p}$ chạy qua các iđêan nguyên tố tối tiểu của $B$.
:::

::: proof
Cả hai môđun đều hữu hạn sinh trên $B/aB$. Vành này có số chiều $0$, nên nó là Artin, và các độ dài hữu hạn. Áp dụng bổ đề con rắn cho ánh xạ nhân với $a$, ta thấy vế trái là cộng tính trên các dãy khớp ngắn. Vế phải cũng cộng tính. Môđun $M$ có một bộ lọc hữu hạn với các thương có dạng $B/\mathfrak{q}$, trong đó $\mathfrak{q}$ là các iđêan nguyên tố. Vậy ta lấy $M = B/\mathfrak{q}$. Nếu $\mathfrak{q}$ là iđêan tối đại thì $a$ tác động trên trường $M$ như $0$ hoặc như một song ánh. Cả hai vế đều bằng $0$. Nếu $\mathfrak{q}$ là tối tiểu thì $a$ khác $0$ trong miền nguyên $B/\mathfrak{q}$, nên $M[a] = 0$ và $\ell(M/aM) = \operatorname{ord}_{B/\mathfrak{q}}(a)$. Ở vế phải, $M_{\mathfrak{p}} = 0$ với $\mathfrak{p} \neq \mathfrak{q}$, và $M_{\mathfrak{q}}$ là một trường.
:::

::: theorem thm:chgr-pull-back (Phép kéo lùi phẳng) {lean="none: được để lại cho một lượt sau"}
Cho $f : X \to Y$ là phẳng với số chiều tương đối $n$.

1. Cho $Z \subseteq Y$ là một lược đồ con đóng có mọi thành phần đều có số chiều $k$. Khi đó $f^\ast[Z] = [f^{-1}(Z)]$. Nếu $g : Y \to S$ là phẳng với số chiều tương đối $m$ thì $gf$ là phẳng với số chiều tương đối $m + n$ và $(gf)^\ast = f^\ast g^\ast$.
2. Cho $W \subseteq Y$ là một đa tạp con, $r \in K(W)^\times$ và $[f^{-1}(W)] = \sum_i m_i[X_i]$. Gọi $r_i$ là ảnh của $r$ trong $K(X_i)$. Khi đó
$$ f^\ast\operatorname{div}_W(r) = \sum_i m_i\operatorname{div}_{X_i}(r_i) . $$ {#eq:chgr-pull-div}
Vậy $f^\ast$ được xác định như một đồng cấu $A_k(Y) \to A_{k+n}(X)$.

3. Cho $h : S \to Y$ là một cấu xạ riêng và $S' = S \times_Y X$, với các phép chiếu $f' : S' \to S$ và $h' : S' \to X$. Khi đó $f'$ là phẳng với số chiều tương đối $n$, $h'$ là riêng, và $f^\ast h_\ast = h'_\ast f'^\ast$ trên $Z_k(S)$.
:::

::: proof

1. Cho $T$ là một thành phần của $f^{-1}(Z)$ với điểm tổng quát $x$. Như trên, $f(x)$ là điểm tổng quát của một thành phần $V$ của $Z$. Đặt $R = \mathcal{O}_{Z,V}$ và $R' = \mathcal{O}_{f^{-1}(Z),T}$, và gọi $\mathfrak{m}$ là iđêan tối đại của $R$. Vành $R'$ phẳng trên $R$. Một dãy hợp thành của $R$ có $\ell(R)$ thương $R/\mathfrak{m}$. Sau khi lấy tích tensor với $R'$, ta được một bộ lọc của $R'$ với $\ell(R)$ thương $R'/\mathfrak{m}R'$. Vậy
$$ \ell(R') = \ell(R)\,\ell(R'/\mathfrak{m}R') . $$ {#eq:chgr-flat-length}
Ở đây $R'/\mathfrak{m}R'$ là vành địa phương của $f^{-1}(V)$ tại $x$. Vậy $\ell(R')$ là hệ số của $[T]$ trong $f^\ast[Z]$. Thớ của $gf$ trên $s$ là phẳng với số chiều tương đối $n$ trên thớ $Y_s$. Vậy các thành phần của nó có số chiều $m + n$, theo lập luận trên áp dụng trên trường $\kappa(s)$. Cuối cùng, $f^\ast g^\ast[V] = f^\ast[g^{-1}(V)] = [f^{-1}(g^{-1}(V))]$.

2. Ta có thể thay $Y$ bằng $W$ và $X$ bằng $f^{-1}(W)$. Cho $\dim W = k + 1$, cho $T \subset X$ là một đa tạp con có số chiều $k + n$, và gọi $V$ là bao đóng của $f(T)$. Ta so sánh các hệ số của $[T]$. Nếu $V = W$ thì $r$ là một phần tử khả nghịch trong $\mathcal{O}_{W,V} = K(W)$, và ảnh của nó trong vành địa phương của mỗi $X_i \supset T$ cũng vậy. Cả hai hệ số đều bằng $0$, vì mỗi thành phần của nghịch ảnh của một $V' \neq W$ được biến vào $V'$. Nếu $V \neq W$ thì $T \subseteq f^{-1}(V)$ cho ta $k + n \leq \dim V + n$. Vậy $\dim V = k$, và $T$ là một thành phần của $f^{-1}(V)$. Nó không phải là thành phần của một $f^{-1}(V')$ nào khác với $\dim V' = k$.

Đặt $A = \mathcal{O}_{W,V}$ và $B = \mathcal{O}_{X,T}$, trong đó $B$ phẳng trên $A$. Mọi $X_i$ đều có số chiều $k + 1 + n$, nên $\dim B = 1$. Cả hai vế là cộng tính theo $r$, nên ta lấy $r = a \in A$. Như trong @eq:chgr-flat-length, một bộ lọc của $A/aA$ cho ta $\ell(B/aB) = \operatorname{ord}_V(a)\,\ell(B/\mathfrak{m}_AB)$. Đây là hệ số của $[T]$ ở vế trái. Vì $B$ phẳng, $a$ không phải là một ước của không trên $B$. Vậy $a$ không nằm trong iđêan nguyên tố tối tiểu nào, và @lem:chgr-length với $M = B$ cho ta $\ell(B/aB) = \sum_i m_i\operatorname{ord}_T(r_i)$, là hệ số ở vế phải.

3. Phép đổi cơ sở giữ tính phẳng và tính riêng của các cấu xạ. Thớ của $f'$ trên $s \in S$ là đổi cơ sở của thớ $X_{h(s)}$ từ $\kappa = \kappa(h(s))$ lên $\kappa' = \kappa(s)$. Ta chỉ ra rằng các thành phần của nó có số chiều $n$. Cho $T$ là một thành phần của $X_{h(s)}$ với cấu trúc rút gọn, và $t_1, \dots, t_n$ là một cơ sở siêu việt của trường hàm $M$ của nó trên $\kappa$. Theo tính đi xuống, mỗi thành phần của $T_{\kappa'}$ có điểm tổng quát nằm trên điểm tổng quát của $T$, nên nó được cho bởi một iđêan nguyên tố tối tiểu của $M \otimes_\kappa\kappa'$. Vành này phẳng và nguyên trên miền nguyên $\kappa(t_1, \dots, t_n) \otimes_\kappa\kappa'$, mà trường các thương có bậc siêu việt $n$ trên $\kappa'$. Một iđêan nguyên tố tối tiểu nằm trên $0$, nên trường thặng dư của nó có cùng bậc siêu việt.

Đối với công thức, cho $\alpha = [V]$. Ta có thể thay $S$ bằng $V$, $Y$ bằng $h(V)$ và $X$ bằng $f^{-1}(h(V))$. Vậy $S$ và $Y$ là các đa tạp, và $h$ là toàn ánh. Nếu $\dim Y < \dim S$ thì $h_\ast[S] = 0$. Mỗi thành phần của $S'$ có số chiều $\dim S + n$, và ảnh của nó trong $X$ có số chiều nhiều nhất là $\dim Y + n$. Vậy $h'_\ast[S'] = 0$. Bây giờ cho $\dim Y = \dim S$ và $d = [K(S) : K(Y)]$. Cho $T$ là một thành phần của $X$ với điểm tổng quát $x$, và $B = \mathcal{O}_{X,T}$, một $K(Y)$-đại số Artin địa phương. Như trong chứng minh của @thm:chgr-push-forward, thớ tổng quát của $h$ là một điểm, $\operatorname{Spec}K(S)$. Vậy $S' \times_X \operatorname{Spec}B = \operatorname{Spec}C$ với $C = K(S) \otimes_{K(Y)} B$. Đây là một $B$-môđun tự do có hạng $d$, và nó là tích của các vành địa phương $C_j$ của nó. Chúng là các vành địa phương của $S'$ tại các điểm tổng quát của các thành phần được biến lên toàn bộ $T$. Gọi $\kappa_j$ là các trường thặng dư của chúng. Hệ số của $[T]$ trong $h'_\ast[S']$ là $\sum_j\ell(C_j)[\kappa_j : \kappa(x)] = \ell_B(C) = d\,\ell(B)$. Đây là hệ số của $[T]$ trong $f^\ast h_\ast[S] = d\,[X]$.
:::

::: check chk:chgr-functoriality

1. Cho $f : \mathbb{P}^1 \to \mathbb{P}^1$ là ánh xạ $x = s^2$ và $a \neq 0$, $\operatorname{char}K \neq 2$. Tính $f^\ast[a^2]$, $f^\ast[0]$ và $f_\ast f^\ast[0]$.
2. Cho $p : \mathbb{P}^1 \times \mathbb{P}^1 \to \mathbb{P}^1$ là phép chiếu thứ nhất. Tính $p_\ast$ của đường chéo, của một thớ của $p$ và của một thớ của phép chiếu kia.
3. Cho $W \subset \mathbb{A}^1 \times \mathbb{P}^1$ là đồ thị của $r = x$, và $X = \mathbb{A}^1$. Nó cho ta quan hệ nào trong $A_0(\mathbb{A}^1)$, và quan hệ nào trong $A_0(\mathbb{P}^1)$?
:::

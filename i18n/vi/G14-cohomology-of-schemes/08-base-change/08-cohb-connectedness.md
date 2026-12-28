---
title: "Các thớ liên thông"
source: content/G14-cohomology-of-schemes/08-base-change/08-cohb-connectedness.md
source_hash: "cfce72c9"
translator: agent
reviewed_by: ""
---

## Hai đường thẳng chéo nhau gặp nhau

Cho $k$ là một trường và $\mathbb{A}^1_k = \operatorname{Spec} k[t]$. Trong $\mathbb{P}^3$ với các tọa độ $w, x, y, z$, gọi $L$ là đường thẳng $x = z = 0$, và gọi $L_t$ là đường thẳng $y = z - tw = 0$. Với $t \neq 0$, chúng chéo nhau, và với $t = 0$, chúng gặp nhau. @ex:flm-lines cho ta họ phẳng $X \subset \mathbb{P}^3_{k[t]}$ gồm các cặp này và thớ $X_0$ của nó trên $t = 0$, với iđêan $(xy, xz, yz, z^2)$. Thớ này gồm hai đường thẳng cắt nhau và một điểm nhúng tại nơi chúng gặp nhau (@fig:cohb-skew). Mọi thớ đều có $\chi = 2$. Thớ $X_0$ là liên thông, còn mọi thớ khác thì không. Thành phần thứ hai đã đi đâu?

::: example ex:cohb-skew (Các hàm trên một cặp đường thẳng)
Hàm $s = z/w$ bằng $0$ trên $L$ và bằng $t$ trên $L_t$. Nó chính quy trên toàn bộ $X$: tại một điểm với $w = 0$, hoặc $x$ hoặc $y$ là một phần tử khả nghịch. Các phương trình $x(z - tw) = 0$ và $yz = 0$ cho thấy rằng $z = tw$ hoặc $z = 0$ ở gần điểm này, nên $s = t$ hoặc $s = 0$ ở đó. Trên $X$, ta có $s^2 = ts$.

Tại mọi điểm $c \neq 0$ của đường thẳng, dù đóng hay không, thớ có $h^0(c) = 2$ với cơ sở $1, s$. Trên $X_0$, các bội của $s$ lập thành các hàm tại điểm nhúng. Chúng là hạt nhân của $\mathcal{O}_{X_0} \to \mathcal{O}_{L \cup L_0}$, một không gian có số chiều $1$, và $L \cup L_0$ là một đường conic phẳng với $h^0 = 1$ (@prop:cpsp-hypersurface). Vậy một lần nữa $h^0(0) = 2$ với cơ sở $1, s$. Theo @thm:cohb-grauert, $f_\ast\mathcal{O}_X$ là tự do địa phương hạng $2$ và giao hoán với việc chuyển sang các thớ. Vậy
$$ H^0(X, \mathcal{O}_X) = k[t] \oplus k[t]s = k[t, s]/(s(s - t)) . $$ {#eq:cohb-skew}
Phổ của vành này là hợp của hai đường thẳng $s = 0$ và $s = t$, cắt nhau tại gốc tọa độ. Trên $c \neq 0$, phổ này có hai điểm, và trên $0$, nó có một điểm. Đó là các thành phần liên thông của các thớ.
:::

Đây là quy luật chung. Đại số hữu hạn $f_\ast\mathcal{O}_X$ cho biết các thành phần liên thông của mọi thớ.

## Định lý liên thông

::: theorem thm:cohb-connected (Định lý liên thông Zariski) {lean="none: phát biểu dùng ảnh trực tiếp của bó cấu trúc qua một cấu xạ riêng, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương và $f : X \to Y$ là một cấu xạ riêng sao cho $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ là một đẳng cấu. Khi đó mỗi thớ $X_y$ là khác rỗng và liên thông hình học trên $\kappa(y)$.
:::

Đây là **định lý liên thông Zariski**. *Liên thông hình học* có nghĩa là $(X_y)_K$ liên thông với mỗi trường mở rộng $K$ của $\kappa(y)$ (@def:fpr-geometrically).

::: proof
Theo @thm:cech-flat-base-change, ta có thể thay $Y$ bằng $\operatorname{Spec} \mathcal{O}$ với vành địa phương Noether $\mathcal{O} = \mathcal{O}_{Y,y}$. Khi đó $H^0(X, \mathcal{O}_X) = \mathcal{O}$. Đặt $\kappa = \kappa(y)$.

*Khác rỗng và liên thông.* Theo @cor:cohb-formal-local, $\varprojlim H^0(X_m, \mathcal{O}_{X_m}) = \hat{\mathcal{O}}$. Vành này là địa phương (@prop:acmp-local), nên nó khác $0$, và các phần tử lũy đẳng của nó chỉ là $0$ và $1$. Nếu $X_y = X_1$ là rỗng thì mọi $X_m$ là rỗng, và giới hạn bằng $0$. Giả sử $X_y$ là hợp rời của hai tập mở khác rỗng. Mọi $X_m$ có cùng một không gian. Các hàm $e_m$ trên $X_m$ bằng $1$ trên tập thứ nhất và bằng $0$ trên tập thứ hai là các phần tử lũy đẳng, và chúng tương thích với các phép thu hẹp. Chúng cho ta một phần tử lũy đẳng của $\hat{\mathcal{O}}$ không bằng $0$ và cũng không bằng $1$. Đây là một mâu thuẫn.

*Sau một mở rộng hữu hạn.* Cho $\kappa' = \kappa[u]/(p)$ với một đa thức đơn khởi bất khả quy $p$, và cho $P \in \mathcal{O}[u]$ là một đa thức đơn khởi và là một phép nâng của $p$. Vành $\mathcal{O}' = \mathcal{O}[u]/(P)$ là một $\mathcal{O}$-môđun tự do có hạng hữu hạn. Mọi iđêan tối đại của nó nằm trên iđêan tối đại $\mathfrak{m}$ của $\mathcal{O}$, và $\mathcal{O}'/\mathfrak{m}\mathcal{O}' = \kappa'$. Vậy $\mathcal{O}'$ là một vành địa phương Noether với trường thặng dư $\kappa'$. Đặt $X' = X \times_Y \operatorname{Spec} \mathcal{O}'$. Theo phép đổi cơ sở phẳng, $H^0(X', \mathcal{O}_{X'}) = \mathcal{O}'$. Phần thứ nhất của chứng minh áp dụng được cho $X' \to \operatorname{Spec} \mathcal{O}'$, nên $X_y \times_\kappa \kappa'$ là liên thông. Mỗi mở rộng hữu hạn của $\kappa$ là một tháp gồm các mở rộng đơn như vậy. Do đó $X_y \times_\kappa \kappa'$ là liên thông với mỗi mở rộng hữu hạn $\kappa'$ của $\kappa$.

*Mọi mở rộng.* Gọi $\overline\kappa$ là một bao đóng đại số và đặt $R = H^0(X_y, \mathcal{O})$, một $\kappa$-đại số hữu hạn chiều (@cor:sfin-functions). Với mỗi trường mở rộng $K$, vành các hàm trên $(X_y)_K$ là $R \otimes_\kappa K$. Một phần tử lũy đẳng của $R \otimes_\kappa \overline\kappa$ nằm trong $R \otimes_\kappa \kappa'$ với một mở rộng hữu hạn $\kappa'$ nào đó, nên nó là $0$ hoặc $1$. Do đó $R \otimes_\kappa \overline\kappa$ là một vành địa phương với iđêan tối đại lũy linh và trường thặng dư $\overline\kappa$. Cho $K$ là một trường mở rộng bất kỳ của $\kappa$, và cho $\Omega$ là một trường chứa $\overline\kappa$ và $K$. Khi đó $R \otimes_\kappa \Omega$ cũng là địa phương, với trường thặng dư $\Omega$. Vậy vành này và vành con $R \otimes_\kappa K$ của nó chỉ có các phần tử lũy đẳng $0$ và $1$, và $(X_y)_K$ là liên thông.
:::

::: example ex:cohb-normal-target (Cấu xạ song hữu tỉ đến một lược đồ chuẩn tắc)
Cho $Y$ là một lược đồ Noether nguyên chuẩn tắc, $X$ là một lược đồ nguyên và $f : X \to Y$ là một cấu xạ riêng, đồng thời là một đẳng cấu trên một tập mở khác rỗng. Khi đó $f_\ast\mathcal{O}_X = \mathcal{O}_Y$. Để thấy điều đó, cho $V = \operatorname{Spec} A$ là một tập mở afin của $Y$. Vành $H^0(f^{-1}(V), \mathcal{O}_X)$ nằm giữa $A$ và trường các thương của $A$, và nó là một $A$-môđun hữu hạn sinh (@thm:sfin-proper). Vậy các phần tử của nó là nguyên trên $A$, và nó bằng $A$. Do đó mọi thớ của $f$ là liên thông hình học. Với phép nổ của mặt phẳng tại một điểm, thớ trên điểm đó là $\mathbb{P}^1$. Đích cần phải là chuẩn tắc: nếu một đường cong có một điểm nút thì chuẩn hóa của đường cong đó có hai điểm nằm trên điểm nút này (@exr:cohb-node).
:::

## Số chiều của các thớ

Cùng nguyên lý này cho ta một cận cho các bậc mà ở đó các ảnh trực tiếp có thể khác không.

::: corollary cor:cohb-fibre-dimension (Số chiều của thớ chặn các ảnh trực tiếp) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao qua các cấu xạ riêng, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, $f : X \to Y$ là một cấu xạ riêng và $y \in Y$ là một điểm mà thớ $X_y$ có số chiều $n$, với $n = -\infty$ nếu $X_y$ là rỗng. Khi đó với mỗi bó mạch lạc $\mathcal{F}$ trên $X$ và mỗi $i \geq 0$ với $i > n$, bó $R^if_\ast\mathcal{F}$ bằng $0$ trong một lân cận của $y$.
:::

::: proof
Mọi $X_m$ trong @cor:cohb-formal-local có không gian của $X_y$, một không gian Noether có số chiều $n$. Vậy $H^i(X_m, \mathcal{F}_m) = 0$ với $i > n$ theo @thm:shfc-vanishing. Do đó đầy đủ hóa của thớ $(R^if_\ast\mathcal{F})_y$ của bó tại $y$ bằng $0$. Thớ này của bó là hữu hạn sinh, nên nó bằng $0$ theo @cor:acmp-embeds. Một bó mạch lạc có thớ tại $y$ bằng $0$ thì bằng $0$ ở gần $y$.
:::

## Phân tích Stein

::: theorem thm:cohb-stein (Phân tích Stein) {lean="none: phát biểu dùng ảnh trực tiếp của bó cấu trúc qua một cấu xạ riêng, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương và $f : X \to Y$ là một cấu xạ riêng. Đặt $Y' = \operatorname{Spec}_Y f_\ast\mathcal{O}_X$ với cấu xạ afin $g : Y' \to Y$ của nó. Khi đó $f$ được phân tích thành
$$ X \xrightarrow{\ f'\ } Y' \xrightarrow{\ g\ } Y , $$ {#eq:cohb-stein}
trong đó $g$ là hữu hạn, $f'$ là riêng và $\mathcal{O}_{Y'} \to f'_\ast\mathcal{O}_X$ là một đẳng cấu. Mọi thớ của $f'$ là khác rỗng và liên thông hình học. Với mỗi $y \in Y$, các điểm của $Y'$ trên $y$ tương ứng với các thành phần liên thông của $X_y$.
:::

Đây là **phân tích Stein** của $f$ (@fig:cohb-stein).

::: figure fig:cohb-stein {fig=g14-cohb-stein width=0.9}
Phân tích Stein. Cấu xạ $f'$ co mỗi thành phần liên thông của một thớ về một điểm.
:::

::: proof
Bó $f_\ast\mathcal{O}_X$ là mạch lạc theo @thm:sfin-proper, nên $g$ là hữu hạn. Theo @thm:qcoh-relative-spec, ánh xạ đồng nhất của $f_\ast\mathcal{O}_X$ cho ta cấu xạ $f'$ trên $Y$. Trên một tập mở afin $V$ của $Y$, cả $Y'$ và $X$ đều có các hàm $H^0(f^{-1}(V), \mathcal{O}_X)$, và $f'$ là ánh xạ đồng nhất trên các hàm này. Điều này cho ta $g_\ast\mathcal{O}_{Y'} = g_\ast(f'_\ast\mathcal{O}_X)$. Một bó tựa mạch lạc trên $Y'$ được xác định bởi ảnh trực tiếp của nó qua cấu xạ afin $g$. Vậy $\mathcal{O}_{Y'} = f'_\ast\mathcal{O}_X$. Vì $X$ là riêng trên $Y$ và $Y'$ là tách trên $Y$ nên cấu xạ $f'$ là riêng (@prop:vlc-proper-rules). Theo @thm:cohb-connected, các thớ của nó là khác rỗng và liên thông hình học.

Cho $y \in Y$. Tập $g^{-1}(y)$ là hữu hạn và rời rạc (@prop:mph-finite-closed). Vậy $X_y$ là hợp rời của hữu hạn tập đóng $f'^{-1}(y')$ với $y' \in g^{-1}(y)$. Mỗi tập này là liên thông và khác rỗng. Vậy chúng là các thành phần liên thông của $X_y$.
:::

::: example ex:cohb-stein-square (Một căn bậc hai của cơ sở)
Cho $k$ là một trường có đặc số $\neq 2$, và cho $q : \mathbb{P}^1_k \to \mathbb{P}^1_k$ là cấu xạ $w \mapsto w^2 = t$. Cho $f : \mathbb{P}^1_k \times \mathbb{P}^1_k \to \mathbb{P}^1_k$ là hợp thành của phép chiếu thứ nhất $p$ rồi đến $q$. Vì $p_\ast\mathcal{O} = \mathcal{O}$ (@thm:cpsp-projective-bundle) nên ta được $f_\ast\mathcal{O} = q_\ast\mathcal{O} = \mathcal{O} \oplus \mathcal{O}(-1)$, theo @ex:cech-double-cover với $g = 0$. Vậy phân tích Stein là $f = q \circ p$. Khi $c \neq 0$ là một bình phương trong $k$, thớ $f^{-1}(c)$ gồm hai đường thẳng $\mathbb{P}^1_k$. Nếu $c \in k$ không phải là một bình phương thì thớ này là $\mathbb{P}^1$ trên trường $k(\sqrt{c})$. Nó liên thông, nhưng không liên thông hình học trên $k$. Trên $0$, thớ là liên thông và không rút gọn.
:::

## Thớ hữu hạn

::: corollary cor:cohb-finite (Riêng và tựa hữu hạn thì hữu hạn) {lean="none: Mathlib có kết quả này dưới tên AlgebraicGeometry.IsFinite.of_isProper_of_locallyQuasiFinite, và thư viện này chưa phát biểu nó"}
Cho $Y$ là một lược đồ Noether địa phương và $f : X \to Y$ là một cấu xạ riêng có các thớ hữu hạn. Khi đó $f$ là hữu hạn.
:::

::: proof
Cho $f = g \circ f'$ là phân tích Stein. Ta chỉ ra rằng $f'$ là một đẳng cấu. Một thớ $X_y$ có kiểu hữu hạn trên một trường và có hữu hạn điểm. Các điểm đóng của nó nằm trù mật trong mỗi tập con đóng của nó (@prop:mph-closed-points). Vậy mỗi tập con đóng gồm toàn điểm đóng, mọi điểm của $X_y$ là đóng, và $X_y$ là rời rạc. Một thớ của $f'$ là một tập con liên thông khác rỗng của một không gian như vậy. Vậy nó là một điểm, và $f'$ là song ánh.

Cho $y' \in Y'$, gọi $x$ là nghịch ảnh của nó, cho $W$ là một lân cận mở afin của $y'$ và $U \subseteq f'^{-1}(W)$ là một lân cận mở afin của $x$. Tập $f'(X \setminus U)$ là đóng, và nó không chứa $y'$. Vậy có một tập mở chính $V = W_h$ chứa $y'$ với $f'^{-1}(V) \subseteq U$. Khi đó $f'^{-1}(V) = U_h$ là afin, và vành của nó là $H^0(V, f'_\ast\mathcal{O}_X) = H^0(V, \mathcal{O}_{Y'})$. Vậy $f'$ là một đẳng cấu trên $V$.
:::

Nếu các thớ là hữu hạn nhưng $f$ không riêng thì có những điểm bị thiếu. Định lý chính Zariski nói rằng đó là trở ngại duy nhất.

::: theorem thm:cohb-zariski (Định lý chính Zariski) {lean="none: Mathlib có một dạng dùng chuẩn hóa tương đối trong AlgebraicGeometry.ZariskisMainTheorem, và thư viện này chưa phát biểu dạng dùng một lược đồ hữu hạn"}
Cho $Y$ là một lược đồ Noether và $f : X \to Y$ là một cấu xạ tựa xạ ảnh có các thớ hữu hạn. Khi đó có một phép nhúng mở $j : X \to Y'$ và một cấu xạ hữu hạn $g : Y' \to Y$ với $f = g \circ j$.
:::

::: proof
*Một compact hóa.* Theo định nghĩa, $f$ là hợp thành của một phép nhúng tựa compact $X \to \mathbb{P}^n_Y$ rồi đến phép chiếu. Gọi $\overline{X}$ là ảnh theo nghĩa lược đồ của phép nhúng này (@prop:fpr-image). Phép nhúng này là đóng trong một tập mở $W$ của $\mathbb{P}^n_Y$. Iđêan của $\overline{X}$ được lập trên các tập mở afin, nên $\overline{X} \cap W = X$. Do đó $X$ là một lược đồ con mở của lược đồ $\overline{X}$, và $\overline{X}$ là xạ ảnh trên $Y$. Cho $\overline{X} \xrightarrow{h} Y' \xrightarrow{g} Y$ là phân tích Stein.

*Một điểm trong thớ.* Cho $x \in X$, đặt $y = f(x)$ và $y' = h(x)$. Như trong chứng minh trước, $X_y$ là rời rạc, và nó là mở trong $\overline{X}_y$. Vậy $\{x\}$ là mở trong $\overline{X}_y$. Vì $x$ là đóng trong $X_y$ nên nó cũng là đóng trong $\overline{X}_y$ (@prop:mph-closed-points). Tập $h^{-1}(y') \subseteq \overline{X}_y$ là liên thông và chứa $x$. Vậy $h^{-1}(y') = \{x\}$.

*Phép nhúng mở.* Tập $V' = Y' \setminus h(\overline{X} \setminus X)$ là mở, vì $h$ là đóng. Bước trước cho thấy rằng $h(x) \in V'$ với mỗi $x \in X$. Vậy $h^{-1}(V') = X$. Cấu xạ $h : X \to V'$ là riêng, mỗi thớ của nó là một điểm, và $\mathcal{O}_{V'} = h_\ast\mathcal{O}_X$. Theo phần thứ hai của chứng minh trước, nó là một đẳng cấu. Vậy $X \cong V'$ là mở trong $Y'$.
:::

Định lý này đúng cho mọi cấu xạ tách, có kiểu hữu hạn và có các thớ hữu hạn (@thm:mph-zariski). Chứng minh vẫn như vậy nếu ta lấy $\overline{X}$ từ định lý Nagata (@thm:vlc-nagata), mà G13 phát biểu không kèm chứng minh.

::: check chk:cohb-connectedness

1. Những thớ nào trong @ex:cohb-skew thỏa mãn kết luận của @thm:cohb-connected, và vì sao điều này không phải là một mâu thuẫn?
2. Phân tích Stein của một cấu xạ hữu hạn là gì?
3. Tìm $j$ và $g$ trong @thm:cohb-zariski cho phép nhúng của $\mathbb{A}^1_k \setminus \{0\}$ trong $\mathbb{A}^1_k$. Khi đó $Y'$ có duy nhất không?
:::

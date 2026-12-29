---
title: "Hàm lồi khả vi ở đâu"
source: content/C17-convex-analysis/03-subdifferentials/07-cvsd-differentiability.md
source_hash: "6aecf0c6"
translator: agent
reviewed_by: ""
---

Một hàm lồi trên $\mathbb{R}$ có đạo hàm tại mọi điểm trừ một số đếm được điểm. Với $\lvert x_1 \rvert$ trên $\mathbb{R}^2$, điều này không còn đúng: các điểm xấu lập thành một đường thẳng. Trong vô hạn chiều, ta dùng định lý Baire, và các điểm tốt lập thành một tập $G_\delta$ trù mật, tức là một giao đếm được của các tập mở trù mật. Mục này chứng minh điều đó cho đạo hàm Gâteaux trên các không gian khả li, và cho đạo hàm Fréchet khi không gian đối ngẫu khả li.

Trong mục này, $U$ là một tập con lồi mở của một không gian Banach $X$, và $f \colon U \to \mathbb{R}$ lồi và liên tục. Ta mở rộng $f$ bằng $+\infty$ ngoài $U$. Khi đó hàm mở rộng lồi, @thm:lcvf-lipschitz cho thấy $f$ Lipschitz địa phương trên $U$, và @thm:cvsd-max-formula áp dụng được tại mỗi điểm của $U$.

## Định lý Baire trong một tập mở

Không gian $U$ không nhất thiết đầy đủ, nên ta dùng @thm:baire-category trong $X$. Cho $G_1, G_2, \dots$ là các tập con mở của $U$, mỗi tập trù mật trong $U$. Khi đó $G_j \cup (X \setminus \overline{U})$ mở và trù mật trong $X$: một tập mở không gặp $U$ thì không gặp $\overline{U}$. Giao $H$ của các tập này trù mật trong $X$, và $H \cap U = \bigcap_j G_j$. Mỗi tập mở $V$ gặp $U$ đều gặp $H \cap U$, vì $V \cap U$ mở và không rỗng. Vậy $\bigcap_j G_j$ là một tập con $G_\delta$ trù mật của $U$.

## Định lý Mazur

::: theorem thm:cvsd-mazur (Mazur) {lean="none: Mathlib không có định lý nào về tính khả vi của các hàm lồi trên một tập G-delta trù mật"}
Cho $X$ là một không gian Banach khả li, và cho $f \colon U \to \mathbb{R}$ lồi và liên tục trên một tập lồi mở $U \subseteq X$. Khi đó tập các điểm mà tại đó $f$ khả vi Gâteaux là một tập con $G_\delta$ trù mật của $U$.
:::

::: proof
Cho $d_1, d_2, \dots$ trù mật trong mặt cầu đơn vị của $X$, và với $k, m \ge 1$ cho
$$ G_{k,m} = \{ x \in U : f'(x; d_k) + f'(x; -d_k) < 1/m \} . $$
Tổng ở vế trái không nhỏ hơn $f'(x; 0) = 0$, theo tính dưới tuyến tính.

Mỗi $G_{k,m}$ mở. Cả hai tỉ sai phân trong @eq:cvsd-quotients giảm khi $t \downarrow 0$, nên tổng của hai giới hạn là infimum theo $t > 0$ của
$$ q_t(x) = \frac{f(x + t d_k) + f(x - t d_k) - 2 f(x)}{t} . $$
Vậy $G_{k,m}$ là hợp theo $t > 0$ của các tập $\{ x : x \pm t d_k \in U , \ q_t(x) < 1/m \}$, và mỗi tập trong số này mở, vì $f$ liên tục.

Mỗi $G_{k,m}$ trù mật trong $U$. Cho $x \in U$ và cho $\varphi(s) = f(x + s d_k)$ với $\lvert s \rvert < r$, trong đó $B(x, r) \subseteq U$. Các đạo hàm một phía của hàm lồi $\varphi$ thỏa mãn $\varphi'_-(s) \le \varphi'_+(s) \le \varphi'_-(s')$ với $s < s'$. Vậy các khoảng mở $(\varphi'_-(s), \varphi'_+(s))$ rời nhau. Mỗi khoảng không rỗng chứa một số hữu tỉ, nên $\varphi'_-(s) = \varphi'_+(s)$ với mọi $s$ trừ một số đếm được giá trị. Tại một $s$ như vậy, với $\lvert s \rvert$ nhỏ tùy ý, $f'(x + s d_k; d_k) + f'(x + s d_k; -d_k) = \varphi'_+(s) - \varphi'_-(s) = 0$.

Cho $x \in \bigcap_{k,m} G_{k,m}$, và đặt $p(d) = f'(x; d)$. Nếu $f$ là $L$-Lipschitz gần $x$, thì mỗi tỉ sai phân trong @eq:cvsd-quotients là $L$-Lipschitz theo $d$ với $t$ nhỏ, nên $\lvert p(d) - p(d') \rvert \le L \lVert d - d' \rVert$. Hàm liên tục $p(d) + p(-d)$ bằng $0$ tại mỗi $d_k$, nên nó bằng $0$ trên mặt cầu, và theo tính thuần nhất, nó bằng $0$ trên $X$. Khi đó $p(d + e) \le p(d) + p(e)$ và $-p(d + e) = p(-d - e) \le -p(d) - p(e)$, nên $p$ tuyến tính, và $\lvert p(d) \rvert \le L \lVert d \rVert$. Vậy $f$ khả vi Gâteaux tại $x$. Ngược lại, tại một điểm khả vi Gâteaux, $p$ tuyến tính, nên $p(d) + p(-d) = 0$ với mọi $d$. Vậy tập các điểm khả vi Gâteaux là $\bigcap_{k,m} G_{k,m}$, và đoạn về định lý Baire kết thúc chứng minh.
:::

Chứng minh dùng định lý Baire và không dùng lý thuyết độ đo.

## Định lý Asplund

::: theorem thm:cvsd-asplund (Asplund) {lean="none: Mathlib không có định lý nào về tính khả vi của các hàm lồi trên một tập G-delta trù mật"}
Cho $X$ là một không gian Banach có không gian đối ngẫu $X^*$ khả li, và cho $f \colon U \to \mathbb{R}$ lồi và liên tục trên một tập lồi mở $U \subseteq X$. Khi đó tập các điểm mà tại đó $f$ khả vi Fréchet là một tập con $G_\delta$ trù mật của $U$.
:::

Kế hoạch của chứng minh:

1. Đo mức độ không khả vi Fréchet tại $x$ bằng một số $\Delta(x, \delta)$, số này giảm về $0$ đúng tại các điểm khả vi Fréchet.
2. Các tập $U_n$ gồm các điểm mà ở đó $\Delta(x, \delta) < 1/n$ với một $\delta$ nào đó là các tập mở, theo cận Lipschitz.
3. Để chứng tỏ $U_n$ trù mật, phủ một hình cầu bằng đếm được các tập đóng, mỗi tập ứng với một điểm của một dãy trù mật trong $X^*$.
4. Theo định lý Baire, một trong các tập đó chứa một hình cầu. Trên hình cầu này, $f$ gần như afin, nên $\Delta$ nhỏ.

::: proof
Với $x \in U$ và $\delta > 0$ sao cho $B(x, \delta) \subseteq U$, cho
$$ \Delta(x, \delta) = \sup_{\lVert h \rVert = 1} \frac{f(x + \delta h) + f(x - \delta h) - 2 f(x)}{\delta} . $$
Với $h$ cố định, tử số $\psi(\delta)$ lồi theo $\delta$ với $\psi(0) = 0$, nên $\psi(\delta) / \delta$ không giảm, và $\Delta(x, \cdot)$ cũng vậy.

Bước 1: $f$ khả vi Fréchet tại $x$ khi và chỉ khi $\Delta(x, \delta) \to 0$ khi $\delta \downarrow 0$. Nếu $f$ có đạo hàm Fréchet $y$, thì $f(x \pm \delta h) - f(x) \mp \langle \delta h, y \rangle = o(\delta)$ đều theo $h$, và tổng của hai biểu thức này cho $\Delta(x, \delta) \to 0$. Ngược lại, cho $y \in \partial f(x)$ và $\rho(h) = f(x + h) - f(x) - \langle h, y \rangle \ge 0$. Khi đó
$$ 0 \le \rho(h) \le \rho(h) + \rho(-h) = f(x + h) + f(x - h) - 2 f(x) \le \lVert h \rVert \, \Delta(x, \lVert h \rVert) , $$
nên $\rho(h) / \lVert h \rVert \to 0$, và $y$ là đạo hàm Fréchet.

Bước 2: cho $U_n$ là tập các $x \in U$ với $\Delta(x, \delta) < 1/n$ với một $\delta$ nào đó. Theo Bước 1 và tính đơn điệu, $\bigcap_n U_n$ là tập các điểm khả vi Fréchet. Cho $x \in U_n$. Vì $\Delta(x, \cdot)$ không giảm, ta có thể thu nhỏ $\delta$ để $f$ là $L$-Lipschitz trên $B(x, 3 \delta) \subseteq U$. Với $\lVert x' - x \rVert < \delta$ và $\lVert h \rVert = 1$, bốn điểm $x \pm \delta h$, $x' \pm \delta h$ nằm trong hình cầu này, và các tử số tại $x$ và tại $x'$ chênh nhau không quá $4 L \lVert x' - x \rVert$. Vậy $\lvert \Delta(x', \delta) - \Delta(x, \delta) \rvert \le 4 L \lVert x' - x \rVert / \delta$, và $U_n$ chứa một hình cầu quanh $x$. Vậy $U_n$ mở.

Bước 3: cho $V \subseteq U$ mở và không rỗng. Ta tìm một điểm của $U_n$ trong $V$. Thu nhỏ $V$ thành một hình cầu mở mà trên đó $f$ là $L$-Lipschitz, và cho $D = \overline{B}(c, \rho) \subseteq V$ với $\rho > 0$. Với $x \in V$ và $w \in \partial f(x)$, bất đẳng thức $\langle h, w \rangle \le f(x + h) - f(x) \le L \lVert h \rVert$ với $h$ nhỏ cho $\lVert w \rVert \le L$. Cho $y_1, y_2, \dots$ trù mật trong $X^*$, cho $r = 1/(4n)$, và cho
$$ E_k = \{ x \in D : \partial f(x) \text{ gặp } \overline{B}(y_k, r) \} . $$
Mỗi $x \in D$ có $\partial f(x) \ne \emptyset$, nên $D = \bigcup_k E_k$. Mỗi $E_k$ đóng. Cho $x_j \to x$ trong $D$ với $w_j \in \partial f(x_j) \cap \overline{B}(y_k, r)$. Các $w_j$ thuộc $L \overline{B}_{X^*}$, tập này compact yếu-sao theo @thm:wtop-alaoglu, nên một lưới con hội tụ yếu-sao tới một $w$ nào đó. Hình cầu $\overline{B}(y_k, r)$ compact yếu-sao, do đó đóng yếu-sao, và chứa $w$. Với $u \in X$,
$$ f(u) \ge f(x_j) + \langle u - x, w_j \rangle + \langle x - x_j, w_j \rangle , \qquad \lvert \langle x - x_j, w_j \rangle \rvert \le L \lVert x - x_j \rVert , $$
và giới hạn theo lưới con cho $f(u) \ge f(x) + \langle u - x, w \rangle$. Vậy $w \in \partial f(x)$, và $x \in E_k$.

Bước 4: hình cầu đóng $D$ là một không gian mêtric đầy đủ. Phần 3 của @cor:baire-category cho một $k$ sao cho $E_k$ có phần trong không rỗng trong $D$. Hình cầu mở $B(c, \rho)$ trù mật trong $D$, nên $E_k$ chứa một hình cầu mở $W$ của $X$. Cho $g = f - y_k$ trên $W$. Với $x, x' \in W$, có một $v \in \partial g(x)$ với $\lVert v \rVert \le r$, nên $g(x') \ge g(x) - r \lVert x' - x \rVert$. Đổi vai trò của hai điểm, ta thấy $g$ là $r$-Lipschitz trên $W$. Cho $x$ là tâm của $W$, và $\delta$ nhỏ hơn bán kính của nó. Phần tuyến tính triệt tiêu trong tử số của $\Delta$, nên
$$ f(x + \delta h) + f(x - \delta h) - 2 f(x) = g(x + \delta h) - g(x) + g(x - \delta h) - g(x) \le 2 r \delta . $$
Vậy $\Delta(x, \delta) \le 2 r = 1/(2n) < 1/n$, và $x \in U_n \cap V$. Đoạn về định lý Baire kết thúc chứng minh.
:::

Bước 3 là chỗ duy nhất dùng giả thiết không gian đối ngẫu khả li: giả thiết này cho phép phủ $D$ bằng đếm được các tập.

## Chuẩn của $\ell^1$

::: example ex:cvsd-ell-one (Chuẩn của $\ell^1$)
Cho $f = \lVert \cdot \rVert_1$ trên $\ell^1$. Theo @thm:refl-l1-dual với độ đo đếm, $(\ell^1)^* = \ell^\infty$. Với $x \ne 0$, @eq:cvsd-norm đòi hỏi $\lVert y \rVert_\infty = 1$ và $\sum x_n y_n = \sum \lvert x_n \rvert$. Vì $x_n y_n \le \lvert x_n \rvert$ với mỗi $n$, điều này đúng khi và chỉ khi $x_n y_n = \lvert x_n \rvert$ với mỗi $n$. Vậy
$$ \partial f(x) = \{ y \in \ell^\infty : y_n = \operatorname{sign} x_n \text{ nếu } x_n \ne 0 , \ \lvert y_n \rvert \le 1 \text{ nếu } x_n = 0 \} , $$
và tại $x = 0$ tập này là hình cầu đơn vị của $\ell^\infty$. Theo @cor:cvsd-gateaux, chuẩn khả vi Gâteaux tại $x$ khi và chỉ khi không tọa độ nào của $x$ bằng $0$, với đạo hàm $y = (\operatorname{sign} x_n)$.

Chuẩn này không khả vi Fréchet tại điểm nào. Tại các điểm có một tọa độ bằng $0$, thậm chí không có đạo hàm Gâteaux. Cho mọi $x_n \ne 0$, và cho $h = -2 x_k e_k$. Khi đó
$$ \lVert x + h \rVert_1 - \lVert x \rVert_1 - \langle h, y \rangle = 0 + 2 \lvert x_k \rvert = \lVert h \rVert_1 . $$
Khi $k \to \infty$, $\lVert h \rVert_1 \to 0$, nhưng phần dư không phải là $o(\lVert h \rVert_1)$. Với $x = (2^{-n})$, đạo hàm là $(1, 1, 1, \dots)$, và $h = -2^{1-k} e_k$ cho phần dư $2^{1-k} = \lVert h \rVert_1$.
:::

Không gian $\ell^1$ khả li, và tập các điểm khả vi Gâteaux của nó, $\bigcap_n \{ x : x_n \ne 0 \}$, là một tập $G_\delta$ trù mật, như @thm:cvsd-mazur khẳng định. Không gian đối ngẫu $\ell^\infty$ của nó không khả li, và kết luận của @thm:cvsd-asplund không còn đúng với nó.

## Các không gian Asplund

::: definition def:cvsd-asplund-space (Không gian Asplund) {lean="none: Mathlib không có không gian Asplund"}
Một không gian Banach $X$ là một **không gian Asplund** khi với mỗi tập lồi mở $U \subseteq X$, mỗi hàm lồi liên tục $f \colon U \to \mathbb{R}$ khả vi Fréchet trên một tập con $G_\delta$ trù mật của $U$.
:::

Theo @thm:cvsd-asplund, mỗi không gian Banach có không gian đối ngẫu khả li là một không gian Asplund, và theo @ex:cvsd-ell-one, không gian $\ell^1$ thì không. Định lý sau được phát biểu mà không chứng minh ở đây. Yost đưa ra một chứng minh với cùng định nghĩa của không gian Asplund [@yost1993, Theorem 6].

::: theorem thm:cvsd-asplund-subspaces (Các không gian con khả li) {lean="none: chỉ phát biểu, không chứng minh"}
Một không gian Banach là một không gian Asplund khi và chỉ khi mỗi không gian con đóng khả li của nó có không gian đối ngẫu khả li.
:::

Vậy mỗi không gian phản xạ là một không gian Asplund, vì một không gian con đóng của một không gian phản xạ là phản xạ theo @thm:refl-subspace, và một không gian phản xạ khả li có không gian đối ngẫu khả li theo @lem:refl-separable.

::: check chk:cvsd-differentiability
1. Hàm $f(x) = \lvert x_1 \rvert + \lvert x_2 \rvert$ trên $\mathbb{R}^2$ khả vi ở đâu? Tập đó có phải là một tập $G_\delta$ trù mật không?
2. Chuẩn của $\ell^1$ có khả vi Gâteaux tại $(1, 0, \frac14, \frac19, \dots)$ không?
3. Tính $\Delta(0, \delta)$ với $f(t) = \lvert t \rvert$ trên $\mathbb{R}$.
:::

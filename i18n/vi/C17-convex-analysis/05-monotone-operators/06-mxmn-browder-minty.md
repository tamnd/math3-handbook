---
title: "Định lý Browder-Minty"
source: content/C17-convex-analysis/05-monotone-operators/06-mxmn-browder-minty.md
source_hash: "cde03b0e"
translator: agent
reviewed_by: ""
---

Hãy tìm $u$ trên $[0, 1]$ với $-u'' + u^3 = h$ và $u(0) = u(1) = 0$. Khi không có số hạng $u^3$, bài toán này tuyến tính, và định lý Lax-Milgram (@thm:hilb-lax-milgram) giải được nó. Số hạng bậc ba không tuyến tính, nhưng $t \mapsto t^3$ là hàm tăng. Mục này chứng tỏ rằng tính đơn điệu và độ tăng ở vô cùng là đủ để giải các phương trình như vậy.

## Định lý Brouwer trong một hình cầu

::: lemma lem:mxmn-brouwer (Không điểm của một trường vectơ) {lean="none: chứng minh dùng định lý điểm bất động Brouwer, và chương này không đưa ra chứng minh Lean"}
Cho $E$ là một không gian tích trong thực hữu hạn chiều với chuẩn $\lvert \cdot \rvert$. Cho $P \colon E \to E$ liên tục, và cho $\rho > 0$ với $\langle P(u), u \rangle \ge 0$ khi $\lvert u \rvert = \rho$. Khi đó $P(u) = 0$ với một $u$ nào đó thỏa mãn $\lvert u \rvert \le \rho$.
:::

::: proof
Giả sử $P$ không có không điểm nào trong hình cầu đóng $B$ bán kính $\rho$. Khi đó $g(u) = - \rho P(u) / \lvert P(u) \rvert$ là một ánh xạ liên tục từ $B$ vào $B$. Hình cầu này khác rỗng, compact và lồi, nên định lý điểm bất động Brouwer ở dạng @lem:fred-brouwer-convex cho $u \in B$ với $g(u) = u$. Khi đó $\lvert u \rvert = \rho$, và
$$ \langle P(u), u \rangle = - \rho \frac{\langle P(u), P(u) \rangle}{\lvert P(u) \rvert} = - \rho \lvert P(u) \rvert < 0 , $$
trái với giả thiết.
:::

## Định lý

Cho $V$ là một [[reflexive-banach-space|không gian Banach phản xạ]] thực. Ta không giả sử rằng $V$ khả li. Một ánh xạ $A \colon V \to V^*$ là *cưỡng bức* nếu $\langle u, A u \rangle / \lVert u \rVert \to \infty$ khi $\lVert u \rVert \to \infty$. Tính hemi-liên tục được định nghĩa trong @sec:mxmn-sums.

::: theorem thm:mxmn-browder-minty (Định lý Browder-Minty) {lean="none: Mathlib không có toán tử đơn điệu từ một không gian Banach vào không gian đối ngẫu của nó"}
Cho $V$ là một không gian Banach phản xạ thực, và cho $A \colon V \to V^*$ đơn điệu, hemi-liên tục và cưỡng bức, với $\operatorname{dom} A = V$. Khi đó với mỗi $h \in V^*$, phương trình $A u = h$ có nghiệm. Nếu $A$ đơn điệu ngặt, tức là $\langle u - v, A u - A v \rangle > 0$ với $u \ne v$, thì nghiệm là duy nhất.
:::

Kế hoạch của chứng minh. Trên mỗi không gian con hữu hạn chiều $F$, @lem:mxmn-brouwer cho $u_F$ thỏa mãn phương trình khi thử với các phần tử của $F$. Tính cưỡng bức giữ mọi $u_F$ trong một hình cầu. Tính compact yếu và tính chất giao hữu hạn cho một điểm tụ yếu chung $u$ của các điểm $u_F$, và ta không cần một dãy nào. Tính đơn điệu được giữ khi qua giới hạn, và @prop:mxmn-hemicontinuous cho $A u = h$.

::: proof
*Một cận.* Theo tính cưỡng bức, có $R > 0$ với $\langle u, A u \rangle > \lVert h \rVert \lVert u \rVert$ khi $\lVert u \rVert \ge R$. Khi đó $\langle u, A u - h \rangle > 0$ với $\lVert u \rVert \ge R$.

*Trường hợp hữu hạn chiều.* Cho $F$ là một không gian con hữu hạn chiều với cơ sở $e_1, \dots, e_m$. Trang bị cho $F$ tích trong mà với nó cơ sở này là trực chuẩn, với chuẩn $\lvert \cdot \rvert$. Định nghĩa $P_F \colon F \to F$ bởi
$$ P_F(u) = \sum_{i = 1}^m \langle e_i, A u - h \rangle e_i . $$
Theo @prop:mxmn-hemicontinuous, mỗi tọa độ là liên tục, nên $P_F$ liên tục. Với $u = \sum_i c_i e_i$, ta được $\langle P_F(u), u \rangle_F = \sum_i c_i \langle e_i, A u - h \rangle = \langle u, A u - h \rangle$. Mọi chuẩn trên $F$ đều tương đương, nên có $c > 0$ với $\lVert u \rVert \ge c \lvert u \rvert$ trên $F$. Với $\lvert u \rvert = R/c$, ta có $\lVert u \rVert \ge R$ và do đó $\langle P_F(u), u \rangle_F > 0$. @lem:mxmn-brouwer cho $u_F \in F$ với $P_F(u_F) = 0$, tức là
$$ \langle v, A u_F \rangle = \langle v, h \rangle \qquad \text{với mọi } v \in F . $$ {#eq:mxmn-galerkin}
Với $v = u_F$, điều này cho $\langle u_F, A u_F - h \rangle = 0$, nên $\lVert u_F \rVert < R$.

*Một điểm chung.* Chọn một $u_G$ cho mỗi không gian con hữu hạn chiều $G$. Với mỗi $F$, cho $W_F$ là bao đóng yếu của $\{ u_G : G \supseteq F \}$. Hình cầu đóng $B_R$ bán kính $R$ là lồi và đóng, nên nó đóng yếu theo @thm:wtop-mazur, và $W_F \subseteq B_R$. Với các không gian con $F_1, \dots, F_k$, tập $W_{F_1} \cap \dots \cap W_{F_k}$ chứa $u_{F_1 + \dots + F_k}$. Vậy các tập đóng yếu $W_F$ có tính chất giao hữu hạn bên trong $B_R$. Hình cầu $B_R$ là compact yếu theo @thm:wtop-reflexive-ball, nên có một $u$ nằm trong mọi $W_F$.

*Giới hạn.* Cố định $v \in V$, và cho $F$ là bao tuyến tính của $v$. Với $G \supseteq F$, tính đơn điệu cho $\langle u_G - v, A u_G - A v \rangle \ge 0$. Vì $u_G - v \in G$, @eq:mxmn-galerkin cho $\langle u_G - v, A u_G \rangle = \langle u_G - v, h \rangle$. Vậy
$$ \langle u_G - v, h - A v \rangle \ge 0 \qquad \text{với mọi } G \supseteq F . $$
Tập $\{ w : \langle w - v, h - A v \rangle \ge 0 \}$ là một nửa không gian đóng yếu, vì $h - A v \in V^*$. Nó chứa mọi $u_G$ với $G \supseteq F$, nên nó chứa $W_F$ và $u$. Điều này đúng với mọi $v$, và @prop:mxmn-hemicontinuous cho $A u = h$.

*Tính duy nhất.* Nếu $A u = A v = h$, thì $\langle u - v, A u - A v \rangle = 0$, nên tính đơn điệu ngặt cho $u = v$.
:::

Không thể bỏ tính cưỡng bức. Trên $\mathbb{R}$, ánh xạ $\arctan$ đơn điệu và liên tục, và miền giá trị của nó là $(-\pi/2, \pi/2)$. Vậy $\arctan u = 2$ không có nghiệm. Ở đây $u \arctan u / \lvert u \rvert \to \pi/2$, một giá trị hữu hạn.

## Hai bài toán biên

::: example ex:mxmn-cubic (Một số hạng bậc ba)
Cho $V = H_0^1(0, 1)$ với $\langle f, g \rangle = \int_0^1 f' g'$, một không gian Hilbert thực theo @prop:hilb-h01. Theo cùng mệnh đề đó, $\lvert u(x) \rvert \le \sqrt{x(1 - x)} \lVert u \rVert \le \frac12 \lVert u \rVert$ với mọi $x$, và $\int_0^1 v^2 \le \lVert v \rVert^2 / 6$. Định nghĩa
$$ \langle v, A u \rangle = \int_0^1 u' v' + \int_0^1 u^3 v , \qquad \langle v, \ell \rangle = \int_0^1 h v , $$
với $h \in L^2(0, 1)$. Số hạng bậc ba nhận giá trị trong không gian đối ngẫu: $\bigl\lvert \int_0^1 u^3 v \bigr\rvert \le \sup \lvert u \rvert^3 \sup \lvert v \rvert \le \lVert u \rVert^3 \lVert v \rVert / 16$. Ngoài ra $\lvert \langle v, \ell \rangle \rvert \le \lVert h \rVert_2 \lVert v \rVert / \sqrt 6$ theo bất đẳng thức Cauchy-Schwarz. Vậy $A u$ và $\ell$ nằm trong $V^*$.

Vì $t \mapsto t^3$ là hàm tăng, $(u^3 - w^3)(u - w) \ge 0$ tại mỗi điểm, và $\langle u - w, A u - A w \rangle \ge \lVert u - w \rVert^2$. Vậy $A$ đơn điệu ngặt, và $\langle u, A u \rangle \ge \lVert u \rVert^2$ làm cho nó cưỡng bức. Với $u, w, z$ cố định, ánh xạ $t \mapsto \langle z, A(u + t w) \rangle$ là một đa thức theo $t$, nên $A$ hemi-liên tục. @thm:mxmn-browder-minty cho đúng một $u \in V$ với $A u = \ell$. Đây là dạng yếu của $-u'' + u^3 = h$ với $u(0) = u(1) = 0$.

Trên mỗi $F$, phương trình @eq:mxmn-galerkin là một hệ hữu hạn, và máy tính có thể giải nó. Lấy $h = 20$ và $F$ sinh bởi các $\sin(k \pi x)$ với $k \le N$. Với $N = 1$ và $u = c \sin(\pi x)$, @eq:mxmn-galerkin với $v = \sin(\pi x)$ trở thành
$$ \frac{\pi^2}{2} c + \frac38 c^3 = \frac{40}{\pi} , $$
vì $\int_0^1 \sin^4(\pi x) \, dx = \frac38$. Nghiệm của nó là $c = 1.98541$. Chương trình `Galerkin` trong `examples/C17/splitting/` giải @eq:mxmn-galerkin bằng phương pháp Newton.

| $N$ | các hệ số của $\sin(k \pi x)$ | $u(1/2)$ |
| --- | --- | --- |
| $1$ | $1.98541$ | $1.9854$ |
| $3$ | $2.00112$, $0$, $0.11062$ | $1.8905$ |
| $5$ | $2.00149$, $0$, $0.11123$, $0$, $0.02140$ | $1.9117$ |
| $21$ | | $1.9066$ |

Một lược đồ sai phân hữu hạn cho $u(1/2) = 1.9065$. Các hệ số có chỉ số chẵn bằng không vì $h$ và phương trình đối xứng qua $x = \frac12$. Khi không có số hạng bậc ba, nghiệm là $10 x (1 - x)$, với $u(1/2) = 2.5$. Số hạng bậc ba kéo nghiệm xuống.
:::

::: example ex:mxmn-p-laplacian (Toán tử p-Laplace)
Cho $p > 1$ và $q = p/(p - 1)$. Cho $V_p$ là tập các hàm $u(x) = \int_0^x g$ với $g \in L^p(0, 1)$ và $\int_0^1 g = 0$, với chuẩn $\lVert u \rVert = \lVert u' \rVert_p$. Vậy $u(0) = u(1) = 0$. Ánh xạ $u \mapsto u'$ là một phép đẳng cự lên tập các $g \in L^p$ với $\int_0^1 g = 0$. Tập này là một không gian con đóng, vì $g \mapsto \int_0^1 g$ liên tục trên $L^p(0, 1)$ theo bất đẳng thức Hölder. Vậy $V_p$ là một không gian Banach, và nó phản xạ theo @prop:refl-ellp và @thm:refl-subspace.

Cho $\varphi(t) = \lvert t \rvert^{p - 2} t$ với $t \ne 0$ và $\varphi(0) = 0$. Vì $p > 1$, $\varphi$ liên tục và tăng ngặt. Định nghĩa $\langle v, A u \rangle = \int_0^1 \varphi(u') v'$. Vì $\lvert \varphi(u') \rvert^q = \lvert u' \rvert^p$, bất đẳng thức Hölder cho $\lvert \langle v, A u \rangle \rvert \le \lVert u \rVert^{p - 1} \lVert v \rVert$, nên $A u \in V_p^*$.

- *Đơn điệu.* $(\varphi(a) - \varphi(b))(a - b) \ge 0$, với dấu bằng chỉ khi $a = b$. Vậy $\langle u - w, A u - A w \rangle \ge 0$. Nếu giá trị này bằng $0$, thì $u' = w'$ hầu khắp nơi và $u = w$. Vậy $A$ đơn điệu ngặt.
- *Cưỡng bức.* $\langle u, A u \rangle = \lVert u \rVert^p$, và $\lVert u \rVert^{p - 1} \to \infty$ vì $p > 1$.
- *Hemi-liên tục.* Với $\lvert t \rvert \le T$, hàm dưới dấu tích phân $\varphi(u' + t w') z'$ bị chặn bởi $(\lvert u' \rvert + T \lvert w' \rvert)^{p - 1} \lvert z' \rvert$, và hàm này khả tích theo bất đẳng thức Hölder. Hàm dưới dấu tích phân phụ thuộc liên tục vào $t$, nên định lý hội tụ bị trội (@thm:mct-dominated) cho tính liên tục theo $t$.

Với $h \in L^1(0, 1)$, ánh xạ $v \mapsto \int_0^1 h v$ nằm trong $V_p^*$, vì $\lvert v(x) \rvert \le \int_0^1 \lvert v' \rvert \le \lVert v' \rVert_p$. Vậy @thm:mxmn-browder-minty cho đúng một $u \in V_p$ với $\int_0^1 \varphi(u') v' = \int_0^1 h v$ với mọi $v \in V_p$. Đây là dạng yếu của $-(\lvert u' \rvert^{p - 2} u')' = h$. Với $p = 2$, đó là bài toán tuyến tính $-u'' = h$.
:::

::: check chk:mxmn-browder-minty
1. $A(u) = u + \sin u$ trên $\mathbb{R}$ có thỏa mãn các giả thiết của @thm:mxmn-browder-minty không? Nghiệm có duy nhất không?
2. Trong @ex:mxmn-cubic, kiểm tra rằng $\int_0^1 \sin^4(\pi x) \, dx = \frac38$.
3. Với $p = 3$ và $h = 1$ trong @ex:mxmn-p-laplacian, nghiệm đối xứng qua $\frac12$. Tìm $u'$ từ $\varphi(u'(x)) = \frac12 - x$.
:::

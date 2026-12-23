---
title: "Định lý Abel"
source: content/G6-riemann-surfaces/07-abel-jacobi/05-ajac-abel.md
source_hash: "21ea0880"
translator: agent
reviewed_by: ""
---

Một ước bậc $0$ là ước chính đúng khi ảnh của nó trong đa tạp Jacobi bằng $0$. Chứng minh một chiều cho ước của $f - t$ di chuyển theo $t$. Chiều kia dựng hàm từ các đường đi.

## Một tổng trên một thớ

Cho $f$ là một hàm phân hình khác hằng trên $X$ có bậc $d$, tức là một ánh xạ chỉnh hình $f \colon X \to \mathbb{P}^1$ bậc $d$ (@prop:rsurf-meromorphic-maps, @thm:brc-degree). Với $t \in \mathbb{P}^1$, cho $f^*[t]$ là ước gồm các điểm nằm trên $t$, mỗi điểm tính với bội của nó. Ước này hữu hiệu, có bậc $d$, và $\operatorname{div} f = f^*[0] - f^*[\infty]$. @fig:ajac-trace cho thấy $d$ điểm này di chuyển theo $t$ như thế nào.

::: figure fig:ajac-trace {fig=g6-ajac-trace width=0.95}
Các ước $f^*[t]$ của hàm $f = \wp'$ bậc $3$ trên một xuyến vuông. (a) Các giá trị $t$ chạy trên một đường đi trong mặt phẳng, từ chấm tới mũi tên. (b) Ba điểm của $f^*[t]$ di chuyển trên xuyến, mỗi điểm theo một đường cong. Đường cong nét đứt rời hình vuông ở bên phải và quay lại ở bên trái. Tổng của chúng trong nhóm của xuyến bằng $0$ tại mọi thời điểm.
:::

::: proposition prop:ajac-trace (Tổng trên một thớ là hằng) {lean="none: chứng minh dùng ánh xạ Abel-Jacobi và bậc của một ánh xạ chỉnh hình, mà Mathlib không có"}
Với một hàm phân hình khác hằng $f$ trên $X$, điểm $A(f^*[t]) \in \operatorname{Jac} X$ như nhau với mọi $t \in \mathbb{P}^1$.
:::

::: proof
Đặt $\Phi(t) = A(f^*[t])$.

*Tính liên tục.* Cho $t_0 \in \mathbb{P}^1$, và cho $p_1, \dots, p_r$ là các điểm nằm trên $t_0$, với các bội $m_1, \dots, m_r$. Theo @thm:rsurf-local-normal-form, có các đĩa nhỏ rời nhau $U_i$ quanh $p_i$, trên đó $f$ là $w \mapsto w^{m_i}$ trong các bản đồ quanh $p_i$ và $t_0$. Với $t \neq t_0$ gần $t_0$, đĩa $U_i$ chứa đúng $m_i$ điểm nằm trên $t$, mỗi điểm có bội $1$. Đó là $\sum_i m_i = d$ điểm, nên không có điểm nào khác. Khi $t \to t_0$, $m_i$ điểm trong $U_i$ dần tới $p_i$. Vì $A$ liên tục, $\Phi(t) \to \sum_i m_i A(p_i) = \Phi(t_0)$.

*Tính chỉnh hình.* Nếu $t_0$ không phải là điểm rẽ nhánh thì mọi $m_i$ bằng $1$, và gần $t_0$ các điểm nằm trên $t$ là $g_1(t), \dots, g_d(t)$ với các nghịch đảo chỉnh hình $g_i$ của $f$. Vậy $\Phi = \sum_i A \circ g_i$ chỉnh hình gần $t_0$. Chỉ có hữu hạn điểm rẽ nhánh. Gần một điểm rẽ nhánh $t_0$, ánh xạ liên tục $\Phi$ nhận giá trị trong một quả cầu nhỏ của $\operatorname{Jac} X$, là một bản đồ. Trong bản đồ này, $\Phi$ là một vectơ gồm $g$ hàm liên tục, chỉnh hình khi $t \neq t_0$. Theo @thm:laur-riemann-removable, chúng cũng chỉnh hình tại $t_0$.

*Phép nâng.* Không gian $\mathbb{P}^1$ đơn liên, và $\mathbb{C}^g \to \operatorname{Jac} X$ là một ánh xạ phủ. Theo @cor:covr-simply-connected-lift, ánh xạ $\Phi$ nâng được thành một ánh xạ liên tục $\tilde\Phi \colon \mathbb{P}^1 \to \mathbb{C}^g$, và ánh xạ này chỉnh hình vì ánh xạ phủ song chỉnh hình địa phương. Theo @thm:rsurf-compact-constant, $g$ thành phần của nó là hằng.
:::

Vậy $A(\operatorname{div} f) = A(f^*[0]) - A(f^*[\infty]) = 0$. Theo ngôn ngữ tích phân: nếu $\gamma_1, \dots, \gamma_d$ là các đường đi từ các cực điểm của $f$ tới các không điểm thì $\sum_k \int_{\gamma_k} \omega$ là một chu kỳ của $\omega$, với mỗi $\omega \in \Omega(X)$.

## Các hàm gần như chỉnh hình

Với chiều kia, trước hết ta dựng một hàm trơn có các không điểm và cực điểm đúng như cần, rồi hiệu chỉnh nó. Đây là cách làm của Forster [@forster1981].

::: lemma lem:ajac-weak-solution (Một hàm trơn ứng với một đường đi) {lean="none: chứng minh dựng một hàm trơn có các bước nhảy lôgarit cho trước dọc một đường từ các hàm cắt trong các bản đồ, và Mathlib không có cách dựng như vậy"}
Cho $\gamma$ là một đường đi trên $X$ từ $q$ tới $p$. Có một hàm trơn $\psi \colon X \setminus \{p, q\} \to \mathbb{C} \setminus \{0\}$ với các tính chất sau.

1. Nếu $p \neq q$ và $z$ là một bản đồ tại $p$ hoặc tại $q$ nhận giá trị $0$ ở đó thì $\psi = z u$ gần $p$ và $\psi = z^{-1} u$ gần $q$, trong đó $u$ trơn và khác $0$. Nếu $p = q$ thì $\psi$ mở rộng được thành một hàm trơn không có không điểm trên $X$.
2. Dạng $\bar\partial \psi / \psi$ mở rộng được thành một dạng trơn kiểu $(0, 1)$ trên $X$, và với mỗi $\omega \in \Omega(X)$,
$$ \int_X \frac{\bar\partial \psi}{\psi} \wedge \omega = 2 \pi i \int_\gamma \omega . $$ {#eq:ajac-weak-integral}
:::

::: proof
*Một đường đi trong một đĩa.* Giả sử $\gamma$ nằm trong một đĩa bản đồ $U$ mà bản đồ ánh xạ lên $|z| < 1$. Cũng viết $p$ và $q$ cho các giá trị của $z$, và chọn $r < 1$ với $|p|, |q| < r$. Với $|z| > r$, hàm $\ell(z) = \operatorname{Log}(1 - p/z) - \operatorname{Log}(1 - q/z)$ chỉnh hình, và $e^{\ell(z)} = (z - p)/(z - q)$. Cho $\chi$ là một hàm trơn trên $U$ với $\chi = 1$ khi $|z| \leq r'$ và $\chi = 0$ khi $|z| \geq r''$, trong đó $r < r' < r'' < 1$. Đặt
$$ \psi = \frac{z - p}{z - q} \ \text{ khi } |z| \leq r' , \qquad \psi = e^{\chi \ell} \ \text{ khi } r < |z| < 1 , \qquad \psi = 1 \ \text{ ngoài } U . $$ {#eq:ajac-weak-psi}
Các phần trùng nhau ở nơi chúng chồng lên nhau. Tính chất 1 rõ ràng từ phần thứ nhất, nơi $\psi$ phân hình. Vậy ở đó $\bar\partial \psi = 0$, và $\bar\partial\psi/\psi$ trơn sau khi mở rộng bằng $0$ tại $p$ và $q$.

Cho $\omega = dF$ trên $U$, với $F$ chỉnh hình. Dạng $\partial\psi/\psi \wedge \omega$ bằng $0$, vì cả hai thừa số có kiểu $(1, 0)$. Vậy $\frac{\bar\partial \psi}{\psi} \wedge \omega = \frac{d\psi}{\psi} \wedge dF = - d\big( F \, \frac{d\psi}{\psi} \big)$ trên $U \setminus \{p, q\}$, vì $d\psi/\psi$ đóng. Lấy tích phân trên $U$ bỏ đi hai đĩa nhỏ quanh $p$ và $q$. Dạng này bằng $0$ gần biên của $U$, và các đường tròn quanh $p$ và $q$, với tư cách là các phần của biên, có định hướng cùng chiều kim đồng hồ. Nếu $p \neq q$, kết quả là giới hạn của các tích phân của $F \, d\psi/\psi$ trên hai đường tròn nhỏ định hướng ngược chiều kim đồng hồ. Vì ở đó $d\psi/\psi = \frac{dz}{z - p} - \frac{dz}{z - q}$, giới hạn là $2 \pi i (F(p) - F(q)) = 2 \pi i \int_\gamma \omega$. Nếu $p = q$ thì $\psi = 1$, và cả hai vế bằng $0$.

*Một đường đi tổng quát.* Chia $\gamma$ thành các đường đi $\gamma_1, \dots, \gamma_m$, mỗi đường nằm trong một đĩa bản đồ, và cho $\psi$ là tích của các hàm $\psi_1, \dots, \psi_m$ của chúng. Mỗi điểm nối giữa hai phần liên tiếp cho một thừa số $z u$ và một thừa số $z^{-1} u'$ với $u, u'$ trơn và khác $0$. Tại đó $\psi$ mở rộng được thành một hàm trơn khác $0$. Nếu $\gamma$ kín thì điều tương tự đúng tại $p = q$. Các dạng $\bar\partial\psi_k/\psi_k$ và các tích phân cộng lại, nên tính chất 2 đúng.
:::

## Định lý

::: theorem thm:ajac-abel (Định lý Abel) {lean="none: chứng minh cần ánh xạ Abel-Jacobi và phân tích Hodge, mà Mathlib không có"}
Cho $D$ là một ước bậc $0$ trên một mặt Riemann compact $X$. Có một hàm phân hình $f$ trên $X$ với $\operatorname{div} f = D$ khi và chỉ khi $A(D) = 0$ trong $\operatorname{Jac} X$.
:::

Đây là **định lý Abel cho mặt Riemann compact**.

::: proof
*Điều kiện cần.* Nếu $f$ là hằng thì $D = 0$ và $A(D) = 0$. Nếu không, dùng @prop:ajac-trace với $t = 0$ và $t = \infty$.

*Điều kiện đủ.* Cho $A(D) = 0$.

*Bước 1. Các đường đi không có tích phân.* Viết $D = \sum_{k=1}^n (p_k - q_k)$ và chọn các đường đi $\gamma_k$ từ $q_k$ tới $p_k$. Theo @eq:ajac-chain, $\sum_k \Pi(\gamma_k) \in \Lambda$. Vậy có một lớp $c \in H_1(X, \mathbb{Z})$ với $\sum_k \Pi(\gamma_k) = \Pi(c)$. Vì $X$ liên thông, $- c$ là lớp của một đường đi kín $\gamma_0$. Khi đó
$$ \sum_{k=0}^n \int_{\gamma_k} \omega = 0 \qquad \text{với mọi } \omega \in \Omega(X) , $$ {#eq:ajac-zero-integrals}
trước hết với cơ sở $\omega_1, \dots, \omega_g$, rồi với mọi $\omega$ nhờ tính tuyến tính.

*Bước 2. Một nghiệm trơn.* Cho $\psi$ là tích của các hàm của @lem:ajac-weak-solution ứng với $\gamma_0, \dots, \gamma_n$. Gần một điểm $p$ với một bản đồ $z$, $z(p) = 0$, hàm này có dạng $z^{D(p)} u$ với $u$ trơn và khác $0$. Dạng $\eta = \bar\partial\psi/\psi$ trơn trên $X$, và theo @eq:ajac-weak-integral và @eq:ajac-zero-integrals, $\int_X \eta \wedge \omega = 0$ với mọi $\omega \in \Omega(X)$.

*Bước 3. Phép hiệu chỉnh.* Theo @cor:hodg-dbar, có một hàm trơn $G$ trên $X$ với $\bar\partial G = \eta$. Đặt $f = e^{-G} \psi$. Bên ngoài giá của $D$, hàm này trơn và khác $0$, và $\bar\partial f = e^{-G} (\bar\partial\psi - \psi \, \bar\partial G) = 0$. Vậy $f$ chỉnh hình ở đó. Gần một điểm $p$ của giá, $z^{-D(p)} f = e^{-G} u$ bị chặn và chỉnh hình khi $z \neq 0$, nên nó chỉnh hình tại $p$ theo @thm:laur-riemann-removable. Nó khác $0$ tại $p$. Vậy $f$ có cấp $D(p)$ tại $p$, và $\operatorname{div} f = D$.
:::

Lưới xuất hiện ở Bước 1: đường đi $\gamma_0$ thay đổi $\psi$ mà không thay đổi ước. Một chứng minh cũ hơn cho điều kiện đủ lấy một vi phân loại ba có các thặng dư $D(p)$ (@thm:hodg-singularities) và hiệu chỉnh các chu kỳ của nó, để nó trở thành $df/f$ (@eq:sdf-residue-log). @exr:ajac-reciprocity trình bày chứng minh này.

::: example ex:ajac-abel-torus (Hai trường hợp)
1. Trên $\mathbb{P}^1$, đa tạp Jacobi là một điểm, và mỗi ước bậc $0$ là ước chính. Trên $\mathbb{C}/\Lambda$, định lý chính là @prop:divl-torus-classes.
2. Trên $y^2 = x^5 - 1$ với $w_k = (\zeta^k, 0)$, hàm $y$ có ước $w_0 + \dots + w_4 - 5\infty$ cho $A(w_0) + \dots + A(w_4) = 0$. Không có tổng nào trên một tập con thực sự khác rỗng $S$ của năm điểm bằng $0$. Thật vậy, nếu $\sum_{k \in S} A(w_k) = 0$ và $m = |S|$ thì có một hàm $f$ với ước $\sum_{k \in S} w_k - m \infty$. Khi $m \leq 2$, hàm này thuộc $L(2\infty)$. Vi phân $dx/y$ có ước $2\infty$, nên $l(2\infty) = l(K) = 2$, và $1, x$ là một cơ sở. Vậy $f$ là một bội của $x - c$ với một $c$ nào đó. Các không điểm của nó là một điểm phân nhánh tính hai lần hoặc hai điểm không phải điểm phân nhánh, nên chúng không phải là $S$. Khi $m = 3, 4$, dùng phần bù của $S$, vì tổng trên cả năm điểm bằng $0$.
:::

## Phép nhúng

::: theorem thm:ajac-embedding (Phép nhúng Abel-Jacobi) {lean="none: chứng minh dùng định lý Abel trên các mặt compact, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g \geq 1$. Ánh xạ Abel-Jacobi $A \colon X \to \operatorname{Jac} X$ là một phép dìm chỉnh hình đơn ánh, và nó là một phép đồng phôi lên ảnh của nó.
:::

::: proof
Giả sử $A(p) = A(q)$ với $p \neq q$. Khi đó $A(p - q) = 0$, và theo @thm:ajac-abel có một hàm $f$ với $\operatorname{div} f = p - q$. Hàm này có một cực điểm, cấp $1$, nên $X$ song chỉnh hình với $\mathbb{P}^1$ theo @cor:brc-simple-pole. Điều này mâu thuẫn với $g \geq 1$. Vậy $A$ là đơn ánh. Nó là một phép dìm theo @eq:ajac-derivative. Một ánh xạ liên tục đơn ánh từ một không gian compact vào một không gian Hausdorff là một phép đồng phôi lên ảnh của nó (@thm:tcpt-homeomorphism).
:::

::: check chk:ajac-abel
1. Cho $X = \mathbb{C}/\Lambda$ và $f = \wp$. Kiểm chứng @prop:ajac-trace cho $f$ bằng một lập luận trực tiếp.
2. Trong Bước 2 của chứng minh @thm:ajac-abel, tính chất nào của $\psi$ không còn đúng nếu ta bỏ đường đi $\gamma_0$?
3. Cho $D = 2p - 2q$ trên một mặt giống $g \geq 1$ với $p \neq q$ và $A(D) = 0$. Bạn có thể nói gì về bậc của hàm $f$ trong định lý, và về $X$ nếu $g \geq 2$?
:::

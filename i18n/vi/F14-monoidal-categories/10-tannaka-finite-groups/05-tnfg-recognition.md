---
title: "Những phạm trù nào xuất hiện"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/05-tnfg-recognition.md
source_hash: "030db260"
translator: agent
reviewed_by: ""
---

Cho $\Gamma$ là một nhóm hữu hạn, và cho $\mathcal{C}$ là phạm trù các không gian $\Gamma$-phân bậc $V = \bigoplus_{a \in \Gamma} V_a$ hữu hạn chiều. Cho $\omega$ là hàm tử quên phân bậc. Có phải $\mathcal{C}$ là phạm trù các biểu diễn của một nhóm nào đó không?

Một tự đồng cấu tự nhiên của $\omega$ nhân mỗi $V_a$ với một số $\theta(a)$, như trong @sec:tnfg-opening. Vậy $\operatorname{End}(\omega) = K^\Gamma$. Phần $V_a \otimes W_b$ có bậc $ab$, nên $\theta$ tác động lên đó bởi $\theta(ab)$. Đây là phép đối nhân của đại số Hopf $K^\Gamma$ (@ex:hpfm-bialgebras), và $\mathcal{C}$ là phạm trù các môđun của đại số Hopf ấy. Nếu $\Gamma$ không giao hoán thì $V \otimes W$ và $W \otimes V$ không nhất thiết đẳng cấu, và $\mathcal{C}$ không tương đương monoidal với $\operatorname{Rep}_K(G)$ của bất kỳ nhóm $G$ nào.

Nói chung, các tính chất của phạm trù và của $\omega$ trở thành các tính chất của đại số $\operatorname{End}(\omega)$ (@fig:tnfg-recognition).

::: figure fig:tnfg-recognition {fig=f14-tnfg-recognition width=0.95}
Từ phạm trù tới đại số Hopf và ngược lại. Mỗi hàng có một cấu trúc trên $\mathcal{C}$ và $\omega$, cùng với cấu trúc tương ứng trên $H = \operatorname{End}(\omega)$.
:::

::: theorem thm:tnfg-recognition (Dựng lại một đại số Hopf)
Cho $K$ là một trường, và cho $\mathcal{C}$ là một phạm trù abel, đồng thời là một phạm trù monoidal tuyến tính trên $K$, có một vật sinh xạ ảnh. Giả sử mỗi vật có một vật đối ngẫu trái, và mọi không gian $\operatorname{Hom}(X, Y)$ là hữu hạn chiều. Cho $(\omega, \varphi, \varphi_0) \colon \mathcal{C} \to \mathsf{Vect}_K$ là một hàm tử monoidal mạnh, $K$-tuyến tính, khớp và trung thành. Khi đó $H = \operatorname{End}(\omega)$ là một đại số Hopf hữu hạn chiều với
$$ \theta_{X \otimes Y} \circ \varphi_{X, Y} = \varphi_{X, Y} \circ \sum (\theta_1)_X \otimes (\theta_2)_Y , \qquad \theta_I \circ \varphi_0 = \varepsilon(\theta) \, \varphi_0 , $$ {#eq:tnfg-coproduct}
trong đó $\Delta(\theta) = \sum \theta_1 \otimes \theta_2$. Hàm tử $X \mapsto \omega(X)$, với $\theta$ tác động bởi $\theta_X$ và với cấu trúc $(\varphi, \varphi_0)$, là một tương đương monoidal $\mathcal{C} \to \mathsf{mod}_H$.
:::

Ngược lại, với một đại số Hopf hữu hạn chiều $H$, phạm trù $\mathsf{mod}_H$ cùng với hàm tử quên thỏa mãn mọi điều kiện (@thm:rphf-bialgebra, @prop:rphf-dual), và $\operatorname{End}(\omega) = H$ theo @cor:tnfg-end-algebra.

Để chứng minh, trước hết ta tìm một vật biểu diễn hàm tử $\omega$.

::: lemma lem:tnfg-representable (Hàm tử khớp trái trên các môđun)
Cho $A$ là một đại số hữu hạn chiều trên $K$, và cho $F$ là một hàm tử $K$-tuyến tính khớp trái từ $\mathsf{mod}_A$ đến các không gian hữu hạn chiều. Khi đó có một môđun $Q$ trong $\mathsf{mod}_A$ và một đẳng cấu $F(M) \cong \operatorname{Hom}_A(Q, M)$, tự nhiên theo $M$.
:::

::: proof
Không gian đối ngẫu $A^*$ là một $A$-môđun trái bởi $(af)(x) = f(xa)$. Với $\xi \in M^*$, ánh xạ $c_\xi \colon M \to A^*$ với $c_\xi(m)(x) = \xi(xm)$ là một ánh xạ giữa các môđun, như trong @eq:tnfg-coefficient, và $c_{\operatorname{ev}_1} = 1$ đối với dạng $\operatorname{ev}_1(f) = f(1)$ trên $A^*$. Các ánh xạ $\rho_a \colon A^* \to A^*$ với $\rho_a(f)(x) = f(ax)$ là các ánh xạ giữa các môđun, và $\rho_b \rho_a = \rho_{ab}$. Vậy $Q = F(A^*)^*$ là một $A$-môđun trái bởi $(aq)(y) = q(F(\rho_a) y)$. Với $y \in F(M)$ và $q \in Q$, gọi $\Phi_M(y)(q) \in M$ là vectơ thỏa mãn $\xi(\Phi_M(y)(q)) = q(F(c_\xi) y)$ với mọi $\xi \in M^*$. Vectơ này tồn tại, vì vế phải tuyến tính theo $\xi$.

*$\Phi_M(y)$ là một ánh xạ giữa các môđun.* Đối với dạng $\xi a \colon m \mapsto \xi(am)$, ta có $c_{\xi a} = \rho_a \circ c_\xi$. Vậy $\xi(a \, \Phi_M(y)(q)) = q(F(\rho_a) F(c_\xi) y) = \xi(\Phi_M(y)(aq))$.

*$\Phi$ là tự nhiên*, vì $c_\zeta \circ f = c_{\zeta \circ f}$ với mỗi ánh xạ $f$ giữa các môđun.

*$\Phi_M$ là song ánh với $M = A^*$.* Một ánh xạ giữa các môđun $f \colon Q \to A^*$ là $c_\xi$ với $\xi = \operatorname{ev}_1 \circ f$, nên $f \mapsto \operatorname{ev}_1 \circ f$ là một đẳng cấu $\operatorname{Hom}_A(Q, A^*) \cong Q^*$. Đẳng cấu này đưa $\Phi(y)$ đến $q \mapsto q(y)$. Vậy $\Phi$ trở thành đẳng cấu của $F(A^*)$ với không gian đối ngẫu kép của nó. Theo tính cộng tính, $\Phi_M$ cũng là song ánh với $M = (A^*)^n$.

*Mọi $M$.* Các ánh xạ $c_\xi$ ứng với một cơ sở của $M^*$ nhúng $M$ vào một $(A^*)^m$ nào đó. Ta làm như vậy với đối hạt nhân và được một dãy khớp $0 \to M \to (A^*)^m \to (A^*)^n$. Vì $F$ và $\operatorname{Hom}_A(Q, -)$ là khớp trái nên $F(M)$ và $\operatorname{Hom}_A(Q, M)$ là các hạt nhân của hai ánh xạ mà $\Phi$ đồng nhất với nhau.
:::

*Chứng minh của @thm:tnfg-recognition.* Theo @prop:rgpv-functor-dual và @thm:rgpv-dualizable-modules, mỗi $\omega(X)$ là hữu hạn chiều.

*Bước 1: $\omega$ được biểu diễn.* Theo @lem:rgpv-generator, có một tương đương $E \colon \mathsf{mod}_A \to \mathcal{C}$ với một đại số hữu hạn chiều $A$ nào đó. Theo @lem:tnfg-representable, $\omega \circ E \cong \operatorname{Hom}_A(Q, -)$ với một $Q$ nào đó. Đặt $P = E(Q)$. Khi đó $\omega \cong \operatorname{Hom}(P, -)$. Vì $\omega$ là khớp và trung thành nên $P$ là một vật sinh xạ ảnh.

*Bước 2: đại số $H$.* Ta áp dụng @lem:rgpv-generator cho $P$: hàm tử $\operatorname{Hom}(P, -)$ là một tương đương từ $\mathcal{C}$ đến phạm trù các môđun trái hữu hạn chiều trên $\operatorname{End}(P)^{\mathrm{op}}$. Theo @thm:yon-lemma, mỗi tự đồng cấu tự nhiên của $\operatorname{Hom}(P, -)$ là $f \mapsto f \circ b$ với đúng một $b \in \operatorname{End}(P)$. Áp dụng $b'$ trước rồi đến $b$ thì được $f \circ b' \circ b$, nên đây là đại số $\operatorname{End}(P)^{\mathrm{op}}$. Do đó $H \cong \operatorname{End}(P)^{\mathrm{op}}$, và $X \mapsto \omega(X)$ là một tương đương $\hat{\omega} \colon \mathcal{C} \to \mathsf{mod}_H$.

*Bước 3: phép đối nhân.* Theo tương đương $\hat{\omega}$ và @lem:tnfg-two-variables, các tự đồng cấu của $\omega(X_1) \otimes \dots \otimes \omega(X_n)$ tự nhiên theo mọi $X_i$ là các phần tử của $H^{\otimes n}$. Các ánh xạ $\varphi_{X, Y}^{-1} \circ \theta_{X \otimes Y} \circ \varphi_{X, Y}$ tự nhiên theo $X$ và $Y$. Vậy chúng là tác động của một phần tử $\Delta(\theta)$ của $H \otimes H$. Đẳng thức thứ hai của @eq:tnfg-coproduct định nghĩa $\varepsilon(\theta)$. Hợp thành ứng với hợp thành, nên $\Delta$ và $\varepsilon$ là các đồng cấu đại số.

Đặt $\varphi_3 = \varphi_{X \otimes Y, Z} \circ (\varphi_{X, Y} \otimes 1)$. Khi đó $(\Delta \otimes 1) \Delta(\theta)$ tác động lên $\omega(X) \otimes \omega(Y) \otimes \omega(Z)$ như $\varphi_3^{-1} \circ \theta_{(X \otimes Y) \otimes Z} \circ \varphi_3$, và $(1 \otimes \Delta) \Delta(\theta)$ tác động theo cùng cách với kiểu đặt dấu ngoặc kia. Hai tác động này bằng nhau theo @eq:mnct-lax-assoc và theo tính tự nhiên của $\theta$ đối với phép kết hợp, nên $\Delta$ có tính đối kết hợp.

Với đối đơn vị, đặt $w = \varphi_0(1)$, và áp dụng @eq:tnfg-coproduct với $X = I$ cho $w \otimes y$. Theo @eq:mnct-lax-unit, ánh xạ $\varphi_{I, Y}(w \otimes -)$ là nghịch đảo của $\omega(\lambda_Y)$. Vậy ta được $\varphi_{I, Y}(w \otimes \theta_Y y) = \varphi_{I, Y}(w \otimes \sum \varepsilon(\theta_1) \theta_2 y)$, do đó $\theta = \sum \varepsilon(\theta_1) \theta_2$. Luật còn lại suy ra khi lấy $Y = I$. Vậy $H$ là một song đại số. Theo @eq:tnfg-coproduct, các ánh xạ $\varphi$ và $\varphi_0$ là các ánh xạ giữa các $H$-môđun đối với tác động @eq:rphf-tensor-action. Vậy $\hat{\omega}$ là một hàm tử monoidal mạnh và là một tương đương, và tựa nghịch đảo của nó là monoidal theo @thm:mnct-equivalence.

*Bước 4: ánh xạ đối cực.* Theo @prop:rgpv-functor-dual, không gian $\omega(X^*)$ là một vật đối ngẫu trái của $\omega(X)$. Các ánh xạ $\operatorname{ev} \colon \omega(X^*) \otimes \omega(X) \to K$ và $\operatorname{coev}$ của nó là hợp thành của $\varphi$, $\varphi_0$ và ảnh của các cấu xạ của $\mathcal{C}$, nên chúng là các ánh xạ giữa các $H$-môđun. Với $\theta \in H$, định nghĩa $S(\theta)_X$ bởi
$$ \operatorname{ev}(\theta_{X^*} f \otimes v) = \operatorname{ev}(f \otimes S(\theta)_X v) . $$ {#eq:tnfg-antipode}
Họ này là tự nhiên: với $j \colon X \to Y$, đối tác $j^*$ thỏa mãn $\operatorname{ev}(\omega(j^*) f \otimes v) = \operatorname{ev}(f \otimes \omega(j) v)$ theo @eq:rgpv-slide, và $\theta$ giao hoán với $\omega(j^*)$. Vậy cả $\operatorname{ev}(f \otimes S(\theta)_Y \omega(j) v)$ và $\operatorname{ev}(f \otimes \omega(j) S(\theta)_X v)$ đều là $\operatorname{ev}(\omega(j^*) \theta_{Y^*} f \otimes v)$. Do đó $S(\theta) \in H$.

Vì $\operatorname{ev}$ là một ánh xạ giữa các $H$-môđun, ta có $\varepsilon(\theta) \operatorname{ev}(f \otimes v) = \sum \operatorname{ev}(\theta_1 f \otimes \theta_2 v) = \sum \operatorname{ev}(f \otimes S(\theta_1) \theta_2 v)$. Vậy $\sum S(\theta_1) \theta_2 = \varepsilon(\theta) 1$. Bây giờ viết $\operatorname{coev}(1) = \sum_i e_i \otimes e^i$. Khi đó $\sum_i e_i \operatorname{ev}(e^i \otimes v) = v$ với mọi $v$. Vì $\operatorname{coev}$ là một ánh xạ giữa các $H$-môđun, ta có $\sum \sum_i \theta_1 e_i \otimes \theta_2 e^i = \varepsilon(\theta) \sum_i e_i \otimes e^i$. Ta tính giá trị của các nhân tử thứ hai tại $v$. Theo @eq:tnfg-antipode, vế trái trở thành $\sum \sum_i \theta_1 e_i \operatorname{ev}(e^i \otimes S(\theta_2) v) = \sum \theta_1 S(\theta_2) v$, và vế phải là $\varepsilon(\theta) v$. Vậy $S$ thỏa mãn @eq:hpfm-antipode, và $H$ là một đại số Hopf.

## Phạm trù đối xứng và nhóm

Giả sử $\mathcal{C}$ còn có một phép đối xứng $\sigma$, và $\omega$ tương thích với nó, trong đó $\tau(v \otimes w) = w \otimes v$ là phép đổi chỗ của các không gian:
$$ \omega(\sigma_{X, Y}) \circ \varphi_{X, Y} = \varphi_{Y, X} \circ \tau . $$ {#eq:tnfg-symmetric}
Đây là điều kiện của một hàm tử monoidal bện (@def:brcr-braided-functor). Vì $\theta$ tự nhiên đối với $\sigma_{X, Y}$ nên phép đổi chỗ giao hoán với tác động của $\Delta(\theta)$. Vậy $\Delta(\theta) = \tau \Delta(\theta)$, và $H$ là đối giao hoán. Một đại số Hopf đối giao hoán có phải là một đại số nhóm không?

::: lemma lem:tnfg-primitive (Không có phần tử nguyên thủy)
Một song đại số hữu hạn chiều $H$ trên một trường có đặc số 0 không có [[primitive-element-of-a-coalgebra|phần tử nguyên thủy]] nào ngoài $0$.
:::

::: proof
Cho $x \neq 0$ là nguyên thủy. Luật đối đơn vị cho $x = \varepsilon(x) 1 + x$, nên $\varepsilon(x) = 0$. Có một $n \geq 1$ nhỏ nhất sao cho $x^n = \sum_{i < n} a_i x^i$ với các $a_i \in K$ nào đó. Nếu $n = 1$ thì $x = a_0 1$, và $\varepsilon$ cho $a_0 = 0$ và $x = 0$. Do đó $n \geq 2$, và các phần tử $x^i \otimes x^j$ với $i, j < n$ độc lập tuyến tính. Vì $x \otimes 1$ và $1 \otimes x$ giao hoán,
$$ \Delta(x^n) = x^n \otimes 1 + 1 \otimes x^n + \sum_{k = 1}^{n - 1} \binom{n}{k} x^k \otimes x^{n - k} . $$
Ta thay $x^n$ bằng $\sum a_i x^i$ trong hai hạng tử đầu. Khi đó hệ số của $x \otimes x^{n - 1}$ là $n$. Nhưng $\Delta(x^n) = \sum_{i < n} a_i \Delta(x^i)$ chỉ có các hạng tử $x^k \otimes x^l$ với $k + l < n$, nên hệ số ấy bằng $0$. Trong đặc số 0, điều này không thể xảy ra.
:::

::: theorem thm:tnfg-cocommutative (Đại số Hopf đối giao hoán)
Cho $K$ là một trường đóng đại số có đặc số 0, và cho $H$ là một đại số Hopf đối giao hoán hữu hạn chiều. Khi đó các phần tử kiểu nhóm của $H$ lập thành một nhóm hữu hạn $G$, và $H = K[G]$.
:::

::: proof
Đối ngẫu $A = H^*$ là một đại số Hopf giao hoán (@thm:hpfm-dual) với đơn vị $\varepsilon$ và phép nhân $bb'(x) = \sum b(x_1) b'(x_2)$. Một phần tử $g \in H$ là một dạng tuyến tính trên $A$. Dạng này là một đồng cấu đại số khi và chỉ khi $\Delta(g) = g \otimes g$ và $\varepsilon(g) = 1$. Vậy tập $G$ các phần tử kiểu nhóm là tập các đồng cấu $A \to K$. Phần tử $1 \in H$ là đối đơn vị $\varepsilon_A(b) = b(1)$. Gọi $I$ là hạt nhân của nó.

*Bước 1: $I = I^2$.* Cho $D$ là một dạng tuyến tính trên $A$ với $D(1) = 0$ và $D(I^2) = 0$. Khi đó $D(b b') = D(b) \varepsilon_A(b') + \varepsilon_A(b) D(b')$, vì đẳng thức này đúng với $b, b' \in I$ và đúng khi $b$ hoặc $b'$ là 1. Xem như một phần tử của $H$, $D$ thỏa mãn $\Delta(D) = D \otimes 1 + 1 \otimes D$. Vậy $D = 0$ theo @lem:tnfg-primitive, và $I = I^2$.

*Bước 2: một nhân tử tại phần tử trung hòa.* Cho $x_1, \dots, x_n$ là một cơ sở của $I$. Vì $I = I \cdot I$, ta có $x_i = \sum_j a_{ij} x_j$ với $a_{ij} \in I$. Nhân ma trận $1 - (a_{ij})$ với ma trận phụ hợp của nó: định thức $u$ của ma trận $1 - (a_{ij})$ thỏa mãn $u x_j = 0$ với mọi $j$, và $\varepsilon_A(u) = 1$. Vì $b - \varepsilon_A(b) 1 \in I$, ta được $b u = \varepsilon_A(b) u$ với mọi $b \in A$.

*Bước 3: phép tịnh tiến.* Các phần tử kiểu nhóm lập thành một nhóm, với $g^{-1} = S(g)$ (@sec:hpfm-antipode). Với $g \in G$, ánh xạ $T_g(b) = \sum b_1 g(b_2)$ là một đồng cấu đại số $A \to A$ với $\varepsilon_A \circ T_g = g$, và nghịch đảo của nó là $T_{g^{-1}}$. Đặt $u_g = T_g^{-1}(u)$. Khi đó
$$ b u_g = T_g^{-1} \bigl( T_g(b) u \bigr) = g(b) u_g , \qquad g(u_g) = \varepsilon_A(u) = 1 . $$ {#eq:tnfg-points-idempotents}
Vậy $u_g^2 = u_g$. Với $g \neq h$, chọn $b$ sao cho $g(b) \neq h(b)$. Khi đó $g(b) u_g u_h = b u_g u_h = h(b) u_g u_h$, nên $u_g u_h = 0$, và $h(u_g) = h(u_g) h(u_h) = 0$. Nói riêng, các $u_g$ độc lập tuyến tính, và $G$ là hữu hạn.

*Bước 4: không còn lại gì.* Đặt $e = 1 - \sum_g u_g$. Đây là một lũy đẳng, và $h(e) = 1 - 1 = 0$ với mỗi $h \in G$. Giả sử $e \neq 0$. Khi đó $eA$ là một đại số giao hoán khác không với đơn vị $e$. Thương của nó theo một iđêan tối đại là một trường mở rộng hữu hạn của $K$, nên bằng $K$. Hợp thành $b \mapsto eb$, $A \to eA \to K$, là một đồng cấu $h$ với $h(e) = 1$, mâu thuẫn. Vậy $\sum_g u_g = 1$, và $b = \sum_g g(b) u_g$ với mỗi $b \in A$. Do đó $\dim H = \dim A = \lvert G \rvert$. Các phần tử của $G$ độc lập tuyến tính trong $H$ (@prop:hpfm-grouplike), nên chúng là một cơ sở, và $H = K[G]$.
:::

::: corollary cor:tnfg-finite-groups (Phạm trù biểu diễn của các nhóm hữu hạn)
Cho $K$ là một trường đóng đại số có đặc số 0, và cho $\mathcal{C}$ và $\omega$ như trong @thm:tnfg-recognition. Nếu $\mathcal{C}$ là đối xứng và $\omega$ thỏa mãn @eq:tnfg-symmetric thì $G = \operatorname{Aut}^{\otimes}(\omega)$ là một nhóm hữu hạn, và $X \mapsto \omega(X)$ là một tương đương bện $\mathcal{C} \to \operatorname{Rep}_K(G)$ đối với phép đổi chỗ trên $\operatorname{Rep}_K(G)$.
:::

::: proof
Theo hai định lý trên, $H = \operatorname{End}(\omega)$ là $K[G]$ với $G$ là nhóm các phần tử kiểu nhóm của nó. Theo @eq:tnfg-coproduct, các phần tử này là các phép biến đổi tự nhiên monoidal $\omega \Rightarrow \omega$. Chúng khả nghịch, vì $G$ là một nhóm. Hàm tử tương thích với phép đối xứng theo @eq:tnfg-symmetric.
:::

::: example ex:tnfg-not-group (Cả hai điều kiện về trường đều cần thiết)
1. *Đặc số $p$.* Cho $H = K[y]/(y^p)$ với $y$ nguyên thủy. Cấu trúc này được xác định tốt, vì $(y \otimes 1 + 1 \otimes y)^p = y^p \otimes 1 + 1 \otimes y^p = 0$. Đại số Hopf này chỉ có một phần tử kiểu nhóm (@exr:tnfg-alpha-p), nên nó không phải là đại số nhóm.
2. *Một trường quá nhỏ.* Cho $H = \mathbb{Q}^{\mathbb{Z}/3}$. Đại số Hopf này là đối giao hoán, vì $\mathbb{Z}/3$ giao hoán. Các phần tử kiểu nhóm của nó là các đồng cấu $\mathbb{Z}/3 \to \mathbb{Q}^\times$, và chỉ có đồng cấu tầm thường. Trên $\mathbb{C}$ thì có ba đồng cấu, và $\mathbb{C}^{\mathbb{Z}/3} \cong \mathbb{C}[\mathbb{Z}/3]$ (@prop:hpfm-fourier).
:::

Cả hai đại số Hopf này vẫn ứng với một *lược đồ nhóm afin* (Chương 11).

::: check chk:tnfg-recognition
1. Cho $\mathcal{C}$ là phạm trù các không gian hữu hạn chiều. Đại số $\operatorname{End}(\omega)$ là gì với $\omega(V) = V \oplus V$? Hàm tử này có thể là monoidal mạnh không?
2. Trong chứng minh của @thm:tnfg-cocommutative, ta đã dùng giả thiết $K$ đóng đại số ở chỗ nào, và dùng đặc số 0 ở chỗ nào?
:::

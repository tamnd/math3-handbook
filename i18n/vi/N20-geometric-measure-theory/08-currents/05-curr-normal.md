---
title: "Dòng chuẩn tắc"
source: content/N20-geometric-measure-theory/08-currents/05-curr-normal.md
source_hash: "7f853ea1"
translator: agent
reviewed_by: ""
---

Một dòng có khối lượng hữu hạn có thể thô như một vectơ đặt tại một điểm. Nếu biên cũng có khối lượng hữu hạn thì phần lớn sự thô đó bị loại trừ.

::: definition def:curr-normal (Dòng chuẩn tắc)
Một dòng $T \in \mathcal{D}_m(U)$ là một **dòng chuẩn tắc** nếu $\mathbf{M}(T) + \mathbf{M}(\partial T) < \infty$. Nó là *chuẩn tắc địa phương* nếu $\mathbf{M}_V(T) + \mathbf{M}_V(\partial T) < \infty$ với mỗi tập mở $V$ có bao đóng compact trong $U$.
:::

Một số sách còn đòi hỏi giá compact. Một mặt compact có định hướng và có biên cho ta một dòng chuẩn tắc. Một khối lượng được trải ra cũng vậy.

::: example ex:curr-spread (Một luồng qua một hình vuông)
Với $\omega = \omega_1 \, dx + \omega_2 \, dy$ trên $\mathbb{R}^2$, đặt $T(\omega) = \int_{[0, 1]^2} \omega_1 \, dx \, dy$. Khi đó $\vec{T} = e_1$, độ đo $\lVert T \rVert$ là độ đo Lebesgue trên hình vuông, và $\mathbf{M}(T) = 1$. Biên là
$$ \partial T(f) = \int_{[0, 1]^2} \frac{\partial f}{\partial x} \, dx \, dy = \int_0^1 f(1, y) \, dy - \int_0^1 f(0, y) \, dy , $$
nên $\mathbf{M}(\partial T) = 2$. Dòng này là trung bình của các đoạn thẳng nằm ngang $[\![(0, y), (1, y)]\!]$. Không đường cong nào mang nó.
:::

## Số chiều cao nhất

::: theorem thm:curr-top-dimension (Dòng chuẩn tắc có số chiều cao nhất) {lean="none: Mathlib has no currents and no functions of bounded variation of several variables"}
Cho $T \in \mathcal{D}_n(U)$ là chuẩn tắc địa phương. Khi đó có đúng một $u \in L^1_{\mathrm{loc}}(U)$ thỏa mãn $T = [\![U]\!] \llcorner u$. Hàm này có biến phân bị chặn địa phương, $\lVert T \rVert$ là $|u|$ nhân với độ đo Lebesgue, và $\lVert \partial T \rVert = |Du|$. Dòng này là chuẩn tắc khi và chỉ khi $u \in BV(U)$.
:::

::: proof
*Một độ đo.* Không gian $\Lambda_n \mathbb{R}^n$ là một đường thẳng. Theo @prop:curr-finite-mass, có một độ đo Radon có dấu $\mu$ thỏa mãn $T(\varphi \, dx^1 \wedge \dots \wedge dx^n) = \int \varphi \, d\mu$, và $|\mu| = \lVert T \rVert$. Theo @eq:curr-field-form, $\partial T(\omega_X) = \int \operatorname{div} X \, d\mu$ và $\sup \lVert \omega_X \rVert = \sup |X|$. Mọi $(n-1)$-dạng đều là một $\omega_X$, nên với $V$ mở ta có
$$ \mathbf{M}_V(\partial T) = \sup \Big\{ \int \operatorname{div} X \, d\mu : X \in C_c^\infty(V; \mathbb{R}^n), \ |X| \le 1 \Big\} . $$ {#eq:curr-boundary-variation}

*Độ đo này là một hàm.* Cho $W$ là một tập mở có bao đóng compact trong $V$, và giả sử $V$ có bao đóng compact trong $U$. Với $\varepsilon$ nhỏ, đặt $u_\varepsilon(x) = \int \rho_\varepsilon(x - y) \, d\mu(y)$ trên $W$, với một hàm làm trơn chẵn $\rho_\varepsilon$. Hàm này trơn, và $\int_W |u_\varepsilon| \, dx \le |\mu|(V)$. Với $X \in C_c^\infty(W; \mathbb{R}^n)$ thỏa mãn $|X| \le 1$, trường $X * \rho_\varepsilon$ có giá trong $V$ và có độ dài không quá $1$, nên
$$ \int_W u_\varepsilon \operatorname{div} X \, dx = \int \operatorname{div} (X * \rho_\varepsilon) \, d\mu \le \mathbf{M}_V(\partial T) . $$
Vậy các $u_\varepsilon$ bị chặn trong $L^1(W)$, với biến phân $|Du_\varepsilon|(W)$ bị chặn. Theo @thm:fper-compactness, có một dãy $\varepsilon_j \to 0$ thỏa mãn $u_{\varepsilon_j} \to u$ trong $L^1_{\mathrm{loc}}(W)$. Với $\varphi \in C_c^\infty(W)$, ta có $\int u_\varepsilon \varphi \, dx = \int \varphi * \rho_\varepsilon \, d\mu \to \int \varphi \, d\mu$. Vậy $\mu$ có mật độ $u$ trên $W$. Các mật độ trên hai tập $W$ bằng nhau hầu khắp nơi trên phần chung, nên ta được một hàm $u \in L^1_{\mathrm{loc}}(U)$.

*Biên của dòng.* Bây giờ @eq:curr-boundary-variation có $\int_V u \operatorname{div} X \, dx$ trong cận trên đúng. Đây là định nghĩa của $|Du|(V)$. Hai độ đo Radon $\lVert \partial T \rVert$ và $|Du|$ bằng nhau trên các tập mở, nên chúng là một. Khẳng định cuối cùng là $\mathbf{M}(T) = \int_U |u| \, dx$ và $\mathbf{M}(\partial T) = |Du|(U)$.
:::

Vậy $\partial([\![U]\!] \llcorner u)$ là đạo hàm của $u$ trong ngôn ngữ của các dạng. Với $u = \mathbf{1}_E$, khối lượng của nó trong $V$ là chu vi của $E$ trong $V$. Nếu biên bằng $0$ thì hàm có đạo hàm bằng không.

::: corollary cor:curr-constancy (Định lý hằng số) {lean="none: Mathlib has no currents"}
Cho $U$ liên thông và cho $T \in \mathcal{D}_n(U)$ có $\partial T = 0$. Khi đó $T = c \, [\![U]\!]$ với một số thực $c$. Ta không giả sử khối lượng hữu hạn.
:::

Đây là **định lý hằng số**.

::: proof
Đặt $\Phi(\varphi) = T(\varphi \, dx^1 \wedge \dots \wedge dx^n)$ với $\varphi \in C_c^\infty(U)$. Với $X = \varphi e_i$, @eq:curr-field-form cho $\Phi(\partial_i \varphi) = \partial T(\omega_X) = 0$. Trước hết, ta chứng tỏ rằng $\Phi$ là hằng số trên một hình lập phương mở $Q \subset U$ có các cạnh song song với các trục.

Cho $\varphi \in C_c^\infty(Q)$ có tích phân $0$. Ta khẳng định rằng $\varphi = \sum_i \partial_i X_i$ với $X_i \in C_c^\infty(Q)$, và do đó $\Phi(\varphi) = 0$. Với $n = 1$, lấy $X_1(x) = \int_{-\infty}^x \varphi$. Với $n > 1$, đặt $\varphi_1(x_2, \dots, x_n) = \int \varphi \, dx_1$, và lấy $\eta$ là một hàm trơn của $x_1$ có tích phân $1$ và có giá trong cạnh của $Q$. Với $x_2, \dots, x_n$ cố định, hàm $\varphi - \eta \varphi_1$ có tích phân $0$ theo $x_1$, nên nó là $\partial_1 X_1$ như trước. Hàm $\varphi_1$ có tích phân $0$ theo $n - 1$ biến. Ta dùng quy nạp cho hàm đó rồi nhân với $\eta$.

Cố định $\psi \in C_c^\infty(Q)$ có tích phân $1$. Với mỗi $\varphi \in C_c^\infty(Q)$, hàm $\varphi - (\int \varphi) \psi$ có tích phân $0$, nên $\Phi(\varphi) = \Phi(\psi) \int \varphi \, dx$. Vậy $T = c_Q [\![Q]\!]$ trên các dạng có giá trong $Q$. Với hai hình lập phương cắt nhau, hai hằng số bằng nhau. Với mỗi số $c$, hợp của các hình lập phương có $c_Q = c$ là tập mở, và $U$ là hợp rời của các tập này. Vì $U$ liên thông nên chỉ có một $c$. Một phân hoạch đơn vị cho $T = c [\![U]\!]$ trên mọi dạng.
:::

Định lý nói rằng một tấm không có biên thì không thể có lỗ thủng và không thể thay đổi mật độ. Nếu $U$ không liên thông thì mỗi thành phần liên thông có hằng số riêng. Với đường tròn, xem @exr:curr-circle-constancy.

## Các tập nhỏ

::: theorem thm:curr-absolute (Dòng chuẩn tắc không nhận ra các tập nhỏ) {lean="none: Mathlib has no currents"}
Cho $T \in \mathcal{D}_m(U)$ là chuẩn tắc địa phương với $m \ge 1$, và cho $A \subset U$ có $\mathcal{H}^m(A) = 0$. Khi đó $\lVert T \rVert(A) = 0$. Với một tập Borel $A$, chỉ cần $p_I(A)$ là một tập có độ đo không trong $\mathbb{R}^m$ với mỗi phép chiếu tọa độ $p_I(x) = (x_{i_1}, \dots, x_{i_m})$.
:::

::: proof
*Các tập Borel.* Đặt $T_I = \langle dx^I, \vec{T} \rangle \, \lVert T \rVert$, một độ đo Radon có dấu với mỗi $I$. Cố định $I$ và $\varphi \in C_c^\infty(U)$. Theo @eq:curr-product-rule, dòng $T \llcorner \varphi$ là chuẩn tắc, và nó có giá compact. Vậy $S = p_{I\#}(T \llcorner \varphi)$ là một dòng chuẩn tắc có số chiều $m$ trên $\mathbb{R}^m$. Theo @thm:curr-top-dimension, có một $u \in L^1(\mathbb{R}^m)$ thỏa mãn
$$ \int_{\mathbb{R}^m} \psi u \, dy = S(\psi \, dy^1 \wedge \dots \wedge dy^m) = T(\varphi \cdot (\psi \circ p_I) \, dx^I) = \int_U (\psi \circ p_I) \, \varphi \, dT_I $$
với $\psi \in C_c^\infty(\mathbb{R}^m)$. Vậy ảnh qua $p_I$ của độ đo $\varphi \, T_I$ có mật độ. Lấy một tập Borel $N \supset p_I(A)$ có độ đo không. Khi đó $\int_{p_I^{-1}(N)} \varphi \, dT_I = 0$. Điều này đúng với mọi $\varphi$, nên độ đo $T_I$ bằng $0$ trên mọi tập con Borel của $p_I^{-1}(N)$, và $T_I(A') = 0$ với mỗi tập Borel $A' \subset A$. Điều này đúng với mỗi $I$. Vậy độ đo vectơ $\vec{T} \, \lVert T \rVert$ bằng $0$ trên $A$, và $\lVert T \rVert(A) = 0$ vì $\vec{T} \ne 0$ hầu khắp nơi.

*Mọi tập có $\mathcal{H}^m(A) = 0$.* Độ đo $\mathcal{H}^m$ là chính quy Borel, nên $A$ nằm trong một tập Borel $A' \subset U$ có $\mathcal{H}^m(A') = 0$. Các phép chiếu $p_I$ có hằng số Lipschitz $1$, nên $p_I(A')$ là một tập có độ đo không.
:::

Vậy $T(\omega) = \omega_1(0)$ trong mặt phẳng không phải là dòng chuẩn tắc.

::: check chk:curr-normal
1. Đặt $u = \mathbf{1}_{(0, 1)} + 2 \cdot \mathbf{1}_{(1, 3)}$ trên $\mathbb{R}$. Tính $\partial([\![\mathbb{R}]\!] \llcorner u)$ và khối lượng của nó.
2. Một dòng $T \in \mathcal{D}_2(\mathbb{R}^2)$ có $\partial T = 0$ và có giá compact. Dòng $T$ là gì?
3. Điều kiện $\mathcal{H}^m(A) = 0$ trong @thm:curr-absolute có tối ưu không? So sánh $[\![S]\!]$ và $A = S$ với một đường tròn.
:::

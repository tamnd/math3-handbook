---
title: Gradient và các đẳng cấu nhạc
source: content/G4-manifolds/07-tensors-lie-derivative/04-tlie-gradient.md
source_hash: "8ab36cab"
translator: agent
reviewed_by: ""
---

Trong N2, [[gradient|gradient]] của một hàm trên $\mathbb{R}^n$ là vectơ các đạo hàm riêng của nó, và vi phân là ánh xạ tuyến tính $\mathbf{v} \mapsto \nabla f \cdot \mathbf{v}$. Tích vô hướng biến đối vectơ $df_{\mathbf{p}}$ thành vectơ $\nabla f(\mathbf{p})$. Trên một đa tạp không có tích vô hướng, và $df$ không có vectơ nào đi kèm. Một mêtric Riemann cho ta một tích như vậy.

## Hạ và nâng chỉ số

Cho $V$ là một không gian vectơ với một tích trong $\langle \cdot, \cdot \rangle$. Mỗi vectơ $v$ cho đối vectơ $v^\flat = \langle v, \cdot \rangle$. Ánh xạ $v \mapsto v^\flat$ từ $V$ vào $V^*$ là tuyến tính và đơn ánh, vì $v^\flat(v) = \lvert v \rvert^2 > 0$ với $v \ne 0$. Hai không gian có cùng số chiều, nên nó là một đẳng cấu. Ta viết $\omega \mapsto \omega^\sharp$ cho ánh xạ ngược của nó: $\omega^\sharp$ là vectơ thỏa $\langle \omega^\sharp, w \rangle = \omega(w)$ với mọi $w$. Trong một cơ sở, với ma trận $G = (g_{ij})$ của tích trong và ma trận nghịch đảo $G^{-1} = (g^{ij})$,
$$ (v^\flat)_i = \sum_j g_{ij} \, v^j , \qquad (\omega^\sharp)^i = \sum_j g^{ij} \, \omega_j . $$ {#eq:tlie-musical}
Các thành phần của một vectơ mang chỉ số ở trên, còn các thành phần của một đối vectơ mang chỉ số ở dưới, nên $\flat$ hạ chỉ số và $\sharp$ nâng chỉ số. Trong một cơ sở trực chuẩn $G = I$, và hai ánh xạ giữ nguyên các thành phần.

Cho $(M, g)$ là một đa tạp Riemann. Trên mỗi không gian tiếp xúc, $g_p$ cho các ánh xạ $\flat \colon T_pM \to T_p^*M$ và $\sharp \colon T_p^*M \to T_pM$. Trong một bản đồ, chúng được cho bởi @eq:tlie-musical, trong đó các $g_{ij}$ trơn, và các $g^{ij}$ cũng trơn, theo công thức của ma trận nghịch đảo qua các phần bù đại số và định thức. Vậy $\flat$ là một ánh xạ trơn $TM \to T^*M$, tuyến tính và song ánh trên mỗi thớ, với ánh xạ ngược trơn $\sharp$. Nó là một đẳng cấu phân thớ vectơ (@lem:vbd-fibrewise-iso). Hai ánh xạ này là **các đẳng cấu nhạc**, đặt theo tên các dấu giáng $\flat$ và thăng $\sharp$ trong âm nhạc. Một trường vectơ trơn $X$ cho trường đối vectơ trơn $X^\flat$, và một trường đối vectơ trơn $\omega$ cho trường vectơ trơn $\omega^\sharp$.

Với $\bar{g}$ trên $\mathbb{R}^n$, $g_{ij} = \delta_{ij}$, nên một trường vectơ và trường đối vectơ tương ứng của nó có cùng các thành phần. Đó là lý do N2 có thể viết tích phân đường của một trường vectơ $\mathbf{F}$ thành tích phân của dạng $F_1 \, dx^1 + \dots + F_n \, dx^n$. Trên một đa tạp Riemann, tích phân đường của $X^\flat$ dọc theo $\gamma$ là $\int_a^b \langle X, \gamma' \rangle_g \, dt$, tức là công của trường $X$ dọc theo $\gamma$.

## Gradient

::: definition def:tlie-gradient (Gradient)
Cho $(M, g)$ là một đa tạp Riemann và $f \in C^\infty(M)$. **Gradient Riemann** của $f$ là trường vectơ trơn $\operatorname{grad} f = (df)^\sharp$. Vậy tại mỗi điểm $p$,
$$ \langle \operatorname{grad} f(p), v \rangle_g = df_p(v) = v f \qquad \text{với mọi } v \in T_pM . $$ {#eq:tlie-gradient}
:::

::: lean def:tlie-gradient
:::

Trong một bản đồ, @eq:tlie-musical và các thành phần $\partial f/\partial x^j$ của $df$ cho
$$ \operatorname{grad} f = \sum_{i, j} g^{ij} \, \frac{\partial f}{\partial x^j} \, \frac{\partial}{\partial x^i} . $$ {#eq:tlie-gradient-coordinates}
Với $\bar{g}$, đây là gradient của N2. Trong tọa độ cực, với $g = dr^2 + r^2 \, dt^2$ và $g^{-1} = \operatorname{diag}(1, r^{-2})$, nó là $\operatorname{grad} f = f_r \, \partial_r + r^{-2} f_t \, \partial_t$. Số hạng $r^{-2}$ cho thấy gradient không phải là vectơ các đạo hàm riêng, trừ khi bản đồ là trực chuẩn.

Các tính chất của gradient trong N2 suy ra từ @eq:tlie-gradient và đúng trên mọi đa tạp Riemann.

1. $\operatorname{grad} f(p) = 0$ khi và chỉ khi $df_p = 0$, tức là tại các điểm tới hạn của $f$.
2. Nếu $v$ tiếp xúc với tập mức của $f$ đi qua $p$, thì $vf = 0$, nên $v$ trực giao với $\operatorname{grad} f(p)$.
3. Với một vectơ đơn vị $v$, $vf = \langle \operatorname{grad} f, v \rangle_g \le \lvert \operatorname{grad} f \rvert_g$ theo bất đẳng thức Cauchy-Schwarz, với dấu bằng khi $v$ là vectơ đơn vị theo hướng của gradient. Vậy gradient chỉ theo hướng tăng nhanh nhất, và độ dài của nó là tốc độ tăng đó.
4. Dọc theo một đường cong tích phân $\gamma$ của $\operatorname{grad} f$, $(f \circ \gamma)' = df(\gamma') = \lvert \operatorname{grad} f \rvert_g^2 \ge 0$, nên $f$ tăng.

Gradient phụ thuộc vào mêtric, còn vi phân thì không. Trên một đa tạp con của $\mathbb{R}^N$ với mêtric cảm sinh, gradient là một hình chiếu.

::: proposition prop:tlie-gradient-height (Gradient của hàm độ cao trên mặt cầu) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $M \subseteq \mathbb{R}^N$ là một đa tạp con nhúng với mêtric cảm sinh, và cho $f = F|_M$ với $F$ là một hàm trơn trên một tập mở của $\mathbb{R}^N$ chứa $M$. Khi đó $\operatorname{grad} f(p)$ là hình chiếu trực giao của $\nabla F(p)$ lên $T_pM$. Với hàm độ cao $h(x, y, z) = z$ trên mặt cầu tròn $S^2$,
$$ \operatorname{grad} h(p) = \mathbf{e}_3 - z \, p , \qquad p = (x, y, z) . $$ {#eq:tlie-gradient-height}
Trường này bằng $0$ chỉ tại hai cực. Tại mọi điểm khác, nó tiếp xúc với kinh tuyến đi qua $p$, nó chỉ về cực bắc, và nó có độ dài $\sqrt{1 - z^2}$.
:::

::: proof
Gọi $P \nabla F(p)$ là hình chiếu. Với $v \in T_pM$, $\langle P\nabla F(p), v \rangle = \nabla F(p) \cdot v = dF_p(v) = df_p(v)$, vì $\nabla F(p) - P\nabla F(p)$ trực giao với $T_pM$. Theo @eq:tlie-gradient, $P\nabla F(p) = \operatorname{grad} f(p)$. Trên $S^2$, $T_pS^2 = p^\perp$, và hình chiếu của $\nabla h = \mathbf{e}_3$ là $\mathbf{e}_3 - (\mathbf{e}_3 \cdot p) \, p = \mathbf{e}_3 - zp$. Bình phương độ dài của nó là $1 - 2z^2 + z^2 = 1 - z^2$, bằng $0$ chỉ khi $z = \pm 1$. Tại các điểm khác, vectơ này nằm trong mặt phẳng đi qua $0$, $p$ và $\mathbf{e}_3$, và mặt phẳng này cắt $S^2$ theo kinh tuyến đi qua $p$. Vectơ này tiếp xúc với $S^2$, nên nó tiếp xúc với đường tròn lớn đó. Tích vô hướng của nó với $\mathbf{e}_3$ là $1 - z^2 > 0$, nên nó chỉ về phía bắc.
:::

Vậy các đường cong tích phân của $\operatorname{grad} h$ là các kinh tuyến, đi từ cực nam đến cực bắc. Mỗi đường cong dần tới điểm cực tiểu của $h$ khi $t \to -\infty$ và dần tới điểm cực đại khi $t \to +\infty$. Nó không bao giờ tới được một cực, vì tại đó trường bằng $0$. Trong bản đồ chiếu nổi $\varphi_N$ từ cực bắc, gradient là trường xuyên tâm $u \, \partial_u + v \, \partial_v$ (@exr:tlie-sphere-gradient). Các đường cong tích phân của nó là các tia $t \mapsto e^t (u_0, v_0)$, rời gốc tọa độ và đi ra vô cùng.

::: example ex:tlie-torus-gradient (Gradient của hàm độ cao trên mặt xuyến)
Cho $T$ là mặt xuyến dựng đứng @eq:sie-upright-torus, với hàm độ cao $h = (2 + \cos v) \sin u$ của @ex:sie-torus-height. Nó là mặt xuyến @eq:smf-torus với $a = 2$ và $b = 1$, trong đó hai trục $y$ và $z$ đổi chỗ cho nhau. Phép đổi chỗ này giữ nguyên tích vô hướng, nên mêtric cảm sinh là $(2 + \cos v)^2 \, du^2 + dv^2$ theo @eq:tlie-torus-metric. Theo @eq:tlie-gradient-coordinates,
$$ \operatorname{grad} h = \frac{\cos u}{2 + \cos v} \, \frac{\partial}{\partial u} - \sin u \sin v \, \frac{\partial}{\partial v} . $$ {#eq:tlie-torus-gradient}
Nó bằng $0$ đúng tại những điểm có $\cos u = 0$ và $\sin v = 0$: tại bốn điểm tới hạn của @ex:sie-torus-height, với các độ cao $3$, $1$, $-1$ và $-3$. @fig:tlie-gradient vẽ trường này và một số đường cong tích phân của nó.
:::

::: figure fig:tlie-gradient {fig=g4-tlie-gradient width=1.0}
Gradient của hàm độ cao trên mặt xuyến dựng đứng. (a) Mặt xuyến với các mũi tên của $\operatorname{grad} h$ và bốn không điểm của nó: đỉnh, đỉnh và đáy của lỗ, và đáy. (b) Trường @eq:tlie-torus-gradient trên hình vuông của các góc $(u, v)$, với các đường cong tích phân. Hầu hết các đường cong dần tới điểm cực tiểu $(-\pi/2, 0)$ khi $t \to -\infty$ và dần tới điểm cực đại $(\pi/2, 0)$ khi $t \to +\infty$. Tại mỗi không điểm có độ cao $\pm 1$, có hai đường cong dần tới nó khi $t \to -\infty$, và hai đường cong khi $t \to +\infty$.
:::

Hầu hết các đường cong tích phân của dòng gradient xuất phát từ phía đáy và dần tới đỉnh. Một vài đường dần tới một trong hai điểm ở các độ cao $\pm 1$, nơi đường mức của $h$ tự cắt. Không đường cong nào tới được một không điểm trong thời gian hữu hạn. Tại các điểm này, độ cao của một đường cong qua điểm đó tăng theo một số hướng và giảm theo các hướng khác, như trên một yên ngựa. Lý thuyết Morse nghiên cứu một đa tạp qua những bức tranh như vậy: số không điểm của mỗi loại, ở đây là một cực tiểu, hai điểm yên ngựa và một cực đại, gắn liền với hình dạng của $M$.

::: check chk:tlie-gradient
1. Trên $\mathbb{R}^2$ với mêtric $g = 4 \, dx^2 + dy^2$, hãy tìm $(\partial_x)^\flat$, $(dx)^\sharp$ và $\operatorname{grad}(x + y)$.
2. Dùng @eq:tlie-gradient-height để tìm gradient của $h$ tại $p = (0.6, 0, 0.8)$ trên $S^2$, và kiểm tra rằng nó tiếp xúc với $S^2$.
3. Trên mặt xuyến @eq:tlie-torus-metric, hãy tìm $\operatorname{grad} f$ cho hàm $f = \cos v$.
:::

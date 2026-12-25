---
title: "Các hàm trên mặt cầu"
source: content/G12-lie-groups/06-representations-su2/06-sutw-harmonics.md
source_hash: "b13ada2b"
translator: agent
reviewed_by: ""
---

$SO(3)$ tác động lên các hàm trên $\mathbb{R}^3$ và trên mặt cầu đơn vị $S^2$ bởi $(gf)(v) = f(g^{-1}v)$. Ta bắt đầu với các đa thức có hệ số phức. Cho $\mathcal{P}_l$ là không gian các đa thức thuần nhất bậc $l$ trên $\mathbb{R}^3$, cùng với $0$. Số chiều của nó là $\frac12(l + 1)(l + 2)$. Cho $L = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}$ là [[laplacian|toán tử Laplace]], và $|v|^2 = x^2 + y^2 + z^2$ với $v = (x, y, z)$. Quy tắc dây chuyền cho $L(gf) = g(Lf)$ với một phép quay $g$.

::: definition def:sutw-harmonic-polynomial (Đa thức điều hòa)
Một **đa thức điều hòa** bậc $l$ là một đa thức thuần nhất $p \in \mathcal{P}_l$ với $Lp = 0$. Không gian các đa thức này là $\mathcal{H}_l$.
:::

::: lean def:sutw-harmonic-polynomial
:::

Không gian $\mathcal{H}_l$ bất biến. Mọi hằng số và mọi hàm tuyến tính đều điều hòa. Một dạng toàn phương điều hòa nếu ma trận của nó có vết $0$, và một cơ sở của $\mathcal{H}_2$ là $xy$, $yz$, $xz$, $x^2 - y^2$, $2z^2 - x^2 - y^2$ (@fig:sutw-harmonics).

::: figure fig:sutw-harmonics {fig=g12-sutw-harmonics width=1.0}
Các đa thức điều hòa trên mặt cầu, mỗi hàng cho một bậc $l = 0, 1, 2, 3$. Chúng dương trên phần tô đậm. Hàng $l$ là một cơ sở của $\mathcal{H}_l$. Trục $z$ hướng lên.
:::

## Phép phân tích

::: theorem thm:sutw-harmonics (Các đa thức điều hòa) {lean="none: thư viện này có các đa thức điều hòa, nhưng không có phân tích này"}
1. $\mathcal{P}_l = \mathcal{H}_l \oplus |v|^2\mathcal{H}_{l-2} \oplus |v|^4\mathcal{H}_{l-4} \oplus \cdots$, ở đó số hạng cuối là $|v|^l\mathcal{H}_0$ hoặc $|v|^{l-1}\mathcal{H}_1$.
2. $\dim\mathcal{H}_l = 2l + 1$, và $\mathcal{H}_l$ bất khả quy dưới $SO(3)$ và đẳng cấu với $V_{2l}$.
3. Phép thu hẹp các đa thức của $\mathcal{H}_l$ lên $S^2$ là đơn ánh. Với $k \ne l$, các thu hẹp của $\mathcal{H}_k$ và $\mathcal{H}_l$ trực giao trong $L^2(S^2)$. Tổng của chúng trên mọi $l$ trù mật, nên mỗi $f \in L^2(S^2)$ có một khai triển duy nhất $f = \sum_l f_l$ với $f_l \in \mathcal{H}_l$, hội tụ trong $L^2$.
:::

::: proof
*Phần 1.* Với $p, q \in \mathcal{P}_l$, cho $\langle p, q \rangle = \bar p(\partial)q$: thay $x, y, z$ trong $\bar p$ bằng các đạo hàm riêng và áp dụng toán tử đó lên $q$. Các đơn thức khác nhau cho $0$, và $\langle x^ay^bz^c, x^ay^bz^c \rangle = a!\,b!\,c!$. Vậy đây là một tích vô hướng. Nhân tử $|v|^2$ trở thành toán tử $L$. Do đó $\langle |v|^2p, q \rangle = \langle p, Lq \rangle$ với $p \in \mathcal{P}_{l-2}$ và $q \in \mathcal{P}_l$. Vậy $\mathcal{H}_l$ là phần bù trực giao của $|v|^2\mathcal{P}_{l-2}$, và $\mathcal{P}_l = \mathcal{H}_l \oplus |v|^2\mathcal{P}_{l-2}$. Lặp lại điều này với $\mathcal{P}_{l-2}$.

*Phần 2.* Phép nhân với $|v|^2$ là đơn ánh. Vậy $\dim\mathcal{H}_l = \frac12(l + 1)(l + 2) - \frac12(l - 1)l = 2l + 1$. Đa thức $(x - iy)^l$ điều hòa, vì các đạo hàm cấp hai của nó theo $x$ và theo $y$ có tổng $l(l - 1)(1 + i^2)(x - iy)^{l-2} = 0$. Phép xoay góc $\theta = 2t$ quanh trục $z$ đưa $x - iy$ đến $e^{i\theta}(x - iy)$ (@ex:sutw-small). Vậy một trong các phần bất khả quy $V_m$ của $\mathcal{H}_l$ có trọng $2l$. Khi đó $m \ge 2l$, và số chiều của phần này ít nhất là $2l + 1 = \dim\mathcal{H}_l$. Vậy $\mathcal{H}_l \cong V_{2l}$.

*Phần 3.* Nếu $p \in \mathcal{H}_l$ bằng $0$ trên $S^2$ thì $p(v) = |v|^lp(v/|v|) = 0$ với mọi $v \ne 0$. Độ đo mặt của $S^2$ bất biến dưới các phép quay (@thm:cvar-polar), nên tích vô hướng của $L^2(S^2)$ bất biến. Với $k \ne l$, các thu hẹp của $\mathcal{H}_k$ và $\mathcal{H}_l$ bất khả quy với các số chiều khác nhau. Vậy chúng trực giao theo @lem:sutw-orthogonal.

Trên $S^2$ ta có $|v|^2 = 1$. Theo phần 1, thu hẹp của mỗi đa thức là một tổng của các đa thức điều hòa. Các đa thức có hệ số phức tạo thành một đại số các hàm trên $S^2$ chứa $1$ và liên hợp của mỗi phần tử, và tách các điểm. Vậy nó trù mật trong $C(S^2)$ đối với chuẩn cực đại (@thm:sw-complex). Vì $S^2$ có diện tích hữu hạn, chuẩn này nhân với một hằng số chặn trên chuẩn của $L^2$, và $C(S^2)$ trù mật trong $L^2(S^2)$ (@thm:rmk-cc-dense). Vậy tổng của các $\mathcal{H}_l$ trù mật. Cho $f_l$ là hình chiếu trực giao của $f$ trên $\mathcal{H}_l$. Khi đó $f_0 + \dots + f_n$ là xấp xỉ tốt nhất của $f$ trong $\mathcal{H}_0 \oplus \dots \oplus \mathcal{H}_n$, nên nó hội tụ đến $f$.
:::

Không gian $L^2(S^2)$ là một biểu diễn theo nghĩa của @def:sutw-representation. Với $f$ liên tục, các hàm $gf$ hội tụ đều đến $f$ khi $g \to e$. Với $f \in L^2(S^2)$, chọn một $f'$ liên tục với $\|f - f'\| < \varepsilon$. Các ánh xạ là unita, nên $\|gf - f\| \le 2\varepsilon + \|gf' - f'\| < 3\varepsilon$ với $g$ gần $e$.

::: example ex:sutw-cubic (Dạng bậc ba)
Với bậc $3$, phần 1 là $\mathcal{P}_3 = \mathcal{H}_3 \oplus |v|^2\mathcal{H}_1$, nên $10 = 7 + 3$. Để tìm các phần của $p$, viết $p = h + |v|^2q$ với $q \in \mathcal{H}_1$. Vì $L(|v|^2q) = 6q + 4q = 10q$, ta được $q = \frac{1}{10}Lp$. Với $p = x^3$, đây là $q = \frac35x$, và $x^3 = \big( x^3 - \frac35x|v|^2 \big) + \frac35x|v|^2$.
:::

::: example ex:sutw-sum (Các tổng riêng của $|z|$)
Cho $f = |z|$ trên $S^2$. Chỉ các $l$ chẵn xuất hiện, và $f_0 = \frac12$, $f_2 = \frac{5}{16}(3z^2 - 1)$, $f_4 = -\frac{3}{128}(35z^4 - 30z^2 + 3)$. Trung bình của $|f|^2$ trên mặt cầu là $\frac13$. Các trung bình của $f_0^2$, $f_2^2$ và $f_4^2$ là $\frac14$, $\frac{5}{64}$ và $\frac{1}{256}$. Vậy sai số bình phương trung bình của $f_0 + f_2 + f_4$ là $\frac{1}{768}$, và căn của nó vào khoảng $0.036$ (@fig:sutw-sum).
:::

::: figure fig:sutw-sum {fig=g12-sutw-sum width=1.0}
Hàm $|z|$ trên mặt cầu và các tổng riêng đến các bậc $0$, $2$ và $4$. Tông màu đậm hơn là giá trị lớn hơn. Bên dưới là cùng các hàm đó theo độ cao $z$: đường đứt nét là $|z|$.
:::

## Phần tử Casimir

Cho $X_1, X_2, X_3 \in \mathfrak{su}(2)$ là các phần tử mà các hàm mũ $\exp(\theta X_k)$ của chúng đi đến các phép xoay góc $\theta$ quanh các trục $x$, $y$ và $z$. Theo @eq:sutw-rotation
$$ X_1 = \tfrac{i}{2}(E + F) , \qquad X_2 = \tfrac12(F - E) , \qquad X_3 = \tfrac{i}{2}H . $$ {#eq:sutw-generators}
Trong một biểu diễn, ta lập $C = X_1^2 + X_2^2 + X_3^2$. Đây là [[casimir-element|phần tử Casimir]] của @def:ssla-casimir đối với dạng bất biến $\beta(X, Y) = -2\operatorname{tr}(XY)$, vì $X_1, X_2, X_3$ trực chuẩn đối với $\beta$. Vậy $C$ giao hoán với đại số (@prop:ssla-casimir-commutes), và nó tác động lên $V_m$ bởi một số.

::: proposition prop:sutw-casimir (Phần tử Casimir và mặt cầu) {lean="none: phát biểu dùng phần tử Casimir và toán tử Laplace của mặt cầu, mà Mathlib không có"}
1. $C$ tác động lên $V_m$ bởi $-\frac14m(m + 2)$, nên lên $V_{2l}$ bởi $-l(l + 1)$.
2. Với mỗi hàm trơn $f$ trên $S^2$, $Cf = L_Sf$, ở đó $L_S$ là [[laplace-beltrami|toán tử Laplace-Beltrami]] của $S^2$ với mêtric của $\mathbb{R}^3$. Nói riêng, $L_Sf = -l(l + 1)f$ với $f \in \mathcal{H}_l$.
:::

::: proof
*Phần 1.* Theo @eq:sutw-generators $C = -\frac14\big( H^2 + 2EF + 2FE \big)$. Ta áp dụng điều này cho $p_0$. Theo @eq:sutw-ladder $Hp_0 = mp_0$, $Ep_0 = 0$ và $EFp_0 = mp_0$. Vậy số đó là $-\frac14(m^2 + 2m)$.

*Phần 2.* Cho $Y_k$ là trường vectơ $Y_k(v) = \mathbf{e}_k \times v$ trên $S^2$. Dòng của nó là phép xoay quanh trục thứ $k$. Vì $(\exp(\theta X_k)f)(v)$ là $f$ tại điểm được xoay một góc $-\theta$, ta có $X_kf = -Y_kf$ và $Cf = \sum_k Y_k(Y_kf)$. Với một vectơ tiếp xúc $u$ tại $v \in S^2$,
$$ \sum_k \langle Y_k(v), u \rangle Y_k(v) = \sum_k \langle \mathbf{e}_k, v \times u \rangle \, \mathbf{e}_k \times v = (v \times u) \times v = u . $$
Ta lấy $u = \operatorname{grad} f$ và được $\operatorname{grad} f = \sum_k (Y_kf)Y_k$. Dòng của $Y_k$ bảo toàn dạng diện tích, nên $\operatorname{div} Y_k = 0$ (@eq:stk-divergence). Quy tắc tích $\operatorname{div}(hY) = Yh + h\operatorname{div} Y$ suy ra từ @eq:stk-divergence-chart. Vậy $L_Sf = \operatorname{div}\operatorname{grad} f = \sum_k Y_k(Y_kf) = Cf$.
:::

Với một dạng bất biến khác, số này được nhân với một hằng số. Dạng vết $\operatorname{tr}(XY)$ cho phần tử $c = -2C$ của @eq:sltw-c, với giá trị $\frac12m(m + 2)$.

::: check chk:sutw-harmonics
1. Tìm số chiều của không gian các đa thức thuần nhất bậc $4$ trên $\mathbb{R}^3$ và của các phần bất khả quy của nó.
2. Viết $x^2$ thành một đa thức điều hòa cộng với một bội của $|v|^2$.
3. Có một đa thức điều hòa bậc $4$ nào mà mọi phép xoay quanh trục $z$ bảo toàn không? Có bao nhiêu, sai khác một hằng số nhân?
:::

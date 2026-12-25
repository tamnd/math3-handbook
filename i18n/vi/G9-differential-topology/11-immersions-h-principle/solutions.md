---
title: "Lời giải"
source: content/G9-differential-topology/11-immersions-h-principle/solutions.md
source_hash: "6415f182"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hpri-opening
1. Tại $x = (0, 0, 1)$, cơ sở $u = (1, 0, 0)$, $v = (0, 1, 0)$ là dương. Ánh xạ $f$ tuyến tính và giữ cố định $u$ và $v$. Vậy $\nu_f(x) = u \times v = (0, 0, 1)$. Vectơ này đặt tại $f(x) = (0, 0, -1)$, và ở đó nó hướng về tâm.
2. Ta có $c_t'(s) = 2\pi i e^{2\pi i s} (1 + 2t e^{2\pi i s})$. Đạo hàm này bằng $0$ khi và chỉ khi $2t = 1$ và $e^{2\pi i s} = -1$. Vậy chỉ có $t = 1/2$ là hỏng, tại $s = 1/2$.
3. Một mặt cầu được nhúng có một phía trong và một phía ngoài trong không gian. Trong một chuyển động qua các phép nhúng, mặt màu đỏ luôn là mặt ngoài, vì $\nu_{f_t}$ không thể nhảy từ phía này sang phía kia. Ánh xạ $x \mapsto -x$ có mặt màu đỏ ở bên trong. Vậy một phép lộn mặt cầu phải có các ánh xạ không đơn ánh.
:::

::: answer chk:hpri-regular
1. Ta có $c'(s) = 2\pi i \, e^{2\pi i s} \bigl( 1 + \frac{3}{4} e^{4\pi i s} \bigr)$. Biểu thức trong ngoặc luôn nằm trong đĩa có tâm $1$ và bán kính $\frac{3}{4}$, và đĩa này không chứa $0$. Vậy $c$ chính quy, và biểu thức trong ngoặc có bậc $0$. Chỉ số quay là $1$.
2. Ở dạng chuẩn tắc, một đường cong bắt đầu tại $0$ với góc $0$ và có tốc độ $1$. Một đường tròn với điểm gốc khác có cùng dạng chuẩn tắc như $c_0$. Vậy $u_0 = u_1$, và $c_r = c_0$ với mọi $r$.
3. Các vòng tiếp tuyến nằm trong $S^1$. Một vòng có bậc khác $0$ đi qua mọi điểm của $S^1$, nên không có điểm $q$ nào nằm ngoài ảnh của nó. Định lý Sard cũng không cho điểm nào như thế, vì một ánh xạ $S^1 \to S^1$ có thể có những điểm không tới hạn.
:::

::: answer chk:hpri-relations
1. Quan hệ này là tập mọi $(x, y, L)$ có $L(e_1) > 0$. Nó mở. Nguyên lý h đúng. Cho $(f, A)$ là một nghiệm hình thức, với $a = A(e_1) > 0$ và $b = A(e_2)$, và đặt $g(x_1, x_2) = \int_0^{x_1} a(s, x_2) \, ds$. Các cặp với ánh xạ nền $(1 - t)f + tg$ và các đạo hàm $a$ và $(1 - t)b + t \partial_2 g$ nối $(f, A)$ với $(g, dg)$.
2. Không có nghiệm hình thức nào. Một nghiệm hình thức có một ánh xạ tuyến tính $L_x \neq 0$ trên mỗi $T_xS^2$. Theo mêtric của mặt cầu, nó là $L_x(v) = \langle X(x), v \rangle$ với một trường vectơ $X$ không có không điểm. Khi đó $X(x)$ và $x \times X(x)$ là một cơ sở của $T_xS^2$ với mỗi $x$, và $TS^2$ là tầm thường. Điều này mâu thuẫn với @thm:vbd-ts2-nontrivial.
3. Quan hệ này không mở. Vậy không có $\eta > 0$ nào sao cho mọi cặp cách $\Psi$ không quá $\eta$ đều thỏa mãn nó. Phép xấp xỉ đi ra khỏi quan hệ.
:::

::: answer chk:hpri-loops
1. Vòng $\gamma(s) = 10 - 9 \cos 2\pi s$ bắt đầu từ $1$, có các giá trị nằm giữa $1$ và $19$, và có trung bình $10$.
2. Mọi điểm của mặt phẳng. Tập $\Omega$ mở và liên thông, và bao lồi của nó là $\mathbb{R}^2$.
3. Các vòng $\Gamma_{i,x}^1$ chỉ tồn tại với $x \in U_i$. Nếu dùng chúng, $\gamma_x$ sẽ nhảy ở nơi $x$ rời khỏi $U_i$. Số $\chi_i(x)$ tiến về $0$ trước khi $x$ rời khỏi $U_i$, nên vòng $\Gamma_{i,x}^{\chi_i(x)}$ co lại thành một vòng hằng.
:::

::: answer chk:hpri-corrugation
1. Trung bình của $\gamma$ là $0 = f'$. Vậy $\Gamma(u) = \int_0^u \cos 2\pi s \, ds = \frac{1}{2\pi} \sin 2\pi u$, $f_N(x) = \frac{1}{2\pi N} \sin 2\pi N x$ và $c_0 = \frac{1}{2\pi}$.
2. Phương trình này nói rằng $\partial_jf(q) > 0$ với mỗi $q$. Vậy ta chỉ dùng được công thức nếu $f$ đã tăng theo hướng $x_j$.
3. Vòng này là $\gamma_q(s) = 1$ khi $0 \leq s < \frac{1}{2}(1 + f'(q))$ và bằng $-1$ trên phần còn lại của chu kỳ. Trung bình của nó là $f'(q)$. Vậy $\Gamma(q, u) = (1 - f'(q)) u$ cho đến $u = \frac{1}{2}(1 + f'(q))$, và sau đó $\Gamma(q, u) = (1 + f'(q))(1 - u)$. Đồ thị có hình một cái lều. Ví dụ dùng độ dốc trung bình $\sigma$ của khoảng thay cho $f'(q)$, để các mảnh là các đoạn thẳng.
:::

::: answer chk:hpri-ample
1. Có. Nếu $e_1 \in H$ thì $L'(e_1) = L(e_1)$ không phụ thuộc vào $w$, và lát cắt là $\mathbb{R}^2$ hoặc rỗng. Nếu $e_1 \notin H$, ta lấy $v = e_1$. Lát cắt là $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, là tập liên thông có bao lồi $\mathbb{R}^2$.
2. Không. Lát cắt là đĩa $|w| < 1$, và nó là bao lồi của chính nó.
3. Đồng luân không được thay đổi gì ở ngoài $K_{j-1}$. Ở đó $\chi_1 = 0$, nên $\gamma_q(t\chi_1 N x_j) = \gamma_q(0) = A_j$. Với $\gamma_q(tNx_j)$, cột này sẽ chạy dọc theo vòng ở mọi nơi, và tại $t = 1$ nó sẽ dừng ở $\gamma_q(Nx_j)$ chứ không phải ở $A_j$.
:::

::: answer chk:hpri-immersions
1. Một lớp. Một phép dìm hình thức là một cặp gồm một ánh xạ $S^1 \to \mathbb{R}^3$ và một ánh xạ $S^1 \to \mathbb{R}^3 \setminus \{\mathbf{0}\}$. Cả hai không gian đều đơn liên và liên thông, nên mọi cặp đồng luân với nhau.
2. Định lý cần một họ holonomic trong một *lân cận* của $C$. Họ này là holonomic khi $t < 1/3$ và khi $t > 2/3$. Một lân cận của các điểm có $t = 1/3$ chứa cả những thời điểm muộn hơn, và ở đó họ này không phải là holonomic.
3. Với $x = (0, 0, 1)$ và $t = \frac{1}{2}$, ta được $A(v) = x \times v$. Ánh xạ này đưa $(1, 0, 0)$ đến $(0, 1, 0)$ và đưa $(0, 1, 0)$ đến $(-1, 0, 0)$. Ma trận là $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
:::

::: answer chk:hpri-flexible
1. Một phép ngập là một ánh xạ mở, nên $f(M)$ là mở. Tập này compact, nên nó đóng. Vì $N$ liên thông và $M$ khác rỗng, ta có $f(M) = N$, và $N$ compact. Vậy một đa tạp đóng không có phép ngập nào đến $\mathbb{R}^k$ với $k \geq 1$. Nhưng nếu $M$ khả song và có số chiều ít nhất là $k$ thì $k$ tọa độ đầu tiên của một tầm thường hóa cho một phép ngập hình thức $M \to \mathbb{R}^k$.
2. Với $f(x) = \varepsilon x$, ta có $|df_x(v)| = \varepsilon|v| < |v|$. Với $f(x) = -x$, hai độ dài bằng nhau, nên $f$ là đẳng cự.
3. Trong công thức $(1 - y\kappa_1(x)) c_1'(x)$. Với $|y| < \frac{1}{4}$ và $|\kappa_1| < 4$, nhân tử này dương. Nếu cho phép $\kappa_1(x) = 4$ trên một dải rộng hơn thì tại một điểm như thế, đạo hàm của đường cong song song tại $y = \frac{1}{4}$ sẽ bằng $\mathbf{0}$.
:::

::: answer chk:hpri-computing
1. Với $u$ ở gần $1$, sóng $I_1 - u \, \partial_jf(q)$ ở gần $I_2 - \partial_jf(q)$, có giá trị tuyệt đối $10^{-3}$. Với $u = 0$, sóng bằng $0$. Vậy đường cong nhảy một đoạn $10^{-3}/N$ tại mỗi bội của $1/N$.
2. Tại $\zeta = 1$, ta có $A = i$, $Z = 0$, $S = 2$ và $D = 1 + \sqrt{2}/16 \approx 1.0884$. Vậy $F_{0,1} = (2^{1/4} i / D, \ \sqrt{2}/4D) \approx (1.0926 \, i, \ 0.3248)$. Tại $\zeta = i$, ta có $A = -i$ và $A\zeta = 1$, với cùng các giá trị $Z$, $S$, $D$. Vậy $F_{0,1} \approx (1.0926, \ 0.3248)$. Phép quay một phần tư vòng $R$ đưa điểm thứ hai đến điểm thứ nhất, đúng như tính đối xứng nói.
3. Bổ đề đúng với mỗi $d$. Nhưng với một vectơ $d$ trực giao với $n(c)$, vế trái của @eq:hpri-clear bằng $0$, và phép thử không bao giờ thành công. Trong mọi $d$ có cùng một độ dài cố định, $d \cdot n(c)$ lớn nhất khi $d$ cùng hướng với $n(c)$.
:::

## Bài tập

::: solution exr:hpri-limacon
Viết dưới dạng số phức, ta có $c(t) = e^{it} + 2e^{2it}$ và $c'(t) = ie^{it}(1 + 4e^{it})$. Vì $|1 + 4e^{it}| \geq 3$, đường cong này chính quy. Có thể di chuyển vòng $1 + 4e^{it}$ đến $4e^{it}$ qua $\mu + 4e^{it}$ với $0 \leq \mu \leq 1$, nên nó có bậc $1$ quanh $0$. Bậc của một tích là tổng của các bậc. Vậy $\operatorname{tn}(c) = 1 + 1 = 2$.

Nếu $c(t) = c(t')$ thì $|c(t)|^2 = 5 + 4\cos t$ cho $\cos t = \cos t'$. Vậy $t' = -t$ tại một điểm kép, và $c(-t) = \overline{c(t)}$ nói rằng $c(t)$ là số thực: $\sin t + 2 \sin 2t = \sin t \, (1 + 4\cos t) = 0$. Với $\sin t = 0$, các tham số $t$ và $-t$ là một. Vậy $\cos t = -\frac{1}{4}$, và khi đó $c(t) = \cos t + 2(2\cos^2 t - 1) = -\frac{1}{4} - \frac{7}{4} = -2$. Điểm kép là $(-2, 0)$.
:::

::: solution exr:hpri-one-double-point
Gọi $a$ và $b$ là hai vectơ vận tốc tại điểm kép. Đường cong rời điểm này với vận tốc $a$, trở lại với vận tốc $b$, đi tiếp với $b$ và trở lại với $a$. Vậy nó gồm hai đường cong đóng đơn, và mỗi đường có một góc tại điểm kép. Tại góc của đường thứ nhất, hướng thay đổi từ $b$ sang $a$, với một góc ngoài $\alpha \in (-\pi, \pi)$. Góc này khác $\pi$ và khác $0$, vì hai tiếp tuyến khác nhau. Tại góc của đường thứ hai, hướng thay đổi từ $a$ sang $b$, với góc ngoài $-\alpha$.

Theo định lý về các đường cong đóng đơn, dọc theo phần trơn của nó, tiếp tuyến của đường thứ nhất quay một góc $\pm 2\pi - \alpha$, và tiếp tuyến của đường thứ hai quay một góc $\pm 2\pi + \alpha$. Tổng là $4\pi$, $0$ hoặc $-4\pi$. Vậy chỉ số quay là $2$, $0$ hoặc $-2$.

Hình số tám của @ex:hpri-turning có chỉ số quay $0$. Đường cong của @exr:hpri-limacon có chỉ số quay $2$, và với chiều ngược lại thì có $-2$. Cả hai đều có một điểm kép.
:::

::: solution exr:hpri-det-ample
1. Giả sử $H$ sinh bởi $h$ và đặt $L(h) = z$. Nếu $z = \mathbf{0}$ thì lát cắt là rỗng. Nếu không, nó là tập các $w$ có $\det(z, w) \neq 0$. Đó là hai nửa mặt phẳng mở ở hai bên đường thẳng $\mathbb{R}z$. Mỗi nửa mặt phẳng là một thành phần và là bao lồi của chính nó. Vậy quan hệ này không dồi dào.
2. Có. Nếu $L(h) \neq \mathbf{0}$ thì lát cắt là $\mathbb{R}^2$. Nếu $L(h) = \mathbf{0}$ thì lát cắt là $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, là tập liên thông có bao lồi $\mathbb{R}^2$.
3. Nếu có một nghiệm hình thức trên một ánh xạ $f$ thì có một ánh xạ ở gần $f$ có vi phân khác $0$ tại mọi điểm. Với mặt cầu, phép chiếu $(x, y, z) \mapsto (x, y)$ là một nghiệm: hạt nhân của phép chiếu là phương thẳng đứng, nên vi phân có hạng ít nhất là $1$ trên mỗi mặt phẳng tiếp xúc.
:::

::: solution exr:hpri-half-circle
1. Vòng dành thời gian bằng nhau cho các góc bằng nhau. Vậy trung bình của nó là $\frac{1}{\pi} \int_{-\pi/2}^{\pi/2} e^{i\theta} \, d\theta = \frac{2}{\pi}$.
2. Đó là các điểm của nửa đĩa mở $\{|g| < 1, \operatorname{Re} g > 0\}$ và các điểm của $B$.

*Không có điểm nào khác.* Trung bình thuộc bao lồi của $B$, và bao lồi này đóng. Nó là nửa đĩa đóng. Giả sử trung bình là $g$ với $|g| = 1$. Khi đó $\int_0^1 (1 - \operatorname{Re}(\overline{g}\gamma)) \, ds = 0$, trong đó hàm dưới dấu tích phân ít nhất là $0$. Vậy $\gamma = g$ ở mọi nơi, và $g \in B$. Nếu $\operatorname{Re} g = 0$ thì $\operatorname{Re} \gamma = 0$ ở mọi nơi. Vậy $\gamma$ chỉ có các giá trị $i$ và $-i$, và nó là hằng do tính liên tục.

*Mọi điểm này đều đạt được.* Một điểm của $B$ là trung bình của vòng hằng. Một điểm $g$ của nửa đĩa mở thuộc phần trong của bao lồi của $B$. Vậy vòng của phần 1 bao quanh $g$. Bước 3 của chứng minh của @lem:hpri-loop thay đổi tốc độ để trung bình là $g$. Bước này chỉ dùng điều kiện vòng bao quanh $g$, và không dùng điều kiện tập là mở.
:::

::: solution exr:hpri-eight-disc
1. Vì $c'(s) = df_{e^{2\pi i s}}(2\pi i e^{2\pi i s})$ và $df$ là đơn ánh, đường cong $c$ là chính quy. Với $0 \leq r \leq 1$, xét các vòng $s \mapsto df_{re^{2\pi i s}}(i e^{2\pi i s})$. Chúng không có không điểm và phụ thuộc liên tục vào $r$. Vậy bậc của $c'/|c'|$ là bậc của $s \mapsto df_{\mathbf{0}}(i e^{2\pi i s})$. Nhóm các ma trận có định thức dương là liên thông. Vậy có thể di chuyển vòng này đến $ie^{2\pi i s}$ nếu $\det df_{\mathbf{0}} > 0$, và đến ảnh gương của nó nếu $\det df_{\mathbf{0}} < 0$. Bậc là $1$ hoặc $-1$. Hình số tám có chỉ số quay $0$.

2. Tập $f^{-1}(p)$ là một tập con đóng của đĩa compact, và các điểm của nó là cô lập, vì $f$ là một vi phôi địa phương. Vậy nó hữu hạn, và nó không gặp biên. Cho $\overline{D_1}, \dots, \overline{D_r}$ là các đĩa đóng nhỏ rời nhau quanh các điểm này. Cho $\eta$ là dạng góc quanh $p$, nghĩa là số vòng quấn của một vòng bằng $\frac{1}{2\pi}$ lần tích phân của $\eta$. Dạng này là đóng. Theo định lý Stokes (@thm:stk-stokes) cho $f^*\eta$ trên $\overline{D} \setminus \bigcup D_i$, số vòng quấn của $c$ là tổng các số vòng quấn của các vòng $f(x_i + \varrho e^{2\pi i s})$, trong đó $x_i$ là tâm và $\varrho$ là bán kính của $D_i$. Với $\varrho$ nhỏ, vectơ $\bigl( f(x_i + \varrho e^{2\pi i s}) - p \bigr)/\varrho$ ở gần $df_{x_i}(e^{2\pi i s})$. Vậy số vòng quấn này là dấu của $\det df_{x_i}$. Đĩa liên thông, nên dấu này là như nhau tại mọi điểm của $\overline{D}$.

3. Ta có $c'(\theta) = (-\sin\theta, 3\cos 3\theta)$. Nếu $\sin\theta = 0$ thì $\cos 3\theta = \pm 1$, nên $c$ chính quy. Tiếp tuyến có hướng $(0, 1)$ chỉ tại $\theta = 0$, và ở đó $-\sin\theta$ đổi từ dương sang âm. Vậy hướng của tiếp tuyến đi qua $(0, 1)$ từ phải sang trái, theo chiều dương, một lần trong một chu kỳ. Do đó bậc là $1$.

Để tính số vòng quấn quanh $p = (p_1, 0)$, ta đếm các lần $c$ cắt nửa đường thẳng ở bên phải $p$, với $+1$ khi đi lên và $-1$ khi đi xuống. Đường cong gặp trục thứ nhất tại $\theta = 0$, đi lên, ở $x = 1$, và tại $\theta = \pm\pi/3$, đi xuống, ở $x = \frac{1}{2}$. Các giao điểm khác có $x < 0$. Vậy số vòng quấn là $1$ với $p_1 = \frac{3}{4}$ và là $1 - 2 = -1$ với $p_1 = 0$. Hai dấu khác nhau. Theo phần 2, không có đĩa được dìm nào có biên này.
:::

::: solution exr:hpri-rank-ample
1. Đặt $S = W_1 \cup \dots \cup W_l$ và cho $w_0, w_1 \notin S$. Nếu đoạn thẳng từ $w_0$ đến $z$ gặp $W_i$ thì $z$ nằm trong không gian con affine sinh bởi $w_0$ và $W_i$. Đối chiều của không gian con này ít nhất là $1$. Điều tương tự đúng với $w_1$. Hữu hạn không gian con affine thực sự không lấp đầy $\mathbb{R}^n$. Vậy có một $z$ mà cả hai đoạn thẳng đều tránh $S$, và $\mathbb{R}^n \setminus S$ liên thông.

Cho $w \in S$. Chọn một vectơ đơn vị $e$ không song song với không gian $W_i$ nào chứa $w$. Với $\mu > 0$ nhỏ, các điểm $w \pm \mu e$ không thuộc các $W_i$ này. Chúng cũng không thuộc các $W_i$ khác, vì các không gian đó đóng và không chứa $w$. Vậy $w$ là điểm giữa của hai điểm ở ngoài $S$.

2. Ta có $\operatorname{rank} L \geq r$ khi và chỉ khi có một định thức con cỡ $r \times r$ khác $0$. Vậy quan hệ này mở. Gọi $\varrho$ là hạng của $L|_H$. Hạng của $L'$ là $\varrho$ nếu $w \in L(H)$, và là $\varrho + 1$ nếu không. Vậy lát cắt là toàn bộ $T_yN$ khi $\varrho \geq r$, là rỗng khi $\varrho < r - 1$, và khi $\varrho = r - 1$ thì nó là $T_yN \setminus L(H)$. Trường hợp cuối có xảy ra, vì $r - 1 \leq m - 1$. Ở đây $L(H)$ có đối chiều $n - r + 1$. Với $r < n$, đối chiều này ít nhất là $2$, và phần 1 cho thấy quan hệ dồi dào. Với $r = n$, đối chiều này là $1$, lát cắt gồm hai nửa không gian mở, và quan hệ không dồi dào.

Với $r = m < n$, ta lại được @prop:hpri-immersions-ample. Với $r = n$, đây là quan hệ của các phép ngập.
:::

::: solution exr:hpri-genus-two
1. Mặt $\Sigma$ là tổng liên thông của hai mặt xuyến $T_1$ và $T_2$ (@def:cw-connected-sum). Vậy nó gồm $T_1 \setminus D_1$, $T_2 \setminus D_2$ và một ống $S^1 \times [-1, 1]$ nối hai đường tròn biên. Ta lấy $D_i$ là đĩa mở bán kính $0.45$ quanh điểm $(\frac{1}{2}, \frac{1}{2})$.

*Làm cho lỗ lớn hơn.* Như trong @ex:hpri-torus-point, $\Sigma \setminus \{q\}$ vi phôi với $\Sigma \setminus \overline{E}$, trong đó $\overline{E}$ là một đĩa đóng quanh $q$. Ta có thể di chuyển $q$ vào trong ống. Cho $J \subset S^1$ là một cung mở, ngắn, và cho $\overline{E}$ là một đĩa sao cho $(S^1 \setminus J) \times [-1, 1]$ nằm trong đĩa này và đĩa lấn một chút vào cả hai mặt xuyến. Khi đó $\Sigma \setminus \overline{E}$ nằm trong hợp của $T_1 \setminus D_1$, $T_2 \setminus D_2$ và dải $J \times [-1, 1]$.

*Phép dìm.* Tập compact $T \setminus D_i$ nằm trong tập mở $W$ của ví dụ. Vậy $g$ là một phép dìm trong một lân cận của tập này. Dùng $g$ cho mặt xuyến thứ nhất, và dùng $g$ rồi một phép tịnh tiến dài sang bên phải cho mặt xuyến thứ hai. Nếu $J$ ngắn thì $g$ đơn ánh ở gần cung $J$ của đường tròn $\partial D_i$. Trong mặt phẳng, chọn một đường đi rời ảnh của cung thứ nhất ở phía của $D_1$, một cách vuông góc, và đến ảnh của cung thứ hai từ phía của $D_2$, cũng vuông góc. Một dải mảnh quanh đường đi này là một phép dìm của dải $J \times [-1, 1]$. Nó có thể cắt các phần khác của hình. Mặt này có định hướng và mọi mảnh đều giữ định hướng, nên dải khớp ở cả hai đầu mà không bị xoắn. Sau khi làm trơn ở gần hai cung, ta có một phép dìm của $\Sigma \setminus \overline{E}$.

2. Cho $f$ là một phép dìm từ một mặt $B$ vào mặt phẳng. Ta gọi một cơ sở $(u, v)$ của $T_xB$ là dương nếu $\det(df_x(u), df_x(v)) > 0$. Đây là một định hướng của $B$. Dải Möbius không có định hướng nào (@prop:stk-mobius). Vậy nó không có phép dìm nào vào mặt phẳng.

Lập luận đó cũng dùng được cho một phép dìm hình thức $(f, A)$, với $A_x$ thay cho $df_x$. Vậy không có mâu thuẫn với @thm:hpri-open-manifolds: dải Möbius là đa tạp mở, nhưng không có phép dìm hình thức nào.
:::

::: solution exr:hpri-loop-plane
1. Tập $\operatorname{conv} \Omega$ là mở, vì $\Omega$ mở. Vậy có một hình vuông nhỏ có tâm $g$ nằm trong tập này. Mỗi đỉnh của hình vuông là một tổ hợp lồi của hữu hạn điểm của $\Omega$. Gọi $q_1, \dots, q_r$ là tất cả các điểm này. Khi đó $g$ thuộc phần trong của bao lồi của chúng. Vì $\Omega$ mở và liên thông, có một đường gấp khúc đóng $\kappa \colon [0, 1] \to \Omega$ từ $b$ qua $q_1, \dots, q_r$ rồi trở về $b$. Gọi $z = \int_0^1 \kappa$ là trung bình của nó. Vòng chạy dọc theo $\kappa$ với thời gian được nhân với $\varepsilon$, và nó dừng tại $q_i$ trong thời gian $\tau_i$. Toàn bộ thời gian là $\varepsilon + \sum \tau_i = 1$, và trung bình là
$$ \varepsilon z + \sum_{i=1}^r \tau_i q_i . $$

2. Đặt $g_\varepsilon = (g - \varepsilon z)/(1 - \varepsilon)$. Khi $\varepsilon \to 0$, điểm này tiến về $g$. Vậy với $\varepsilon > 0$ nhỏ, nó thuộc bao lồi của các $q_i$, và $g_\varepsilon = \sum \lambda_i q_i$ với $\lambda_i \geq 0$ và $\sum \lambda_i = 1$. Lấy $\tau_i = (1 - \varepsilon)\lambda_i$. Khi đó $\varepsilon + \sum \tau_i = 1$, và trung bình là $\varepsilon z + (1 - \varepsilon) g_\varepsilon = g$.

3. Hãy làm cho $\kappa$ trơn trước khi chọn các thời gian: chạy dọc theo mỗi cạnh với hàm bậc thang trơn $h$ của @eq:pou-step. Khi đó $\kappa$ là hằng ở gần mỗi đỉnh, ở gần các $q_i$ và ở gần hai đầu của nó. Việc dừng tại $q_i$ và việc mở rộng tuần hoàn giữ cho vòng trơn. Các điểm vẫn như cũ. Trung bình $z$ có thể là một điểm khác, và các phần 1 và 2 dùng được với điểm đó.

4. Đường gấp khúc cần $\Omega$ liên thông và mở: một tập mở liên thông thì liên thông bằng các đường gấp khúc. Việc $g$ thuộc *phần trong* của bao lồi của hữu hạn điểm cần $\Omega$ mở. Trong @exr:hpri-half-circle, tập này không mở, và các điểm $si$ với $|s| < 1$ của bao lồi của nó không phải là trung bình.
:::

::: solution exr:hpri-torus-curves
1. Một phép dìm hình thức là một cặp $(f, \alpha)$ gồm các ánh xạ $f \colon S^1 \to T$ và $\alpha \colon S^1 \to \mathbb{R}^2 \setminus \{\mathbf{0}\}$, và có thể di chuyển hai ánh xạ này một cách độc lập. Nâng $f$ lên $\tilde{f} \colon \mathbb{R} \to \mathbb{R}^2$ với $\tilde{f}(s + 1) = \tilde{f}(s) + (a, b)$, trong đó $(a, b) \in \mathbb{Z}^2$. Vectơ này không phụ thuộc vào phép nâng, và nó không đổi trong một đồng luân, vì nó là một vectơ nguyên phụ thuộc liên tục vào thời gian. Nếu hai ánh xạ có cùng vectơ thì các đoạn thẳng giữa các phép nâng của chúng cho một đồng luân. Với $\alpha$, bậc $k$ của $\alpha/|\alpha|$ là bất biến duy nhất (@prop:fgrp-circle-classes). Vậy các lớp ứng với các bộ ba $(a, b, k)$.

2. Vì $1 < 2$, @thm:hpri-smale-hirsch áp dụng được. Các lớp phép dìm cũng ứng với các bộ ba $(a, b, k)$, và mỗi bộ ba đều xuất hiện.

3. Với $k \neq 0$ và $R > |(a, b)|$, đường cong
$$ c(s) = s \, (a, b) + \frac{R}{2\pi i k} \, e^{2\pi i k s} \quad \text{có đạo hàm} \quad c'(s) = (a, b) + R e^{2\pi i k s} . $$
Đạo hàm này không có không điểm, và bậc của nó là $k$. Vậy $c$ thuộc lớp $(a, b, k)$, kể cả khi $(a, b) = (0, 0)$. Với $k = 0$ và $(a, b) \neq (0, 0)$, lấy $c(s) = s(a, b)$ có đạo hàm không đổi. Bộ ba $(0, 0, 0)$ ứng với một hình số tám nhỏ.

Đường thẳng $c(s) = (s, 0)$ và đường cong của lớp $(1, 0, 1)$ đồng luân với nhau như các vòng, nhưng không đồng luân chính quy với nhau. Đường thứ hai trông giống đường thẳng có thêm một vòng nhỏ.
:::

::: solution exr:hpri-diffeo-turning
Ta có $\psi(tx) - \psi(\mathbf{0}) = \int_0^1 \frac{d}{d\tau} \psi(\tau t x) \, d\tau = t \int_0^1 d\psi_{\tau t x}(x) \, d\tau$. Vậy $\psi_t(x) = \int_0^1 d\psi_{\tau t x}(x) \, d\tau$ với $t \neq 0$. Vế phải trơn theo $(t, x)$ với mọi $t$, và $\psi_0 = d\psi_{\mathbf{0}}$. Với $t \neq 0$, ánh xạ $\psi_t$ là một vi phôi, và $\psi_0$ là một ánh xạ tuyến tính khả nghịch. Vậy $\psi_t \circ c$, $0 \leq t \leq 1$, là một đồng luân chính quy từ $d\psi_{\mathbf{0}} \circ c$ đến $\psi \circ c - \psi(\mathbf{0})$. Một phép tịnh tiến không thay đổi đạo hàm. Vậy $\operatorname{tn}(\psi \circ c) = \operatorname{tn}(d\psi_{\mathbf{0}} \circ c)$ theo @prop:hpri-turning.

Nếu $\det d\psi_{\mathbf{0}} > 0$ thì có một đường trơn gồm các ma trận khả nghịch từ $d\psi_{\mathbf{0}}$ đến $I$, và đường này cho một đồng luân chính quy từ $d\psi_{\mathbf{0}} \circ c$ đến $c$. Nếu định thức âm thì có một đường như thế đến phép phản xạ $(x, y) \mapsto (x, -y)$. Ảnh gương của $c$ có chỉ số quay $-\operatorname{tn}(c)$. Dấu của $\det d\psi$ là như nhau tại mọi điểm, vì mặt phẳng liên thông.
:::

::: solution exr:hpri-frames
1. Theo chứng minh của @prop:hpri-explicit, ánh xạ $C$ là đơn ánh khi $p = 1$, và $E$ là đơn ánh trên một tập chứa các giá trị của $C \circ G_{t,1}$. Vậy với các điểm không phải là cực, $F_{t,1}$ nhận cùng một giá trị tại một số điểm khi và chỉ khi $G_{t,1}$ cũng vậy. Hai cực đều được đưa đến $\mathbf{0}$. Không có điểm nào khác được đưa đến đó: để $E(w, z) = \mathbf{0}$, ta cần $w = 0$ và $z = -1/a$, và điều này vi phạm $1 + 2az > 0$. Vậy $\mathbf{0}$ là ảnh của đúng hai điểm. Các ánh xạ $F_{-t,1}$ và $F_{t,1}$ sai khác nhau một vi phôi của mặt cầu và một phép quay của không gian, nên chúng có cùng số điểm bội ba.

2. Với $t = 0$, ta có $w = i(hu + \overline{u})$, và số này bằng $0$ khi và chỉ khi $h = -\overline{u}^2$. Vế phải phải là số thực, nên $\overline{u}^2 = 1$ và $h = -1$, hoặc $\overline{u}^2 = -1$ và $h = 1$. Từ đó ta được bốn điểm $(h, \varphi) = (-1, 0), (-1, \pi), (1, \frac{\pi}{2}), (1, -\frac{\pi}{2})$. Trong mỗi trường hợp, $\sin 2\varphi = 0$, nên $z = 0$. Bốn tờ gặp nhau tại gốc.

3. Chương trình là `TriplePoints` trong `examples/G9/immersions/triple.go`. Các ẩn là ba điểm của hình trụ, tức là sáu số, và các phương trình $G(h_1, \varphi_1) = G(h_2, \varphi_2) = G(h_3, \varphi_3)$ cũng là sáu phương trình. Phương pháp bắt đầu từ một lưới các bộ ba và bỏ đi các nghiệm có hai trong ba điểm trùng nhau. Nó tìm thấy

- một điểm với $t = 0$, là điểm bội bốn của phần 2;
- bốn điểm bội ba với mỗi $t = 0.015 \, i$ có $i \leq 37$, tức là với $t \leq 0.555$;
- không có điểm bội ba nào với $i \geq 38$, tức là với $t \geq 0.570$.

Bednorz và Bednorz tính thời điểm mà các điểm bội ba gặp nhau từng cặp và biến mất: $t = (\sqrt{17} - 3)/2 \approx 0.5616$ [@bednorz2019]. Thời điểm này nằm giữa $0.555$ và $0.570$.

Với $t$ nhỏ, điểm bội bốn tách thành bốn điểm bội ba: mỗi điểm bội ba thuộc ba trong bốn tờ.

Chương trình không chứng minh các số đếm này. Một nghiệm có thể bị bỏ sót nếu không có điểm xuất phát nào dẫn đến nó. Ngoài ra, một phần dư nhỏ tính bằng số dấu phẩy động không chứng minh rằng có một nghiệm chính xác ở gần. Một phiên bản dùng khoảng của phương pháp Newton sẽ chứng minh được các nghiệm đã tìm thấy. Để khẳng định rằng không còn nghiệm nào khác, ta cần một phép thử trên mọi hộp, như trong @alg:hpri-crease-test.

Việc xuất hiện một điểm bội bốn không phải là ngẫu nhiên. Một định lý của Banchoff và Max nói rằng mọi phép lộn mặt cầu đều có một điểm bội bốn. Hughes đưa ra một chứng minh khác [@hughes1985].
:::

::: solution exr:hpri-lean-loop
Hãy lấy một đường tròn quanh điểm $(g_1, g_2)$ với bán kính $R = 1 + |g_1| + |g_2|$, ở độ cao không đổi $g_3$. Trung bình của nó là $g$, vì trung bình của cosin và của sin trên một chu kỳ bằng $0$. Trục là một điểm ở bên trong đường tròn này, vì $g_1^2 + g_2^2 < R^2$.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

open Real

example (g : ℝ × ℝ × ℝ) : ∃ γ : ℝ → ℝ × ℝ × ℝ,
    ContDiff ℝ ⊤ γ ∧ (∀ s, γ (s + 1) = γ s) ∧
    (∀ s, (γ s).1 ≠ 0 ∨ (γ s).2.1 ≠ 0) ∧
    ∫ s in (0 : ℝ)..1, (γ s).1 = g.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.1 = g.2.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.2 = g.2.2 := by
  obtain ⟨a, b, c⟩ := g
  set R := 1 + |a| + |b| with hR
  have hcos : ∫ s in (0 : ℝ)..1, cos (2 * π * s) = 0 := by
    rw [intervalIntegral.integral_comp_mul_left cos (by positivity : 2 * π ≠ 0)]
    simp [sin_two_pi]
  have hsin : ∫ s in (0 : ℝ)..1, sin (2 * π * s) = 0 := by
    rw [intervalIntegral.integral_comp_mul_left sin (by positivity : 2 * π ≠ 0)]
    simp [cos_two_pi]
  refine ⟨fun s => (a + R * cos (2 * π * s), b + R * sin (2 * π * s), c),
    by fun_prop, fun s => ?_, fun s => ?_, ?_, ?_, by simp⟩
  · have h : 2 * π * (s + 1) = 2 * π * s + 2 * π := by ring
    simp only [h, cos_add_two_pi, sin_add_two_pi]
  · by_contra! h
    have h1 : R * cos (2 * π * s) = -a := by linarith [h.1]
    have h2 : R * sin (2 * π * s) = -b := by linarith [h.2]
    have h3 : R ^ 2 = a ^ 2 + b ^ 2 := by
      calc R ^ 2 = (R * cos (2 * π * s)) ^ 2 + (R * sin (2 * π * s)) ^ 2 := by
            linear_combination -R ^ 2 * sin_sq_add_cos_sq (2 * π * s)
        _ = a ^ 2 + b ^ 2 := by rw [h1, h2]; ring
    nlinarith [abs_nonneg a, abs_nonneg b, sq_abs a, sq_abs b,
      mul_nonneg (abs_nonneg a) (abs_nonneg b)]
  · rw [intervalIntegral.integral_add (by simp) (by
      apply Continuous.intervalIntegrable; fun_prop)]
    simp [hcos]
  · rw [intervalIntegral.integral_add (by simp) (by
      apply Continuous.intervalIntegrable; fun_prop)]
    simp [hsin]
```
:::

::: solution exr:hpri-space-classes
1. Đây là trường hợp $N = \mathbb{R}^n$ của phần 2: hai vòng bất kỳ trong $\mathbb{R}^n$ đồng luân với nhau.

2. Với một tầm thường hóa của $TN$, một phép dìm hình thức từ $S^1$ vào $N$ là một cặp ánh xạ $f \colon S^1 \to N$ và $\alpha \colon S^1 \to \mathbb{R}^n \setminus \{\mathbf{0}\}$. Không gian thứ hai tương đương đồng luân với $S^{n-1}$, và $n - 1 \geq 2$. Vậy nó liên thông và đơn liên (@prop:fgrp-sphere), và mọi ánh xạ $\alpha$ đồng luân với nhau. Do đó hai phép dìm hình thức đồng luân với nhau khi và chỉ khi các ánh xạ $f$ của chúng đồng luân với nhau, trong đó điểm gốc được phép di chuyển. Theo @thm:hpri-smale-hirsch, áp dụng được vì $1 < n$, điều tương tự đúng với đồng luân chính quy của các phép dìm.

Một vòng trong $N$ đồng luân với một vòng trơn $f$ (@cor:trnv-smooth-homotopy). Cùng với một $\alpha \neq \mathbf{0}$ không đổi, nó là một phép dìm hình thức. Phần 1 của định lý nối nó với một phép dìm, và các ánh xạ nền là một đồng luân của các vòng.

3. Các nhóm $S^3$ và $SO(3)$ khả song (@prop:lgp-orientable), và $S^1 \times \mathbb{R}^2$ cũng vậy.

- Trong $S^3$, mọi vòng đồng luân với nhau, nên có một lớp.
- Nhóm $\pi_1(SO(3))$ có hai phần tử. Nó giao hoán, nên việc điểm gốc di chuyển không quan trọng, và có hai lớp.
- Trong $S^1 \times \mathbb{R}^2$, các vòng được phân loại theo bậc của thành phần thứ nhất. Vậy có một lớp ứng với mỗi số nguyên.
:::

::: solution exr:hpri-sphere-two-classes
Theo @ex:hpri-sphere-curves, các đường cong đồng luân chính quy với nhau có cùng dấu. Ta chứng minh chiều ngược lại.

1. Vì $1/z = \overline{z}/|z|^2$, ta được
$$ \psi(1/z) = \frac{\bigl( 2\overline{z}/|z|^2, \ 1/|z|^2 - 1 \bigr)}{1/|z|^2 + 1} = \frac{\bigl( 2\overline{z}, \ 1 - |z|^2 \bigr)}{1 + |z|^2} . $$
Vậy $\psi(1/z)$ nhận được từ $\psi(z) = (x, y, z')$ qua ánh xạ $(x, y, z') \mapsto (x, -y, -z')$. Đây là phép quay một góc $\pi$ quanh trục thứ nhất. Các phép quay một góc $\pi t$ với $0 \leq t \leq 1$ di chuyển $\psi \circ c$ đến $\psi \circ (1/c)$ qua các đường cong chính quy trên mặt cầu.

2. Đạo hàm của $1/c$ là $-c'/c^2$. Vậy nó không có không điểm, và bậc của hướng của nó là bậc của $c'$ trừ đi hai lần bậc của $c$. Thừa số $-1$ có bậc $0$.

3. Chọn $\mu$ với $1/|k| < \mu < 1$ và đặt $c(s) = e^{2\pi i s} + \mu e^{2\pi i k s}$. Số hạng thứ nhất có giá trị tuyệt đối lớn hơn, nên số vòng quấn quanh $0$ là $1$. Trong đạo hàm $2\pi i (e^{2\pi i s} + \mu k e^{2\pi i k s})$, số hạng thứ hai lớn hơn, nên chỉ số quay là $k$. Để có số vòng quấn $-1$, hãy lấy $e^{-2\pi i s} + \mu e^{2\pi i k s}$ theo cùng cách đó.

4. Cho $c$ là một đường cong đóng chính quy trên $S^2$. Mọi điểm của $S^1$ đều tới hạn, nên theo @thm:pou-sard có một điểm ở ngoài ảnh. Một phép quay của mặt cầu đưa điểm này đến cực bắc, và các phép quay trên đường đi cho một đồng luân chính quy. Vậy trước hết một đường cong đi qua cực bắc được di chuyển ra khỏi cực này, và mỗi đường cong đồng luân chính quy với một đường cong $\psi \circ c$, trong đó $c$ là một đường cong trong mặt phẳng. Theo @thm:hpri-whitney-graustein, lớp của nó trên mặt cầu chỉ phụ thuộc vào $k = \operatorname{tn}(c)$. Viết $[k]$ cho lớp này.

Các phần từ 1 đến 3 cho $[k] = [k - 2]$ và $[k] = [k + 2]$ với $|k| \geq 2$. Đường tròn $e^{2\pi i s}$ có $k = 1$ và $w = 1$, nên $[1] = [-1]$. Vậy với $k$ chẵn, ta đi từng bước $2$ đến $[0]$, và với $k$ lẻ, ta đi đến $[1]$. Dấu là $\varepsilon = (-1)^k$. Vậy hai đường cong có cùng dấu thuộc cùng một lớp, và có đúng hai lớp.
:::

::: solution exr:hpri-twice-dimension
1. Đó là @cor:trnv-generic, vì $2m \geq 2m$. Các phép dìm gần $f$ theo mọi khoảng cách $d_q$, tức là cùng với mọi đạo hàm đến cấp $q$. Chứng minh ở đó dùng tính hoành với các tập jet có hạng nhỏ.

2. Theo @thm:msrd-whitney, ta có thể lấy $M \subseteq \mathbb{R}^K$. Cho $UM$ là tập các vectơ tiếp xúc đơn vị của $M$. Đây là một đa tạp có số chiều $2m - 1$, một tập mức của hàm $|v|^2$ trên $TM$. Cho $\mathcal{L}$ là không gian các ánh xạ tuyến tính $B \colon \mathbb{R}^K \to \mathbb{R}^{2m}$, và đặt $\Phi(v, B) = Bv$ trên $UM \times \mathcal{L}$. Vì $v \neq \mathbf{0}$, mỗi vectơ của $\mathbb{R}^{2m}$ có dạng $B'v$. Vậy $\Phi$ là một phép ngập. Theo @thm:trnv-parametric, với hầu hết mọi $B$, ánh xạ $v \mapsto Bv$ hoành với $\{\mathbf{0}\}$. Vì $\dim UM < 2m$, ánh xạ này không có không điểm. Vậy hạn chế $g_0$ của $B$ lên $M$ là một phép dìm.

3. Đa tạp đích là $\mathbb{R}^{2m}$, nên mọi không gian tiếp xúc của nó là như nhau. Vậy $(f, dg_0)$ là một phép dìm hình thức với ánh xạ nền $f$. Vì $m < 2m$, quan hệ của các phép dìm là mở và dồi dào. @thm:hpri-ample với $P$ là một điểm và $C = \varnothing$ cho một đồng luân từ $(f, dg_0)$ đến một cặp holonomic $(g, dg)$ với $|g - f| < \delta$.

4. Cặp $(f, e^{2\pi i k s})$ là một phép dìm hình thức từ $S^1$ vào $\mathbb{C}$. Như trong phần 3, có một đường cong đóng chính quy $c$ với $|c - f| < \varepsilon$, và $(c, c')$ đồng luân với $(f, e^{2\pi i k s})$. Vậy bậc của $c'/|c'|$ là $k$.

Trong phần 1, các đạo hàm cũng gần nhau. Nếu $f$ chính quy và $d_1(f, g)$ nhỏ thì $g$ có cùng chỉ số quay. Trong phần này, chỉ có các giá trị gần nhau. Đường cong $c$ đi theo $f$ với nhiều sóng nhỏ hoặc vòng nhỏ, và $c'$ ở xa $f'$.
:::

::: solution exr:hpri-corrugation-constant
1. Đặt $\beta(s) = \gamma_q(s) - \partial_jf(q)$. Tích phân của nó trên $[0, 1]$ bằng $\mathbf{0}$. Vậy với $0 \leq u \leq 1$, ta có $\Gamma(q, u) = \int_0^u \beta = -\int_u^1 \beta$, và
$$ 2 |\Gamma(q, u)| \leq \int_0^u |\beta| + \int_u^1 |\beta| = \int_0^1 |\beta| . $$
Vì $\Gamma$ có chu kỳ $1$ theo $u$, bất đẳng thức này đúng với mọi $u$.

2. Theo bất đẳng thức Cauchy-Schwarz và vì $\partial_jf$ là trung bình của $\gamma_q$, ta có
$$ \Bigl( \int_0^1 |\beta| \Bigr)^2 \leq \int_0^1 |\beta|^2 = \int_0^1 |\gamma_q|^2 - |\partial_jf(q)|^2 \leq \ell^2 - |\partial_jf(q)|^2 . $$
Bây giờ đẳng thức $|f_N - f| = |\Gamma(q, Nx_j)|/N$ và phần 1 cho khẳng định.

3. Cho $f = 0$ trên $\mathbb{R}$. Với $\mu > 0$ nhỏ, cho $\gamma$ là một vòng trơn có giá trị trong $[-1, 1]$, là hàm lẻ, ít nhất là $0$ trên $[0, \frac{1}{2}]$ và bằng $1$ trên $[\mu, \frac{1}{2} - \mu]$. Trung bình của nó là $0$, và $\ell = 1$. Vậy cận là $1/2N$. Tại $x = 1/2N$, ta có $f_N(x) = \frac{1}{N} \int_0^{1/2} \gamma \geq \frac{1}{N}(\frac{1}{2} - 2\mu)$. Khi $\mu \to 0$, giá trị này đến gần cận tùy ý.

4. Ở đây $|c'| = 2\pi$ và $\ell = 6\pi$. Vậy $\frac{1}{2}\sqrt{36\pi^2 - 4\pi^2} = 2\sqrt{2}\,\pi \approx 8.886$, và $|c_N - c| \leq 8.886/N$. Theo bảng, khoảng cách này xấp xỉ $3.7/N$. Cận này đúng với mọi vòng có các giá trị này, và các vòng đặc biệt của ví dụ thì tốt hơn: chúng đi qua hướng trung bình của mình hai lần trong mỗi chu kỳ. Khoảng cách chắc chắn không vượt quá $0.01$ khi $N \geq 889$.
:::

::: solution exr:hpri-stable-range
Cho $\mathcal{L}$ là không gian các ánh xạ tuyến tính $B \colon \mathbb{R}^K \to \mathbb{R}^n$ và cho $UM$ là đa tạp các vectơ tiếp xúc đơn vị, có số chiều $2m - 1$. Trên $UM \times (0, 1) \times \mathcal{L}$, đặt
$$ \Phi(v, t, B) = d(f_t)(v) = (1 - t) \, df_0(v) + t \, df_1(v) + t(1 - t) \, Bv . $$
Đạo hàm theo hướng $B' \in \mathcal{L}$ là $t(1 - t)B'v$. Vì $v \neq \mathbf{0}$ và $t(1 - t) \neq 0$, các vectơ này lấp đầy $\mathbb{R}^n$. Vậy $\Phi$ là một phép ngập. Theo @thm:trnv-parametric, với hầu hết mọi $B$, ánh xạ $\Phi(\cdot, \cdot, B)$ hoành với $\{\mathbf{0}\}$. Miền xác định của nó có số chiều $2m < n$. Vậy nó không có không điểm. Với một $B$ như thế, mọi $f_t$ với $0 < t < 1$ là phép dìm, còn $f_0$, $f_1$ là phép dìm theo giả thiết. Họ này trơn theo $(x, t)$. Vậy nó là một đồng luân chính quy.

Với $m = 1$ và $2m = 2$, phát biểu này sai: hai đường cong đóng trong mặt phẳng có chỉ số quay khác nhau không đồng luân chính quy với nhau. Chứng minh không còn đúng, vì một ánh xạ từ một đa tạp có số chiều $2$ đến $\mathbb{R}^2$ có thể có các không điểm vẫn còn lại sau mọi thay đổi nhỏ.
:::

::: solution exr:hpri-boy
1. Một vectơ tiếp xúc của $\mathbb{RP}^2$ tại điểm $\{x, -x\}$ là một cặp $\{(x, v), (-x, -v)\}$, vì ánh xạ $x \mapsto -x$ có vi phân $v \mapsto -v$. Ta có $A_{-x}(-v) = (-x) \times (-v) = A_x(v)$. Vậy $A$ được định nghĩa tốt trên phân thớ tiếp xúc của $\mathbb{RP}^2$. Nó trơn, và nó đơn ánh, vì $|x \times v| = |v|$ khi $v$ trực giao với $x$. Cùng với ánh xạ hằng $\mathbf{0}$, nó là một phép dìm hình thức từ $\mathbb{RP}^2$ vào $\mathbb{R}^3$. Vì $2 < 3$, phần 1 của @thm:hpri-smale-hirsch cho một phép dìm $b$. Boy đã tìm ra một phép dìm như thế bằng tay, từ rất lâu trước định lý này, và mặt đó mang tên ông.

2. Đặt $\alpha(x) = -x$. Đây là một vi phôi của $S^2$, nên $H_t \circ \alpha$ là một phép dìm với mỗi $t$. Ta có $g \circ \alpha = g$. Hãy đi từ $\iota$ đến $g$ dọc theo $H_t$, rồi đi từ $g = g \circ \alpha$ đến $\iota \circ \alpha = -\iota$ dọc theo $H_{1-t} \circ \alpha$. Khi dùng hàm bậc thang trơn $h$, hai phần khớp trơn với nhau. Vậy nửa sau là nửa đầu chạy ngược lại, với các điểm đối tâm của mặt cầu được đổi chỗ cho nhau. Đồng luân $H$ tồn tại theo @cor:hpri-smale-sphere. Francis và Morin mô tả một đồng luân có thể vẽ được, do Shapiro tìm ra [@francismorin1980].

3. Cho $(u, v)$ là một cơ sở dương của $T_xS^2$. Khi đó $\det(-x, -v, -u) = \det(x, u, v) > 0$, nên $(-v, -u)$ là một cơ sở dương của $T_{-x}S^2$. Từ $g \circ \alpha = g$, ta được $dg_{-x}(-v) = dg_x(v)$ và $dg_{-x}(-u) = dg_x(u)$. Vậy $\nu(-x)$ cùng hướng với $dg_x(v) \times dg_x(u)$, và $\nu(-x) = -\nu(x)$. Do đó $g_\varepsilon(-x) = g(x) - \varepsilon\nu(x) = g_{-\varepsilon}(x)$. Với $\varepsilon = 0$, ánh xạ $g_\varepsilon$ là một phép dìm, $S^2$ là compact, và điều kiện về hạng là mở. Vậy $g_\varepsilon$ là một phép dìm khi $|\varepsilon|$ nhỏ.

Với $\varepsilon > 0$ nhỏ, mặt $g_\varepsilon(S^2)$ phủ mặt Boy bằng hai tờ, mỗi phía một tờ ở khoảng cách $\varepsilon$. Khi $\varepsilon$ đi qua $0$, hai tờ tiến lại gần nhau, xuyên qua nhau và đổi chỗ cho nhau. Tập $g_{-\varepsilon}(S^2)$ bằng $g_\varepsilon(S^2)$, nhưng mặt màu đỏ và mặt màu xanh đã đổi vai trò cho nhau.

4. Giai đoạn giữa của @prop:hpri-explicit thỏa mãn $F_{0,1}(\zeta, s) = R \bigl( F_{0,1}(i\zeta, -s) \bigr)$. Trong cả hai trường hợp, một vi phôi của mặt cầu đảo ngược định hướng đi cùng với một phép dời của không gian: với giai đoạn giữa này, đó là $(\zeta, s) \mapsto (i\zeta, -s)$ và phép quay một phần tư vòng $R$, còn với phần 2, đó là $\alpha$ và ánh xạ đồng nhất. Trong cả hai trường hợp, nửa sau của phép lộn là nửa đầu chạy ngược lại, hợp thành với hai ánh xạ này. Trong phần 2, mỗi điểm của mặt ở giữa được phủ hai lần. Trong @prop:hpri-explicit thì không phải như vậy: ánh xạ $F_{0,1}$ đơn ánh ở ngoài một tập các đường cong.
:::

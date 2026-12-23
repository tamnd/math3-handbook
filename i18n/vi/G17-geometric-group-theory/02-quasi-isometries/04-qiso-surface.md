---
title: "Các nhóm mặt"
source: content/G17-geometric-group-theory/02-quasi-isometries/04-qiso-surface.md
source_hash: "b6e065aa"
translator: agent
reviewed_by: ""
---

Mặt đóng định hướng được $M_g$ giống $g$ là một hình $4g$ cạnh có các cạnh được dán theo từng cặp (@prop:svk-surfaces). Với $g = 1$, các bản sao của một hình vuông lấp đầy mặt phẳng, bốn hình tại mỗi đỉnh. Với $g \geq 2$, tất cả $4g$ đỉnh trở thành một điểm, nên $4g$ bản sao phải gặp nhau tại một đỉnh. Mặt phẳng Euclid không có hình tám cạnh đều nào với các góc $\frac{\pi}{4}$. Mặt phẳng hyperbolic có một hình như vậy.

## Khoảng cách trong mặt phẳng hyperbolic

Cho $\mathbb{H}^2$ là nửa mặt phẳng trên với mêtric $\frac{dx^2 + dy^2}{y^2}$ và với $d(z, w)$ là cận dưới đúng của các độ dài của những đường cong trơn từng khúc từ $z$ đến $w$. Cho $\mathbb{D}$ là đĩa đơn vị mở.

::: proposition prop:qiso-hyperbolic (Khoảng cách, đĩa và định lý cosin)
1. Hai điểm bất kỳ của $\mathbb{H}^2$ được nối với nhau bởi một đoạn của một đường thẳng đứng hoặc một cung của một nửa đường tròn có tâm trên trục thực. Đoạn hay cung này là đường cong ngắn nhất giữa hai điểm đó. Không gian $\mathbb{H}^2$ là một không gian trắc địa riêng, và
$$ \cosh d(z, w) = 1 + \frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w} . $$ {#eq:qiso-half-plane}
2. Ánh xạ $z \mapsto \frac{z - i}{z + i}$ từ $\mathbb{H}^2$ đến $\mathbb{D}$ bảo toàn các góc và chuyển khoảng cách thành
$$ \cosh d(z, w) = 1 + \frac{2|z - w|^2}{(1 - |z|^2)(1 - |w|^2)} . $$ {#eq:qiso-disc}
Nói riêng, $d(0, w) = r$ khi và chỉ khi $|w| = \tanh \frac{r}{2}$.
3. Trong một tam giác với các cạnh $a, b, c$ và góc $\gamma$ đối diện với $c$,
$$ \cosh c = \cosh a \cosh b - \sinh a \sinh b \cos\gamma . $$ {#eq:qiso-cosine}
:::

::: proof
1. Một đường cong $x(t) + iy(t)$ từ $ia$ đến $ib$ có độ dài $\int \frac{\sqrt{x'^2 + y'^2}}{y} dt \geq \int \frac{|y'|}{y} dt \geq |\log \frac{b}{a}|$, và đẳng thức chỉ xảy ra nếu nó chạy trên đường thẳng đứng và không quay lại. Bây giờ cho $z, w$ là hai điểm bất kỳ. Nếu phần thực của chúng bằng nhau, ta tịnh tiến chúng đến trục ảo. Nếu không, ta lấy nửa đường tròn đi qua $z$ và $w$ có tâm trên trục thực, và tịnh tiến một đầu của nó đến $0$. Phép đẳng cự $z \mapsto \frac{z}{|z|^2}$ (@thm:ccs-hyperbolic-curvature) ánh xạ nửa đường tròn này đến một đường thẳng đứng, và ta tịnh tiến đường thẳng đó đến trục ảo.

Vế phải của @eq:qiso-half-plane không thay đổi qua các phép tịnh tiến. Nó cũng không thay đổi qua $z \mapsto \frac{z}{|z|^2}$, vì ánh xạ này chia $|z - w|$ cho $|z||w|$ và chia $\operatorname{Im} z$ cho $|z|^2$. Với $ia$ và $ib$, vế phải là $\frac{a^2 + b^2}{2ab} = \cosh \log \frac{b}{a}$. Điều này chứng minh công thức. Theo công thức đó, $d$ cho tôpô thông thường. Trên một hình cầu quanh $z$, đại lượng $|\log \frac{\operatorname{Im} w}{\operatorname{Im} z}|$ bị chặn, và do đó $|z - w|$ cũng bị chặn. Vậy một hình cầu đóng là một tập đóng bị chặn có khoảng cách dương đến trục thực, nên nó compact.

2. Đặt $z' = \frac{z - i}{z + i}$. Khi đó $1 - |z'|^2 = \frac{4 \operatorname{Im} z}{|z + i|^2}$ và $z' - w' = \frac{2i(z - w)}{(z + i)(w + i)}$. Hãy thay các biểu thức này vào vế phải của @eq:qiso-disc và so sánh với @eq:qiso-half-plane. Ánh xạ này có đạo hàm phức khác $0$, nên nó bảo toàn các góc. Với $z = 0$, ta được $\cosh d = \frac{1 + |w|^2}{1 - |w|^2}$, và giá trị này là $\cosh r$ khi $|w| = \tanh \frac{r}{2}$.

3. Các phép đẳng cự $z \mapsto \lambda z + t$ của $\mathbb{H}^2$ với $\lambda > 0$ đưa mỗi điểm đến $i$. Vậy ta có thể dùng $\mathbb{D}$ và đặt đỉnh có góc $\gamma$ tại $0$. Các phép quay quanh $0$ là các phép đẳng cự, và trục ảo của $\mathbb{H}^2$ biến thành một đường kính, nên các đường cong ngắn nhất từ $0$ là các bán kính. Hai đỉnh còn lại là $p$ và $s e^{i\gamma}$ với $p = \tanh \frac{a}{2}$ và $s = \tanh \frac{b}{2}$. Khi đó @eq:qiso-disc cho
$$ \cosh c = 1 + \frac{2(p^2 + s^2 - 2ps\cos\gamma)}{(1 - p^2)(1 - s^2)} = \frac{(1 + p^2)(1 + s^2) - 4ps\cos\gamma}{(1 - p^2)(1 - s^2)} . $$
Bây giờ hãy dùng $\cosh a = \frac{1 + p^2}{1 - p^2}$ và $\sinh a = \frac{2p}{1 - p^2}$, và tương tự cho $b$ và $s$.
:::

::: example ex:qiso-modular (Một tác động không cocompact)
Một ma trận với các hàng $(a, b)$ và $(c, d)$ trong $SL(2, \mathbb{Z})$ tác động lên $\mathbb{H}^2$ bởi $\gamma z = \frac{az + b}{cz + d}$. Theo @eq:qiso-half-plane, $2\cosh d(i, \gamma i) = a^2 + b^2 + c^2 + d^2$. Vậy tính chất 2 của @def:qiso-geometric-action đúng. Nhưng $\operatorname{Im} \gamma i = \frac{1}{c^2 + d^2} \leq 1$, nên với mỗi $r$, điểm $ie^r$ cách quỹ đạo của $i$ ít nhất $r$. Tính chất 3 không đúng, và @thm:qiso-svarc-milnor không cho kết luận nào. Thật ra $SL(2, \mathbb{Z})$ có một nhóm con tự do chỉ số hữu hạn (Chương 6), và nó không tựa đẳng cự với $\mathbb{H}^2$ (@exr:qiso-tree-plane).
:::

## Hình tám cạnh và các phép dời hình của nó

Một tam giác vuông với các cạnh góc vuông $a, b$, cạnh huyền $c$ và các góc $\alpha, \beta$ đối diện với $a, b$ thỏa mãn $\cosh c = \cosh a \cosh b$. Định lý cosin tại hai đỉnh còn lại cho $\cos\alpha = \frac{\cosh a \sinh b}{\sinh c}$ và $\cos\beta = \frac{\cosh b \sinh a}{\sinh c}$. Từ $1 - \cos^2\beta$ ta được $\sin\beta = \frac{\sinh b}{\sinh c}$. Do đó
$$ \cosh a = \frac{\cos\alpha}{\sin\beta} , \qquad \cosh c = \cot\alpha \cot\beta . $$ {#eq:qiso-right-triangle}

Lấy một tam giác vuông có hai cạnh góc vuông cùng độ dài $r$. Hai góc nhọn của nó bằng nhau, và theo @eq:qiso-right-triangle chúng là $\frac{\pi}{4g}$ nếu $\cosh r = \cot \frac{\pi}{4g}$. Một số $r > 0$ như vậy tồn tại khi $g \geq 2$. Đặt $8g$ bản sao của tam giác này quanh điểm $0$, mỗi bản sao là ảnh phản chiếu của bản sao kế tiếp. Chúng tạo thành một hình $4g$ cạnh đều $P$ với các góc $2 \cdot \frac{\pi}{4g} = \frac{\pi}{2g}$ (@fig:qiso-octagon).

Đánh số các cạnh là $0, 1, \dots, 4g - 1$ theo chiều dương, và cho $v_k$ là đỉnh giữa các cạnh $k - 1$ và $k$. Cạnh $j(k)$ là cạnh ghép với cạnh $k$, trong đó $j(k) = k + 2$ nếu $k$ có số dư $0$ hoặc $1$ theo modulo $4$, và $j(k) = k - 2$ nếu không. Cho $t_k$ là phép dời hình của $\mathbb{H}^2$ bảo toàn hướng và ánh xạ cạnh $j(k)$ đến cạnh $k$ với hai đầu theo thứ tự ngược lại. Nó ánh xạ $P$ đến đa giác ở phía bên kia của cạnh $k$. Khi đó $t_{j(k)} = t_k^{-1}$.

::: figure fig:qiso-octagon {fig=g17-qiso-octagon width=1.0}
Hình tám cạnh $P$ với $g = 2$ trong đĩa. (a) Một trong $16$ tam giác, với bán kính đường tròn nội tiếp $r = 1.5286$, bán kính đường tròn ngoại tiếp $R = 2.4485$ và các góc $\frac{\pi}{8}$. (b) Phép ghép cặp các cạnh. Phép dời hình $t_k$ ánh xạ cạnh ở gốc của một mũi tên đến cạnh $k$ ở ngọn của nó. Các cạnh cùng màu được ghép với nhau.
:::

::: theorem thm:qiso-octagon (Các nhóm mặt tác động lên mặt phẳng hyperbolic)
Cho $g \geq 2$, và cho $\Gamma$ là nhóm các phép đẳng cự của $\mathbb{H}^2$ sinh bởi $t_0, \dots, t_{4g-1}$.

1. Các đa giác $\gamma P$ với $\gamma \in \Gamma$ phủ $\mathbb{H}^2$, và hai đa giác khác nhau không có điểm trong chung.
2. Các hệ thức xác định của $\Gamma$ là $t_{j(k)} = t_k^{-1}$ và
$$ [t_0, t_1^{-1}] \, [t_4, t_5^{-1}] \cdots [t_{4g-4}, t_{4g-3}^{-1}] = 1 . $$ {#eq:qiso-surface-relation}
Vậy $\Gamma \cong \pi_1(M_g)$.
3. Nhóm $\Gamma$ tác động tự do và hình học lên $\mathbb{H}^2$, nên $\pi_1(M_g)$ tựa đẳng cự với $\mathbb{H}^2$.
:::

::: proof
*Hệ thức.* Ta đi một vòng quanh đỉnh $v_0$. Cạnh $k$ đi từ $v_k$ đến $v_{k+1}$, và $t_k$ ánh xạ $v_{j(k)+1}$ đến $v_k$. Giả sử ta đứng trong đa giác $\gamma P$ tại $\gamma v_k$ và đi qua cạnh $\gamma(\text{cạnh } k)$ của nó. Khi đó ta đến $\gamma t_k P$ và đứng tại đỉnh $\gamma t_k v_{j(k)+1}$ của nó. Cạnh tiếp theo ở đó là cạnh có số $j(k) + 1$. Bắt đầu từ $k = 0$, ta được các số $0, 3, 2, 1, 4, 7, 6, 5, 8, \dots$ và sau $4g$ bước lại được số $0$, nên mọi đỉnh đều xuất hiện. Tổng của $4g$ góc là $2\pi$. Vậy $t_0 t_3 t_2 t_1 t_4 t_7 t_6 t_5 \cdots$ cố định $v_0$ và hướng của cạnh $0$ tại đó, nên nó là $1$. Với $t_3 = t_1^{-1}$, $t_2 = t_0^{-1}$ và cứ thế tiếp tục, đây là @eq:qiso-surface-relation.

*Một không gian gồm các đa giác.* Cho $\hat\Gamma$ là nhóm trừu tượng với các phần tử sinh và hệ thức này, và cho $\rho \colon \hat\Gamma \to \Gamma$ là phép chiếu. Ta dán các bản sao $\{h\} \times P$, $h \in \hat\Gamma$, dọc theo các cạnh của chúng: điểm $(h, t_k x)$ được dán với $(h t_k, x)$ với mỗi $k$ và mỗi $x$ trong cạnh $j(k)$. Cho $X$ là không gian thương, với $\hat\Gamma$ tác động từ bên trái. Ánh xạ $\delta \colon X \to \mathbb{H}^2$, $\delta[h, x] = \rho(h)x$, được định nghĩa tốt và liên tục. Ta chứng tỏ rằng $\delta$ là một phép đồng phôi. Một điểm $[h, x]$ có một đại diện nếu $x$ là điểm trong của $P$, có hai đại diện nếu $x$ nằm bên trong một cạnh, và có $4g$ đại diện nếu $x$ là một đỉnh. Số cuối cùng đúng vì vòng đi quanh đỉnh khép kín trong $\hat\Gamma$. Không có hai đại diện nào có cùng thành phần thứ hai. Với $s$ nhỏ, cho $U_s[h, x]$ là tập mọi $[h', x'']$ sao cho $d(x', x'') < s$ với một đại diện $(h', x')$ nào đó của $[h, x]$. Tập này gồm một đĩa, hai nửa đĩa hoặc $4g$ hình quạt có tổng các góc bằng $2\pi$, được dán dọc theo các bán kính đúng như ảnh của chúng nằm trong $\mathbb{H}^2$. Vậy $U_s$ là tập mở, và $\delta$ ánh xạ nó một cách đồng phôi lên đĩa mở bán kính $s$ quanh $\delta[h, x]$.

Nhờ tác động của $\hat\Gamma$, việc $s$ phải nhỏ đến mức nào chỉ phụ thuộc vào $x \in P$. Với mỗi $x$, lấy một bán kính $s_x$ dùng được. Hữu hạn đĩa với các tâm $x_i$ và các bán kính $\frac12 s_{x_i}$ phủ tập compact $P$. Cho $\epsilon$ là số nhỏ nhất trong các bán kính này. Khi đó mỗi $\xi \in X$ có một lân cận mở $V_\xi$ mà $\delta$ ánh xạ một cách đồng phôi lên đĩa bán kính $\epsilon$ quanh $\delta(\xi)$.

Không gian $X$ là Hausdorff. Cho $\xi \neq \eta$. Nếu $\delta(\xi) \neq \delta(\eta)$, hãy lấy nghịch ảnh của hai đĩa rời nhau. Giả sử $\delta(\xi) = \delta(\eta)$ và tập mở $U_s(\xi) \cap U_s(\eta)$ khác rỗng. Khi đó tập này chứa một điểm $[h, z]$ với $z$ thuộc phần trong của $P$. Vậy $\xi = [h, x]$ và $\eta = [h, y]$ với $\rho(h)x = \rho(h)y$. Do đó $x = y$ và $\xi = \eta$, mâu thuẫn.

Ánh xạ $\delta$ là một ánh xạ phủ. Cùng với mỗi $\delta(\xi)$, ảnh của $\delta$ chứa đĩa bán kính $\epsilon$ quanh điểm đó, nên $\delta$ là toàn ánh. Cho $p \in \mathbb{H}^2$, và cho $E$ là đĩa bán kính $\frac{\epsilon}{2}$ quanh $p$. Với $\delta(\xi) = p$, cho $V'_\xi$ là phần của $V_\xi$ nằm trên $E$. Nếu $\delta(\eta) \in E$, thì đoạn từ $\delta(\eta)$ đến $p$ có một phép nâng trong $V_\eta$ bắt đầu tại $\eta$ và kết thúc tại một điểm $\xi$ nằm trên $p$. Trong một không gian Hausdorff, một đồng phôi địa phương có nhiều nhất một phép nâng của một đoạn với điểm đầu cho trước. Lý do là tập mà trên đó hai phép nâng trùng nhau vừa đóng vừa mở. Vậy $\eta \in V'_\xi$ với đúng điểm $\xi$ này và không với điểm nào khác. Nghịch ảnh của $E$ là hợp rời của các tập $V'_\xi$.

Không gian $X$ liên thông đường, vì các $t_k$ sinh ra $\hat\Gamma$, và $\mathbb{H}^2$ đơn liên. Vậy $\delta$ là đơn ánh, theo phép nâng các đồng luân (@thm:covr-homotopy-lifting).

*Kết luận.* Giả sử $\rho(h)$ cố định một điểm $\delta[h', x]$. Khi đó $[hh', x] = [h', x]$, nên $hh' = h'$ và $h = 1$. Vậy $\rho$ là một đẳng cấu và $\Gamma$ tác động tự do. Phần 1 và phần 2 suy ra từ đó, với phép trình bày của $\pi_1(M_g)$ trong @prop:svk-surfaces cho $a_i = t_{4i-4}$ và $b_i = t_{4i-3}^{-1}$. Với phần 3, tập compact $P$ gặp mỗi quỹ đạo. Cho $B$ là một hình cầu. Tập compact $\delta^{-1}(B)$ được phủ bởi hữu hạn tập trong các tập mở $U_s$, và mỗi tập này gặp không quá $4g$ đa giác. Vậy $B$ chỉ gặp hữu hạn đa giác, là các $\gamma P$ với $\gamma \in F$. Nếu $p$ và $\gamma p$ nằm trong $B$ và $p \in \gamma' P$, thì $\gamma'$ và $\gamma\gamma'$ thuộc $F$, nên chỉ có hữu hạn $\gamma$ như vậy. Bây giờ hãy dùng @thm:qiso-svarc-milnor.
:::

Không gian thương $\mathbb{H}^2 / \Gamma$ là $P$ với các cạnh được dán, nên nó là mặt $M_g$ với một mêtric có độ cong $-1$. @fig:qiso-tiling cho thấy cách lát và nhóm.

::: figure fig:qiso-tiling {fig=g17-qiso-tiling width=1.0}
(a) Hình tám cạnh $P$ và mọi $\gamma P$ với $\gamma$ có độ dài không quá $3$ theo tám phần tử sinh. (b) Tâm của các hình tám cạnh ứng với độ dài không quá $2$, với một cạnh giữa hai hình tám cạnh có một cạnh chung. Đây là một phần của đồ thị Cayley của $\pi_1(M_2)$.
:::

::: example ex:qiso-octagon-numbers (Các con số cho giống 2)
Ở đây $\cosh r = \cot \frac{\pi}{8} = 1 + \sqrt2$, nên $r = 1.5286$, và $\cosh R = \cot^2 \frac{\pi}{8} = 3 + 2\sqrt2$, nên $R = 2.4485$. Cạnh của $P$ là $2r = 3.0571$, và đây cũng là khoảng cách giữa tâm của hai hình kề nhau. Diện tích là $16$ tam giác nhân với $\pi - \frac{\pi}{2} - \frac{\pi}{8} - \frac{\pi}{8} = \frac{\pi}{4}$ (@prop:ccs-hyperbolic-area), tổng cộng là $4\pi = 12.5664$. Với giống $g$, diện tích là $4\pi(g - 1)$.
:::

## Tính quỹ đạo bằng một chương trình

Một chương trình có thể lưu một phép đẳng cự của $\mathbb{D}$ dưới dạng $z \mapsto \frac{Az + B}{\bar{B}z + \bar{A}}$ với $|A|^2 - |B|^2 = 1$, và nhân các ma trận.

::: algorithm alg:qiso-octagon (Ghép cặp các cạnh và quỹ đạo)
1. Đầu vào: giống $g$ và một độ dài từ $n$.
2. Đặt $\cosh r = \cot \frac{\pi}{4g}$. Với mỗi $k$, cho $t_k$ là phép quay góc $\pi - \frac{2\pi j(k)}{4g}$, rồi phép tịnh tiến một khoảng $2r$ dọc theo trục thực, rồi phép quay góc $\frac{2\pi k}{4g}$.
3. Bắt đầu với danh sách chỉ gồm phần tử đơn vị.
4. Lặp lại $n$ lần: nhân mỗi phần tử mới của danh sách với mỗi $t_k$ từ bên phải, và thêm vào các tích đưa $0$ đến một điểm mới.
5. Trả về danh sách cùng với các độ dài từ.
:::

Bước 4 so sánh các điểm, sai khác một dung sai nhỏ. Số phần tử có độ dài $0, 1, 2, 3, 4$ lần lượt là $1, 8, 56, 392, 2736$.

::: algorithm alg:qiso-constants (Nhân tử tốt nhất với một sai số cho trước)
1. Đầu vào: hữu hạn cặp khoảng cách $(a, b)$, với $a = d(x, x')$ và $b = d(f(x), f(x'))$, và một số $C \geq 0$.
2. Đặt $L = 1$.
3. Với mỗi cặp có $a > 0$, thay $L$ bằng số lớn nhất trong các số $L$, $\frac{b - C}{a}$ và $\frac{a}{b + C}$; nếu $b + C = 0$ với một cặp như vậy, thì không có $L$ nào dùng được: trả về $\infty$.
4. Trả về $L$.
:::

Với các độ dài từ $1$ đến $4$, các khoảng cách $d(0, \gamma 0)$ nằm giữa $3.0571$ và $12.2286$. Bất đẳng thức $d(0, \gamma 0) \leq 2r|\gamma|$ là đẳng thức với một số phần tử ở mỗi độ dài. @exr:qiso-orbit-constants tính các hằng số tốt nhất.

::: check chk:qiso-surface
1. Cho $\gamma = \frac{\pi}{2}$ trong @eq:qiso-cosine. Hãy so sánh $c$ với $a + b$ khi $a = b$ lớn.
2. Với $g = 3$, ta đi qua các cạnh quanh một đỉnh theo thứ tự nào?
3. Vì sao với mỗi $g$, cạnh của hình $4g$ cạnh đều có các góc $\frac{\pi}{2g}$ bằng hai lần bán kính đường tròn nội tiếp của nó?
:::

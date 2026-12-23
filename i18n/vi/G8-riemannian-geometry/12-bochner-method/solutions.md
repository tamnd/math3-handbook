---
title: "Lời giải"
source: content/G8-riemannian-geometry/12-bochner-method/solutions.md
source_hash: "cc0027da"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:boch-opening
1. Với $x^2 \, dy$, ta có $\delta\omega = -\partial_y(x^2) = 0$ và $\Delta_H\omega = -2 \, dy$. Với $x^2 \, dx$, ta có $\delta\omega = -2x$ và $\Delta_H\omega = -2 \, dx$. Cả hai cũng suy ra từ quy tắc rằng $\Delta_H$ tác động lên các hệ số như $-\Delta$.
2. Độ dài là $\sqrt2$, vì $dx \wedge dy$ và $dy \wedge dz$ trực chuẩn.
3. Chứng minh cần $\int_M \operatorname{div} X \, dV_g = 0$. Trên $\mathbb{R}$, lấy $\alpha = f$ và $\beta = dx$ với một hàm $f$ đi từ $0$ đến $1$. Khi đó $(df, dx) = 1$, nhưng $\delta \, dx = 0$.
:::

::: answer chk:boch-harmonic
1. Trong số chiều $1$, mỗi dạng đều đóng. Một dạng $u \, dx$ là đối đóng nếu giá trị $\frac{u}{a}$ của nó trên trường đơn vị là hằng. Vậy $\omega = \frac{a \, dx}{\int_0^1 a(s) \, ds}$, và dạng này có tích phân bằng $1$.
2. Có, vì $d$, $\nabla$ và các khung trực chuẩn được biến thành $d$, $\nabla$ và các khung trực chuẩn. Trong trường hợp thứ hai, $\varphi$ đồng luân với ánh xạ đồng nhất, nên $\varphi^*\omega$ và $\omega$ thuộc cùng một lớp. Theo @prop:boch-shortest, ta có $\varphi^*\omega = \omega$.
3. Nó được dùng cho đẳng thức $\sigma^*\tilde{\omega} = \tilde{\omega}$: cả hai dạng đều điều hòa và thuộc cùng một lớp.
:::

::: answer chk:boch-weitzenbock
1. Ta có $\nabla f = x$ và $\operatorname{Hess} f = g$. Vế trái là $\frac12 \Delta |x|^2 = n$. Ở vế phải, $|g|^2 = n$, hàm $\Delta f = n$ là hằng, và $\operatorname{Ric} = 0$.
2. Ta có $\operatorname{Ric} = -g$, nên $\Delta_H\omega = \nabla^*\nabla\omega - \omega$. Với một dạng điều hòa, $\nabla^*\nabla\omega = \omega$, nên nó không song song, trừ khi $\omega = 0$.
3. Trong @eq:boch-formula, vế trái bằng $0$. Vậy $0 = |\nabla\omega|^2 + \operatorname{Ric}(\omega^\sharp, \omega^\sharp)$, và cả hai số hạng đều bằng $0$. Ở đây $M$ không nhất thiết phải compact.
:::

::: answer chk:boch-bochner
1. Không. Vì $b_1(T^3) = 3 = n$, theo phần 3 của @thm:boch-bochner thì mêtric là phẳng.
2. Không. Với một $M$ compact, liên thông, định hướng được, có số chiều $3$ và $\operatorname{Ric} \ge 0$, số $b_1$ là $0$, $1$ hoặc $3$.
3. Tích phân của $\frac12 \Delta|\omega|^2$ không bằng $0$, và nó không nhất thiết phải tồn tại. Chẳng hạn, $x \, dy + y \, dx = d(xy)$ điều hòa và không song song.
:::

::: answer chk:boch-killing
1. Trường $X$ song song theo @thm:boch-killing, nên nó có độ dài không đổi $|X| \ne 0$ và không triệt tiêu ở đâu cả.
2. Bước hỏng là tích phân của $\frac12 \Delta|X|^2$, vì $\mathbb{H}^n$ không compact. Trên một thương compact, hàm $|X|^2$ sẽ đạt giá trị lớn nhất.
3. Không. Dòng của một tác động như vậy là dòng của một trường Killing $X \ne 0$. Nếu $X_p = 0$, thì $(\nabla X)_p \ne 0$ theo @prop:boch-killing-number. Một ánh xạ phản đối xứng khác $0$ của một mặt phẳng là khả nghịch với định thức dương. Vậy $p$ là một không điểm cô lập với chỉ số $1$. Tổng các chỉ số là $\ge 0$, nhưng $\chi(\Sigma_2) = -2$.
:::

::: answer chk:boch-eigenvalue
1. Trong @eq:boch-lichnerowicz, ta chia cho $n - 1$. Với $n = 1$, bất đẳng thức nói rằng $0 \ge 0$. Đường tròn bán kính $R$ có $\operatorname{Ric} = 0$ và $\lambda_1 = 1/R^2$, và số này có thể là một số dương bất kỳ.
2. Chỉ cần xét các tích của những hàm trên hai nhân tử, theo @lem:boch-spectrum. Các trị riêng là $\frac{m^2}{R^2} + l(l+1)$, nên $\lambda_1 = \min(\frac{1}{R^2}, 2)$, và số này tiến về $0$ khi $R \to \infty$. Độ cong Ricci bằng $0$ theo hướng của đường tròn, nên không có $k > 0$ nào được phép.
3. Đó là các hàm $f(x) = \langle a, x \rangle$ với $a \in \mathbb{R}^{n+1}$. Thật vậy, $f$ thỏa mãn $u'' = -u$ dọc theo mỗi đường trắc địa xuất phát từ một điểm $p$. Vậy nó được xác định bởi $f(p)$ và $df_p$, và không gian nghiệm có số chiều không quá $n + 1$.
:::

::: answer chk:boch-forms
1. Số hạng này bằng $0$. Một ánh xạ phản đối xứng $\Xi$ có vết $0$, nên $\Xi\omega = 0$ với mỗi $n$-dạng $\omega$.
2. Lấy các vectơ đơn vị $e_1, e_2$ của nhân tử thứ nhất và $e_3, e_4$ của nhân tử thứ hai. Khi đó $\hat{R}$ là $1$ trên $e_1 \wedge e_2$ và $e_3 \wedge e_4$, và là $0$ trên phần bù trực giao của chúng. Vậy $\hat{R} \ge 0$, và một dạng điều hòa thì song song và thỏa mãn $(e_1 \wedge e_2)\omega = (e_3 \wedge e_4)\omega = 0$. Chỉ $a \, e^1 \wedge e^2 + b \, e^3 \wedge e^4$ có tính chất này. Vậy các $2$-dạng điều hòa là $a \, \omega_1 + b \, \omega_2$ với các dạng diện tích $\omega_1, \omega_2$ của hai nhân tử và các hằng số $a, b$. Số chiều là $2$, còn cận là $\binom42 = 6$.
3. Không. Dạng $d\theta$ của đường tròn đóng và không khớp, nên $b_1 \ne 0$.
:::

::: answer chk:boch-computing
1. Ta có $u' = -\frac{\sinh t}{\cosh^2 t}$ và $u'' = \frac{1}{\cosh t} - \frac{2}{\cosh^3 t} = \big( 1 - \frac{2}{\cosh^2 t} \big) u$. Đây là $(m^2 - \lambda A^2) u$ với $m = 1$ và $\lambda = 2$.
2. Đó là $u = \tanh t$, tức độ cao $z$. Đạo hàm cấp hai của nó là $-\frac{2 \tanh t}{\cosh^2 t} = -2A^2u$.
3. Chỉ khi $a = b = 0$. Tích phân của $\omega_0 + df$ trên một đường ngang khép kín là $a$, và trên một đường dọc khép kín là $b$.
:::

## Bài tập

::: solution exr:boch-divergence
Theo @eq:boch-codifferential và @eq:boch-nabla-form, ta có $\delta\omega = -\sum_i (\nabla_{e_i}\omega)(e_i)$. Vì $\nabla g = 0$, ta có $(\nabla_Y \omega)(Z) = \langle \nabla_Y X, Z \rangle$. Vậy $\delta\omega = -\sum_i \langle \nabla_{e_i} X, e_i \rangle = -\operatorname{div} X$. Trong một bản đồ, $X^i = \sum_j g^{ij}\omega_j$, và theo @prop:lcc-divergence ta có
$$ \delta\omega = -\frac{1}{\sqrt{\det g}} \sum_{i,j} \partial_i \big( \sqrt{\det g} \; g^{ij} \omega_j \big) . $$
:::

::: solution exr:boch-circle-sphere
Độ cong Ricci bằng $0$ theo hướng của đường tròn và bằng $1$ trên mặt cầu, còn các số hạng hỗn hợp bằng $0$. Vậy $\operatorname{Ric} \ge 0$. Theo chứng minh của @thm:boch-bochner, một $1$-dạng điều hòa $\omega$ là song song, và $\operatorname{Ric}(\omega^\sharp, \omega^\sharp) = 0$. Vậy $\omega^\sharp$ tiếp xúc với đường tròn tại mỗi điểm, và $\omega = c \, d\theta$. Độ dài của nó không đổi, nên $c$ là hằng. Ngược lại, $d\theta$ song song, do đó điều hòa. Các $1$-dạng điều hòa là các dạng $c \, d\theta$, $c \in \mathbb{R}$.
:::

::: solution exr:boch-sphere-radius
Ta có $K = \frac{1}{r^2}$, nên $\operatorname{Ric} = \frac{n-1}{r^2} g$ và $k = \frac{1}{r^2}$. Cận là $\frac{n}{r^2}$. Nếu mêtric được nhân với $r^2$, thì $\Delta$ được nhân với $r^{-2}$. Vậy theo @ex:boch-sphere-spectrum, $\lambda_1 = \frac{n}{r^2}$, và cận đạt được.
:::

::: solution exr:boch-flat-killing
Ở đây $\operatorname{Ric} = 0$. Theo @thm:boch-killing, mỗi trường Killing là song song, nên trường nâng của nó lên $\mathbb{R}^n$ là hằng. Ngược lại, mỗi trường hằng chuyển được xuống xuyến và song song, do đó là một trường Killing. Vậy không gian này có số chiều $n$. Số này bằng $\frac12 n(n+1)$ chỉ khi $n = 1$.
:::

::: solution exr:boch-star
Trên các $k$-dạng, $\star\star = (-1)^{k(n-k)}$. Áp dụng $\star$ vào @eq:boch-star. Dạng $d\star\omega$ có bậc $n - k + 1$, nên
$$ \star\delta\omega = (-1)^{n(k+1)+1+(n-k+1)(k-1)} \, d\star\omega = (-1)^k \, d\star\omega . $$
Thật vậy, $(n-k+1)(k-1) = n(k-1) - (k-1)^2$, và số mũ là $2nk + 1 - (k-1)^2$, cùng tính chẵn lẻ với $k$. Đặt $\star\omega$ vào chỗ của $\omega$ trong @eq:boch-star. Bậc là $n - k$, và
$$ \delta\star\omega = (-1)^{n(n-k+1)+1+k(n-k)} \star d\omega = (-1)^{k+1} \star d\omega . $$
Ở đây số mũ là $n(n+1) + 1 - k^2$. Theo hai quy tắc này, $\star \, d\delta\omega = (-1)^{k} \, \delta\star\delta\omega = \delta d\star\omega$, vì $\delta\omega$ có bậc $k - 1$. Cũng như vậy, $\star \, \delta d\omega = (-1)^{k+1} \, d \star d\omega = d\delta\star\omega$. Cộng lại, ta được $\star\Delta_H = \Delta_H\star$.

Vậy $\star$ là một đẳng cấu từ $\mathcal{H}^k(M)$ lên $\mathcal{H}^{n-k}(M)$. Với $M$ compact, hai số chiều bằng nhau, và $b_k = b_{n-k}$ theo @thm:boch-hodge.
:::

::: solution exr:boch-product-tori
Gọi $x^i$ là các tọa độ phẳng của $S$ và $y^j$ là các tọa độ phẳng của $T$. Tích $S \times T$ là một xuyến phẳng với các tọa độ $(x, y)$. Theo @ex:boch-torus, các $k$-dạng điều hòa là các tổng với hệ số hằng của các dạng $dx^I \wedge dy^J$ với $|I| + |J| = k$. Dạng $dx^I$ điều hòa trên $S$, và $dy^J$ điều hòa trên $T$. Đếm các dạng này, ta được
$$ b_k(S \times T) = \sum_{i=0}^{k} b_i(S) \, b_{k-i}(T) . $$
:::

::: solution exr:boch-normal
Viết $f_i = \partial_i f$ và tương tự cho các đạo hàm khác, và tính tại $p$. Vì $\partial_l g^{ij} = 0$ tại $p$, với mỗi hàm $h$ ta có $\Delta h = \sum_l \partial_l^2 h$ tại đó. Vậy
$$ \tfrac12 \Delta |\nabla f|^2 = \tfrac12 \sum_l \partial_l^2 \Big( \sum_{i,m} g^{im} f_i f_m \Big) = \sum_{i,l} f_{il}^2 + \sum_{i,l} f_i f_{ill} + \tfrac12 \sum_{i,m,l} (\partial_l^2 g^{im}) f_i f_m . $$
Tổng thứ nhất là $|\operatorname{Hess} f|^2$. Từ $\Delta f = \sum g^{lm} \big( f_{lm} - \sum_k \Gamma^k_{lm} f_k \big)$, ta được $\partial_i \Delta f = \sum_l f_{lli} - \sum_{l,m} (\partial_i \Gamma^m_{ll}) f_m$. Vậy
$$ \tfrac12 \Delta |\nabla f|^2 = |\operatorname{Hess} f|^2 + \langle \nabla f, \nabla \Delta f \rangle + \sum_{i,m} f_i f_m \sum_l \Big( \tfrac12 \partial_l^2 g^{im} + \partial_i \Gamma^m_{ll} \Big) . $$
Tại $p$, ta có $\partial_l^2 g^{im} = -\partial_l^2 g_{im}$ và $\partial_i \Gamma^m_{ll} = \partial_i\partial_l g_{lm} - \frac12 \partial_i\partial_m g_{ll}$. Lấy trung bình của dấu ngoặc cuối và dấu ngoặc sau khi hoán đổi $i$ và $m$. Kết quả là
$$ -\tfrac12 \sum_l \big( \partial_l^2 g_{im} + \partial_i\partial_m g_{ll} - \partial_i\partial_l g_{lm} - \partial_m\partial_l g_{li} \big) = \operatorname{Ric}_{im} , $$
vì $\operatorname{Ric}_{im} = \sum_l (\partial_l \Gamma^l_{im} - \partial_i \Gamma^l_{lm})$ tại $p$, nơi các tích của hai $\Gamma$ bằng $0$.
:::

::: solution exr:boch-bi-invariant
Cho $\omega$ là một $k$-dạng song bất biến. Vì $\nu(ax) = \nu(x) a^{-1}$, ánh xạ $\nu$ hoán đổi các phép tịnh tiến trái và các phép tịnh tiến phải. Vậy $\nu^*\omega$ cũng song bất biến. Đạo hàm của $\nu$ tại $1$ là $-1$, nên $\nu^*\omega = (-1)^k\omega$ tại $1$, và do tính bất biến thì ở khắp nơi.

Dạng $d\omega$ là song bất biến với bậc $k + 1$. Vậy $(-1)^{k+1} d\omega = \nu^* d\omega = d\nu^*\omega = (-1)^k d\omega$, và $d\omega = 0$.

Các phép tịnh tiến là phép đẳng cự. Ánh xạ $\nu$ cũng vậy, vì $\nu(ax) = \nu(x)a^{-1}$ đưa khẳng định về điểm $1$, nơi đạo hàm là $-1$. Các phép đẳng cự giao hoán với $\delta$. Vậy $\delta\omega$ là song bất biến với bậc $k - 1$, và cùng phép tính đó cho $\delta\omega = 0$. Do đó $\omega$ điều hòa.
:::

::: solution exr:boch-parallel
Nếu $\nabla\omega = 0$, thì $d\omega = 0$ theo @lem:boch-d và $\delta\omega = 0$ theo định nghĩa. Vậy $\Delta_H\omega = 0$.

Trên $\mathbb{R}^2$, lấy $x \, dy + y \, dx = d(xy)$. Dạng này đóng và đối đóng, và các hệ số của nó không phải là hằng.

Trên $\Sigma_2$ với một mêtric bất kỳ, $b_1 = 4$. Vậy theo @thm:boch-hodge, có một $1$-dạng điều hòa $\omega \ne 0$. Theo Mục 12.1, nó có một không điểm. Một dạng song song có không điểm thì bằng $0$, nên $\omega$ không song song.
:::

::: solution exr:boch-low-dimension
1. Có $n - 1$ dạng bậc $1$ điều hòa và độc lập, và chúng song song. Vậy có $n - 1$ trường song song $Z_i$, trực chuẩn tại mỗi điểm. Gọi $e$ là một vectơ đơn vị trực giao với chúng tại một điểm. Khi đó $R(x, y)Z_i = 0$, do đó $\langle R(x, y)e, Z_i \rangle = 0$, và $\langle R(x, y)e, e \rangle = 0$. Vậy $R = 0$. Giả sử $M$ định hướng được. Khi đó, áp dụng toán tử sao cho tích của $n - 1$ dạng này, ta sẽ được thêm một $1$-dạng song song trực giao với chúng. Điều này sẽ cho $b_1 = n$. Vậy $M$ không định hướng được. Với $n = 2$, đó là một chai Klein theo @prop:scc-flat-surfaces, và $b_1 = 1$ là đúng theo @exr:drc-klein. Với $n = 3$, lấy $K \times S^1$ với mêtric tích. Các dạng $dx$ của chai Klein và $d\theta$ song song, nên $b_1 \ge 2$. Đa tạp này không định hướng được, nên nó không phải là xuyến phẳng và $b_1 = 2$.

2. Áp dụng @thm:rcur-gauss-bonnet cho $M$ hoặc cho phủ định hướng của nó, ta được $\chi(M) \ge 0$. Theo @thm:cw-classification, $M$ là $S^2$, $\mathbb{R}P^2$, mặt xuyến hoặc chai Klein. Các số Betti $b_1$ của chúng là $0, 0, 2, 1$. Vậy $S^2$ và $\mathbb{R}P^2$ xuất hiện, và chúng thật sự xuất hiện với các mêtric tròn của chúng.

3. Cho $\omega$ là một dạng điều hòa có độ dài $1$, và $X = \omega^\sharp$. Các tích phân của $\omega$ trên các vòng kín tạo thành một nhóm con $P$ của $\mathbb{R}$. Nhóm $\pi_1(M)$ hữu hạn sinh và $b_1(M) = 1$. Vậy mọi đồng cấu $\pi_1(M) \to \mathbb{R}$ là bội của một đồng cấu có ảnh $\mathbb{Z}$. Do đó $P = c\mathbb{Z}$, và $c > 0$, vì $\omega$ không khớp: một hàm trên một đa tạp compact có một điểm tới hạn. Vậy $h(x) = \int_p^x \omega$ là một ánh xạ $h \colon M \to \mathbb{R}/c\mathbb{Z}$ với $dh = \omega$.

    Trường $X$ song song, nên dòng $\varphi_t$ của nó gồm các phép đẳng cự, và $h(\varphi_t(x)) = h(x) + t$. Đặt $F = h^{-1}(0)$. Đây là một mặt compact, trực giao với $X$. Ánh xạ $\Phi \colon \mathbb{R} \times F \to M$, $\Phi(t, x) = \varphi_t(x)$, là toàn ánh. Nó là một phép đẳng cự địa phương đối với mêtric tích, vì $X$ là một trường đơn vị trực giao với mọi $\varphi_t(F)$. Ta có $\Phi(t, x) = \Phi(t', x')$ khi và chỉ khi $t' = t + mc$ và $x' = \varphi_{-mc}(x)$ với một số nguyên $m$. Vậy $M$ là thương theo $(t, x) \mapsto (t + c, \varphi(x))$ với $\varphi = \varphi_{-c}|_F$. Nếu $F$ có $m > 1$ thành phần, thì $\varphi$ sẽ hoán vị chúng theo một chu trình, vì $M$ liên thông. Khi đó mỗi vòng kín sẽ có tích phân thuộc $mc\mathbb{Z}$, mâu thuẫn với $P = c\mathbb{Z}$. Vậy $F$ liên thông.

    Độ cong Ricci của tích là $K$ nhân với mêtric của $F$ trên $TF$, nên $K \ge 0$. Vậy $F$ là $S^2$, $\mathbb{R}P^2$, một xuyến phẳng hoặc một chai Klein phẳng, theo phần 2 và @thm:rcur-gauss-bonnet. Cả bốn đều xuất hiện. Với $S^2$ và $\mathbb{R}P^2$, lấy $S^1 \times F$. Một $1$-dạng điều hòa trên $M$ là $a \, dt$ cộng với một dạng song song của $F$ được $\varphi$ bảo toàn. Vậy với một $F$ phẳng, ta cần một $\varphi$ không bảo toàn $1$-dạng song song nào của $F$ ngoài dạng $0$. Với $\mathbb{R}^2/\mathbb{Z}^2$, lấy $\varphi(x) = -x$. Với chai Klein $K_{a,b}$, lấy $\varphi(x, y) = (-x, y)$. Ánh xạ này thỏa mãn $\varphi\alpha\varphi^{-1} = \alpha^{-1}$ và $\varphi\beta\varphi^{-1} = \beta$, và nó biến dạng song song $dx$ thành $-dx$.

    Nếu hai phép đẳng cự $\varphi$ có thể nối với nhau bằng một họ trơn các phép đẳng cự $\varphi_s$, thì hai thương vi phôi với nhau. Để thấy điều này, hãy thay đổi $\varphi$ dọc theo trục $t$ từ phép này sang phép kia. Nhóm đẳng cự $O(3)$ của $S^2$ tròn có hai thành phần. Chúng cho $S^1 \times S^2$ và một đa tạp không định hướng được, với $\varphi(x) = -x$. Nhóm đẳng cự của $\mathbb{R}P^2$ tròn là $O(3)/\{1, -1\} \cong SO(3)$, và nhóm này liên thông. Vậy ở đây $M$ vi phôi với $S^1 \times \mathbb{R}P^2$.
:::

::: solution exr:boch-torus-group
Gọi $G$ là thành phần đơn vị của $\operatorname{Iso}(M)$. Theo @thm:hori-myers-steenrod và Mục 6.8, $\operatorname{Iso}(M)$ là một nhóm Lie, và nó compact theo @prop:hori-isometry-compact. Các nhóm con một tham số của nó là dòng của các trường Killing. Theo @thm:boch-killing, các trường này song song. Với các trường song song, $[X, Y] = \nabla_X Y - \nabla_Y X = 0$, nên các dòng của chúng giao hoán. Nhóm liên thông $G$ được sinh bởi các nhóm con một tham số của nó, nên nó giao hoán. Một nhóm Lie giao hoán compact liên thông là $\mathbb{R}^d/L$ với một dàn $L$: ánh xạ mũ $\mathbb{R}^d \to G$ là một đồng cấu, nó là toàn ánh, và hạt nhân của nó rời rạc. Vậy $G$ là một xuyến. Số chiều $d$ của nó không quá số chiều của không gian các trường song song, và số chiều này không quá $n$.
:::

::: solution exr:boch-gradient-sum
1. Các hàm này là $f(x) = \langle a, x \rangle$, và $\operatorname{Hess} f = -fg$. Đạo hàm của $C$ theo hướng $Y$ là $2\operatorname{Hess} f(\nabla f, Y) + 2f \, Yf = 0$. Thật ra $C = |a|^2$, vì $\nabla f$ là phần của $a$ trực giao với $x$.

2. Nếu $C$ là hằng, thì $\operatorname{Hess} f(\nabla f, Y) = -f \, Yf$ với mọi $Y$. Vậy ở những nơi $\nabla f \ne 0$, vectơ $\nabla f$ là một vectơ riêng của $\operatorname{Hess} f$ với trị riêng $-f$. Vết là $-\lambda f$, nên trị riêng kia là $(1 - \lambda)f$. Do đó $|\operatorname{Hess} f|^2 = f^2 + (1 - \lambda)^2 f^2$. Vế trái của @eq:boch-functions là $\frac12 \Delta (C - f^2) = -|\nabla f|^2 + \lambda f^2$. Vậy
$$ (K - \lambda + 1) \, |\nabla f|^2 = (\lambda - 1)(2 - \lambda) \, f^2 . $$
    Các điểm với $\nabla f \ne 0$ là trù mật. Thật vậy, trên một tập mở mà $f$ là hằng, $\lambda f = -\Delta f = 0$, nên $f = 0$ và $C = 0$ tại đó, nhưng $C \ge \max f^2 > 0$. Bây giờ, $|\nabla f|$ bằng $0$ tại một điểm mà $f^2$ đạt giá trị lớn nhất. Cho các điểm với $\nabla f \ne 0$ tiến về điểm đó. Vế trái tiến về $0$, vì $K$ bị chặn, còn $f^2$ tiến về $\max f^2 > 0$. Vậy $\lambda = 1$ hoặc $\lambda = 2$. Khi đó vế phải bằng $0$ khắp nơi, và $K = \lambda - 1$ trên một tập trù mật, do đó trên cả $M$.

3. Theo @ex:rcur-spheroid, $K = c^2$ tại các cực và $K = \frac{1}{c^2}$ trên xích đạo. Với $c \ne 1$, hai số này khác nhau, nên $K$ không phải là hằng. Theo phần 2, $C$ không phải là hằng với bất kỳ hàm riêng nào.
:::

::: solution exr:boch-dual-lattice
Với $\xi \in \Lambda^*$, các hàm $\cos 2\pi\langle \xi, x \rangle$ và $\sin 2\pi\langle \xi, x \rangle$ là các hàm trên $T$, và $-\Delta f = 4\pi^2|\xi|^2 f$ với cả hai. Theo các công thức cộng, các tổng hữu hạn của chúng tạo thành một đại số, và đại số này chứa $1$. Nó tách các điểm của $T$: nếu $\langle \xi, x - y \rangle \in \mathbb{Z}$ với mọi $\xi$ trong một cơ sở của $\Lambda^*$, thì $x - y \in \Lambda$. Theo @thm:sw-stone-weierstrass, đại số này trù mật trong $C(T)$. Theo @lem:boch-spectrum, danh sách các trị riêng là đầy đủ, và $\lambda_1 = 4\pi^2 \min_{\xi \ne 0}|\xi|^2$.

Với $a \ge 1$, gọi $\Lambda$ là dàn với cơ sở $a e_1, \frac{1}{a} e_2, e_3, \dots, e_n$. Xuyến của nó phẳng và có thể tích $1$. Vectơ $\frac{1}{a} e_1$ thuộc $\Lambda^*$. Vậy $\lambda_1 \le \frac{4\pi^2}{a^2}$, và số này tiến về $0$ khi $a \to \infty$.
:::

::: solution exr:boch-einstein-three
1. Trong một khung trực chuẩn, đặt $a_{ij} = \langle \nabla_{e_i} X, e_j \rangle$. Khi đó $\mathcal{L}_X g$ có các phần tử $a_{ij} + a_{ji}$, và $d\omega$ có các phần tử $a_{ij} - a_{ji}$. Vậy
$$ |\mathcal{L}_X g|^2 = 2\sum_{i,j} a_{ij}^2 + 2\sum_{i,j} a_{ij}a_{ji} , \qquad |d\omega|^2 = \sum_{i<j} (a_{ij} - a_{ji})^2 = \sum_{i,j} a_{ij}^2 - \sum_{i,j} a_{ij}a_{ji} . $$
    Do đó $\frac12 |\mathcal{L}_X g|^2 = 2|\nabla X|^2 - |d\omega|^2$. Theo @thm:boch-weitzenbock và @prop:boch-rough, ta có $\int_M |\nabla X|^2 \, dV_g = (\Delta_H\omega, \omega) - \int_M \operatorname{Ric}(X, X) \, dV_g$. Vì $\delta\omega = 0$, @eq:boch-energy cho $\|d\omega\|^2 = (\Delta_H\omega, \omega)$. Kết hợp hai đẳng thức, ta được công thức.

2. Nếu $\Delta_H\omega = 4\omega$, thì vế phải là $4\|\omega\|^2 - 4\|\omega\|^2 = 0$. Vậy $\mathcal{L}_X g = 0$, và $X$ là một trường Killing. Ngược lại, với một trường Killing, @lem:boch-killing cho $\nabla^*\nabla\omega = \operatorname{Ric}(\omega) = 2\omega$. Vậy $\Delta_H\omega = 2\omega + 2\omega = 4\omega$.

3. Các trường Killing của $S^3$ tạo thành một không gian có số chiều $6$. Theo @prop:boch-killing-number, số chiều không lớn hơn, và các ma trận phản đối xứng cỡ $4$ cho đủ chừng ấy trường. Các dạng của @ex:boch-groups là $3$ trong số đó.
:::

::: solution exr:boch-maximum
1. Đặt $\omega = X^\flat$, tức $1$-dạng với $\omega^\sharp = X$. Nó đóng vì $\nabla X$ đối xứng, và đối đóng vì $\operatorname{div} X = 0$. Vậy @eq:boch-formula nói rằng $\frac12 \Delta|X|^2 = |\nabla X|^2 + \operatorname{Ric}(X, X)$. Tại một điểm mà $|X|^2$ đạt giá trị lớn nhất, vế trái là $\le 0$. Vậy $\operatorname{Ric}(X, X) \le 0$ tại đó, và $X = 0$ tại điểm này. Giá trị lớn nhất của $|X|^2$ là $0$.

2. Một trường với $\nabla X$ phản đối xứng là một trường Killing. Theo @eq:boch-killing, ta có $\frac12 \Delta|X|^2 = |\nabla X|^2 - \operatorname{Ric}(X, X)$. Tại một điểm mà $|X|^2$ đạt giá trị lớn nhất, đại lượng này là $\le 0$, nên $\operatorname{Ric}(X, X) \ge 0$, và lại có $X = 0$ tại đó.

3. Nếu chỉ có $\operatorname{Ric} \ge 0$, thì tại điểm đạt giá trị lớn nhất ta được $\nabla X = 0$ và $\operatorname{Ric}(X, X) = 0$ chỉ tại một điểm này, không phải ở khắp nơi. Vậy lập luận này không cho kết luận rằng $X$ song song, cũng không cho $b_1 \le n$. Nó cũng không cho trường hợp dấu ngặt chỉ tại một điểm, vì giá trị lớn nhất có thể đạt được ở một điểm khác. Điều tương tự đúng với $\operatorname{Ric} \le 0$. Tích phân thì nhìn thấy mọi điểm cùng một lúc. Việc so sánh với bài báo là phần của bạn.
:::

::: solution exr:boch-lowest
1. Mở rộng $\Xi$ lên các $k$-dạng phức. Nó phản đối xứng, nên $i\Xi$ đối xứng đối với tích trong phức, và ta cần các trị riêng của nó. Với $|\Xi| = 1$, ta có $\sum_j \mu_j^2 = 1$. Trên các $1$-dạng, $\Xi$ có các vectơ riêng $e^{2j-1} \pm i e^{2j}$ với các trị riêng $\pm i\mu_j$ theo một thứ tự nào đó, và trị riêng $0$ trên $e^n$ khi $n$ lẻ. Các tích của $k$ dạng trong số các $1$-dạng này lập thành một cơ sở của các $k$-dạng phức, và chúng là các vectơ riêng. Nếu một tích chứa cả hai vectơ ứng với cùng một $j$, thì hai trị riêng của chúng triệt tiêu nhau. Vậy mỗi trị riêng của $i\Xi$ trên các $k$-dạng là $\sum_{j \in S} \pm \mu_j$ với một tập $S$ có không quá $k$ phần tử. Theo bất đẳng thức Cauchy-Schwarz, bình phương của nó không quá $k \sum_j \mu_j^2 = k$.

2. Giả sử $\omega \ne 0$ tại điểm đang xét, và đặt $a_\alpha = |\Xi_\alpha\omega|^2/|\omega|^2$ theo ký hiệu của @prop:boch-forms, với $\rho_\alpha$ là trị riêng của $\Xi_\alpha$. Khi đó $0 \le a_\alpha \le k$ theo phần 1, và $\sum_\alpha a_\alpha = k(n-k)$ theo @eq:boch-sphere-term. Đặt $m = n - k$. Với $\alpha > m$, ta có $\rho_\alpha \ge \rho_m$, và $\sum_{\alpha > m} a_\alpha = \sum_{\alpha \le m} (k - a_\alpha)$. Vậy
$$ \sum_\alpha \rho_\alpha a_\alpha \ge \sum_{\alpha \le m} \rho_\alpha a_\alpha + \rho_m \sum_{\alpha \le m} (k - a_\alpha) \ge \sum_{\alpha \le m} \rho_\alpha a_\alpha + \sum_{\alpha \le m} \rho_\alpha (k - a_\alpha) = k \sum_{\alpha \le m} \rho_\alpha . $$
    Bây giờ, giả sử tổng của $n - k$ trị riêng nhỏ nhất dương tại mọi điểm, và cho $\omega$ là một $k$-dạng điều hòa. Theo @prop:boch-forms và @prop:boch-rough, ta có $\int_M |\nabla\omega|^2 \, dV_g + \int_M \langle \mathcal{R}(\omega), \omega \rangle \, dV_g = 0$. Cả hai hàm dưới dấu tích phân đều $\ge 0$, nên hàm thứ hai bằng $0$, và $\omega = 0$. Theo @thm:boch-hodge, ta có $b_k(M) = 0$. Bước này dùng phần chỉ được phát biểu của định lý đó.

3. Theo @ex:boch-cpn, các trị riêng là $0, 0, 2, 2, 2, 6$. Với $k = 1$, tổng của ba trị riêng nhỏ nhất là $2 > 0$, nên $b_1 = 0$, và điều này đúng. Với $k = 2$, tổng của hai trị riêng nhỏ nhất là $0$, và định lý không nói gì. Thật ra $b_2 \ge 1$.
:::

::: solution exr:boch-spheroids
Hàm `TestSpheroids` trong `examples/G8/bochner` tính cả hai phần.

1. Các số với $c = 0.5$, $1$ và $2$ nằm trong bảng của Mục 12.8. Với $c = 0.9$, trị riêng thứ hai cho $m = 0$ là $2.2589$ và trị riêng thứ nhất cho $m = 1$ là $2.0856$. Vậy $\lambda_1 = 2.0856$ và $nk = 1.62$. Với $c = 1.1$, hai số này là $1.7771$ và $1.9250$, nên $\lambda_1 = 1.7771$ và $nk = 1.6529$. Với $c < 1$, tần số là $m = 1$, và với $c > 1$, tần số là $m = 0$. Hướng dài cho trị riêng nhỏ nhất. Với $c = 1$, cả hai trùng nhau.

2. Ta cần một bước nhỏ hơn, vì ở gần xích đạo $s$ thay đổi khoảng $\frac{h}{c}$ trong một bước. Với $h = 0.004$ cho $c = 0.2$ và $h = 0.002$ cho hai giá trị còn lại, ta được $\lambda_1 = 3.1215$, $3.2962$ và $3.3602$. Tần số là $1$. Các số này có vẻ tiến về $3.38996$. Các hiệu là $0.268$, $0.094$ và $0.030$. Trên đĩa phẳng có hai mặt, một hàm riêng giống nhau trên cả hai mặt thỏa mãn điều kiện trên biên.
:::

::: solution exr:boch-lean
Theo định lý Pythagoras, $\|h + e\|^2 = \|h\|^2 + \|e\|^2$. Sau đó so sánh bình phương của hai số $\ge 0$.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (h e : V)
    (he : inner ℝ h e = 0) : ‖h‖ ≤ ‖h + e‖ := by
  have key : ‖h + e‖ ^ 2 = ‖h‖ ^ 2 + ‖e‖ ^ 2 := by
    rw [norm_add_sq_real, he]
    ring
  nlinarith [norm_nonneg h, norm_nonneg (h + e), sq_nonneg ‖e‖]
```
:::

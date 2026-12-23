---
title: "Lời giải"
source: content/N16-ergodic-theory/07-spectral-theory/solutions.md
source_hash: "63025e5c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kpm-opening
1. Ta có $s_{k+n}s_k = (-1)^n$, nên $\gamma(n) = (-1)^n$. Độ đo này là khối lượng điểm tại $\frac12$.
2. Các số $8, \dots, 15$ có $1, 2, 2, 3, 2, 3, 3, 4$ chữ số một trong cơ số $2$. Các số hạng là $-1, 1, 1, -1, 1, -1, -1, 1$.
3. Không. Lấy các khối gồm các số hạng bằng nhau, có độ dài $1, 2, 3, \dots$ và có dấu luân phiên. Tỉ lệ các vị trí có $s_{k+1} \ne s_k$ dần tới $0$, nên $\gamma(1) = 1$.
:::

::: answer chk:kpm-koopman
1. Vì $\frac34 = -\frac14$ trong $\mathbb{T}$. Ánh xạ $\varphi(x) = -x$ là một đẳng cấu.
2. Không. Cả hai hệ có các trị riêng $1, i, -1, -i$. Với đường tròn, các hàm riêng của trị riêng $1$ gồm mọi $e_{4k}$, nên không gian này có số chiều vô hạn. Trên bốn điểm nó có số chiều $1$.
3. Tính chất thứ nhất là một tính chất phổ, vì $W U_S W^{-1}$ là unita nếu $U_S$ là unita. Với các không gian chuẩn, $T$ khả nghịch sai khác các tập không khi và chỉ khi $U_T$ là unita (@prop:mps-koopman), nên ở đó tính chất thứ hai cũng là một tính chất phổ. Nói chung thì không: ví dụ sau @prop:mps-koopman có một ánh xạ hằng với $U_T = 1$.
:::

::: answer chk:kpm-herglotz
1. Khối lượng điểm $\delta_0$.
2. Với mỗi độ đo ta có $\lvert \hat\sigma(n) \rvert \le \int 1 \, d\sigma = \hat\sigma(0)$.
3. Vì $U^nf = e_{2^n} + e_{2^{n+1}}$, các hệ số là $2$ với $n = 0$, là $1$ với $n = \pm 1$ và là $0$ với các $n$ còn lại. Vậy $\sigma_f$ có mật độ $2 + 2 \cos 2\pi x = \lvert 1 + e_1(x) \rvert^2$.
:::

::: answer chk:kpm-cyclic
1. Lấy $f = (1, 1)$. Khi đó $f$ và $Uf = (1, -1)$ sinh ra $\mathbb{C}^2$. Ta có $\langle U^nf, f \rangle = 1 + (-1)^n$, nên $\sigma_f = \delta_0 + \delta_{1/2}$.
2. Không, $Z(f)$ là đường thẳng qua $f$. Trong định lý, $\sigma_{f_1}$ và $\sigma_{f_2}$ có cùng các tập không với $\delta_0$, và các vectơ còn lại bằng $0$.
3. Trong dãy trù mật $d_1, d_2, \dots$, để có các vectơ có kiểu tối đại và để chứng minh rằng tổng lấp đầy $H$.
:::

::: answer chk:kpm-dictionary
1. Nó là một khối lượng điểm với khối lượng $1$. Theo @thm:kpm-wiener các bình phương của các khối lượng của các nguyên tử có tổng $1$. Tổng của các khối lượng này không lớn hơn $\hat\sigma(0) = 1$. Nếu $p_j \le 1$ và $\sum p_j \le 1 = \sum p_j^2$, thì một $p_j$ bằng $1$ và các số còn lại bằng $0$.
2. Hàm $P_0f$ là trung bình của $f$ trên bốn phép tịnh tiến theo $\frac j4$, và nó bằng $\frac14$ khắp nơi. Vậy $\sigma_f(\{0\}) = \frac1{16} = \big( \int f \, dm \big)^2$.
3. Câu hỏi 2 cho thấy điều đó. Phương trình đúng với $f$ đó, nhưng phép quay theo $\frac14$ không ergodic.
:::

::: answer chk:kpm-discrete
1. Các hàm riêng của $T^{-1}$ là các hàm riêng của $T$, và các trị riêng là các nghịch đảo. Vậy $T^{-1}$ có phổ rời rạc. Vì $\Lambda$ là một nhóm, cả hai có cùng các trị riêng. Ánh xạ $T^{-1}$ được xác định sai khác các tập không, vì $T$ đẳng cấu với một phép quay.
2. Các trị riêng là các căn bậc $q$ của đơn vị. Một đồng cấu được cho bởi giá trị của nó tại $e^{2\pi i/q}$, và giá trị này là một căn bậc $q$ của đơn vị. Vậy $G_\Lambda$ là nhóm cyclic cấp $q$, và $a$ là một phần tử sinh.
3. Để không gian $L^2(\mu)$ khả li, để có các tập $B_n$ tách các điểm, và trong @lem:mps-inverse.
:::

::: answer chk:kpm-kronecker
1. Một hệ gồm một điểm: ánh xạ con mèo trộn yếu, nên $\mathcal{K}$ chỉ có các tập có độ đo $0$ hoặc $1$.
2. Phép quay. Với một hàm $g$ trên xuyến có tích phân $0$, độ đo của $f(x, y) = e_k(x)g(y)$ có các hệ số $e^{2\pi i nk\alpha} \hat\sigma_g(n)$. Đó là $\sigma_g$ được tịnh tiến theo $k\alpha$, và nó không có nguyên tử. Vậy các hàm riêng chỉ phụ thuộc vào $x$.
3. Mỗi hàm là một hàm riêng với trị riêng $1$. Vậy $H_d = L^2(\mu)$ và $\mathcal{K} = \mathcal{B}$.
:::

::: answer chk:kpm-lebesgue
1. Ta có thể lấy $\sigma_{f_n} = m$ với mọi $n$. Theo tính duy nhất của các lớp [@queffelec2010], mỗi cách chọn khác đều cho các độ đo có cùng các tập không với $m$.
2. Có. Các hàm $f_j$ và $Uf_j$ cùng nhau đóng vai trò của các $f_j$ cho $U^2$.
3. Ước chung lớn nhất là như nhau với $k$, $Bk$ và $B^{-1}k$. Vậy tập này là một hợp của các quỹ đạo. Chứng minh của @thm:kpm-lebesgue dùng điều này.
:::

::: answer chk:kpm-morse
1. Ta có $\gamma(18) = \gamma(9) = \frac16$ và $\gamma(19) = -\frac12 \big( \gamma(9) + \gamma(10) \big) = -\frac1{12}$.
2. Ta có $I_4(x) = 4 \sin^2(\pi x) \sin^2(2\pi x)$, nên $I_4(\frac12) = 0$ và $I_4(\frac13) = \frac94$.
3. Tổng có $N$ số hạng với môđun $1$, nên $I_N(x) \le \frac{N^2}{N}$. Giá trị này bằng $N$ khi và chỉ khi mọi số hạng $s_ke^{-2\pi i kx}$ bằng nhau. Với $N \ge 2$ và $s_k = \pm 1$ điều này có nghĩa là $x = 0$ với một dãy hằng, hoặc $x = \frac12$ với các dấu luân phiên.
:::

## Lời giải

::: solution exr:kpm-three-points
Hàm $U^nf$ là hàm chỉ thị của $-n$. Vậy $\langle U^nf, f \rangle$ bằng $\frac13$ nếu $3$ là ước của $n$, và bằng $0$ nếu không. Độ đo cần tìm là
$$ \sigma_f = \tfrac19 \big( \delta_0 + \delta_{1/3} + \delta_{2/3} \big) , $$
vì $1 + e^{2\pi i n/3} + e^{4\pi i n/3}$ bằng $3$ hoặc $0$ trong hai trường hợp này.
:::

::: solution exr:kpm-mass
Khối lượng là $\hat\sigma_f(0) = \langle f, f \rangle = \lVert f \rVert^2$. Một độ đo bằng $0$ khi và chỉ khi khối lượng của nó bằng $0$, và điều này có nghĩa là $f = 0$ trong $L^2(\mu)$.
:::

::: solution exr:kpm-half
Đó là $e^{2\pi i n/2} = (-1)^n$, và $\frac12(1 + (-1)^n)$, tức là $1$ với $n$ chẵn và $0$ với $n$ lẻ.
:::

::: solution exr:kpm-geometric
Tổng của các số này hữu hạn, nên mật độ là $\sum_n 2^{-\lvert n \rvert} e^{-2\pi i nx}$. Như trong @eq:kpm-markov-density, nó bằng
$$ \frac{1 - \frac14}{1 - \cos 2\pi x + \frac14} = \frac{3}{5 - 4\cos 2\pi x} . $$
Giá trị nhỏ nhất là $\frac13$ tại $x = \frac12$, và giá trị lớn nhất là $3$ tại $x = 0$.
:::

::: solution exr:kpm-two-functions
Ta khai triển $\langle U^n(f \pm g), f \pm g \rangle = \langle U^nf, f \rangle + \langle U^ng, g \rangle \pm \big( \langle U^nf, g \rangle + \langle U^ng, f \rangle \big)$. Tổng của hai phương trình cho khẳng định thứ nhất với mọi hệ số, và theo @thm:kpm-herglotz khẳng định này cũng đúng với các độ đo. Nếu $Z(f) \perp Z(g)$, thì dấu ngoặc cuối bằng $0$, và điều này cho khẳng định thứ hai.

Cho $T$ là ánh xạ con mèo, $f = e_k$ với $k \ne 0$ và $g = Uf$. Khi đó $f \perp g$ và $\sigma_f = \sigma_g = m$. Theo @exr:kpm-shifted, $\sigma_{f+g}$ có mật độ $\lvert 1 + e_1 \rvert^2 = 2 + 2\cos 2\pi x$, và độ đo này không phải là $2m$.
:::

::: solution exr:kpm-shifted
Với $n \ge 0$ ta có $\langle U^nUf, Uf \rangle = \langle UU^nf, Uf \rangle = \langle U^nf, f \rangle$. Vậy các hệ số trùng nhau. Đặt $a(n) = \hat\sigma_f(n)$. Vì $\langle U^jf, U^kf \rangle = a(j - k)$, ta có
$$ \langle U^n(f + Uf), f + Uf \rangle = 2a(n) + a(n + 1) + a(n - 1) = \int e_n \big( 2 + e_1 + \overline{e_1} \big) \, d\sigma_f . $$
Mật độ là $2 + 2\cos 2\pi x = \lvert 1 + e_1(x) \rvert^2$.
:::

::: solution exr:kpm-two-atoms
Ta có $\lvert \hat\sigma(n) \rvert^2 = \lvert pe^{2\pi i na} + qe^{2\pi i nb} \rvert^2 = p^2 + q^2 + 2pq \cos 2\pi n(a - b)$. Đặt $z = e^{2\pi i(a - b)} \ne 1$. Trung bình của các côsin là phần thực của $\frac1N \sum_{n<N} z^n = \frac{1 - z^N}{N(1 - z)}$. Vì $\lvert 1 - z \rvert = 2 \lvert \sin \pi(a - b) \rvert$, trung bình của $\lvert \hat\sigma(n) \rvert^2$ chênh lệch với $p^2 + q^2$ không quá
$$ \frac{2pq}{N \lvert \sin \pi(a - b) \rvert} . $$
:::

::: solution exr:kpm-two-rotations
Nếu $\beta = \alpha$, ánh xạ đồng nhất là một đẳng cấu, và nếu $\beta = -\alpha$, ánh xạ $x \mapsto -x$ là một đẳng cấu. Bây giờ cho hai phép quay đẳng cấu sai khác các tập không. Theo @prop:kpm-spectral-properties chúng có cùng các trị riêng, nên $\{ n\alpha \bmod 1 \} = \{ n\beta \bmod 1 \}$ với $n \in \mathbb{Z}$. Do đó có các số nguyên $k$ và $l$ với $\beta = k\alpha$ và $\alpha = l\beta$ theo modulo $1$. Khi đó $(kl - 1)\alpha$ là một số nguyên. Vì $\alpha$ là số vô tỉ, $kl = 1$, và $k = 1$ hoặc $k = -1$.
:::

::: solution exr:kpm-morse-limit
Theo @eq:kpm-morse-rules ta có $\gamma(2^k) = \gamma(1) = -\frac13$ với mỗi $k$. Tương tự, $\gamma(5 \cdot 2^k) = \gamma(5) = -\frac12 \big( \gamma(2) + \gamma(3) \big) = 0$.
:::

::: solution exr:kpm-riemann-lebesgue
1. Gọi $\rho$ là mật độ và cho $\varepsilon > 0$. Các hàm liên tục trù mật trong $L^1(\mathbb{T})$ (@thm:rmk-cc-dense), và các đa thức lượng giác trù mật đều trong $C(\mathbb{T})$ (@cor:sw-trigonometric). Vậy có một đa thức lượng giác $p$ với $\int \lvert \rho - p \rvert \, dm \le \varepsilon$. Với $\lvert n \rvert$ lớn, tích phân của $e_np$ bằng $0$, nên $\lvert \hat\sigma(n) \rvert \le \int \lvert \rho - p \rvert \, dm \le \varepsilon$.
2. Cho $h \in L^2_0(\mu)$. Khi đó $\sigma_h \ll \sigma_f \ll m$, vì $f$ có kiểu tối đại. Theo @thm:radn-radon-nikodym, $\sigma_h$ có một mật độ, và theo phần 1 các hệ số của nó dần tới $0$. Theo phần 4 của @prop:kpm-dictionary, $T$ là trộn.
:::

::: solution exr:kpm-multiplicative
Gọi hai hệ là $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$.

*Các tập.* Hàm $u = W1$ thỏa mãn $u \cdot Wg = Wg$ với mọi $g$ bị chặn. Các hàm $Wg$ là tất cả các hàm bị chặn, nên $u = 1$. Với $C \in \mathcal{C}$ hàm $h = W1_C$ thỏa mãn $h^2 = h$, nên $h = 1_{\Phi(C)}$ với một tập $\Phi(C) \in \mathcal{B}$. Ta cũng có $\mu(\Phi(C)) = \langle W1_C, W1 \rangle = \nu(C)$. Quy tắc về tích cho ta $\Phi(C \cap C') = \Phi(C) \cap \Phi(C')$ sai khác các tập không.

*Một ánh xạ giữa các điểm.* Cho $C_1, C_2, \dots$ là các tập Borel tách các điểm của $Y$. Đặt $\kappa(y) = (1_{C_i}(y))_i$ và $\psi(x) = (1_{\Phi(C_i)}(x))_i$, với các giá trị trong $\{0, 1\}^{\mathbb{N}}$. Theo bước thứ nhất, các độ đo $\kappa_*\nu$ và $\psi_*\mu$ trùng nhau trên các tập $\{ z : z_i = 1 \text{ với } i \in F \}$ với $F$ hữu hạn. Các tập này tạo thành một π-hệ sinh ra các tập Borel, nên $\kappa_*\nu = \psi_*\mu$. Ánh xạ $\kappa$ là đơn ánh. Theo @lem:mps-inverse có một tập Borel $Y_1$ có độ đo $1$ sao cho $\kappa(Y_1)$ là một tập Borel và $\kappa^{-1}$ đo được trên nó. Đặt $\varphi = \kappa^{-1} \circ \psi$ trên $\psi^{-1}(\kappa(Y_1))$, một tập có độ đo $1$. Khi đó $\varphi_*\mu = \nu$, và $1_{C_i} \circ \varphi = W1_{C_i}$ hầu khắp nơi với mỗi $i$.

*Đẳng thức $Wg = g \circ \varphi$ với mọi $g \in L^2(\nu)$.* Nó đúng với các tích của các $1_{C_i}$, do đó với các hàm chỉ thị của các giao hữu hạn của các $C_i$. Các giao này tạo thành một π-hệ. Các tập có hàm chỉ thị thỏa mãn đẳng thức tạo thành một λ-hệ, theo tính tuyến tính và các giới hạn. Vậy đẳng thức đúng với mọi tập của σ-đại số mà các $C_i$ sinh ra (@thm:salg-pi-lambda). Trên $Y_1$, σ-đại số này có mọi tập Borel, vì $\kappa^{-1}$ đo được. Vậy đẳng thức đúng với mọi hàm chỉ thị, và theo tính tuyến tính và tính liên tục nó đúng với mọi $g$.

*Các ánh xạ giao hoán.* Ta có $1_{C_i} \circ \varphi \circ T = U_TW1_{C_i} = WU_S1_{C_i} = 1_{C_i} \circ S \circ \varphi$ hầu khắp nơi với mọi $i$. Các $C_i$ tách các điểm, nên $\varphi \circ T = S \circ \varphi$ hầu khắp nơi.

*Đơn ánh.* Cùng cách dựng này, áp dụng cho $W^{-1}$, cho ta $\varphi'$ với $W^{-1}f = f \circ \varphi'$. Khi đó $f = WW^{-1}f = f \circ \varphi' \circ \varphi$ hầu khắp nơi với mỗi $f \in L^2(\mu)$. Với các hàm chỉ thị của các tập tách các điểm của $X$, điều này cho $\varphi'(\varphi(x)) = x$ với hầu mọi $x$.

*Bước cuối.* Gọi $X_0$ là tập các $x$ sao cho với mọi $n \ge 0$ cả hai phương trình $\varphi(T^{n+1}x) = S\varphi(T^nx)$ và $\varphi'(\varphi(T^nx)) = T^nx$ đều đúng. Nó có một tập con Borel $X_0'$ có độ đo $1$, và $\varphi$ là đơn ánh trên tập con đó. Chọn $X_1 \subseteq X_0'$ theo @lem:mps-inverse và đặt $X_2 = \bigcap_{n \ge 0} T^{-n}X_1$. Như trong chứng minh của @thm:kpm-halmos-von-neumann, $\varphi : X_2 \to \varphi(X_2)$ là một đẳng cấu sai khác các tập không.
:::

::: solution exr:kpm-odometer
Với $k \ge 0$ và $0 \le j < 2^k$ đặt $u_{j,k}(x) = e^{2\pi i j r_k(x)/2^k}$, trong đó $r_k(x) = x_0 + 2x_1 + \dots + 2^{k-1}x_{k-1}$. Vì $r_k(\tau(x)) \equiv r_k(x) + 1$ theo modulo $2^k$, ta có $u_{j,k} \circ \tau = e^{2\pi i j/2^k}u_{j,k}$. Vậy mỗi căn của đơn vị có cấp $2^k$ là một trị riêng. Với $k$ cố định, $2^k$ hàm này có các trị riêng khác nhau, nên chúng độc lập tuyến tính. Chúng sinh ra không gian mọi hàm của $k$ chữ số đầu tiên, và không gian này có số chiều $2^k$. Hợp của các không gian này trù mật trong $L^2(m)$, nên $\tau$ có phổ rời rạc. Một hàm riêng với một trị riêng khác sẽ trực giao với mọi $u_{j,k}$, nên không có hàm nào như vậy.
:::

::: solution exr:kpm-factor
Cho $\varphi : X \to Y$ là một ánh xạ nhân tử từ $T$ tới $S$, và cho $T$ có phổ rời rạc. Ánh xạ $Vg = g \circ \varphi$ là một phép đẳng cự từ $L^2(\nu)$ lên một không gian con đóng $M$ của $L^2(\mu)$ với $U_TV = VU_S$. Đặt $f = Vg$. Theo @thm:bkh-von-neumann, $P_af$ là giới hạn của $\frac1N \sum_{n<N} e^{-2\pi i na}U_T^nf$, và mọi trung bình này nằm trong $M$. Vậy $P_af \in M$, và $P_af = Vg_a$ với $U_Sg_a = e^{2\pi i a}g_a$.

Vì $T$ có phổ rời rạc, $f$ là tổng của các $P_af$ trên các $a$ với $P_af \ne 0$, và chỉ có đếm được $a$ như vậy. Áp dụng $V^{-1}$, ta thấy rằng $g$ là tổng của các $g_a$. Vậy các hàm riêng của $S$ sinh ra một không gian con trù mật. Ta không dùng điều kiện $T$ là ergodic.
:::

::: solution exr:kpm-splitting
Ta dùng $\sigma_f(\{a\}) = \lVert P_af \rVert^2$ từ @prop:kpm-dictionary.

*Từ 1 suy ra 2.* Cho $f \in H_c$. Khi đó $P_af \in H_d$, nên $\lVert P_af \rVert^2 = \langle P_af, f \rangle = 0$ với mỗi $a$.

*Từ 2 suy ra 1.* Cho $h$ là một hàm riêng với trị riêng $e^{2\pi i a}$. Khi đó $\langle f, h \rangle = \langle P_af, h \rangle = 0$, vì $P_af = 0$. Vậy $f$ trực giao với $H_d$.

*Từ 3 suy ra 2.* Với $g = f$ ta được $\hat\sigma_f(n) \to 0$ theo mật độ. Các số này bị chặn, nên theo @lem:wmx-density-one các trung bình của $\lvert \hat\sigma_f(n) \rvert^2$ dần tới $0$. Theo @thm:kpm-wiener không có nguyên tử nào.

*Từ 2 suy ra 3.* Gọi $M$ là tập các $g$ với $\frac1N \sum_{n<N} \lvert \langle U^nf, g \rangle \rvert \to 0$. Theo @lem:wmx-density-one điều này tương đương với sự hội tụ tới $0$ theo mật độ. Tập $M$ là một không gian con tuyến tính, và nó đóng vì $\lvert \langle U^nf, g - g' \rangle \rvert \le \lVert f \rVert \lVert g - g' \rVert$. Theo @thm:kpm-wiener và bổ đề đó, $f \in M$. Với $k \ge 0$ và $n \ge k$ ta có $\langle U^nf, U^kf \rangle = \langle U^{n-k}f, f \rangle$, nên $U^kf \in M$. Nếu $g$ trực giao với mọi $U^nf$ với $n \ge 0$, thì cũng có $g \in M$. Vậy $M$ chứa bao tuyến tính đóng của các $U^kf$ và phần bù trực giao của nó, và $M = L^2(\mu)$.
:::

::: solution exr:kpm-wiener-wintner
1. Ta viết $1 + a_j\cos 2\pi n_jx = 1 + \frac{a_j}2(e_{n_j} + e_{-n_j})$ rồi nhân ra. Mật độ là tổng của các số hạng $\prod_{j \le J} (\frac{a_j}2)^{\lvert \varepsilon_j \rvert} \, e_n$ trên mọi $\varepsilon \in \{-1, 0, 1\}^J$, với $n = \sum \varepsilon_j3^j$. Các $\varepsilon$ khác nhau cho các $n$ khác nhau: gọi $j$ là vị trí đầu tiên mà tại đó hai trong số chúng khác nhau. Khi đó hai tổng khác nhau theo modulo $3^{j+1}$. Vậy $\hat\sigma_J(n) = \prod_j (\frac{a_j}2)^{\lvert \varepsilon_j \rvert}$ nếu $n = \sum_{j \le J} \varepsilon_j3^j$, và bằng $0$ với mọi $n$ khác. Nói riêng, khối lượng là $1$. Với $n$ cố định, hệ số này không thay đổi kể từ một $J$ nào đó. Các giới hạn tạo thành một danh sách xác định dương, nên chúng là các hệ số của một độ đo $\sigma$ theo @thm:kpm-herglotz. Như trong @prop:kpm-periodogram, các độ đo $\sigma_J$ hội tụ yếu tới $\sigma$.
2. Nếu $\hat\sigma(n) \ne 0$ và $J$ là vị trí cuối cùng có $\varepsilon_J \ne 0$, thì $\lvert \hat\sigma(n) \rvert \le \frac{\lvert a_J \rvert}2$ và $\lvert n \rvert \le 3^{J+1}$. Khi $\lvert n \rvert \to \infty$ ta có $J \to \infty$, nên $\hat\sigma(n) \to 0$. Theo @thm:kpm-wiener, $\sigma$ không có nguyên tử.
3. Đặt $u_j(x) = \cos 2\pi n_jx$. Với $j \ne k$ phần 1 cho $\int u_j \, d\sigma = \frac{a_j}2$ và $\int u_ju_k \, d\sigma = \frac{a_ja_k}4$. Vậy các hàm $v_j = u_j - \frac{a_j}2$ đôi một trực giao trong $L^2(\sigma)$, với các chuẩn không lớn hơn $1$. Các $u_j$ đôi một trực giao trong $L^2(m)$, với các chuẩn không lớn hơn $1$.

   Ta có thể giả sử $a_1 \ne 0$: nếu không, ta bắt đầu mọi tổng tại $j$ đầu tiên có $a_j \ne 0$. Đặt $A_j = a_1^2 + \dots + a_j^2$ và $c_j = \frac{a_j}{A_j}$. Khi đó $\sum c_j^2 < \infty$, vì $c_j^2 \le \frac1{A_{j-1}} - \frac1{A_j}$ với $j \ge 2$. Nhưng $\sum c_ja_j = \infty$: với mỗi $i$ các số hạng $\frac{a_j^2}{A_j}$ với $i < j \le J$ có tổng ít nhất là $\frac{A_J - A_i}{A_J}$, và số này dần tới $1$.

   Vậy $\sum c_ju_j$ hội tụ trong $L^2(m)$ và $\sum c_jv_j$ hội tụ trong $L^2(\sigma)$. Có $J_1 < J_2 < \cdots$ sao cho các tổng riêng đến $J_i$ của cả hai chuỗi hội tụ hầu khắp nơi: đối với $m$ ở chuỗi thứ nhất, và đối với $\sigma$ ở chuỗi thứ hai. Gọi $B$ là tập các điểm mà tại đó các tổng riêng thứ nhất hội tụ, khi đó $m(\mathbb{T} \setminus B) = 0$. Hiệu của hai tổng riêng là $\frac12 \sum_{j \le J_i} c_ja_j \to \infty$. Vậy các tổng thứ hai không hội tụ tại điểm nào của $B$, và $\sigma(B) = 0$. Do đó $\sigma \perp m$.
4. Lấy $a_j = j^{-1/2}$. Gọi $U$ là phép nhân với $e_1$ trên $L^2(\mathbb{T}, \sigma)$. Ta có $\langle U^n\varphi, \psi \rangle = \int e_n\varphi\overline{\psi} \, d\sigma$. Với $\varphi = e_j$ và $\psi = e_k$, tích này là $\hat\sigma(n + j - k) \to 0$. Các hàm này sinh ra một không gian con trù mật, nên $\langle U^n\varphi, \psi \rangle \to 0$ với mọi $\varphi$ và $\psi$. Nhưng $\sigma_\varphi$ có mật độ $\lvert \varphi \rvert^2$ đối với $\sigma$, nên nó kỳ dị đối với $m$ với mỗi $\varphi$.
:::

::: solution exr:kpm-every-group
Gọi $G_\Lambda$ là nhóm các đồng cấu $\Lambda \to \mathbb{S}^1$ như trong @sec:kpm-discrete, và gọi $a \in G_\Lambda$ là ánh xạ bao hàm. Theo @lem:uqe-closure, bao đóng $G$ của $\{ a^n : n \ge 1 \}$ là một nhóm mêtric compact abel chứa $a$. Theo @thm:uqe-group-rotation, phép quay $R_a$ của $G$ là ergodic đối với độ đo Haar của $G$.

Với $\lambda \in \Lambda$ đặt $\chi_\lambda(y) = y(\lambda)$ trên $G$. Khi đó $\chi_\lambda(ay) = a(\lambda)y(\lambda) = \lambda\chi_\lambda(y)$, nên $\lambda$ là một trị riêng. Bao tuyến tính của các $\chi_\lambda$ chứa $1$, đóng với phép lấy tích và phép lấy liên hợp, và tách các điểm của $G$. Theo @thm:sw-complex nó trù mật trong $C(G)$, do đó trong $L^2$. Vậy hệ này có phổ rời rạc. Một hàm riêng với một trị riêng ở ngoài $\Lambda$ sẽ trực giao với mọi $\chi_\lambda$, nên $\Lambda$ chứa mọi trị riêng.
:::

::: solution exr:kpm-rudin-shapiro
Giá trị lớn nhất của chu kỳ đồ là $2.00$, và một phần trăm các giá trị lớn nhất chiếm $2.0$ phần trăm của tổng. Vậy đường cong phẳng. Với dãy Thue-Morse hai số này là $279$ và $45$ phần trăm (`RudinShapiro` và `ThueMorse` trong `examples/N16/spectral`).

*Chứng minh cận này.* Cho $z$ là một số phức với $\lvert z \rvert = 1$ và đặt $P_m = \sum_{k<2^m} r_kz^k$. Gọi $Q_m$ là tổng thu được từ $P_m$ khi đổi dấu các số hạng với $k \ge 2^{m-1}$, và đặt $Q_0 = 1$. Với $j < 2^m$, số $2^m + j$ chứa từ $11$ nhiều hơn $j$ đúng một lần khi và chỉ khi $j \ge 2^{m-1}$. Vậy $\sum_{j<2^m} r_{2^m+j}z^j = Q_m$, và
$$ P_{m+1} = P_m + z^{2^m}Q_m , \qquad Q_{m+1} = P_m - z^{2^m}Q_m . $$
Theo đẳng thức hình bình hành $\lvert P_{m+1} \rvert^2 + \lvert Q_{m+1} \rvert^2 = 2 \lvert P_m \rvert^2 + 2 \lvert Q_m \rvert^2$. Vì $\lvert P_0 \rvert^2 + \lvert Q_0 \rvert^2 = 2$, tổng này là $2^{m+1}$ với mỗi $m$. Vậy $I_N = \frac{\lvert P_m \rvert^2}{2^m} \le 2$ với $N = 2^m$.

Năm 1959, Rudin chứng minh một cận có dạng $c\sqrt N$ cho các tổng với mọi độ dài $N$ [@rudin1959].
:::

::: solution exr:kpm-lean
Tích trong của Mathlib tuyến tính theo vị trí thứ hai. Vậy $a(n)$ là `inner ℂ f ((U ^ n) f)`.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.LinearMap

open scoped ComplexConjugate

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem correlation_shift (U : H ≃ₗᵢ[ℂ] H) (f : H) (i j : ℤ) :
    inner ℂ f ((U ^ (i - j)) f) = inner ℂ ((U ^ j) f) ((U ^ i) f) := by
  have h : (U ^ i) f = (U ^ j) ((U ^ (i - j)) f) := by
    have e : U ^ i = U ^ j * U ^ (i - j) := by
      rw [← zpow_add, add_sub_cancel]
    rw [e]
    rfl
  rw [h, LinearIsometryEquiv.inner_map_map]

theorem positive_definite (U : H ≃ₗᵢ[ℂ] H) (f : H) (s : Finset ℤ)
    (c : ℤ → ℂ) :
    ∑ i ∈ s, ∑ j ∈ s, c i * conj (c j) * inner ℂ f ((U ^ (i - j)) f)
      = (‖∑ i ∈ s, c i • (U ^ i) f‖ : ℂ) ^ 2 := by
  rw [← Complex.coe_algebraMap, ← inner_self_eq_norm_sq_to_K (𝕜 := ℂ),
    inner_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [sum_inner]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [correlation_shift, inner_smul_left, inner_smul_right]
  ring
```

Định lý thứ nhất chuyển $U^j$ từ vị trí này sang vị trí kia. Định lý thứ hai khai triển bình phương của chuẩn của $\sum_i c_i U^i f$. Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

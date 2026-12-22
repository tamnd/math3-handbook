---
title: "Lời giải"
source: content/C8-classical-mechanics/10-liouville-arnold/solutions.md
source_hash: "9e403195"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:larn-opening
1. Lấy $F_1 = \frac12p_1^2 + U(q^1)$ và $F_2 = p_2$. Chúng phụ thuộc vào các cặp khác nhau, nên $\{F_1, F_2\} = 0$, và $H = F_1 + \frac12F_2^2$. Các vi phân chỉ phụ thuộc ở nơi $dF_1 = 0$, nên $p_1 = 0$. Tập này có độ đo không với mọi $U$.
2. Có: $\{q^1 + p_2, q^2 + p_1\} = \{q^1, p_1\} + \{p_2, q^2\} = 1 - 1 = 0$.
3. Đúng ở nơi $F_1, \dots, F_n$ phụ thuộc. Vì $dH = \sum dF_i$, cả hai họ vi phân sinh ra cùng một không gian tại mỗi điểm.
:::

::: answer chk:larn-level-sets
1. Với $f_2 > 0$ có hai thành phần, các mặt phẳng $p = (f_1, \pm\sqrt{f_2})$, và cả hai đều chính quy. Với $f_2 = 0$ có một mặt phẳng $p = (f_1, 0)$. Nó không chính quy, vì $dF_2 = 2p_2\,dp_2 = 0$ trên nó. Với $f_2 < 0$ tập mức là rỗng.
2. Các điểm tới hạn là $(\pm1, 0)$ với $E = 0$ và $(0, 0)$ với $E = \frac14$. Với $E = 0$ có hai thành phần, hai điểm, không chính quy. Với $0 < E < \frac14$ có hai đường cong kín, cả hai đều chính quy. Với $E = \frac14$ có một thành phần, một hình số tám, không chính quy. Với $E > \frac14$ có một đường cong kín, và nó chính quy.
3. Tại một điểm cân bằng $X_H = 0$, nên $dF_1 = dH = 0$. Khi đó các vi phân phụ thuộc, và điểm này không chính quy.
:::

::: answer chk:larn-action
1. Các dòng là $g_1^s(x, y) = (x + s, y)$ và $g_2^r(x, y) = (x, y + rx)$. Vậy $g_1^s \circ g_2^r(x, y) = (x + s, y + rx)$, nhưng $g_2^r \circ g_1^s(x, y) = (x + s, y + rx + rs)$.
2. $g^\tau(x, \theta) = (x + \tau_1, \theta + \tau_1 + \tau_2)$. Đây là $(x, \theta)$ với $\tau_1 = 0$ và $\tau_2 \in 2\pi\mathbb{Z}$.
3. Các quỹ đạo là các đường thẳng, và chúng không mở. Ánh xạ quỹ đạo $\mathbb{R} \to \mathbb{R}^2$ không phải là một vi phôi địa phương, vì các số chiều khác nhau.
:::

::: answer chk:larn-lattices
1. Không. Nếu nó rời rạc, nó sẽ là $\mathbb{Z}v$ với một $v$ nào đó. Khi đó $1 = mv$ và $\sqrt2 = nv$ với các số nguyên $m, n$, và $\sqrt2 = n/m$ sẽ là số hữu tỉ. Mệnh đề không áp dụng được. Nhóm này trù mật theo @exr:larn-lean.
2. $(1, 1)$ và $(0, 2)$. Thật vậy $(2, 0) = 2(1, 1) - (0, 2)$, và hai vectơ này độc lập.
3. Hai trường giao hoán trên $S^2$ là đầy đủ, vì $S^2$ compact. Nếu chúng độc lập tại mỗi điểm, $S^2$ sẽ vi phôi với $T^2$. Điều này sai, vì $H^1(S^2) = 0$ và $H^1(T^2) \cong \mathbb{R}^2$ (@prop:drc-torus). Vậy hai trường giao hoán trên $S^2$ phụ thuộc tại một điểm nào đó.
:::

::: answer chk:larn-theorem
1. Nó cộng hưởng, với $z = (1, 1, -1)$. Không quỹ đạo nào trù mật. Cũng không quỹ đạo nào khép kín: một chu kỳ $T$ sẽ cần $T \in 2\pi\mathbb{Z}$ và $\sqrt2\,T \in 2\pi\mathbb{Z}$. Bao đóng của mỗi quỹ đạo là một xuyến có số chiều 2, trên đó $\varphi_1 + \varphi_2 - \varphi_3$ không đổi.
2. Chẳng hạn $A = \begin{pmatrix} -1 & 1 \\ 3 & -2 \end{pmatrix}$, với $\det A = -1$. Thật vậy $-2 + 3 = 1$ và $6 - 6 = 0$.
3. $\nu$ không cộng hưởng. Theo @prop:larn-weyl trung bình theo thời gian là trung bình trên xuyến, $\frac12 \cdot \frac12 = \frac14$.
:::

::: answer chk:larn-actions
1. Trên mức này, $\theta$ đi đúng một vòng và $M$ không đổi. Vậy $I = \frac1{2\pi}\int_0^{2\pi}M\,d\theta = M$, và $H = I^2/(2mr_0^2)$.
2. Trên một quỹ đạo của $H$ cả hai góc tăng $2\pi$. Theo @prop:larn-action-well-defined, $\oint\lambda = 2\pi(I_1 + I_2) = 2\pi(f_1 + f_2)$.
3. $\varphi_1$ trở thành $-\varphi_1$, và $I_1$ trở thành $-I_1$. Đây là phép đổi với $A = \operatorname{diag}(-1, 1, \dots, 1)$.
:::

::: answer chk:larn-angles
1. $\nu = dE/dI = 1 + 2I$, và $(1 + 2I)^2 = 1 + 4E$. Vậy $T = 2\pi/\sqrt{1 + 4E}$.
2. $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $(A^{-1})^{\mathsf T} = \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}$. Vậy $I' = (I_1, I_2 - I_1)$ và $E = \nu_1I'_1 + \nu_2(I'_1 + I'_2) = (\nu_1 + \nu_2)I'_1 + \nu_2I'_2$. Các tần số là $A\nu$.
3. Mức này là một hình chữ nhật với các cạnh $\ell$ và $2\sqrt{2mE}$, nên $I = \ell\sqrt{2mE}/\pi$. Khi đó $2\pi\,dI/dE = \ell\sqrt{2m/E}$. Tốc độ là $\sqrt{2E/m}$, và thời gian đi độ dài $2\ell$ là $2\ell\sqrt{m/(2E)} = \ell\sqrt{2m/E}$.
:::

::: answer chk:larn-examples
1. Các tác dụng là $p_1, p_2$, và $E = \frac12(I_1^2 + I_2^2)$. Vậy $\nu(I) = I$, và định thức là $1$. Hệ không suy biến. Các xuyến có $z_1p_1 + z_2p_2 = 0$ với các số nguyên nào đó, không đồng thời bằng $0$, là cộng hưởng.
2. Với một quỹ đạo tròn, $dH$ và $dM$ phụ thuộc, theo @ex:larn-central. Với một quỹ đạo tròn ổn định, thành phần của tập mức là một đường tròn chứ không phải là một xuyến có số chiều 2.
3. Các quỹ đạo là các elip có tâm tại gốc. Trong một vòng của $\theta$ khoảng cách có hai cực tiểu. Vậy độ tăng của $\theta$ trong một chu kỳ của khoảng cách đến tâm là $\pi$, và $\nu_\theta/\nu_r = \frac12$.
:::

## Lời giải

::: solution exr:larn-two-oscillators
$F_1 = \frac12(p_1^2 + (q^1)^2)$ và $F_2 = \frac12(p_2^2 + 4(q^2)^2)$ phụ thuộc vào các cặp khác nhau, nên $\{F_1, F_2\} = 0$. Hơn nữa $H = F_1 + F_2$, nên $\{F_i, H\} = 0$. Ta có $dF_1 = 0$ đúng ở nơi $q^1 = p_1 = 0$, và $dF_2 = 0$ đúng ở nơi $q^2 = p_2 = 0$. Ở nơi cả hai khác không, chúng độc lập, vì chúng dùng các tọa độ khác nhau. Vậy chúng phụ thuộc trên hợp của hai mặt phẳng, và hợp này có độ đo không.

Với $f_1 > 0$, $f_2 = 0$ tập mức là đường tròn $p_1^2 + (q^1)^2 = 2f_1$, $q^2 = p_2 = 0$. Nó compact và liên thông, nhưng không chính quy, và số chiều của nó là $1$ chứ không phải $2$.
:::

::: solution exr:larn-oscillator-action
Mức $H = E$ là một elip với các bán trục $\sqrt{2E/(m\nu^2)}$ và $\sqrt{2mE}$. Diện tích của nó là $\pi \cdot 2E/\nu$. Vậy $I = E/\nu$ và $T = 2\pi\,dI/dE = 2\pi/\nu$.

Với $n$ dao động tử cho $F_i$ là năng lượng của dao động tử thứ $i$. Xuyến $F = f$ với mọi $f_i > 0$ là tích của $n$ elip như vậy. Đường cong $\gamma_i$ chạy quanh elip thứ $i$, và trên nó $\sum_jp_j\,dq^j$ chỉ là $p_i\,dq^i$. Vậy $I_i = f_i/\nu_i$ và $E(I) = \sum_i\nu_iI_i$.
:::

::: solution exr:larn-closed-orbits
$\varphi(t) = (\varphi_1 + t, \varphi_2 + t/2)$. Đây là $\varphi(0)$ modulo $2\pi$ khi và chỉ khi $t \in 2\pi\mathbb{Z}$ và $t/2 \in 2\pi\mathbb{Z}$, tức là $t \in 4\pi\mathbb{Z}$. Chu kỳ là $4\pi$. Trong thời gian này $\varphi_1$ đi hai vòng và $\varphi_2$ đi một vòng.

Lấy $\varphi' = (\varphi_2, \varphi_1 - 2\varphi_2)$. Ma trận $A = \begin{pmatrix} 0 & 1 \\ 1 & -2 \end{pmatrix}$ có định thức $-1$, và $A\nu = (\frac12, 1 - 1) = (\frac12, 0)$.
:::

::: solution exr:larn-central-involution
Các đạo hàm riêng của $M_z$ là $\partial_{q^1} = p_2$, $\partial_{q^2} = -p_1$, $\partial_{p_1} = -q^2$, $\partial_{p_2} = q^1$. Với $H$ chúng là $\partial_{q^i} = U'(r)q^i/r$ và $\partial_{p_i} = p_i/m$. Vậy
$$ \{M_z, H\} = p_2\frac{p_1}m - p_1\frac{p_2}m - \Bigl( -q^2\,\frac{U'q^1}r + q^1\,\frac{U'q^2}r \Bigr) = 0 . $$
:::

::: solution exr:larn-commuting
*1.* Tại $x \in \mathcal{T}$ ta có $dF_j(X_{F_i}) = \pm\{F_j, F_i\} = 0$, nên $X_{F_i}(x) \in \ker dF_x = T_x\mathcal{T}$ theo @lem:larn-regular-component. Ánh xạ $u \mapsto \omega(u, \cdot)$ là một đẳng cấu, và nó đưa $X_{F_i}$ thành $dF_i$. Các $dF_i$ độc lập, nên $n$ vectơ $X_{F_i}$ cũng độc lập. Vì $\dim T_x\mathcal{T} = n$, chúng là một cơ sở.

*2.* Theo @prop:cano-bracket-fields, $[X_{F_i}, X_{F_j}] = -X_{\{F_i, F_j\}} = -X_0 = 0$.

*3.* Các trường có hạn chế là các trường trơn trên đa tạp con nhúng $\mathcal{T}$. Các móc của chúng là các hạn chế của các móc trên $N$, nên chúng là $0$. Một trường trơn trên một đa tạp compact là đầy đủ theo @thm:vff-compact-complete. Vậy @thm:vff-commuting-flows áp dụng được trên $\mathcal{T}$, và các dòng giao hoán.

*4.* Như trong phần 1, $dF_j(X_H) = 0$, nên $X_H$ tiếp xúc với $\mathcal{T}$. Theo phần 1, $X_H = \sum_ia_iX_{F_i}$ trên $\mathcal{T}$ với các hàm $a_i$. Chúng trơn theo quy tắc Cramer trong các bản đồ. Ta lại có $[X_{F_j}, X_H] = -X_{\{F_j, H\}} = 0$. Theo quy tắc tích cho móc,
$$ 0 = [X_{F_j}, X_H] = \sum_i(X_{F_j}a_i)\,X_{F_i} + \sum_ia_i[X_{F_j}, X_{F_i}] = \sum_i(X_{F_j}a_i)\,X_{F_i} . $$
Vậy $X_{F_j}a_i = 0$ với mọi $i, j$, tức là $da_i = 0$ trên $\mathcal{T}$. Vì $\mathcal{T}$ liên thông, $a_i$ là hằng số.
:::

::: solution exr:larn-open-orbit
Cho $x \in Y$ và cho $\mathcal{O}_x = \{g^\tau(x)\}$ là quỹ đạo của nó. Ánh xạ quỹ đạo $\Theta_x(\tau) = g^\tau(x)$ có $d\Theta_x(e_i) = X_i$. Đây là $n$ vectơ độc lập trong một không gian có số chiều $n = \dim Y$. Vậy $d\Theta_x$ là một đẳng cấu tại mỗi $\tau$, và theo @thm:inverse-function $\Theta_x$ là một vi phôi địa phương. Do đó nó là một ánh xạ mở, và $\mathcal{O}_x$ mở. Bước này dùng $\dim Y = n$.

Hai quỹ đạo bằng nhau hoặc rời nhau. Vậy $Y \setminus \mathcal{O}_x$ là hợp của các quỹ đạo khác, và hợp này mở. Bây giờ $Y$ là hợp của các tập mở rời nhau $\mathcal{O}_x \ne \varnothing$ và $Y \setminus \mathcal{O}_x$. Vì $Y$ liên thông, tập thứ hai là rỗng.
:::

::: solution exr:larn-lagrangian
Theo @prop:larn-commuting, $T_x\mathcal{T}$ có cơ sở $X_{F_i}(x)$, và $\omega(X_{F_i}, X_{F_j}) = \{F_i, F_j\} = 0$. Vậy $\omega_x$ bằng không trên $T_x\mathcal{T}$.

Cho $\omega_x(u, w) = 0$ với mọi $w \in T_x\mathcal{T}$. Với $w = X_{F_i}$ ta được $dF_i(u) = \omega(X_{F_i}, u) = 0$ với mọi $i$. Vậy $u \in \ker dF_x = T_x\mathcal{T}$.

Cho $x$ chính quy và $\{G, F_i\} = 0$ với mọi $i$. Khi đó $\omega_x(X_G, X_{F_i}) = 0$ với mọi $i$. Không gian sinh bởi các $X_{F_i}(x)$ là $\ker dF_x$, vì cả hai có số chiều $n$ và $dF_j(X_{F_i}) = 0$. Theo bước thứ hai, $X_G(x)$ nằm trong không gian này, nên $X_G = \sum c_iX_{F_i}$ tại $x$. Do đó $dG = \sum c_i\,dF_i$ tại $x$.
:::

::: solution exr:larn-period
*Cách thứ nhất.* Lấy $F_1 = H$, nên $f = E$. Với $n = 1$ dàn $\Gamma(E) \subset \mathbb{R}$ là tập các thời gian $\tau$ với $g^\tau(x) = x$, nên phần tử sinh dương của nó là chu kỳ $T(E)$. Đường cong $\gamma$ với $v = T$ chạy theo hướng của chuyển động. Theo @eq:larn-action-derivative, $dI/dE = T/(2\pi)$.

*Cách thứ hai.* Trong các biến tác dụng-góc $\varphi' = \nu$ với $\nu = E'(I)$. Vì $dH \ne 0$ trên mức này và $H = E(I)$, ta có $\nu \ne 0$. Góc là một tọa độ modulo $2\pi$ trên đường cong kín, nên chuyển động khép lại lần đầu tiên khi $\lvert\nu\rvert t = 2\pi$. Nếu $\gamma$ được định hướng dọc theo chuyển động, thì $\nu > 0$, và $T = 2\pi/E'(I) = 2\pi\,dI/dE$.
:::

::: solution exr:larn-separatrix
Đường phân lưu có năng lượng $\nu^2$ của điểm cân bằng phía trên. Vậy $\frac12p^2 = \nu^2(1 + \cos q) = 2\nu^2\cos^2(q/2)$ và $p = \pm2\nu\cos(q/2)$. Diện tích là
$$ 2\int_{-\pi}^\pi2\nu\cos\frac q2\,dq = 16\nu , $$
và tác dụng là $8\nu/\pi \approx 2.546\,\nu$. Năng lượng của đường phân lưu cao hơn đáy $2\nu^2$. Dao động tử tuyến tính với năng lượng này có tác dụng $2\nu^2/\nu = 2\nu$. Con lắc có tác dụng lớn hơn, vì các đường mức của nó với cùng năng lượng thì rộng hơn: $1 - \cos q < \frac12q^2$ với $q \ne 0$.
:::

::: solution exr:larn-central-actions
Dưới dấu căn trong @eq:larn-radial-action là $2m(E + k/r) - (M^2 + 2mc)/r^2$. Đây là biểu thức của bài toán Kepler với $M$ được thay bằng $\tilde M = \sqrt{M^2 + 2mc}$. Vậy $I_r = k\sqrt{m/(-2E)} - \tilde M$ theo @prop:larn-kepler-degenerate, với $-mk^2/(2\tilde M^2) < E < 0$. Với $s(I_\theta) = \sqrt{I_\theta^2 + 2mc}$ và $G = I_r + s(I_\theta)$ ta được
$$ E(I_r, I_\theta) = -\frac{mk^2}{2G^2} , \qquad \nu_r = \frac{mk^2}{G^3} , \qquad \nu_\theta = \frac{mk^2}{G^3}\,s'(I_\theta) , \qquad \frac{\nu_\theta}{\nu_r} = \frac M{\sqrt{M^2 + 2mc}} . $$
Viết $E = e(G)$. Khi đó $\partial_r^2E = e''$, $\partial_r\partial_\theta E = e''s'$ và $\partial_\theta^2E = e''s'^2 + e's''$. Định thức là $e''\,e'\,s''$. Ở đây $e' = mk^2G^{-3} \ne 0$, $e'' = -3mk^2G^{-4} \ne 0$, và $s'' = 2mc\,(I_\theta^2 + 2mc)^{-3/2}$, khác $0$ với $c \ne 0$.
:::

::: solution exr:larn-discrete-second
Mọi phần tử của $\Gamma$ là một tổ hợp của $u_1, \dots, u_d$, vì $d$ lớn nhất có thể. Một tập bị chặn chỉ chứa hữu hạn phần tử của $\Gamma$. Vậy với mỗi $j$ tập các phần tử được mô tả là hữu hạn. Nó chứa $u_j$, nên nó khác rỗng, và $v_j$ tồn tại. Cho $\delta_j \in (0, 1]$ là hệ số $c_j$ của nó. Ma trận biểu diễn $v_1, \dots, v_d$ theo $u_1, \dots, u_d$ là ma trận tam giác với các phần tử đường chéo $\delta_j > 0$. Vậy các $v_j$ độc lập.

Ta chứng minh bằng quy nạp theo $j$ rằng mỗi $\gamma \in \Gamma$ có dạng $\sum_{i \le j}c_iu_i$ là một tổ hợp nguyên của $v_1, \dots, v_j$. Với $j = 0$ ta có $\gamma = 0$. Với $j \ge 1$ trừ đi một bội $mv_j$ với một số nguyên $m$ sao cho hệ số của $u_j$ rơi vào $[0, \delta_j)$. Sau đó trừ đi các bội nguyên của $u_1, \dots, u_{j - 1}$ sao cho các hệ số của chúng rơi vào $[0, 1)$. Kết quả thuộc $\Gamma$. Hệ số của $u_j$ trong nó nhỏ hơn $\delta_j$, nên hệ số này là $0$ theo cách chọn $v_j$. Do đó $\gamma - mv_j$ có dạng $\sum_{i \le j - 1}c_iu_i$, và ta áp dụng giả thiết quy nạp.
:::

::: solution exr:larn-tori-second
*Các dạng là đóng.* Với một $1$-dạng $\alpha$ và các trường, $d\alpha(X, Z) = X(\alpha(Z)) - Z(\alpha(X)) - \alpha([X, Z])$. Với $\alpha^i$ và $X_j, X_k$ các hàm $\alpha^i(X_j)$ là hằng số, và $[X_j, X_k] = 0$. Vậy $d\alpha^i(X_j, X_k) = 0$, và các $X_j$ sinh ra mỗi không gian tiếp xúc.

*Các đường cong.* Cho $c \colon [0, 1] \to Y$ là một đường cong trơn từng khúc với $c(0) = x_0$, và cho $\tau(s) \in \mathbb{R}^n$ có các thành phần $\int_0^s\alpha^i(c'(r))\,dr$. Khi đó $c' = \sum_i\tau_i'X_i(c)$. Đường cong $g^{\tau(s)}(x_0)$ thỏa mãn cùng phương trình vi phân với cùng điểm xuất phát, theo @eq:larn-orbit-map. Do tính duy nhất $c(s) = g^{\tau(s)}(x_0)$. Nói riêng $c(1) = \Theta(\tau(1))$.

*Ánh xạ.* Với $x \in Y$ chọn một đường cong $c$ từ $x_0$ đến $x$. Nó tồn tại, vì $Y$ liên thông. Điều này cũng chứng tỏ rằng $\Theta$ là toàn ánh. Nếu một đường cong khác cho $\tilde\tau(1)$, thì $\Theta(\tau(1)) = x = \Theta(\tilde\tau(1))$, và do đó $\tau(1) - \tilde\tau(1) \in \Gamma$. Vậy $\Upsilon(x) = \tau(1)$ modulo $\Gamma$ xác định tốt, và $\Theta(\Upsilon(x)) = x$. Ngược lại, đường cong $s \mapsto g^{s\sigma}(x_0)$ có $\alpha^i(c') = \sigma_i$, nên $\Upsilon(\Theta(\sigma)) = \sigma$ modulo $\Gamma$. Vậy $\Upsilon$ là nghịch đảo của ánh xạ $\mathbb{R}^n/\Gamma \to Y$ ứng với $\Theta$.

*Tính trơn.* Gần một điểm các dạng đóng $\alpha^i$ là vi phân của các hàm trơn. Vậy gần điểm này $\Upsilon$ được cho bởi các hàm trơn có các vi phân độc lập $\alpha^1, \dots, \alpha^n$. Theo @lem:larn-stabilizer-discrete và @prop:larn-discrete-subgroups, một cơ sở của $\Gamma$, được bổ sung thành một cơ sở của $\mathbb{R}^n$, đồng nhất $\mathbb{R}^n/\Gamma$ với $T^d \times \mathbb{R}^{n - d}$. Ánh xạ $\Upsilon$ là song ánh và là một vi phôi địa phương, nên nó là một vi phôi.
:::

::: solution exr:larn-two-degrees
Trên mặt compact $\mathcal{T}$ ta có tác động $g^\tau$ của $\mathbb{R}^2$, vi phôi địa phương toàn ánh $\Theta$, và nhóm đóng rời rạc $\Gamma$ (@prop:larn-action, @lem:larn-open-orbit, @lem:larn-stabilizer-discrete). $\Gamma \ne \{0\}$, vì nếu không $\Theta$ sẽ là một phép đồng phôi của $\mathbb{R}^2$ lên một không gian compact. Một tập bị chặn chỉ chứa hữu hạn phần tử của $\Gamma$, nên có một $v \ne 0$ ngắn nhất trong $\Gamma$. Khi đó $sv \notin \Gamma$ với $0 < s < 1$, nên $C$ là một đường cong kín chạy đúng một vòng với $0 \le s < 1$. Nếu $sv \in \Gamma$, thì $s$ là một số nguyên.

*Lần trở lại đầu tiên.* Cho $R$ là tập các $r > 0$ với $g^{rw}(x_0) \in C$. Giả sử rằng $R$ rỗng. Khi đó $\Theta(sv + rw)$ xác định $r$, và $s$ modulo $1$: nếu hai điểm như vậy trùng nhau, hiệu của hai giá trị của $r$ thuộc $R$ hoặc là $0$. Vậy $\mathcal{T}$ sẽ đồng phôi với $S^1 \times \mathbb{R}$, một không gian không compact. Vậy $R$ không rỗng. Nó có một phần tử nhỏ nhất $r_1$. Thật vậy, $C$ compact, nên các giới hạn của các phần tử của $R$ thỏa mãn điều kiện. Các $r > 0$ nhỏ không thuộc $R$: nếu $g^{rw}(x_0) = g^{sv}(x_0)$ với $\lvert s\rvert \le \frac12$, thì $rw - sv \in \Gamma \setminus \{0\}$. Khi $r \to 0$ các phần tử này bị chặn, nên chỉ có hữu hạn phần tử như vậy. Nhưng hệ số $r$ của $w$ sẽ nhận vô hạn giá trị.

*Xuyến.* Ta có $g^{r_1w}(x_0) = g^{-cv}(x_0)$ với một $c$ nào đó, nên $u = r_1w + cv$ nằm trong $\Gamma$. Cho
$$ \Psi(\varphi_1, \varphi_2) = \Theta\Bigl( \frac{\varphi_1}{2\pi}v + \frac{\varphi_2}{2\pi}u \Bigr) . $$
Nó có chu kỳ $2\pi$ theo cả hai góc, nó là toàn ánh, và nó là một vi phôi địa phương. Cho $sv + ru \in \Gamma$. Sau khi trừ đi một bội của $u$ ta có $0 \le r < 1$. Khi đó $g^{rr_1w}(x_0) = g^{-(s + rc)v}(x_0) \in C$ và $rr_1 < r_1$, nên $r = 0$. Khi đó $sv \in \Gamma$, và $s$ là một số nguyên. Vậy $\Psi$ là đơn ánh trên $T^2$, và nó là một vi phôi từ $T^2$ đến $\mathcal{T}$.

*Chuyển động.* $X_H = a_1X_{F_1} + a_2X_{F_2}$ với các hằng số theo @prop:larn-commuting. Chuyển động là $g^{ta}(x)$. Với $a = \frac{\nu_1}{2\pi}v + \frac{\nu_2}{2\pi}u$ nó là $\varphi(t) = \varphi(0) + t\nu$.
:::

::: solution exr:larn-action-angle-one
Cho $\mathcal{T}$ là thành phần chính quy compact của $H = E_0$, một đường cong kín, và cho $T_0$ là chu kỳ của nó. Chuyển động trên nó tuần hoàn, vì một đường cong compact liên thông với một trường không có không điểm là một quỹ đạo kín. Đây là @lem:larn-open-orbit cùng với @prop:larn-discrete-subgroups với $n = 1$. Chọn $x_0 \in \mathcal{T}$ và một $\sigma$ trơn với $H(\sigma(E)) = E$ và $\sigma(E_0) = x_0$ (@thm:sie-submersion-sections). Cho $G(t, E) = \Phi_t(\sigma(E))$. Nó xác định và trơn gần $[-T_0, 2T_0] \times \{E_0\}$. Vì $H$ không đổi dọc theo dòng, $dH(\partial_t) = 0$ và $dH(\partial_E) = 1$. Vậy
$$ (G^*\omega)(\partial_t, \partial_E) = \omega(X_H, dG(\partial_E)) = dH(dG(\partial_E)) = 1 , $$
tức là $G^*\omega = dt \wedge dE$. Vậy $G$ là một vi phôi địa phương.

*Chu kỳ.* $G(T_0, E_0) = \sigma(E_0)$. Gần $(T_0, E_0)$ ánh xạ $G$ có một nghịch đảo trơn, và giá trị của nó tại $\sigma(E)$ là $(T(E), E)$ với một hàm trơn $T$. Vậy quỹ đạo của $\sigma(E)$ khép lại sau thời gian $T(E)$. Đây là chu kỳ nhỏ nhất với $E$ gần $E_0$. Nếu không, có $E_k \to E_0$ với các chu kỳ $T_k \le \frac12T(E_k)$. Giới hạn của một dãy con là một thời gian $s$ với $0 \le s \le \frac12T_0$ và $G(s, E_0) = \sigma(E_0)$, nên $s = 0$. Nhưng $G$ là đơn ánh gần $(0, E_0)$, một mâu thuẫn.

*Các biến.* Đặt
$$ I(E) = \frac1{2\pi}\int_{E_0}^ET(s)\,ds + \text{const} , \qquad \varphi = \frac{2\pi t}{T(E)} . $$
Khi đó $d\varphi \wedge dI = \bigl( \frac{2\pi}T\,dt + (\dots)\,dE \bigr) \wedge \frac T{2\pi}\,dE = dt \wedge dE = \omega$. Các điểm $(t, E)$ và $(t + T(E), E)$ có cùng ảnh, nên $\varphi$ là một góc modulo $2\pi$. Ánh xạ từ $(\varphi, I)$ đến mặt phẳng pha là đơn ánh trên $S^1 \times D$, vì $T(E)$ là chu kỳ nhỏ nhất và $E$ là giá trị của $H$. Nó là một vi phôi địa phương, nên nó là một vi phôi lên một tập mở chứa $\mathcal{T}$. Vì $E$ chỉ phụ thuộc $I$ và $dI/dE = T/(2\pi) > 0$, ta có $\varphi' = 2\pi/T = dE/dI$ và $I' = 0$. Nếu $\omega = -d\lambda$, thì $I$ là $\frac1{2\pi}\oint\lambda$ sai khác một hằng số. Thật vậy, theo định lý Stokes hiệu của $\oint\lambda$ trên hai mức là tích phân của $dt \wedge dE$ giữa chúng, tức là $\int T\,dE$.
:::

::: solution exr:larn-top
Ở đây $I_1$ và $I_3$ là các mômen quán tính chính của @def:rigb-heavy-top, không phải các tác dụng.

Với $0 < \theta < \pi$ các góc Euler $(\varphi, \theta, \psi)$ là các tọa độ của $SO(3)$, và $p_\varphi = M_z$, $p_\psi = M_3$ theo @eq:rigb-top-integrals. Theo @eq:rigb-top-energy
$$ H = \frac{p_\theta^2}{2I_1} + \frac{(p_\varphi - p_\psi\cos\theta)^2}{2I_1\sin^2\theta} + mgl\cos\theta + \frac{p_\psi^2}{2I_3} . $$
Cả $\varphi$ lẫn $\psi$ đều không có mặt trong $H$. Vậy $\{p_\varphi, H\} = \{p_\psi, H\} = \{p_\varphi, p_\psi\} = 0$ ở đó. Các hàm $H$, $M_3$ và $M_z$ trơn trên toàn bộ $T^*SO(3)$, và các móc của chúng cũng vậy. Tập có $0 < \theta < \pi$ trù mật, nên các móc bằng không ở mọi nơi do tính liên tục.

Tập các phép quay có $\theta \in \{0, \pi\}$ là hợp của hai đường tròn trong đa tạp $SO(3)$ có số chiều 3. Nghịch ảnh của nó trong $T^*SO(3)$ có độ đo không. Ở những nơi khác, $dH$, $dp_\varphi$, $dp_\psi$ chỉ có thể phụ thuộc nếu $\partial H/\partial p_\theta = p_\theta/I_1 = 0$. Tập này cũng có độ đo không. Vậy con quay là một hệ khả tích Liouville. Chính xác hơn, các điểm phụ thuộc với $0 < \theta < \pi$ có $p_\theta = 0$ và $\partial H/\partial\theta = 0$. Đây là các tiến động đều.

Tại một trạng thái ngủ trục có phương thẳng đứng, và mômen động lượng là $M_3\mathbf{e}_3$. Dòng của $M_z$ quay vật và mômen động lượng của nó quanh trục thẳng đứng của không gian, và dòng của $M_3$ quay vật quanh trục của chính nó. Tại một trạng thái ngủ cả hai làm cùng một việc: chúng quay vật quanh phương thẳng đứng một góc $s$, và mômen động lượng vẫn là cùng một vectơ trong không gian. Vậy $X_{M_z} = X_{M_3}$ ở đó, và $dM_z = dM_3$.
:::

::: solution exr:larn-delaunay
Dạng đã cho của $\omega$ là @eq:larn-canonical với $\varphi = (\ell, g, h)$ và $I = (\Lambda, M, M_3)$, và $H$ chỉ phụ thuộc $I$. Các hàm $\Lambda, M, M_3$ giao hoán Poisson, vì các móc của các động lượng trong các tọa độ chính tắc bằng không. Chúng độc lập. Các tập mức của chúng trong tập mở đã cho là các xuyến $T^3$, compact và liên thông. Vậy đây là các biến tác dụng-góc gần mỗi xuyến.

Ánh xạ tần số là $\nu = (mk^2/\Lambda^3, 0, 0)$. Thành phần thứ nhất của nó khác $0$. Vậy $\langle z, \nu\rangle = 0$ khi và chỉ khi $z_1 = 0$, và mọi xuyến đều cộng hưởng. Mỗi quỹ đạo là đường tròn mà trên đó $\ell$ thay đổi còn $g$ và $h$ không đổi. Nó đóng, nên chính nó là tập đóng nhỏ nhất. Ma trận $\partial\nu_i/\partial I_j$ chỉ có một phần tử khác $0$, nên hệ suy biến.

Cho $\lambda = \sum p_i\,dq^i$. Khi đó $\eta = \lambda - \Lambda\,d\ell - M\,dg - M_3\,dh$ là dạng đóng, vì $d\lambda = -\omega$. Tập các giá trị của $(\Lambda, M, M_3)$ liên thông, và các đường cong $\gamma_j$ trên hai xuyến bất kỳ đồng luân với nhau. Vậy theo @thm:drc-homotopy-invariance $\oint_{\gamma_j}\eta$ là cùng một hằng số cho mọi xuyến. Do đó $\frac1{2\pi}\oint_{\gamma_1}\lambda = \Lambda + \text{const}$, và tương tự cho $M$ và $M_3$.
:::

::: solution exr:larn-liouville-note
*(a)* Theo @thm:implicit-function các phương trình $F(q, p) = a$ có một nghiệm trơn $p = w(q, a)$ gần điểm này. Với $a$ cố định đồ thị $q \mapsto (q, w(q, a))$ là một phần mở của một tập mức $M_a$. Mọi điểm của nó đều chính quy. Theo @prop:larn-lagrangian, $\omega$ bằng không trên nó. Vậy $d(\sum w_i\,dq^i)$, kéo lùi của $d\lambda = -\omega$ lên đồ thị, là $0$. Trên một hình cầu của $q$ dạng đóng này là dạng khớp theo @thm:drc-poincare-lemma. Tích phân dọc theo các đoạn thẳng từ một điểm cố định $q_0$ cho một hàm trơn theo $(q, a)$, theo @lem:li-differentiate-under.

*(b)* Vậy $S(t, q, a) = \int_{q_0}^q\sum w_i\,dq^i - E(a)t$, cộng với một hàm của $a$. Dọc theo một chuyển động với $F = a$ ta có $p = w(q(t), a)$ và $(q^i)' = \partial H/\partial p_i$. Đạo hàm của $\partial S/\partial a_j$ dọc theo nó là
$$ \frac d{dt}\frac{\partial S}{\partial a_j} = \sum_i\frac{\partial w_i}{\partial a_j}\,\frac{\partial H}{\partial p_i} - \frac{\partial E}{\partial a_j} . $$
Lấy đạo hàm $H(q, w(q, a)) = E(a)$ theo $a_j$. Điều này cho $\sum_i\frac{\partial H}{\partial p_i}\frac{\partial w_i}{\partial a_j} = \frac{\partial E}{\partial a_j}$. Vậy đạo hàm là $0$.

*(c)* Đạo hàm của $\partial S/\partial a_j$ theo $q^i$ là $\partial w_i/\partial a_j$. Ma trận $(\partial w_i/\partial a_j)$ là nghịch đảo của $(\partial F_i/\partial p_j)$, nên định thức của nó khác $0$. Theo @thm:implicit-function các phương trình $\partial S/\partial a_j(t, q, a) = b_j$ xác định $q$ như một hàm trơn của $t$ gần điểm này. Cùng với $p = w(q, a)$ đây là nghiệm tổng quát, với $2n$ hằng số $a$ và $b$.
:::

::: solution exr:larn-ellipsoid
*(a)* Lực vuông góc với $\mathcal{E}$, và pháp tuyến tại $x$ là $Bx$. Vậy $x'' = -\mu Bx$ với một hàm $\mu$. Lấy đạo hàm $\langle Bx, x\rangle = 1$ hai lần: $\langle Bx, x'\rangle = 0$ và $\langle Bx', x'\rangle + \langle Bx, x''\rangle = 0$. Cho $P = \langle Bx', x'\rangle$ và $R = \langle Bx, Bx\rangle > 0$. Khi đó $P = \mu R$ và $\mu = P/R$.

*(b)* $P' = 2\langle Bx', x''\rangle = -2\mu\langle Bx', Bx\rangle$, và $R' = 2\langle Bx, Bx'\rangle$. Vậy $P' = -\mu R' = -PR'/R$, và $(PR)' = P'R + PR' = 0$. Do đó $J = PR$ là hằng số.

*(c)* Ở đây $n = 2$. Mêtric đồng nhất $T^*\mathcal{E}$ với tập các cặp $(x, x')$, và $H = \frac12\lvert x'\rvert^2$. Theo (b), $\{J, H\} = 0$. Vậy $H$ và $J$ giao hoán Poisson, và tập mà trên đó chúng phụ thuộc phải có độ đo không.

Cố định $x$ và cho $x' \in T_x\mathcal{E}$ thay đổi. Nếu $dH$ và $dJ$ phụ thuộc tại $(x, x')$, thì các đạo hàm của hai dạng toàn phương $\lvert x'\rvert^2$ và $\langle Bx', x'\rangle$ trên mặt phẳng $T_x\mathcal{E}$ phụ thuộc tại $x'$. Nếu hạn chế của $B$ xuống mặt phẳng này không phải là một bội của mêtric, thì điều này chỉ xảy ra với $x'$ trên hai trục chính. Đây là hai đường thẳng trong mặt phẳng.

Giả sử rằng nó là một bội, $\langle By, y\rangle = c\lvert y\rvert^2$ với $y \perp Bx$. Khi đó dạng $\langle(B - c)y, y\rangle$ trên $\mathbb{R}^3$ bằng không trên một mặt phẳng. Vậy nó là tích của hai dạng tuyến tính. Ma trận của một tích như vậy suy biến, và nó không có hai trị riêng dương hoặc hai trị riêng âm. Vậy $c$ là trị riêng ở giữa $1/a_2$. Dạng $(\frac1{a_1} - c)y_1^2 - (c - \frac1{a_3})y_3^2$ bằng không trên đúng hai mặt phẳng. Vậy $Bx$ có một trong hai hướng sai khác dấu, và có bốn điểm $x$ như vậy.

Vậy các điểm phụ thuộc nằm trên bốn điểm này hoặc trên hai đường thẳng trong mỗi mặt phẳng tiếp xúc khác. Tập này có độ đo không theo định lý Fubini. Hệ khả tích. Các tập mức với $H = E > 0$ compact, vì $\mathcal{E}$ compact và $\lvert x'\rvert$ cố định. Vậy mỗi thành phần chính quy là một xuyến $T^2$, và dòng trắc địa trên nó là tựa tuần hoàn.
:::

::: solution exr:larn-compute-period
Ba bước của các trung bình cho $K = 1.854075$, và $T = 4K = 7.416299$. Bảng của @ex:larn-pendulum cho thấy các bước. Với $64$ điểm nút, $2\pi\,dI/dE$ tại $E = 0$ khác $4K$ khoảng $3.1 \cdot 10^{-5}$ với $h = 10^{-2}$, $3.1 \cdot 10^{-7}$ với $h = 10^{-3}$, và $3.1 \cdot 10^{-9}$ với $h = 10^{-4}$. Vậy sai số thay đổi như $h^2$. Với $h$ nhỏ hơn nhiều, các sai số làm tròn cỡ $10^{-16}/h$ trở nên thấy được. Hàm `PeriodFromAction` của gói `actionangle` thực hiện bước này, và phép kiểm thử của nó kiểm tra các giá trị.
:::

::: solution exr:larn-lean
Mathlib có mệnh đề lựa chọn: một nhóm con của $\mathbb{R}$ là trù mật hoặc cyclic. Giả thiết loại trừ trường hợp thứ hai.

```lean
example (G : AddSubgroup ℝ) (h : ¬ IsAddCyclic G) : Dense (G : Set ℝ) := by
  exact G.dense_or_isCyclic.resolve_right h
```
:::

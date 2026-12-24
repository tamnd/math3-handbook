---
title: "Lời giải"
source: content/G12-lie-groups/07-peter-weyl-theorem/solutions.md
source_hash: "ed21c7be"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pewe-opening
1. Trên xích đạo. Một trục nằm ngang có $n_3 = 0$, nên độ cao $n_3^2$ là $0$ theo @eq:pewe-first-height.
2. Nó là trung bình của $n_3^2$. Ba tọa độ của $\mathbf{n}$ có cùng phân phối, và $n_1^2 + n_2^2 + n_3^2 = 1$. Vậy trung bình là $\frac13$.
3. Theo @eq:pewe-two-turns, xác suất là $\int_0^{\pi/2} \frac12\sin\frac\theta2 \, d\theta = 1 - \frac{\sqrt2}2 \approx 0.2929$. Với độ đo Haar, nó là $\frac1\pi(\frac\pi2 - 1) = \frac12 - \frac1\pi \approx 0.1817$.
:::

::: answer chk:pewe-orthogonality
1. Theo bổ đề Schur, mỗi biểu diễn bất khả quy có số chiều $1$. Vậy nó là một đồng cấu $G \to U(1)$, và định lý nói rằng các đồng cấu khác nhau $G \to U(1)$ trực chuẩn trong $L^2(G)$.
2. Hằng số $1$ là hệ số của biểu diễn tầm thường, và $\varphi$ trực giao với nó.
3. Số $3$ chỉ là tổng của các bình phương của các số nguyên dương dưới dạng $1 + 1 + 1$. Vậy $U$ có ba phần bất khả quy, và không có hai phần nào đẳng cấu với nhau.
:::

::: answer chk:pewe-convolution
1. Nó là hàm hằng với giá trị $\int_G h \, dg$.
2. Mỗi điểm có độ đo $\frac1N$, nên $(T_kh)(g) = \frac1N \cdot N \cdot h(g) = h(g)$. Vậy $T_k$ là ánh xạ đồng nhất. Không gian $L^2(G)$ có số chiều hữu hạn $N$, và ở đó mỗi ánh xạ tuyến tính là compact.
3. Ta có $(\chi_V * h)(g) = \int \chi_V(gy^{-1})\,h(y) \, dy$ và $(h * \chi_V)(g) = \int h(y)\,\chi_V(y^{-1}g) \, dy$. Các phần tử $gy^{-1}$ và $y^{-1}g$ liên hợp với nhau, vì $y(y^{-1}g)y^{-1} = gy^{-1}$. Vậy $\chi_V$ có cùng giá trị tại cả hai.
:::

::: answer chk:pewe-theorem
1. Trong công thức $f_j = \lambda_j^{-1}\,k * f_j$, công thức cho thấy $f_j$ liên tục, và trong việc $E_j$ có số chiều hữu hạn. Hạt nhân của $T_k$ có thể có số chiều vô hạn.
2. Nếu $\widehat G$ hữu hạn thì $\mathcal{R}(G)$ là một tổng của hữu hạn không gian $\mathcal{M}(V)$, nên nó có số chiều hữu hạn. Nhưng nó tách các điểm của $G$ theo phần 3 của định lý. Một đại số các hàm chứa các hằng số và tách $n$ điểm nhận các giá trị tùy ý tại các điểm này. Vậy số chiều của nó ít nhất là $n$, với mỗi $n$.
3. $f$ trực giao với $\mathcal{R}(G)$, mà không gian này trù mật trong $L^2(G)$. Vậy $\lVert f \rVert = 0$. Vì $f$ liên tục và các tập mở khác rỗng có độ đo dương, $f = 0$.
:::

::: answer chk:pewe-faithful
1. Các biểu diễn với $m$ lẻ. Phần tử $-I$ tác động bởi $(-1)^m$, nên với $m$ chẵn, hạt nhân không phải là $\{I\}$. Với $m$ lẻ, ma trận đường chéo có các phần tử $e^{\pm it}$ có các trị riêng $e^{ijt}$ với $j = m, m - 2, \dots, -m$. Nếu tất cả chúng là $1$ thì $e^{it} = 1$, vì $j = 1$ có xuất hiện. Mỗi phần tử của $SU(2)$ liên hợp với một ma trận đường chéo, nên hạt nhân là $\{I\}$.
2. Cho $(z, w)$ tác động lên $\mathbb{C}^2$ bởi ma trận đường chéo có các phần tử $z$ và $w$. Một biểu diễn có số chiều $1$ là một đặc trưng $z^aw^b$. Với $(a, b) \ne (0, 0)$, hạt nhân của nó chứa mọi $(e^{ibt}, e^{-iat})$, và với $(0, 0)$, hạt nhân là cả nhóm. Vậy số chiều nhỏ nhất là $2$.
3. Theo bổ đề Schur, mỗi phần tử của tâm tác động bởi một vô hướng có giá trị tuyệt đối $1$. Vậy tâm đẳng cấu với một nhóm con đóng của $U(1)$. Nó là $U(1)$ hoặc một nhóm cyclic hữu hạn.
:::

::: answer chk:pewe-plancherel
1. $f$ là một hàm lớp, nên $\hat f(V)$ là một vô hướng với vết $\langle \chi_V, \chi_U \rangle$. Do đó $\hat f(U) = \frac1{d_U}I$, và $\hat f(V) = 0$ với $V \ne U$.
2. Các biểu diễn bất khả quy là $e^{imt}$, và $\hat f(V)$ là số $c_m$. Vậy nó nói rằng $\frac1{2\pi}\int_0^{2\pi} |f|^2 \, dt = \sum_m |c_m|^2$, tức là đẳng thức Parseval.
3. $f$ là hằng số. Các liên hợp của các hàm $\varphi$ là các hệ số của mọi biểu diễn bất khả quy không tầm thường. Vậy $f$ trực giao với tất cả chúng, và trong chuỗi của nó chỉ còn lại số hạng của biểu diễn tầm thường. Khi đó $f = \int_G f \, dg$ trong $L^2(G)$, và tại mọi điểm do tính liên tục.
:::

::: answer chk:pewe-unitary
1. Một lần, theo @ex:pewe-regular với $d_V = 1$. Không gian con này gồm các hàm hằng.
2. Trong tọa độ cực, $f(r, \varphi - t) = e^{imt}f(r, \varphi)$. Vậy đây là các hàm $f = h(r)\,e^{-im\varphi}$ với $\int_0^\infty |h(r)|^2 \, r \, dr < \infty$.
3. Trong tích phân trên $G$ ở @eq:pewe-integrated, vốn cần tổng khối lượng hữu hạn của $\mu_G$, và trong việc xấp xỉ $k$ bằng một hàm biểu diễn.
:::

::: answer chk:pewe-frobenius
1. Số lần là $\dim V_m^T$. Nhóm $T$ tác động lên $V_m$ với các trọng $m, m - 2, \dots, -m$, mỗi trọng một lần. Trọng $0$ xuất hiện khi $m$ chẵn, và chỉ khi đó. Vậy mỗi $V_m$ với $m$ chẵn xuất hiện một lần, và các biểu diễn khác không xuất hiện. Điều này hợp lý, vì $SU(2)/T = S^2$.
2. Mọi vectơ đều được $H$ giữ cố định, nên $V$ xuất hiện $d_V$ lần. Đây là @ex:pewe-regular, với các phép tịnh tiến trái.
3. Số chiều của không gian các vectơ cố định là trung bình của $\chi_{2l}$ trên $D$ (@cor:pewe-characters). Một phép xoay nửa vòng có $\chi_{2l}(180^\circ) = (-1)^l$. Vậy số lần là $\frac14(2l + 1 + 3(-1)^l)$. Với $l = 0, 1, 2, 3, 4$, đó là $1, 0, 2, 1, 3$.
:::

::: answer chk:pewe-random-walk
1. $\chi_{2l}(180^\circ) = (-1)^l$, nên $r_l = \frac{(-1)^l}{2l + 1}$. Các giá trị tuyệt đối giống như với các phép xoay góc $90^\circ$. Vậy bước ngẫu nhiên này có cùng các số $B_n$ và cùng các cận trên.
2. Bảy. Ta có $\frac12\sqrt{B_6} \approx 0.00206$ và $\frac12\sqrt{B_7} \approx 0.00069$.
3. $0$ hoặc $1$. Trung bình của $g$ trên $N$ là phép chiếu trực giao lên $V^N$. Không gian này bất biến dưới $G$, vì $N$ chuẩn tắc. Vậy nó là $\{0\}$ hoặc $V$.
:::

## Bài tập

::: solution exr:pewe-circle
Theo @ex:pewe-circle-coefficients, các biểu diễn bất khả quy là $e^{imt}$ với $m \in \mathbb{Z}$, và $\mathcal{M}(V) = \mathbb{C}e^{imt}$. Các hàm liên tục trên $U(1)$ là các hàm liên tục có chu kỳ $2\pi$, và $\int_G f \, dg = \frac1{2\pi}\int_0^{2\pi} f \, dt$.

*Peter và Weyl.* Phần 1: mỗi hàm liên tục có chu kỳ $2\pi$ là một giới hạn đều của các đa thức lượng giác. Phần 2: các đa thức này trù mật trong $L^2$. Phần 3: nếu $0 < t < 2\pi$ thì $e^{imt} \ne 1$ với một $m$ nào đó, chẳng hạn $m = 1$.

*Chuỗi Fourier.* Các hàm $e^{imt}$ là một hệ trực chuẩn đầy đủ. Với $c_m = \frac1{2\pi}\int_0^{2\pi} f(t)\,e^{-imt} \, dt$, ta có $f = \sum_m c_me^{imt}$ trong $L^2$ và $\lVert f \rVert^2 = \sum_m |c_m|^2$. Các hệ số của một tích chập $f * h$ là các tích của các hệ số của $f$ và $h$.

*Hàm lớp.* Nhóm này abel, nên mỗi hàm là một hàm lớp. Hệ quả nói cùng một điều như định lý.
:::

::: solution exr:pewe-su2-entries
Ta cần trung bình của $\overline{\varphi}\,\psi$ với hai phần tử $\varphi$, $\psi$ của ma trận. Với hai phần tử khác nhau, tích này, sai khác dấu, là $\cos^2\eta$, $\sin^2\eta$ hoặc $\cos\eta\sin\eta$ nhân với một trong các hàm $e^{\pm 2i\xi}$, $e^{\pm 2i\zeta}$, $e^{\pm i\xi \pm i\zeta}$. Chẳng hạn, $\bar a \cdot \bar a = \cos^2\eta \, e^{-2i\xi}$ với các phần tử $a$ và $\bar a$, và $\bar a b = \cos\eta\sin\eta \, e^{i(\zeta - \xi)}$. Tích phân theo $\xi$ hoặc theo $\zeta$ là $0$. Điều này phù hợp với @eq:pewe-orthogonality, vì với các phần tử khác nhau $\langle v', v \rangle\langle w, w' \rangle = 0$.

Với các phần tử bằng nhau, trung bình là
$$ \int_0^{\pi/2} \cos^2\eta\,\sin 2\eta \, d\eta = \int_0^{\pi/2} 2\cos^3\eta\,\sin\eta \, d\eta = \tfrac12 , \qquad \int_0^{\pi/2} \sin^2\eta\,\sin 2\eta \, d\eta = \tfrac12 . $$
Đây là $1/d_V$ với $d_V = 2$.
:::

::: solution exr:pewe-tensor
Các tensor $v \otimes w$ sinh ra $V \otimes W$. Vậy các hệ số $\langle v \otimes w, g(v' \otimes w') \rangle = \langle v, gv' \rangle\langle w, gw' \rangle$ sinh ra $\mathcal{M}(V \otimes W)$. Đây là các tích $\varphi\psi$ của các hệ số của $V$ và $W$. Các hàm $\varphi \in \mathcal{M}(V)$ và $\psi \in \mathcal{M}(W)$ là các tổng của những hệ số như vậy, nên mỗi tích $\varphi\psi$ thuộc không gian sinh này.

Với $V = W = \mathbb{C}^2$, đây là không gian sinh bởi các tích của hai trong các phần tử $a$, $b$, $-\bar b$, $\bar a$. Sai khác dấu, đó là mười hàm
$$ a^2, \; b^2, \; \bar a^2, \; \bar b^2, \; ab, \; a\bar b, \; \bar ab, \; \bar a\bar b, \; a\bar a, \; b\bar b . $$
Theo @eq:pewe-chi, đặc trưng của $V_1 \otimes V_1$ là $(2\cos\frac\theta2)^2 = 2 + 2\cos\theta = \chi_2 + \chi_0$. Vậy $V_1 \otimes V_1 \cong V_2 \oplus V_0$, và $\mathcal{M}(V_1 \otimes V_1)$ có số chiều $9 + 1 = 10$. Do đó mười hàm này là một cơ sở. Hằng số $1 = a\bar a + b\bar b$ thuộc không gian sinh, đúng như phải thế.
:::

::: solution exr:pewe-character-convolution
@eq:pewe-character-convolution với $\varphi = \chi_{V'}$ cho $\chi_V * \chi_V = \frac1{d_V}\chi_V$, và $\chi_V * \chi_{V'} = 0$ với $V \ne V'$ trong $\widehat G$.

Cho $f = \sum_V a_V\chi_V$ là một tổng hữu hạn. Khi đó $f * f = \sum_V \frac{a_V^2}{d_V}\chi_V$. Các đặc trưng độc lập tuyến tính, nên $f * f = f$ có nghĩa là $a_V^2 = d_Va_V$ với mỗi $V$. Vậy $a_V$ là $0$ hoặc $d_V$. Các nghiệm là các tổng $\sum_{V \in F} d_V\chi_V$ trên các tập hữu hạn $F \subseteq \widehat G$.
:::

::: solution exr:pewe-abelian
Cho $x, y \in G$ và $c = xyx^{-1}y^{-1}$. Trên một không gian có số chiều $1$, các phần tử $x$ và $y$ tác động bởi các số, nên $c$ tác động bởi $1$. Do đó $c$ tác động như ánh xạ đồng nhất trên mỗi biểu diễn bất khả quy. Theo phần 3 của @thm:pewe-peter-weyl, $c = e$, nên $xy = yx$.
:::

::: solution exr:pewe-finite
Mỗi điểm có độ đo $\frac1N$, và $L^2(G)$ là không gian mọi hàm trên $G$. Số chiều của nó là $N$. Theo @thm:pewe-plancherel, nó có một cơ sở với $d_V^2$ phần tử ứng với mỗi $V \in \widehat G$. Vậy $\sum_V d_V^2 = N$.

Một hàm lớp là một hàm hằng trên mỗi lớp liên hợp. Vậy không gian các hàm lớp có số chiều $c$. Theo @cor:pewe-class-functions, các đặc trưng $\chi_V$ với $V \in \widehat G$ là một cơ sở của nó. Vậy $\widehat G$ có $c$ phần tử.

Nhóm các hoán vị của ba vật có $N = 6$ phần tử và ba lớp: phần tử đơn vị, ba phép chuyển vị và hai chu trình có độ dài $3$. Cách duy nhất để viết $6$ thành tổng của ba bình phương của các số nguyên dương là $1 + 1 + 4$. Vậy các số chiều là $1$, $1$ và $2$.
:::

::: solution exr:pewe-cp2
Nhóm $SU(3)$ tác động lên các đa thức bởi $(gp)(z) = p(g^{-1}z)$. Viết $D = \sum_i \frac{\partial^2}{\partial z_i\partial\bar z_i}$. Đây là một phần tư của toán tử Laplace của $\mathbb{R}^6 = \mathbb{C}^3$, nên nó giao hoán với các ánh xạ unita. Do đó $\mathcal{H}_k$ bất biến.

1\. Với $p = \sum c_{\alpha\beta}z^\alpha\bar z^\beta$ và $q = \sum d_{\alpha\beta}z^\alpha\bar z^\beta$, cho $[p, q] = \sum \alpha!\,\beta!\;\overline{c_{\alpha\beta}}\,d_{\alpha\beta}$. Đây là một tích vô hướng trên các đa thức. Đối với nó, phép nhân với $z_i$ là toán tử liên hợp của $\frac{\partial}{\partial z_i}$, vì $(\alpha_i + 1)\,\alpha! = (\alpha + \varepsilon_i)!$, ở đó $\varepsilon_i$ là đa chỉ số có $1$ ở vị trí $i$. Điều tương tự đúng với $\bar z_i$. Vậy phép nhân với $|z|^2 = \sum_i z_i\bar z_i$ từ $\mathcal{P}_{k-1}$ đến $\mathcal{P}_k$ là toán tử liên hợp của $D \colon \mathcal{P}_k \to \mathcal{P}_{k-1}$. Vì thế hạt nhân $\mathcal{H}_k$ của $D$ là phần bù trực giao của $|z|^2\mathcal{P}_{k-1}$ trong $\mathcal{P}_k$.

Có $\binom{k+2}2$ đơn thức bậc $k$ với ba biến, nên $\dim\mathcal{P}_k = \binom{k+2}2^2$. Phép nhân với $|z|^2$ là đơn ánh. Vậy
$$ \dim\mathcal{H}_k = \tbinom{k+2}2^2 - \tbinom{k+1}2^2 = \tfrac{(k+1)^2}4\big( (k + 2)^2 - k^2 \big) = (k + 1)^3 . $$

2\. Các phần tử của $H$ là các ma trận khối với $A \in U(2)$ và phần tử $(\det A)^{-1}$ ở vị trí $(3, 3)$. Cho $p \in \mathcal{P}_k$ được $H$ giữ cố định. Viết $p = \sum_{j,l} p_{jl}\,z_3^j\bar z_3^l$, ở đó $p_{jl}$ là một đa thức theo $z_1, z_2, \bar z_1, \bar z_2$ bậc $k - j$ theo $z$ và bậc $k - l$ theo $\bar z$. Phần tử với $A = e^{it}I$ nhân số hạng $(j, l)$ với $e^{-it((k-j) - (k-l))}e^{2it(j-l)} = e^{3it(j-l)}$. Vậy chỉ các số hạng với $j = l$ xuất hiện. Các phần tử với $A \in SU(2)$ cho thấy $p_{jj}$ bất biến dưới $SU(2)$. Nhóm này bắc cầu trên mỗi mặt cầu $|z_1|^2 + |z_2|^2 = r^2$. Vậy $p_{jj}$ chỉ phụ thuộc vào $r$, và nó thuần nhất bậc $2(k - j)$. Do đó $p_{jj} = c_j\,(|z_1|^2 + |z_2|^2)^{k-j}$. Đảo lại, $k + 1$ đa thức $|z_3|^{2j}(|z_1|^2 + |z_2|^2)^{k-j}$ với $0 \le j \le k$ được $H$ giữ cố định, và chúng độc lập tuyến tính.

3\. Một đa thức $p \in \mathcal{P}_k$ thỏa mãn $p(e^{it}z) = p(z)$. Vậy các giá trị của nó trên mặt cầu đơn vị $S^5$ là một hàm trên $\mathbb{CP}^2$, tức là hàm $g \mapsto p(g\mathbf{e}_3)$ trong $L^2(G/H)$. Ánh xạ từ $\mathcal{P}_k$ đến các hàm là một $G$-ánh xạ đơn ánh, vì $p$ thuần nhất và một đa thức triệt tiêu trên $\mathbb{C}^3$ là $0$. Trên $S^5$, ta có $|z|^2 = 1$. Theo bước 1, không gian các hàm của $\mathcal{P}_k$ là tổng của các không gian các hàm của $\mathcal{H}_0, \dots, \mathcal{H}_k$.

Hợp của các không gian $\mathcal{P}_k$ trên $S^5$ là một đại số có các hằng số và đóng với phép lấy liên hợp. Nó tách các điểm của $\mathbb{CP}^2$, vì với một vectơ đơn vị $z$, các số $z_i\bar z_j$ là các phần tử của phép chiếu lên đường thẳng $\mathbb{C}z$. Theo @thm:sw-complex, nó trù mật trong $C(\mathbb{CP}^2)$, và do đó trong $L^2(\mathbb{CP}^2)$.

Phép tách trong bước 1 bất biến dưới $G$, và $|z|^2$ bất biến. Vậy $\dim\mathcal{H}_k^H = \dim\mathcal{P}_k^H - \dim\mathcal{P}_{k-1}^H = (k + 1) - k = 1$. Mỗi phần bất khả quy $W$ của $\mathcal{H}_k$ xuất hiện trong $L^2(G/H)$, nên $W^H \ne \{0\}$ theo @thm:pewe-frobenius. Vì $\dim\mathcal{H}_k^H = 1$, chỉ có một phần, và $\mathcal{H}_k$ bất khả quy. Với $k \ne k'$, các số chiều khác nhau, nên $\mathcal{H}_k \not\cong \mathcal{H}_{k'}$. Theo bổ đề Schur, phép chiếu trực giao từ $\mathcal{H}_k$ đến $\mathcal{H}_{k'}$ là $0$. Vậy các không gian này đôi một trực giao.
:::

::: solution exr:pewe-random-angle
Phân phối của một bước bất biến dưới phép liên hợp. Trung bình của $\chi_{2l}$ là trung bình theo góc, nên
$$ r_l = \frac1{2l + 1}\int_0^\pi \chi_{2l}(\theta)\,w(\theta) \, d\theta . $$
Với $w = \frac1\pi$, mọi số hạng $2\cos j\theta$ của $\chi_{2l}$ có tích phân $0$. Vậy $r_l = \frac1{2l + 1}$. Đây là các giá trị tuyệt đối của các nhân tử với các phép xoay góc $90^\circ$. Vậy $B_n$ và cận trên là như nhau.

Cho $r_l = 0$ với mọi $l \ge 1$. Hàm $w_0 = (1 - \cos\theta)/\pi$ cũng có tính chất này, vì nó ứng với độ đo Haar. Vậy $\int \chi_{2l}w \, d\theta = \int \chi_{2l}w_0 \, d\theta$ với mọi $l \ge 0$. Các hàm $\chi_0$ và $\chi_{2l} - \chi_{2l-2} = 2\cos l\theta$ sinh ra mọi đa thức của $\cos\theta$, và theo @cor:sw-trigonometric, các đa thức này trù mật trong các hàm liên tục trên $[0, \pi]$. Vậy $w$ và $w_0$ cho mỗi hàm liên tục cùng một tích phân, và $w = w_0$ hầu khắp nơi. Chỉ với mật độ $(1 - \cos\theta)/\pi$ thì mọi nhân tử với $l \ge 1$ đều là $0$. Khi đó một bước đã có phân phối $\mu_G$.
:::

::: solution exr:pewe-countable
Theo @cor:pewe-faithful, ta có thể lấy $G$ là một nhóm con đóng của $U(n)$. Cho $Q$ là tập mọi đa thức của các phần tử $g_{ij}$ và $\overline{g_{ij}}$ mà các hệ số có phần thực và phần ảo hữu tỷ. Tập này đếm được. Các đa thức với hệ số phức tùy ý là một đại số có các hằng số và đóng với phép lấy liên hợp, và nó tách các điểm của $G$. Vậy chúng trù mật trong $C(G)$ theo @thm:sw-complex. Các phần tử ma trận có giá trị tuyệt đối nhiều nhất là $1$. Vậy một thay đổi nhỏ của các hệ số chỉ thay đổi đa thức rất ít theo chuẩn cực đại, và $Q$ cũng trù mật trong $C(G)$.

Theo @thm:rmk-cc-dense, $C(G)$ trù mật trong $L^2(G)$, nên $Q$ trù mật trong $L^2(G)$. Xếp $Q$ thành một dãy, và bỏ đi mỗi phần tử là một tổ hợp tuyến tính của các phần tử đứng trước nó. Sau đó áp dụng phương pháp Gram-Schmidt. Kết quả là một hệ trực chuẩn đếm được có không gian sinh trù mật, nên nó đầy đủ.
:::

::: solution exr:pewe-infinite-torus
Một phần tử của $G$ là một dãy $z = (z_1, z_2, \dots)$ trong $S^1$. Với $m = (m_1, \dots, m_r) \in \mathbb{Z}^r$, hàm $\chi_m(z) = z_1^{m_1} \cdots z_r^{m_r}$ là một đồng cấu liên tục $G \to U(1)$. Các tích và các liên hợp của những hàm như vậy lại thuộc loại này, và chúng tách các điểm của $G$. Vậy không gian sinh bởi chúng trù mật trong $C(G)$ theo @thm:sw-complex, và nó trù mật trong $L^2(G)$.

$G$ là nhóm abel, nên mỗi biểu diễn bất khả quy có số chiều $1$. Nếu một trong chúng không đẳng cấu với một $\chi_m$ nào thì đặc trưng của nó sẽ trực giao với mọi $\chi_m$, và nó sẽ là $0$. Đây là một mâu thuẫn. Vậy $\widehat G$ là tập các $\chi_m$, với mọi $r$.

Một biểu diễn $V$ có số chiều hữu hạn là một tổng của hữu hạn $\chi_m$. Vậy có $r$ sao cho chỉ các tọa độ $z_1, \dots, z_r$ tác động lên $V$. Phần tử với $z_{r+1} = -1$ và mọi tọa độ khác bằng $1$ tác động như ánh xạ đồng nhất. Vậy $V$ không trung thành.
:::

::: solution exr:pewe-even
Nếu $\varphi$ là một hệ số của một biểu diễn $V$ của $SO(3)$ thì $\varphi \circ \rho$ là một hệ số của biểu diễn của $SU(2)$ trên $V$ qua $\rho$. Nó chẵn vì $\rho(-g) = \rho(g)$. Ánh xạ là đơn ánh vì $\rho$ là toàn ánh.

Cho $\psi \in \mathcal{R}(SU(2))$ là hàm chẵn, và viết $\psi = \sum_m \psi_m$ với $\psi_m \in \mathcal{M}(V_m)$. Vì $-I$ tác động lên $V_m$ bởi $(-1)^m$, ta có $\psi_m(-g) = (-1)^m\psi_m(g)$. Vậy $0 = \psi(g) - \psi(-g) = 2\sum_{m \text{ lẻ}} \psi_m(g)$. Các $\psi_m$ đôi một trực giao, nên $\psi_m = 0$ với $m$ lẻ. Với $m$ chẵn, biểu diễn $V_m$ đến từ một biểu diễn của $SO(3)$, nên $\psi_m = \varphi_m \circ \rho$ với $\varphi_m \in \mathcal{R}(SO(3))$. Do đó $\psi = \big( \sum_m \varphi_m \big) \circ \rho$.

Tương tự, một hàm lẻ trong $\mathcal{R}(SU(2))$ là một tổng của các hệ số của các $V_m$ với $m$ lẻ, và mọi hệ số này đều lẻ. Vậy đúng các $V_m$ với $m$ lẻ, có số chiều chẵn, xuất hiện.
:::

::: solution exr:pewe-limit
Theo @lem:pewe-small-kernel, với mỗi $j \ge 1$ có một biểu diễn $U_j$ mà hạt nhân chứa trong hình cầu tâm $e$ bán kính $\frac1j$. Cho $N_j$ là hạt nhân của $U_1 \oplus \dots \oplus U_j$. Đây là các nhóm con chuẩn tắc đóng với $N_j \supseteq N_{j+1}$, và $\bigcap_j N_j = \{e\}$. Với một tích vô hướng bất biến, ta được một đồng cấu liên tục đơn ánh từ $G/N_j$ đến một nhóm unita. $G/N_j$ compact, nên đây là một phép đồng phôi lên ảnh của nó, mà ảnh này là một nhóm con đóng và là một nhóm Lie compact (@thm:gsub-closed-subgroup).

Cho $L$ là nhóm các dãy trong bài tập, xem như một không gian con của tích các nhóm $G/N_j$. Ánh xạ $\Phi(g) = (gN_1, gN_2, \dots)$ là một đồng cấu liên tục đến $L$. Hạt nhân của nó là $\bigcap_j N_j = \{e\}$, nên $\Phi$ là đơn ánh.

$\Phi$ là toàn ánh: cho $(x_j) \in L$. Mỗi $x_j$ là một lớp kề của $N_j$, nên nó là một tập con compact khác rỗng của $G$. Việc $x_{j+1}$ được đưa đến $x_j$ có nghĩa là $x_{j+1} \subseteq x_j$. Vậy $x_1 \supseteq x_2 \supseteq \cdots$ là các tập compact khác rỗng, và giao của chúng chứa một $g$ nào đó. Khi đó $gN_j = x_j$ với mọi $j$.

Vậy $\Phi$ là một song ánh liên tục từ một không gian compact đến một không gian Hausdorff. Ánh xạ ngược của nó liên tục.
:::

::: solution exr:pewe-uniform
Cho dãy phân bố đều, và cho $\varphi$ là một hệ số của một biểu diễn bất khả quy không tầm thường. Khi đó $\int_G \varphi \, dg = 0$, vì $\varphi$ trực giao với các hằng số. Vậy các trung bình của $\varphi(x_n)$ tiến đến $0$.

Đảo lại, cho các trung bình tiến đến $0$ với mọi $\varphi$ như vậy. Với hằng số $1$, mọi trung bình là $1$. Mỗi $\psi \in \mathcal{R}(G)$ là một tổ hợp tuyến tính của $1$ và của các hàm $\varphi$ thuộc loại này, nên $\frac1N\sum_{n \le N} \psi(x_n) \to \int_G \psi \, dg$. Với $f \in C(G)$ và $\varepsilon > 0$, chọn $\psi \in \mathcal{R}(G)$ với $\lVert f - \psi \rVert_\infty \le \varepsilon$ (@thm:pewe-peter-weyl). Khi đó
$$ \Big| \frac1N\sum_{n \le N} f(x_n) - \int_G f \, dg \Big| \le 2\varepsilon + \Big| \frac1N\sum_{n \le N} \psi(x_n) - \int_G \psi \, dg \Big| , $$
và vế phải nhỏ hơn $3\varepsilon$ với $N$ lớn.

Với $x = e^{i\alpha} \in U(1)$ và $m \ne 0$, ta cần các trung bình của $x^{mn}$. Nếu $x^m \ne 1$ thì $\big| \sum_{n \le N} x^{mn} \big| \le 2/|x^m - 1|$, và các trung bình tiến đến $0$. Nếu $x^m = 1$ thì mọi trung bình là $1$. Vậy $x, x^2, x^3, \dots$ phân bố đều khi và chỉ khi $x$ không phải là một căn của đơn vị, tức là khi $\frac\alpha{2\pi}$ vô tỷ.
:::

::: solution exr:pewe-dense
1\. Các lũy thừa của $x$ giao hoán với nhau. Nếu chúng trù mật thì mọi phần tử của $SU(2)$ sẽ giao hoán với nhau, do tính liên tục. Nhưng $ij = k$ và $ji = -k$.

2\. Ta có $(3 + 4i)^2 = -7 + 24i = (3 + 4i) + 5(-2 + 4i)$. Cho $(3 + 4i)^n = (3 + 4i) + 5u$, ở đó $u$ có các tọa độ nguyên. Khi đó
$$ (3 + 4i)^{n+1} = (3 + 4i)^2 + 5u(3 + 4i) = (3 + 4i) + 5\big( -2 + 4i + u(3 + 4i) \big) . $$
Vậy theo quy nạp, mọi $(3 + 4i)^n - (3 + 4i)$ với $n \ge 1$ có các tọa độ chia hết cho $5$. Nếu $a^n = 1$ với $n \ge 1$ thì $(3 + 4i)^n = 5^n$ sẽ có các tọa độ chia hết cho $5$, và $3 + 4i$ cũng vậy. Điều này sai.

Vậy $a = e^{i\alpha}$ không phải là một căn của đơn vị. Theo @exr:pewe-uniform, các lũy thừa của nó phân bố đều trên đường tròn $C_i = \{\cos t + i\sin t\}$, nên chúng trù mật trong đó. Phép tính tương tự với $j$ thay cho $i$ cho thấy các lũy thừa của $b$ trù mật trong $C_j = \{\cos t + j\sin t\}$.

Cho $H$ là bao đóng của tập mọi tích của các lũy thừa $a^n$ và $b^n$ với $n \in \mathbb{Z}$. Tập này là một nhóm con, nên $H$ là một nhóm con đóng, và nó là một nhóm Lie (@thm:gsub-closed-subgroup). Nó chứa $C_i$ và $C_j$. Vậy đại số Lie của nó chứa $i$ và $j$ và cả $[i, j] = ij - ji = 2k$. Đây là toàn bộ đại số Lie của $SU(2)$, nên $H$ chứa một lân cận của $1$. Do đó $H$ là tập mở. Nó cũng đóng, và $SU(2) = S^3$ liên thông. Vậy $H = SU(2)$. Các lũy thừa âm không cần thiết, vì $a^{-1}$ và $b^{-1}$ là các giới hạn của các lũy thừa dương.
:::

::: solution exr:pewe-tannaka
*Bước 1: các tổng và các vectơ cố định.* Các phép nhúng của $V$ và $V'$ vào $V \oplus V'$ là các $G$-ánh xạ. Vậy $u_{V \oplus V'} = u_V \oplus u_{V'}$. Nếu mỗi $g \in G$ tác động như ánh xạ đồng nhất trên $W$ thì mỗi $w \in W$ cho một $G$-ánh xạ $\mathbb{C} \to W$, $c \mapsto cw$. Vậy $u_Ww = w$, và $u_W = I$.

*Bước 2: $u_V$ là unita.* Chọn một tích vô hướng bất biến trên $V$. Ánh xạ $s \colon \overline V \otimes V \to \mathbb{C}$, $s(\bar v \otimes w) = \langle v, w \rangle$, là tuyến tính, và nó là một $G$-ánh xạ. Vậy
$$ \langle u_Vv, u_Vw \rangle = s\big( u_{\overline V}\bar v \otimes u_Vw \big) = s\big( u_{\overline V \otimes V}(\bar v \otimes w) \big) = u_{\mathbb{C}}\,s(\bar v \otimes w) = \langle v, w \rangle . $$

*Bước 3: $u_V = \rho(g)$ với một $g$ nào đó.* Ở đây $\rho \colon G \to U(V)$ là biểu diễn. Cho $K = \rho(G)$ và $u = u_V$, và giả sử $u \notin K$. Khi đó $K$ và $Ku$ là các tập con compact rời nhau của $U(V)$. Hàm bằng $0$ trên $K$ và bằng $1$ trên $Ku$ liên tục trên $K \cup Ku$. Theo @thm:sw-complex, có một đa thức $F$ của các phần tử ma trận và các liên hợp của chúng sao cho $|F| \le \frac14$ trên $K$ và $|F - 1| \le \frac14$ trên $Ku$.

Như trong chứng minh của @prop:pewe-algebra, có một tổng $W$ của các tích tensor của các bản sao của $V$ và $\overline V$ và của các biểu diễn tầm thường $\mathbb{C}$, và có $p, q \in W$, sao cho
$$ F(x) = \langle p, x_Wq \rangle \qquad \text{với mọi } x \in U(V) . $$
Ở đây $x_W$ là ánh xạ trên $W$ mà ta được từ $x$ trên $V$, $\bar x$ trên $\overline V$ và $1$ trên $\mathbb{C}$. Với $x = \rho(g)$, nó là $g|_W$. Với $x = u$, nó là $u_W$, theo các giả thiết và Bước 1. Vậy với $x = \rho(g)u$, nó là $g|_Wu_W$.

Trung bình $P = \int_G g|_W \, dg$ là phép chiếu lên không gian $W^G$ các vectơ cố định, và nó là một $G$-ánh xạ. Vậy $Pu_W = u_WP$, và $u_WP = P$ theo Bước 1. Do đó
$$ \int_G F(\rho(g)u) \, dg = \langle p, Pu_Wq \rangle = \langle p, Pq \rangle = \int_G F(\rho(g)) \, dg . $$
Vế trái cách $1$ nhiều nhất $\frac14$, và vế phải cách $0$ nhiều nhất $\frac14$. Đây là một mâu thuẫn. Vậy $u_V \in \rho(G)$.

*Bước 4: một $g$ chung cho mọi $V$.* Với mỗi $V$, cho $K_V$ là tập mọi $g \in G$ với $g|_V = u_V$. Nó đóng, và nó khác rỗng theo Bước 3. Theo Bước 1, $K_{V_1} \cap \dots \cap K_{V_r} = K_{V_1 \oplus \dots \oplus V_r}$, nên hữu hạn tập trong số này có một điểm chung. Vì $G$ compact, tất cả chúng có một điểm chung $g$. Khi đó $u_V = g|_V$ với mọi $V$.

*Tính duy nhất.* Nếu $g$ và $g'$ có tính chất này thì $g^{-1}g'$ tác động như ánh xạ đồng nhất trên mỗi $V$. Vậy $g = g'$ theo phần 3 của @thm:pewe-peter-weyl.
:::

::: solution exr:pewe-planes
Cho $h$ là một bước, và $T = \operatorname{tr} h = n - 2a$. Phân phối của $h$ không đổi nếu ta liên hợp $h$ bằng một phần tử của $O(n)$. Ta lấy $n \ge 10$.

1\. Trung bình của $h$ trên $\mathbb{C}^n$ giao hoán với $O(n)$. Một ma trận giao hoán với mọi ma trận đường chéo có các phần tử $\pm 1$ là ma trận đường chéo. Nếu nó cũng giao hoán với các ma trận hoán vị thì nó là một vô hướng. Vậy trung bình là $r_1I$ với $r_1 = 1 - \frac{2a}n$. Các bước độc lập, nên trung bình của tích là $r_1^mI$, và vết $nr_1^m$ của nó là trung bình của $T_m$.

2\. Đồng nhất $\mathbb{C}^n \otimes \mathbb{C}^n$ với các ma trận $X$ cỡ $n \times n$, ở đó $h$ tác động bởi $hXh^{\top}$. Vết của tác động này là $T^2$. Ba phần bất biến là $\mathbb{C}I$, các ma trận phản đối xứng $\Lambda$ và các ma trận đối xứng $S$ có vết $0$. Cho $Q$ là trung bình của tác động của $h$.

*$Q$ là một vô hướng trên $\Lambda$.* Ma trận đường chéo với các phần tử $\varepsilon_i = \pm 1$ nhân $E_{ij} - E_{ji}$ với $\varepsilon_i\varepsilon_j$. Các hàm này của $\varepsilon$ khác nhau với các cặp $i < j$ khác nhau. Vậy $Q$ là đường chéo trong cơ sở này. Các ma trận hoán vị hoán vị cơ sở này, sai khác dấu, nên mọi phần tử đường chéo bằng nhau.

*$Q$ là một vô hướng trên $S$.* Tương tự, $Q$ là một vô hướng $s$ trên không gian sinh bởi các $E_{ij} + E_{ji}$ với $i < j$. Phép xoay góc $45^\circ$ trong mặt phẳng của hai tọa độ đầu đưa $E_{11} - E_{22}$ đến $E_{12} + E_{21}$. Vậy $Q = s$ cả trên $E_{11} - E_{22}$, và nhờ các hoán vị, trên mỗi $E_{ii} - E_{jj}$. Các ma trận này sinh ra các ma trận đường chéo có vết $0$.

*Các vô hướng.* Các trị riêng của $h$ là $e^{i\theta}$, $e^{-i\theta}$ và $n - 2$ lần số $1$. Các vết trên $\Lambda$ và $S$ là các tổng của các tích của hai trị riêng. Với $d_\Lambda = \frac{n(n-1)}2$ và $d_S = \frac{(n-1)(n+2)}2$, chúng là $d_\Lambda - 2(n - 2)a$ và
$$ d_S - 2(1 - \cos 2\theta) - 2(n - 2)a = d_S - 2a(n + 2 - 2a) , $$
vì $1 - \cos 2\theta = 2\sin^2\theta = 2a(2 - a)$. Vậy các vô hướng là
$$ r_\Lambda = 1 - \frac{4a(n - 2)}{n(n - 1)} , \qquad r_S = 1 - \frac{4a(n + 2 - 2a)}{(n - 1)(n + 2)} , $$
và trung bình của $T_m^2$ là $1 + d_\Lambda r_\Lambda^m + d_Sr_S^m$.

3\. *Một cận trên cho phương sai.* Ta có $r_1^2 = 1 - \frac{4a}n + \frac{4a^2}{n^2}$ và $0 < a \le 2$. Một phép tính cho
$$ r_\Lambda - r_1^2 = \frac{4a}{n(n - 1)} - \frac{4a^2}{n^2} \le \frac{16}{n^2} , \qquad r_S - r_1^2 = -\frac{4a}{n(n - 1)} + \frac{8a^2}{(n - 1)(n + 2)} - \frac{4a^2}{n^2} \le \frac{16}{n^2} . $$
Với $n \ge 10$, các số $r_1$, $r_\Lambda$ và $r_S$ dương. Vậy cả $r_\Lambda^m$ và $r_S^m$ đều nhiều nhất là
$$ r_1^{2m}\Big( 1 + \frac{16}{n^2r_1^2} \Big)^m \le r_1^{2m}\exp\Big( \frac{16m}{n^2r_1^2} \Big) . $$
Vì $m \le \frac{n\log n}{2a}$, số mũ tiến đến $0$ khi $n \to \infty$. Cho $M_n = nr_1^m$ là trung bình của $T_m$. Vì $d_\Lambda + d_S = n^2 - 1$, phương sai của $T_m$ nhiều nhất là $1 + \delta_nM_n^2$ với $\delta_n \to 0$.

*Trung bình.* Ta có $\log M_n = \log n + m\log(1 - \frac{2a}n) = \log n - \frac{2am}n + O(\frac m{n^2})$. Theo cách chọn $m$, đại lượng này tiến đến $c$. Vậy $M_n \to e^c$.

*Độ đo Haar.* Với $g \in SO(n)$ ngẫu nhiên có phân phối này, nhân từ bên trái với một ma trận đường chéo có $-1$ ở hai vị trí. Điều này cho thấy $g_{ii}$ có trung bình $0$, và $g_{ii}g_{jj}$ với $i \ne j$ cũng vậy. Trung bình của $g_{ii}^2$ là $\frac1n$. Vậy vết có trung bình $0$ và phương sai $1$.

*Phép thử.* Cho $A$ là tập các phép quay có vết lớn hơn $\frac12M_n$. Theo bất đẳng thức Chebyshev, $\mu_{SO(n)}(A) \le 4/M_n^2$. Xác suất để $T_m \le \frac12M_n$ nhiều nhất là $4(1 + \delta_nM_n^2)/M_n^2$. Vậy khoảng cách ít nhất là $1 - \frac8{M_n^2} - 4\delta_n$, và số này tiến đến $1 - 8e^{-2c}$.
:::

::: solution exr:pewe-sixty
Theo @eq:pewe-chi, $(2l + 1)r_l = \sin((2l + 1)30^\circ)/\sin 30^\circ$. Các số này lặp lại với chu kỳ $6$: $1, 2, 1, -1, -2, -1$. Vậy các nhân tử với $l = 0, \dots, 11$ là
$$ 1, \; \tfrac23, \; \tfrac15, \; -\tfrac17, \; -\tfrac29, \; -\tfrac1{11}, \; \tfrac1{13}, \; \tfrac2{15}, \; \tfrac1{17}, \; -\tfrac1{19}, \; -\tfrac2{21}, \; -\tfrac1{23} . $$
Với $n = 1$, tổng $B_1 = \sum_{l \ge 1} ((2l + 1)r_l)^2$ là vô hạn, và không có cận trên. Hàm `Bound` cho các giá trị khác:

| $n$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\frac12\sqrt{B_n}$ | $0.7566$ | $0.4483$ | $0.2965$ | $0.1975$ | $0.1317$ | $0.0878$ | $0.0585$ | $0.0390$ | $0.0260$ |

Vậy theo cận trên, khoảng cách nhiều nhất là $0.05$ sau $9$ lần xoay. Với các phép xoay góc $90^\circ$, cận trên là $0.0606$ sau ba lần xoay và $0.0190$ sau bốn lần, nên bốn lần xoay là đủ. Lý do là nhân tử $r_1$, bằng $\frac23$ với $60^\circ$ và $\frac13$ với $90^\circ$.
:::

::: solution exr:pewe-lean
Tổng $s = \sum_g \rho(g)v$ được mỗi $h \in G$ giữ cố định, vì $hg$ chạy qua mọi phần tử của $G$ cùng với $g$. Vậy $s = 0$, và $\sum_g f(\rho(g)v) = f(s) = 0$. Với $V$ bất khả quy và không tầm thường và $f(w) = \langle u, w \rangle$, điều này nói rằng trung bình của hệ số ma trận $\langle u, gv \rangle$ là $0$.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.RepresentationTheory.Basic

example {G V : Type*} [Group G] [Fintype G] [AddCommGroup V] [Module ℂ V]
    (ρ : Representation ℂ G V) (h0 : ∀ w, (∀ g, ρ g w = w) → w = 0)
    (f : V →ₗ[ℂ] ℂ) (v : V) : ∑ g, f (ρ g v) = 0 := by
  have h : ∑ g, ρ g v = 0 := by
    apply h0
    intro k
    rw [map_sum, ← Equiv.sum_comp (Equiv.mulLeft k) (fun g => ρ g v)]
    simp [map_mul]
  rw [← map_sum, h, map_zero]
```
:::

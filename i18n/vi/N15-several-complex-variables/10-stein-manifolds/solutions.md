---
title: "Lời giải"
source: content/N15-several-complex-variables/10-stein-manifolds/solutions.md
source_hash: "faade6cd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stei-opening
1. Gọi $\mathcal{R}$ là bó các quan hệ giữa $f_1, f_2, f_3$. Dãy cần tìm là $0 \to \mathcal{R} \to \mathcal{O}^3 \to \mathcal{O} \to 0$ với ánh xạ $(a_1, a_2, a_3) \mapsto a_1f_1 + a_2f_2 + a_3f_3$. Ánh xạ này là toàn ánh trên mỗi thớ, vì có một $f_i$ khác $0$ tại điểm đó. Lát cắt của bó thứ ba là $1$.
2. Hàm $m = 1/z$ trên cả $\mathbb{C}$ là một nghiệm: ta có $m - m_1 = 0$ ở gần $0$, và $m - m_2 = 1/z$ chỉnh hình trên $\mathbb{C} \setminus \{0\}$.
:::

::: answer chk:stei-manifolds
1. Đặt $(u_1, u_2) = (z_1/z_0, z_2/z_0)$ trên $U_0$ và $(v_0, v_2) = (z_0/z_1, z_2/z_1)$ trên $U_1$. Khi đó $v_0 = 1/u_1$ và $v_2 = u_2/u_1$ tại những điểm mà $u_1 \ne 0$.
2. Trong một bản đồ quanh $a$, hàm $f_i$ chỉnh hình trên một hình cầu bỏ đi tâm. Vì $n \ge 2$, hàm này thác triển được đến tâm theo @cor:hart-isolated. Vậy $f_i$ là thu hẹp của một hàm chỉnh hình trên $X$, và hàm này là hằng theo @prop:stei-constant.
3. Phép dựng ánh xạ $F$ không thực hiện được. Trong mặt Hopf, $E$ là ảnh của biên của một đa tạp compact có số chiều thực 3. Nếu xuyến chứa một đa tạp con compact $E$ có số chiều phức 1, thì $\int_E\omega > 0$ đối với dạng Kähler $\omega$ của xuyến. Vậy theo định lý Stokes, không có ánh xạ như vậy đối với $E$.
:::

::: answer chk:stei-stein
1. Đa tạp thứ nhất là đa tạp Stein, vì là tích của hai tập mở trong $\mathbb{C}$ (@prop:stei-examples). Đa tạp thứ hai là $\mathbb{C}^2 \setminus \{0\}$, và nó không phải là đa tạp Stein.
2. Tại $[1 : 0 : 0]$, ta có $q = 1$, và $S$ có một phần tử khác $0$ là $S_{00} = 1$. Tại $[1 : 1 : 0]$, ta có $q = 2$, và $S_{00} = S_{01} = S_{10} = S_{11} = \frac12$, còn các phần tử khác bằng $0$. Các phần tử của $S^2$ trong khối phía trên là $\frac14 + \frac14 = \frac12$, nên $S^2 = S$.
3. Có, vì thành phần thứ hai $x/2$ là đơn ánh. Hàm $x^2 - 2$ có cùng một giá trị tại $x$ và $-x$. Vậy chỉ $x/2$ tách được hai khoảng.
:::

::: answer chk:stei-dolbeault
1. Trong chứng minh, ta nhân các lát cắt với các hàm $\chi_i$ của một phân hoạch đơn vị. Tích của một hàm chỉnh hình với $\chi_i$ nói chung không chỉnh hình, nên $\mathcal{O}$ không phải là một môđun trên $\mathcal{C}^\infty$.
2. Hàm đó là $w^{-2} + 2z^{-1}w^{-1} + z^{-2}$. Số hạng đầu thuộc $\mathcal{O}(V)$ và số hạng cuối thuộc $\mathcal{O}(U)$. Vậy lớp cần tìm là lớp của $2/(zw)$, và lớp này khác $0$.
3. Cả hai đều bằng $0$ theo @eq:stei-two-sets, vì hai tập phủ đa tạp.
:::

::: answer chk:stei-matrices
1. Hai nhân tử đầu cho ta $\begin{pmatrix} 1 - \varepsilon^2 & \varepsilon z \\ 0 & 1 \end{pmatrix}$. Tích với nhân tử thứ ba có hàng thứ nhất $(1 - \varepsilon^2 + \varepsilon z \cdot \varepsilon/z, \, \varepsilon z) = (1, \varepsilon z)$ và hàng thứ hai $(\varepsilon/z, 1)$.
2. Điểm được mở rộng thêm $s - \eta/2 = \frac34$ về mỗi phía. Vậy $R$ là hình vuông $|\operatorname{Re}\zeta| \le \frac34$, $|\operatorname{Im}\zeta| \le \frac34$.
3. Chứng minh dùng các đoạn thẳng từ tâm $z_0$ đến $z$, và $M$ phải xác định và khả nghịch trên các đoạn này. Chứng minh cũng dùng phép xấp xỉ bằng các đa thức, và @lem:stei-close, trong đó tích phân được lấy dọc theo biên của một hình chữ nhật.
:::

::: answer chk:stei-box
1. Ta cắt một hộp có số chiều $d$ thành các lát. Hai lát kề nhau gặp nhau trong một mặt cắt, trong đó có thêm một cạnh có độ dài $0$. Trên mặt cắt đó, ta dùng cả hai định lý đối với số chiều $d - 1$.
2. Từ $s'' = s'A$ và $s' = s''B$, ta có thể lấy $A = B = 1$. Khi đó $T = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$, với định thức $1$.
3. Trong chứng minh của phần 3 từ phần 2, và trong Bước 4. Ở đó ta áp dụng các định lý cho hạt nhân $\mathcal{R}$, nên ta cần hữu hạn phần tử sinh cho cả các quan hệ.
:::

::: answer chk:stei-theorem-b
1. Hàm $\sin\pi z$ có một không điểm cấp $1$ tại mỗi số nguyên và không có không điểm nào khác. Vậy hàm này sinh ra mỗi thớ.
2. Đặt $x_1 = 0$ và $x_{\nu + 1} = x_\nu - Y_\nu$, thu hẹp về $P_{\nu + 1}$. Vậy $x_\nu = -(Y_1 + \dots + Y_{\nu - 1})$.
3. Phép vét cạn bằng các khối đa diện $K_\nu$ và các ánh xạ $F$ vào các hộp, lấy từ @prop:stei-polyhedra. Phép xấp xỉ trong @lem:stei-density dùng việc các thành phần của $F$ chỉnh hình trên cả $X$.
:::

::: answer chk:stei-consequences
1. Trên đường cong, ta có $z^{-3} = w^3$ và $z^2 = z^3w$. Vậy $z^2 + w^3$ và $z^3w + w^3$ là các thác triển. Hiệu của chúng là $z^3w - z^2 = z^2(zw - 1)$.
2. Lấy $a_1 = w$ và $a_2 = 1$, ta được $wz + 1 - zw = 1$.
3. Không. Nhóm $H^3(\mathbb{C}^2 \setminus \{0\}, \mathbb{C}) \cong \mathbb{C}$ khác $0$, và $3 > 2$.
:::

::: answer chk:stei-further
1. Lấy $\varphi = |z|^2 + 1/|z|^2$, tức là hàm $|z|^2 + |w|^2$ trên đường cong. Dạng Levi là $1 + 1/|z|^4 > 0$. Tập $\{\varphi \le c\}$ đóng trong $\mathbb{C}$ và là tập con của $\{c^{-1/2} \le |z| \le c^{1/2}\}$ với $c > 0$, nên nó compact.
2. Với mọi $n \ge 1$, vì $\frac{3n}{2} < 2n$. Với $n = 1$, định lý không nói rằng số nhỏ hơn là đủ.
3. Đó là @thm:stei-picard. Nhóm cần tìm là $H^2(X, \mathbb{Z})$.
:::

## Bài tập

::: solution exr:stei-six
1. Có. Đây là tích của hai bản sao của $\mathbb{C} \setminus \{0\}$.
2. Không. Theo @thm:hart-extension, mỗi hàm chỉnh hình trên vỏ cầu thác triển được lên hình cầu $\{|x| < 2\}$. Vậy vỏ cầu không phải là một miền chỉnh hình.
3. Có. Các đạo hàm $(2z, 2w)$ không cùng bằng $0$ tại điểm nào của tập này, nên đây là một đa tạp con đóng của $\mathbb{C}^2$ theo @prop:hsev-equations.
4. Không. Đa tạp này chứa đa tạp compact liên thông $\{0\} \times \mathbb{C}/\Lambda$, và các hàm là hằng trên đó theo @prop:stei-constant. Vậy các hàm không tách các điểm.
5. Có. Đa tạp này song chỉnh hình với $\mathbb{C}^2$ qua bản đồ trong @ex:stei-manifolds.
6. Không. Đa tạp này chứa mỗi đường thẳng $\mathbb{P}^1$ không đi qua điểm đó, và các hàm là hằng trên đường thẳng ấy.
:::

::: solution exr:stei-graph
Đặt $h(x, t) = t \, g(x) - 1$. Tại một không điểm của $h$, ta có $g(x) \ne 0$, và đây là $\partial h/\partial t$. Vậy theo @prop:hsev-equations trong các bản đồ, $Y = \{h = 0\}$ là một đa tạp con đóng. Tích $X \times \mathbb{C}$ là đa tạp Stein, và $Y$ cũng vậy, theo @prop:stei-examples. Ánh xạ $(x, t) \mapsto x$ đưa $Y$ lên $X \setminus \{g = 0\}$, và ánh xạ ngược $x \mapsto (x, 1/g(x))$ của nó chỉnh hình. Định nghĩa của một đa tạp Stein chỉ dùng cấu trúc phức, nên $X \setminus \{g = 0\}$ là đa tạp Stein.
:::

::: solution exr:stei-punctured-hull
Thác triển có được theo @cor:hart-isolated. Cho $0 < |x| \le 1$ và $f \in \mathcal{O}(X)$ với thác triển $\tilde f$. Theo nguyên lý cực đại trên hình cầu, $|f(x)| \le \max_K|\tilde f| = \max_K|f|$. Vậy $x \in \hat K_X$. Nếu $|x| > 1$, đặt $f(y) = \sum_j \bar x_jy_j/|x|$. Khi đó $f(x) = |x| > 1$, và $|f| \le 1$ trên $K$ theo bất đẳng thức Cauchy-Schwarz. Vậy $x \notin \hat K_X$. Do đó $\hat K_X = \{0 < |x| \le 1\}$. Tập này không compact, vì nó không đóng trong $\mathbb{C}^2$. Vậy tính chất 1 không đúng. Các tính chất 2 và 3 đúng, nhờ hai tọa độ.
:::

::: solution exr:stei-annulus-class
1. Tập mở $R \subseteq \mathbb{C}$ là đa tạp Stein, nên $H^1(R, \mathcal{O}) = 0$ theo @thm:stei-b. Theo @cor:stei-topology, $H^1(R, \mathbb{C})$ là không gian mọi dạng $f \, dz$ với $f \in \mathcal{O}(R)$ modulo các dạng $dF$. Viết $f = \sum_k c_kz^k$. Nếu $c_{-1} = 0$, thì $F = \sum_{k \ne -1}c_kz^{k + 1}/(k + 1)$ hội tụ trên $R$ và $F' = f$. Tích phân của $f \, dz$ dọc theo một đường tròn quanh $0$ là $2\pi ic_{-1}$, và nó bằng $0$ nếu $f \, dz = dF$. Vậy $f \, dz \mapsto c_{-1}$ cho ta một đẳng cấu $H^1(R, \mathbb{C}) \cong \mathbb{C}$, và $dz/z$ cho ta một cơ sở.
2. Gọi $L_U$ là lôgarit trên $U$ với phần ảo thuộc $(-\pi, \pi)$, và $L_V$ là lôgarit trên $V$ với phần ảo thuộc $(0, 2\pi)$. Trên nửa trên, ta có $L_U = L_V$, và trên nửa dưới, $L_V = L_U + 2\pi i$. Vậy với $a = -\frac{1}{2\pi i}L_U$ và $b = -\frac{1}{2\pi i}L_V$, ta được $a - b = \frac{1}{2\pi i}(L_V - L_U) = g$. Không có các hằng số $a$ và $b$ như vậy, vì $a - b$ sẽ có cùng một giá trị trên cả hai nửa. Vậy $g$ cho ta một lớp khác $0$ trong $H^1(R, \mathbb{C})$.
:::

::: solution exr:stei-line-times
*Các hàm.* Trên mỗi đa tạp compact liên thông $\{z\} \times \mathbb{P}^1$, một hàm $f \in \mathcal{O}(X)$ là hằng. Vậy $f(z, p) = f(z, 0)$, và $\mathcal{O}(X)$ gồm các hàm nguyên theo $z$. Các hàm này không tách các điểm $(0, 0)$ và $(0, \infty)$, nên $X$ không phải là đa tạp Stein.

*Đối đồng điều.* Gọi $w$ là tọa độ của $\mathbb{P}^1$. Phủ $X$ bằng $U' = \mathbb{C} \times \{w \ne \infty\}$ và $V' = \mathbb{C} \times \{w \ne 0\}$, là hai bản sao của $\mathbb{C}^2$. Khi đó $U' \cap V' = \mathbb{C} \times (\mathbb{C} \setminus \{0\})$ giả lồi, nên @eq:stei-two-sets đúng với phủ này. Theo @thm:hart-laurent, một hàm trên $U' \cap V'$ là một chuỗi $\sum_{j \ge 0, k \in \mathbb{Z}} c_{jk}z^jw^k$. Như trong @ex:stei-punctured, các số hạng với $k \ge 0$ có tổng thuộc $\mathcal{O}(U')$ và các số hạng với $k < 0$ có tổng thuộc $\mathcal{O}(V')$. Vậy $H^1(X, \mathcal{O}) = 0$, và $H^q(X, \mathcal{O}) = 0$ với $q \ge 2$.

*Một iđêan.* Đặt $D = \{(0, 0), (0, \infty)\}$ và $\mathcal{I} = \mathcal{I}_D$, một bó mạch lạc theo @thm:ochr-cartan. Dãy
$$ \mathcal{O}(X) \to (\mathcal{O}_X/\mathcal{I})(X) = \mathbb{C}^2 \to H^1(X, \mathcal{I}) $$
là khớp. Ánh xạ thứ nhất là $f \mapsto (f(0, 0), f(0, \infty))$, và ảnh của nó chỉ có các cặp $(c, c)$. Vậy $H^1(X, \mathcal{I}) \ne 0$.
:::

::: solution exr:stei-hypersurface
Đặt $X = \mathbb{P}^n \setminus \{q = 0\}$. Với mỗi đơn thức $z^\alpha$ bậc $d$, thương $S_\alpha = z^\alpha/q$ là một hàm chỉnh hình trên $X$.

*Các điểm và các tọa độ.* Tại một điểm với $z_j \ne 0$, hàm $z_j^d/q$ khác $0$. Ở gần điểm đó, các thương
$$ \frac{z_k}{z_j} = \frac{z_kz_j^{d - 1}/q}{z_j^d/q} , \qquad k \ne j , $$
là một bản đồ. Vậy $n$ vi phân độc lập của chúng là các tổ hợp của các vi phân của các $S_\alpha$, và có $n$ hàm trong các $S_\alpha$ có vi phân độc lập. Nếu mỗi $S_\alpha$ có cùng một giá trị tại hai điểm, ta chọn $j$ với $z_j \ne 0$ tại điểm thứ nhất. Khi đó $z_j \ne 0$ cả tại điểm thứ hai, các thương $z_k/z_j$ bằng nhau, và hai điểm trùng nhau.

*Các bao.* Cho $K \ne \emptyset$ compact và $c > 0$ sao cho $|z_j^d/q| \le c$ trên $K$ với mọi $j$. Một điểm của $\hat K_X$ có một đại diện với $|z| = 1$. Có một $j$ với $|z_j| \ge (n + 1)^{-1/2}$. Vậy $(n + 1)^{-d/2} \le |z_j|^d \le c|q(z)|$. Tập mọi $z$ với $|z| = 1$ và $|q(z)| \ge (n + 1)^{-d/2}/c$ là compact, và ảnh của nó trong $X$ compact và chứa $\hat K_X$. Bao này đóng trong $X$, nên nó compact.
:::

::: solution exr:stei-taylor
Gọi $\mathcal{I}$ là bó các hàm có mầm tại mỗi $x \in D$ thuộc $\mathfrak{m}_x^{m_x + 1}$. Ở gần $x \in D$, lấy một hình cầu trong bản đồ không chứa điểm nào khác của $D$. Các đơn thức bậc $m_x + 1$ theo các tọa độ có tâm tại $x$ sinh ra $\mathcal{I}$ trên hình cầu đó: tại $x$, đây là định nghĩa, và tại các điểm khác, có một tọa độ khả nghịch. Ở ngoài $D$, ta có $\mathcal{I} = \mathcal{O}_X$. Vậy $\mathcal{I} \subseteq \mathcal{O}_X$ có kiểu hữu hạn, và nó mạch lạc theo @cor:ochr-calculus. Các lát cắt của $\mathcal{O}_X/\mathcal{I}$ là các họ trong $\prod_{x \in D}\mathcal{O}_{X, x}/\mathfrak{m}_x^{m_x + 1}$. Vì $H^1(X, \mathcal{I}) = 0$ theo @thm:stei-b, họ các lớp của các $p_x$ đến từ một $f \in \mathcal{O}(X)$ nào đó. Khi đó $f - p_x \in \mathfrak{m}_x^{m_x + 1}$, nên $p_x$ là đa thức Taylor bậc $m_x$ của $f$ tại $x$.
:::

::: solution exr:stei-hypersurfaces
1. Đa tạp $\mathbb{C}^n$ là đa tạp Stein, và $H^2(\mathbb{C}^n, \mathbb{Z}) = 0$ theo @lem:stei-annuli. Vậy $H^1(\mathbb{C}^n, \mathcal{O}^\ast) = 0$ theo @thm:stei-picard.
2. Với $A = \mathbb{C}^n$, lấy $f = 0$. Giả sử $A \ne \mathbb{C}^n$. Khi đó $A$ không có điểm trong theo @lem:aset-identity. Lấy một phủ mở $(U_j)$ và các hàm $f_j$ sinh ra $\mathcal{I}_A$ trên $U_j$. Trên $U_j \cap U_k$, một cách địa phương ta có $f_j = uf_k$ và $f_k = vf_j$, nên $f_j(1 - uv) = 0$. Các không điểm của $f_j$ là các điểm của $A$ trong $U_j$. Vậy $uv = 1$ trên một tập trù mật, và do đó ở khắp nơi. Như vậy $f_j/f_k$ là một hàm chỉnh hình không có không điểm trên $U_j \cap U_k$, và các $f_j$ là dữ kiện của bài toán Cousin thứ hai. Theo @thm:stei-picard, có một nghiệm $f = f_jh_j$ với $h_j \in \mathcal{O}^\ast(U_j)$. Nghiệm này chỉnh hình và sinh ra $\mathcal{I}_A$ tại mỗi điểm.
3. Đa tạp này là tích của hai hình vành khăn với $r_1 = 0$ và $r_2 = \infty$. Đây là đa tạp Stein theo @prop:stei-examples, và $H^2 \cong \mathbb{Z}$ theo @lem:stei-annuli. Theo @thm:stei-picard, nhóm các phân thớ đường thẳng đẳng cấu với nhóm này.
:::

::: solution exr:stei-line-bundle
Phân thớ là tầm thường khi và chỉ khi $g = g_1g_2$ với các hàm $g_1$ trên $U$ và $g_2$ trên $V$ không có không điểm, liên tục trong phần 1 và chỉnh hình trong phần 2. Đây là tiêu chuẩn $h_k/h_j = g_{jk}$ đối với hai tập.

1. Theo @eq:stei-kernel, $\frac{1}{zw} = A + B$ với $A = \frac{\bar w}{zN}$ liên tục trên $U$ và $B = \frac{\bar z}{wN}$ liên tục trên $V$. Vậy $g = e^A \cdot e^B$.
2. Giả sử $g = g_1g_2$ với $g_1$ và $g_2$ chỉnh hình. Xét các số vòng quay trên các đường tròn $|z| = 1$ với $w$ cố định, $|w| = 1$. Đối với $g = e^{1/(zw)}$, số này bằng $0$. Đối với $g_2$, số này cũng bằng $0$, vì $g_2(\cdot, w)$ không có không điểm trên đĩa $|z| \le 1$. Vậy nó bằng $0$ đối với $g_1$. Đối với $g_1$, số
$$ c(w) = \frac{1}{2\pi i}\int_{|z| = 1} \frac{\partial_zg_1}{g_1} \, dz $$
là một số nguyên và liên tục theo $w \in \mathbb{C}$, nên $c(w) = 0$ với mọi $w$. Đây là hệ số của $z^{-1}$ trong chuỗi Laurent của $\partial_zg_1/g_1$ trên $U$. Vậy ta có thể lấy nguyên hàm của chuỗi theo $z$ từng số hạng một, và ta được $\Phi \in \mathcal{O}(U)$ với $\partial_z\Phi = \partial_zg_1/g_1$. Khi đó $\partial_z(e^{-\Phi}g_1) = 0$. Vậy $e^{-\Phi}g_1$ là một hàm nguyên theo $w$ không có không điểm, và nó có dạng $e^{\psi(w)}$. Do đó $g_1 = e^a$ với $a = \Phi + \psi \in \mathcal{O}(U)$. Tương tự, $g_2 = e^b$ với $b \in \mathcal{O}(V)$. Khi đó $\frac{1}{zw} - a - b$ có giá trị trong $2\pi i\mathbb{Z}$ trên tập liên thông $U \cap V$, nên nó là hằng. Do đó $\frac{1}{zw} \in \mathcal{O}(U) + \mathcal{O}(V)$. Điều này mâu thuẫn với @ex:stei-punctured.
:::

::: solution exr:stei-intersection
Đặt $W = U \cap V$. Các thu hẹp của các hàm trong $\mathcal{O}(U)$ tách các điểm của $W$ và cho ta các bản đồ. Cho $K \subseteq W$ compact. Các hàm của $\mathcal{O}(U)$ và của $\mathcal{O}(V)$ thu hẹp được về $W$, nên $\hat K_W \subseteq \hat K_U \cap \hat K_V$. Hai bao ở vế phải compact, một bao trong $U$ và bao kia trong $V$. Vậy giao của chúng là một tập con compact của $U \cap V = W$. Bao $\hat K_W$ đóng trong $W$, nên nó compact.
:::

::: solution exr:stei-compact-set
Cho $A \subseteq X$ là một tập giải tích compact. Các tập mở $P_\nu$ của @prop:stei-polyhedra tăng dần và phủ $X$, nên $A \subseteq P_\nu$ với một $\nu$ nào đó. Ánh xạ $F$ của mệnh đề này đưa một lân cận $P'$ của $A$ song chỉnh hình lên một đa tạp con đóng $Y$ của một hộp $B \subseteq \mathbb{C}^N$. Vậy $F(A)$ là một tập compact. Tập này giải tích trong $B$. Ở gần một điểm của $Y$, nó được cho bởi các phương trình của $Y$ và bởi các thác triển của các phương trình của $A$. Mỗi điểm khác của $B$ có một lân cận không chứa điểm nào của $F(A)$. Theo @prop:aset-compact, $F(A)$ hữu hạn. Vì $F$ là đơn ánh trên $P'$, $A$ hữu hạn.
:::

::: solution exr:stei-iteration
1. Ta có $M - I = \frac14 \begin{pmatrix} 0 & z \\ z & \bar z \end{pmatrix}$ với $|z| = 1$. Gọi $T$ là ma trận này không có thừa số $\frac14$, và gọi $T^\ast$ là ma trận chuyển vị liên hợp của nó. Ma trận $T^\ast T$ có vết $3$ và định thức $|\det T|^2 = 1$. Vậy các trị riêng của nó là $\frac{3 \pm \sqrt 5}{2}$, và trị riêng lớn hơn là $\bigl(\frac{1 + \sqrt 5}{2}\bigr)^2$. Do đó $|M - I| = \frac{1 + \sqrt 5}{8} \approx 0.405$ với mọi $z$. Hai phần là $a' = \frac z4 \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $a'' = \frac{1}{4z} \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$, mỗi phần có chuẩn $\frac14$. Các nghịch đảo của $I + a'$ và $I + a''$ có chuẩn nhiều nhất là $\frac43$. Theo @eq:stei-step,
$$ |M_1 - I| \le \frac43 \cdot \frac14 \cdot \frac14 \cdot \frac43 = \frac19 . $$
2. Hàm `Errors` cho ta $0.405$, $0.0916$, $9.51 \cdot 10^{-5}$ và $1.98 \cdot 10^{-10}$. Phép kiểm thử `TestExercise` chứa ma trận này. Giá trị $0.0916$ nhỏ hơn $\frac19 \approx 0.111$.
3. Không. Các phần tử trên đường chéo của $M_4$ gần $1$, và ở đó khoảng cách giữa hai số $53$ bit kề nhau ít nhất là $2^{-53} \approx 1.1 \cdot 10^{-16}$. Vậy chương trình cho thấy một sai số khoảng $10^{-16}$, do việc làm tròn gây ra.
:::

::: solution exr:stei-lean
Cho `f` chỉnh hình. Phát biểu của Mathlib nói rằng `f` có cùng một giá trị tại hai điểm bất kỳ của một đa tạp compact liên thông. Ta lấy một điểm `a`, và `f a` là hằng số cần tìm. Đối với phần thứ hai, giả sử $x \ne y$. Một hàm tách $x$ và $y$ là hằng, và ta gặp mâu thuẫn.

```lean
import Mathlib.Geometry.Manifold.Complex

open scoped Manifold

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  {H : Type*} [TopologicalSpace H] {I : ModelWithCorners ℂ E H} [I.Boundaryless]
  {M : Type*} [TopologicalSpace M] [ChartedSpace H M] [IsManifold I 1 M]
  [CompactSpace M] [ConnectedSpace M]

theorem constant_of_compact {f : M → ℂ} (hf : MDifferentiable I 𝓘(ℂ, ℂ) f) :
    ∃ c : ℂ, ∀ x, f x = c := by
  obtain ⟨a⟩ := (inferInstance : Nonempty M)
  exact ⟨f a, fun x => hf.apply_eq_of_compactSpace x a⟩

theorem subsingleton_of_separates
    (h : ∀ x y : M, x ≠ y → ∃ f : M → ℂ, MDifferentiable I 𝓘(ℂ, ℂ) f ∧ f x ≠ f y) :
    Subsingleton M := by
  refine ⟨fun x y => ?_⟩
  by_contra hxy
  obtain ⟨f, hf, hne⟩ := h x y hxy
  obtain ⟨c, hc⟩ := constant_of_compact hf
  exact hne ((hc x).trans (hc y).symm)
```
:::

::: solution exr:stei-quotient
Gọi $\mathcal{D} \subseteq \mathcal{O}_X$ là bó các hàm $d$ mà $dh$ chỉnh hình. Tại những nơi mà $h = f/g$, điều này có nghĩa là $df \in g\mathcal{O}$, nên $\mathcal{D} = (g\mathcal{O} : f)$. Theo @cor:ochr-calculus, bó này mạch lạc. Bó này chứa $g$, nên không có thớ nào của $\mathcal{D}$ bằng $0$. Lấy một điểm $x \in X$. Theo Định lý A (@thm:stei-b), các mầm của các lát cắt toàn cục sinh ra $\mathcal{D}_x \ne 0$. Vậy có một lát cắt $G \in \mathcal{D}(X) \subseteq \mathcal{O}(X)$ có mầm tại $x$ khác $0$. Các điểm mà ở gần đó $G$ đồng nhất bằng $0$ tạo thành một tập mở, và tập này cũng đóng theo @thm:hsev-identity trong các bản đồ. Tập này không chứa $x$ và $X$ liên thông, nên nó rỗng. Như vậy $G$ không đồng nhất bằng $0$ trên bất kỳ tập mở nào, $F = Gh$ chỉnh hình trên $X$, và $h = F/G$.
:::

::: solution exr:stei-covering
1. Trước hết, $\pi^{-1}(L)$ compact với mỗi tập compact $L \subseteq X$. Mỗi $x \in L$ có một lân cận compact $C$ là tập con của một tập $V$ của phủ, và $\pi^{-1}(C)$ là hợp của $r$ bản sao của $C$. Hữu hạn tập $C$ phủ $L$. Bây giờ cho $K \subseteq Y$ compact, và gọi $L$ là bao của $\pi(K)$ trong $X$. Với $f \in \mathcal{O}(X)$, hàm $f \circ \pi$ thuộc $\mathcal{O}(Y)$. Vậy một điểm $y \in \hat K_Y$ thỏa mãn $|f(\pi(y))| \le \max_{\pi(K)}|f|$ với mọi $f$, tức là $\pi(y) \in L$. Do đó $\hat K_Y$ là một tập con đóng của tập compact $\pi^{-1}(L)$, và nó compact.
2. Trên một tập $V$ của phủ, một hàm trên $\pi^{-1}(V)$ là một họ gồm $r$ hàm trên $V$. Vậy $\mathcal{G} \cong \mathcal{O}_X^r$ trên $V$, và $\mathcal{G}$ mạch lạc theo @thm:ochr-oka.
3. Cho $x \in X$, và gọi $\mathfrak{m} \subseteq \mathcal{O}_X$ là bó các hàm triệt tiêu tại $x$. Bó con $\mathfrak{m}^2\mathcal{G}$ của $\mathcal{G}$ có kiểu hữu hạn, nên nó mạch lạc, và $H^1(X, \mathfrak{m}^2\mathcal{G}) = 0$ theo @thm:stei-b. Thương $\mathcal{G}/\mathfrak{m}^2\mathcal{G}$ bằng $0$ ở ngoài $x$. Theo phần 2, thớ của thương này tại $x$ là tích của các vành $\mathcal{O}_{Y, y}/\mathfrak{m}_y^2$ theo $r$ điểm $y$ của $\pi^{-1}(x)$. Vậy
$$ \mathcal{O}(Y) = \mathcal{G}(X) \to \prod_{\pi(y) = x}\mathcal{O}_{Y, y}/\mathfrak{m}_y^2 $$
là toàn ánh. Do đó các hàm trên $Y$ tách các điểm của $\pi^{-1}(x)$, và tại mỗi điểm trong số đó có các hàm với các đạo hàm cấp một cho trước. Theo @thm:hsev-inverse, các hàm này cho ta các bản đồ. Các điểm $y, y'$ với $\pi(y) \ne \pi(y')$ được tách bởi một hàm $f \circ \pi$ nào đó. Kết hợp với phần 1, ta thấy rằng $Y$ là đa tạp Stein.
:::

::: solution exr:stei-top-degree
Phủ $\Omega$ bằng $n$ tập $U_j = \{z_j \ne 0\}$. Mỗi giao của một số tập trong đó là một tích của các bản sao của $\mathbb{C}$ và $\mathbb{C} \setminus \{0\}$, nên nó giả lồi. Theo @cor:stei-vanishing và @cor:grss-leray-cover, phức Čech của phủ tính được $H^q(\Omega, \mathcal{O})$. Phức này không có số hạng nào ở các bậc $q \ge n$, nên $H^q(\Omega, \mathcal{O}) = 0$ với $q \ge n$. Đặt $W = U_1 \cap \dots \cap U_n$ và gọi $W_k$ là giao của các $U_j$ với $j \ne k$. Hai số hạng cuối của phức cho ta
$$ H^{n - 1}(\Omega, \mathcal{O}) \cong \mathcal{O}(W)/\bigl(\mathcal{O}(W_1) + \dots + \mathcal{O}(W_n)\bigr) , $$
trong đó các dấu trong phức không làm thay đổi tổng. Theo @thm:hart-laurent, mỗi $f \in \mathcal{O}(W)$ là một chuỗi $\sum_{\nu \in \mathbb{Z}^n} c_\nu z^\nu$ hội tụ chuẩn tắc trên các tập con compact của $W$. Lấy các số hạng với $\nu_k \ge 0$ và $\nu_1, \dots, \nu_{k - 1} < 0$. Các số hạng này hội tụ chuẩn tắc trên các tập con compact của $W_k$, vì $|z_k|^{\nu_k}$ tăng theo $|z_k|$. Vậy tổng của chúng thuộc $\mathcal{O}(W_k)$. Điều này đúng với $k = 1, \dots, n$, và chỉ còn lại các số hạng với mọi $\nu_j \le -1$. Ngược lại, một hàm trong $\mathcal{O}(W_k)$ chỉ có các số hạng với $\nu_k \ge 0$, theo phần 2 của @thm:hart-laurent. Các hệ số là duy nhất, nên một chuỗi với mọi $\nu_j \le -1$ thuộc tổng của các $\mathcal{O}(W_k)$ chỉ khi nó bằng $0$. Phát biểu được chứng minh.
:::

::: solution exr:stei-surface-bundles
1. Theo @thm:stei-surfaces, $X$ là đa tạp Stein. Theo phần 2 của @thm:stei-bundles, chỉ cần chỉ ra rằng mỗi phân thớ vectơ liên tục $E$ có hạng $r$ trên $X$ là tầm thường. Theo @sec:stei-further, $X$ có kiểu đồng luân của một phức CW $\Gamma$ có số chiều nhiều nhất là $1$. Vậy có các ánh xạ liên tục $h : X \to \Gamma$ và $k : \Gamma \to X$ sao cho $k \circ h$ đồng luân với ánh xạ đồng nhất. Khi đó $E \cong (k \circ h)^\ast E = h^\ast(k^\ast E)$, và ta chỉ ra rằng $E' = k^\ast E$ tầm thường trên $\Gamma$. Chọn một cơ sở của thớ tại mỗi đỉnh. Trên một cạnh, kéo lùi về $[0, 1]$, phân thớ là tầm thường, vì $[0, 1]$ co rút được. Vậy các cơ sở tại hai đầu mút của cạnh là hai ma trận trong $GL_r(\mathbb{C})$. Nhóm này liên thông đường, như ta đã thấy trong chứng minh của @lem:stei-cartan. Một đường đi giữa hai ma trận cho ta một cơ sở của mỗi thớ trên cạnh, và cơ sở này khớp với các cơ sở đã chọn tại hai đầu mút. Mọi cạnh kết hợp lại cho ta $r$ lát cắt trên $\Gamma$. Các lát cắt này liên tục, vì một ánh xạ trên một phức CW là liên tục nếu nó liên tục trên mỗi ô đóng. Vậy $E'$ tầm thường.
2. Chọn các đĩa rời nhau $U_x$ trong các bản đồ quanh các điểm $x \in D$, với một tọa độ $t_x$ bằng $0$ tại $x$. Đặt $f_x = t_x^{m_x}$ trên $U_x$ và $f_0 = 1$ trên $U_0 = X \setminus D$. Trên $U_x \cap U_0 = U_x \setminus \{x\}$, các thương không có không điểm và không có cực điểm. Vậy đây là dữ kiện của bài toán Cousin thứ hai. Dữ kiện này có nghiệm khi và chỉ khi phân thớ đường thẳng của các thương là tầm thường, và điều này đúng theo phần 1. Nghiệm là $f_x$ hoặc $f_0$ nhân với một hàm không có không điểm, nên nó có cấp $m_x$ tại $x$ và không có không điểm hay cực điểm ở ngoài $D$.
:::

::: solution exr:stei-vanishing-converse
Phát biểu này là một trường hợp của Hệ quả 4.6 trong [@abe2007]. Bài báo đó ghi nhận kết quả là của Laufer và cũng dẫn Serre. Ta chứng minh phát biểu bằng dãy Koszul của các hàm $z_j - a_j$.

1. Đặt $u_j = z_j - a_j$. Gọi $\Lambda_i$ là bó tự do trên $\mathcal{O}$ có cơ sở là các ký hiệu $e_J$ ứng với các tập $J \subseteq \{1, \dots, n\}$ có $i$ phần tử, nên $\Lambda_i \cong \mathcal{O}^{N_i}$ với $N_i = \binom ni$. Ta viết $e_J = e_{j_1} \wedge \dots \wedge e_{j_i}$ với $j_1 < \dots < j_i$ và cho $\partial : \Lambda_i \to \Lambda_{i - 1}$ là
$$ \partial(e_{j_1} \wedge \dots \wedge e_{j_i}) = \sum_{k = 1}^i (-1)^{k - 1}u_{j_k} \, e_{j_1} \wedge \dots \widehat{e_{j_k}} \dots \wedge e_{j_i} . $$
Khi đó $\partial(\alpha \wedge \beta) = \partial\alpha \wedge \beta + (-1)^i\alpha \wedge \partial\beta$ với $\alpha \in \Lambda_i$. Vậy $\partial\partial = 0$ và $\partial(e_j \wedge \beta) = u_j\beta - e_j \wedge \partial\beta$. Vì $a \notin \Omega$, tại mỗi điểm của $\Omega$ có một $u_j$ khả nghịch. Nếu $\partial\beta = 0$ ở đó, thì $\beta = \partial(u_j^{-1}e_j \wedge \beta)$. Vậy dãy $0 \to \Lambda_n \to \dots \to \Lambda_1 \to \Lambda_0 = \mathcal{O} \to 0$ khớp trên $\Omega$. Đặt $\mathcal{K}_0 = \mathcal{O}$ và gọi $\mathcal{K}_i$ là hạt nhân của $\partial : \Lambda_i \to \Lambda_{i - 1}$ với $1 \le i \le n - 1$. Ảnh của ánh xạ này là hạt nhân của ánh xạ tiếp theo, tức là $\mathcal{K}_{i - 1}$. Từ đó ta được các dãy khớp, và $\mathcal{K}_{n - 1}$ là ảnh của đơn ánh $\Lambda_n \to \Lambda_{n - 1}$, nên nó đẳng cấu với $\mathcal{O}$.
2. Với $2 \le i \le n - 1$, dãy ứng với $i$ cho ta dãy khớp
$$ H^{i - 1}(\Omega, \mathcal{O})^{N_i} \to H^{i - 1}(\Omega, \mathcal{K}_{i - 1}) \to H^i(\Omega, \mathcal{K}_i) . $$
Nhóm thứ nhất bằng $0$. Vậy $H^1(\Omega, \mathcal{K}_1)$ đẳng cấu với một nhóm con của $H^2(\Omega, \mathcal{K}_2)$, và cứ thế tiếp tục, cho đến $H^{n - 1}(\Omega, \mathcal{K}_{n - 1}) \cong H^{n - 1}(\Omega, \mathcal{O}) = 0$. Do đó $H^1(\Omega, \mathcal{K}_1) = 0$. Theo dãy ứng với $i = 1$, ánh xạ $\mathcal{O}(\Omega)^n \to \mathcal{O}(\Omega)$, $(f_j) \mapsto \sum_j u_jf_j$, là toàn ánh. Một nghịch ảnh của $1$ là nghiệm cần tìm.
3. Giả sử $\Omega$ không phải là một miền chỉnh hình. Khi đó có $V$ và $W$ như trong @def:dhol-domain sao cho với mỗi $f \in \mathcal{O}(\Omega)$ có một $\tilde f \in \mathcal{O}(V)$ với $\tilde f = f$ trên $W$. Vì $V \not\subseteq \Omega$, có một điểm $a \in V \setminus \Omega$. Lấy các hàm $f_j$ của phần 2 đối với $a$ này. Trên $W$, ta có $\sum_j (z_j - a_j)\tilde f_j = 1$. Theo định lý đồng nhất (@thm:hsev-identity), đẳng thức này đúng trên tập liên thông $V$. Tại điểm $a$, đẳng thức này nói rằng $0 = 1$, và ta gặp mâu thuẫn.
:::

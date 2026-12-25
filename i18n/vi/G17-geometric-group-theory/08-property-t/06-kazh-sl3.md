---
title: "Nhóm SL(3, Z)"
source: content/G17-geometric-group-theory/08-property-t/06-kazh-sl3.md
source_hash: "c38913ff"
translator: agent
reviewed_by: ""
---

Nhóm $SL(3, \mathbb{Z})$ chứa các bản sao của $\mathbb{Z}^2$, và một bản sao của $SL(2, \mathbb{Z})$ tác động lên mỗi bản sao đó. Cả hai nhóm này đều không có tính chất (T). Nhưng cùng nhau, chúng buộc mỗi vectơ hầu bất biến phải ở gần một vectơ mà $\mathbb{Z}^2$ giữ cố định. Khi đó ba bản sao như vậy kiểm soát toàn bộ $SL(3, \mathbb{Z})$.

## Tính chất (T) tương đối

::: definition def:kazh-relative (Tính chất (T) tương đối)
Cho $N$ là một nhóm con chuẩn tắc của $G$. Cặp $(G, N)$ có **tính chất (T) tương đối** nếu có một tập hữu hạn $S \subseteq G$ và một số $\varepsilon > 0$ với tính chất sau. Mỗi biểu diễn unita của $G$ có một vectơ $(S, \varepsilon)$-bất biến đều có một vectơ $\neq 0$ mà $N$ giữ cố định. Khi đó $(S, \varepsilon)$ là một *cặp Kazhdan của $(G, N)$*.
:::

Với $N = G$, đây là tính chất (T). @lem:kazh-near cũng đúng ở đây, với phép chiếu $P$ lên không gian $\mathcal{H}^N$ gồm các vectơ mà $N$ giữ cố định, và với $g \in N$ trong bất đẳng thức thứ hai. Chứng minh vẫn như cũ, vì $\pi(g)\mathcal{H}^N = \mathcal{H}^{gNg^{-1}} = \mathcal{H}^N$.

Nhóm $SL(2, \mathbb{Z})$ tác động lên các vectơ cột của $\mathbb{Z}^2$. Trong $\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$, tích là $(m, g)(m', g') = (m + gm', gg')$, và $gmg^{-1} = gm$ với $m \in \mathbb{Z}^2$. Cho $e_1 = \binom10$, $e_2 = \binom01$ và
$$ u = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \qquad l = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} . $$

::: theorem thm:kazh-relative (Dàn trong mặt phẳng và SL(2, Z))
Cho $S = \{ e_1, e_2, u, l \}$. Khi đó $(S, \frac15)$ là một cặp Kazhdan của $(\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z}), \mathbb{Z}^2)$. Vậy cặp này có tính chất (T) tương đối.
:::

Tính chất này của cặp nhóm là một kết quả của Burger. Ta đi theo Shalom, người có số $\frac1{10}$ [@shalom1999, Theorem 2.1].

## Một độ đo trên xuyến

Các đặc trưng của $\mathbb{Z}^2$ là các ánh xạ $m \mapsto e(m \cdot \theta)$ với $e(x) = e^{2\pi ix}$, trong đó $\theta$ thuộc xuyến $\mathbb{T}^2 = \mathbb{R}^2/\mathbb{Z}^2$.

::: lemma lem:kazh-measure (Độ đo của một vectơ)
Cho $\pi$ là một biểu diễn unita của $\mathbb{Z}^2$ trên $\mathcal{H}$, và cho $P$ là phép chiếu lên không gian các vectơ bất động của nó. Với mỗi $v \in \mathcal{H}$, có đúng một độ đo Borel hữu hạn $\mu_v$ trên $\mathbb{T}^2$ với
$$ \langle \pi(m)v, v \rangle = \int_{\mathbb{T}^2} e(m \cdot \theta) \, d\mu_v(\theta) \qquad \text{với mọi } m \in \mathbb{Z}^2 . $$ {#eq:kazh-measure}

1. Ta có $\mu_v(\mathbb{T}^2) = \|v\|^2$ và $\mu_v(\{ 0 \}) = \|Pv\|^2$.
2. Nếu $\|v\| = \|w\| = 1$, thì $|\mu_v(E) - \mu_w(E)| \leq \|v - w\|$ với mỗi tập Borel $E$.
:::

::: proof
*Độ đo.* Cho $\mathcal{A}$ là bao đóng theo chuẩn của tập các tổ hợp tuyến tính của các toán tử $\pi(m)$. Đây là một C*-đại số giao hoán có đơn vị. Một đặc trưng $\chi$ của $\mathcal{A}$ được xác định bởi các số $\chi(\pi(e_1))$ và $\chi(\pi(e_2))$. Chúng có giá trị tuyệt đối $1$, vì $\chi$ bảo toàn phép lấy liên hợp (@thm:gelf-naimark). Vậy ta được một đơn ánh liên tục từ không gian compact $\Delta(\mathcal{A})$ (@thm:gelf-compact-space) đến $\mathbb{T}^2$, và nó là một phép đồng phôi lên một tập đóng $X \subseteq \mathbb{T}^2$ (@thm:tcpt-homeomorphism). Theo @thm:gelf-naimark, mỗi hàm liên tục $f$ trên $\mathbb{T}^2$, thu hẹp trên $X$, ứng với một toán tử $\pi(f) \in \mathcal{A}$. Ánh xạ $f \mapsto \pi(f)$ bảo toàn tổng, tích và phép liên hợp, $\|\pi(f)\| \leq \sup|f|$, và $\theta \mapsto e(m \cdot \theta)$ được đưa đến $\pi(m)$.

Nếu $f \geq 0$, thì $f = h^2$ với một hàm thực $h$, và $\langle \pi(f)v, v \rangle = \|\pi(h)v\|^2 \geq 0$. Vậy theo @thm:rmk-riesz, có một độ đo $\mu_v$ với
$$ \langle \pi(f)v, v \rangle = \int f \, d\mu_v \qquad \text{với mọi hàm liên tục } f \colon \mathbb{T}^2 \to \mathbb{C} . $$ {#eq:kazh-functional}
Nó là độ đo duy nhất thỏa mãn @eq:kazh-measure, vì các tổ hợp của các hàm $e(m \cdot \theta)$ là trù mật trong $C(\mathbb{T}^2)$ (@thm:sw-complex). Hơn nữa, tích phân của các hàm liên tục xác định duy nhất một độ đo Borel hữu hạn trên $\mathbb{T}^2$ (@thm:rmk-regular).

*Phần 1.* Công thức đầu tiên là trường hợp $m = 0$. Cho $f_n(\theta)$ là trung bình cộng của $e(m \cdot \theta)$ trên $n^2$ điểm $m$ của hình hộp $\{ 0, \dots, n-1 \}^2$. Theo công thức tổng của cấp số nhân, $f_n(\theta) \to 0$ với $\theta \neq 0$, và $f_n(0) = 1$. Ngoài ra $|f_n| \leq 1$. Cho $v_n = \pi(f_n)v$, trung bình cộng của các vectơ $\pi(m)v$ trên hình hộp. Theo @eq:kazh-functional và @thm:mct-dominated,
$$ \|v_n - v_k\|^2 = \int |f_n - f_k|^2 \, d\mu_v \to 0 , \qquad \|v_n\|^2 = \int |f_n|^2 \, d\mu_v \to \mu_v(\{ 0 \}) . $$
Vậy $v_n$ có một giới hạn $z$. Tịnh tiến hình hộp theo $e_j$ làm thay đổi $n$ điểm của nó, nên $\|\pi(e_j)v_n - v_n\| \leq \frac2n\|v\|$, và $z$ là bất động. Phép chiếu $P$ giao hoán với mọi $\pi(m)$, nên $Pv_n = Pv$, và $z = Pz = Pv$.

*Phần 2.* Cho $f$ là hàm liên tục với $0 \leq f \leq 1$, và cho $B = \pi(f - \frac12)$. Khi đó $B$ là tự liên hợp và $\|B\| \leq \frac12$. Vì $\|v\| = \|w\|$, hằng số $\frac12$ triệt tiêu, và
$$ \int f \, d\mu_v - \int f \, d\mu_w = \langle Bv, v \rangle - \langle Bw, w \rangle = \operatorname{Re}\langle B(v - w), v + w \rangle . $$
Giá trị tuyệt đối không quá $\frac12\|v - w\| \cdot \|v + w\| \leq \|v - w\|$. Hàm chỉ thị của $E$ là một giới hạn của những hàm $f$ như vậy trong $L^1(\mu_v + \mu_w)$ (@thm:rmk-cc-dense, rồi cắt tại $0$ và $1$).
:::

Trong một biểu diễn $\pi$ của $\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$, với $g \in SL(2, \mathbb{Z})$ ta có
$$ \langle \pi(m)\pi(g)v, \pi(g)v \rangle = \langle \pi(g^{-1}m)v, v \rangle = \int e\big( m \cdot (g^{-1})^{\mathsf T}\theta \big) \, d\mu_v(\theta) , $$
và $(g^{-1})^{\mathsf T}\theta \in E$ có nghĩa là $\theta \in g^{\mathsf T}E$. Vậy nhóm này dịch chuyển độ đo bằng các ma trận chuyển vị:
$$ \mu_{\pi(g)v}(E) = \mu_v(g^{\mathsf T}E) . $$ {#eq:kazh-transpose}
Chú ý rằng $u^{\mathsf T} = l$ và $l^{\mathsf T} = u$. Nếu $v$ hầu bất biến, thì $\mu_v$ cũng hầu bất biến dưới $u$ và $l$. Nhưng ở gần $0$, hai ma trận này đẩy các điểm của mặt phẳng ra xa nhau.

::: proof
(của @thm:kazh-relative) Giả sử một biểu diễn có một vectơ đơn vị $v$ mà mỗi phần tử của $S$ dịch chuyển một khoảng nhỏ hơn $\varepsilon = \frac15$, và $\mathbb{Z}^2$ không giữ cố định vectơ $\neq 0$ nào. Cho $\mu = \mu_v$. Khi đó $\mu(\mathbb{T}^2) = 1$ và $\mu(\{ 0 \}) = 0$.

*Phần lớn độ đo nằm gần $0$.* Ta biểu diễn các điểm của $\mathbb{T}^2$ bởi $\theta = (x, y)$ với $x, y \in (-\frac12, \frac12]$. Theo @eq:kazh-functional,
$$ \int |e(x) - 1|^2 \, d\mu = \|\pi(e_1)v - v\|^2 < \varepsilon^2 . $$
Ở đây $|e(x) - 1|^2 = 4\sin^2\pi x \geq 2$ nếu $|x| \geq \frac14$. Vậy $\mu(|x| \geq \frac14) \leq \frac12\varepsilon^2$, và điều tương tự đúng với $y$. Cho $Q$ là hình vuông $|x|, |y| < \frac14$. Độ đo của phần bù của nó không quá $\varepsilon^2$.

*Bốn góc.* Ta chia mặt phẳng bỏ đi $0$ thành hai góc kép (@fig:kazh-torus):
$$ \begin{aligned} W_+ &= \{ x > 0,\ y \geq 0 \} \cup \{ x < 0,\ y \leq 0 \} , \\ W_- &= \{ x \leq 0,\ y > 0 \} \cup \{ x \geq 0,\ y < 0 \} . \end{aligned} $$
Cho $E_\pm = W_\pm \cap Q$. Trên $Q$, các ma trận $u$, $l$ và các nghịch đảo của chúng có các giá trị với các tọa độ có giá trị tuyệt đối nhỏ hơn $\frac12$. Vậy ở đây ta có thể tính trong mặt phẳng. Với $(x, y) \in E_+$ mà $x > 0$, $y \geq 0$, ảnh $u(x, y) = (x + y, y)$ có tọa độ thứ nhất lớn hơn tọa độ thứ hai. Còn $l(x, y) = (x, x + y)$ có tọa độ thứ hai ít nhất bằng tọa độ thứ nhất. Cả hai nằm trong $W_+$, và nửa kia của $E_+$ là ảnh dưới $-1$. Vậy $uE_+$ và $lE_+$ là các tập con rời nhau của $W_+$. Cho $r_\pm$ là độ đo của phần của $W_\pm$ nằm ngoài $Q$. Khi đó
$$ \mu(uE_+) + \mu(lE_+) \leq \mu(E_+) + r_+ . $$
Theo @eq:kazh-transpose, $\mu(uE_+) = \mu_{\pi(l)v}(E_+)$, và số này ít nhất là $\mu(E_+) - \varepsilon$ theo @lem:kazh-measure. Điều tương tự đúng với $lE_+$. Kết hợp lại,
$$ 2\mu(E_+) - 2\varepsilon \leq \mu(E_+) + r_+ , \qquad \text{nên} \qquad \mu(E_+) \leq 2\varepsilon + r_+ . $$
Trên $E_-$, ta dùng $u^{-1}(x, y) = (x - y, y)$ và $l^{-1}(x, y) = (x, y - x)$. Với $x \leq 0$, $y > 0$, ảnh thứ nhất có $|x - y| \geq |y|$, và ảnh thứ hai có $|y - x| > |x|$. Vậy các ảnh là các tập con rời nhau của $W_-$, và $\mu(E_-) \leq 2\varepsilon + r_-$.

*Mâu thuẫn.* Xuyến bỏ đi $0$ là hợp của $E_+$, $E_-$ và phần bù của $Q$, và $r_+ + r_- \leq \varepsilon^2$. Vậy
$$ 1 = \mu(\mathbb{T}^2 \setminus \{ 0 \}) \leq (2\varepsilon + r_+) + (2\varepsilon + r_-) + \varepsilon^2 \leq 4\varepsilon + 2\varepsilon^2 . $$
Nhưng với $\varepsilon = \frac15$, vế phải là $0.88$.
:::

::: figure fig:kazh-torus {fig=g17-kazh-torus width=1.0}
Trái: hai góc kép trong hình vuông $Q$. Giữa: các ảnh của $E_+$ dưới $u$ và $l$ rời nhau và vẫn nằm trong $W_+$. Phải: các ảnh của $E_-$ dưới $u^{-1}$ và $l^{-1}$ rời nhau và vẫn nằm trong $W_-$. Hình vuông nét đứt có cạnh $1$.
:::

@exr:kazh-explicit cải thiện số $\frac15$ thành $\sin 15^\circ = 0.2588$.

## Ba bản sao

*Ma trận sơ cấp* $e_{ij}$ với $i \neq j$ có phần tử $1$ trên đường chéo và tại vị trí $(i, j)$, và $0$ ở các vị trí khác. Lũy thừa $e_{ij}^k$ có phần tử $k$ tại vị trí này.

Với mỗi cột $j$, hai ma trận $e_{ij}$ với $i \neq j$ sinh ra một nhóm $N_j \cong \mathbb{Z}^2$. Các ma trận của $SL(3, \mathbb{Z})$ chỉ thay đổi hai tọa độ kia tạo thành một nhóm $H_j \cong SL(2, \mathbb{Z})$. Với $j = 3$, các tích là
$$ \begin{pmatrix} g & m \\ 0 & 1 \end{pmatrix} \begin{pmatrix} g' & m' \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} gg' & m + gm' \\ 0 & 1 \end{pmatrix} . $$
Vậy $N_3H_3 \cong \mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$, và $e_{13}, e_{23}, e_{12}, e_{21}$ ứng với $e_1, e_2, u, l$. Với một thứ tự khác của các tọa độ, ta được điều tương tự cho các cột $1$ và $2$ (@fig:kazh-matrices). Mỗi ma trận sơ cấp nằm trong một nhóm $N_j$, và các phần tử sinh của ba bản sao là sáu ma trận sơ cấp.

::: figure fig:kazh-matrices {fig=g17-kazh-matrices width=0.95}
Ba bản sao của $\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$ trong $SL(3, \mathbb{Z})$. Các vị trí tô đậm trong cột $j$ thuộc $N_j$, các vị trí tô nhạt thuộc $H_j$.
:::

::: definition def:kazh-bounded-generation (Tính sinh bị chặn)
Một nhóm $G$ có **tính sinh bị chặn** nếu có các nhóm con cyclic $C_1, \dots, C_k$ của $G$, không nhất thiết khác nhau, với $G = C_1C_2 \cdots C_k$.
:::

Chẳng hạn, $\mathbb{Z}^n$ có tính chất này. Nhóm tự do $F_2$ và $SL(2, \mathbb{Z})$ không có nó [@bekka2008, Section 4.1]. Với các ma trận lớn hơn, có một định lý của Carter và Keller. Ta phát biểu nó mà không chứng minh.

::: theorem thm:kazh-carter-keller (Carter và Keller, phát biểu mà không chứng minh)
Mỗi ma trận trong $SL(3, \mathbb{Z})$ là một tích của không quá $48$ lũy thừa $e_{ij}^k$ của các ma trận sơ cấp.
:::

Một chứng minh với số này nằm trong [@bekka2008, Theorem 4.1.3]. Thuật toán Euclid không cho điều này, vì số bước của nó không bị chặn.

::: theorem thm:kazh-sl3 (SL(3, Z) có tính chất (T))
Cho $S$ là tập gồm sáu ma trận sơ cấp. Khi đó $(S, \frac{1}{480})$ là một cặp Kazhdan của $SL(3, \mathbb{Z})$.
:::

::: proof
Cho $\pi$ là một biểu diễn unita có một vectơ đơn vị $v$ mà mỗi $e_{ij}$ dịch chuyển một khoảng nhỏ hơn $\frac{1}{480}$. Chọn $\delta < \frac{1}{96}$ sao cho tất cả chúng đều dịch chuyển $v$ một khoảng không quá $\delta \cdot \frac15$. Ta thu hẹp $\pi$ trên $N_jH_j$. Theo @thm:kazh-relative và @lem:kazh-near cho cặp $(N_jH_j, N_j)$, mỗi phần tử của $N_j$ dịch chuyển $v$ một khoảng không quá $2\delta$. Vậy với mọi $i \neq j$ và *mọi* $k \in \mathbb{Z}$,
$$ \| \pi(e_{ij}^k)v - v \| \leq 2\delta < \frac{1}{48} . $$
Vì $\|\pi(gh)v - v\| \leq \|\pi(g)v - v\| + \|\pi(h)v - v\|$, mỗi $g \in SL(3, \mathbb{Z})$ dịch chuyển $v$ một khoảng không quá $96\delta < 1$ (@thm:kazh-carter-keller). Vậy $\pi$ có một vectơ bất động $\neq 0$ theo @cor:kazh-bounded.
:::

Đây là phương pháp của Shalom. Số $\frac{1}{480} = 0.0021$ còn xa giá trị thật: một chứng minh bằng máy tính cho $0.3001$ với cùng sáu ma trận này [@kalubanowak2018].

::: check chk:kazh-sl3
1. Độ đo $\mu_v$ nào ứng với một vectơ $v$ mà $\mathbb{Z}^2$ giữ cố định? Và với một vectơ riêng có $\pi(m)v = e(m \cdot \theta_0)v$?
2. Nếu ta bỏ $l$ thì ở chỗ nào chứng minh của @thm:kazh-relative không còn đúng?
3. Viết ma trận $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ thành một tích của $u$ và $l$. Nó đưa $E_+$ vào góc kép nào?
:::

---
title: "Ánh xạ mũ"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/03-rgeo-exp.md
source_hash: "278c0426"
translator: agent
reviewed_by: ""
---

Cố định một điểm $p$ và cho mọi đường trắc địa xuất phát từ $p$, mỗi đường chạy trong thời gian $1$. Vectơ đầu dài hơn thì đi xa hơn. Điều này cho một ánh xạ từ không gian tiếp xúc đến đa tạp.

::: definition def:rgeo-exp (Ánh xạ mũ)
Gọi $\mathcal{E} \subseteq TM$ là tập mọi $v$ với $1 \in I_v$. **Ánh xạ mũ Riemann** là
$$ \exp \colon \mathcal{E} \to M, \qquad \exp(v) = \gamma_v(1) . $$ {#eq:rgeo-exp}
Thu hẹp của nó lên $\mathcal{E}_p = \mathcal{E} \cap T_pM$ được viết là $\exp_p$.
:::

Theo @thm:rgeo-geodesic-flow, tập $\mathcal{E}$ mở trong $TM$ và $\exp$ trơn. Theo phần 3 của định lý này, $\exp_p(tv) = \gamma_v(t)$. Vậy $\exp_p$ biến tia qua $v$ thành đường trắc địa có vận tốc $v$, và $\mathcal{E}_p$ là hình sao: cùng với $v$, nó chứa $tv$ với $0 \le t \le 1$. Trên $S^n$, @eq:rgeo-models cho
$$ \exp_p(v) = \cos |v| \, p + \frac{\sin |v|}{|v|} \, v \qquad (v \ne 0) . $$ {#eq:rgeo-exp-sphere}
Ánh xạ này bọc đĩa $|v| \le \pi$ quanh mặt cầu và biến toàn bộ biên của đĩa thành $-p$. @fig:rgeo-exp cho thấy một mặt mà trên đó các tia tỏa ra và cong đi.

::: figure fig:rgeo-exp {fig=g8-rgeo-exp width=1.0}
Ánh xạ mũ tại điểm $p$ của đồ thị $z = 1.2 \, e^{-(x^2 + y^2)}$ với $x = -1.6$, $y = 0$. (a) Mặt phẳng $T_pM$ với $24$ tia có độ dài $3.2$ và các đường tròn bán kính $0.8$, $1.6$, $2.4$ và $3.2$. (b) Ảnh của các tia và các đường tròn, nhìn từ trên xuống. Đường tròn nét đứt đánh dấu chỗ nhô lên. Nó bẻ cong các đường trắc địa đi qua gần nó, và ở phía sau nó một số đường cắt nhau.
:::

Nếu $\varphi \colon M \to N$ là một phép đẳng cự địa phương và $v \in \mathcal{E}_p$, thì $\varphi \circ \gamma_v$ là đường trắc địa có vận tốc $d\varphi_p v$. Vậy
$$ \varphi(\exp_p v) = \exp_{\varphi(p)}(d\varphi_p v) . $$ {#eq:rgeo-exp-isometry}

## Gần các vectơ không

::: proposition prop:rgeo-exp-local (Đạo hàm tại không)
1. Đạo hàm của $\exp_p$ tại $0$ là ánh xạ đồng nhất của $T_pM$. Vậy $\exp_p$ biến một hình cầu nào đó quanh $0$ thành một tập mở quanh $p$ bằng một vi phôi.
2. Ánh xạ $F \colon \mathcal{E} \to M \times M$, $F(v) = (\pi(v), \exp v)$ với phép chiếu $\pi \colon TM \to M$, có đạo hàm khả nghịch tại mỗi vectơ không.
:::

::: proof
Không gian vectơ $T_pM$ là không gian tiếp xúc của chính nó tại $0$. Đạo hàm của $\exp_p$ theo hướng $v$ là $\frac{d}{dt} \exp_p(tv)$ tại $t = 0$, tức là $\gamma_v'(0) = v$. Định lý hàm ngược cho phần còn lại của 1.

Với phần 2, dùng các tọa độ $(x, y)$ của $TM$ trong chứng minh của @thm:rgeo-geodesic-flow. Tại một vectơ không, $\exp(x, y)$ có đạo hàm $1$ theo $x$, vì $\exp(x, 0) = x$, và có đạo hàm $1$ theo $y$ theo phần 1. Vậy ma trận của $dF$ có các khối $1, 0$ ở hàng thứ nhất và $1, 1$ ở hàng thứ hai. Định thức của nó là $1$.
:::

Tập $U = \exp_p(B_r(0))$ là một hình cầu chuẩn tắc bán kính $r$ quanh $p$ nếu $\exp_p$ là một vi phôi từ hình cầu mở $B_r(0) \subset T_pM$ lên $U$, và $U$ mở. Phần 1 cho một hình cầu chuẩn tắc quanh mỗi điểm. Ta cần nhiều hơn: một bán kính dùng được cho mọi điểm gần $p$.

::: lemma lem:rgeo-uniformly-normal (Lân cận chuẩn tắc đều)
Mỗi lân cận của $p \in M$ chứa một tập mở $W$ với $p \in W$ có tính chất sau với một $\varepsilon > 0$ nào đó. Với mỗi $q \in W$, tập $\exp_q(B_\varepsilon(0))$ là một hình cầu chuẩn tắc bán kính $\varepsilon$ quanh $q$, và nó chứa $W$. Vectơ $v \in B_\varepsilon(0) \subset T_qM$ với $\exp_q(v) = q'$ phụ thuộc trơn vào $(q, q') \in W \times W$.
:::

::: proof
Theo @prop:rgeo-exp-local, ánh xạ $F$ là một vi phôi từ một tập mở $\mathcal{V} \subseteq \mathcal{E}$ chứa vectơ không của $T_pM$ lên một tập mở quanh $(p, p)$. Gần $p$, mêtric có cận dưới là một hằng số nhân với bình phương của các tọa độ. Vậy với một tập mở nhỏ $U' \ni p$ và một $\varepsilon > 0$ nhỏ, tập $\mathcal{V}' = \{v \in TM : \pi(v) \in U', |v| < \varepsilon\}$ nằm trong $\mathcal{V}$. Tập $F(\mathcal{V}')$ mở và chứa $(p, p)$. Vậy nó chứa $W \times W$ với một tập mở $W \ni p$, nhỏ tùy ý.

Cho $q \in W$. Trên $B_\varepsilon(0) \subset T_qM$ ta có $F = (q, \exp_q)$. Vậy $\exp_q$ đơn ánh ở đó. Đạo hàm của nó cũng đơn ánh, vì $dF$ khả nghịch, nên đạo hàm này là một đẳng cấu. Do đó $\exp_q$ là một vi phôi từ $B_\varepsilon(0)$ lên một tập mở. Với $q' \in W$, điểm $(q, q')$ nằm trong $F(\mathcal{V}')$, nên $q' = \exp_q(v)$ với một $v \in B_\varepsilon(0)$ nào đó. Vectơ $v$ này là $F^{-1}(q, q')$, và $F^{-1}$ trơn trên $F(\mathcal{V}')$.
:::

## Tọa độ chuẩn tắc

Chọn một cơ sở trực chuẩn $e_1, \dots, e_n$ của $T_pM$ và một hình cầu chuẩn tắc $U$ quanh $p$. Các **tọa độ chuẩn tắc** tại $p$ của điểm $\exp_p(x^i e_i) \in U$ là các số $(x^1, \dots, x^n)$. Một cơ sở khác cho cùng các tọa độ, sai khác một ma trận trực giao.

::: proposition prop:rgeo-normal-coordinates (Mêtric trong tọa độ chuẩn tắc)
Trong tọa độ chuẩn tắc tại $p$, các điều sau đúng.

1. Các đường trắc địa qua $p$ là các đường thẳng $t \mapsto (tv^1, \dots, tv^n)$, chừng nào chúng còn nằm trong $U$.
2. Ta có $g_{ij}(0) = \delta_{ij}$, $\ \Gamma^k_{ij}(0) = 0$ và $\ \partial_k g_{ij}(0) = 0$.
:::

::: proof
Phần thứ nhất là $\gamma_v(t) = \exp_p(tv)$. Tại điểm $p$ ta có $\partial_i = e_i$ theo @prop:rgeo-exp-local, nên $g_{ij}(0) = \delta_{ij}$. Thay đường thẳng $x = tv$ vào @eq:rgeo-geodesic. Vì $\ddot{x} = 0$, ta được $\Gamma^k_{ij}(tv) v^i v^j = 0$. Tại $t = 0$, điều này đúng với mọi $v \in \mathbb{R}^n$. Các hệ số đối xứng theo $i$ và $j$, nên mọi $\Gamma^k_{ij}(0)$ bằng $0$. Cuối cùng, liên thông này là liên thông mêtric, nên $\partial_k g_{ij} = \Gamma^l_{ki} g_{lj} + \Gamma^l_{kj} g_{il}$, và biểu thức này bằng $0$ tại $0$.
:::

Vậy $g_{ij}(x) = \delta_{ij} + O(|x|^2)$. Mỗi mêtric trông giống mêtric Euclid, sai khác các số hạng cấp hai. Nói chung không có tọa độ nào làm mất các đạo hàm cấp hai: chúng chứa độ cong, như Chương 4 sẽ cho thấy. Các phép tính tensor tại một điểm trở nên ngắn trong tọa độ chuẩn tắc, vì ở đó $\nabla$ là đạo hàm thông thường.

Trên mặt cầu đơn vị, mêtric là $dr^2 + \sin^2 r \, d\theta^2$, với $r = |x|$. Một vectơ đơn vị ở khoảng cách $r$ có độ dài tọa độ $1$ theo hướng xuyên tâm và $r/\sin r$ theo hướng vuông góc với hướng đó. @fig:rgeo-normal cho thấy điều này.

::: figure fig:rgeo-normal {fig=g8-rgeo-normal width=1.0}
Tọa độ chuẩn tắc tại điểm $p$ của mặt cầu đơn vị. (a) Các đường lưới $x^1, x^2 = -1.2, -0.8, \dots, 1.2$ trên mặt cầu. (b) Cùng lưới đó trong mặt phẳng, với các vectơ đơn vị của mêtric tại chín điểm, vẽ theo tỉ lệ $0.25$. Tại $p$, chúng tạo thành một đường tròn. Ở khoảng cách $1.2$, chúng tạo thành một elip với các bán trục $1$ và $1.29$.
:::

## Các phép đẳng cự là cứng

::: theorem thm:rgeo-isometry-rigidity (Tính cứng của các phép đẳng cự)
Cho $M$ là một đa tạp liên thông, và cho $\varphi, \psi \colon M \to N$ là các phép đẳng cự địa phương. Nếu $\varphi(p) = \psi(p)$ và $d\varphi_p = d\psi_p$ tại một điểm $p$, thì $\varphi = \psi$.
:::

::: proof
Gọi $A$ là tập mọi $q \in M$ với $\varphi(q) = \psi(q)$ và $d\varphi_q = d\psi_q$. Tập này chứa $p$, và nó đóng vì $\varphi$, $\psi$ và các đạo hàm của chúng liên tục. Cho $q \in A$, và cho $U$ là một hình cầu chuẩn tắc quanh $q$. Theo @eq:rgeo-exp-isometry, hai ánh xạ trùng nhau tại mỗi điểm $\exp_q v$ của $U$. Vậy các đạo hàm của chúng cũng trùng nhau trên $U$, và $U \subseteq A$. Do đó $A$ mở. Vì $M$ liên thông, $A = M$.
:::

Vậy một phép đẳng cự của một $n$-đa tạp liên thông được xác định bởi một điểm và một ma trận trực giao. Kết quả tiếp theo mô tả các điểm bất động của một phép đẳng cự. Một đa tạp con nhúng $S \subseteq M$ là một **đa tạp con hoàn toàn trắc địa** nếu mỗi đường trắc địa của $M$ với $\gamma(0) \in S$ và $\gamma'(0) \in T_{\gamma(0)}S$ nằm trong $S$ khi $|t|$ nhỏ.

Khi đó các đường trắc địa của $S$, với mêtric cảm sinh, là các đường trắc địa của $M$. Thật vậy, cho $\gamma$ là một đường trắc địa như thế của $M$, nằm trong $S$ khi $|t|$ nhỏ. Theo @prop:lcc-submanifold, đạo hàm $D_t \gamma'$ của nó trong $S$ là phần tiếp xúc của $0$. Vậy $\gamma$ là một đường trắc địa của $S$, và theo tính duy nhất, nó là đường duy nhất có điều kiện đầu này.

::: proposition prop:rgeo-fixed-set (Các điểm bất động của một phép đẳng cự)
Cho $\varphi$ là một phép đẳng cự của $M$, và cho $F$ là một thành phần liên thông của tập các điểm bất động của nó. Khi đó $F$ là một đa tạp con nhúng, đóng và hoàn toàn trắc địa, và $T_pF = \{v \in T_pM : d\varphi_p v = v\}$ với $p \in F$.
:::

::: proof
Cho $p$ là một điểm bất động, đặt $V = \{v \in T_pM : d\varphi_p v = v\}$, và cho $U = \exp_p(B_r(0))$ là một hình cầu chuẩn tắc. Với $|v| < r$ ta có $\varphi(\exp_p v) = \exp_p(d\varphi_p v)$ và $|d\varphi_p v| = |v| < r$. Vì $\exp_p$ đơn ánh trên $B_r(0)$, điểm $\exp_p v$ bất động khi và chỉ khi $v \in V$. Vậy trong tọa độ chuẩn tắc, các điểm bất động trong $U$ tạo thành một phần của không gian con tuyến tính $V$.

Do đó, gần mỗi điểm $p$ của nó, tập các điểm bất động là một đa tạp con nhúng với không gian tiếp xúc $V$ tại $p$. Các thành phần của tập này mở trong nó, và số chiều là hằng trên mỗi thành phần. Vậy mỗi thành phần $F$ là một đa tạp con nhúng. Nó đóng trong tập mọi điểm bất động, và tập này đóng trong $M$. Nếu $v \in T_pF = V$, thì $\varphi \circ \gamma_v$ và $\gamma_v$ có cùng điều kiện đầu nên bằng nhau. Vậy $\gamma_v$ gồm các điểm bất động, và nó luôn nằm trong thành phần $F$ với mọi thời gian trong $I_v$.
:::

Các thành phần khác nhau có thể có số chiều khác nhau, và $F$ có thể là một điểm. Trong @exr:rgeo-point-symmetry, các thành phần là một điểm và một $\mathbb{CP}^{n-1}$ trong $\mathbb{CP}^n$.

Ví dụ, một không gian con tuyến tính của $\mathbb{R}^{n+1}$ có số chiều $k + 1$ cắt $S^n$ theo một $S^k$ hoàn toàn trắc địa. Đây là tập các điểm bất động của phép phản xạ bằng $1$ trên không gian con đó và bằng $-1$ trên phần bù trực giao của nó.

::: check chk:rgeo-exp
1. Với $|v| \le \pi$, đạo hàm của $\exp_p$ trên $S^2$ không khả nghịch ở đâu?
2. Cho $\varphi$ là một phép đẳng cự của một đa tạp liên thông $M$ với $\varphi(p) = p$ và $d\varphi_p = -1$. Chứng minh rằng $\varphi \circ \varphi = 1$.
3. Một vĩ tuyến của $S^2$, khác xích đạo, có thể là một thành phần của tập các điểm bất động của một phép đẳng cự không?
:::

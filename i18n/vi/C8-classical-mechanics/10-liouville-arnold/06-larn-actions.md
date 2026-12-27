---
title: "Các biến tác dụng"
source: content/C8-classical-mechanics/10-liouville-arnold/06-larn-actions.md
source_hash: "5ec8cbbc"
translator: agent
reviewed_by: ""
---

Các góc sống trên một xuyến. Bây giờ ta tìm các tọa độ tốt theo hướng cắt ngang các xuyến. Các giá trị $f_1, \dots, f_n$ dùng được, nhưng chúng tùy ý: $F_1^3$ cũng tốt như $F_1$. Các diện tích cho một lựa chọn tốt hơn.

## Dạng symplectic trên một xuyến

::: proposition prop:larn-lagrangian (Dạng symplectic bằng không trên các xuyến) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $\mathcal{T}$ là một thành phần chính quy của $M_f$. Khi đó $\omega_x(u, w) = 0$ với mọi $x \in \mathcal{T}$ và $u, w \in T_x\mathcal{T}$. Một vectơ $u \in T_xN$ có $\omega_x(u, w) = 0$ với mọi $w \in T_x\mathcal{T}$ thì chính nó thuộc $T_x\mathcal{T}$. Tại một điểm chính quy, một hàm trơn $G$ có $\{G, F_i\} = 0$ với mọi $i$ thì có vi phân $dG$ là một tổ hợp tuyến tính của $dF_1, \dots, dF_n$.
:::

Bạn chứng minh điều này trong @exr:larn-lagrangian. Vậy không thể có $n + 1$ hàm độc lập giao hoán Poisson. Một đa tạp con có số chiều $n$ mà trên đó $\omega$ bằng không là một đa tạp con Lagrange trong ngôn ngữ của hình học symplectic.

Bây giờ giả sử rằng $\omega = -d\lambda$ trên $N$. Trên $T^*Q$ điều này đúng với $\lambda = \sum_ip_i\,dq^i$ (@def:dfm-tautological-form). Khi đó hạn chế $\lambda|_{\mathcal{T}}$ là một $1$-dạng đóng, và các tích phân của nó trên các đường cong kín chỉ phụ thuộc vào số lần các đường cong đi vòng quanh xuyến.

::: definition def:larn-action (Các tác dụng) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $\mathcal{T}$ là một thành phần chính quy compact với các góc $\varphi$ như trong @thm:larn-liouville-arnold. Cho $\gamma_j$ là một đường cong kín mà trên đó $\varphi_j$ đi từ $0$ đến $2\pi$ và các góc khác không đổi. Các tác dụng của $\mathcal{T}$ là các số
$$ I_j = \frac1{2\pi}\oint_{\gamma_j}\lambda = \frac1{2\pi}\oint_{\gamma_j}\sum_ip_i\,dq^i , \qquad j = 1, \dots, n . $$ {#eq:larn-action-integral}
:::

@fig:larn-cycles cho thấy các đường cong $\gamma_1$ và $\gamma_2$ với $n = 2$. Với $n = 1$ xuyến là một đường cong kín trong mặt phẳng hoặc trên một mặt trụ. Nếu nó bao một miền của mặt phẳng, thì $2\pi\lvert I\rvert$ là diện tích của miền này theo định lý Stokes (@thm:stk-stokes).

::: figure fig:larn-cycles {fig=c8-larn-cycles width=0.95}
Hai đường cong cơ bản trên một xuyến và các tác dụng của chúng. (a) Các đường cong $\gamma_1$ và $\gamma_2$ trên xuyến. (b) Hai dao động tử với $\nu_1 = 1$ và $\nu_2 = 2$: các đường cong $\gamma_i$ trong các mặt phẳng của $(q^i, p_i)$. Các diện tích tô đậm là $2\pi I_1$ và $2\pi I_2$ với $I_1 = 0.5$ và $I_2 = 0.25$.
:::

::: proposition prop:larn-action-well-defined (Các tác dụng xác định tốt) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
1. Số $I_j$ không phụ thuộc vào các giá trị không đổi của các góc khác trong $\gamma_j$. Tổng quát hơn, một đường cong kín trên $\mathcal{T}$ mà trên đó mỗi $\varphi_j$ tăng $2\pi m_j$, với $m_j \in \mathbb{Z}$, có $\oint\lambda = 2\pi\sum_jm_jI_j$.
2. Nếu các góc được đổi thành $\varphi' = A\varphi + c$ với $A \in \mathrm{GL}_n(\mathbb{Z})$, thì các tác dụng đổi thành $I' = (A^{-1})^{\mathsf T}I$.
:::

::: proof
Cho $\Psi \colon T^n \to \mathcal{T}$ là vi phôi của các góc, và cho $\Psi^*\lambda = \sum_jb_j(\varphi)\,d\varphi_j$. Các hàm $b_j$ có chu kỳ $2\pi$ theo mỗi biến. Theo @prop:larn-lagrangian dạng này đóng, nên $\partial b_j/\partial\varphi_i = \partial b_i/\partial\varphi_j$.

*Phần 1.* Thoạt nhìn, tác dụng $I_j = \frac1{2\pi}\int_0^{2\pi}b_j\,d\varphi_j$ phụ thuộc vào các $\varphi_i$ với $i \ne j$. Nhưng
$$ \frac{\partial I_j}{\partial\varphi_i} = \frac1{2\pi}\int_0^{2\pi}\frac{\partial b_j}{\partial\varphi_i}\,d\varphi_j = \frac1{2\pi}\int_0^{2\pi}\frac{\partial b_i}{\partial\varphi_j}\,d\varphi_j = 0 , $$
vì $b_i$ tuần hoàn. Đây là định lý Stokes trên mặt trụ giữa hai đường cong như vậy. Vậy các $I_j$ là các hằng số. Trên $\mathbb{R}^n$ dạng đóng $\Psi^*\lambda - \sum_jI_j\,d\varphi_j$ là $dw$ với một hàm $w$, theo @thm:drc-poincare-lemma. Hiệu $w(\varphi + 2\pi e_j) - w(\varphi)$ là tích phân của $b_j - I_j$ trên một chu kỳ, và tích phân này là $0$. Vậy $w$ là một hàm trên xuyến, và
$$ \lambda|_{\mathcal{T}} = \sum_{j = 1}^nI_j\,d\varphi_j + dw . $$ {#eq:larn-form-on-torus}
Tích phân của $dw$ trên một đường cong kín là $0$, và ta được khẳng định.

*Phần 2.* Trên đường cong $\gamma'_j$ các góc $\varphi'$ tăng $2\pi e_j$. Vậy $\varphi = A^{-1}(\varphi' - c)$ tăng $2\pi A^{-1}e_j$. Theo phần 1, $I'_j = \sum_i(A^{-1})_{ij}I_i$.
:::

## Các xuyến lân cận

Các tác dụng trở nên hữu ích khi xuyến di chuyển. Để làm được điều này, ta cần các xuyến gần $\mathcal{T}$ ghép với nhau một cách trơn.

::: lemma lem:larn-neighbor-tori (Các xuyến đi thành họ) {lean="none: Mathlib không có các họ trơn những xuyến bất biến theo các giá trị của các tích phân đầu"}
Cho $\mathcal{T}$ là một thành phần chính quy compact của $M_{f^0}$. Có một hình cầu mở $B$ quanh $f^0$, một tập mở $W \supseteq \mathcal{T}$ trong $N$, và các ánh xạ trơn $v_1, \dots, v_n \colon B \to \mathbb{R}^n$ và $\sigma \colon B \to W$ với các tính chất sau. Với mỗi $f \in B$ các vectơ $v_1(f), \dots, v_n(f)$ là một cơ sở của $\mathbb{R}^n$, và
$$ \Psi(\varphi, f) = g^{\tau}(\sigma(f)) , \quad \tau = \sum_j\frac{\varphi_j}{2\pi}v_j(f) , \qquad F(\Psi(\varphi, f)) = f , $$ {#eq:larn-family}
xác định một vi phôi $\Psi \colon T^n \times B \to W$. Vậy mỗi $W \cap M_f$ với $f \in B$ là một thành phần chính quy của $M_f$ và là một xuyến.
:::

::: proof
*Một tập có các dòng đầy đủ.* Theo @lem:larn-regular-component, $\mathcal{T}$ mở trong $M_{f^0}$. Nó compact, nên nó có một lân cận mở $V$ với bao đóng compact $\bar V$ sao cho $\bar V \cap M_{f^0} = \mathcal{T}$. Ta có thể lấy tập $V$ nhỏ đến mức mọi điểm của nó đều chính quy. Hàm liên tục $\lvert F - f^0\rvert$ không có không điểm nào trên tập compact $\partial V = \bar V \setminus V$. Vậy ở đó nó ít nhất bằng một $\delta > 0$ nào đó. Cho $B$ là hình cầu mở bán kính $\delta$ quanh $f^0$, và cho $W_0 = V \cap F^{-1}(B)$. Với $f \in B$ tập $M_f \cap V = M_f \cap \bar V$ compact. Một đường cong tích phân của $X_{F_i}$ xuất phát trong $M_f \cap V$ giữ nguyên giá trị $f$. Vậy nó không thể đến $\partial V$, và nó ở lại trong một tập compact. Theo @prop:vff-escape nó tồn tại với mọi thời điểm. Vậy các trường $X_{F_i}$ đầy đủ trên đa tạp $W_0$. Chúng giao hoán, và như trong @prop:larn-action chúng cho một tác động $g^\tau$ của $\mathbb{R}^n$ lên $W_0$ giữ nguyên $F$.

*Một lát cắt.* $F$ là một phép ngập tại $x_0 \in \mathcal{T}$. Theo @thm:sie-submersion-sections, với một hình cầu $B$ nhỏ hơn có một $\sigma \colon B \to W_0$ trơn với $F(\sigma(f)) = f$ và $\sigma(f^0) = x_0$. Cho
$$ G \colon \mathbb{R}^n \times B \to W_0 , \qquad G(\tau, f) = g^\tau(\sigma(f)) . $$
Khi đó $dG(\partial_{\tau_i}) = X_{F_i}$. $n$ vectơ này độc lập và nằm trong hạt nhân của $dF$, còn $dF(dG(\partial_{f_i})) = e_i$. Vậy $dG$ khả nghịch, và $G$ là một vi phôi địa phương. Cho $W$ là ảnh mở của nó. Quỹ đạo $W \cap M_f$ của $\sigma(f)$ mở trong $M_f \cap V$, theo chứng minh của @lem:larn-open-orbit. Phần bù của nó trong $M_f \cap V$ là một hợp của các quỹ đạo, nên nó cũng mở. Do đó $W \cap M_f$ compact và liên thông, và nó là một thành phần của $M_f$. Theo @thm:larn-tori nó là một xuyến, và $\Gamma(f) = \{\tau \mid G(\tau, f) = \sigma(f)\}$ là một dàn.

*Một cơ sở trơn.* Cho $v_1, \dots, v_n$ là một cơ sở của $\Gamma(f^0)$. Gần $(v_j, f^0)$ ánh xạ $G$ có một nghịch đảo trơn. Giá trị của nghịch đảo này tại $\sigma(f)$ có dạng $(v_j(f), f)$, và $v_j(f)$ trơn với $v_j(f^0) = v_j$ và $v_j(f) \in \Gamma(f)$. Với một $B$ nhỏ hơn các vectơ $v_j(f)$ độc lập.

Chúng sinh ra $\Gamma(f)$ nếu $B$ đủ nhỏ. Nếu không, có $f^k \to f^0$ và $\tau^k \in \Gamma(f^k)$ không phải là các tổ hợp nguyên của các $v_j(f^k)$. Trừ đi các tổ hợp nguyên cho đến khi $\tau^k = \sum_jc_j^kv_j(f^k)$ với $\lvert c_j^k\rvert \le \frac12$. Ta vẫn có $\tau^k \ne 0$. Một dãy con hội tụ đến $\tau = \sum_jc_jv_j$ với $\lvert c_j\rvert \le \frac12$. Do tính liên tục $\tau \in \Gamma(f^0)$, nên các $c_j$ là các số nguyên, và $\tau = 0$. Nhưng $G$ là đơn ánh gần $(0, f^0)$, và $G(\tau^k, f^k) = \sigma(f^k) = G(0, f^k)$ với $\tau^k \to 0$. Vậy $\tau^k = 0$ với $k$ lớn, một mâu thuẫn.

*Ánh xạ.* $\Psi$ xác định tốt và, như trong chứng minh của @thm:larn-tori, là một vi phôi địa phương. Nó là toàn ánh. Nó là đơn ánh, vì $f = F(\Psi(\varphi, f))$ và vì $v_j(f)$ là một cơ sở của $\Gamma(f)$.
:::

Các đường cong $\gamma_j(f)$, mà trên đó chỉ $\varphi_j$ thay đổi, bây giờ di chuyển trơn theo $f$. Vậy các tác dụng là các hàm trơn $I_j(f)$ trên $B$.

::: lemma lem:larn-actions-independent (Các tác dụng là các tọa độ) {lean="none: chứng minh cần một họ trơn các xuyến bất biến, mà Mathlib không có"}
Trong tình huống của @lem:larn-neighbor-tori cho $\omega = -d\lambda$ trên $W$. Khi đó
$$ \frac{\partial I_j}{\partial f_i}(f) = \frac1{2\pi}v_j^i(f) , $$ {#eq:larn-action-derivative}
trong đó $v_j^i$ là thành phần thứ $i$ của $v_j$. Nói riêng $\det(\partial I_j/\partial f_i) \ne 0$, và dòng của trường Hamilton của $I_j \circ F$ trên $W$ là $\varphi_j \mapsto \varphi_j + s$. Nó có chu kỳ $2\pi$.
:::

::: proof
Viết $\Psi^*\lambda = \sum_jb_j\,d\varphi_j + \sum_ic_i\,df_i$. Theo @eq:larn-family, $\Psi$ đưa $\partial_{\varphi_j}$ thành $\frac1{2\pi}\sum_iv_j^iX_{F_i}$. Ta có $\omega(X_{F_l}, w) = dF_l(w)$ với mỗi vectơ $w$, và $dF_l(d\Psi(\partial_{f_i}))$ là $1$ với $l = i$ và là $0$ trong các trường hợp khác. Vậy
$$ \frac1{2\pi}v_j^i = (\Psi^*\omega)(\partial_{\varphi_j}, \partial_{f_i}) = -d(\Psi^*\lambda)(\partial_{\varphi_j}, \partial_{f_i}) = \frac{\partial b_j}{\partial f_i} - \frac{\partial c_i}{\partial\varphi_j} . $$ {#eq:larn-action-computation}
Lấy trung bình theo $\varphi_j$ từ $0$ đến $2\pi$. Số hạng cuối cho $0$, vì $c_i$ tuần hoàn, và trung bình của $b_j$ là $I_j$. Điều này chứng minh @eq:larn-action-derivative. Các vectơ $v_j$ độc lập, nên định thức khác $0$. Cuối cùng, trường Hamilton của $I_j \circ F$ là $\sum_i\frac{\partial I_j}{\partial f_i}X_{F_i} = \frac1{2\pi}\sum_iv_j^iX_{F_i}$, tức là $\partial_{\varphi_j}$.
:::

Trong tất cả các hàm của các tích phân đầu, các tác dụng ứng với mọi cách chọn các góc là, sai khác các hằng số, đúng những hàm mà dòng của chúng có chu kỳ nhỏ nhất $2\pi$ trên mỗi quỹ đạo. Điều này giải thích thừa số $\frac1{2\pi}$ trong định nghĩa.

::: pitfall pit:larn-primitive (Nguyên hàm có ảnh hưởng)
Nếu $\lambda$ được thay bằng $\lambda + \beta$ với một dạng đóng $\beta$, thì $I_j$ thay đổi một lượng $\frac1{2\pi}\oint_{\gamma_j}\beta$. Đây là một hằng số trên $B$, vì các đường cong $\gamma_j(f)$ đồng luân với nhau (@thm:drc-homotopy-invariance). Nó có thể khác $0$: với mặt trụ $T^*S^1$ và $\beta = d\varphi$ nó là $1$. Vậy các tác dụng được xác định sai khác các hằng số và $\mathrm{GL}_n(\mathbb{Z})$. Trên một $N$ tổng quát, nơi $\omega$ chỉ là đóng, mục sau tìm một nguyên hàm gần $\mathcal{T}$.
:::

::: check chk:larn-actions
1. Tìm tác dụng của mức $M = \text{const}$ với $H = M^2/(2mr_0^2)$ trên $T^*S^1$, với $\lambda = M\,d\theta$.
2. Xuyến $F_i = f_i$ của hai dao động tử có $\nu_1 = \nu_2 = 1$. $\oint\lambda$ trên một quỹ đạo của $H = F_1 + F_2$ là bao nhiêu?
3. Các tác dụng thay đổi thế nào nếu hướng của $\gamma_1$ bị đảo ngược?
:::

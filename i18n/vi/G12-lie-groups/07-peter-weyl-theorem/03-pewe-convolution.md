---
title: "Toán tử tích chập"
source: content/G12-lie-groups/07-peter-weyl-theorem/03-pewe-convolution.md
source_hash: "d151da9e"
translator: agent
reviewed_by: ""
---

Nhóm $G$ tác động lên các hàm trên $G$ từ hai phía. Với $a \in G$, cho
$$ (L_ah)(g) = h(a^{-1}g) , \qquad (R_ah)(g) = h(ga) . $$ {#eq:pewe-translations}
Khi đó $L_aL_b = L_{ab}$ và $R_aR_b = R_{ab}$, và mỗi $L_a$ giao hoán với mỗi $R_b$. Trong $L^2(G)$, các ánh xạ này là unita, vì $\mu_G$ bất biến từ cả hai phía.

::: definition def:pewe-regular (Biểu diễn chính quy) {lean="none: thư viện này chỉ có tác động trên các hàm, không có trên các lớp bình phương khả tích"}
**Biểu diễn chính quy trên $L^2(G)$** là tác động của $G$ bởi các ánh xạ $R_a$. Biểu diễn chính quy trái là tác động bởi các ánh xạ $L_a$.
:::

Các tác động này liên tục: với mỗi $h \in L^2(G)$, ánh xạ $a \mapsto R_ah$ từ $G$ vào $L^2(G)$ liên tục. Với $h$ liên tục, điều này suy ra từ tính liên tục đều của $h$ trên không gian compact $G$, ngay cả theo chuẩn cực đại. Với $h$ và $\varepsilon > 0$ bất kỳ, lấy một hàm liên tục $h_1$ với $\lVert h - h_1 \rVert < \varepsilon$ (@thm:rmk-cc-dense). Khi đó $\lVert R_ah - R_bh \rVert \le 2\varepsilon + \lVert R_ah_1 - R_bh_1 \rVert$, và số hạng cuối nhỏ hơn $\varepsilon$ nếu $b$ gần $a$.

## Tích chập

::: definition def:pewe-convolution (Tích chập)
Với $f, h \in L^2(G)$, **tích chập trên một nhóm compact** là
$$ (f * h)(g) = \int_G f(x)\,h(x^{-1}g) \, dx = \int_G f(gy^{-1})\,h(y) \, dy . $$ {#eq:pewe-convolution}
:::

::: lean def:pewe-convolution
:::

Dạng thứ hai đến từ $x = gy^{-1}$, và phép thế này bảo toàn $\mu_G$. Nếu $f, h \ge 0$ là các mật độ của hai phần tử ngẫu nhiên độc lập $g_2$ và $g_1$ của $G$ thì $f * h$ là mật độ của $g_2g_1$.

::: proposition prop:pewe-convolution (Các quy tắc cho tích chập) {lean="none: thư viện này có tích chập, nhưng không có các quy tắc này"}
Cho $f, h, k \in L^2(G)$.

1. Tích phân tồn tại với mỗi $g$, hàm $f * h$ liên tục, và $\lVert f * h \rVert_\infty \le \lVert f \rVert\,\lVert h \rVert$.
2. $(f * h) * k = f * (h * k)$.
3. $L_a(f * h) = (L_af) * h$ và $R_a(f * h) = f * (R_ah)$ với $a \in G$.
4. Với $f^*(g) = \overline{f(g^{-1})}$, ta có $\langle f * h, k \rangle = \langle h, f^* * k \rangle$.
5. Cho $V$ và $V'$ bất khả quy. Với $v, w \in V$ và $v', w' \in V'$, tích chập $\varphi_{v,w} * \varphi_{v',w'}$ là $0$ nếu $V \not\cong V'$. Nếu $V = V'$, nó là
$$ \varphi_{v,w} * \varphi_{v',w'} = \frac{\langle v', w \rangle}{d_V}\,\varphi_{v,w'} . $$ {#eq:pewe-coefficient-convolution}
:::

::: proof
1\. Hàm $x \mapsto h(x^{-1}g)$ có cùng chuẩn như $h$. Vậy bất đẳng thức Cauchy-Schwarz cho tích phân và cận trên. Nếu $f$ liên tục thì dạng thứ hai trong @eq:pewe-convolution và tính liên tục đều của $f$ cho thấy rằng $f * h$ liên tục. Với $f$ bất kỳ, chọn các hàm liên tục $f_n \to f$ trong $L^2(G)$. Nhờ cận trên này, $f_n * h \to f * h$ một cách đều, nên giới hạn liên tục.

2\. Với các hàm liên tục, cả hai vế tại $g$ là tích phân kép của $f(x)\,h(x^{-1}y)\,k(y^{-1}g)$, theo @thm:fub-fubini và phép thế $y \to xy$. Theo phần 1, cả hai vế phụ thuộc liên tục vào $f, h, k \in L^2(G)$, và các hàm liên tục trù mật.

3\. $(f * h)(a^{-1}g) = \int f(x)\,h(x^{-1}a^{-1}g) \, dx = \int f(a^{-1}y)\,h(y^{-1}g) \, dy$ với $y = ax$. Quy tắc thứ hai là định nghĩa với $ga$ thay cho $g$.

4\. Ta có thể lấy các hàm liên tục. Với $g = xy$, vế trái là tích phân kép của $\overline{h(y)}\;\overline{f(x)}\,k(xy)$. Thay $x$ bằng $x^{-1}$. Khi đó tích phân theo $x$ là $\int f^*(x)\,k(x^{-1}y) \, dx = (f^* * k)(y)$.

5\. Vì $\langle v', x^{-1}gw' \rangle = \langle xv', gw' \rangle = \overline{\langle gw', xv' \rangle}$, giá trị tại $g$ là $\int \overline{\langle gw', xv' \rangle}\,\langle v, xw \rangle \, dx$. Bây giờ áp dụng @thm:pewe-orthogonality.
:::

Phần 5 là phép nhân ma trận, sai khác nhân tử $1/d_V$. Với $\chi_V = \sum_i \varphi_{e_i,e_i}$, nó cho
$$ \chi_V * \varphi = \varphi * \chi_V = \frac{1}{d_V}\,\varphi \quad (\varphi \in \mathcal{M}(V)) , \qquad \chi_V * \varphi = \varphi * \chi_V = 0 \quad (\varphi \in \mathcal{M}(V'), \; V' \not\cong V) . $$ {#eq:pewe-character-convolution}
Vậy $h \mapsto d_V \, h * \chi_V$ giữ nguyên $\mathcal{M}(V)$ và khử mỗi $\mathcal{M}(V')$ với $V' \not\cong V$.

## Một hàm hẹp gần như là ánh xạ đồng nhất

Nếu $k \ge 0$ có tích phân $1$ thì $(k * h)(g)$ là một trung bình của các giá trị của $h$. Nếu $k$ triệt tiêu bên ngoài một lân cận nhỏ của $e$ thì chỉ các giá trị tại các điểm gần $g$ được tính đến (@fig:pewe-kernel).

::: figure fig:pewe-kernel {fig=g12-pewe-kernel width=1.0}
Tích chập trên đường tròn. Bên trái: một hàm $k \ge 0$ có tích phân $1$, triệt tiêu bên ngoài một cung $30^\circ$ về mỗi phía của $e$. Bên phải: một hàm bậc thang $h$ (nét đứt) và hàm liên tục $k * h$. Hai hàm chỉ khác nhau gần các bước nhảy của hàm bậc thang.
:::

::: lemma lem:pewe-narrow (Các hàm hẹp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với $h \in C(G)$ và $\varepsilon > 0$, có một hàm liên tục $k \ge 0$ với $\int_G k \, dg = 1$ và $k(g^{-1}) = k(g)$ sao cho $\lVert k * h - h \rVert_\infty \le \varepsilon$.
:::

::: proof
Ánh xạ $x \mapsto L_xh$ liên tục theo chuẩn cực đại. Vậy có $r > 0$ sao cho $\lVert L_xh - h \rVert_\infty \le \varepsilon$ nếu $d(x, e) < r$ hoặc $d(x^{-1}, e) < r$, ở đó $d$ là metric của $G$. Cho $k_0(x) = \max(0, r - d(x, e))$, và cho $k$ là $k_0(x) + k_0(x^{-1})$ chia cho tích phân của nó. Khi đó $k(x) = 0$ trừ khi $\lVert L_xh - h \rVert_\infty \le \varepsilon$. Vậy $|(k * h)(g) - h(g)| \le \int k(x)\,|h(x^{-1}g) - h(g)| \, dx \le \varepsilon$.
:::

## Toán tử của một hàm liên tục

Với $k \in C(G)$, cho $T_k \colon L^2(G) \to L^2(G)$ là toán tử $T_kh = k * h$. Một [[compact-operator|toán tử compact]] đưa mỗi dãy bị chặn đến một dãy có một dãy con hội tụ.

::: lemma lem:pewe-compact (Các toán tử tích chập là compact) {lean="none: Mathlib có toán tử compact, nhưng không có tính compact của các toán tử tích chập trên một nhóm compact"}
Cho $k \in C(G)$. Khi đó các giá trị của $T_k$ là các hàm liên tục, $T_kR_a = R_aT_k$ với mọi $a \in G$, và $T_k$ là một toán tử compact. Nếu $k(g^{-1}) = \overline{k(g)}$ thì $T_k$ tự liên hợp.
:::

::: proof
Hai khẳng định đầu và khẳng định cuối là các phần 1, 3 và 4 của @prop:pewe-convolution. Với tính compact, viết $(T_kh)(g) = \int K(g, y)\,h(y) \, dy$ với $K(g, y) = k(gy^{-1})$. Nhân này liên tục trên không gian metric compact $G \times G$. Các tổng hữu hạn $\sum_i u_i(g)\,v_i(y)$ với $u_i, v_i \in C(G)$ tạo thành một đại số. Nó chứa các hằng số và liên hợp của mỗi phần tử. Nó tách các điểm, vì $C(G)$ tách các điểm của $G$. Vậy theo định lý Stone-Weierstrass (@thm:sw-complex), có các tổng $K_n$ thuộc loại này với $\lVert K_n - K \rVert_\infty \to 0$.

Toán tử với nhân $K_n = \sum_i u_iv_i$ đưa $h$ đến $\sum_i \big( \int v_ih \, dy \big)u_i$. Ảnh của nó có số chiều hữu hạn, nên nó compact. Khoảng cách từ nó đến $T_k$ theo chuẩn toán tử nhiều nhất là $\lVert K_n - K \rVert_\infty$. Vậy $T_k$ là một giới hạn của các toán tử compact, và nó compact theo @prop:fred-ideal.
:::

Định lý phổ cho các toán tử compact tự liên hợp (@thm:cst-spectral) áp dụng được cho $T_k$. Vậy $L^2(G)$ là tổng trực giao của hạt nhân của $T_k$ và của các không gian riêng ứng với các trị riêng $\lambda \ne 0$, các không gian này có số chiều hữu hạn. Mỗi không gian riêng bất biến dưới mọi $R_a$, vì $T_k$ giao hoán với chúng.

Nếu $k$ cũng là một hàm lớp thì ta biết các trị riêng. Với $\varphi = \varphi_{v,w} \in \mathcal{M}(V)$, ta có $(k * \varphi)(g) = \int k(x)\,\langle xv, gw \rangle \, dx = \langle Bv, gw \rangle$, ở đó $B = \int \overline{k(x)}\,x|_V \, dx$. $B$ này giao hoán với $G$. Với $V$ bất khả quy, nó là một vô hướng có vết $\int \overline{k}\,\chi_V \, dg$. Vậy
$$ k * \varphi = \lambda_V\,\varphi \quad (\varphi \in \mathcal{M}(V)) , \qquad \lambda_V = \frac{1}{d_V}\int_G k\,\overline{\chi_V} \, dg . $$ {#eq:pewe-eigenvalue}
Không gian $\mathcal{M}(V)$ có số chiều $d_V^2$ ứng với trị riêng $\lambda_V$.

::: example ex:pewe-eigenvalues (Các trị riêng trên $SO(3)$)
Trên $SO(3)$, lấy hàm lớp $k = c\cos^{2m}\frac\theta2$, ở đó $\theta$ là góc của phép xoay và $c$ làm cho tích phân bằng $1$. Trên $SU(2)$, hàm $(2\cos\frac\theta2)^{2m}$ là đặc trưng của tích tensor của $2m$ bản sao của $V_1 = \mathbb{C}^2$. Ở đó, ma trận đường chéo với các phần tử $e^{\pm i\theta/2}$ có trị riêng $e^{ij\theta}$ đúng $\binom{2m}{m-j}$ lần. Vậy với $l \le m$, không gian $V_{2l}$ xuất hiện $\binom{2m}{m-l} - \binom{2m}{m-l-1} = \frac{2l+1}{m+l+1}\binom{2m}{m-l}$ lần. Chia cho $2l + 1$, rồi chia cho giá trị với $l = 0$, là giá trị ứng với $\int k = 1$. Vậy
$$ \lambda_{2l} = \frac{m!\,(m + 1)!}{(m - l)!\,(m + l + 1)!} \quad (l \le m) , \qquad \lambda_{2l} = 0 \quad (l > m) . $$ {#eq:pewe-lambda}
Với $m = 4$, các trị riêng là $1$, $\frac23$, $\frac27$, $\frac1{14}$ và $\frac1{126}$, với các bội $1$, $9$, $25$, $49$ và $81$ (@fig:pewe-eigen). Ảnh của $T_k$ có số chiều $165$. Với $m$ lớn hơn, hàm $k$ hẹp hơn, và $\lambda_{2l} \to 1$ khi $m \to \infty$ với $l$ cố định.
:::

::: figure fig:pewe-eigen {fig=g12-pewe-eigen width=0.95}
Các trị riêng $\lambda_{2l}$ của toán tử $T_k$ trên $L^2(SO(3))$ với $k = c\cos^{2m}\frac\theta2$, với $m = 4$ (chấm đặc) và $m = 20$ (vòng tròn rỗng). Các số là các số chiều $(2l + 1)^2$ của các không gian $\mathcal{M}(V_{2l})$.
:::

::: check chk:pewe-convolution
1. Cho $1$ là hàm hằng. $1 * h$ là gì?
2. Cho $G$ hữu hạn với $N$ phần tử, và $k = N$ tại $e$ và $0$ tại mọi điểm khác. $T_k$ là gì? Vì sao điều này không mâu thuẫn với tính compact?
3. Chứng minh rằng $\chi_V * h = h * \chi_V$ với mọi $h \in L^2(G)$.
:::

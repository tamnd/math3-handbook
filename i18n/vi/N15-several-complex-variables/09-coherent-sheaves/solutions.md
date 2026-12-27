---
title: "Lời giải"
source: content/N15-several-complex-variables/09-coherent-sheaves/solutions.md
source_hash: "513dbac1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ochr-opening
1. Hai quan hệ là $(w, -z, 0)$ và $(1, 1, -1)$. Cho $(a, b, e)$ là một quan hệ tại một điểm. Khi đó $(a, b, e) + e \cdot (1, 1, -1) = (a + e, b + e, 0)$ là một quan hệ, nên $(a + e, b + e)$ là một quan hệ của cặp $(z, w)$. Theo @eq:ochr-pair, nó là một bội của $(w, -z)$.
2. Ta được $\psi(x) = 0$ với $x \ne 0$, và $\psi(0) = 0$ do tính liên tục. Vậy chỉ có $\psi = 0$ là nghiệm. Hàm $x$ có một không điểm, nhưng hàm $\varphi$ của @ex:ochr-smooth bằng $0$ trên một nửa đường thẳng, và ở đó $\psi$ tùy ý.
:::

::: answer chk:ochr-coherent
1. Câu trả lời là “không”, vì $\mathcal{F}_x = \mathcal{O}_x \ne 0$ với $x \ne 0$. Bổ đề đúng cho các bó có kiểu hữu hạn, còn $\mathcal{F}$ không có kiểu hữu hạn.
2. Thớ tại $0$ là $\mathcal{O}_0/(z) \cong \mathbb{C}$. Tại $x \ne 0$, hàm $z$ là một phần tử khả nghịch, nên thớ bằng $0$. Lớp $s$ của $1$ là một phần tử sinh, và $\mathcal{R}(s) = z\mathcal{O}$.
:::

::: answer chk:ochr-oka
1. Hàm $W_2(1, w) = w^2 - w$ có một không điểm đơn tại $w = 0$. Vậy $W' = w$, $W'' = w - z$ và $k' = 1$. Với $a = B = (w, -z - w)$, ta có $a_1 = w = 1 \cdot W' + 0$, nên $q_1 = 1$ và $r_1 = 0$. Vì $T = (w - z)B$, ta được $b = B - \frac{1}{w - z} \, T = 0$. Quan hệ $W''b$ bằng $0$, và ở gần $c$, chỉ cần quan hệ tầm thường là đủ.
2. Trong cận cho bậc của $b_qW''$. Vế phải của @eq:ochr-last chứa các tích $r_iW_i$. Bậc của chúng nhiều nhất là $(k' - 1) + k$ chỉ khi mỗi $W_i$ có bậc nhiều nhất là $k$.
:::

::: answer chk:ochr-calculus
1. Với $N = 0$, đó là $(z^2w)$. Với $N \ge 1$, đó là $(z^2)$: một hàm $s$ với $w^Ns \in (z^2w)$ là một bội của $z^2$, và $w \cdot z^2 \in (z^2w)$. Ở gần $0$, ta có $N_0 = 1$. Ở gần $(0, 1)$, hàm $w$ là một phần tử khả nghịch, nên $\mathcal{F} = (z^2)$ và $N_0 = 0$.
2. Số $\dim \mathcal{F}(x)$ là số các tọa độ của $x$ bằng $0$. Số này là $0$ với $zw \ne 0$, là $1$ trên các trục trừ điểm $0$, và là $2$ tại $0$. Vậy giá là $\{zw = 0\}$. Ta có $\mathcal{F} = \mathcal{O}/(z) \oplus \mathcal{O}/(w)$, và linh hóa tử là $(z) \cap (w) = (zw)$.
:::

::: answer chk:ochr-cartan
1. Ở đây $d = 1$ và $n = 2$, nên chỉ có đa thức $W_2 = w^2 - z^3$. Tổng cho $N$ là tổng rỗng, nên $N = 0$. Khi đó @eq:ochr-colon nói rằng $\mathcal{I}_A = \mathcal{F} = (w^2 - z^3)$, như trong @thm:aset-hypersurface.
2. Theo @eq:ochr-curve-equations, $\delta z_3 - Q_3 = 4z_1^3(z_3 - z_1z_2)$. Vậy $z_3 - z_1z_2 = \dfrac{1}{4z_1^3} \, (\delta z_3 - Q_3)$ tại những nơi mà $z_1 \ne 0$.
:::

::: answer chk:ochr-spaces
1. Iđêan được sinh bởi $g = zw$, và $n - d = 1$. Các đạo hàm $(w, z)$ có hạng 1 tại mỗi điểm trừ $0$. Vậy $0$ là điểm kỳ dị duy nhất. Theo @eq:ochr-singular-union: hai đường thẳng $z = 0$ và $w = 0$ không có điểm kỳ dị nào, và chúng cắt nhau tại $0$.
2. Cả ba tập không điểm đều là đường thẳng $z = 0$. Tại $(0, w)$ với $w \ne 0$, iđêan $(z^2, zw)$ là $(z)$, nên mô hình thứ nhất và mô hình thứ ba trùng nhau ở đó. Chúng khác nhau tại $0$. Mô hình của $(z^2)$ khác cả hai mô hình kia tại mỗi điểm của đường thẳng, vì $z$ và $zw$ không phải là bội của $z^2$. Chỉ có $(z)$ cho một không gian rút gọn. Trong hai mô hình còn lại, lớp của $z$ khác $0$ tại gốc tọa độ, và bình phương của nó bằng $0$.
:::

::: answer chk:ochr-finite
1. Nghịch ảnh của đĩa đơn vị đóng là $\Delta$, và $\Delta$ không compact. Vậy phép nhúng không phải là ánh xạ riêng. Thớ $M$ tại $1$ gồm các hàm chỉnh hình trên các tập $V \cap \Delta$, trong đó $V$ là một lân cận của $1$. Hai hàm như vậy bằng nhau nếu chúng trùng nhau trên một tập nhỏ hơn cùng loại. Hàm $z - 1$ không có không điểm nào trong $\Delta$, nên $(z - 1)M = M$. Nếu $M$ hữu hạn sinh trên $\mathcal{O}_1$, thì $M = 0$ theo @thm:jrad-nakayama. Nhưng $1 \ne 0$ trong $M$.
2. Đối với đường cong có điểm lùi, @lem:ochr-projection với $W = w^2 - z^3$ cho một ảnh trực tiếp tự do với cơ sở $1, w$. Vậy $\nu = 2$ tại mọi điểm. Đối với không gian thứ hai, trước hết cho $y \ne 0$. Khi đó $z$ là một phần tử khả nghịch, nên $w = 0$ và $\nu(y) = 1$. Trên $y = 0$, vành là $\mathbb{C}\{w\}/(w^2)$, nên $\nu(0) = 2$.
:::

::: answer chk:ochr-syzygies
1. Phép nhân với $f$ là đơn ánh, nên $0 \to \mathcal{O}_n \xrightarrow{\,f\,} \mathcal{O}_n \to \mathcal{O}_n/(f) \to 0$ là một giải thức. Phần tử duy nhất $f$ của ma trận thuộc $\mathfrak{m}_n$. Vậy $p_0 = p_1 = 1$, và các $p_i$ khác bằng $0$.
2. Mỗi mầm $f \ne 0$ trong $\mathcal{O}_1$ là tích của $z^m$ với một phần tử khả nghịch. Vậy $\mathcal{O}_1$ là một miền iđêan chính, và trên vành như vậy, mỗi môđun con của một môđun tự do có hạng hữu hạn là tự do.
:::

::: answer chk:ochr-grauert
1. Cho $\mathcal{F}$ mạch lạc trên $X$. Bó này được cho bởi hữu hạn thớ $\mathcal{F}_x$, và chúng là các không gian vectơ có số chiều hữu hạn. Không gian $H^0(X, \mathcal{F})$ là tổng trực tiếp của chúng, và $H^q(X, \mathcal{F}) = 0$ với $q \ge 1$. Vậy định lý thứ hai nói rằng một tổng hữu hạn các không gian có số chiều hữu hạn thì có số chiều hữu hạn. Định lý thứ nhất nói rằng với $F : X \to Y$, bó có thớ $\bigoplus_{F(x) = y} \mathcal{F}_x$ tại $y$ mạch lạc trên $Y$.
2. Ánh xạ $f \mapsto f(0, x)$ biến thớ $(F_\ast\mathcal{O})_0$ thành toàn bộ $\mathcal{O}(\mathbb{C})$, vì mỗi hàm của $x$ cũng là một hàm của $(y, x)$. Nó biến $\mathfrak{m}_0(F_\ast\mathcal{O})_0$ thành $0$. Vậy thớ $(F_\ast\mathcal{O})(0)$ có số chiều vô hạn. Đối với một bó có kiểu hữu hạn, mỗi thớ như vậy có số chiều hữu hạn.
:::

## Bài tập

::: solution exr:ochr-powers-of-z
Cho $(a, b)$ là một quan hệ của $z$ và $z^2$ tại một điểm. Khi đó $z(a + bz) = 0$. Các vành $\mathcal{O}_x$ không có ước của không, nên $a = -bz$ và $(a, b) = b \cdot (-z, 1)$. Quan hệ $(-z, 1)$ sinh ra $\mathcal{R}(z, z^2)$.

Cặp thứ hai là $(z - 1)z$ và $(z - 1)(z + 1)$. Vậy $(a, b)$ là một quan hệ khi và chỉ khi $az + b(z + 1) = 0$. Khi đó $b(z + 1) = -az$ và $az = -b(z + 1)$. Với $h = a + b$, ta được
$$ h(z + 1) = az + a + b(z + 1) = a , \qquad -hz = -az - bz = b(z + 1) - bz = b . $$
Vậy $(a, b) = h \cdot (z + 1, -z)$, và $(z + 1, -z)$ sinh ra bó các quan hệ.
:::

::: solution exr:ochr-four-sheaves
1. Câu trả lời là “có”. Lát cắt $1$ sinh ra bó này ở gần $0$, và ở gần các điểm khác, danh sách rỗng sinh ra nó.
2. Câu trả lời là “có”. Lát cắt $z^{-2}$ sinh ra bó này trên $\mathbb{C}$: nếu $f$ có tại $0$ một cực điểm với cấp nhiều nhất là 2, thì $z^2f$ chỉnh hình.
3. Câu trả lời là “không”. Hữu hạn lát cắt ở gần $0$ có tại $0$ các cực điểm với cấp nhiều nhất là $m$, với một $m$ nào đó. Các tổ hợp của chúng cũng có các cực điểm với cấp nhiều nhất là $m$. Vậy chúng không sinh ra $z^{-m - 1}$.
4. Câu trả lời là “không”. Một hàm ở gần $0$ có các không điểm $\frac1m$ thì bằng $0$ ở gần $0$, nên thớ tại $0$ bằng $0$. Tại một điểm $x \ne 0$, thớ khác $0$: nó là $\mathcal{O}_x$, hoặc là iđêan $(z - \frac1m)$ với $x = \frac1m$. Theo phần 2 của @lem:ochr-near, bó này không có kiểu hữu hạn.
:::

::: solution exr:ochr-line-and-point
Bó này là đối hạt nhân của hàng $M = (z^2, zw)$. Hạng của hàng này là $0$ với $z = 0$ và là $1$ với $z \ne 0$. Theo @prop:ochr-support, $\dim \mathcal{F}(x)$ là $1$ trên đường thẳng $z = 0$ và là $0$ ở ngoài đường thẳng đó, và giá là đường thẳng này. Một hàm linh hóa $\mathcal{O}/\mathcal{I}$ khi và chỉ khi nó linh hóa lớp của $1$, nên linh hóa tử là $(z^2, zw)$.

Giá trị nhỏ nhất của $\dim \mathcal{F}(x)$ là $r = 0$. Theo @prop:ochr-free, bó này tự do địa phương đúng tại các điểm với $z \ne 0$, và ở đó nó bằng $0$. Các số này không cho thấy rằng gốc tọa độ là đặc biệt. Các thớ thì cho thấy điều đó: với $w \ne 0$, thớ tại $(0, w)$ là $\mathcal{O}_x/(z)$, còn tại gốc tọa độ, thớ là $\mathcal{O}_x/(z^2, zw)$.
:::

::: solution exr:ochr-row
*Hàng.* Ở đây $p = 1$, và hạng là $1$ ở ngoài gốc tọa độ và là $0$ tại gốc tọa độ. Vậy $\dim \mathcal{F}(x)$ là $0$ với $x \ne 0$ và là $1$ với $x = 0$.

*Cột.* Ở đây $p = 2$, và các hạng vẫn như vậy. Do đó $\dim \mathcal{F}(x)$ là $1$ với $x \ne 0$ và là $2$ với $x = 0$.

*Iđêan.* Cho $\mathcal{I} = (z, w)$ là bó iđêan của gốc tọa độ. Đồng cấu $\mathcal{O}^2 \to \mathcal{I}$ với $e_1 \mapsto w$ và $e_2 \mapsto -z$ là toàn ánh. Hạt nhân của nó gồm các cặp $(a, b)$ với $aw - bz = 0$. Áp dụng @eq:ochr-pair cho quan hệ $(-b, a)$ của $z$ và $w$, ta có $(-b, a) = h \cdot (w, -z)$, nên $(a, b) = -h \cdot (z, w)$. Vậy hạt nhân là ảnh của cột, và đối hạt nhân của cột đẳng cấu với $\mathcal{I}$.
:::

::: solution exr:ochr-one-variable
Ở gần $a$, bó $\mathcal{F}$ là đối hạt nhân của một ma trận $M$ cỡ $p \times q$ theo @eq:ochr-presentation. Mỗi mầm $f \ne 0$ tại $a$ là tích của $(z - a)^m$ với một phần tử khả nghịch. Vậy vành $\mathcal{O}_a$ các mầm tại $a$ là một miền iđêan chính. Theo @thm:snf-smith, có các ma trận khả nghịch $P$ và $Q$ trên $\mathcal{O}_a$ sao cho $PMQ = D$ bằng $0$ ở ngoài đường chéo.

Các phần tử của $P$, $Q$, $P^{-1}$, $Q^{-1}$ và $D$ chỉnh hình ở gần $a$, và phương trình $PMQ = D$ đúng ở gần $a$. Vậy ở gần $a$, đối hạt nhân của $M$ đẳng cấu với đối hạt nhân của $D$. Đối hạt nhân này là một tổng của $p$ bó, mỗi hàng của $D$ ứng với một bó. Với một hàng chỉ gồm các số không, bó đó là $\mathcal{O}$. Với một hàng có phần tử $u(z - a)^m$, trong đó $u$ khả nghịch, bó đó là $\mathcal{O}/((z - a)^m)$. Với $m = 0$, bó này bằng $0$, và ta bỏ nó đi.
:::

::: solution exr:ochr-agree
Theo phần 3 của @cor:ochr-calculus, $\mathcal{F} + \mathcal{G}$ và $\mathcal{F} \cap \mathcal{G}$ mạch lạc. Theo phần 2, thương $\mathcal{Q} = (\mathcal{F} + \mathcal{G})/(\mathcal{F} \cap \mathcal{G})$ mạch lạc. Ta có $\mathcal{Q}_x = 0$ khi và chỉ khi $\mathcal{F}_x + \mathcal{G}_x = \mathcal{F}_x \cap \mathcal{G}_x$, tức là khi và chỉ khi $\mathcal{F}_x = \mathcal{G}_x$. Vậy tập đã cho là giá của $\mathcal{Q}$, và nó là một tập giải tích theo @prop:ochr-support. Một tập giải tích là tập đóng. Vậy nếu $a$ không thuộc tập này, thì có một lân cận của $a$ không giao với nó.
:::

::: solution exr:ochr-real-line
Cho $x$ là một điểm thực. Một hàm ở gần $x$ bằng $0$ tại các điểm thực gần $x$ thì bằng $0$ ở gần $x$, vì các không điểm của nó không cô lập. Vậy thớ tại $x$ bằng $0$. Nếu $x$ không phải là điểm thực, thì không có điều kiện nào ở gần $x$, và thớ là $\mathcal{O}_x$.

Theo phần 2 của @lem:ochr-near, bó này không có kiểu hữu hạn: thớ của nó tại $0$ bằng $0$, nhưng ở gần $0$, bó này khác $0$. Vậy nó không mạch lạc. Điều này không mâu thuẫn với định lý, vì đường thẳng thực không phải là một tập giải tích trong $\mathbb{C}$. Ở gần $0$, chỉ có hàm $0$ bằng $0$ trên đường thẳng này, và tập không điểm của hàm $0$ lớn hơn đường thẳng này.
:::

::: solution exr:ochr-dual
Cho $\varphi : \mathcal{I}|_U \to \mathcal{O}|_U$ là một đồng cấu, và đặt $g_1 = \varphi(z)$ và $g_2 = \varphi(w)$. Khi đó $wg_1 = \varphi(zw) = zg_2$. Vậy $(-g_2, g_1)$ là một quan hệ của $z$ và $w$. Theo @eq:ochr-pair, ở gần mỗi điểm có một hàm $h$ với $(-g_2, g_1) = -h \cdot (w, -z)$, tức là $g_1 = hz$ và $g_2 = hw$. Ở ngoài gốc tọa độ, hàm $h$ là $g_1/z$ hoặc $g_2/w$, nên $h$ là duy nhất. Các hàm địa phương $h$ trùng nhau trên các phần chung và cho một hàm $h \in \mathcal{O}(U)$. Vì $z$ và $w$ sinh ra $\mathcal{I}$, ta có $\varphi(f) = hf$ với mọi $f$. Ngược lại, mỗi $h \in \mathcal{O}(U)$ cho một đồng cấu.

*Gốc tọa độ trong $\mathbb{C}$.* Ở đây $\mathcal{I} = (z)$ tự do với phần tử sinh $z$. Vậy $\varphi(z) = g$ có thể là một hàm chỉnh hình bất kỳ, và $\varphi$ là phép nhân với $g/z$. Hàm này có thể có một cực điểm đơn tại $0$. Với $g = 1$, đồng cấu này không phải là phép nhân với một hàm chỉnh hình. Bó $\mathcal{H}om(\mathcal{I}, \mathcal{O})$ vẫn đẳng cấu với $\mathcal{O}$, nhưng qua $\varphi \mapsto \varphi(z)$.
:::

::: solution exr:ochr-closed-bidisc
*Phần 1.* Một phần tử $f \ne 0$ của $\mathcal{O}(\bar D)$ chỉ có hữu hạn không điểm trong $\bar D$. Vậy $f = pu$, trong đó $p$ là một đa thức monic có tất cả các không điểm thuộc $\bar D$, và $u$ không có không điểm nào trong $\bar D$. Khi đó $u$ là một phần tử khả nghịch của $\mathcal{O}(\bar D)$. Tích của hai phần tử như vậy khác $0$, nên vành này là một miền nguyên.

Cho $I \ne 0$ là một iđêan. Theo cách phân tích trên, $I$ chứa các đa thức monic có tất cả các không điểm thuộc $\bar D$. Cho $p$ là một đa thức như vậy có bậc nhỏ nhất. Cho $g = p_1u_1$ là một phần tử khác $0$ bất kỳ của $I$. Ước chung lớn nhất monic $p_2$ của $p$ và $p_1$ là một tổ hợp của $p$ và $p_1$ với các hệ số là các đa thức. Vậy $p_2 \in I$. Nó là ước của $p$, nên các không điểm của nó thuộc $\bar D$. Theo cách chọn $p$, ta có $p_2 = p$. Vậy $p$ là ước của $p_1$ và của $g$, và $I = (p)$.

*Phần 2.* Nếu $f_i = 0$ ở gần $0$, thì $e_i$ là một quan hệ, và các thành phần còn lại tạo thành một quan hệ của các hàm còn lại. Vậy ta có thể giả sử rằng không hàm $f_i$ nào bằng $0$ ở gần $0$.

*Dạng của các hàm.* Ta tách ra lũy thừa lớn nhất của $z$ và được $f_i = z^{m_i}g_i$ với $g_i(0, w) \not\equiv 0$. Ta có thể chia mọi $f_i$ cho cùng một lũy thừa của $z$ mà không làm thay đổi các quan hệ. Vậy ta có thể giả sử $m_q = 0$, trong đó $q$ là chỉ số cuối cùng. Các $g_i$ chính quy theo $w$. Theo @thm:wprp-preparation, $g_i = u_iW_i$ ở gần $0$, trong đó $u_i$ không có không điểm nào và $W_i$ là một đa thức Weierstrass theo $w$ có bậc $k_i$. Ánh xạ $(a_i) \mapsto (u_ia_i)$ là một đẳng cấu giữa các môđun các quan hệ, nên ta có thể giả sử $f_i = z^{m_i}W_i$ và $f_q = W_q$. Gọi $k$ là số lớn nhất trong các $k_i$.

*Song đĩa.* Theo @lem:wprp-good, có một $\rho_0$ sao cho với mỗi $\rho \le \rho_0$ có một $\delta > 0$ có tính chất sau. Với $|z| \le \delta$, tất cả $k_i$ không điểm của $W_i(z, \cdot)$ đều thuộc $D = \{|w| < \rho\}$. Ta lấy $\rho < \rho_0$ nhỏ tùy ý, và $K = K' \times \bar D$, trong đó $K'$ là một đĩa đóng có tâm $0$ và bán kính nhỏ hơn $\delta$.

*Phép chia.* Cho $a \in \mathcal{O}(K)^q$ là một quan hệ. Các thành phần của nó chỉnh hình trên $U' \times D_1$, trong đó $U'$ là một đĩa lớn hơn $K'$ một chút, và $D_1$ là một đĩa lớn hơn $\bar D$ một chút. Tất cả các không điểm của $W_q(z, \cdot)$ với $z \in U'$ đều thuộc $D$, nên $U' \times D_1$ tốt đối với $W_q$. Theo @thm:wprp-division với $W_q$, ta được $a_i = q_iW_q + r_i$ trên $U' \times D_1$ với $i < q$. Ở đây $r_i$ là một đa thức theo $w$ có bậc nhỏ hơn $k_q$ với các hệ số thuộc $\mathcal{O}(U')$. Các vectơ
$$ T_i = W_qe_i - z^{m_i}W_ie_q \qquad (i < q) $$
là các quan hệ. Vậy $b = a - \sum_{i < q} q_iT_i$ cũng là một quan hệ, và $b_i = r_i$ với mọi $i < q$. Đối với thành phần cuối cùng, ta có
$$ b_qW_q = -\sum_{i < q} r_iz^{m_i}W_i . $$
Vế phải là một đa thức theo $w$ có bậc nhiều nhất là $k_q - 1 + k$. Theo @cor:wprp-polynomial-quotient, hoặc theo phép chia đa thức, $b_q$ là một đa thức theo $w$ có bậc nhiều nhất là $k - 1$ trên $\mathcal{O}(U')$.

*Các phần dư.* Các quan hệ thuộc $\mathcal{O}(K)^q$ có các thành phần là các đa thức theo $w$ có bậc nhỏ hơn $k$ trên $\mathcal{O}(K')$ tạo thành một $\mathcal{O}(K')$-môđun $N$. Đây là một môđun con của một môđun tự do có hạng $kq$ trên $\mathcal{O}(K')$. Theo phần 1 và @prop:noeth-pid, vành $\mathcal{O}(K')$ là vành Noether. Theo @prop:noeth-fg-module, $N$ có hữu hạn phần tử sinh $B_1, \dots, B_t$. Ta đã chỉ ra rằng $a$ là một tổ hợp của $T_1, \dots, T_{q - 1}, B_1, \dots, B_t$ với các hệ số thuộc $\mathcal{O}(K)$. Các quan hệ này không phụ thuộc vào $a$, nên môđun gồm mọi quan hệ là hữu hạn sinh.
:::

::: solution exr:ochr-torsion
Cho $x \in X$ và đặt $M = \mathcal{F}_x$. Áp dụng hai lần phần 5 của @cor:ochr-calculus, ta thấy thớ tại $x$ của bó $\mathcal{H}om$ lấy hai lần là môđun $\operatorname{Hom}(\operatorname{Hom}(M, \mathcal{O}_x), \mathcal{O}_x)$. Vậy với $s \in M$, ta phải chỉ ra rằng $hs = 0$ với một $h \ne 0$ nào đó khi và chỉ khi $\varphi(s) = 0$ với mọi $\varphi \in \operatorname{Hom}(M, \mathcal{O}_x)$.

*Từ trái sang phải.* Từ $hs = 0$, ta được $h\varphi(s) = 0$. Vì $\mathcal{O}_x$ không có ước của không, $\varphi(s) = 0$.

*Từ phải sang trái.* Giả sử $hs \ne 0$ với mọi $h \ne 0$. Gọi $Q$ là trường các thương của $\mathcal{O}_x$. Hạt nhân của $M \to M \otimes Q$ gồm các phần tử bị linh hóa bởi một $h \ne 0$ nào đó. Vậy ảnh của $s$ trong không gian vectơ $M \otimes Q$ khác $0$, và có một dạng tuyến tính $\lambda : M \otimes Q \to Q$ với $\lambda(s) \ne 0$. Cho $s_1, \dots, s_p$ sinh ra $M$, và cho $h \ne 0$ là một mẫu số chung của các $\lambda(s_i)$. Khi đó $\varphi = h\lambda$ biến $M$ vào $\mathcal{O}_x$, và $\varphi(s) = h\lambda(s) \ne 0$.

Một lát cắt thuộc hạt nhân khi và chỉ khi mọi mầm của nó thuộc các hạt nhân của các ánh xạ trên các thớ. Vậy hạt nhân là $\mathcal{T}(\mathcal{F})$. Bó $\mathcal{H}om$ lấy hai lần mạch lạc theo phần 5 của @cor:ochr-calculus, và hạt nhân mạch lạc theo phần 2.
:::

::: solution exr:ochr-no-zeros
*Phần 1.* Cho $x \in X$. Có một $f_i$ với $f_i(x) \ne 0$. Vậy $f_i$ là một phần tử khả nghịch trong $\mathcal{O}_x$ và sinh ra thớ này.

*Phần 2.* Câu trả lời là “không”. Trên $\mathbb{C}^2 \setminus \{0\}$, các hàm $z$ và $w$ không có không điểm chung. Giả sử $g_1z + g_2w = 1$ với $g_1, g_2 \in \mathcal{O}(\mathbb{C}^2 \setminus \{0\})$. Theo phần 2 của @thm:aset-riemann, $g_1$ và $g_2$ thác triển được lên $\mathbb{C}^2$. Do tính liên tục, phương trình này cũng đúng tại $0$. Nhưng ở đó nó nói rằng $0 = 1$.

Vậy đồng cấu $\mathcal{O}^2 \to \mathcal{O}$ có các phần tử $z$ và $w$ là một cấu xạ bó toàn ánh trên $\mathbb{C}^2 \setminus \{0\}$, nhưng không toàn ánh trên các lát cắt toàn cục.
:::

::: solution exr:ochr-double-line
*Phần 1.* Ta sắp xếp chuỗi lũy thừa của một mầm trong $\mathcal{O}_2$ theo các lũy thừa của $z$. Nó là $g(w) + z \, h(w) + z^2k(z, w)$, trong đó $g$, $h$ và $k$ được xác định duy nhất. Một bội của $z^2$ có $g = h = 0$. Vậy các lớp modulo $(z^2)$ được cho bởi các cặp $(g, h)$. Tích là
$$ (g_1 + zh_1)(g_2 + zh_2) = g_1g_2 + z \, (g_1h_2 + g_2h_1) . $$

*Phần 2.* Ánh xạ $F$ là một phép đồng phôi từ đường thẳng $z = 0$ lên $\mathbb{C}$, nên nó hữu hạn. Theo phần 1, áp dụng tại mỗi điểm của đường thẳng, $F_\ast\mathcal{O}_L = \mathcal{O} \oplus z\mathcal{O}$. Bó này tự do với hạng 2, nên $\nu = 2$ tại mọi điểm. Thớ trên mỗi điểm là một điểm kép như trong @ex:ochr-double-point.

*Phần 3.* Giá trị tại điểm $(0, w)$ là $g(w)$. Vậy mọi giá trị bằng $0$ khi và chỉ khi $g = 0$, còn $h$ tùy ý. Hàm $z$ trên $L$ có giá trị $0$ tại mỗi điểm, nhưng nó không phải là hàm $0$.
:::

::: solution exr:ochr-fiber-program
*Phần 1.* Ta viết $\mathfrak{m} = \mathfrak{m}_n$. Các iđêan $I + \mathfrak{m}^{N + 1} \subseteq I + \mathfrak{m}^N$ có các đối chiều hữu hạn $c_{N + 1}$ và $c_N$. Nếu hai số này bằng nhau, thì hai iđêan bằng nhau, nên $\mathfrak{m}^N \subseteq I + \mathfrak{m} \cdot \mathfrak{m}^N$. Đối với môđun hữu hạn sinh $E = (I + \mathfrak{m}^N)/I$, điều này nói rằng $E = \mathfrak{m}E$. Theo @thm:jrad-nakayama, $E = 0$, tức là $\mathfrak{m}^N \subseteq I$. Vậy $\mathcal{O}_n/I = \mathcal{O}_n/(I + \mathfrak{m}^N)$ có số chiều $c_N$.

*Phần 2.* Cho $g_1, \dots, g_m$ là các đa thức sinh ra $I$. Không gian $\mathcal{O}_n/\mathfrak{m}^N$ có một cơ sở gồm các đơn thức có bậc nhỏ hơn $N$. Trong không gian này, ảnh của $I$ được sinh bởi các tích $z^\alpha g_j$ với $|\alpha| < N$, trong đó mọi số hạng có bậc ít nhất $N$ bị bỏ đi. Vậy $c_N$ là số các đơn thức trừ đi hạng của các vectơ này. Hạng trên $\mathbb{Q}$ cũng là hạng trên $\mathbb{C}$. Chương trình dùng kiểu `Space` để tính hạng:

```go file=examples/N15/syzygies/syzygies.go region=quotient
// Quotient is the dimension c_N of the germs in n variables modulo the ideal
// of the polynomials g and modulo all monomials of degree N.
func Quotient(n int, g []Vec, N int) int {
    s, count := &Space{}, 0
    for d := 0; d < N; d++ {
        for _, m := range Monomials(n, d) {
            count++
            for _, f := range g {
                v := f.Times(m)
                for k := range v {
                    if k.Degree() >= N {
                        delete(v, k)
                    }
                }
                s.Add(v, Vec{})
            }
        }
    }
    return count - len(s.pivot)
}
```

Hàm `Dimension` trong cùng tệp gọi hàm này với $N = 1, 2, \dots$ cho đến khi $c_N = c_{N + 1}$.

*Phần 3.* Số $\nu(y)$ là một tổng theo tất cả các điểm của thớ. Chương trình xét mỗi lần một điểm, và trước đó phải chuyển điểm này về $0$.

- Ánh xạ $(z^2, w^2)$: thớ trên $0$ là điểm $0$. Chương trình cho $c_N = 1, 3, 4, 4$ với $N = 1, 2, 3, 4$, nên $\nu(0) = 4$.
- Ánh xạ $(z^2 - w, w^2 - z)$ trên $0$: tại điểm $0$, chương trình cho số chiều $1$. Nhưng thớ có bốn điểm, là các nghiệm của $z^4 = z$ với $w = z^2$. Định thức $4zw - 1$ của đạo hàm là $4z^3 - 1$, nên nó bằng $-1$ hoặc $3$. Theo @thm:hsev-inverse, cả bốn điểm đều là điểm đơn, và $\nu(0) = 4$.
- Ánh xạ $(z^2 - w^3, zw)$: từ $zw = 0$ và $z^2 = w^3$, ta được $z = w = 0$, nên thớ trên $0$ là một điểm. Chương trình cho $\nu(0) = 5$. Một cơ sở của vành là $1, z, w, w^2, w^3$, vì $z^2 = w^3$, $zw = 0$ và $w^4 = wz^2 = 0$.
- Ánh xạ $(z^2 - w, w^2 - z)$ trên $(-\frac14, -\frac14)$: theo @ex:ochr-fibers, thớ có các điểm với $z = \frac12$ và $z = -\frac12 \pm i$. Tại $(\frac12, \frac12)$, ta thay $z, w$ bằng $z + \frac12, w + \frac12$ và được $z^2 + z - w$ và $w^2 + w - z$. Chương trình cho $2$. Tại hai điểm còn lại, $w = z^2 + \frac14 = -\frac12 \mp i$, nên $zw = \frac54$ và $4zw - 1 = 4 \ne 0$. Chúng là các điểm đơn. Vậy $\nu(-\frac14, -\frac14) = 2 + 1 + 1 = 4$.

Đối với ánh xạ thứ hai, cả hai tổng đều là $4$, đúng như phải có, vì ảnh trực tiếp của nó tự do với hạng 4.
:::

::: solution exr:ochr-maximal-powers
Đặt $g_i = z^{m - i}w^i$ với $i = 0, \dots, m$. Ta có $m$ quan hệ
$$ r_i = w \, e_{i - 1} - z \, e_i \qquad (i = 1, \dots, m) $$
vì $wz^{m - i + 1}w^{i - 1} = z \cdot z^{m - i}w^i$.

*Chúng sinh ra mọi quan hệ.* Ta quy nạp theo $m$. Với $m = 0$, có một phần tử sinh $1$ và chỉ có quan hệ $0$. Cho $m \ge 1$ và $\sum_i a_ig_i = 0$. Mọi $g_i$ với $i < m$ đều là bội của $z$, nên $z$ là ước của $a_mw^m$, và $a_m = -hz$ với một mầm $h$. Quan hệ $a - hr_m$ có thành phần cuối cùng bằng $0$. Ta chia đẳng thức của quan hệ này cho $z$ và được một quan hệ của các phần tử sinh ứng với $m - 1$. Theo giả thiết quy nạp, nó là một tổ hợp của $r_1, \dots, r_{m - 1}$.

*Giữa chúng không có quan hệ nào.* Cho $\sum_i h_ir_i = 0$. Thành phần thứ $0$ là $h_1w = 0$, nên $h_1 = 0$. Khi đó thành phần thứ $1$ là $h_2w = 0$, và cứ như vậy. Vậy mọi $h_i$ bằng $0$. Giải thức là
$$ 0 \longrightarrow \mathcal{O}_2^m \longrightarrow \mathcal{O}_2^{m + 1} \longrightarrow \mathcal{O}_2 \longrightarrow \mathcal{O}_2/I \longrightarrow 0 . $$
Mọi phần tử của các ma trận của giải thức này thuộc $\mathfrak{m}_2$. Vậy sau khi lấy $\otimes \, \mathbb{C}$, mọi vi phân đều bằng $0$, và $p_0 = 1$, $p_1 = m + 1$, $p_2 = m$. Với $m = 1$, đó là @eq:ochr-koszul-two.
:::

::: solution exr:ochr-real-umbrella
*Phần 1.* Cho $g \in \mathcal{J}_0$. Chuỗi lũy thừa của $g$ tại $0$ cũng hội tụ với các số phức nhỏ $x, y, z$. Gọi $G$ là hàm chỉnh hình này ở gần $0 \in \mathbb{C}^3$. Các điểm $(sy, y, s^2)$ với $s$ và $y$ thực thuộc $A$, nên $G(sy, y, s^2) = 0$ với $s$ và $y$ thực và nhỏ. Khi đó mọi hệ số của chuỗi lũy thừa của hàm này theo $(s, y)$ bằng $0$, và phương trình đúng với mọi số phức nhỏ $s$ và $y$.

Cho $(x, y, z)$ là một điểm phức gần $0$ với $x^2 = y^2z$. Với $y \ne 0$, đặt $s = x/y$. Khi đó $s^2 = z$, nên $s$ nhỏ, và điểm này là $(sy, y, s^2)$. Với $y = 0$, ta có $x = 0$, và điểm này là $(sy, y, s^2)$ với một căn $s$ của $z$. Vậy $G = 0$ trên cái ô phức ở gần $0$. Vì $f$ bất khả quy tại $0$ (@ex:aset-umbrella), @thm:aset-hypersurface cho $G = Hf$ với một hàm chỉnh hình $H$.

Ta thay mọi hệ số của $H$ bằng các số phức liên hợp, và gọi kết quả là $H^\ast$. Khi đó $G = H^\ast f$, vì $G$ và $f$ có các hệ số thực. Vậy $H^\ast = H$, và $H$ có các hệ số thực. Do đó $g \in (f)$. Bao hàm ngược lại đúng vì $f = 0$ trên $A$.

*Phần 2.* Ở gần $a$, ta có $z < 0$. Vậy $x^2 = y^2z$ chỉ đúng với $x = y = 0$, và ở gần $a$, $A$ là trục $z$. Một chuỗi lũy thừa theo $x$, $y$ và $z - c$ bằng $0$ với $x = y = 0$ thì có một nhân tử $x$ hoặc $y$ trong mỗi số hạng. Vậy $\mathcal{J}_a = (x, y)$.

*Phần 3.* Giả sử $\mathcal{J}$ có kiểu hữu hạn. Theo phần 1 của @lem:ochr-near, đúng cho mỗi bó vành, $f$ sinh ra $\mathcal{J}$ ở gần $0$. Vậy nó sinh ra $\mathcal{J}_a$ với $a = (0, 0, c)$ và một số $c < 0$ gần $0$. Nhưng $x \in \mathcal{J}_a$, và mọi bội của $f$ thuộc $(x, y)^2$. Đây là một mâu thuẫn.

Đối với các điểm phức, không có điểm $a$ nào như vậy: ở gần $(0, 0, c)$, cái ô phức gồm hai mặt.
:::

::: solution exr:ochr-normalization
*Phần 1.* Mỗi điểm của $A$ có đúng một nghịch ảnh: đó là $0$ đối với gốc tọa độ và $w/z$ đối với các điểm khác. Nếu $K \subseteq A$ compact, thì $t^2$ bị chặn trên $F^{-1}(K)$, nên tập đóng này compact. Do đó $F$ hữu hạn, kể cả khi xem $F$ là ánh xạ vào $\mathbb{C}^2$. Theo @eq:ochr-finite-stalk, thớ của $F_\ast\mathcal{O}_{\mathbb{C}}$ tại $F(t_0)$ là $\mathcal{O}_{\mathbb{C}, t_0}$, và ở ngoài $A$ thớ bằng $0$.

Cho $\theta : \mathcal{O}^2 \to F_\ast\mathcal{O}_{\mathbb{C}}$ là đồng cấu với $\theta(e_1) = 1$ và $\theta(e_2) = -t$, tức là
$$ \theta(a, b) = a(t^2, t^3) - t \, b(t^2, t^3) . $$
Trong @ex:ochr-support, ta đã thấy rằng các cột $(w, z)$ và $(z^2, w)$ của $M$ thuộc hạt nhân. Ta chỉ ra rằng tại mỗi điểm, $\theta$ là toàn ánh và các cột sinh ra hạt nhân của nó.

*Ở ngoài $A$.* Ở đó $\det M$ là một phần tử khả nghịch, nên các cột sinh ra $\mathcal{O}^2$, và ảnh trực tiếp bằng $0$.

*Tại $0$.* Một chuỗi lũy thừa theo $t$ là $g(t^2) + t \, h(t^2)$, nên $\theta$ là toàn ánh. Cho $\theta(a, b) = 0$. Các vectơ $(w^2 - z^3) \, e_i$ là các tổ hợp của các cột, vì $w^2 - z^3 = \det M$. Theo @thm:wprp-division, nhờ đó ta có thể trừ đi các tổ hợp của các cột và được $a = a_0(z) + a_1(z)w$ và $b = b_0(z) + b_1(z)w$. Khi đó
$$ a_0(t^2) + t^3a_1(t^2) - t \, b_0(t^2) - t^4b_1(t^2) = 0 . $$
Phần bậc chẵn cho $a_0(z) = z^2b_1(z)$, và phần bậc lẻ cho $b_0(z) = za_1(z)$. Vậy
$$ (a, b) = (a_1w + b_1z^2, \; a_1z + b_1w) = a_1 \cdot (w, z) + b_1 \cdot (z^2, w) . $$

*Tại $F(t_0)$ với $t_0 \ne 0$.* Ở đó $z$ là một phần tử khả nghịch. Theo cột thứ nhất, modulo các cột, $e_2$ là $-\frac{w}{z} \, e_1$. Khi đó cột thứ hai là $\bigl(z^2 - \frac{w^2}{z}\bigr)e_1$, tức là tích của một phần tử khả nghịch với $(w^2 - z^3) \, e_1$. Vậy đối hạt nhân của $M$ là $\mathcal{O}_x/(w^2 - z^3)$ với phần tử sinh $e_1$. Trên môđun này, $\theta$ là ánh xạ $g \mapsto g(t^2, t^3)$. Nó là đơn ánh, vì theo @thm:aset-hypersurface, một mầm bằng $0$ trên $A$ là một bội của $w^2 - z^3$. Nó là toàn ánh: ta có $t = w/z$ trên $A$, nên một mầm $k(t)$ tại $t_0$ là ảnh của $k(w/z)$.

*Phần 2.* Theo @thm:aset-hypersurface, $\mathcal{O}_A = \mathcal{O}/(w^2 - z^3)$. Tại các điểm $F(t_0)$ với $t_0 \ne 0$, ta đã thấy rằng $\mathcal{O}_A \to F_\ast\mathcal{O}_{\mathbb{C}}$ là toàn ánh. Tại $0$, ảnh chứa các lũy thừa $1$, $t^{2i}$ và $t^{2i + 3} = (t^2)^i \, t^3$, và mọi chuỗi theo các lũy thừa này. Đó là tất cả các chuỗi không có số hạng $t$. Vậy đối hạt nhân được sinh bởi lớp của $t$. Lớp này khác $0$, vì không chuỗi nào theo $t^2$ và $t^3$ chứa số hạng $t$. Thớ là $\mathbb{C}$, và $f$ tác động lên đó bằng phép nhân với $f(0)$.
:::

::: solution exr:ochr-noetherian
Hai phần tử của $R$ chỉnh hình trên một song đĩa mở chung chứa $K$. Vậy $R$ là một miền nguyên theo @thm:hsev-identity. Với $x \in K$ và một iđêan $I$ của $R$, gọi $I\mathcal{O}_x$ là iđêan của $\mathcal{O}_x$ sinh bởi các mầm của các phần tử của $I$.

*Phần 1.* Nếu $R$ không phải là vành Noether, thì có một dãy tăng các iđêan hữu hạn sinh $I_1 \subsetneq I_2 \subsetneq \cdots$. Vậy ta chỉ ra rằng mỗi dãy tăng $I_1 \subseteq I_2 \subseteq \dots$ các iđêan hữu hạn sinh đều dừng.

Cho $k_0$ như trong bài tập, và cho $s_1, \dots, s_m$ sinh ra $I_{k_0}$. Trên một lân cận của $K$, chúng sinh ra một bó iđêan $\mathcal{J}$, và bó này mạch lạc theo @cor:ochr-calculus. Cho $k \ge k_0$ và $g \in I_k$. Tại mỗi $x \in K$, ta có $g \in I_k\mathcal{O}_x = \mathcal{J}_x$. Vậy $g$ là một lát cắt của $\mathcal{J}$ ở gần mỗi điểm của $K$, do đó trên một lân cận của $K$. Theo kết quả mà ta được dùng, $g = \sum_i c_is_i$ với $c_i \in R$. Vậy $g \in I_{k_0}$, và $I_k = I_{k_0}$.

Nếu mọi $I_k$ bằng $0$, thì không có gì phải chứng minh. Trong trường hợp còn lại, ta bỏ các iđêan đầu tiên và giả sử $I_1 \ne 0$.

*Phần 2.* Cho $U$ là một song đĩa mở chứa $K$ mà trên đó $f$ chỉnh hình. Nếu $f$ không có không điểm nào trong $K$, thì $I_1\mathcal{O}_x = \mathcal{O}_x$ với mọi $x \in K$, và ta có thể lấy $k_0 = 1$. Trong trường hợp còn lại, $A = \{f = 0\}$ có số chiều 1 tại mỗi điểm của nó. Theo @thm:ochr-singular, $\operatorname{Sing} A$ là một tập giải tích trong $U$ có số chiều $0$. Theo phần 4 của @thm:aset-dimension với $r = 0$, các điểm của tập này cô lập. Nó đóng trong $U$, nên $E = K \cap \operatorname{Sing} A$ là một tập compact gồm các điểm cô lập, và nó hữu hạn.

*Đưa về một điểm.* Chỉ cần chỉ ra rằng mỗi điểm $p \in A \cap K$ có một lân cận $N_p$ sao cho $(A \cap K \cap N_p) \setminus E$ được chứa trong hợp của hữu hạn tập con liên thông của $(A \cap K) \setminus E$. Khi đó hữu hạn tập $N_p$ phủ tập compact $A \cap K$. Vậy $(A \cap K) \setminus E$ là hợp của hữu hạn tập liên thông, và nó chỉ có hữu hạn thành phần liên thông.

*Các nhánh.* Sau một phép đổi tọa độ tuyến tính, $f$ chính quy theo tọa độ thứ hai tại $p$. Vậy ở gần $p$, tập $A$ là hợp của các tập không điểm của hữu hạn đa thức Weierstrass bất khả quy. Theo @thm:wprp-puiseux, ở gần $p$, mỗi tập này là ảnh của một ánh xạ chỉnh hình $\gamma$ từ một đĩa $|t| < \varepsilon$ vào $U$, với $\gamma(0) = p$ và $\gamma(t) \ne p$ với $t \ne 0$. Với $\varepsilon$ nhỏ, ta có $\gamma(t) \notin E$ với $t \ne 0$. Chỉ cần chỉ ra rằng với $\varepsilon$ nhỏ, tập
$$ S = \{t : 0 < |t| < \varepsilon , \; \gamma(t) \in K\} $$
là hợp của hữu hạn tập liên thông. Các ảnh của chúng qua $\gamma$ là các tập con liên thông của $(A \cap K) \setminus E$. Chỉ còn lại điểm $p$, và một điểm là một tập liên thông.

*Các điều kiện.* Gọi $x_i(t)$ là tọa độ $z_i$ của $\gamma(t)$, với $i = 1, 2$. Ta có $|x_i(0)| \le r_i$. Nếu $|x_i(0)| < r_i$ hoặc nếu $x_i$ là hằng, thì $|x_i(t)| \le r_i$ với mọi $t$ nhỏ. Trong các trường hợp khác, $x_i(t) = x_i(0) \, e^{\varphi_i(t)}$ với một hàm chỉnh hình $\varphi_i$ khác hằng và có $\varphi_i(0) = 0$. Điều kiện là $\operatorname{Re} \varphi_i(t) \le 0$.

*Các cung.* Cho $\varphi = \varphi_i = ct^e + \cdots$ với $c \ne 0$ và $e \ge 1$. Trong tọa độ cực $t = \sigma e^{i\theta}$, ta có
$$ \operatorname{Re} \varphi(\sigma e^{i\theta}) = \sigma^e \, G(\sigma, \theta) , \qquad G(0, \theta) = \operatorname{Re}(ce^{ie\theta}) . $$
Ở đây $G(\sigma, \theta) = \frac{1}{2\sigma^e}\bigl(\varphi(\sigma e^{i\theta}) + \varphi^\ast(\sigma e^{-i\theta})\bigr)$, trong đó $\varphi^\ast$ có các hệ số liên hợp. Hàm này cũng chỉnh hình với các số phức $\sigma$ gần $0$ và các số phức $\theta$ gần đường thẳng thực. Trên một đường tròn, hàm $G(0, \cdot)$ có $2e$ không điểm, và đạo hàm của nó khác $0$ tại các điểm này.

Theo phần 2 của @thm:hsev-inverse, các không điểm của $G$ gần một không điểm $\theta_0$ như vậy là các điểm $(\sigma, \theta(\sigma))$ với một hàm chỉnh hình $\theta(\sigma)$. Với $\sigma$ thực, số $\theta(\sigma)$ là thực: số liên hợp cũng là một không điểm, và chỉ có một không điểm. Ở ngoài các lân cận của $2e$ không điểm, $|G(0, \cdot)|$ có một cận dưới dương trên đường tròn. Vậy với $\sigma$ nhỏ, không có không điểm nào khác. Do đó với $0 < \sigma < \varepsilon$, tập $\{\operatorname{Re} \varphi_i = 0\}$ gồm $2e$ cung $\theta = \theta(\sigma)$.

*Các hình quạt.* Ta gộp các cung ứng với $i = 1$ và $i = 2$. Hiệu của hai trong số các hàm $\theta(\sigma)$ chỉnh hình ở gần $\sigma = 0$, nên nếu $\varepsilon$ nhỏ, thì hiệu này bằng $0$ hoặc không có không điểm nào với $0 < \sigma < \varepsilon$. Vậy hai cung bằng nhau hoặc rời nhau. Các cung khác nhau có số lượng hữu hạn và chia tập $0 < |t| < \varepsilon$ thành hữu hạn hình quạt mở nằm giữa các cung kề nhau. Các hình quạt và các cung đều liên thông. Trên mỗi tập này, mỗi hàm $\operatorname{Re} \varphi_i$ đồng nhất bằng $0$, hoặc không có không điểm nào và do đó có một dấu cố định. Vậy mỗi hình quạt và mỗi cung là tập con của $S$ hoặc không giao với $S$. Nếu không có cung nào, thì toàn bộ tập $0 < |t| < \varepsilon$ là hình quạt duy nhất. Điều này chứng minh phần 2.

*Phần 3.* Cho $x \in (A \cap K) \setminus E$. Ở gần $x$, tập $A$ là một đa tạp con có số chiều 1. Vậy có các tọa độ $(t, s)$ ở gần $x$ với $x = (0, 0)$ và $A = \{t = 0\}$.

*Mầm của $f$.* Ta viết $f = t^Mu$, trong đó $t$ không phải là ước của $u$. Nếu $u(x) = 0$, thì $u$ có một nhân tử bất khả quy $p$. Nhân tử này chỉ bằng $0$ trên $A$, nên $t = 0$ trên $\{p = 0\}$, và theo @thm:aset-hypersurface, $p$ là ước của $t$. Vì $t$ là nguyên tố, $p$ là tích của $t$ với một phần tử khả nghịch, và $t$ là ước của $u$. Điều này sai. Vậy $u$ là một phần tử khả nghịch.

*Iđêan.* Gọi $m = m_k(x)$ là số lớn nhất sao cho $t^m$ là ước của mọi phần tử của $I_k\mathcal{O}_x$. Vì $f \in I_k$, ta có $m \le M$. Cho $I_k\mathcal{O}_x = t^m\mathfrak{a}$. Khi đó $\mathfrak{a}$ chứa $t^{M - m}$, và chứa một phần tử $h$ không chia hết cho $t$. Vậy $h(0, s) \ne 0$, và $h = s^ev + tb$ với một $e \ge 0$ và một phần tử khả nghịch $v$. Do đó $s^e \in \mathfrak{a} + (t)$, và $s^{e(M - m)} \in \mathfrak{a} + (t^{M - m}) = \mathfrak{a}$. Vậy $\mathfrak{a}$ chứa một lũy thừa của $t$ và một lũy thừa của $s$. Với $e = 0$ hoặc $M = m$, đó là $\mathcal{O}_x$, và trong các trường hợp khác, nó có đối chiều hữu hạn.

*Số này là hằng địa phương.* Cho $h_1, \dots, h_l$ sinh ra $I_k$. Ở gần $x$, ta có $h_i = t^mh'_i$, và có một $h'_j$ có mầm tại $x$ không chia hết cho $t$. Vậy $h'_j(0, s)$ không đồng nhất bằng $0$ ở gần $s = 0$. Theo định lý đồng nhất, mầm của nó tại $(0, s_0)$ khác $0$ với $s_0$ nhỏ. Vậy $m_k = m$ tại các điểm của $A$ gần $x$. Một hàm hằng địa phương là hằng trên mỗi thành phần liên thông.

*Phần 4.* Từ $I_k \subseteq I_{k + 1}$, ta được $m_{k + 1}(x) \le m_k(x)$. Theo phần 2 và phần 3, các hàm $m_k$ nhận giá trị trên hữu hạn thành phần, và chúng là hằng trên mỗi thành phần. Một dãy giảm các số nguyên $\ge 0$ thì từ một chỗ nào đó trở đi không đổi. Vậy có $k_1$ với $m_k = m_{k_1}$ trên $(A \cap K) \setminus E$ với mọi $k \ge k_1$.

*Các điểm xấu.* Cho $\mathcal{J}$ là bó iđêan mạch lạc mà các phần tử sinh của $I_{k_1}$ sinh ra trên một song đĩa mở $U_1$ với $K \subseteq U_1 \subseteq U$. Theo @prop:ochr-free, các điểm mà tại đó $\mathcal{J}$ không tự do địa phương tạo thành một tập giải tích $Z$ trong $U_1$. Ta có $Z \subseteq A$, vì $\mathcal{J} = \mathcal{O}$ ở ngoài $A$. Tại một điểm $x \in A \setminus \operatorname{Sing} A$, ta có $\mathcal{J}_x = t^m\mathfrak{a}$, và $\mathfrak{a}$ chứa các lũy thừa của $t$ và $s$. Vậy ở gần $x$ và ngoài $x$, các hàm thuộc $\mathfrak{a}$ sinh ra $\mathcal{O}$, và $\mathcal{J} = (t^m)$ tự do. Do đó các điểm của $Z \setminus \operatorname{Sing} A$ cô lập trong $Z$. Các điểm của $\operatorname{Sing} A$ cũng cô lập. Nếu $Z$ có số chiều $\ge 1$ tại một điểm nào đó, thì nó sẽ chứa một đa tạp con có số chiều $\ge 1$. Đa tạp con này có một điểm ở ngoài $\operatorname{Sing} A$ không cô lập trong $Z$. Vậy $Z$ có số chiều $0$, và $Z \cap K$ hữu hạn.

*Các điểm còn lại.* Cho $x \in (A \cap K) \setminus (E \cup Z)$. Khi đó $\mathcal{J}_x = t^m\mathfrak{a}$ tự do, nên $\mathfrak{a} = (b)$ với một $b$ nào đó. Phần tử $b$ này là ước của $t^{M - m}$ và của phần tử $h$ không chia hết cho $t$. Vậy $b$ là một phần tử khả nghịch, và $I_{k_1}\mathcal{O}_x = (t^m)$. Với $k \ge k_1$, ta được
$$ (t^m) = I_{k_1}\mathcal{O}_x \subseteq I_k\mathcal{O}_x \subseteq (t^{m_k(x)}) = (t^m) . $$
Vậy các iđêan $I_k\mathcal{O}_x$ bằng nhau với $k \ge k_1$. Với $x \in K \setminus A$, mọi $I_k\mathcal{O}_x$ là $\mathcal{O}_x$. Còn lại hữu hạn điểm của $E \cup (Z \cap K)$. Tại mỗi điểm này, dãy tăng $I_k\mathcal{O}_x$ dừng, vì $\mathcal{O}_x$ là vành Noether (@thm:wprp-noetherian). Vậy có $k_0 \ge k_1$ như trong phần 1, và $R$ là vành Noether.
:::

::: solution exr:ochr-lean
Cho $f : M \to N$ là một ánh xạ tuyến tính, và cho $M$ và $N$ mạch lạc.

*Hạt nhân hữu hạn sinh.* Lấy một ánh xạ tuyến tính toàn ánh $g$ từ $R^n$ lên $M$. Hạt nhân của $f \circ g$ hữu hạn sinh, vì $N$ mạch lạc. Ảnh của nó qua $g$ là $\ker f$: một phần tử của $\ker f$ là $g(a)$ với một $a$ nào đó, và $f(g(a)) = 0$.

*Các quan hệ.* Cho $h : R^n \to \ker f$ là một ánh xạ tuyến tính. Phép nhúng $\ker f \to M$ là đơn ánh. Vậy hạt nhân của $h$ cũng là hạt nhân của ánh xạ hợp $R^n \to M$, và hạt nhân này hữu hạn sinh, vì $M$ mạch lạc.

```lean
import Mathlib.RingTheory.Finiteness.Basic
import Mathlib.RingTheory.Finiteness.Cardinality
import Mathlib.LinearAlgebra.Pi

/-- A coherent module: finitely generated, with finitely generated relations. -/
def IsCoh (R M : Type*) [CommRing R] [AddCommGroup M] [Module R M] : Prop :=
  Module.Finite R M ∧ ∀ (n : ℕ) (f : (Fin n → R) →ₗ[R] M), (LinearMap.ker f).FG

theorem IsCoh.ker {R M N : Type*} [CommRing R] [AddCommGroup M] [AddCommGroup N]
    [Module R M] [Module R N] (hM : IsCoh R M) (hN : IsCoh R N) (f : M →ₗ[R] N) :
    IsCoh R (LinearMap.ker f) := by
  have := hM.1
  refine ⟨?_, fun n h => ?_⟩
  · -- the generators `g` of `M` and the relations of their images
    obtain ⟨n, g, hg⟩ := Module.Finite.exists_fin' R M
    have h := (hN.2 n (f ∘ₗ g)).map g
    rw [LinearMap.ker_comp, Submodule.map_comap_eq_of_surjective hg] at h
    exact Module.Finite.iff_fg.mpr h
  · -- sections of the kernel have the same relations in `M`
    have h' := hM.2 n ((LinearMap.ker f).subtype ∘ₗ h)
    rwa [LinearMap.ker_comp_of_ker_eq_bot _ (Submodule.ker_subtype _)] at h'
```

Đây là trường hợp (a) của @thm:ochr-serre, cho các môđun thay cho các bó. Trong định lý, $\beta$ là toàn ánh. Ở đây $f$ không cần là toàn ánh, vì chứng minh chỉ cần các quan hệ của hữu hạn phần tử của $N$.
:::

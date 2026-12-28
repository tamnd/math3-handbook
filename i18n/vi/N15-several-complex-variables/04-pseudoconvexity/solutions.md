---
title: "Lời giải"
source: content/N15-several-complex-variables/04-pseudoconvexity/solutions.md
source_hash: "8faae2f4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plsh-opening
1. Trong $\mathbb{C}$, đường thẳng phức duy nhất là chính $\mathbb{C}$. Vậy không có đường thẳng phức nào đi qua $\frac12$ và ở ngoài lỗ. Ta không có họ các đĩa $\varphi_x$.
2. Lấy $\varphi_t(\zeta) = (r \zeta, -\alpha r^2 \zeta^2 - t)$ với $r > 0$ nhỏ và $0 < t \le 1$. Vế trái của bất đẳng thức trong @eq:plsh-model là $-t - r^2 \lvert \zeta \rvert^2 < 0$. Vậy các đĩa là tập con của $\Omega$. Các tâm $(0, -t)$ dần tới 0. Trên các đường tròn biên, vế trái không vượt quá $-r^2$, kể cả với $t = 0$, nên các đường tròn này ở trong một tập con compact của $\Omega$.
:::

::: answer chk:plsh-subharmonic
1. Hàm thứ nhất không điều hòa dưới, vì $\partial \bar\partial v = -1$. Hàm thứ hai điều hòa dưới, vì là giá trị lớn nhất của hai hàm điều hòa $\operatorname{Re} z$ và $-\operatorname{Re} z$. Một giá trị lớn nhất như vậy không vượt quá giá trị lớn nhất của hai trung bình, và do đó không vượt quá trung bình của giá trị lớn nhất.
2. Với $v(0) = 1$, hàm này nửa liên tục trên, nhưng tại $a = 0$ giá trị 1 lớn hơn các trung bình, vì các trung bình bằng 0. Với $v(0) = -1$, bất đẳng thức giá trị trung bình đúng tại mỗi điểm. Nhưng $\limsup_{z \to 0} v(z) = 0 > v(0)$, nên $v$ không nửa liên tục trên.
3. Bổ đề Fatou cho ta một đánh giá của tích phân trên đĩa cố định $D(a, r)$, với mọi $k \ge k_a$. Đĩa $D(z, r + \delta)$ chứa $D(a, r)$, và $v_k \le 0$, nên đánh giá này chuyển được sang đĩa đó. Đĩa $D(z, r)$ không chứa $D(a, r)$. Với đĩa này, ta cần một $k_a$ mới cho mỗi $z$.
:::

::: answer chk:plsh-separate
1. Trong các bước 3 và 4. Các hàm $v_k$ phải điều hòa dưới và có một cận chung trên một đĩa chứa tập $\lvert z_n \rvert \le \frac R2$ ở phần trong. Ở cuối, tập mà trên đó $f$ bị chặn phải chứa các điểm có $z_n$ nhỏ.
2. Tập $E_M$ đóng vì $f(\cdot, z_n)$ liên tục với mỗi $z_n$. Ta chỉ biết rằng $f(\cdot, z_n)$ chỉnh hình theo từng biến trong $n - 1$ biến của hàm này. Theo định lý cho $n - 1$ biến, hàm này chỉnh hình, và do đó liên tục.
3. Các đa thức là chỉnh hình, nên $f$ chỉnh hình theo từng biến. Theo @thm:plsh-separate, $f \in \mathcal{O}(\mathbb{C}^2)$.
:::

::: answer chk:plsh-functions
1. Hàm thứ nhất, thứ ba và thứ tư. Hàm $\operatorname{Re}(zw)$ đa điều hòa. Dạng Levi của $\lvert z \rvert^2 - \lvert w \rvert^2$ là $-1$ tại vectơ $(0, 1)$. Tổng của các lôgarit là $\log \lvert zw \rvert$, và $\lvert zw \rvert$ là $\chi(\log \lvert zw \rvert)$ với $\chi(t) = e^t$.
2. Dạng này là $\lvert s + t \rvert^2$ tại vectơ $(s, t)$. Giá trị bằng 0 với $t = -s$.
3. Tại một điểm $p$ của đường tròn đơn vị, giới hạn trên của $v_1$ là $0 > -1 = v_2(p)$, nên @eq:plsh-glue sai. Hàm $v$ bằng 0 trong đĩa và bằng $-1$ ở ngoài. Hàm này không nửa liên tục trên tại các điểm của đường tròn, nên không điều hòa dưới.
:::

::: answer chk:plsh-pseudoconvex
1. Phần bù của $\mathbb{C}^n$ rỗng, nên $d_\Omega$ không được xác định.
2. Lấy $\Omega = \mathbb{C} \setminus \{0\}$ và $\varphi_t(\zeta) = \zeta$ với mọi $t$. Đường tròn biên là tập con của $\Omega$, còn điểm $\varphi_t(0) = 0$ không thuộc $\Omega$. Là một tập mở trong mặt phẳng, $\Omega$ giả lồi.
3. Theo @ex:plsh-standard và nhờ hàm mũ, $v = \lvert f_1 \rvert^2 + \cdots + \lvert f_m \rvert^2$ đa điều hòa dưới. Ngoài ra $\mathbb{C}^n$ giả lồi. Dùng phần 5 của @prop:plsh-operations với $c = 1$.
:::

::: answer chk:plsh-exhaustion
1. Một điểm $x \in L'$ không thuộc $U$, nên không thuộc bao. Từ đó ta có hàm $v$ với $v(x) > \max_K v$.
2. Lấy $p(z) = \lvert z \rvert^2 - 2$. Dạng Levi của hàm này là $\lvert w \rvert^2$, và các tập mức dưới là các hình cầu đóng. Trên $K$ ta có $p \le -1$, và ở ngoài $U$ ta có $p \ge 2$.
3. Ta đã làm trơn một hàm xác định trên toàn bộ $\mathbb{C}^n$, bị chặn và có giá bị chặn. Vậy $v_j \in C^\infty(\Omega)$. Chỉ có đánh giá và tính đa điều hòa dưới là giới hạn trong một lân cận của $K_j$.
:::

::: answer chk:plsh-levi
1. Với $\rho = \lvert z \rvert^2 + \lvert w \rvert^2 - 1$, điều kiện tại $(1, 0)$ là $s = 0$. Vậy các vectơ đó là các vectơ $(0, t)$. Đường thẳng $\{ (1, \tau) \}$ tiếp xúc với mặt cầu đơn vị giống như đường thẳng $\{ (\frac12, \tau) \}$ tiếp xúc với mặt cầu trong của vỏ cầu.
2. Dạng Levi của $\rho$ tại $p$ cần các đạo hàm cấp hai. Trong chứng minh, ta còn dùng việc $s$ thuộc lớp $C^2$ ở gần $\partial\Omega$. Từ đó ta có công thức Taylor cho $\log d_\Omega$, và $L_s(z; w)$ dần tới $L_s(p; w)$ khi $z \to p$.
3. Với $\rho = \operatorname{Re} w$, dạng Levi bằng 0 ở mọi nơi. Vậy điều kiện đúng và $\Omega$ giả lồi. Vectơ $(1, 0)$ là một vectơ tiếp xúc phức mà tại đó dạng này có giá trị 0, nên không có điểm biên nào giả lồi mạnh.
:::

::: answer chk:plsh-tubes
1. Với mọi khoảng, vì một khoảng là lồi. Câu trả lời này phù hợp với kết quả rằng mỗi tập mở trong $\mathbb{C}$ đều giả lồi.
2. Câu trả lời là “không”. Theo phần 1 của @prop:plsh-operations, miền ống trên $(0, 1) \cup (2, 3) \subset \mathbb{R}$ giả lồi. Mỗi thành phần của $\omega$ đều lồi, nhưng $\omega$ thì không.
3. Tập này giả lồi với mỗi $\alpha$. Đó là $G_v$ với $G = \Delta \setminus \{0\}$ và $v(z) = -\alpha \log \lvert z \rvert$, một hàm điều hòa. Với $\alpha < 0$ ta có thể lấy $v(0) = -\infty$, và với $\alpha = 0$ ta lấy $v(0) = 0$. Với $\alpha > 0$, các giá trị $v(z)$ dần tới $\infty$ khi $z \to 0$, nên không có giá trị $v(0) < \infty$ nào làm cho $v$ nửa liên tục trên.
:::

## Bài tập

::: solution exr:plsh-four
1. Câu trả lời là “có”. Với $g = z + iw$, hàm này là $\max(\operatorname{Re} g, -\operatorname{Re} g)$, giá trị lớn nhất của hai hàm đa điều hòa.
2. Câu trả lời là “không”. Ta có $\partial \bar\partial (\operatorname{Re} z)^2 = \frac14 \cdot 2 = \frac12$. Vậy dạng Levi tại $(s, t)$ là $\frac12 (\lvert s \rvert^2 - \lvert t \rvert^2)$, và dạng này âm tại $(0, 1)$.
3. Câu trả lời là “có”. Hàm $\lvert z \rvert^2 + \operatorname{Re} w$ đa điều hòa dưới với dạng Levi $\lvert s \rvert^2$, và hàm mũ lồi và tăng.
4. Câu trả lời là “không”. Hàm này là $1 + z \bar w + \bar z w + \lvert zw \rvert^2$, và
$$ v_{z \bar z} = \lvert w \rvert^2 , \qquad v_{z \bar w} = 1 + \bar z w , \qquad v_{w \bar w} = \lvert z \rvert^2 . $$
Tại 0, dạng Levi là $s \bar t + \bar s t$. Giá trị của dạng này là $-2$ với $(s, t) = (1, -1)$.
:::

::: solution exr:plsh-product-square
Theo @eq:plsh-levi-map với $F(z, w) = zw$ và hàm $\lvert \cdot \rvert^2$ trên $\mathbb{C}$, dạng Levi tại $(s, t)$ là $\lvert ws + zt \rvert^2$. Tại $(0, 0)$, dạng này bằng 0 với mọi vectơ. Tại mỗi điểm khác, dạng này bằng 0 khi và chỉ khi vectơ là một bội của $(z, -w)$.

Các vectơ này là các vectơ tiếp xúc của đường cong $zw = c$ qua điểm đang xét. Trên đường cong này, $v$ có giá trị không đổi $\lvert c \rvert^2$, nên dạng Levi phải bằng 0 ở đó.
:::

::: solution exr:plsh-log-one
Ta dùng @eq:plsh-levi-chi với $\chi(t) = \log(1 + t)$. Theo bất đẳng thức Cauchy-Schwarz
$$ L(z; w) = \frac{\lvert w \rvert^2}{1 + \lvert z \rvert^2} - \frac{\lvert \langle w, z \rangle \rvert^2}{(1 + \lvert z \rvert^2)^2} \ge \frac{\lvert w \rvert^2 (1 + \lvert z \rvert^2) - \lvert w \rvert^2 \lvert z \rvert^2}{(1 + \lvert z \rvert^2)^2} = \frac{\lvert w \rvert^2}{(1 + \lvert z \rvert^2)^2} . $$
Giá trị này dương với $w \ne 0$.
:::

::: solution exr:plsh-product
1. Quy tắc tích cho ta $\partial_j \bar\partial_k (uv) = u v_{j \bar k} + v u_{j \bar k} + \partial_j u \, \bar\partial_k v + \partial_j v \, \bar\partial_k u$. Đặt $U = \sum_j \partial_j u \, w_j$ và $V = \sum_j \partial_j v \, w_j$. Vì $u$ và $v$ là hàm thực nên $\sum_k \bar\partial_k v \, \bar w_k = \overline{V}$. Vậy
$$ L_{uv} = u L_v + v L_u + 2 \operatorname{Re}(U \overline{V}) . $$

2. Cả hai hàm đều có $4 \partial \bar\partial = 2 > 0$. Tích của chúng là $(x^2 - x)^2$ với đạo hàm cấp hai $2(2x - 1)^2 + 4(x^2 - x)$. Tại $x = \frac12$, giá trị này là $-1$.

3. Hàm $\log u + \log v$ đa điều hòa dưới. Tích $uv$ là hợp của hàm mũ với hàm này, và hàm mũ lồi và tăng.
:::

::: solution exr:plsh-sum-pluriharmonic
Đặt $h = v + w$. Hàm này có giá trị thực, nên $v$ và $w$ cũng có giá trị thực. Hàm $-v = w + (-h)$ là tổng của hai hàm đa điều hòa dưới. Vậy $v$ đa điều hòa, và do tính đối xứng, $w$ cũng vậy.

Vì $v$ có giá trị thực nên $v$ không đồng nhất bằng $-\infty$ trên thành phần nào. Vậy ta có các hàm đã làm trơn $v_\varepsilon$ trên $\Omega_\varepsilon$, và $v_\varepsilon \ge v$ theo phần 4 của @prop:plsh-calculus. Cùng khẳng định đó cho $-v$ dẫn tới $-v_\varepsilon \ge -v$. Vậy $v = v_\varepsilon$ trên $\Omega_\varepsilon$, và $v_\varepsilon$ thuộc lớp $C^\infty$. Các tập $\Omega_\varepsilon$ phủ $\Omega$.
:::

::: solution exr:plsh-liouville
*Phần 1.* Ta có thể lấy $M \ge m$. Hàm
$$ h(z) = m + (M - m) \frac{\log \lvert z \rvert}{\log R} $$
điều hòa trên $1 < \lvert z \rvert < R$. Hàm này bằng $m$ trên đường tròn đơn vị và bằng $M$ trên đường tròn $\lvert z \rvert = R$. Vậy $v - h$ điều hòa dưới trên miền giữa hai đường tròn, và các giới hạn trên của hàm này tại cả hai đường tròn không vượt quá 0. Theo nguyên lý cực đại, $v \le h$. Với $z$ cố định và $R \to \infty$, ta được $v(z) \le m$ với mọi $\lvert z \rvert > 1$. Theo nguyên lý cực đại, ta cũng có $v \le m$ trên đĩa.

Gọi $m_0$ là giá trị lớn nhất của $v$ trên đường tròn đơn vị. Nếu $m_0 = -\infty$ thì kết quả đúng với mỗi số thực $m$, và $v = -\infty$. Nếu $m_0$ là số thực, lấy $m = m_0$. Khi đó $v$ có một giá trị lớn nhất, đạt được trên đường tròn đơn vị. Theo phần 1 của @prop:plsh-subharmonic, $v$ là hằng số.

*Phần 2.* Cho $z \in \mathbb{C}^n$. Hàm $\tau \mapsto v(\tau z)$ điều hòa dưới trên $\mathbb{C}$ và bị chặn trên. Vậy hàm này là hằng số, và $v(z) = v(0)$.
:::

::: solution exr:plsh-real-part
Theo @exr:plsh-sum-pluriharmonic với $w = -v$, hàm $v$ thuộc lớp $C^\infty$. Các dạng Levi của $v$ và $-v$ đều $\ge 0$, nên $L_v = 0$ và $\partial_j \bar\partial_k v = 0$ với mọi $j$ và $k$. Vậy các hàm $g_j = 2 \partial_j v$ chỉnh hình, và $\partial_k g_j = \partial_j g_k$. Đặt
$$ f(z) = v(0) + \sum_{j=1}^n z_j \int_0^1 g_j(tz) \, dt . $$
Ta có thể lấy đạo hàm dưới dấu tích phân. Vậy $f$ chỉnh hình, và
$$ \partial_k f(z) = \int_0^1 \Bigl( g_k(tz) + t \sum_{j=1}^n z_j \, (\partial_j g_k)(tz) \Bigr) dt = \int_0^1 \frac{d}{dt} \bigl( t \, g_k(tz) \bigr) dt = g_k(z) . $$
Vì $\partial_k \overline{f} = 0$ nên ta có $\partial_k \operatorname{Re} f = \frac12 g_k = \partial_k v$. Hàm thực $\operatorname{Re} f - v$ có $\partial_k = 0$ với mọi $k$, nên mọi đạo hàm riêng thực của hàm này bằng 0. Hàm này là hằng số, và giá trị tại 0 là 0.

Giả sử $\log \lvert z \rvert = \operatorname{Re} f$ trên $\mathbb{C} \setminus \{0\}$. Khi đó $f' = 2 \partial \log \lvert z \rvert = \frac1z$. Nhưng tích phân của $f'$ trên đường tròn đơn vị bằng 0, còn tích phân của $\frac1z$ bằng $2\pi i$.
:::

::: solution exr:plsh-minimum
1. Giá trị tại 0 là 0. Trên mỗi đường tròn quanh 0, hàm này $\le 0$, và âm trên một nửa đường tròn. Vậy các trung bình đều âm.
2. Hàm $\min(u_1, u_2) - u_2 = \min(u_1 - u_2, 0)$ đa điều hòa dưới và $\le 0$. Nếu hàm này nhận giá trị 0 tại một điểm nào đó thì đây là giá trị lớn nhất của hàm. Khi đó hàm bằng 0 trên $\Omega$ theo nguyên lý cực đại, và $u_1 \ge u_2$. Nếu hàm này không nhận giá trị 0 thì $u_1 < u_2$ trên $\Omega$.
:::

::: solution exr:plsh-siegel
1. Đặt $\rho = \lvert z \rvert^2 - \operatorname{Re} w$. Dạng Levi là $\lvert s \rvert^2$, và một vectơ tiếp xúc phức $(s, t)$ thỏa mãn $\bar z s - \frac12 t = 0$. Vậy từ $s = 0$ suy ra $t = 0$, và dạng này dương trên mọi vectơ tiếp xúc phức $\ne 0$.
2. Câu trả lời là “không”. Hàm này bằng 0 tại mọi điểm $(0, 1 + iy)$ với $y \in \mathbb{R}$, và không có tập compact nào chứa mọi điểm này.
3. Đặt $\zeta_1 = \frac{2z}{w + 1}$ và $\zeta_2 = \frac{w - 1}{w + 1}$. Với $w \ne -1$ ta có
$$ 1 - \lvert \zeta_1 \rvert^2 - \lvert \zeta_2 \rvert^2 = \frac{\lvert w + 1 \rvert^2 - \lvert w - 1 \rvert^2 - 4 \lvert z \rvert^2}{\lvert w + 1 \rvert^2} = \frac{4 (\operatorname{Re} w - \lvert z \rvert^2)}{\lvert w + 1 \rvert^2} . $$
Trên $D$ ta có $\operatorname{Re} w > 0$, nên $w \ne -1$. Do đó ánh xạ $F$ biến $D$ vào $B_2$. Ánh xạ ngược là $w = \frac{1 + \zeta_2}{1 - \zeta_2}$, $z = \frac{\zeta_1}{1 - \zeta_2}$, vì $w + 1 = \frac{2}{1 - \zeta_2}$. Trên $B_2$ ta có $\zeta_2 \ne 1$, và công thức trên chỉ ra rằng ảnh là tập con của $D$.

Theo @eq:plsh-ball, hàm $u = -\log(1 - \lvert \zeta \rvert^2)$ là một hàm vét cạn đa điều hòa dưới ngặt của $B_2$. Vậy $u \circ F$ là một hàm vét cạn của $D$. Hàm này đa điều hòa dưới ngặt theo @eq:plsh-levi-map, vì $F'(z)$ khả nghịch. Sai khác hằng số $-\log 4$, hàm này là
$$ -\log(\operatorname{Re} w - \lvert z \rvert^2) + 2 \log \lvert w + 1 \rvert . $$
:::

::: solution exr:plsh-quartic
1. Đặt $\rho = \lvert z \rvert^4 - \operatorname{Im} w$. Dạng Levi là $4 \lvert z \rvert^2 \lvert s \rvert^2 \ge 0$, nên $D$ giả lồi. Các vectơ tiếp xúc phức thỏa mãn $2 \lvert z \rvert^2 \bar z s + \frac i2 t = 0$. Vậy $t$ được xác định bởi $s$, và các vectơ tiếp xúc $\ne 0$ có $s \ne 0$. Dạng này bằng 0 tại một vectơ như vậy khi và chỉ khi $z = 0$. Các điểm giả lồi yếu là các điểm $(0, x)$ với $x \in \mathbb{R}$.
2. Lấy đường thẳng $w = x$. Trên đường thẳng này $\operatorname{Im} w = 0$, và để điểm thuộc $\overline D$ thì cần $0 \ge \lvert z \rvert^4$. Vậy điểm chung duy nhất là $(0, x)$. Đối với miền @eq:plsh-kohn-nirenberg, đường thẳng $w = 0$ không có tính chất này: vế phải của bất đẳng thức âm với một số giá trị $z$, chẳng hạn ở nơi $z^6 < 0$, vì $\frac{15}{7} > 1$.
:::

::: solution exr:plsh-change
1. Ta có $\sum_j \partial_j \rho(p) \, w_j = \sum_j \bar p_j w_j = \langle w, p \rangle$. Theo @eq:plsh-levi-chi với $\chi(t) = t + A t^2$,
$$ L_{\rho_A}(p; w) = \lvert w \rvert^2 + 2A \, \lvert \langle w, p \rangle \rvert^2 . $$
Nếu $A < 0$ thì giá trị nhỏ nhất với $\lvert w \rvert = 1$ đạt được tại $w = p$, và giá trị đó là $1 + 2A$. Vậy dạng này nhận giá trị âm khi và chỉ khi $A < -\frac12$. Trên các vectơ tiếp xúc phức, $\langle w, p \rangle = 0$, và dạng này là $\lvert w \rvert^2$ với mỗi $A$.

2. Cho $\rho'$ là một hàm xác định ở gần $p'$. Khi đó $\rho = \rho' \circ F$ là một hàm xác định ở gần $p$, vì đạo hàm của $F$ khả nghịch. Quy tắc dây chuyền cho ta $\sum_j \partial_j \rho(p) \, w_j = \sum_i \partial_i \rho'(p') \, (F'(p) w)_i$. Vậy $w$ là một vectơ tiếp xúc phức tại $p$ khi và chỉ khi $F'(p) w$ là một vectơ tiếp xúc phức tại $p'$. Theo @eq:plsh-levi-map, $L_\rho(p; w) = L_{\rho'}(p'; F'(p) w)$. Ánh xạ $F'(p)$ là một song ánh giữa các vectơ tiếp xúc phức, nên ta có cả hai khẳng định. Theo @lem:plsh-change, việc chọn các hàm xác định không quan trọng.
:::

::: solution exr:plsh-convex
1. Chọn một vectơ $b$ với $d\rho(p) b = -1$. Giả sử $H(v) < 0$, và đặt $\kappa = \frac14 H(v) < 0$. Công thức Taylor cho ta
$$ \rho(p \pm tv + \kappa t^2 b) = -\kappa t^2 + \tfrac12 t^2 H(v) + o(t^2) = \tfrac14 H(v) \, t^2 + o(t^2) . $$
Giá trị này âm với $t > 0$ đủ nhỏ. Vậy cả hai điểm đều thuộc $\Omega$, và trung điểm $p + \kappa t^2 b$ của chúng cũng thuộc $\Omega$. Nhưng $\rho(p + \kappa t^2 b) = -\kappa t^2 + o(t^2) > 0$, mâu thuẫn.

2. Theo @eq:plsh-levi-map, số $L_\rho(p; w)$ là $\partial_\tau \bar\partial_\tau \rho(p + \tau w)$ tại $\tau = 0$. Với $\tau = \sigma + i\eta$, số này bằng $\frac14$ tổng của các đạo hàm cấp hai theo $\sigma$ và $\eta$, tức là $H(w)$ và $H(iw)$. Nếu $w$ là một vectơ tiếp xúc phức thì $w$ và $iw$ là các vectơ tiếp xúc thực. Theo phần 1, cả hai số đều $\ge 0$.

3. Lấy $\rho = \operatorname{Re} w + \operatorname{Re} z^2$ và $p = 0$. Dạng Levi bằng 0. Vectơ $v = (i, 0)$ là một vectơ tiếp xúc thực, và từ $\rho(tv) = -t^2$ ta có $H(v) = -2$.
:::

::: solution exr:plsh-reinhardt
*Phần 1.* Ánh xạ $E$ chỉnh hình từ $\mathbb{C}^n$ vào $\mathbb{C}^n$, và $\mathbb{C}^n$ giả lồi. Theo phần 4 của @prop:plsh-operations, $E^{-1}(\Omega)$ giả lồi. Điểm $E(\zeta)$ có các môđun $e^{\operatorname{Re} \zeta_j}$, và $\Omega$ là một miền Reinhardt. Vậy $E(\zeta) \in \Omega$ khi và chỉ khi $\operatorname{Re} \zeta \in \log \lvert \Omega \rvert$. Nói cách khác, $E^{-1}(\Omega)$ là miền ống trên $\omega = \log \lvert \Omega \rvert$.

Theo @lem:hart-tori, tập $\omega$ mở, liên thông và khác rỗng. Theo @thm:plsh-tube, $\omega$ lồi.

*Phần 2.* Cho $z \in \Omega$, và cho $p$ thỏa mãn $\lvert p_j \rvert \le \lvert z_j \rvert$ với mọi $j$. Theo @lem:hart-tori, ta có thể làm cho các số $\lvert z_j \rvert$ lớn hơn, sao cho $\lvert z_j \rvert > 0$ với mọi $j$. Gọi $s \in \omega$ là điểm có $s_j = \log \lvert z_j \rvert$.

Trước hết, $s - h \in \omega$ với mọi $h \in [0, \infty)^n$. Thật vậy, $\Omega$ chứa một đa đĩa tâm 0, nên có $q \in \mathbb{R}^n$ sao cho $\omega$ chứa $q - h$ với mọi $h \in [0, \infty)^n$. Vì $\omega$ mở nên có $\varepsilon > 0$ nhỏ và $s' \in \omega$ với $s = (1 - \varepsilon) s' + \varepsilon q$. Vậy $s - h = (1 - \varepsilon) s' + \varepsilon (q - \frac1\varepsilon h)$ thuộc tập lồi $\omega$. Do đó $\Omega$ chứa mỗi $p$ như trên có $p_1 \cdots p_n \ne 0$.

Bây giờ gọi $J$ là tập các chỉ số $j$ có $p_j = 0$, và giả sử $J \ne \emptyset$. Xét các đĩa
$$ \varphi_\sigma(\zeta) , \qquad \text{với các tọa độ } \sigma p_j \ (j \notin J) \ \text{ và } \ \sigma \zeta \lvert z_j \rvert \ (j \in J) , \qquad \sigma_0 \le \sigma \le 1 . $$
Với $\lvert \zeta \rvert = 1$, không có tọa độ nào bằng 0, nên các điểm này thuộc $\Omega$. Với $\sigma_0 > 0$ đủ nhỏ, toàn bộ đĩa $\varphi_{\sigma_0}$ là tập con của đa đĩa tâm 0 trong $\Omega$. Theo nguyên lý liên tục của @thm:plsh-pseudoconvex, $p = \varphi_1(0) \in \Omega$. (Với $\Omega = \mathbb{C}^n$ thì không có gì phải chứng minh.)

Cùng với @thm:dhol-reinhardt, ta được: một miền Reinhardt giả lồi chứa 0 là một miền chỉnh hình.
:::

::: solution exr:plsh-compute
1. Đặt $X = \lvert z \rvert^2$ và $Y = \lvert w \rvert^2$, khi đó $\rho = X^2 + Y^2 + aXY - 1$. Với $a > -2$, dạng toàn phương $X^2 + aXY + Y^2$ dương với $X, Y \ge 0$, trừ tại 0. Vậy dạng này không nhỏ hơn $c(X^2 + Y^2)$ với một số $c > 0$ nào đó, và $D_a$ bị chặn. Dọc theo đường thẳng thực qua 0 và một điểm biên $p$, hàm $\rho + 1$ là $t^4$, nên đạo hàm của hàm này tại $t = 1$ là $4 \ne 0$, và $d\rho \ne 0$ tại đó. Hàm $\lvert z \rvert^4$ là $\lvert z^2 \rvert^2$. Vậy theo @eq:plsh-levi-map
$$ L_\rho = 4 \lvert z \rvert^2 \lvert s \rvert^2 + 4 \lvert w \rvert^2 \lvert t \rvert^2 + a \, \lvert ws + zt \rvert^2 . $$

2. Các vectơ tiếp xúc phức tại $(z, w)$ là các bội của $(-\rho_w, \rho_z)$, với $\rho_z = (2X + aY) \bar z$ và $\rho_w = (2Y + aX) \bar w$. Hàm `TangentMin` trong `examples/N15/levi/` duyệt qua một lưới các điểm biên và tìm được các giá trị nhỏ nhất sau:

| $a$ | Giá trị nhỏ nhất | Điểm $(\lvert z \rvert, \lvert w \rvert)$ |
| --- | --- | --- |
| $1$ | $1$ | $(1, 0)$ và $(0, 1)$ |
| $0$ | $0$ | $(1, 0)$ và $(0, 1)$ |
| $-\frac12$ | $-\frac12$ | $(1, 0)$ và $(0, 1)$ |

3. Với $a \ge 0$, dạng Levi là một tổng các số hạng $\ge 0$, nên $D_a$ giả lồi. Tại $(1, 0)$, vectơ $(0, 1)$ là một vectơ tiếp xúc phức, và giá trị của dạng ở đó là $a$. Vậy $D_a$ không giả lồi với $-2 < a < 0$, và $D_0$ không giả lồi mạnh.

Cho $a > 0$, và giả sử $L_\rho = 0$ tại một vectơ tiếp xúc phức $(s, t)$ tại một điểm biên. Khi đó $zs = 0$, $wt = 0$ và $ws + zt = 0$. Nếu $z \ne 0$ và $w \ne 0$ thì $s = t = 0$. Nếu $w = 0$ thì $z \ne 0$, nên $s = 0$ và $t = 0$. Trường hợp $z = 0$ cũng như vậy. Do đó $D_a$ giả lồi mạnh với mỗi $a > 0$.
:::

::: solution exr:plsh-removable
*Phần 1.* Trước hết, $V < \infty$, và $V$ nửa liên tục trên. Tại các điểm ở ngoài tập đóng $E$, khẳng định này là hiển nhiên. Cho $a \in E$ và $c > V(a)$. Có một hình cầu quanh $a$ sao cho $v < c' < c$ tại các điểm của hình cầu ở ngoài $E$, và khi đó $V \le c' < c$ trên cả hình cầu.

Ta chứng minh bất đẳng thức giá trị trung bình với các đường tròn nhỏ. Ở ngoài $E$, bất đẳng thức là hiển nhiên. Cho $a \in E$, và cho $B$ là một hình cầu quanh $a$ mà trên đó $g$ bị chặn và $V \le M$. Ta nhân $g$ với một hằng số nhỏ, sao cho $\lvert g \rvert < 1$ trên $B$.

Với $j \ge 1$, đặt $v_j = v + \frac1j \log \lvert g \rvert$ trên $B \setminus E$ và $v_j = -\infty$ trên $B \cap E$. Vì $v \le M$ trên $B \setminus E$ nên hàm $v_j$ nửa liên tục trên. Tại các điểm của $E$, bất đẳng thức giá trị trung bình là tầm thường, và tại các điểm khác, bất đẳng thức đúng với các đường tròn nhỏ. Vậy $v_j \in \operatorname{PSH}(B)$, và $v_j \le V$.

Cho $b \in B \setminus E$, và giả sử $b + \tau w \in B$ với $\lvert \tau \rvert \le 1$. Khi đó $v_j(b)$ không vượt quá trung bình của $v_j$, và do đó không vượt quá trung bình của $V$ trên đường tròn $b + e^{i\theta} w$. Khi $j \to \infty$ ta có $v_j(b) \to v(b) = V(b)$.

Bây giờ giả sử $a + \tau w \in B$ với $\lvert \tau \rvert \le 1$. Chọn $a_k \to a$ với $a_k \notin E$ và $v(a_k) \to V(a)$. Với $k$ đủ lớn, ta có thể lấy $b = a_k$ với chính vectơ $w$ này. Các hàm $M - V(a_k + e^{i\theta} w)$ đều $\ge 0$, nên bổ đề Fatou cho ta
$$ V(a) \le \limsup_{k \to \infty} \frac{1}{2\pi} \int_0^{2\pi} V(a_k + e^{i\theta} w) \, d\theta \le \frac{1}{2\pi} \int_0^{2\pi} \limsup_{k \to \infty} V(a_k + e^{i\theta} w) \, d\theta . $$
Vì $V$ nửa liên tục trên nên hàm dưới dấu tích phân cuối cùng không vượt quá $V(a + e^{i\theta} w)$.

*Phần 2.* Cho $V' \in \operatorname{PSH}(\Omega)$ với $V' = v$ ở ngoài $E$, và cho $a \in E$. Theo @thm:hsev-identity, $g$ không đồng nhất bằng 0 trên một hình cầu quanh $a$. Vậy có một đường thẳng phức qua $a$ mà trên đó $g$ không đồng nhất bằng 0 ở gần $a$. Các không điểm của $g$ trên đường thẳng này là cô lập. Vậy mọi đường tròn đủ nhỏ quanh $a$ trong đường thẳng này không cắt $E$, và $V' = V$ trên các đường tròn đó. Theo phần 3 của @prop:plsh-subharmonic, các trung bình trên các đường tròn này dần tới $V'(a)$ và dần tới $V(a)$. Do đó $V'(a) = V(a)$.

*Phần 3.* Lấy $\Omega = \mathbb{C}$, $g(z) = z$ và $v(z) = -\log \lvert z \rvert$. Hàm này điều hòa ở ngoài 0. Hàm dần tới $\infty$ tại 0, nên không có thác triển nửa liên tục trên nào với giá trị trong $[-\infty, \infty)$.
:::

::: solution exr:plsh-disc-boundary
1. Giả sử $p = \varphi(\zeta_0)$ giả lồi mạnh. Theo phần 1 của @lem:plsh-strong, có một hàm xác định $\rho$ ở gần $p$ có dạng Levi xác định dương. Ở gần $\zeta_0$ ta có $\rho(\varphi(\zeta)) = 0$, nên theo @eq:plsh-levi-map
$$ 0 = \partial \bar\partial (\rho \circ \varphi)(\zeta) = L_\rho \bigl( \varphi(\zeta) ; \varphi'(\zeta) \bigr) . $$
Do đó $\varphi' = 0$ ở gần $\zeta_0$. Theo định lý đồng nhất, $\varphi$ là ánh xạ hằng, mâu thuẫn.

2. Đặt $\rho = \lvert z \rvert^2 + h(\lvert w \rvert^2) - 1$. Với $t > 1$, hàm $h$ lồi và có $h' > 0$, nên $h(t) \to \infty$, và miền này bị chặn. Dọc theo đoạn thẳng từ một điểm của miền đến 0, hàm $\rho$ không tăng, vì $h$ là hàm tăng. Vậy miền này liên thông. Ta có $\rho_z = \bar z$ và $\rho_w = h'(\lvert w \rvert^2) \bar w$. Nếu $z = 0$ tại một điểm biên thì $h(\lvert w \rvert^2) = 1$. Vậy $\lvert w \rvert > 1$ và $\rho_w \ne 0$. Do đó $d\rho \ne 0$ trên biên.

Theo @eq:plsh-levi-chi, dạng Levi của $\rho$ là $\lvert s \rvert^2 + \bigl( h'(\lvert w \rvert^2) + \lvert w \rvert^2 h''(\lvert w \rvert^2) \bigr) \lvert t \rvert^2 \ge 0$. Vậy miền này giả lồi theo @thm:plsh-levi. Với $\lvert z_0 \rvert = 1$, đĩa $\zeta \mapsto (z_0, \zeta)$ là tập con của biên, vì $h = 0$ với $\lvert \zeta \rvert < 1$.
:::

::: solution exr:plsh-worm
Viết $\lambda = \log \lvert w \rvert^2$. Với $w \ne 0$, đặt
$$ \rho(z, w) = \bigl\lvert z - e^{i\lambda} \bigr\rvert^2 - 1 + \eta(\lambda) = \lvert z \rvert^2 - 2 \operatorname{Re} \bigl( z e^{-i\lambda} \bigr) + \eta(\lambda) , $$
khi đó $W = \{ \rho < 0 \}$.

*Phần 1.* Với $x_2 > x_1 > \mu$, hệ số góc của dây cung của $\eta$ từ $\mu$ đến $x_2$ không nhỏ hơn hệ số góc của dây cung từ $\mu$ đến $x_1$, và hệ số góc thứ hai này dương. Vậy $\eta$ tăng ngặt trên $[\mu, \infty)$ và dần tới $\infty$. Có đúng một $a > \mu$ với $\eta(a) = 1$, và $\eta'(a) > 0$. Với các điểm của $W$ ta có $\eta(\lambda) < 1$, nên $\lvert \lambda \rvert < a$, và $\lvert z \rvert < 2$. Do đó $W$ bị chặn, và $e^{-a/2} \le \lvert w \rvert \le e^{a/2}$ trên $\overline W$. Vậy $\rho$ thuộc lớp $C^\infty$ ở gần $\overline W$.

Giả sử $d\rho = 0$ tại một điểm có $\rho = 0$. Ta có $\partial_z \rho = \bar z - e^{-i\lambda}$, nên $z = e^{i\lambda}$. Khi đó $\rho = 0$ dẫn tới $\eta(\lambda) = 1$ và $\lambda = \pm a$. Vì $\partial_w \lambda = \frac1w$ nên
$$ \partial_w \rho = \frac1w \Bigl( -2 \operatorname{Re} \bigl( -i z e^{-i\lambda} \bigr) + \eta'(\lambda) \Bigr) = \frac{\eta'(\pm a)}{w} \ne 0 , $$
do $z e^{-i\lambda} = 1$. Ta gặp mâu thuẫn. Vậy $d\rho \ne 0$ trên $\{ \rho = 0 \}$. Khi đó $\rho$ nhận cả giá trị dương và giá trị âm ở gần mỗi điểm này, nên $\partial W = \{ \rho = 0 \}$.

*Phần 2.* Cho $(z_0, w_0) \in \partial W$, và cho $B$ là một hình cầu quanh điểm này trong $\{ w \ne 0 \}$. Trên $B$ có một nhánh chỉnh hình $\ell = \log w^2$ với $\operatorname{Re} \ell = \lambda$ và $\operatorname{Im} \ell = 2 \arg w$. Đặt $m = e^{2 \arg w} > 0$. Khi đó $e^{-i\ell} = m e^{-i\lambda}$, và $\lvert e^{-i\ell} \rvert = m$. Vậy
$$ m \rho = \bigl\lvert z^2 e^{-i\ell} \bigr\rvert - 2 \operatorname{Re} \bigl( z e^{-i\ell} \bigr) + \eta(\operatorname{Re} \ell) \, e^{\operatorname{Im} \ell} . $$
Số hạng thứ nhất là môđun của một hàm chỉnh hình, nên đa điều hòa dưới. Số hạng thứ hai đa điều hòa. Hàm $\eta(x) e^y$ của $\xi = x + iy$ thỏa mãn
$$ 4 \partial \bar\partial \bigl( \eta(x) e^y \bigr) = \bigl( \eta''(x) + \eta(x) \bigr) e^y \ge 0 . $$
Vậy hàm này điều hòa dưới, và hợp của hàm này với hàm chỉnh hình $\ell$ đa điều hòa dưới. Do đó $m\rho \in \operatorname{PSH}(B)$, và $W \cap B = \{ m \rho < 0 \}$ giả lồi theo phần 5 của @prop:plsh-operations. Theo phần 2 của @cor:plsh-local, $W$ giả lồi.

*Phần 3.* Với $z = 0$ và $\lvert \lambda \rvert \le \mu$ ta có $\rho = \eta(\lambda) = 0$. Vậy $\partial W$ chứa hình vành khăn $\{ (0, w) : e^{-\mu/2} \le \lvert w \rvert \le e^{\mu/2} \}$. Phần trong của hình vành khăn chứa các đĩa $\zeta \mapsto (0, w_0 + r \zeta)$, nên theo @exr:plsh-disc-boundary, các điểm trong của hình này không giả lồi mạnh. Do dạng Levi liên tục, các điểm trên hai đường tròn biên của hình cũng không giả lồi mạnh.
:::

::: solution exr:plsh-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.PosLog

open Real

theorem log_norm_le_circleAverage {a : ℂ} (ha : a ≠ 0) {r : ℝ} (hr : 0 < r) :
    log ‖a‖ ≤ circleAverage (fun z => log ‖z‖) a r := by
  have h := circleAverage_log_norm_sub_const_eq_log_radius_add_posLog
    (a := 0) (c := a) (R := r) hr.ne'
  simp only [sub_zero] at h
  rw [h, posLog]
  have hn : 0 < ‖a‖ := norm_pos_iff.mpr ha
  have h1 : log (r⁻¹ * ‖a‖) = log ‖a‖ - log r := by
    rw [log_mul (inv_ne_zero hr.ne') hn.ne', log_inv]; ring
  have h2 := le_max_right 0 (log (r⁻¹ * ‖a‖))
  linarith
```

Trong Mathlib, lôgarit của 0 bằng 0. Với $a = 0$, khẳng định sẽ là $0 \le \log r$, và khẳng định này sai với $r < 1$. Trong bài của ta, $\log 0 = -\infty$, nên bất đẳng thức tại $a = 0$ là tầm thường.
:::

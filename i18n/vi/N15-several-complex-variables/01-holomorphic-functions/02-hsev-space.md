---
title: "Không gian n biến phức"
source: content/N15-several-complex-variables/01-holomorphic-functions/02-hsev-space.md
source_hash: "dc733941"
translator: agent
reviewed_by: ""
---

Một điểm của $\mathbb{C}^n$ là $z = (z_1, \ldots, z_n)$ với $z_j = x_j + i y_j$. Nhờ các số thực $x_j$ và $y_j$, ta có thể coi $\mathbb{C}^n$ là $\mathbb{R}^{2n}$. Các tập mở, giới hạn và đạo hàm thực là các tập mở, giới hạn và đạo hàm thực của $\mathbb{R}^{2n}$, và $\lambda$ là độ đo Lebesgue của $\mathbb{R}^{2n}$.

Ta dùng tích vô hướng $\langle z, w \rangle = \sum_j z_j \bar w_j$, tuyến tính theo $z$. A2 đặt liên hợp phức ở vectơ kia, và các định lý của A2 đúng ở đây sau khi đổi chỗ hai vectơ. Có hai chuẩn:
$$ \lvert z \rvert = \langle z, z \rangle^{1/2} = \Bigl( \sum_j \lvert z_j \rvert^2 \Bigr)^{1/2} , \qquad \lvert z \rvert_\infty = \max_j \lvert z_j \rvert , \qquad \lvert z \rvert_\infty \le \lvert z \rvert \le \sqrt n \, \lvert z \rvert_\infty . $$ {#eq:hsev-norms}
Vậy cả hai chuẩn xác định cùng một họ các tập mở.

## Hình cầu và đa đĩa

*Hình cầu* tâm $a$ bán kính $r > 0$ là $B(a, r) = \{ z : \lvert z - a \rvert < r \}$. *Hình cầu đơn vị* là $B_n = B(0, 1)$, và $\Delta = B_1$ là đĩa đơn vị.

::: definition def:hsev-polydisc (Đa đĩa và hình xuyến) {lean="none: thư viện chỉ có khái niệm này dưới dạng một tích của các hình cầu và dưới dạng ánh xạ tham số hóa hình xuyến"}
Cho $a \in \mathbb{C}^n$ và cho $r = (r_1, \ldots, r_n)$ với $0 < r_j < \infty$. **Đa đĩa** (polydisc) tâm $a$ với các bán kính $r$ là
$$ P(a, r) = \{ z \in \mathbb{C}^n : \lvert z_j - a_j \rvert < r_j \text{ với } j = 1, \ldots, n \} . $$
**Biên đặc biệt** (distinguished boundary) của đa đĩa, còn gọi là hình xuyến, là
$$ \mathbb{T}(a, r) = \{ z \in \mathbb{C}^n : \lvert z_j - a_j \rvert = r_j \text{ với } j = 1, \ldots, n \} . $$
:::

Đa đĩa là tích của $n$ đĩa, và $\Delta^n = P(0, (1, \ldots, 1))$ là đa đĩa đơn vị. Với $n = 2$, ta cũng gọi đa đĩa là *song đĩa* (bidisc). Nếu mọi bán kính đều bằng $\delta$, thì $P(a, r)$ là hình cầu mở theo chuẩn $\lvert \cdot \rvert_\infty$. Với các bộ bán kính, ta viết $s < r$ nếu $s_j < r_j$ với mỗi $j$.

Một điểm của bao đóng $\overline{P}(a, r)$ thuộc biên của $P(a, r)$ nếu $\lvert z_j - a_j \rvert = r_j$ với ít nhất một $j$. Trên hình xuyến, đẳng thức này đúng với mọi $j$. Biên có số chiều thực $2n - 1$, còn hình xuyến có số chiều $n$. Với $n = 1$, hai tập này bằng nhau.

Với $n = 2$, bạn có thể vẽ mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Trong hình vẽ này, một điểm $(\rho_1, \rho_2)$ có các tọa độ dương biểu diễn hình xuyến gồm mọi $(\rho_1 e^{i\alpha}, \rho_2 e^{i\beta})$. @fig:hsev-polydisc vẽ một song đĩa theo cách này.

::: figure fig:hsev-polydisc {fig=n15-hsev-polydisc width=0.95 panels=2}
Một song đĩa tâm 0 trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Bên trái: song đĩa là một hình chữ nhật. Hai cạnh đậm là biên, và đỉnh chung của hai cạnh đó là biên đặc biệt. Bên phải: hình cầu đơn vị là một phần tư của một đĩa, và biên của nó là một cung không có điểm nào đặc biệt.
:::

Hình vẽ này cũng cho ta các thể tích. Cho $E \subseteq \mathbb{C}^n$ là một tập Borel chỉ phụ thuộc vào các số $\rho_j = \lvert z_j \rvert$, với ảnh $E'$. Theo @thm:fub-tonelli và tọa độ cực theo từng biến, @thm:cvar-polar,
$$ \lambda(E) = (2\pi)^n \int_{E'} \rho_1 \cdots \rho_n \, d\rho_1 \cdots d\rho_n . $$ {#eq:hsev-volume}

::: example ex:hsev-volumes (Hai thể tích)
Với $P(0, r)$, ảnh là một hình hộp, và mỗi tích phân là $2\pi \int_0^{r_j} \rho \, d\rho = \pi r_j^2$. Vậy thể tích là $\pi^n r_1^2 \cdots r_n^2$, và $\lambda(\Delta^n) = \pi^n$.

Hình cầu đơn vị trong $\mathbb{C}^n$ là hình cầu đơn vị trong $\mathbb{R}^{2n}$, nên $\lambda(B_n) = \frac{\pi^n}{n!}$ theo @thm:volume-ball. Vậy hình cầu chiếm một nửa song đĩa, và với $n = 5$ chỉ chiếm $\frac{1}{120}$ của đa đĩa.
:::

## Đa chỉ số

Một đa chỉ số là $\nu = (\nu_1, \ldots, \nu_n)$ với các số nguyên $\nu_j \ge 0$, như trong @def:multi-index. Ta viết $\lvert \nu \rvert = \nu_1 + \cdots + \nu_n$, $\nu! = \nu_1! \cdots \nu_n!$ và $z^\nu = z_1^{\nu_1} \cdots z_n^{\nu_n}$, và tương tự viết $r^\nu$ cho các bán kính $r$. Đa chỉ số có số 1 ở vị trí $j$ và số 0 ở các vị trí khác là $e_j$, và đó cũng là vectơ chuẩn tắc thứ $j$ của $\mathbb{C}^n$. Khi đó $\nu + 1$ có nghĩa là cộng thêm 1 vào mỗi $\nu_j$.

Nếu $0 \le q_j < 1$ với mỗi $j$, thì một tổng trên mọi đa chỉ số là một tích của các chuỗi hình học:
$$ \sum_\nu q^\nu = \prod_{j=1}^n \frac{1}{1 - q_j} . $$ {#eq:hsev-geometric}
Mọi số hạng đều không âm, nên thứ tự lấy tổng không quan trọng. Với các số phức $q_j$ thỏa mãn $\lvert q_j \rvert < 1$, tổng hội tụ tuyệt đối, và công thức này vẫn đúng.

## Ánh xạ tuyến tính thực

Đạo hàm của một hàm phức lúc đầu chỉ tuyến tính trên $\mathbb{R}$. Mỗi ánh xạ như vậy có một dạng chuẩn.

::: lemma lem:hsev-real-linear (Ánh xạ tuyến tính trên trường số thực) {lean="none: thư viện không có bổ đề này ở dạng này"}
Cho $L \colon \mathbb{C}^n \to \mathbb{C}$ là một ánh xạ tuyến tính trên $\mathbb{R}$. Có đúng một bộ số $a_j, b_j \in \mathbb{C}$ sao cho
$$ L(z) = \sum_{j=1}^n a_j z_j + \sum_{j=1}^n b_j \bar z_j \qquad \text{với mọi } z \in \mathbb{C}^n . $$ {#eq:hsev-normal-form}
Ánh xạ $L$ tuyến tính trên $\mathbb{C}$ khi và chỉ khi mọi $b_j$ đều bằng 0.
:::

::: proof
Ta có $L(z) = \sum_j \bigl( x_j L(e_j) + y_j L(i e_j) \bigr)$. Thay $x_j = \frac12 (z_j + \bar z_j)$ và $y_j = \frac{1}{2i} (z_j - \bar z_j)$. Ta được dạng cần tìm với
$$ a_j = \tfrac12 \bigl( L(e_j) - i L(i e_j) \bigr) , \qquad b_j = \tfrac12 \bigl( L(e_j) + i L(i e_j) \bigr) . $$ {#eq:hsev-coefficients}
Ngược lại, từ dạng này ta có $L(e_j) = a_j + b_j$ và $L(i e_j) = i a_j - i b_j$. Hai phương trình này chỉ có nghiệm @eq:hsev-coefficients, nên bộ số là duy nhất.

Nếu mọi $b_j$ đều bằng 0, thì $L$ tuyến tính trên $\mathbb{C}$. Nếu $L$ tuyến tính trên $\mathbb{C}$, thì $L(i e_j) = i L(e_j)$, và $b_j = \frac12 (L(e_j) - L(e_j)) = 0$.
:::

Bây giờ cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và cho $f \colon \Omega \to \mathbb{C}$ khả vi tại $a$ theo nghĩa thực. Đạo hàm $df_a$ của $f$ là một ánh xạ tuyến tính thực. Các hệ số của ánh xạ này có tên riêng:
$$ df_a = \sum_{j=1}^n \partial_j f(a) \, dz_j + \sum_{j=1}^n \bar\partial_j f(a) \, d\bar z_j , $$ {#eq:hsev-df}
trong đó $dz_j(v) = v_j$ và $d\bar z_j(v) = \bar v_j$. Theo @eq:hsev-coefficients,
$$ \partial_j f = \frac12 \left( \frac{\partial f}{\partial x_j} - i \frac{\partial f}{\partial y_j} \right) , \qquad \bar\partial_j f = \frac12 \left( \frac{\partial f}{\partial x_j} + i \frac{\partial f}{\partial y_j} \right) . $$ {#eq:hsev-wirtinger}
Đây là các đạo hàm Wirtinger của N5, @def:hol-wirtinger, mỗi biến có một cặp. Các đạo hàm này tuân theo quy tắc tích, vì các đạo hàm thực cũng vậy. Ngoài ra, $\overline{\partial_j f} = \bar\partial_j \bar f$ theo @eq:hsev-wirtinger. Nếu $f$ thuộc lớp $C^2$, thì mọi đạo hàm này giao hoán với nhau.

::: example ex:hsev-wirtinger (Đọc các đạo hàm từ công thức)
Cho $f(z, w) = z^2 \bar w + w \bar w$. Để tính $\partial_1$ và $\partial_2$, ta coi $\bar w$ là hằng số, và để tính $\bar\partial_2$, ta coi $z$ và $w$ là các hằng số:
$$ \partial_1 f = 2 z \bar w , \qquad \bar\partial_1 f = 0 , \qquad \partial_2 f = \bar w , \qquad \bar\partial_2 f = z^2 + w . $$
Cách làm này hợp lệ nhờ quy tắc tích và nhờ $\partial_j z_j = \bar\partial_j \bar z_j = 1$ và $\bar\partial_j z_j = \partial_j \bar z_j = 0$.
:::

::: check chk:hsev-space
1. Trong hình vẽ theo $\lvert z \rvert$ và $\lvert w \rvert$, những điểm nào của song đĩa $\Delta^2$ biểu diễn một đường tròn, và điểm nào biểu diễn một điểm duy nhất?
2. Với những bán kính $\delta$ nào thì $P(0, (\delta, \delta)) \subseteq B_2$?
3. Viết ánh xạ $L(z, w) = \operatorname{Re} z + i \operatorname{Im} w$ dưới dạng @eq:hsev-normal-form.
:::

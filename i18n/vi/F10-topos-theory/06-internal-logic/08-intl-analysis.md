---
title: "Ba định lý của giải tích"
source: content/F10-topos-theory/06-internal-logic/08-intl-analysis.md
source_hash: "affd2a4e"
translator: agent
reviewed_by: ""
---

Tính đúng đắn biến mỗi chứng minh trực giác về $R_D$ thành một định lý về các topos. Một chứng minh dùng luật bài trung có thể thất bại. Mục này thử ba định lý trong các bó, nơi $R_D$ là một bó các hàm liên tục và ta có thể thấy sự thất bại. Các chứng minh trực giác ở đây chỉ được viết cho các topos Grothendieck, vì chúng dùng các luật của $Q$ trong @lem:intl-rationals.

## Thứ tự và số học

Với $x = (\ell, u)$ và $y = (\ell', u')$ trong $R_D$, cho $x < y$ là công thức $\exists q \, (q \in u \wedge q \in \ell')$, tức là có một số hữu tỉ nằm giữa chúng. Cho $x \leq y$ là $\neg (y < x)$. Với $q \colon Q$, cho $\iota q$ là cặp $(\{ p \mid p < q \}, \{ r \mid q < r \})$.

::: lemma lem:intl-real-order (Các số hữu tỉ giữa các số thực) {lean="none: chương này không có liên kết với Lean"}
Trong một topos Grothendieck, cho $x = (\ell, u)$ là một biến có kiểu $R_D$. Các dãy suy diễn sau đây đúng.

1. $\iota q$ là một số thực: $\top \vdash_q \iota q \in R_D$.
2. $q \in \ell \dashv \vdash_{x, q} \iota q < x$ và $q \in u \dashv \vdash_{x, q} x < \iota q$.
3. $p \in \ell \wedge q \in u \vdash_{x, p, q} p < q$.
4. $x < y \wedge y < z \vdash_{x, y, z} x < z$ và $x < x \vdash_x \bot$.
:::

::: proof
1. Bốn công thức cho $\iota q$ là các luật của số hữu tỉ. Với $\exists p \, (p < q)$ và $\exists r \, (q < r)$, với $p < q \dashv \vdash \exists r \, (p < r \wedge r < q)$ và dạng đối xứng của nó, với $p < q \wedge q < p \vdash \bot$, và với $p < r \vdash p < q \vee q < r$, hãy dùng @lem:intl-rationals.
2. $\iota q < x$ là công thức $\exists p \, (q < p \wedge p \in \ell)$. Theo điều kiện không có đầu mút, nó tương đương với $q \in \ell$. Khẳng định thứ hai là điều tương tự cho $u$.
3. Theo @lem:intl-rationals, $p < q$ hoặc $p = q$ hoặc $q < p$. Nếu $p = q$, thì $p \in \ell \wedge p \in u$, điều mà điều kiện rời nhau loại trừ. Nếu $q < p$, thì điều kiện không có đầu mút cho $q \in \ell$, và điều kiện rời nhau loại trừ $q \in \ell \wedge q \in u$. Vậy $p < q$.
4. Cho $q$ nằm giữa $x$ và $y$, và cho $r$ nằm giữa $y = (\ell', u')$ và $z$. Khi đó $q \in \ell'$ và $r \in u'$, nên $q < r$ theo phần 3. Vì $r$ thuộc phần dưới của $z$, nên $q$ cũng vậy. Vậy $q$ nằm giữa $x$ và $z$. Công thức $x < x$ là $\exists q \, (q \in u \wedge q \in \ell)$, điều mà điều kiện rời nhau loại trừ.

Mỗi bước là một quy tắc của @def:intl-deduction, nên @thm:intl-soundness áp dụng được.
:::

Từ đây ta viết $q$ thay cho $\iota q$ khi kiểu đã rõ. Luật tiếp theo của thứ tự cần điều kiện định vị.

::: lemma lem:intl-cotransitive (So sánh với một số thứ ba) {lean="none: chương này không có liên kết với Lean"}
Trong mọi topos Grothendieck, dãy suy diễn $x < y \vdash_{x, y, z \colon R_D} x < z \vee z < y$ đúng.
:::

::: proof
Cho $x = (\ell, u)$, $y = (\ell', u')$ và $z = (\ell'', u'')$. Từ $x < y$ ta được $q$ với $q \in u$ và $q \in \ell'$. Theo điều kiện không có đầu mút, có $q_1 < q < q_2$ với $q_1 \in u$ và $q_2 \in \ell'$. Khi đó $q_1 < q_2$ theo @lem:intl-rationals, và điều kiện định vị của $z$ cho $q_1 \in \ell''$ hoặc $q_2 \in u''$. Trong trường hợp thứ nhất, $q_1$ nằm giữa $x$ và $z$, nên $x < z$. Trong trường hợp thứ hai, $q_2$ nằm giữa $z$ và $y$, nên $z < y$. Mỗi bước là một quy tắc của @def:intl-deduction, nên @thm:intl-soundness áp dụng được.
:::

Ta chỉ dùng tổng và tích trong $\mathsf{Sh}(X)$, nơi ta tính được chúng. Cho $f$ và $g$ là các hàm của $x$ và $y$ tại một giai đoạn $V$. Các quy tắc trong chứng minh của @thm:intl-dedekind-reals cho
$$ [x < y] = \bigcup_q \{ f < q \} \cap \{ q < g \} = \{ f < g \} . $$
Vậy $x \leq y$ đúng tại $V$ khi và chỉ khi $f \leq g$ trên $V$. Các tổng được tính theo từng điểm, theo @ex:intl-sum-of-cuts. Với tích $x y$, cho phần dưới là tập các $q$ mà có $p \in \ell$, $r \in u$, $p' \in \ell'$ và $r' \in u'$ với
$$ q < p p' , \qquad q < p r' , \qquad q < r p' , \qquad q < r r' . $$
Phần trên có $>$ ở chỗ của $<$. Tại $V$, phần dưới tại $q$ là hợp của các tập mở $\{ p < f < r \} \cap \{ p' < g < r' \}$ lấy trên các hằng thỏa mãn bốn bất đẳng thức này. Trên một tập như vậy, $f g$ không nhỏ hơn tích nhỏ nhất trong bốn tích, vì hàm $(s, t) \mapsto s t$ trên một hình chữ nhật đạt giá trị nhỏ nhất tại một đỉnh. Vậy $f g > q$ ở đó. Ngược lại, cho $f(t) g(t) > q$. Vì phép nhân liên tục và $\mathbb{Q}$ trù mật, một hình chữ nhật hữu tỉ nhỏ quanh $(f(t), g(t))$ có cả bốn tích lớn hơn $q$. Vậy phần dưới tại $q$ là $\{ f g > q \}$, và tích của các lát cắt là tích theo từng điểm của các hàm.

## Định lý giá trị trung gian không đúng

Chứng minh thông thường của định lý giá trị trung gian lấy cận trên đúng của các điểm mà tại đó $f$ âm, và nó dùng luật bài trung để so sánh giá trị tại đó với $0$. Trong các bó trên mặt phẳng, ngay cả một đa thức bậc ba có hệ số biến thiên cũng không có nghiệm nào biến thiên liên tục.

::: proposition prop:intl-ivt (Một đa thức bậc ba không có nghiệm trong các bó trên mặt phẳng) {lean="none: chương này không có liên kết với Lean"}
Trong $\mathsf{Sh}(\mathbb{R}^2)$, cho $\theta$ là câu
$$ \forall a \, \forall b \, \big( {-1} < a < 1 \wedge {-1} < b < 1 \Rightarrow \exists y \, ( -2 \leq y \leq 2 \wedge y^3 + a y + b = 0 ) \big) , $$
với mọi biến có kiểu $R_D$. Giả thiết của nó cho $p(-2) < 0 < p(2)$ với $p(y) = y^3 + a y + b$. Nhưng $\theta$ không đúng tại tập mở khác rỗng nào, và do đó $\neg \theta$ là hằng đúng.
:::

::: proof
*Kế hoạch.* Với $a$ và $b$ là hai tọa độ, ta chỉ ra rằng gần gốc tọa độ không có nghiệm liên tục nào. Trên một đường cong tham số, một nghiệm liên tục sẽ phải nhảy.

*Giả thiết.* Các cận của $a$ và $b$ cho $p(-2) = -8 - 2a + b < -5$ và $p(2) = 8 + 2a + b > 5$.

*Không có nghiệm gần gốc tọa độ.* Cho $a$ và $b$ là các hàm tọa độ trên hình vuông mở $W = (-1, 1)^2$. Theo @thm:intl-dedekind-reals, chúng là các phần tử của $R_D(W)$. Giả sử kết luận đúng tại một tập mở $G \subseteq W$ với $(0, 0) \in G$. Theo phần 4 của @cor:intl-site-forcing, có một tập mở $G' \ni (0, 0)$ mang một hàm liên tục $y$ với $y^3 + a y + b = 0$ trên $G'$. Chọn $\delta > 0$ sao cho đĩa bán kính $\delta$ tâm tại gốc tọa độ nằm trong $G'$, và chọn $t \in (0, 1)$ với $9 t^4 + 9 t^6 < \delta^2$. Với $\beta \in [-3, 3]$, điểm $(-3 t^2, \beta t^3)$ nằm trong đĩa. Đặt $v(\beta) = y(-3 t^2, \beta t^3) / t$. Khi đó $v$ liên tục, và chia phương trình cho $t^3$ ta được
$$ g(v(\beta)) = \beta , \qquad g(v) = 3 v - v^3 . $$
Hàm $g$ giảm trên $(-\infty, -1]$, tăng trên $[-1, 1]$ và giảm trên $[1, \infty)$. Ngoài ra $g(-2) = g(1) = 2$ và $g(-1) = g(2) = -2$. Vậy với $\beta < -2$, nghiệm duy nhất của $g(v) = \beta$ lớn hơn $2$, và với $\beta > 2$, nghiệm duy nhất nhỏ hơn $-2$.

Cho $\beta^*$ là $\beta \in [-3, 3]$ lớn nhất có $v(\beta) \geq 1$. Nó tồn tại, vì tập này đóng và chứa $-3$. Vì $v(3) < -2$, ta có $\beta^* < 3$, và $v(\beta) < 1$ với $\beta > \beta^*$. Theo tính liên tục, $v(\beta^*) = 1$, nên $\beta^* = g(1) = 2$. Nhưng $v(\beta) < -2$ với $\beta > 2$, nên tính liên tục tại $\beta^* = 2$ bị vi phạm. Vậy kết luận không đúng tại tập mở nào chứa gốc tọa độ.

*Mỗi tập mở khác rỗng.* Cho $V \neq \varnothing$ là một tập mở, và cho $(a_0, b_0) \in V$. Các hàm $a - a_0$ và $b - b_0$ thỏa mãn giả thiết trên một lân cận mở $V' \subseteq V$ của $(a_0, b_0)$. Lập luận ở trên, chuyển đến $(a_0, b_0)$, chỉ ra rằng kết luận không đúng tại tập con mở nào của $V'$ chứa $(a_0, b_0)$. Vậy phép kéo theo trong $\theta$ không đúng tại $V'$ với các phần tử này, và $\theta$ không đúng tại $V$. Theo phần 1 và phần 3 của @cor:intl-site-forcing, $\neg \theta$ đúng tại $\mathbb{R}^2$.
:::

@fig:intl-ivt vẽ các nghiệm trên mặt cắt dùng trong chứng minh. Ở phần giữa của mặt cắt có ba nghiệm, và một cách chọn liên tục phải rời nhánh trên, điều mà nó không làm được.

::: figure fig:intl-ivt {fig=f10-intl-ivt width=0.9}
Đường cong $3 v - v^3 = \beta$ trong mặt phẳng với các tọa độ $\beta$ và $v$, với $\beta \in [-3, 3]$. Với $\beta < -2$, nghiệm duy nhất nằm trên nhánh trên, và với $\beta > 2$, nghiệm duy nhất nằm trên nhánh dưới. Một nghiệm liên tục sẽ phải nhảy tại $\beta = 2$. Chương trình lấy mẫu đường cong, tìm ba nhánh, và kiểm tra các giá trị $g(1) = 2$ và $g(2) = -2$.
:::

## Định lý xấp xỉ vẫn đúng

Một dạng yếu hơn có chứng minh trực giác. Ở đây $f \colon R_D \to R_D$ là một mũi tên, và các chữ cái $\delta$, $\varepsilon$, $p$ và $r$ có kiểu $Q$. Với $x = (\ell, u)$ và $x' = (\ell', u')$, cho $x \approx_\delta x'$ là công thức
$$ \exists p \, \exists r \, ( r - p < \delta \wedge p \in \ell \wedge p \in \ell' \wedge r \in u \wedge r \in u' ) , $$
tức là $x$ và $x'$ nằm trong cùng một khoảng hữu tỉ có độ dài nhỏ hơn $\delta$. Trong $\mathsf{Set}$, công thức này nói rằng $\lvert x - x' \rvert < \delta$, và nó không cần phép trừ trong $R_D$.

::: proposition prop:intl-approximate-ivt (Giá trị trung gian xấp xỉ) {lean="none: chương này không có liên kết với Lean"}
Trong một topos Grothendieck, cho $f \colon R_D \to R_D$ thỏa mãn $f(0) < 0 < f(1)$ và tính liên tục đều
$$ \forall \varepsilon > 0 \; \exists \delta > 0 \; \forall x \, \forall x' \, ( x \approx_\delta x' \Rightarrow f(x) \approx_\varepsilon f(x') ) . $$
Khi đó $\forall \varepsilon > 0 \; \exists x \, ( 0 \leq x \leq 1 \wedge {-\varepsilon} < f(x) < \varepsilon )$ là hằng đúng.
:::

::: proof
*Kế hoạch.* Ta chia khoảng từ $0$ đến $1$ thành các bước ngắn. Bằng quy nạp, hoặc $f$ luôn nhỏ hơn $\varepsilon / 2$ tại mọi điểm chia, hoặc có một bước đi từ một giá trị nhỏ hơn $\varepsilon / 2$ đến một giá trị lớn hơn $0$.

*Phép quy nạp.* Ta lập luận trong ngôn ngữ. Với $k, n \colon N$, cho $x_k = \iota(k / (n + 1))$. Cho $P(m)$ là công thức
$$ \forall k \, ( k \leq m \Rightarrow f(x_k) < \varepsilon / 2 ) \, \vee \, \exists k \, ( k + 1 \leq m \wedge f(x_k) < \varepsilon / 2 \wedge 0 < f(x_{k + 1}) ) $$
theo các biến $m$, $n$ và $\varepsilon$. Cho $S \rightarrowtail N$ là nghĩa của $\forall \varepsilon \, \forall n \, (0 < \varepsilon \Rightarrow P(m))$ trong ngữ cảnh $m \colon N$. Ta chỉ ra rằng $S$ chứa $0$ và đóng đối với phép lấy phần tử kế tiếp. Các luật của $N$ và $Q$ mà ta dùng đến từ @lem:intl-rationals. Ở đây $k + 1$ và $k \leq m$ là ảnh qua $L$ của phép cộng và thứ tự của $\mathbb{N}$. Theo @prop:etop-nno-grothendieck, cái thứ nhất là phép cộng của Chương 5. Thứ tự $\leq_N$ của Chương 5 là ảnh của $(k, m) \mapsto (m, k + m)$, và $L$ bảo toàn các ảnh. Vậy $\leq_N$ là $L({\leq})$.

$P(0)$ đúng: $k \leq 0$ cho $k = 0$, và $f(x_0) < 0 < \varepsilon / 2$. Giả sử $P(m)$. Theo @lem:intl-cotransitive cho $0 < \varepsilon / 2$, ta có $f(x_{m + 1}) < \varepsilon / 2$ hoặc $0 < f(x_{m + 1})$. Nếu vế thứ hai của $P(m)$ đúng, thì nó đúng cho $m + 1$ với cùng $k$. Cho vế thứ nhất của $P(m)$ đúng. Nếu $f(x_{m + 1}) < \varepsilon / 2$, thì vế thứ nhất đúng cho $m + 1$, vì $k \leq m + 1$ cho $k \leq m$ hoặc $k = m + 1$. Nếu $0 < f(x_{m + 1})$, thì vế thứ hai đúng cho $m + 1$ với $k = m$. Vậy $S = N$ theo phần 1 của @prop:etop-induction.

*Kết thúc.* Cho $\varepsilon > 0$. Lấy $\delta > 0$ ứng với $\varepsilon / 2$, và lấy $n$ với $1 / (n + 1) < \delta$. Khi đó $P(n + 1)$ đúng.

Nếu vế thứ nhất của nó đúng, lấy $x = x_{n + 1} = 1$. Khi đó $0 < f(1) < \varepsilon / 2$, nên $-\varepsilon < f(x) < \varepsilon$ theo phần 4 của @lem:intl-real-order.

Nếu vế thứ hai của nó đúng, lấy $x = x_{k + 1}$. Vì $1 / (n + 1) < \delta$, có các số hữu tỉ $a < k / (n + 1)$ và $b > (k + 1) / (n + 1)$ với $b - a < \delta$. Vậy $x_k \approx_\delta x_{k + 1}$, và do đó $f(x_k) \approx_{\varepsilon / 2} f(x_{k + 1})$. Cho $p$ và $r$ là các số hữu tỉ của công thức cuối. Khi đó $p < f(x_k) < \varepsilon / 2$, nên $p < \varepsilon / 2$ theo phần 3 của @lem:intl-real-order, và $r < p + \varepsilon / 2 < \varepsilon$. Vậy $f(x_{k + 1}) < r < \varepsilon$ và $-\varepsilon < 0 < f(x_{k + 1})$. Vì $0 \leq (k + 1) / (n + 1) \leq 1$ trong $Q$, ta cũng có $0 \leq x \leq 1$.

Mỗi bước là trực giác, nên @thm:intl-soundness áp dụng được.
:::

Với đa thức bậc ba của @prop:intl-ivt, sự tương phản là rõ ràng. Trên một đĩa nhỏ tâm tại gốc tọa độ, $y = 0$ là một nghiệm xấp xỉ, vì ở đó $p(0) = b$ nằm giữa $-\varepsilon$ và $\varepsilon$. Một nghiệm chính xác phải biến thiên liên tục, và nó không thể làm vậy.

## Ba dạng của tiên đề trường

Theo @thm:intl-dedekind-reals, vành $C_{\mathbb{R}}$ của Mục 6.1 là $R_D$ của $\mathsf{Sh}(\mathbb{R})$. Vậy Mục 6.1 đã tính ba dạng của tiên đề trường cho $R_D$. Các dạng “$x = 0 \vee \mathrm{inv}(x)$” và “$\neg (x = 0) \Rightarrow \mathrm{inv}(x)$” không đúng, còn “$\neg \mathrm{inv}(x) \Rightarrow x = 0$” đúng.

Chứng minh của dạng thứ ba chia thành hai bước, và bước thứ hai có một chứng minh trực giác trong mọi topos Grothendieck:
$$ \neg (x < 0) \wedge \neg (0 < x) \vdash_{x \colon R_D} x = 0 . $$
Cho $x = (\ell, u)$ và $q < 0$. Chọn một số hữu tỉ $r$ với $q < r < 0$. Khi đó điều kiện định vị cho $q \in \ell$ hoặc $r \in u$, và $r \in u$ sẽ cho $x < 0$. Vậy $q \in \ell$. Nếu $q \in \ell$ và $q \geq 0$, thì điều kiện không có đầu mút cho một $r > q$ trong $\ell$, và khi đó $0 < x$. Vì với mỗi $q$ ta có $q < 0$ hoặc $q \geq 0$, nên $\ell = \{ q \mid q < 0 \}$. Theo cùng cách đó $u = \{ r \mid 0 < r \}$, và @prop:intl-comprehension cho $x = 0$.

Bước thứ nhất là: $x < 0$ hoặc $0 < x$ cho một nghịch đảo của $x$. Trong $\mathsf{Sh}(X)$, nghịch đảo là hàm $1 / f$ trên $\{ f \neq 0 \}$. Với các topos khác, người ta viết lát cắt của $1 / x$ bằng một công thức, và ở đây ta không kiểm tra điều đó [@johnstone2002].

::: pitfall
Một phản ví dụ trong một topos không phải là một phản ví dụ trong các tập hợp. Câu $\theta$ của @prop:intl-ivt là đúng trong $\mathsf{Set}$, theo chứng minh thông thường. Việc nó không đúng trong $\mathsf{Sh}(\mathbb{R}^2)$ chỉ cho thấy rằng không tồn tại chứng minh trực giác nào cho nó.
:::

::: check chk:intl-analysis
1. Trong $\mathsf{Sh}(\mathbb{R})$, tìm $[x < y]$ với $f(t) = t$ và $g(t) = t^2$.
2. Trong chứng minh của @prop:intl-ivt, vì sao tập các $\beta$ có $v(\beta) \geq 1$ chứa $-3$?
3. Bước nào của chứng minh thông thường của định lý giá trị trung gian dùng luật bài trung?
:::

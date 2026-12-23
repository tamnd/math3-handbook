---
title: "Giữa các giá trị tới hạn"
source: content/G9-differential-topology/06-morse-theory/04-mrse-regular.md
source_hash: "6b1f9e79"
translator: agent
reviewed_by: ""
---

Nếu mực nước dâng lên mà không đi qua điểm tới hạn nào thì không có gì thay đổi. Chứng minh đẩy phần ở dưới lên dọc theo một trường vectơ mà theo đó $f$ tăng. Cũng trường này cho hai đĩa tại mỗi điểm tới hạn, và các chương sau thường xuyên dùng hai đĩa ấy.

## Các trường hướng lên trên

::: definition def:mrse-gradient-like (Trường vectơ kiểu gradient) {lean="none: Mathlib không có hàm Morse"}
Cho $f$ là một hàm Morse trên một đa tạp $X$. Một **trường vectơ kiểu gradient** của $f$ là một trường vectơ trơn $\xi$ trên $X$ có hai tính chất sau.

1. $\xi f > 0$ tại mỗi điểm không tới hạn.
2. Tại mỗi điểm tới hạn có một bản đồ Morse @eq:mrse-normal-form mà trong đó $\xi = (-x_1, \dots, -x_\lambda, x_{\lambda+1}, \dots, x_n)$ ở gần gốc tọa độ.
:::

Trong bản đồ của tính chất 2, gradient của $f$ theo mêtric Euclid là $2\xi$. Gradient theo một mêtric Riemann bất kỳ cũng có tính chất 1. Tính chất 2 là để cho tiện: nhờ nó ta biết chính xác dòng ở gần một điểm tới hạn. Ta ký hiệu dòng của $\xi$ là $\theta_t$. Ở gần một điểm tới hạn, gọi $\mathbf{x} \in \mathbb{R}^\lambda$ là $\lambda$ tọa độ đầu tiên và $\mathbf{y} \in \mathbb{R}^{n-\lambda}$ là các tọa độ còn lại. Khi đó
$$ \theta_t(\mathbf{x}, \mathbf{y}) = (e^{-t}\mathbf{x}, e^t \mathbf{y}) , \qquad f = c - |\mathbf{x}|^2 + |\mathbf{y}|^2 , \qquad \xi f = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2 . $$ {#eq:mrse-local-flow}

::: lemma lem:mrse-gradient-like (Trường kiểu gradient tồn tại) {lean="none: Mathlib không có hàm Morse"}
Mỗi hàm Morse $f$ trên $X$ với hữu hạn điểm tới hạn đều có một trường vectơ kiểu gradient.
:::

::: proof
Tại mỗi điểm tới hạn $p_i$, lấy một bản đồ Morse với miền $U_i$, và trong đó lấy một quả cầu đóng $B_i$ quanh $p_i$. Chọn các $U_i$ đủ nhỏ để chúng rời nhau. Trên $U_i$, gọi $\xi_i$ là trường của tính chất 2. Mỗi điểm không tới hạn $q$ có một lân cận mở $O_q$ không gặp $B_i$ nào, cùng với một trường $\xi_q$ trên $O_q$ sao cho $\xi_q f > 0$. Để có trường này, lấy một bản đồ mà trong đó một đạo hàm riêng nào đó của $f$ tại $q$ khác $0$, và lấy trường tọa độ tương ứng với dấu thích hợp. Cách này cũng dùng được tại các điểm biên. Gọi $\xi$ là tổng của các trường này với trọng số là một phân hoạch đơn vị ứng với phủ gồm tất cả các $U_i$ và $O_q$. Trên $B_i$ chỉ có một trọng số khác $0$, nên $\xi = \xi_i$ ở đó. Tại một điểm không tới hạn, $\xi f$ là một tổng của các số hạng không âm, và một trong các số hạng này dương.
:::

Nếu $f$ không đổi trên mỗi thành phần của $\partial X$ thì $\xi$ không tiếp xúc với biên tại điểm nào, vì $\xi f > 0$ ở đó. Vậy với các hàm của @cor:mrse-cobordism, trường này hướng vào trong dọc theo $V$ và hướng ra ngoài dọc theo $V'$.

## Cấu trúc tích

Với một hàm $f$ trên $X$, ta ký hiệu $X_a$ là tập $\{ f \leq a \}$. Nếu $a$ là một giá trị chính quy, ta gọi tập này là một **đa tạp mức dưới**: khi $\partial X = \emptyset$, theo @prop:msrd-sublevel nó là một đa tạp với biên $f^{-1}(a)$.

::: theorem thm:mrse-regular-interval (Không có giá trị tới hạn, không có thay đổi) {lean="none: Mathlib không có phép biến dạng các tập mức dưới bằng một dòng"}
Cho $f \colon X \to \mathbb{R}$ là một hàm trơn và cho $a < b$. Giả sử $W = f^{-1}([a, b])$ compact và không chứa điểm tới hạn nào của $f$.

1. Giả sử $\partial X = \emptyset$, hoặc $\partial X \cap W$ là một hợp của các thành phần của $\partial X$. Trong trường hợp thứ hai, giả sử mỗi thành phần này có một trong hai tính chất: $f = a$ trên nó và $f \geq a$ ở gần nó, hoặc $f = b$ trên nó và $f \leq b$ ở gần nó. Khi đó có một vi phôi $\Phi \colon f^{-1}(a) \times [a, b] \to W$ với $\Phi(q, a) = q$ và $f(\Phi(q, t)) = t$, và $X_a$ là một [[deformation-retraction|co rút biến dạng]] của $X_b$.
2. Cho $U$ là một lân cận của $W$ với $U \cap \partial X = \emptyset$. Khi đó có một vi phôi của $X$ biến $X_a$ thành $X_b$ và là ánh xạ đồng nhất bên ngoài $U$.

Nếu $\xi$ là một trường kiểu gradient của $f$ thì ta có thể chọn $\Phi$ sao cho các đường cong $t \mapsto \Phi(q, t)$ chạy dọc theo các đường dòng của $\xi$.
:::

::: proof
Cho $\xi$ là một trường kiểu gradient, hoặc một trường bất kỳ với $\xi f > 0$ trên $W$, chẳng hạn một gradient. Trên một lân cận của $W$ ta có $\xi f > 0$, và ở đó ta đặt $\eta = \xi/(\xi f)$. Khi đó $\eta f = 1$: dọc theo $\eta$, giá trị của $f$ tăng với tốc độ $1$.

*Phần 1 khi $\partial X \cap W = \emptyset$.* Lấy một hàm trơn $\beta \colon X \to [0, 1]$ với $\beta = 1$ trên một lân cận của $W$, có giá compact, nằm trong lân cận vừa nói ở trên và nằm trong $X \setminus \partial X$. Trường $\beta\eta$, mở rộng bằng $0$, có giá compact trong $X \setminus \partial X$. Vậy trường này đầy đủ (@thm:vff-compact-complete). Gọi $\sigma_t$ là dòng của nó. Khi một đường cong còn ở trong $W$, giá trị của $f$ tăng với tốc độ $1$. Vậy đường cong đi từ $q \in f^{-1}(a)$ ở lại trong $W$ khi $0 \leq t \leq b - a$, và theo chiều ngược lại, đường cong đi từ $p \in W$ đến mức $a$ sau thời gian $f(p) - a$. Do đó
$$ \Phi(q, t) = \sigma_{t-a}(q) , \qquad \Phi^{-1}(p) = \bigl( \sigma_{a - f(p)}(p), f(p) \bigr) $$ {#eq:mrse-phi}
là hai ánh xạ trơn ngược của nhau.

*Phần 1 khi có biên.* Tập $W$ là một đa tạp compact với biên $f^{-1}(a) \sqcup f^{-1}(b)$. Ở gần một điểm trên biên của $X$, đây chính là giả thiết. Ở gần các điểm khác, đây là lập luận của @prop:msrd-sublevel. Cho $D$ là đa tạp nhân đôi của $W$ (@def:tubn-double), một đa tạp đóng chứa $W$ như một đa tạp con có biên. Dùng các bản đồ và một phân hoạch đơn vị, ta mở rộng $f|_W$ và $\eta|_W$ thành một hàm trơn và một trường trơn trên $D$. Trường này đầy đủ. Tại một điểm của $f^{-1}(a)$ ta có $df \neq 0$, và $f \geq a$ trên $W$. Vậy ở gần điểm này, $W$ là tập $f \geq a$ trong $D$. Một đường cong của $\eta$ xuất phát từ điểm này có $f' = 1$ lúc xuất phát, nên nó đi vào $W$. Trong $W$ giá trị của $f$ tăng với tốc độ $1$, nên đường cong ở lại trong $W$ cho đến khi nó tới mức $b$. Theo chiều ngược lại, điều tương tự đúng với $b$ và $a$ đổi chỗ cho nhau. Vậy @eq:mrse-phi lại cho vi phôi cần tìm.

*Phép co rút.* Đặt $r_s(p) = p$ với $p \in X_a$ và $r_s(\Phi(q, t)) = \Phi(q, (1 - s)t + sa)$. Hai công thức này trùng nhau trên $f^{-1}(a)$, và $X_a$ cùng với $W$ là hai tập đóng. Vậy $r_s$ liên tục. Nó là ánh xạ đồng nhất khi $s = 0$, nó giữ cố định $X_a$, và $r_1$ biến $X_b$ vào $X_a$.

*Phần 2.* Chọn $\beta$ như trước, với giá cũng nằm trong $U$. Dọc theo dòng $\sigma_t$ của $\beta\eta$, giá trị của $f$ tăng với một tốc độ trong $[0, 1]$. Vậy $\sigma_{b-a}$ biến $X_a$ vào $X_b$. Theo chiều ngược lại, tại một điểm của $W$ giá trị của $f$ giảm với tốc độ $1$ cho đến khi điểm này ở trên mức $a$, và sau đó $f$ không tăng. Vậy $\sigma_{a-b}$ biến $X_b$ vào $X_a$. Do đó $\sigma_{b-a}(X_a) = X_b$.
:::

Tính compact của $W$ là cần thiết. Hãy bỏ đi một điểm $q$ của một mức nằm giữa $a$ và $b$. Vẫn không có điểm tới hạn nào, nhưng đường dòng kết thúc tại $q$ không đi tới mức $b$. @fig:mrse-flow (a) cho thấy $W$ cùng với các đường dòng của nó.

::: figure fig:mrse-flow {fig=g9-mrse-flow width=0.95}
Các đường dòng của một trường kiểu gradient trên mặt xuyến. (a) Giữa hai điểm yên ngựa không có giá trị tới hạn nào trong $[a, b]$, và các đường dòng cho cấu trúc tích. (b) Một bản đồ Morse tại một điểm yên ngựa $p$, cùng với đĩa đi xuống, ở đây là một đoạn thẳng có hai đầu mút trên mức $a$, và đĩa đi lên, có hai đầu mút trên mức $b$.
:::

::: example ex:mrse-cobordism-product (Một cobordism không có điểm tới hạn)
Cho $X$ là một đa tạp compact với $\partial X = V \sqcup V'$, và giả sử hàm $f$ của @cor:mrse-cobordism không có điểm tới hạn. Khi đó $W = X$ với $a = 0$ và $b = 1$, và $X$ vi phôi với $V \times [0, 1]$. Nói riêng, $V \cong V'$. Vậy để chứng tỏ rằng một đa tạp là một tích, chỉ cần loại bỏ các điểm tới hạn của một hàm. Chương 9 làm điều này.
:::

## Hai đĩa của một điểm tới hạn

::: definition def:mrse-discs (Đĩa đi xuống và đĩa đi lên) {lean="none: Mathlib không có hàm Morse"}
Cho $f$ là một hàm Morse trên $X$ với một trường kiểu gradient $\xi$, và cho $p$ là một điểm tới hạn với giá trị $c$. Lấy $a < c < b$ sao cho $f^{-1}([a, b])$ compact, không gặp $\partial X$ hoặc chỉ gặp $\partial X$ như trong phần 1 của @thm:mrse-regular-interval, và mọi điểm tới hạn trong tập này đều nằm trên mức $c$.

- **Đĩa đi xuống** $D_-(p)$ đến mức $a$ là tập gồm $p$ và mọi $q \in f^{-1}([a, c])$ với $\theta_t(q) \to p$ khi $t \to \infty$.
- **Đĩa đi lên** $D_+(p)$ đến mức $b$ là tập gồm $p$ và mọi $q \in f^{-1}([c, b])$ với $\theta_t(q) \to p$ khi $t \to -\infty$.
:::

::: proposition prop:mrse-discs (Các đĩa này đúng là đĩa) {lean="none: Mathlib không có hàm Morse"}
Giả sử $p$ có chỉ số $\lambda$ và đặt $n = \dim X$.

1. $D_-(p)$ là ảnh của một phép nhúng trơn $D^\lambda \to X$ biến tâm thành $p$ và biến $S^{\lambda-1}$ thành một mặt cầu nhúng $S_-(p)$ trong $f^{-1}(a)$. Chỉ các điểm của $S_-(p)$ nằm trên mức $a$. Tương tự, $D_+(p)$ là một đĩa nhúng có số chiều $n - \lambda$, và mặt cầu biên $S_+(p)$ của nó nằm trong $f^{-1}(b)$.
2. Hai đĩa chỉ gặp nhau tại $p$, và tại đó chúng hoành với nhau. Dạng Hesse xác định âm trên $T_pD_-(p)$ và xác định dương trên $T_pD_+(p)$.
3. Các đĩa cùng loại ứng với các điểm tới hạn khác nhau trên mức $c$ thì rời nhau.
:::

::: proof
Lấy một bản đồ Morse tại $p$ như trong @eq:mrse-local-flow, và lấy $\varepsilon > 0$ sao cho bản đồ này chứa quả cầu $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 2\varepsilon$ và $c - \varepsilon > a$. Một đường dòng tiến tới $p$ khi $t \to \infty$ nằm trong quả cầu này kể từ một thời điểm nào đó. Theo @eq:mrse-local-flow, đường dòng có $\mathbf{y} = \mathbf{0}$ ở đó. Vậy trong phần $f \geq c - \varepsilon$, đĩa đi xuống là tập $\{ \mathbf{y} = \mathbf{0}, |\mathbf{x}|^2 \leq \varepsilon \}$, và mọi điểm còn lại của đĩa nằm trên các đường dòng đi qua mặt cầu $|\mathbf{x}|^2 = \varepsilon$.

Bây giờ ta đi theo các đường này xuống dưới. Với một vectơ đơn vị $u \in \mathbb{R}^\lambda$ và $0 < s \leq \sqrt{c - a}$, gọi $\Psi(su)$ là điểm có giá trị $c - s^2$ trên đường dòng đi qua $(\sqrt{\varepsilon}\, u, \mathbf{0})$, và đặt $\Psi(\mathbf{0}) = p$. Khi $s^2 \leq \varepsilon$, đây là điểm $(su, \mathbf{0})$ của bản đồ, nên $\Psi$ là một phép nhúng trơn ở gần tâm. Khi $s^2 > \varepsilon/2$, ta có $\Psi(su) = \Phi\bigl(\Sigma(u), c - s^2\bigr)$, trong đó $\Phi$ là vi phôi của @thm:mrse-regular-interval với các mức từ $a$ đến $c - \varepsilon/2$, dọc theo các đường dòng của $\xi$. Ở đây $\Sigma(u) \in f^{-1}(a)$ là điểm nằm dưới $(\sqrt{\varepsilon}\, u, \mathbf{0})$. Ánh xạ $\Sigma$ là một phép nhúng mặt cầu, vì phép di chuyển dọc theo các đường dòng từ một mức xuống một mức thấp hơn là một vi phôi. Vậy $\Psi$ là một phép dìm đơn ánh của một đĩa compact, nên nó là một phép nhúng. Ảnh của nó là $D_-(p)$. Với $D_+(p)$, thay $f$ bằng $-f$ và $\xi$ bằng $-\xi$.

Trên $D_-(p)$ ta có $f \leq c$ và trên $D_+(p)$ ta có $f \geq c$, và trong mỗi trường hợp dấu bằng chỉ xảy ra tại $p$. Vậy phần 2 được đọc ra từ bản đồ: hai không gian tiếp xúc tại $p$ là hai không gian $\mathbf{y} = \mathbf{0}$ và $\mathbf{x} = \mathbf{0}$. Một đường dòng có nhiều nhất một giới hạn khi $t \to \infty$, và từ đó ta được phần 3.
:::

Với một điểm tới hạn chỉ số $0$, đĩa đi xuống là điểm $p$, và $S_-(p)$ rỗng. Với chỉ số $n$, đĩa đi xuống là một lân cận của $p$. @fig:mrse-flow (b) cho thấy trường hợp $n = 2$, $\lambda = 1$. Chương 7 làm dày đĩa đi xuống, và Chương 9 dời $S_-(p)$ trong mức cho đến khi nó gặp mặt cầu đi lên của một điểm tới hạn khác tại đúng một điểm.

## Hai điểm tới hạn

::: theorem thm:mrse-reeb (Định lý mặt cầu Reeb) {lean="none: Mathlib không có hàm Morse"}
Cho $M$ là một đa tạp đóng có số chiều $n$ và có một hàm Morse với đúng hai điểm tới hạn. Khi đó $M$ đồng phôi với $S^n$.
:::

Đây là **định lý mặt cầu Reeb**.

::: proof
Với $n = 0$, đa tạp $M$ gồm hai điểm, và $S^0$ cũng vậy. Giả sử $n \geq 1$. Khi đó $f$ không phải là hàm hằng, nên hai điểm tới hạn là một điểm cực tiểu $p$ và một điểm cực đại $q$, với $f(p) = a$ và $f(q) = b$. Chỉ số của chúng lần lượt là $0$ và $n$.

Trong một bản đồ Morse tại $p$ ta có $f = a + |\mathbf{y}|^2$. Phần bù của miền bản đồ compact, và $f > a$ trên phần bù này. Vậy khi $\varepsilon > 0$ nhỏ, tập $M_{a+\varepsilon}$ nằm trong bản đồ, và nó là đĩa $|\mathbf{y}|^2 \leq \varepsilon$. Tương tự, $\{ f \geq b - \varepsilon \}$ là một đĩa $D_2$. Theo @thm:mrse-regular-interval, tập $D_1 = M_{b-\varepsilon}$ vi phôi với $M_{a+\varepsilon}$, nên nó cũng là một đĩa. Do đó $M = D_1 \cup D_2$, và hai đĩa (@fig:mrse-reeb) gặp nhau đúng ở biên chung $f^{-1}(b - \varepsilon)$ của chúng.

Cho $g_1 \colon D_1 \to D^n$ và $g_2 \colon D_2 \to D^n$ là hai vi phôi. Ánh xạ $h = g_1 \circ g_2^{-1}$ trên $S^{n-1}$ là một vi phôi của $S^{n-1}$. Mở rộng nó ra hình nón: đặt $H(tu) = t\,h(u)$ với $u \in S^{n-1}$ và $0 \leq t \leq 1$. Đây là một phép đồng phôi của $D^n$. Khi đó $g_1$ trên $D_1$ và $H \circ g_2$ trên $D_2$ trùng nhau trên $D_1 \cap D_2$. Ta xem đĩa thứ nhất là nửa dưới của $S^n$ và đĩa thứ hai là nửa trên. Vậy hai ánh xạ cùng nhau tạo thành một song ánh liên tục từ không gian compact $M$ lên $S^n$, nên đó là một phép đồng phôi.
:::

::: figure fig:mrse-reeb {fig=g9-mrse-reeb width=0.9}
Chứng minh của @thm:mrse-reeb. (a) Hai đĩa với một vi phôi $h$ giữa hai biên của chúng. (b) Ánh xạ $H(tu) = t\,h(u)$ mở rộng $h$ ra cả đĩa. Ảnh của các bán kính là các đoạn thẳng, còn ảnh của lưới nói chung có một góc tại tâm.
:::

Ánh xạ $H$ trơn bên ngoài tâm. Tại tâm nó chỉ có đạo hàm nếu $h$ là thu hẹp của một ánh xạ tuyến tính. Vậy định lý nói "đồng phôi" chứ không nói "vi phôi", và đây không phải là một lỗ hổng của chứng minh. Mục 10.3 có những hàm với hai điểm tới hạn trên các đa tạp có số chiều $7$ không vi phôi với $S^7$. Định lý vẫn đúng nếu cho phép hai điểm tới hạn suy biến, nhưng khi đó bổ đề Morse không cho biết $M_{a+\varepsilon}$ là một đĩa, và chứng minh khó hơn [@milnor1963, Mục 4].

::: check chk:mrse-regular
1. Trường kiểu gradient nào ứng với $f(x, y) = x^2 - y^2$? Gradient của $f$ có phải là kiểu gradient theo nghĩa của @def:mrse-gradient-like không?
2. Cho $M = \mathbb{R}^2 \setminus \{ \mathbf{0} \}$ và $f(x, y) = x$. Hai tập $M_{-1}$ và $M_1$ có vi phôi với nhau không? Giả thiết nào của @thm:mrse-regular-interval không được thỏa mãn ở đây?
3. Các đĩa đi xuống của bốn điểm tới hạn của mặt xuyến đứng là gì, tính đến mức tới hạn thấp hơn kế tiếp?
:::

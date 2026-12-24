---
title: "Lời giải"
source: content/F9-forcing/05-forcing-theorem/solutions.md
source_hash: "5ebbe6d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fnam-opening
1. Tên bên trong $\{(\emptyset, a)\}$ có giá trị $1$ đối với $G_a$ và $0$ đối với $G_b$. Vậy các giá trị là $\{1\}$ và $\{0\} = 1$.
2. Một tên như vậy là $\{(\{(\emptyset, \mathbb{1})\}, a)\}$.
3. Có $2$ tên đối với một điều kiện, là $\emptyset$ và $\{(\emptyset, \mathbb{1})\}$, và có $2^n$ tên đối với $n$ điều kiện.
:::

::: answer chk:fnam-names
1. Ta có $\check{3} = \{(\check{0}, \mathbb{1}), (\check{1}, \mathbb{1}), (\check{2}, \mathbb{1})\}$. Tầng của tên này là $3$.
2. Ta có $\dot{G} = \{(\check{\mathbb{1}}, \mathbb{1}), (\check{a}, a), (\check{b}, b)\}$. Với $G_a$, hai mục đầu được tính, và giá trị là $\{\mathbb{1}, a\} = G_a$.
3. Tên cần tìm là $\{(\check{n}, \{(n, 0)\}) : n \in \omega\}$. Vì $g$ xác định tại mỗi $n$, hoặc $\{(n, 0)\}$ hoặc $\{(n, 1)\}$ thuộc $G$.
4. Trong phần 2, vì $\sigma \in \operatorname{dom}(\tau)$ phải thuộc $M$, và trong phần 3, vì từ $\alpha \le \operatorname{rank}(\tau) \in M$ phải suy ra được $\alpha \in M$.
:::

::: answer chk:fnam-forcing
1. Điều kiện này cưỡng bức $\check{1} \in \dot{c}$ và “$\dot{c}$ có ít nhất hai phần tử”. Nó không quyết định $\check{2} \in \dot{c}$. Nó quyết định $\dot{c} = \check{\omega}$, vì nó cưỡng bức phủ định: $c$ không thuộc $M$, còn $\omega$ thuộc $M$.
2. Chỉ có $b$ cưỡng bức $\tau = \check{0}$, và chỉ có $a$ cưỡng bức $\tau = \check{1}$. Điều kiện $\mathbb{1}$ không cưỡng bức phát biểu nào trong hai phát biểu này.
3. Một mở rộng chung $r$ sẽ cưỡng bức $\varphi$ và $\neg \varphi$, theo phần 1 của @lem:fnam-forces-rules. Điều này mâu thuẫn với phần 2.
:::

::: answer chk:fnam-star
1. Đặt $\sigma = \{(\emptyset, a)\}$ và $\tau = \{(\emptyset, b)\}$. Chỉ có $q = a$ thỏa mãn $q \Vdash^* \emptyset \in \sigma$, và chỉ có $q = b$ thỏa mãn $q \Vdash^* \emptyset \in \tau$. Dưới mỗi $p$ có $a$ hoặc $b$, và tại đó hai phát biểu này cho kết quả khác nhau. Vậy không có $p$ nào thỏa mãn đẳng thức này, và mọi $p$ thỏa mãn phủ định của nó.
2. Trong điều khoản 1, hai phát biểu về quan hệ thuộc là như nhau với $\sigma = \sigma$. Cho $(\sigma, r) \in \tau$ và $p \le r$. Mỗi $q \le p$ thỏa mãn $q \le r$ và $q \Vdash^* \sigma = \sigma$. Vậy tập trong điều khoản 2 chứa mọi $q \le p$.
3. Quan hệ $p \Vdash^* \neg \neg \varphi$ nói rằng không có $q \le p$ nào thỏa mãn $q \Vdash^* \neg \varphi$. Theo phần 3 của @lem:fnam-star-rules, từ đó suy ra $p \Vdash^* \varphi$. Ngược lại, nếu $p \Vdash^* \varphi$, thì mỗi $q \le p$ thỏa mãn $\varphi$ và, theo phần 4, không thỏa mãn $\neg \varphi$.
:::

::: answer chk:fnam-theorem
1. Đó là tập $D = \{p : p \Vdash^* \varphi \text{ hoặc } p \Vdash^* \neg \varphi\}$. Ta cần tập này khi $\varphi$ sai trong $M[G]$. Khi đó không có phần tử nào của $G$ thỏa mãn $\varphi$, và vì $G$ gặp $D$, một phần tử nào đó thỏa mãn $\neg \varphi$.
2. Giá trị của $\{(\emptyset, a)\}$ đối với bộ lọc $\{\mathbb{1}\}$ là $\emptyset$. Vậy “$\{(\emptyset, a)\} = \check{0}$” đúng với các giá trị, và $\mathbb{1}$ không cưỡng bức phát biểu này, vì $a$ cưỡng bức phủ định của nó.
3. Nửa thứ hai: ta cần một bộ lọc generic chứa điều kiện $q$ với $q \Vdash^* \neg \varphi(\bar{\tau})$.
4. Có. Một mở rộng chung $r$ của $p$ và $q$ cưỡng bức $\varphi$ và $\varphi \to \psi$, nên nó cưỡng bức $\psi$.
:::

::: answer chk:fnam-zfc
1. Không có điều kiện nào cưỡng bức $\emptyset \ne \emptyset$, nên không có mục nào với $\emptyset$. Điều kiện $a$ cưỡng bức $\check{1} \in \tau \wedge \check{1} \ne \emptyset$. Các điều kiện $b$ và $\mathbb{1}$ thì không, vì $\tau_{G_b} = \{\emptyset\}$. Vậy $\nu = \{(\check{1}, a)\}$.
2. Nói chung, các tên này không tạo thành một tập trong $M$. Lấy $\{\mathbb{1}, a, b\}$ và $\tau = \check{1}$. Với mỗi tên $\mu$, tên $\{(\emptyset, \mathbb{1}), (\{(\mu, b)\}, a)\}$ có giá trị $\{\emptyset\}$ đối với cả hai bộ lọc.
3. Ở cuối chứng minh. Tên $\pi'$ trong $S$ được chọn cho điều kiện $p$ chứ không phải cho $y$. Vì $y$ là tập duy nhất có tính chất đó, ta có $\pi'_G = y$.
4. Tất cả các bước, trừ bước cuối, dành cho tiên đề chọn. Vậy $M[G]$ là một mô hình bắc cầu đếm được của ZF.
:::

::: answer chk:fnam-working
1. Tên đó là $\{(\check{0}, q_0), (\check{0}, q_1), (\check{1}, q_1)\}$, trong đó $q_0 = \{(0, 1)\}$ và $q_1 = \{(0, 0)\}$. Mục thứ nhất đến từ $\check{1}$ và các mục còn lại đến từ $\check{2}$.
2. Giá trị là $\emptyset$, vì mỗi điều kiện trong một mục của $\pi$ nằm dưới một phần tử của $A$.
3. Các phản xích là $\emptyset$, $\{\mathbb{1}\}$, $\{a\}$, $\{b\}$ và $\{a, b\}$. Vậy có năm tên đẹp.
4. Không, vì hai điều kiện này tương thích. Tên $\{(\check{0}, \{(0, 1)\}), (\check{0}, \{(0, 0), (1, 1)\})\}$ là tên đẹp. Với mỗi bộ lọc generic, nó có cùng giá trị: $\{0\}$ nếu $g(0) = 1$ hoặc $g(1) = 1$, và $\emptyset$ trong trường hợp còn lại.
:::

::: answer chk:fnam-metatheory
1. Giả thiết này không cần thiết. Theo @thm:fnam-consistency, chỉ cần ZFC phi mâu thuẫn, và nếu không như vậy thì ZFC chứng minh được mọi thứ. Chứng minh dùng các mô hình của các danh sách hữu hạn các tiên đề, và ZFC chứng minh được rằng có những mô hình này.
2. Phát biểu “$x$ là hữu hạn” là như nhau với $x \in M$: một song ánh với một số $n$ là một tập hữu hạn các cặp, nên nó thuộc $M$ nếu nó thuộc $M[G]$. Phát biểu “$x$ là tập mọi tập con của $\omega$” có thể đúng trong $M$ và sai trong $M[G]$, nếu có một tập con mới.
3. Ta có $\lVert \check{0} \in \dot{c} \rVert = \{p : p(0) = 1\}$, tức là tập các điều kiện chứa cặp $(0, 1)$. Phần bù là $\{p : p(0) = 0\}$. Các điều kiện không có $0$ trong miền xác định không thuộc tập nào trong hai tập này.
4. Giá trị này khác $\emptyset$, vì nếu bằng $\emptyset$ thì $\mathbb{1} \Vdash \neg \varphi$. Nó khác $\mathbb{P}$, vì nó không chứa $\mathbb{1}$. Vậy nó là một phần tử của $\mathbb{B}$ nằm giữa $0$ và $1$.
:::

::: answer chk:fnam-computing
1. Giá trị là $\{1, 2\}$. Mã của $1$ và $2$ là $1$ và $3$, nên mã cần tìm là $2^1 + 2^3 = 10$.
2. Chỉ có $a_1$. Với bộ lọc chứa $a_1$, giá trị là $\{0\} = 1$, với $a_2$ giá trị là $\emptyset$, và với $b$ giá trị là $\{1\}$.
3. Các điều khoản chỉ hỏi liệu một tập điều kiện cho trước có trù mật dưới $p$ hay không. Chương trình kiểm tra trực tiếp điều này cho mỗi tập như vậy.
:::

## Bài tập

::: solution exr:fnam-level-three
Các tầng là $1$, $2$ và $3$.

*Với $G_a$.* Ta có $\sigma_{G_a} = \emptyset = 0$. Trong $\rho$, cả hai mục được tính, và cả hai cho phần tử $0$, nên $\rho_{G_a} = \{0\} = 1$. Trong $\tau$, các mục có $\mathbb{1}$ và $a$ được tính, nên $\tau_{G_a} = \{1, 0\} = 2$.

*Với $G_b$.* Ta có $\sigma_{G_b} = \{\emptyset\} = 1$. Trong $\rho$, chỉ có mục với $\mathbb{1}$ được tính, nên $\rho_{G_b} = \{1\}$. Trong $\tau$, các mục có $\mathbb{1}$ và $b$ được tính, nên $\tau_{G_b} = \{\{1\}, 1\}$.
:::

::: solution exr:fnam-check-two
Ta có $\check{0} = \emptyset$ và $\check{1} = \{(\emptyset, \mathbb{1})\}$, nên
$$ \check{2} = \{(\emptyset, \mathbb{1}), (\{(\emptyset, \mathbb{1})\}, \mathbb{1})\} . $$
Điều kiện $\mathbb{1}$ xuất hiện ba lần.
:::

::: solution exr:fnam-other-name
Tên $\{(\emptyset, \mathbb{1}), (\emptyset, p)\}$ có giá trị $\{0\}$, vì mục thứ nhất luôn được tính. Tên này khác $\check{1}$, vì nó có hai mục. Với $\{\mathbb{1}, a, b\}$, tên $\{(\emptyset, a), (\emptyset, b)\}$ có giá trị $\{0\}$ đối với cả hai bộ lọc generic. Với bộ lọc $\{\mathbb{1}\}$, vốn không phải là generic, giá trị của nó là $\emptyset$.
:::

::: solution exr:fnam-old-membership
Cho $G$ là một bộ lọc generic bất kỳ. Theo @lem:fnam-check, ta có $\check{x}_G = x$ và $\check{y}_G = y$. Nếu $x \in y$, thì $\check{x} \in \check{y}$ đúng trong $M[G]$, với mỗi $G$. Mọi bộ lọc generic chứa $\mathbb{1}$, nên $\mathbb{1} \Vdash \check{x} \in \check{y}$. Nếu $x \notin y$, thì $\check{x} \notin \check{y}$ đúng trong mỗi $M[G]$, nên $\mathbb{1}$ cưỡng bức phát biểu này.
:::

::: solution exr:fnam-dense-decision
Tập $D$ là hợp của $\{p : p \Vdash \varphi\}$ và $\{p : p \Vdash \neg \varphi\}$. Theo @thm:fnam-definability, cả hai tập này thuộc $M$, nên $D$ cũng thuộc $M$. Đây là chỗ duy nhất mà ta cần định lý đó.

Tập $D$ là mở theo phần 1 của @lem:fnam-forces-rules. Với tính trù mật, cho $p \in \mathbb{P}$, và lấy một bộ lọc generic $G$ với $p \in G$. Một trong hai phát biểu $\varphi$ và $\neg \varphi$ đúng trong $M[G]$. Theo @thm:fnam-truth, một $q \in G$ nào đó cưỡng bức phát biểu này. Một mở rộng chung của $p$ và $q$ thuộc $D$.
:::

::: solution exr:fnam-or
1. Nếu $p \in G$ và $p \Vdash \varphi$, thì $\varphi$ đúng trong $M[G]$, nên $\varphi \vee \psi$ cũng đúng. Với $\psi$ cũng như vậy.
2. Lấy $\{\mathbb{1}, a, b\}$, điều kiện $\mathbb{1}$ và tên $\tau = \{(\emptyset, a)\}$. Cho $\varphi$ là $\tau = \check{0}$ và cho $\psi$ là $\tau = \check{1}$. Với mỗi bộ lọc generic, một trong hai phát biểu này đúng, nên $\mathbb{1} \Vdash \varphi \vee \psi$. Nhưng $\mathbb{1}$ không cưỡng bức $\varphi$, do có $G_a$, và không cưỡng bức $\psi$, do có $G_b$.
3. Cho $p \Vdash \varphi \vee \psi$. Theo quy tắc 3 của @cor:fnam-rules, một $q \le p$ nào đó cưỡng bức một trong hai phát biểu, chẳng hạn $\varphi$. Cho $r \le p$. Khi đó $r$ và $q$ tương thích, và một mở rộng chung cưỡng bức $\varphi$. Vậy $\{s \le p : s \Vdash \varphi\}$ trù mật dưới $p$, và $p \Vdash \varphi$ theo quy tắc 1.
:::

::: solution exr:fnam-union
1. Đặt $\tau = \{(\{(\emptyset, a)\}, \mathbb{1})\}$. Tên trong chứng minh là $\{(\emptyset, \mathbb{1})\}$ với giá trị $\{\emptyset\}$. Nhưng $\tau_{G_b} = \{\emptyset\}$ và $\bigcup \tau_{G_b} = \emptyset$.
2. Cho $(\rho, p) \in \nu$ với $p \in G$, và lấy $(\sigma, r)$ và $(\rho, s)$ như trong định nghĩa. Khi đó $r, s \in G$, vì $G$ đóng lên trên. Vậy $\rho_G \in \sigma_G \in \tau_G$, và $\nu_G \subseteq \bigcup \tau_G$. Ngược lại, cho $y \in x \in \tau_G$. Khi đó $x = \sigma_G$ với $(\sigma, r) \in \tau$ và $r \in G$, và $y = \rho_G$ với $(\rho, s) \in \sigma$ và $s \in G$. Lấy $p \in G$ là một mở rộng chung của $r$ và $s$. Khi đó $(\rho, p) \in \nu$, và $y \in \nu_G$.

   Trong ví dụ của phần 1, ta có $r = \mathbb{1}$ và $s = a$. Với $p = r = s$, tên $\nu$ sẽ là rỗng, nhưng $\bigcup \tau_{G_a} = \{\emptyset\}$. Hai điều kiện này có thể khác nhau, và một điều kiện phải đại diện cho cả hai.
:::

::: solution exr:fnam-ordinals
1. Ta dùng quy nạp. Mỗi phần tử của $\tau_G$ có dạng $\sigma_G$ với $\sigma \in \operatorname{dom}(\tau)$. Theo giả thiết quy nạp, ta có $\operatorname{rank}(\sigma_G) \le \operatorname{level}(\sigma) < \alpha$. Hạng của $\tau_G$ là số thứ tự nhỏ nhất lớn hơn hạng của các phần tử của nó, nên hạng này không vượt quá $\alpha$.
2. Tên $\check{\alpha}$ có tầng $\alpha$: miền xác định của nó là $\{\check{\beta} : \beta < \alpha\}$, và theo quy nạp các tên này có các tầng $\beta < \alpha$. Cho $\beta$ là một số thứ tự của $M[G]$, với $\beta = \tau_G$. Tầng được định nghĩa bằng đệ quy từ các khái niệm tuyệt đối, nên $\operatorname{level}(\tau) \in M$. Theo phần 1, ta có $\beta = \operatorname{rank}(\beta) \le \operatorname{level}(\tau)$, và $\beta \in M$. Vậy các số thứ tự của $M[G]$ là các số thứ tự của $M$. Mỗi số này là một tầng theo câu đầu tiên, và mỗi tầng của một tên trong $M^{\mathbb{P}}$ là một số thứ tự của $M$.
3. Hạng là tuyệt đối, nên $V_\alpha^M = V_\alpha \cap M \subseteq V_\alpha \cap M[G] = V_\alpha^{M[G]}$. Với $\alpha \le \omega$, cả hai tập là $V_\alpha$, vì mọi mô hình bắc cầu chứa các tập hữu hạn di truyền. Với $\alpha > \omega$, poset $\operatorname{Fn}(\omega, 2)$ cho một tập mới $c \subseteq \omega$ trong $V_{\omega + 1} \subseteq V_\alpha$. Vậy đẳng thức đúng với mọi poset khi và chỉ khi $\alpha \le \omega$.
:::

::: solution exr:fnam-old-filter
1. Dùng phần 4 của @thm:fnam-extension với $N = M$. Đây là một mô hình bắc cầu của ZF với $M \subseteq N$ và $G \in N$, nên $M[G] \subseteq M$. Phần 1 của định lý cho $M \subseteq M[G]$.
2. Nếu $M[G] = M$, thì $G \in M[G] = M$. Chiều ngược lại là phần 1.
3. Với một poset như vậy, $G \notin M$ theo @prop:fpos-not-in-model. Vậy $M[G] \ne M$ theo phần 2.
:::

::: solution exr:fnam-function
Đặt
$$ \dot{f} = \{(\operatorname{op}(\check{x}, \check{y}), q) : q \in C,\ x \in A,\ y = f_q(x)\} . $$
Họ $(f_q)_{q \in C}$ thuộc $M$, nên $\dot{f} \in M$. Bộ lọc $G$ gặp phản xích tối đại $C$ tại một điều kiện $q$ (@prop:fpos-equivalent). Các mục được tính là các mục có $q$ này. Vậy giá trị là $\{(x, f_q(x)) : x \in A\} = f_q$.

Trong trường hợp thứ hai, đặt
$$ \dot{f} = \{(\operatorname{op}(\check{x}, \check{y}), q) : x \in A,\ q \in C_x,\ y = y_{x, q}\} . $$
Với mỗi $x$ có đúng một $q \in C_x \cap G$. Vậy $\dot{f}_G$ là hàm trên $A$ biến $x$ thành $y_{x, q}$ với $q$ này. Giá trị này không nhất thiết thuộc $M$. Với $\operatorname{Fn}(\omega, 2)$, $A = \omega$ và $C_n = \{\{(n, 0)\}, \{(n, 1)\}\}$ cùng với các giá trị $0$ và $1$, tên này là $\dot{g}$, và giá trị $g$ của nó không thuộc $M$. Trong trường hợp thứ nhất, giá trị luôn thuộc $M$, vì một điều kiện quyết định toàn bộ hàm.
:::

::: solution exr:fnam-count-nice
1. Một tên đẹp cho một tập con của $\omega$ được cho bởi một dãy $(C_n)_{n \in \omega}$ các phản xích. Mỗi phản xích là một tập con đếm được của $\mathbb{P}$. Có không quá $\lambda^{\aleph_0}$ tập con đếm được, vì mỗi tập con đếm được khác rỗng là tập giá trị của một hàm từ $\omega$ đến $\mathbb{P}$. Vậy có không quá $(\lambda^{\aleph_0})^{\aleph_0} = \lambda^{\aleph_0 \cdot \aleph_0} = \lambda^{\aleph_0}$ tên đẹp.
2. Bây giờ ta cần các dãy có độ dài $\kappa$. Có không quá $(\lambda^{\aleph_0})^\kappa = \lambda^{\aleph_0 \cdot \kappa} = \lambda^\kappa$ dãy như vậy.
3. Có không quá $2^\lambda$ phản xích, vì chúng là các tập con của $\mathbb{P}$. Vậy có không quá $(2^\lambda)^{\aleph_0} = 2^{\lambda \cdot \aleph_0} = 2^\lambda$ tên đẹp.
:::

::: solution exr:fnam-trivial-poset
1. Bộ lọc duy nhất là $\{\mathbb{1}\}$. Nó gặp tập trù mật duy nhất $\{\mathbb{1}\}$, nên nó là generic. Nó thuộc $M$, và $M[G] = M$ theo @exr:fnam-old-filter. Khi đó $\mathbb{1} \Vdash \varphi(\tau)$ nghĩa là $\varphi(\tau_G)$ đúng trong $M$.
2. Đặt $x = \tau_G$ với $G = \{\mathbb{1}\}$. Khi đó $x \in M$, và $\tau_G = \check{x}_G$ đối với bộ lọc generic duy nhất. Vậy $\mathbb{1} \Vdash \tau = \check{x}$. Với $y \ne x$, các giá trị của $\check{y}$ và $\tau$ khác nhau.
3. Toàn bộ tập $\mathbb{P}$ là một bộ lọc, vì hai điều kiện bất kỳ có một mở rộng chung. Cho $G$ là generic. Khi đó $G \subseteq \mathbb{P}$ và $G$ là generic, nên $G = \mathbb{P}$ theo phần 3 của @prop:fpos-dense-below. Vậy $G \in M$ và $M[G] = M$. Chỉ có một bộ lọc generic. Một phát biểu thì đúng hoặc sai trong mở rộng của bộ lọc này, và $\mathbb{1}$ cưỡng bức phát biểu đó hoặc phủ định của nó.
:::

::: solution exr:fnam-minimal
1. Theo phần 4 của @thm:fnam-extension, ta có $M[G] \subseteq N$. Cùng với giả thiết $N \subseteq M[G]$, ta được $N = M[G]$. Trong $N$, ta cần các tiên đề chứng minh rằng phép đệ quy cho các giá trị có một nghiệm, và nghiệm này là tuyệt đối (@thm:absm-recursion). Đó là hữu hạn tiên đề của ZF, không kể tiên đề tập lũy thừa.
2. Trong $N$, đặt $g$ là hàm đặc trưng của $c$, và đặt $G' = \{p \in \mathbb{P} : p \subseteq g\}$. Tập này thuộc $N$ theo tiên đề tách, vì $\mathbb{P} \in M \subseteq N$. Theo phần 1 của @prop:fpos-generic-function, ta có $G' = G$. Vậy $G \in N$ và $M[G] \subseteq N$. Do đó $M[G]$ là mô hình bắc cầu nhỏ nhất của ZF chứa $c$ và nhận $M$ làm tập con.
3. Cho $b \in M$ với $b \subseteq \omega$. Tập
$$ D_b = \{p \in \mathbb{P} : \text{có một } n \text{ với } 2n \in \operatorname{dom}(p) \text{ và } (p(2n) = 1 \iff n \notin b)\} $$
thuộc $M$. Tập này trù mật, vì mỗi điều kiện để trống một số chẵn $2n$ nào đó. Vậy $G$ chứa một $p \in D_b$ nào đó, và $c_0 \ne b$. Điều này đúng với mọi $b \in M$, do đó $c_0 \notin M$.
:::

::: solution exr:fnam-well-order
1. Mỗi $x \in \tau_G$ là $(\sigma_\xi)_G$ với một $\xi < \alpha$ nào đó, nên $\xi(x)$ tồn tại. Nếu $\xi(x) = \xi(y)$, thì $x = (\sigma_{\xi(x)})_G = y$. Vậy $x \mapsto \xi(x)$ là một đơn ánh từ $\tau_G$ vào $\alpha$. Thứ tự $\prec$ được chép lại từ thứ tự của các số thứ tự, nên nó là một thứ tự tốt.
2. Đặt $\dot{f} = \{(\operatorname{op}(\check{\xi}, \sigma_\xi), \mathbb{1}) : \xi < \alpha\}$ là tên của hàm $\xi \mapsto (\sigma_\xi)_G$. Đặt $\psi(\xi, f, t)$ là công thức “$f(\xi) \in t$ và $f(\zeta) \ne f(\xi)$ với mọi $\zeta < \xi$”. Trong $M[G]$, đối với các giá trị, công thức này nói rằng $\xi = \xi(x)$ với $x = f(\xi)$. Đặt
$$ \dot{R} = \{(\operatorname{op}(\sigma_\xi, \sigma_\eta), p) : \xi < \eta < \alpha,\ p \in \mathbb{P},\ p \Vdash \psi(\check{\xi}, \dot{f}, \tau) \wedge \psi(\check{\eta}, \dot{f}, \tau)\} . $$
Tên này thuộc $M$ theo @thm:fnam-definability. Nếu một mục có $p \in G$ được tính, thì $\xi = \xi(x)$ và $\eta = \xi(y)$ với $x = (\sigma_\xi)_G$ và $y = (\sigma_\eta)_G$, và $x \prec y$. Ngược lại, cho $x \prec y$, $\xi = \xi(x)$ và $\eta = \xi(y)$. Hai phát biểu này đúng trong $M[G]$. Theo @thm:fnam-truth, một $p \in G$ nào đó cưỡng bức cả hai, nên cặp $(x, y)$ thuộc $\dot{R}_G$.

   Chú ý rằng $\psi$ là một phát biểu duy nhất với một lượng từ trên $\zeta < \xi$. Nếu ta đòi hỏi các điều kiện cưỡng bức $\sigma_\zeta \ne \sigma_\xi$ riêng cho từng $\zeta$, ta sẽ nhận được vô hạn điều kiện trong $G$, và chúng không nhất thiết có một mở rộng chung.
3. Định lý forcing đúng cho các mô hình của ZF, vì chứng minh của nó không dùng tiên đề chọn trong $M$. Vậy phần 1 và phần 2 cho thấy $\tau_G$ có một thứ tự tốt trong $M[G]$. Nếu tiên đề chọn sai trong $M[G]$, thì miền xác định của một số tên không có thứ tự tốt nào trong $M$.
:::

::: solution exr:fnam-maximum-choice
Với $I = \emptyset$, hàm rỗng là một hàm chọn, nên phần 3 chỉ cần trường hợp $I \ne \emptyset$. Mỗi $i \in I$ là tối tiểu trong $\mathbb{P}$, nên $q \le i$ chỉ khi $q = i$. Ta viết $G_i = \{\mathbb{1}, i\}$. Trước hết, ta chỉ ra rằng với mọi tên:
$$ i \Vdash^* \sigma = \rho \iff \sigma_{G_i} = \rho_{G_i} , \qquad i \Vdash^* \pi \in \rho \iff \pi_{G_i} \in \rho_{G_i} . $$
Dưới $i$ chỉ có $i$. Vậy điều khoản 2 nói rằng $i \Vdash^* \pi \in \rho$ khi và chỉ khi có một mục $(\sigma, r) \in \rho$ với $r \in G_i$ và $i \Vdash^* \pi = \sigma$. Dùng khẳng định thứ nhất cho $(\pi, \sigma)$, điều này nói rằng $\pi_{G_i} \in \rho_{G_i}$. Điều khoản 1 nói rằng $\pi_{G_i} \in \sigma_{G_i}$ khi và chỉ khi $\pi_{G_i} \in \rho_{G_i}$, với mọi $\pi$ trong hai miền xác định. Đây là $\sigma_{G_i} = \rho_{G_i}$. Vậy cả hai khẳng định được suy ra bằng quy nạp theo các tầng như trong @eq:fnam-levels.

1. Theo phần 3 của @lem:fnam-star-derived, ta cần một tập trù mật các điều kiện $q$ thỏa mãn $q \Vdash^* \nu \in \tau$ với một tên $\nu$ nào đó. Tập $I$ là trù mật. Với $i \in I$, có một $x \in X_i$, và từ $(\check{x}, i) \in \tau$ ta có $i \Vdash^* \check{x} \in \tau$. Ta không cần chọn các $x$ cho mọi $i$ cùng một lúc: “có một tên” là đủ.
2. Ta có $i \Vdash^* \pi \in \tau$, nên $\pi_{G_i} \in \tau_{G_i} = X_i$. Đặt $x = \pi_{G_i}$. Khi đó $i \Vdash^* \pi = \check{x}$, vì $\check{x}_{G_i} = x$. Với $y \ne x$, khẳng định trên cho thấy $i \Vdash^* \pi = \check{y}$ là sai.
3. Nguyên lý cực đại cho poset $\mathbb{P}$ này và công thức $x \in y$ cho một tên $\pi$ như trong phần 2. Hàm $i \mapsto \pi_{G_i}$ được định nghĩa từ một tập duy nhất $\pi$ mà không cần thêm phép chọn nào, và $\pi_{G_i} \in X_i$. Vậy mỗi họ các tập khác rỗng rời nhau có một hàm chọn. Với một họ bất kỳ $(Y_i)_{i \in I}$ gồm các tập khác rỗng, ta dùng các tập rời nhau $\{i\} \times Y_i$. Đây là tiên đề chọn, và lý thuyết cơ sở là ZF. Ta chỉ dùng nguyên lý này cho một công thức.
:::

::: solution exr:fnam-delta-zero
Một công thức là $\Delta_0$ nếu các lượng từ của nó bị chặn. Một lượng từ có thể chạy trên các cặp trong một tập, trên các thành phần của một cặp, hoặc trên miền xác định của một hàm được cho dưới dạng một tập. Khi đó có thể viết nó bằng các lượng từ bị chặn, như trong @prop:absm-basic-notions. Ta dùng việc này mà không nhắc lại.

1. Phát biểu “$T$ là một tập bắc cầu gồm các tên” nói rằng: mỗi phần tử của mỗi $\tau \in T$ là một cặp $(\sigma, p)$ với $\sigma \in T$ và $p \in \mathbb{P}$. Phát biểu này là $\Delta_0$ theo $T$ và $\mathbb{P}$. Bằng quy nạp dọc theo $\in$, mọi phần tử của một tập $T$ như vậy là các tên. Với $\pi, \tau \in T$ và một hàm $h$ trên $T \times T$, đặt $m_h(p, \pi, \tau)$ là công thức
$$ \forall s \le p\ \exists q \le s\ \exists (\rho, r) \in \tau\ \bigl( q \le r \wedge q \in h(\pi, \rho) \bigr) . $$
Đây là điều khoản 2 của @def:fnam-star, với $h$ thay cho câu hỏi $\pi = \rho$. Điều kiện để $h$ là một bảng là: với mọi $\sigma, \tau \in T$ và $p \in \mathbb{P}$, ta có $p \in h(\sigma, \tau)$ khi và chỉ khi
$$ \forall \pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)\ \forall q \le p\ \bigl( m_h(q, \pi, \sigma) \leftrightarrow m_h(q, \pi, \tau) \bigr) , $$
và $h(\sigma, \tau) \subseteq \mathbb{P}$. Mọi lượng từ chạy trên các phần tử của $\mathbb{P}$ và $T$ và trên các mục của các tên trong $T$. Vậy đây là một công thức $\Delta_0$. Hàm $h(\sigma, \tau) = \{p : p \Vdash^* \sigma = \tau\}$ thỏa mãn công thức này. Nếu $h$ và $h'$ thỏa mãn nó, thì chúng bằng nhau, bằng quy nạp theo giá trị lớn nhất của các tầng. Vế phải chỉ hỏi về các giá trị của $h$ tại các cặp mà giá trị lớn nhất của hai tầng là nhỏ hơn (@eq:fnam-levels).

2. Ta quy ước rằng mã của một công thức là một bộ hữu hạn. Mã là $(0, x, y)$ cho $x = y$, là $(1, x, y)$ cho $x \in y$, là $(2, c)$ cho phủ định và là $(3, c, d)$ cho hội. Mã là $(4, x, y, c)$ cho $\forall x \in y$ với công thức có mã $c$, trong đó $x \ne y$. Các biến là các số tự nhiên. Cho $C$ là một tập các mã sao cho với mỗi mã trong $C$, các mã nằm trong mã đó cũng thuộc $C$. Cho $v$ là tập các biến xuất hiện. Cho $A$ là một tập khác rỗng các hàm từ $v$ đến $T$. Với $s \in A$, $x \in v$ và $\sigma \in T$, đặt $s[x \mapsto \sigma]$ là hàm có giá trị $\sigma$ tại $x$ và có cùng giá trị với $s$ tại các biến khác. Ta đòi hỏi $A$ chứa mọi hàm này. Tất cả các điều kiện này là $\Delta_0$. Một bảng cho các công thức là một hàm $k$ trên $C \times A$ có các giá trị là các tập con của $\mathbb{P}$, sao cho với mọi $s \in A$ và $p \in \mathbb{P}$:

   - ta có $k((0, x, y), s) = h(s(x), s(y))$;
   - ta có $p \in k((1, x, y), s)$ khi và chỉ khi $m_h(p, s(x), s(y))$;
   - ta có $p \in k((2, c), s)$ khi và chỉ khi không có $q \le p$ nào thuộc $k(c, s)$;
   - ta có $k((3, c, d), s) = k(c, s) \cap k(d, s)$;
   - ta có $p \in k((4, x, y, c), s)$ khi và chỉ khi $q \in k(c, s[x \mapsto \sigma])$ với mỗi mục $(\sigma, r) \in s(y)$ và mỗi $q$ thỏa mãn $q \le p$ và $q \le r$.

   Trong điều khoản cuối, $\sigma \in T$, vì $T$ bắc cầu. Vậy $s[x \mapsto \sigma] \in A$. Đây lại là một điều kiện $\Delta_0$ đối với $k$, $h$, $C$, $v$, $A$, $T$, $\mathbb{P}$. Bằng quy nạp theo các mã, có đúng một $k$ như vậy. Một tập $T$ hay $A$ lớn hơn cho cùng các giá trị tại các đối số chung, theo chính các phép quy nạp đó.

3. Cho $\Theta$ là hội của các điều kiện $\Delta_0$ sau: $T$ là một tập bắc cầu gồm các tên, $h$ là một bảng cho $T$, và $C, v, A, k$ là như trong phần 2, với $c \in C$. Cho $\Theta$ cũng nói rằng $t \in A$, rằng $t(x) = s(x)$ với $x \in v \cap \operatorname{dom}(s)$, và rằng $t(x) = \emptyset$ với mọi $x \in v$ khác. ZFC chứng minh được rằng có các tập như vậy với mọi $c$ và $s$. Lấy $T$ gồm tên $\emptyset$, các tên trong $s$, các tên trong miền xác định của chúng, và cứ thế tiếp tục. Lấy $A$ là tập mọi hàm từ $v$ đến $T$. Việc $p \in k(c, t)$ đúng hay không thì không phụ thuộc vào cách chọn. Vậy $F$ tương đương với mỗi công thức sau:
$$ \exists T, h, C, v, A, k, t\ \bigl( \Theta \wedge p \in k(c, t) \bigr) \qquad \text{và} \qquad \forall T, h, C, v, A, k, t\ \bigl( \Theta \to p \in k(c, t) \bigr) . $$
Công thức thứ nhất là $\Sigma_1$ và công thức thứ hai là $\Pi_1$. Theo @cor:absm-sigma-one, quan hệ này tuyệt đối đối với các mô hình bắc cầu của ZFC.

4. Bằng quy nạp theo $\varphi$, với @cor:fnam-rules và @prop:fnam-bounded, quan hệ $p \Vdash_{M, \mathbb{P}} \varphi(\bar{\tau})$ thỏa mãn các điều khoản của bảng trong $M$. Vậy nó là $F$ được đọc trong $M$. Theo phần 3, quan hệ này cũng là $F$ được đọc trong $\mathbf{V}$, và cách đọc này không nhắc đến $M$.

5. Với một lượng từ không bị chặn, điều khoản cuối trở thành “với mọi tên $\sigma$”. Khi đó $T$ sẽ phải chứa mọi tên. Đây là một lớp thực sự, và không có bảng nào là một tập. Với mỗi số cố định các lượng từ không bị chặn, ta có thể viết một công thức có các lượng từ này ở phía trước. Một công thức cho tất cả là không thể có, theo lập luận với poset $\{\mathbb{1}\}$ trong Mục 5.5.
:::

::: solution exr:fnam-behaviours
1. Miền xác định của một tên như vậy là một tập gồm các tên trong số 8 tên có tầng không vượt quá $1$, và có 3 điều kiện. Vậy có $8 \cdot 3 = 24$ mục có thể có và $2^{24} = 16\,777\,216$ tên.
2. Mỗi giá trị là một trong bốn tập $\emptyset$, $\{0\}$, $\{1\}$ và $\{0, 1\}$. Vậy có thể xuất hiện không quá $4 \cdot 4 = 16$ cặp. Chương trình thêm lần lượt từng mục trong 24 mục. Nó giữ một bảng cho biết, với mỗi cặp giá trị, có bao nhiêu tên có cặp đó. Một mục $e$ biến cặp $(u, v)$ thành $(u \cup \{e\}_{G_a}, v \cup \{e\}_{G_b})$, trong đó $\{e\}$ là tên chỉ có mục này. Vậy bảng cho $k + 1$ mục suy ra được từ bảng cho $k$ mục trong 16 bước. Cả 16 cặp đều xuất hiện. Phép thử `TestBehavioursLevelTwo` trong `examples/F9/names` làm việc này.
3. Có một tên có các giá trị $(\emptyset, \emptyset)$, đó là tên rỗng. Mỗi mục có điều kiện $\mathbb{1}$, $a$ hoặc $b$, nên nó được tính đối với ít nhất một trong hai bộ lọc. Và $14\,804\,377$ tên có các giá trị $(2, 2)$. Con số này là khoảng 88 phần trăm của tất cả các tên.
:::

::: solution exr:fnam-lean
```lean
import Mathlib.SetTheory.ZFC.Basic

inductive Name (P : Type) : Type 1
  | mk (ι : Type) (name : ι → Name P) (cond : ι → P) : Name P

noncomputable def Name.value {P : Type} (G : Set P) : Name P → ZFSet.{0}
  | mk ι name cond => ZFSet.range fun i : {i : ι // cond i ∈ G} => (name i.1).value G

inductive Cond
  | one | a | b

def none' : Name Cond := ⟨Empty, Empty.elim, Empty.elim⟩

def nm (s : Set Cond) : Name Cond := ⟨s, fun _ => none', fun i => i⟩

theorem value_none (G : Set Cond) : none'.value G = ∅ := by
  ext x
  simp [none', Name.value]

theorem value_nm (s G : Set Cond) (h : (s ∩ G).Nonempty) : (nm s).value G = {∅} := by
  obtain ⟨p, hs, hG⟩ := h
  ext x
  simp only [nm, Name.value, ZFSet.mem_range, ZFSet.mem_singleton, value_none]
  exact ⟨fun ⟨_, hi⟩ => hi.symm, fun hx => ⟨⟨⟨p, hs⟩, hG⟩, hx.symm⟩⟩

theorem value_nm_empty (s G : Set Cond) (h : s ∩ G = ∅) : (nm s).value G = ∅ := by
  ext x
  simp only [nm, Name.value, ZFSet.mem_range, ZFSet.notMem_empty, iff_false]
  rintro ⟨⟨⟨p, hs⟩, hG⟩, -⟩
  exact (h ▸ ⟨hs, hG⟩ : p ∈ (∅ : Set Cond))

example : (nm {.a}).value {.one, .a} = {∅} := value_nm _ _ ⟨.a, by simp⟩

example : (nm {.a}).value {.one, .b} = ∅ := value_nm_empty _ _ (by ext x; cases x <;> simp)

example : (nm {.a, .b}).value {.one, .b} = {∅} := value_nm _ _ ⟨.b, by simp⟩
```

Một tên là một họ các tên với một điều kiện cho mỗi chỉ số. Giá trị của một tên là tập các giá trị của những thành viên có điều kiện thuộc $G$. Lean chấp nhận phép đệ quy này, vì mỗi thành viên là một tên nhỏ hơn. Trong mã này, `none'` là tên rỗng, và `nm s` là tên có các mục $(\emptyset, p)$ với $p \in s$. Hai bổ đề cho giá trị của tên này, và ba ví dụ là các hàng của bảng trong Mục 5.1. Hai thành viên của một họ có thể là cùng một tên với cùng một điều kiện, nên số phần tử của kiểu này nhiều hơn số các tập gồm các cặp. Đối với các giá trị thì điều này không tạo ra khác biệt nào.
:::

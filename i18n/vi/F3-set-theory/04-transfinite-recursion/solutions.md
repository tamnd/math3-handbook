---
title: Lời giải
source: content/F3-set-theory/04-transfinite-recursion/solutions.md
source_hash: "b3368e99"
translator: agent
reviewed_by: ""
---

## Đáp án phần tự kiểm tra

::: answer chk:tfr-induction
1. $W_a = \emptyset$ chỉ khi $a = 0$, phần tử nhỏ nhất. $W_a = \omega$ chỉ khi $a = \omega$, phần tử lớn nhất.
2. Giả sử $F(\beta) = \beta$ với mỗi $\beta < \alpha$. Khi đó $F(\alpha) = \bigcup \{\beta + 1 : \beta < \alpha\}$. Mỗi $\beta + 1$ với $\beta < \alpha$ là một tập con của $\alpha$, vì $\beta \in \alpha$ và $\beta \subseteq \alpha$. Mỗi $\beta \in \alpha$ thuộc $\beta + 1$. Vậy hợp là $\alpha$, và @thm:tfr-induction cho $F(\alpha) = \alpha$ với mỗi $\alpha$.
3. Nó lập tập $S = \{\beta \in \gamma + 1 : \neg \varphi(\beta)\}$. Các phản ví dụ không nhất thiết tạo thành một tập, và một lớp không có phần tử nhỏ nhất mà chứng minh có thể lấy từ @prop:wo-sup, vốn nói về các tập.
:::

::: answer chk:tfr-well-founded
1. Quan hệ thứ nhất không bị chặn dưới tốt: mỗi $x$ có phần tử đứng trước $x + 1$, nên $\omega$ không có phần tử tối tiểu. Quan hệ thứ hai bị chặn dưới tốt: phần tử đứng trước $x$ là $x - 1$, và trong một tập khác rỗng số nhỏ nhất là tối tiểu.
2. $\operatorname{rk}(0) = 0$, $\operatorname{rk}(1) = \operatorname{rk}(2) = 1$ và $\operatorname{rk}(3) = 2$.
3. Các phần tử đứng trước $x$ theo $\in$ là các $y \in A$ với $y \in x$. Vì $A$ bắc cầu, mỗi $y \in x$ thuộc $A$. Vậy $\operatorname{pred}_\in(x) = x \cap A = x$.
:::

::: answer chk:tfr-recursion
1. $F(\alpha) = \bigcup \{F(\beta) : \beta < \alpha\}$. Bằng quy nạp $F(\alpha) = \emptyset$ với mỗi $\alpha$: hợp của một tập các tập rỗng là rỗng.
2. $F(0) = \{\operatorname{ran} \emptyset\} = \{\emptyset\}$. $F(1) = \{\{F(0)\}\} = \{\{\{\emptyset\}\}\}$. $F(2) = \{\{F(0), F(1)\}\} = \{\{\{\emptyset\}, \{\{\{\emptyset\}\}\}\}\}$.
3. Tiên đề thay thế, áp dụng cho hàm lớp $\beta \mapsto (\beta, G(g_\beta))$ trên tập $\alpha$. Các xấp xỉ tạo thành một lớp với một phần tử cho mỗi số thứ tự, nên theo @thm:wo-burali-forti chúng quá nhiều để làm thành một tập.
:::

::: answer chk:tfr-three-cases
1. Theo @prop:tfr-induction-three. $F(0) = 0$. Nếu $F(\alpha) = \alpha$, thì $F(\alpha + 1) = \alpha + 1$. Nếu $F(\beta) = \beta$ với mỗi $\beta < \lambda$, thì $F(\lambda) = \sup_{\beta < \lambda} \beta = \lambda$, theo phần 2 của @prop:wo-three-kinds.
2. $2 + n = n + 2$ với mỗi số tự nhiên $n$, nên $2 + \omega = \sup_n (n + 2) = \omega$. Còn $\omega + 2 = (\omega + 1) + 1$, lớn hơn $\omega$. Chúng không bằng nhau.
3. Tập xác định của $g$ là $1 = 0 + 1$, nên $G(g) = G_1(g(0)) = G_1(5)$.
:::

::: answer chk:tfr-normal
1. Không: tại $\omega$, $\sup_n (n + 2) = \omega \ne \omega + 2$. Ánh xạ thứ hai cũng không chuẩn tắc: nó tăng ngặt, nhưng $f(\omega) = \omega + 1$ trong khi $\sup_n f(n) = \omega$.
2. $f^0(1) = 1$, $f(1) = \omega + 1$, $f^2(1) = \omega \cdot 2 + 1$ và $f^3(1) = \omega \cdot 3 + 1$. Cận trên nhỏ nhất là $\omega^2$, giống như với các lần lặp của $0$.
3. Cận trên nhỏ nhất của một tập các số thứ tự không có phần tử lớn nhất không thuộc tập đó, và nó không là một số thứ tự kế tiếp $\delta + 1$. Nếu không, $\delta$ sẽ nằm dưới một lần lặp nào đó, và lần lặp đó sẽ $\ge \delta + 1$, chính là cận trên nhỏ nhất. Nó không là $0$, vì các lần lặp không đều bằng $0$.
:::

::: answer chk:tfr-mostowski
1. Có: các tập phần tử đứng trước $\emptyset$, $\{a\}$ và $\{a, b\}$ khác nhau. Phép co là $\pi(a) = 0$, $\pi(b) = 1$ và $\pi(c) = 2$.
2. $\pi(a) = \emptyset$, $\pi(b) = \{\emptyset\}$, $\pi(c) = \{\{\emptyset\}\}$ và $\pi(d) = \{\emptyset\}$. Nó không đơn ánh, vì $b$ và $d$ có cùng tập phần tử đứng trước $\{a\}$.
3. Một phần tử của $\pi(x)$ là $\pi(y)$ với một $y \mathrel{R} x$ nào đó, và $\pi(y)$ thuộc ảnh. Điều này không dùng tính ngoại diên.
:::

::: answer chk:tfr-lean
1. Nó là `∀ y, r y x → β`: một hàm nhận `y` và một chứng minh rằng `y` đứng trước `x`, và cho một giá trị. Nó đại diện cho $F \restriction \operatorname{pred}_R(x)$.
2. Trường hợp thứ ba, cho một giới hạn `o`. Cận trên nhỏ nhất được lấy trên tập `Set.Iio o` các số thứ tự dưới `o`.
3. Nó là $f^n(a)$, kết quả của việc áp dụng `f` lên `a` $n$ lần. Nếu `f a = a`, mọi lần lặp đều là `a`, nên `Ordinal.nfp f a = a`.
:::

## Lời giải các bài tập

::: solution exr:tfr-induction-facts
1. Ta dùng @prop:tfr-induction-three. $F(0) = \emptyset = 0$. Nếu $F(\alpha) = \alpha$, thì $F(\alpha + 1) = \alpha \cup \{\alpha\} = \alpha + 1$. Nếu $F(\beta) = \beta$ với mỗi $\beta < \lambda$, thì $F(\lambda) = \bigcup_{\beta < \lambda} \beta = \sup \lambda = \lambda$, theo phần 2 của @prop:wo-three-kinds.
2. $g(3) = 4$, $g(\omega) = \omega$ và $g(\omega + 2) = g(\omega + 1) + 1 = (\omega + 1) + 1 = \omega + 2$. Với $\alpha < \omega$, quy nạp trên $\omega$ cho $g(n) = n + 1$. Với $\alpha \ge \omega$, đặt $\varphi(\alpha)$ nói: nếu $\alpha \ge \omega$, thì $g(\alpha) = \alpha$. Nó đúng tại $0$, vì $0 < \omega$. Tại một giới hạn $\lambda$, $g(\lambda) = \lambda$ theo quy tắc. Tại $\alpha + 1 \ge \omega$, số thứ tự $\alpha$ cũng $\ge \omega$, vì $\alpha + 1$ không là một số tự nhiên. Vậy $g(\alpha + 1) = g(\alpha) + 1 = \alpha + 1$.
:::

::: solution exr:tfr-ranks-small
1. Hạng $0$: $1$. Hạng $1$: $2, 3, 5, 7, 11$. Hạng $2$: $4, 6, 9, 10$. Hạng $3$: $8, 12$.
2. $12, 6, 3, 1$, hoặc $12, 4, 2, 1$, hoặc $12, 6, 2, 1$. Mỗi xích có độ dài $3$.
3. Viết $\Omega(n)$ cho số thừa số nguyên tố của $n$ tính cả bội. Một ước thực sự $d$ của $n$ có $\Omega(d) < \Omega(n)$, và $n / p$ là một ước thực sự với $\Omega(n / p) = \Omega(n) - 1$ với mỗi số nguyên tố $p$ chia hết $n$. Bằng quy nạp trên $R$, $\operatorname{rk}(n) = \max\{\Omega(d) + 1\} = \Omega(n)$ với $n > 1$, và $\operatorname{rk}(1) = 0 = \Omega(1)$.
:::

::: solution exr:tfr-which-well-founded
1. Không bị chặn dưới tốt: $\omega$ không có phần tử tối tiểu, vì $m + 1 \mathrel{R} m$.
2. Bị chặn dưới tốt: trong một tập khác rỗng các tập hữu hạn, một tập có ít phần tử nhất là tối tiểu.
3. Không bị chặn dưới tốt: $\omega$ không có phần tử tối tiểu, vì $x + 1 \mathrel{R} x$.
4. Bị chặn dưới tốt: trong một tập khác rỗng các số nguyên, một phần tử có giá trị tuyệt đối nhỏ nhất là tối tiểu.
5. Bị chặn dưới tốt, theo @prop:tfr-epsilon-well-founded.
6. Bị chặn dưới tốt. Giả sử một tập khác rỗng $X \subseteq A$ không có phần tử tối tiểu. Lấy $x_0 \in X$, rồi $x_1 \in X$ với $x_1 \mathrel{R} x_0$, và cứ thế. Đây là hữu hạn lựa chọn ở mỗi bước, từ một tập hữu hạn, nên không cần nguyên lý chọn nào: lấy điểm phù hợp đầu tiên trong một danh sách cố định của $A$. Sau $|A| + 1$ bước có hai điểm lặp lại, $x_i = x_j$ với $i < j$, và $x_j \mathrel{R} \dots \mathrel{R} x_i$ là một chu trình.
:::

::: solution exr:tfr-which-extensional
1. Có, vì đó là một thứ tự tốt (@ex:tfr-extensional-examples).
2. Có. Các tập phần tử đứng trước là $\emptyset$, $\{\emptyset\}$ và $\{\{\emptyset\}\}$. Tập này bắc cầu, nên đây cũng là phần 1 của @ex:tfr-extensional-examples.
3. Có. Tập phần tử đứng trước của $\{\emptyset\}$ là rỗng, vì $\emptyset$ không thuộc tập, và tập phần tử đứng trước của $\{\{\emptyset\}\}$ là $\{\{\emptyset\}\}$. Tập này không bắc cầu, nên các quan hệ ngoại diên không nhất thiết sống trên các tập bắc cầu. Phép co của nó gửi $\{\emptyset\}$ tới $\emptyset$ và $\{\{\emptyset\}\}$ tới $\{\emptyset\}$.
4. Không: $2$ và $3$ có cùng tập phần tử đứng trước $\{1\}$.
5. Có: các tập phần tử đứng trước $\emptyset$, $\{1\}$, $\{1, 2\}$ và $\{1, 2, 4\}$ khác nhau.
:::

::: solution exr:tfr-wf-induction-proof
Giả sử $X \ne A$. Khi đó $A \setminus X$ là một tập con khác rỗng của $A$, và nó có một phần tử $R$-tối tiểu $m$. Mỗi $y \mathrel{R} m$ không thuộc $A \setminus X$, theo tính tối tiểu, nên nó thuộc $X$. Do đó $\operatorname{pred}_R(m) \subseteq X$, và giả thiết cho $m \in X$, một mâu thuẫn.

Với khẳng định thứ hai, đặt $X = \{x \in A : F(x) = F'(x)\}$. Nếu $\operatorname{pred}_R(x) \subseteq X$, thì $F \restriction \operatorname{pred}_R(x) = F' \restriction \operatorname{pred}_R(x)$, nên $F(x) = F'(x)$ và $x \in X$. Theo mệnh đề, $X = A$.
:::

::: solution exr:tfr-descending
1. Tập $\{x_n : n \in \omega\}$ khác rỗng. Mỗi phần tử $x_n$ của nó có phần tử $x_{n+1}$ đứng dưới nó, nên nó không có phần tử tối tiểu.
2. Chọn $x_0 \in X$. Với $x_n \in X$ đã có, nó không tối tiểu, nên tập $\{y \in X : y \mathrel{R} x_n\}$ khác rỗng, và ta chọn $x_{n+1}$ trong đó. Phép dựng thực hiện một lựa chọn cho mỗi $n$, và mỗi lựa chọn phụ thuộc vào lựa chọn trước đó. Định lý đệ quy trên $\omega$ cần một hàm cho $x_{n+1}$ từ $x_n$, và không gì trong ZF cho một hàm như thế. Một hàm chọn trên các tập con khác rỗng của $A$ cho một hàm như thế, và tiên đề chọn phụ thuộc của Chương 7 cũng vậy.
3. Xem phần 6 của @exr:tfr-which-well-founded: trong một tập hữu hạn, lấy điểm phù hợp đầu tiên trong một danh sách cố định. Nếu $R$ có một chu trình, tập các điểm của nó không có phần tử tối tiểu.
:::

::: solution exr:tfr-iterates
1. Nếu $\alpha < \beta$, thì $g(\alpha) < g(\beta)$ và $f(g(\alpha)) < f(g(\beta))$. Cho $\lambda$ là một giới hạn. Các giá trị $g(\beta)$ với $\beta < \lambda$ không có phần tử lớn nhất, vì $g$ tăng ngặt, nên $g(\lambda) = \sup_{\beta < \lambda} g(\beta)$ là một giới hạn. Khi đó $f(g(\lambda)) = \sup_{\gamma < g(\lambda)} f(\gamma)$. Mỗi $\gamma < g(\lambda)$ nằm dưới một $g(\beta)$ nào đó, nên $f(\gamma) < f(g(\beta))$. Do đó $f(g(\lambda)) = \sup_{\beta < \lambda} f(g(\beta))$.
2. Vì $f(\alpha) > \alpha$ và $f$ tăng, $f^{n+1}(\alpha) > f^n(\alpha)$ bằng quy nạp trên $n$. Một dãy tăng ngặt không có số hạng lớn nhất, nên cận trên nhỏ nhất của nó không là một số hạng. Như trong phần 3 của @chk:tfr-normal, nó là một giới hạn.
3. $1$, $\omega + 1$, $\omega \cdot 2 + 1$, $\omega \cdot 3 + 1$. Mỗi $\omega \cdot k + 1$ nằm giữa $\omega \cdot k$ và $\omega \cdot (k + 1)$, nên cận trên nhỏ nhất là $\omega^2 = \sup_n f^n(0)$.
4. $h^n(0) = n$, nên cận trên nhỏ nhất là $\omega$. Nhưng $h(\omega) = \omega + 1 \ne \omega$. Ánh xạ $h$ không liên tục, như trong @ex:tfr-normal-examples.
:::

::: solution exr:tfr-hf-ranks
1. Trong một tập bắc cầu $T$, các phần tử đứng trước $x$ là các phần tử của $x$ (@chk:tfr-well-founded). Vậy phép đệ quy $\operatorname{rk}(x) = \max\{\operatorname{rk}(y) + 1 : y \in x\}$ chỉ dùng $x$ và các phần tử của các phần tử của nó, và cứ thế. Bằng quy nạp trên $\in$, giá trị là như nhau trong mỗi $T$.
2. $0$, $1$, $2$, $2$ và $3$.
3. Bằng quy nạp: $\operatorname{rk}(0) = 0$, và $\operatorname{rk}(n + 1) = \max\{\operatorname{rk}(k) + 1 : k \le n\} = n + 1$.
4. Bằng quy nạp trên $n$ ta chứng tỏ: $x \in H_{n+1}$ khi và chỉ khi $\operatorname{rk}(x) \le n$. Với $n = 0$, $H_1 = \{\emptyset\}$, và $\emptyset$ là tập duy nhất có hạng $0$. Ở bước quy nạp, $x \in H_{n+2}$ nghĩa là $x \subseteq H_{n+1}$, tức là mỗi phần tử của $x$ có hạng nhiều nhất là $n$, tức là $\operatorname{rk}(x) \le n + 1$. Vậy $x$ có hạng $n$ khi và chỉ khi $x \in H_{n+1}$ và $x \notin H_n$.
:::

::: solution exr:tfr-which-normal
1. Không chuẩn tắc: nó tăng ngặt, nhưng $f(\omega) = \omega + 2$ và $\sup_n f(n) = \omega$.
2. Chuẩn tắc: nó là $\alpha \mapsto 5 + \alpha$ của @ex:tfr-ordinal-sum, theo @prop:tfr-recursion-unique.
3. Không chuẩn tắc: nó tăng ngặt, nhưng tại mỗi giới hạn $f(\lambda)$ lớn hơn cận trên nhỏ nhất của các giá trị trước đó một đơn vị.
4. Chuẩn tắc: $f(\alpha) = \sup\{\beta + 1 : \beta < \alpha\} = \alpha$ với mỗi $\alpha$, như trong @chk:tfr-induction, nên $f$ là ánh xạ đồng nhất.
:::

::: solution exr:tfr-recursion-proof
1. Cho $g$ và $h$ là các xấp xỉ với tập xác định $D$ và $E$. Tập $D \cap E$ đóng xuống dưới. Áp dụng @prop:tfr-well-founded-induction cho quan hệ $R$ trên $D \cap E$, vốn bị chặn dưới tốt, và cho tập các $x$ với $g(x) = h(x)$. Nếu $g$ và $h$ trùng nhau trên $\operatorname{pred}_R(x) \subseteq D \cap E$, thì $g(x) = G(x, g \restriction \operatorname{pred}_R(x)) = G(x, h \restriction \operatorname{pred}_R(x)) = h(x)$.
2. Giao của mọi tập con của $A$ đóng xuống dưới và chứa $x$ là đóng xuống dưới và chứa $x$. Gọi nó là $\downarrow x$; nó là $\{x\}$ cùng với các tập $\downarrow y$ với $y \mathrel{R} x$. Đặt $X$ là tập các $x \in A$ có một xấp xỉ với tập xác định $\downarrow x$. Giả sử $\operatorname{pred}_R(x) \subseteq X$. Với mỗi $y \mathrel{R} x$ gọi $g_y$ là xấp xỉ trên $\downarrow y$, duy nhất theo phần 1. Theo tiên đề thay thế tập $\{g_y : y \mathrel{R} x\}$ tồn tại. Hợp $h$ của nó là một hàm theo phần 1, với tập xác định $\bigcup_{y \mathrel{R} x} \downarrow y$, là đóng xuống dưới. Khi đó $g = h \cup \{(x, G(x, h \restriction \operatorname{pred}_R(x)))\}$ là một xấp xỉ trên $\downarrow x$. Vậy $x \in X$, và $X = A$.
3. Theo tiên đề thay thế các xấp xỉ $g_x$ trên $\downarrow x$ với $x \in A$ tạo thành một tập. Hợp $F$ của chúng là một hàm theo phần 1, với tập xác định $A$. Với mỗi $x$, $F$ trùng với $g_x$ trên $\downarrow x$, tập chứa $\operatorname{pred}_R(x)$, nên $F(x) = G(x, F \restriction \operatorname{pred}_R(x))$. Tính duy nhất là @exr:tfr-wf-induction-proof.
4. Trong phần 2, để lập tập các xấp xỉ $g_y$, và trong phần 3, để lập tập các $g_x$. Mỗi bước áp dụng một hàm lớp, $y \mapsto g_y$, lên một tập.
:::

::: solution exr:tfr-fixed-point-proof
1. Nếu $f^{n+1}(\alpha) = f^n(\alpha)$ với một $n$ nào đó, thì mọi lần lặp sau đó đều bằng $f^n(\alpha)$, nên $\beta = f^n(\alpha)$, và nó là một điểm bất động. Nếu không, các lần lặp tăng ngặt, và $\beta$ là một giới hạn (@exr:tfr-iterates). Mỗi $\gamma < \beta$ có $\gamma < f^n(\alpha)$ với một $n$ nào đó, nên $f(\gamma) < f^{n+1}(\alpha) \le \beta$. Mỗi $f^{n+1}(\alpha) = f(f^n(\alpha))$ là một giá trị tại một điểm dưới $\beta$. Vậy $\sup_{\gamma < \beta} f(\gamma) = \sup_n f^{n+1}(\alpha) = \beta$, và tính liên tục cho $f(\beta) = \beta$.
2. $\alpha = f^0(\alpha) \le \beta$. Cho $\delta \ge \alpha$ là một điểm bất động. Bằng quy nạp trên $n$, $f^n(\alpha) \le \delta$: nếu $f^n(\alpha) \le \delta$, thì $f^{n+1}(\alpha) \le f(\delta) = \delta$, vì $f$ tăng. Vậy $\beta \le \delta$.
3. Nếu $S$ có phần tử lớn nhất, $\sup S$ là phần tử đó, một điểm bất động. Nếu không, $\mu = \sup S$ là một giới hạn, và $f(\mu) = \sup_{\gamma < \mu} f(\gamma)$. Mỗi $\gamma < \mu$ nằm dưới một $\delta \in S$ nào đó, nên $f(\gamma) < f(\delta) = \delta \le \mu$. Vậy $f(\mu) \le \mu$, và $f(\mu) \ge \mu$ theo @ex:tfr-increasing.
4. Định nghĩa $g$ với ba trường hợp: $g(0)$ là điểm bất động nhỏ nhất, $\sup_n f^n(0)$; $g(\alpha + 1)$ là điểm bất động nhỏ nhất lớn hơn $g(\alpha)$, tức là $\sup_n f^n(g(\alpha) + 1)$; và $g(\lambda) = \sup_{\beta < \lambda} g(\beta)$, một điểm bất động theo phần 3. Khi đó $g$ là chuẩn tắc. Bằng quy nạp, $g(\alpha)$ là điểm bất động thứ $\alpha$: mỗi điểm bất động là $g(\alpha)$ với một $\alpha$ nào đó, cụ thể là $\alpha$ nhỏ nhất với $g(\alpha) \ge$ điểm bất động đó.
:::

::: solution exr:tfr-mostowski-proof
1. Đặt $X$ là tập các $x \in A$ sao cho $\pi(x) = \pi(y)$ kéo theo $x = y$ với mỗi $y \in A$. Giả sử $\operatorname{pred}_R(x) \subseteq X$, và cho $\pi(x) = \pi(y)$. Nếu $z \mathrel{R} x$, thì $\pi(z) \in \pi(x) = \pi(y)$, nên $\pi(z) = \pi(w)$ với một $w \mathrel{R} y$ nào đó. Vì $z \in X$, $z = w$, nên $z \mathrel{R} y$. Theo chiều ngược lại, nếu $w \mathrel{R} y$, thì $\pi(w) \in \pi(x)$, nên $\pi(w) = \pi(z)$ với một $z \mathrel{R} x$ nào đó, và $z = w$ vì $z \in X$. Vậy $x$ và $y$ có cùng các phần tử đứng trước, và $x = y$ vì $R$ có tính ngoại diên. Do đó $x \in X$, và $X = A$.
2. Nếu $\pi(y) \in \pi(x)$, thì $\pi(y) = \pi(z)$ với một $z \mathrel{R} x$ nào đó. Theo phần 1, $y = z$, nên $y \mathrel{R} x$.
3. Cho $x \in A$. Mỗi phần tử của $\sigma(x)$ thuộc $T'$, vì $T'$ bắc cầu, nên nó là $\sigma(y)$ với một $y$ nào đó, và khi đó $y \mathrel{R} x$. Ngược lại, $y \mathrel{R} x$ cho $\sigma(y) \in \sigma(x)$. Vậy $\sigma(x) = \{\sigma(y) : y \mathrel{R} x\}$. Đây là phép đệ quy định nghĩa $\pi$, nên $\sigma = \pi$ theo tính duy nhất trong @thm:tfr-recursion-wf, và $T' = \sigma[A] = \pi[A] = T$.
:::

::: solution exr:tfr-collapse-omega
1. $\pi(n) = n$ với mỗi $n$, và ảnh là $\omega$. Bằng quy nạp: $\pi(n) = \{\pi(m) : m < n\} = \{m : m < n\} = n$.
2. $\pi(n) = n - 1$ với $n \ge 1$, bằng quy nạp như trong phần 1. Khi đó $\pi(0) = \{\pi(n) : n \ge 1\} = \omega$. Ảnh là $\omega \cup \{\omega\} = \omega + 1$.
3. $\pi(0, k) = k$ theo phần 1. Khi đó $\pi(1, 0) = \{\pi(0, k) : k \in \omega\} = \omega$, và $\pi(1, n) = \omega + n$ bằng quy nạp trên $n$, nên $\pi(1, 3) = \omega + 3$. Cuối cùng $\pi(2, 0) = \omega \cup \{\omega + n : n \in \omega\} = \omega \cdot 2$, giới hạn nhỏ nhất lớn hơn $\omega$.
:::

::: solution exr:tfr-hartogs
1. Một thứ tự tốt $<$ trên $Y \subseteq X$ là một tập con của $Y \times Y \subseteq X \times X$. Vậy $(Y, <) \in \mathcal{P}(X) \times \mathcal{P}(X \times X)$, và tiên đề tách với công thức “$<$ là một thứ tự tốt trên $Y$” cho $W(X)$.
2. Kiểu thứ tự của $(Y, <)$ là ảnh của phép co của nó, mà @thm:tfr-mostowski định nghĩa từ $(Y, <)$ bằng một công thức. Vậy nó là một hàm lớp trên $W(X)$, và tiên đề thay thế cho tập $h(X)$ các giá trị của nó.
3. Nếu $(Y, <) \in W(X)$ có kiểu thứ tự $\alpha$, thì nghịch đảo của phép co là một song ánh từ $\alpha$ lên $Y$, một đơn ánh $\alpha \to X$. Ngược lại, một đơn ánh $f : \alpha \to X$ chuyển thứ tự của $\alpha$ thành một thứ tự tốt trên ảnh của nó, với kiểu thứ tự $\alpha$. Nếu $\beta < \alpha$ và $\alpha \in h(X)$, thì $f \restriction \beta$ cho thấy $\beta \in h(X)$. Vậy $h(X)$ là một tập bắc cầu các số thứ tự, và là một số thứ tự theo @prop:wo-sup. Nếu có một đơn ánh $h(X) \to X$, thì $h(X) \in h(X)$, điều mà không số thứ tự nào thỏa.
4. Cho $X$ là một tập. Không có đơn ánh $h(X) \to X$ nào, nên theo giả thiết có một đơn ánh $f : X \to h(X)$. Khi đó $x \prec y \iff f(x) < f(y)$ là một thứ tự tốt trên $X$, vì $f[X]$ là một tập các số thứ tự.
5. Hartogs làm việc trong hệ tiên đề của Zermelo không có tiên đề chọn. Với mỗi tập ông đưa ra một tập được sắp thứ tự tốt không thể ánh xạ đơn ánh vào nó. Vậy tính so sánh được của hai tập bất kỳ kéo theo định lý sắp thứ tự tốt, và cùng với nó là tiên đề chọn. Kanamori [@kanamori2012] kể rằng Hessenberg đã chỉ cho ông cách biểu diễn các thứ tự tốt qua các hệ đoạn cuối, cách này tránh được các số thứ tự của von Neumann, vốn chưa được định nghĩa vào năm 1915. Chương 6 dùng $h(X)$ để dựng các số thứ tự đầu.
:::

::: solution exr:tfr-cantor-derived
1. $P' = \{0\}$, vì mỗi khoảng quanh $0$ chứa các điểm $1/n$, và mỗi $1/n$ có một khoảng quanh nó không chứa điểm nào khác của $P$. $P'' = \emptyset$, vì một điểm đơn lẻ không có điểm giới hạn. Với tập thứ hai, một dãy các điểm $1/m + 1/n$ với $m$ và $n$ bị chặn chỉ nhận hữu hạn giá trị. Nếu không, một trong $m$ và $n$ tăng dọc theo một dãy con, và giới hạn là một $1/k$ nào đó hoặc $0$. Mỗi $1/k = 1/(2k) + 1/(2k)$ thuộc $P$, nên $P$ đóng, và $P' = \{0\} \cup \{1/k : k \ge 1\}$. Khi đó $P'' = \{0\}$ và $P''' = \emptyset$.
2. Một tập dẫn xuất luôn đóng, và một giao của các tập đóng là đóng. Vậy mỗi $P^{(\alpha)}$ là đóng, bằng quy nạp. Tập dẫn xuất của một tập đóng $Q$ là một tập con của $Q$, nên $P^{(\alpha + 1)} \subseteq P^{(\alpha)}$. Bằng quy nạp trên $\beta$, $P^{(\beta)} \subseteq P^{(\alpha)}$ với $\alpha \le \beta$: bước kế tiếp dùng nhận xét vừa rồi, và tại một giới hạn $\beta$ tập $P^{(\beta)}$ là một giao có $P^{(\alpha)}$ trong các thành phần của nó.
3. Bằng quy nạp trên $\beta \ge \alpha$. Nếu $P^{(\beta)} = P^{(\alpha)}$, thì $P^{(\beta + 1)} = (P^{(\alpha)})' = P^{(\alpha)}$. Tại một giới hạn $\lambda > \alpha$, các tập $P^{(\beta)}$ với $\alpha \le \beta < \lambda$ đều bằng $P^{(\alpha)}$, và các tập trước đó chứa nó theo phần 2. Vậy giao là $P^{(\alpha)}$.
4. Cố định một danh sách $I_0, I_1, \dots$ các khoảng mở có hai đầu mút hữu tỉ. Cho $P^{(\alpha + 1)} \ne P^{(\alpha)}$. Vì $P^{(\alpha + 1)} \subseteq P^{(\alpha)}$, tập $P^{(\alpha)}$ có một điểm $x$ không là điểm giới hạn của nó, và một $I_k$ nào đó cắt $P^{(\alpha)}$ tại đúng $\{x\}$. Gửi $\alpha$ tới $k$ nhỏ nhất như thế. Nếu $\alpha < \beta$ cùng đi tới một $k$, thì $I_k \cap P^{(\beta)} \subseteq I_k \cap P^{(\alpha)} = \{x\}$, nên $x \in P^{(\beta)} \subseteq P^{(\alpha + 1)}$, một mâu thuẫn. Vậy các $\alpha$ với $P^{(\alpha + 1)} \ne P^{(\alpha)}$ tạo thành một tập đếm được. Theo phần 3 chúng tạo thành một đoạn đầu của các số thứ tự, một số thứ tự đếm được $\alpha^*$, và $P^{(\alpha^* + 1)} = P^{(\alpha^*)}$.
5. Cantor định nghĩa các tập dẫn xuất $P^{(n)}$ năm 1872, trong bài báo về chuỗi lượng giác [@cantor1872]. Để vượt qua tất cả chúng, ông cần các chỉ số vượt ra ngoài các số tự nhiên, và phần thứ năm của loạt bài [@cantor1883] đưa vào các số siêu hạn. Cùng bài báo đó đặt tên cho các tập hoàn hảo, những tập có $P' = P$, và phát biểu một dạng đầu tiên của định lý rằng một tập đóng là hợp của một tập hoàn hảo và một tập đếm được. Phần 4 là cốt lõi của định lý đó: $P^{(\alpha^*)}$ là hoàn hảo, và các điểm bị loại trên đường đi tạo thành một tập đếm được.
:::

::: solution exr:tfr-collapse-compute
1. Các hạng là $a: 0$, $b: 1$, $c: 2$, $d: 2$, $e: 3$ và $f: 4$. Các tập phần tử đứng trước $\emptyset$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{a, c\}$ và $\{d, e\}$ khác nhau, nên $R$ có tính ngoại diên.
2. $\pi(a) = \emptyset$ với mã $0$; $\pi(b) = \{\emptyset\}$ với mã $1$; $\pi(c) = \{\{\emptyset\}\}$ với mã $2$; $\pi(d) = \{\emptyset, \{\emptyset\}\}$ với mã $3$; $\pi(e) = \{\emptyset, \{\{\emptyset\}\}\}$ với mã $2^0 + 2^2 = 5$; $\pi(f) = \{\pi(d), \pi(e)\}$ với mã $2^3 + 2^5 = 40$.
3. Không: $g$ có tập phần tử đứng trước $\{a\}$, giống như $b$. Điểm $g$ nhận mã $1$, mã của $b$, nên phép co không đơn ánh.
:::

---
title: "Lời giải"
source: content/F10-topos-theory/06-internal-logic/solutions.md
source_hash: "25bfab48"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:intl-opening
1. Công thức đúng tại những nơi mà $f$ bằng không gần điểm đó hoặc khác không. Ở đây $\operatorname{int} Z(f) = (-\infty, 0)$ và $\{ f \neq 0 \} = (0, \infty)$, nên tập mở lớn nhất là $\mathbb{R} \setminus \{ 0 \}$.
2. Theo quy tắc 4, $\neg (x = 0)$ đúng tại $W$ khi $W$ không giao một tập mở khác rỗng nào mà trên đó $f = 0$, tức là khi $W \cap \operatorname{int} Z(f) = \varnothing$. Vì vậy $\neg \neg (x = 0)$ đúng tại $U$ khi $\operatorname{int} Z(f)$ giao mọi tập mở khác rỗng $W \subseteq U$, tức là khi nó trù mật trong $U$. Vì $Z(f)$ là đóng, điều này cho $Z(f) \supseteq U$, nên $f = 0$ trên $U$. Chiều ngược lại là rõ ràng.
3. Với các $f$ mà tập không điểm có phần trong rỗng.
:::

::: answer chk:intl-language
1. $\exists_\pi R$ là tập các $a$ có một $b \geq a$ nào đó, tức là $\{ 1, 2, 3 \}$. $\forall_\pi R$ là tập các $a$ mà $a \leq b$ với mọi $b$, tức là $\{ 1 \}$.
2. Công thức có nghĩa là bộ cân bằng của $\pi_1$ với chính nó, và đó là toàn bộ $[\![ \vec{x} ]\!]$.
3. $\forall_f$ là một liên hợp phải của $f^{-1}$, và các liên hợp phải giữ các giao (@thm:adj-preserves-limits). Liên hợp trái $\exists_f$ giữ các hợp.
:::

::: answer chk:intl-kripke-joyal
1. Câu là hằng đúng khi $1 \Vdash \exists x \, \top$. Theo phần 7, điều này có nghĩa là có một toàn cấu $e \colon V \twoheadrightarrow 1$ và một mũi tên $b \colon V \to X$. Nếu $X \to 1$ là một toàn cấu, hãy lấy $V = X$ và $b = 1_X$. Ngược lại, $e = {!_X} \, b$, và nếu một hợp thành là một toàn cấu thì nhân tử thứ hai của nó là một toàn cấu, nên $X \to 1$ là một toàn cấu.
2. Chỉ tại $u$. Tại $u$, $P$ đúng, nên $\neg \neg P$ đúng. Tại $v$ và tại $r$, giai đoạn $v$ không thấy giai đoạn nào mà tại đó $P$ đúng, nên $\neg P$ đúng tại $v$, và $\neg \neg P$ không đúng tại $v$ và tại $r$.
3. Theo các phần 1 và 3 của @cor:intl-site-forcing, $\neg \phi$ đúng tại một tập mở $W$ khi và chỉ khi mọi tập mở $W' \subseteq W$ với $W' \subseteq A$ đều rỗng, tức là khi $W \cap A = \varnothing$. Tập $W$ lớn nhất như vậy là $\operatorname{int}(X \setminus A)$.
:::

::: answer chk:intl-sequents
1. Quy tắc 6 cho $\forall y \, \phi \vdash_y \phi$ và $\phi \vdash_y \exists y \, \phi$, nên $\forall y \, \phi \vdash_y \exists y \, \phi$. Theo các quy tắc 3 và 5, $\top \vdash_y \forall y \, \phi \Rightarrow \exists y \, \phi$. Vế phải không có $y$ tự do, nên quy tắc 6 cho $\exists y \, \top \vdash \forall y \, \phi \Rightarrow \exists y \, \phi$, và quy tắc 5 cho khẳng định.
2. Từ $\psi \wedge \phi \vdash_{\vec{x}, y} \exists y \, (\phi \wedge \psi)$, quy tắc 5 cho $\psi \vdash_{\vec{x}, y} \phi \Rightarrow \exists y \, (\phi \wedge \psi)$. Ở đây $y$ không tự do ở vế phải, nên quy tắc 6 cho $\exists y \, \psi \vdash_{\vec{x}} \phi \Rightarrow \exists y \, (\phi \wedge \psi)$, và quy tắc 5 kết thúc chứng minh.
3. Quy tắc 6 cho $y = x \vdash_{x, y} \exists y \, (y = x)$. Thay hạng thức $x$ cho $y$: $x = x \vdash_x \exists y \, (y = x)$. Dùng phép cắt với $\top \vdash_x x = x$. Nhân chứng là biến $x$ của ngữ cảnh, nên không cần phần tử nào của $B$.
:::

::: answer chk:intl-soundness
1. Từ $\phi \wedge \neg \phi \vdash \bot$ ta có $\phi \vdash \neg \neg \phi$. Vì vậy $\neg \neg \neg \phi \wedge \phi \vdash \neg \neg \neg \phi \wedge \neg \neg \phi \vdash \bot$, và quy tắc 5 cho $\neg \neg \neg \phi \vdash \neg \phi$. Theo từng giai đoạn: cho $U \Vdash \neg \neg \neg \phi(a)$ và $p \colon V \to U$ với $V \Vdash \phi(a p)$. Mỗi $W \to V$ cưỡng bức $\neg \phi$ cũng cưỡng bức $\phi$, nên $W \cong 0$, và $V \Vdash \neg \neg \phi(a p)$. Cũng có $V \Vdash \neg \neg \neg \phi(a p)$, và phần 6 với $1_V$ cho $V \cong 0$. Vì vậy $U \Vdash \neg \phi(a)$.
2. Hãy áp dụng $\neg \neg \chi \vdash \chi$ cho $\chi = \phi \vee \neg \phi$. Cùng với công thức hằng đúng $\neg \neg (\phi \vee \neg \phi)$ của mục này, $\phi \vee \neg \phi$ là hằng đúng, và @prop:intl-excluded-middle áp dụng được.
3. Cho $\theta$ là $\forall p \colon \Omega \, (p \vee \neg p)$, với các giai đoạn $1$ (đầu) và $0$ (cuối). Tại $0$, $\Omega(0)$ có hai phần tử, và $\theta$ đúng. Tại $1$, hãy lấy cho $p$ sàng chỉ chứa mũi tên $0 \to 1$. Cả $p$ lẫn $\neg p$ đều không đúng tại $1$, nên $\theta$ không đúng tại $1$. Vì $\theta$ đúng tại $0$, $\neg \theta$ không đúng tại $1$. Chỉ các sàng cực đại là phủ, nên $\theta \vee \neg \theta$ không đúng tại $1$.
:::

::: answer chk:intl-comprehension
1. Hàm $x \mapsto \{ 0, 1, \dots, x - 1 \}$, với $0 \mapsto \varnothing$.
2. Cho $f$ và $g$ là các đơn cấu. Từ $g(f(x)) = g(f(x'))$, phần 1 của @prop:intl-mono-epi, áp dụng cho $g$, cho $f(x) = f(x')$, rồi áp dụng cho $f$, cho $x = x'$.
3. Nó là một toàn cấu, vì @ex:intl-square-roots chỉ ra rằng $\forall x \, \exists y \; y y = x$ là hằng đúng. Nó không phải là một đơn cấu: các phần tử toàn cục $1$ và $-1$ có cùng bình phương và khác nhau. Vì vậy nó không phải là một đẳng cấu.
:::

::: answer chk:intl-reals
1. $\ell_q = \{ \lvert t \rvert > q \}$, tập này là $\mathbb{R}$ khi $q < 0$ và là $\mathbb{R} \setminus [-q, q]$ khi $q \geq 0$. $u_r = (-r, r)$ khi $r > 0$, và $u_r = \varnothing$ khi $r \leq 0$.
2. Bước “$u$ là tập các $r$ có một $s < r$ nào đó nằm ngoài $\ell$” là trực giác. Bước không thực hiện được là chứng minh rằng cặp với $u$ này là định vị, vì nó tách thành các trường hợp $q \in \ell$ và $q \notin \ell$. Không có phần trên, các phần dưới cho các hàm nửa liên tục dưới, như khung “Lỗi hay gặp” chỉ ra.
3. Không. $R_D$ là tiền bó hằng $\Delta \mathbb{R}$, và $Q$ là $\Delta \mathbb{Q}$. Cả hai đều là các tiền bó hằng.
:::

::: answer chk:intl-analysis
1. $[x < y] = \{ t < t^2 \} = (-\infty, 0) \cup (1, \infty)$.
2. Với $\beta = -3 < -2$, nghiệm duy nhất của $g(v) = \beta$ lớn hơn $2$, nên $v(-3) > 2 \geq 1$.
3. Chứng minh lấy cận trên đúng $c$ của các điểm mà tại đó $f$ âm, rồi tách thành $f(c) < 0$, $f(c) = 0$ và $f(c) > 0$. Việc tách này là luật bài trung. Sự tồn tại của cận trên đúng cũng cần đến nó.
:::

::: answer chk:intl-choice
1. Một toàn cấu giữa các tập hợp là toàn ánh. Với mỗi $y$, hãy chọn một $x$ với $e(x) = y$, bằng tiên đề chọn của lý thuyết tập hợp. Đây là một nghịch đảo phải. Tiên đề chọn ngoại tại cho tiên đề chọn nội tại.
2. Với mỗi $p$, $0 = 0$ cho $0 \in U_0$, và $1 = 1$ cho $1 \in U_1$.
3. Không. Định lý nói rằng tiên đề chọn làm cho một topos là topos Boole. Ví dụ là một topos Boole mà không có tiên đề chọn ngoại tại, đó là chiều ngược lại, và định lý không khẳng định chiều đó.
:::

## Bài tập

::: solution exr:intl-injective-graphs
Công thức là hằng đúng khi nó đúng tại $V$ và tại $E$. Theo các mục cho tiền bó, nó đúng tại một giai đoạn $c$ khi với mỗi mũi tên $g \colon d \to c$, mỗi $x, x' \in P(d)$ và mỗi $h \colon e \to d$ với $f(x \cdot h) = f(x' \cdot h)$, cũng có $x \cdot h = x' \cdot h$. Nếu $f$ là đơn ánh tại $V$ và tại $E$, điều này đúng. Ngược lại, hãy lấy $g = h = 1_d$ với $d = V$ và $d = E$: khi đó $f(x) = f(x')$ cho $x = x'$, nên $f$ là đơn ánh trên các đỉnh và trên các cạnh.
:::

::: solution exr:intl-two-vertices
Với các tiền bó, “tồn tại” tại một giai đoạn đòi hỏi một nhân chứng tại giai đoạn đó. Mũi tên duy nhất đi vào $V$ là $1_V$, nên $\neg (x = x')$ đúng tại $V$ với các đỉnh khi và chỉ khi $x \neq x'$. Câu đúng tại $V$ khi và chỉ khi $P$ có hai đỉnh. Các mũi tên đi vào $E$ là $1_E$, $s$ và $t$. Vì vậy $\neg (x = x')$ đúng tại $E$ với các cạnh khi và chỉ khi $x \neq x'$, các nguồn của chúng khác nhau và các đích của chúng khác nhau. Câu đúng tại $E$ khi và chỉ khi $P$ có hai cạnh có nguồn khác nhau và đích khác nhau.
:::

::: solution exr:intl-chain-sentence
1. Một sàng trên $n$ là một tập các giai đoạn $m \geq n$ đóng lên trên. Vì vậy $\Omega(n)$ chứa $\varnothing$ và các tập $\{ m : m \geq k \}$ với $k \geq n$. Tại $n$, hãy lấy $p = \{ m : m \geq n + 1 \}$. Khi đó $p$ không đúng tại $n$, và $\neg p$ không đúng tại $n$, vì $p$ đúng tại $n + 1$. Chỉ các sàng cực đại là phủ, nên $p \vee \neg p$ không đúng tại $n$. Do đó $\forall p \, (p \vee \neg p)$ không đúng tại giai đoạn nào, và phủ định của nó đúng tại mọi giai đoạn.
2. Mũi tên duy nhất đi vào giai đoạn $0$ là $1_0$, nên $\Omega(0)$ có hai phần tử, và $\forall p \, (p \vee \neg p)$ đúng tại $0$. Mỗi giai đoạn $c$ có mũi tên $0 \to c$, nên phủ định không đúng tại $c$.
:::

::: solution exr:intl-two-quantifiers
Trong $\mathsf{Sh}(X)$: $U \Vdash \forall x \, \exists y \, \phi$ khi với mỗi tập mở $W \subseteq U$ và mỗi $a \in A(W)$ có một phủ mở $W = \bigcup_i W_i$ và các phần tử $b_i \in B(W_i)$ với $W_i \Vdash \phi(a|_{W_i}, b_i)$. Với các tiền bó: $c \Vdash \forall x \, \exists y \, \phi$ khi với mỗi $f \colon d \to c$ và mỗi $a \in A(d)$ có $b \in B(d)$ với $d \Vdash \phi(a, b)$.
:::

::: solution exr:intl-double-negation
1. Nếu $\alpha \vdash \beta$, thì $\neg \beta \wedge \alpha \vdash \neg \beta \wedge \beta \vdash \bot$, nên $\neg \beta \vdash \neg \alpha$. Áp dụng hai lần, điều này cho $\neg \neg \alpha \vdash \neg \neg \beta$, và $\phi \wedge \psi \vdash \phi$ cho $\neg \neg (\phi \wedge \psi) \vdash \neg \neg \phi$, và theo cùng cách là $\neg \neg \psi$. Với chiều ngược lại, cho $\chi = \neg (\phi \wedge \psi)$. Khi đó $\chi \wedge \phi \wedge \psi \vdash \bot$, nên $\chi \wedge \phi \vdash \neg \psi$, nên $\chi \wedge \phi \wedge \neg \neg \psi \vdash \bot$. Khi đó $\chi \wedge \neg \neg \psi \vdash \neg \phi$, nên $\chi \wedge \neg \neg \psi \wedge \neg \neg \phi \vdash \bot$, và quy tắc 5 cho $\neg \neg \phi \wedge \neg \neg \psi \vdash \neg \chi$.
2. Cho $m \geq n$ và $k \in A(m)$. Với mỗi $m'' \geq m$, giai đoạn $m' = \max(m'', k + 2)$ có $k + 1 < m'$, nên $k \in B(m')$. Vì vậy $\neg (k \in B)$ không đúng tại $m'' \geq m$ nào, và $\neg \neg (k \in B)$ đúng tại $m$. Điều này đúng với mỗi $m \geq n$ và mỗi $k$, nên $\forall x \, \neg \neg (x \in B)$ đúng tại $n$. Tiếp theo, $\forall x \, (x \in B)$ không đúng tại giai đoạn $m$ nào: tại giai đoạn $m + 1$, phần tử $k = m$ của $A(m + 1)$ có $k + 1 = m + 1$, nên $k \notin B(m + 1)$. Vì vậy $\neg \forall x \, (x \in B)$ đúng tại mọi giai đoạn, và $\neg \neg \forall x \, (x \in B)$ không đúng tại giai đoạn nào.
:::

::: solution exr:intl-de-morgan
$\alpha \wedge \beta$ có giá trị chân lý $\varnothing$, và $\neg \varnothing = \mathbb{R}$, nên $\neg (\alpha \wedge \beta)$ là hằng đúng. Giá trị của một phủ định là phần trong của phần bù, nên $\neg \alpha$ có giá trị $(-\infty, 0)$ và $\neg \beta$ có giá trị $(0, \infty)$. Vì vậy $\neg \alpha \vee \neg \beta$ có giá trị $\mathbb{R} \setminus \{ 0 \}$, và nó không phải là hằng đúng. Luật $\neg (\alpha \wedge \beta) \vdash \neg \alpha \vee \neg \beta$ không thỏa mãn. Luật kia, $\neg (\alpha \vee \beta) \dashv \vdash \neg \alpha \wedge \neg \beta$, là suy dẫn được.
:::

::: solution exr:intl-decidable-connected
Cho $U$ là giá trị chân lý của $\phi$. Khi đó $\neg \phi$ có giá trị $\operatorname{int}(X \setminus U)$, và việc $\phi \vee \neg \phi$ là hằng đúng cho $U \cup \operatorname{int}(X \setminus U) = X$. Vì vậy $X \setminus U = \operatorname{int}(X \setminus U)$ là mở, và $U$ vừa mở vừa đóng. Vì $X$ liên thông, hoặc $U = X$, nên $\phi$ là hằng đúng, hoặc $U = \varnothing$, và khi đó $\neg \phi$ có giá trị $X$ và là hằng đúng.
:::

::: solution exr:intl-real-equality
Cho $f$ là hàm $\max(t, 0)$. Đẳng thức trong $R_D$ tại một tập mở là đẳng thức của các hàm trên đó. Vì vậy $[x = 0] = \operatorname{int} \{ f = 0 \} = (-\infty, 0)$. Khi đó $[\neg (x = 0)] = \operatorname{int}(\mathbb{R} \setminus (-\infty, 0)) = (0, \infty)$, và $[\neg \neg (x = 0)] = (-\infty, 0)$. Phép tuyển đúng trên $(-\infty, 0) \cup (0, \infty) = \mathbb{R} \setminus \{ 0 \}$.
:::

::: solution exr:intl-apart
Nếu $\exists y \, (x y = 1)$ đúng tại $W$, thì $W$ được phủ bởi các tập mở $W_i$ với các hàm liên tục $g_i$ và $f g_i = 1$ trên $W_i$. Vì vậy $f$ không có không điểm trong $W$. Ngược lại, trên $\{ f \neq 0 \}$ hàm $1 / f$ là liên tục. Vì vậy $[\mathrm{inv}(x)] = \{ f \neq 0 \}$. Theo phép tính của Mục 6.8, $[x < 0] = \{ f < 0 \}$ và $[0 < x] = \{ f > 0 \}$, và phép tuyển có giá trị là hợp, tức là lại là $\{ f \neq 0 \}$. Hai công thức đúng trên cùng các tập mở với mỗi $V$ và mỗi $x$, nên chúng có cùng nghĩa, và cả hai dãy suy diễn đều đúng.
:::

::: solution exr:intl-epi-composite
Cho $f \colon X \to Y$ và $g \colon Y \to Z$ là các toàn cấu, tức là $\forall y \, \exists x \, f(x) = y$ và $\forall z \, \exists y \, g(y) = z$ là hằng đúng. Cho trước $z$. Có $y$ với $g(y) = z$, và với $y$ này có $x$ với $f(x) = y$. Quy tắc đẳng thức cho $g(f(x)) = z$, nên $\exists x \, g(f(x)) = z$. Quy tắc 6 loại bỏ $y$ và sau đó loại bỏ nhân chứng kia. Với khẳng định thứ hai, $\exists x \, g(f(x)) = z$ cho $\exists y \, g(y) = z$ với nhân chứng $f(x)$.
:::

::: solution exr:intl-least-number
Hãy làm việc trong ngữ cảnh $p \colon \Omega$, và cho $S = \{ n \mid n = 1 \vee p \}$. Khi đó $1 \in S$, nên $S$ có phần tử, và có $m$ với $m \in S$ và $\forall k \, (k \in S \Rightarrow m \leq k)$. Theo dãy suy diễn đã cho thứ nhất, $m = 0$ hoặc $\neg (m = 0)$. Nếu $m = 0$, thì $0 \in S$ cho $0 = 1 \vee p$, và $0 = 1$ cho $\bot$, nên có $p$. Nếu $\neg (m = 0)$, hãy giả sử $p$. Khi đó $0 \in S$, nên $m \leq 0$, nên $m = 0$, điều này sai. Vì vậy có $\neg p$. Trong cả hai trường hợp ta có $p \vee \neg p$, trong đó $m$ không tự do. Quy tắc 6 loại bỏ $m$, và @prop:intl-excluded-middle cho một topos Boole.
:::

::: solution exr:intl-units
Cho $x$ là hàm $f$, hàm này không có không điểm trên $V$. Nếu $f > 0$ trên $W$, thì $y = \sqrt{f}$ là liên tục với $y y = f$. Nếu $y y = f$ trên các phần của một phủ của $W$, thì $f > 0$ trên $W$. Vì vậy $[\exists y \, (y y = x)] = \{ f > 0 \}$, và theo cùng cách $[\exists y \, (y y = - x)] = \{ f < 0 \}$. Hợp của chúng là $V$, vì $f$ không có không điểm, nên câu là hằng đúng. Trong @ex:intl-square-roots, mọi phần tử khả nghịch là một bình phương trên một phủ. Ở đây chỉ các phần tử khả nghịch dương là các bình phương, nhưng dấu của một phần tử khả nghịch là hằng địa phương, nên phép tuyển đúng trên một phủ.
:::

::: solution exr:intl-inhabited
$y \in u \wedge \forall y \, \neg (y \in u) \vdash_{u, y} y \in u \wedge \neg (y \in u) \vdash_{u, y} \bot$, nên $y \in u \vdash_{u, y} \neg \forall y \, \neg (y \in u)$ theo quy tắc 5, và quy tắc 6 cho khẳng định. Với chiều ngược lại, $P1 = \Omega$, và một phần tử tại $\mathbb{R}$ là một tập mở. Hãy lấy $u = \mathbb{R} \setminus \{ 0 \}$. Vì $1$ có một phần tử tại mỗi giai đoạn, $\exists y \, (y \in u)$ có giá trị chân lý $u$, mà $u$ không phải là $\mathbb{R}$. Ngoài ra $\forall y \, \neg (y \in u)$ có giá trị $\operatorname{int}(\mathbb{R} \setminus u) = \varnothing$, nên phủ định của nó đúng tại $\mathbb{R}$.
:::

::: solution exr:intl-unique-choice-top
1. Tập mở $\mathbb{R} \times \{ x \}$ của $\mathbb{R} \times \mathbb{R}_d$ giao $R$ tại một điểm duy nhất $(x, x)$. Vì vậy $R$ là rời rạc. Phép chiếu là liên tục và gửi $(x, x)$ tới $x$, nên nó là một song ánh.
2. Các đơn cấu trong $\mathsf{Top}$ là các ánh xạ đơn ánh và các toàn cấu là các ánh xạ toàn ánh, vì hàm tử quên tới $\mathsf{Set}$ là trung thành và có cả hai liên hợp. Phép chiếu không phải là một đẳng cấu, vì $R$ là rời rạc còn $\mathbb{R}$ thì không.
3. Hàm duy nhất có đồ thị $R$ là ánh xạ đồng nhất $\mathbb{R} \to \mathbb{R}_d$, ánh xạ này không liên tục. Chứng minh của @thm:intl-unique-choice chỉ ra rằng phép chiếu là một đơn cấu và một toàn cấu, và các bước này vẫn đúng ở đây. Bước không thực hiện được là @prop:etop-balanced: $\mathsf{Top}$ không cân bằng.
:::

::: solution exr:intl-tree-functions
1. Một phần tử của $2^N(c)$ là một ánh xạ $\mathsf{y}(c) \times \Delta \mathbb{N} \to \Delta \{ 0, 1 \}$. Nó cho một giá trị $\alpha_f(n)$ với mỗi $f \colon d \to c$ và $n \in \mathbb{N}$, với $\alpha_{f h}(n) = \alpha_f(n)$, vì phép hạn chế trong một tiền bó hằng là ánh xạ đồng nhất. Vì vậy $\alpha_f = \alpha_{1_c}$, và mọi hàm $\alpha_{1_c} \colon \mathbb{N} \to \{ 0, 1 \}$ đều xuất hiện. Phép hạn chế giữ nguyên $\alpha_{1_c}$.
2. Cho $\alpha \in \{ 0, 1 \}^{\mathbb{N}}$ tại giai đoạn $c$. Trong $\mathsf{Set}$, hoặc $\alpha(n) = 1$ với một $n$ nào đó, và khi đó $\exists n \, (\alpha(n) = 1)$ đúng tại $c$ với nhân chứng $n$, hoặc $\alpha(n) = 0$ với mọi $n$. Trong trường hợp thứ hai, $\forall n \, (\alpha(n) = 0)$ đúng tại $c$, vì mỗi giai đoạn $d$ và mỗi $n \in N(d) = \mathbb{N}$ cho $\alpha(n) = 0$. Phép hạn chế không thay đổi $\alpha$, nên câu đúng tại mọi giai đoạn. Luật bài trung mà ta đã dùng là luật của $\mathsf{Set}$, bên ngoài topos.
3. Cây không phải là một grupoit, nên topos không phải là topos Boole (@thm:pshf-boolean).
:::

::: solution exr:intl-countable-choice
Tại giai đoạn $d$, $(\mathsf{y}(c) \times \Delta \mathbb{N})(d) = \mathcal{C}(d, c) \times \mathbb{N}$, nên $\mathsf{y}(c) \times \Delta \mathbb{N}$ là tổng của $\mathbb{N}$ bản sao của $\mathsf{y}(c)$. Các ánh xạ đi ra từ một tổng là các họ ánh xạ, và các ánh xạ $\mathsf{y}(c) \to X$ là các phần tử của $X(c)$ theo @thm:yon-lemma. Vì vậy $X^N(c) \cong X(c)^{\mathbb{N}}$, tự nhiên theo $c$ và theo $X$. Theo tính tự nhiên theo $X$, $e^N$ tại $c$ là $e_c^{\mathbb{N}}$. Nếu $e$ là một toàn cấu, mỗi $e_c$ là toàn ánh (@prop:pshf-mono-epi), và tiên đề chọn đếm được trong $\mathsf{Set}$ làm cho $e_c^{\mathbb{N}}$ là toàn ánh. Vì vậy $e^N$ là một toàn cấu. Trong $\mathsf{Sh}(\mathbb{R})$, vật $N$ là bó các hàm hằng địa phương, không phải $\Delta \mathbb{N}$, và phép tính này không còn đúng.
:::

::: solution exr:intl-lean-diaconescu
Các vị từ `U` và `V` là các tập con $U_0$ và $U_1$, với `false` cho $0$ và `true` cho $1$. `Classical.choose` đóng vai nghịch đảo phải $s$. Bước `same` là bước “$p$ cho $U_0 = U_1$, nên $a = b$”, với `funext` và `propext` làm tính ngoại diên. `Bool.noConfusion` cho $\neg (0 = 1)$.

```lean
/-- Excluded middle from the axiom of choice, by the argument of Diaconescu.
The two subsets of `Bool` are `U = {b | b = false ∨ p}` and
`V = {b | b = true ∨ p}`. No use of `Classical.em` or of decidability. -/
theorem em_of_choice (p : Prop) : p ∨ ¬p :=
  let U (b : Bool) : Prop := b = false ∨ p
  let V (b : Bool) : Prop := b = true ∨ p
  have exU : ∃ b, U b := ⟨false, Or.inl rfl⟩
  have exV : ∃ b, V b := ⟨true, Or.inl rfl⟩
  let u : Bool := Classical.choose exU
  let v : Bool := Classical.choose exV
  have hu : U u := Classical.choose_spec exU
  have hv : V v := Classical.choose_spec exV
  -- If p holds, then U = V, so the two choices agree.
  have same : p → u = v := fun hp =>
    have hUV : U = V := funext fun b =>
      propext ⟨fun _ => Or.inr hp, fun _ => Or.inr hp⟩
    have h : ∀ eU eV, @Classical.choose _ U eU = @Classical.choose _ V eV := by
      rw [hUV]; intros; rfl
    h exU exV
  match hu, hv with
  | Or.inr h, _ => Or.inl h
  | _, Or.inr h => Or.inl h
  | Or.inl hf, Or.inl ht =>
    -- Here u = false and v = true, so p fails.
    Or.inr fun hp => by
      have h := same hp
      rw [hf, ht] at h
      exact Bool.noConfusion h

#print axioms em_of_choice
```

Tệp này biên dịch được trên máy thử nghiệm của chúng tôi mà không cần lệnh `import` nào. Dòng cuối báo các tiên đề `propext`, `Classical.choice` và `Quot.sound`. Tiên đề cuối cùng đi vào qua `funext`.
:::

::: solution exr:intl-group-iac
1. Với một vật duy nhất, $\mathsf{y}(*)$ là $G$ tác động lên chính nó bằng phép nhân bên phải, nên $Y^A$ là tập các ánh xạ $\varphi \colon G \times A \to Y$ giao hoán với tác động. Một ánh xạ như vậy có $\varphi(g, a) = \varphi_0(a \cdot g^{-1}) \cdot g$ với $\varphi_0 = \varphi(1, -)$, và mỗi hàm $\varphi_0 \colon A \to Y$ xác định một $\varphi$ như vậy bằng công thức này. Tác động $(\varphi \cdot h)(g, a) = \varphi(h g, a)$ trở thành $(\varphi_0 \cdot h)(a) = \varphi_0(a \cdot h^{-1}) \cdot h$, đó là phép liên hợp.
2. $e^A$ là phép hợp thành với $e$ trên $\varphi$, nên trên $\varphi_0$ nó là $\varphi_0 \mapsto e \varphi_0$. Nếu $e$ là toàn ánh, hãy chọn một hàm $\sigma \colon Y \to X$ với $e \sigma = 1_Y$, hàm này không nhất thiết giao hoán với tác động. Mỗi $\psi_0 \colon A \to Y$ bằng $e (\sigma \psi_0)$. Vì vậy $e^A$ là toàn ánh.
3. Các toàn cấu giữa các tiền bó là các ánh xạ toàn ánh tại mỗi giai đoạn (@prop:pshf-mono-epi), nên $e^A$ là một toàn cấu, và tiên đề chọn nội tại thỏa mãn. Toàn cấu $G \to 1$ không có nghịch đảo phải khi $G \neq 1$ (@ex:intl-group-choice), nên tiên đề chọn ngoại tại không thỏa mãn.
:::

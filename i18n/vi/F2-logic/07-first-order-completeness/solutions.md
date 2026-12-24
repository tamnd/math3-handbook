---
title: Lời giải
source: content/F2-logic/07-first-order-completeness/solutions.md
source_hash: "71870826"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:henk-statement
1. Trong một mô hình của $\forall x \, P(x)$, mỗi phần tử nằm trong $P$, nên $\exists x \, \neg P(x)$ sai. Lý thuyết không có mô hình nào, nên theo dạng (B) nó không phi mâu thuẫn.
2. $T$ không thể suy dẫn ra $\forall x \, \forall y \, (x = y)$: theo tính đúng đắn, câu đó sẽ đúng trong mô hình hai phần tử. $T$ có suy dẫn ra phủ định của câu đó hay không thì tùy vào $T$. Lý thuyết $\{\exists x \, \exists y \, \neg (x = y)\}$ suy dẫn ra nó, còn một lý thuyết có một mô hình một phần tử thì không.
3. Bước 4. Một mở rộng phi mâu thuẫn tối đại của lý thuyết, được dựng mà không có nhân chứng, chứa $\exists x \, P(x)$ và $\neg P(t)$ với mỗi hạng thức đóng $t$. Mô hình hạng thức của nó làm $P$ rỗng, nên $\exists x \, P(x)$ sai trong đó.
:::

::: answer chk:henk-witnesses
1. Câu $\exists x \, (x = c_{\exists x \, P(x)})$ nằm trong $\mathcal{L}_1$ và không nằm trong $\mathcal{L}_0$, nên nhân chứng của nó nằm trong $\mathcal{L}_2$. Câu $\exists x \, \exists y \, \neg (x = y)$ nằm trong $\mathcal{L}_0$, nên nhân chứng của nó nằm trong $\mathcal{L}_1$.
2. $S$ phi mâu thuẫn, vì $\{0, 1\}$ với $c = 0$ và $P = \{1\}$ là một mô hình. Với tiên đề $\exists x \, P(x) \to P(c)$, ${\to}\mathrm{E}$ cho $P(c)$, và cùng với $\neg P(c)$ điều này cho $\bot$.
3. Chứng minh thay $c$ bằng $y$ và sau đó dùng ${\forall}\mathrm{E}$ với hạng thức $x$ để quay về từ $\varphi[y/x]$ tới $\varphi$. Nếu $y$ xuất hiện ràng buộc trong $\varphi$, như trong $\exists y \, \neg (x = y)$, thì $\varphi[y/x]$ bắt giữ $y$: nó sẽ là $\exists y \, \neg (y = y)$, và $y$ không thế được cho $x$.
:::

::: answer chk:henk-maximal
1. Có. $\neg (a = b) \in T^{*}$, và tính đối xứng cho $T^{*} \vdash \neg (b = a)$, nên ${\exists}\mathrm{I}$ cho $\exists x \, \neg (x = a)$, câu này nằm trong $T^{*}$ theo phần 1. Hạng thức $t = b$ có $\neg (b = a) \in T^{*}$.
2. Theo phần 3, $\sigma \in T^{*}$ hoặc $\neg \sigma \in T^{*}$. Trong cả hai trường hợp, phần 5 cho $\sigma \vee \neg \sigma \in T^{*}$.
3. Chiều từ phải sang trái. Nó dùng phần 7 theo chiều từ trái sang phải, chiều cần đến nhân chứng.
:::

::: answer chk:henk-term-model
1. $10 - 1 = 9$ chia hết cho $3$, nên $f^{10}(c) \in [f(c)]$.
2. Vô hạn. Các lớp là $\{f^n(c), f^n(d)\}$ với $n \geq 0$. Chúng khác nhau, vì $\mathbb{N}$ với $c = d = 0$ và $f$ là ánh xạ $n \mapsto n + 1$ là một mô hình của $T$ trong đó $f^n(c)$ có giá trị $n$.
3. $f^{\mathfrak{B}}$ phải được định nghĩa trên mỗi lớp, kể cả ở chỗ không hạng thức nào của $S$ cho một giá trị. Với $S$ có độ sâu $d$ trong $\{c, f\}$, hạng thức $v = f^d(c)$ nằm trong $S$, còn $f(v)$ thì không, nên $f^{\mathfrak{B}}([v])$ cần một giá trị. Có $\star$ thì ta không cần quyết định đó là lớp nào.
:::

::: answer chk:henk-completeness
1. Các phần 1, 3 và 7, và phần 1 của @prop:fnd-quantifier-negation.
2. Từ các nhân chứng của $\mathcal{L}^{+}$, chẳng hạn nhân chứng của $\exists x \, (x = x)$, là một câu của mọi ngôn ngữ.
3. Nếu $\sigma$ không hằng đúng logic, thì $\neg \sigma$ có một mô hình, nên $\{\neg \sigma\}$ phi mâu thuẫn theo @cor:fnd-consistent-if-model. Theo @cor:henk-countable-model, nó có một mô hình đếm được, trong đó $\sigma$ sai.
:::

::: answer chk:henk-consequences
1. Có vô hạn xâu bắt đầu bằng $\forall$, nên chương trình sẽ không bao giờ tới được một xâu bắt đầu bằng ký hiệu khác, như phần lớn các phép suy dẫn. Theo thứ tự độ dài, mỗi xâu chỉ có hữu hạn xâu đứng trước nó.
2. Câu đó hằng đúng logic: một miền không rỗng, nên $\exists x \, (x = x)$ đúng trong mỗi cấu trúc, và phép kéo theo cũng vậy. Theo @prop:henk-listable, chương trình in nó ra.
3. Chạy chương trình liệt kê các hệ quả của $T$ và đợi tới khi nó in ra $\sigma$ hoặc $\neg \sigma$. Một trong hai câu sẽ xuất hiện, vì $T$ quyết định $\sigma$. Trả lời có với $\sigma$ và không với $\neg \sigma$. Câu trả lời đúng, vì một $T$ phi mâu thuẫn không suy dẫn ra cả hai.
:::

## Bài tập

::: solution exr:henk-closed-terms
1. Độ sâu nhiều nhất $1$: $c$ và $f(c)$. Độ sâu nhiều nhất $2$: ba hạng thức.
2. Độ sâu nhiều nhất $1$: $a$, $b$, $g(a, a)$, $g(a, b)$, $g(b, a)$ và $g(b, b)$. Độ sâu nhiều nhất $2$: $2 + 6^2 = 38$ hạng thức.
3. Ngôn ngữ không có ký hiệu hằng, nên nó không có hạng thức đóng nào. Câu $\exists x \, P(x)$ nằm trong $\mathcal{L}_0$ và nhận một nhân chứng $c$ trong $\mathcal{L}_1$. Các hạng thức đóng của $\mathcal{L}_1$ là $f^n(d)$ với $n \geq 0$ và mỗi nhân chứng $d$ của $\mathcal{L}_1$, mỗi nhân chứng ứng với một câu $\exists$ của $\mathcal{L}$.
:::

::: solution exr:henk-two-constants
Theo tính tương đẳng, $T \vdash f^{n + 1}(a) = f^n(b)$ với mỗi $n$. Các lớp là $\{a\}$ và $\{f^n(b), f^{n + 1}(a)\}$ với $n \geq 0$, và $f^{\mathfrak{A}_T}$ đưa $[a]$ tới $[b]$ và $[f^n(b)]$ tới $[f^{n + 1}(b)]$. Các lớp này khác nhau: $\mathbb{N}$ với $a = 0$, $b = 1$ và $f$ là ánh xạ $n \mapsto n + 1$ là một mô hình của $T$ trong đó $a$ có giá trị $0$ và $f^n(b)$ có giá trị $n + 1$. Cùng mô hình đó chỉ ra $T \nvdash a = b$. $\mathfrak{A}_T$ là một mô hình của $T$ theo phần 3 của @prop:henk-well-defined.
:::

::: solution exr:henk-two-derivations
Thứ nhất: giả thiết $[\neg \alpha]^1$ và $[\alpha]^2$. ${\to}\mathrm{E}$ cho $\bot$, ${\bot}\mathrm{E}$ cho $\beta$, và ${\to}\mathrm{I}^2$ cho $\alpha \to \beta$. Cùng với $\neg (\alpha \to \beta)$, ${\to}\mathrm{E}$ cho $\bot$, và RAA$^1$ cho $\alpha$. Thứ hai: từ $\beta$, ${\to}\mathrm{I}$ không rút bỏ lá nào cho $\alpha \to \beta$, và ${\to}\mathrm{E}$ cùng với $\neg (\alpha \to \beta)$ cho $\bot$. Chỉ phép suy dẫn thứ nhất dùng RAA.
:::

::: solution exr:henk-not-model
Hạng thức đóng duy nhất là $c$, nên mô hình hạng thức có một phần tử $[c]$. $T \nvdash P(c)$, vì $T$ chứa $\neg P(c)$ và phi mâu thuẫn (một mô hình: $\{0, 1\}$ với $c = 0$ và $P = \{1\}$). Vậy $P^{\mathfrak{A}_T}$ rỗng, và $\exists x \, P(x)$ sai. Bước 1 và bước 2 đã bị bỏ qua. Bước 1 sẽ thêm một nhân chứng $d$ với $P(d)$.
:::

::: solution exr:henk-witness-tree
Phần bên trái: từ $\chi$, ${\forall}\mathrm{E}$ với hạng thức $y$ cho $\neg (\exists x \, P(x) \to P(y))$, và phép suy dẫn thứ nhất của @exr:henk-two-derivations cho $\exists x \, P(x)$. Phần bên phải: từ $\chi$, ${\forall}\mathrm{E}$ với hạng thức $x$ cho $\neg (\exists x \, P(x) \to P(x))$. Từ $[P(x)]^1$, ${\to}\mathrm{I}$ không rút bỏ lá nào cho $\exists x \, P(x) \to P(x)$, và ${\to}\mathrm{E}$ cho $\bot$. Gốc là ${\exists}\mathrm{E}^1$ với phần bên trái làm tiền đề chính và phần bên phải làm tiền đề phụ, và nó kết luận $\bot$. Biến $x$ không tự do trong $\bot$, và giả thiết mở còn lại của tiền đề phụ là câu $\chi$.
:::

::: solution exr:henk-numerals
Các hạng thức đóng là $S^n(0)$ với $n \geq 0$. Nếu $m \neq n$ thì $\nvdash S^m(0) = S^n(0)$, vì phương trình này sai trong $\mathbb{N}$. Vậy mỗi lớp có một hạng thức, và $[S^n(0)] \mapsto n$ là một song ánh. Nó đưa $0^{\mathfrak{A}}$ tới $0$, và đưa $S^{\mathfrak{A}}([S^n(0)]) = [S^{n + 1}(0)]$ tới $n + 1$, nên nó là một đẳng cấu. Câu $\forall x \, \neg (S(x) = 0)$ đúng trong $\mathbb{N}$. Trong mô hình hạng thức của $\{S(S(0)) = 0\}$, phần tử $[S(0)]$ có $S^{\mathfrak{A}}([S(0)]) = [S(S(0))] = [0]$, nên câu đó sai.
:::

::: solution exr:henk-witness-semantic
Đặt $\mathfrak{B}_0 = \mathfrak{B}$. Cho một mở rộng $\mathfrak{B}_n$ lên $\mathcal{L}_n$, ta diễn giải mỗi nhân chứng mới $c_\sigma$ của một câu $\sigma = \exists x \, \varphi$ của $\mathcal{L}_n$. Nếu $\mathfrak{B}_n \models \sigma$, chọn một phần tử $a$ tại đó $\varphi$ đúng, và cho $c_\sigma$ chỉ phần tử đó. Nếu không, cho $c_\sigma$ chỉ một phần tử bất kỳ. Theo bổ đề thế, $\varphi[c_\sigma/x]$ đúng trong $\mathfrak{B}_{n + 1}$ đúng khi $\varphi$ đúng tại giá trị của $c_\sigma$. Vậy tiên đề nhân chứng của $\sigma$ đúng trong $\mathfrak{B}_{n + 1}$. Hợp của các mở rộng là $\mathfrak{B}^{+}$, và các câu của mỗi $\mathcal{L}_n$ giữ nguyên chân trị trong đó. Chứng minh này chọn một phần tử cho mỗi nhân chứng, việc này cần tiên đề chọn khi miền không đếm được. Nó bắt đầu từ một mô hình của $T$, mà sự tồn tại của một mô hình lại chính là điều định lý đầy đủ phải chứng minh.
:::

::: solution exr:henk-no-witness
$T^{*}$ phi mâu thuẫn, vì $\mathfrak{B}$ là một mô hình (@cor:fnd-consistent-if-model). Nếu $\sigma \notin T^{*}$ thì $\neg \sigma$ đúng trong $\mathfrak{B}$, nên $\neg \sigma \in T^{*}$ và $T^{*} \cup \{\sigma\}$ mâu thuẫn. $\exists x \, P(x)$ đúng trong $\mathfrak{B}$, vì $1 \in P^{\mathfrak{B}}$. Hạng thức đóng duy nhất là $c$, và $P(c)$ sai trong $\mathfrak{B}$. Nhân chứng khả dĩ duy nhất là $c$, và $\exists x \, P(x) \to P(c)$ sai trong $\mathfrak{B}$, nên $T^{*}$ không suy dẫn ra nó.
:::

::: solution exr:henk-equational
Với mỗi phương trình $t = u$ của $E$, ta có $E \vdash t = u$, nên $\mathfrak{A}_E \models t = u$ theo phần 3 của @prop:henk-well-defined. Vậy $\mathfrak{A}_E \models E$. Nếu $E \models t = u$ thì $\mathfrak{A}_E \models t = u$, và phần 3 cho $E \vdash t = u$. Với một câu $\sigma$ không phải câu nguyên tử, việc $\sigma$ đúng trong $\mathfrak{A}_E$ không nhất thiết cho $E \vdash \sigma$. Với $E = \varnothing$ trong ngôn ngữ $\{c\}$, mô hình hạng thức có một phần tử, nên $\forall x \, \forall y \, (x = y)$ đúng trong đó. Nhưng $\nvdash \forall x \, \forall y \, (x = y)$, theo tính đúng đắn và một mô hình có hai phần tử.
:::

::: solution exr:henk-compute
Với tập thứ nhất, độ sâu $3$ là quá nhỏ: $f^5(c)$ có độ sâu $5$, và `Closure` trả về một lỗi. Ở độ sâu $5$ chỉ có một lớp: $f^5(c) = f^2(f^3(c))$ và $f^3(c) = c$ cho $f^2(c) = c$, và cùng với $f^3(c) = c$ điều này cho $f(c) = c$. Với tập thứ hai ở độ sâu $1$ có bốn lớp: $\{a, g(a, b)\}$, $\{b, g(a, a)\}$, $\{g(b, a)\}$ và $\{g(b, b)\}$. Ở độ sâu $3$, $1446$ hạng thức chia thành $256$ lớp. Hàm quyết định lấy $d$ là độ sâu lớn nhất của $t$, $u$ và các hạng thức của $E$, rồi gọi `Closure` và `Same`. Khi câu trả lời là không, nó trả về `Structure`, và `Value` cho hai vế của mỗi phương trình của $E$ cùng một giá trị, còn $t$ và $u$ nhận hai giá trị khác nhau.
:::

::: solution exr:henk-truth-lemma-fails
Hạng thức đóng duy nhất là $c$, nên $\mathfrak{A}_{T^{*}}$ có một phần tử $[c]$, và $P^{\mathfrak{A}}$ rỗng, vì $P(c) \notin T^{*}$. Trường hợp $\exists$ hỏng, vì phần 7 của @prop:henk-maximal-properties hỏng theo chiều từ trái sang phải. $\sigma = \exists x \, P(x)$ nằm trong $T^{*}$ và sai trong mô hình hạng thức. $\tau = \forall x \, \forall y \, (x = y)$ đúng trong mô hình hạng thức và không nằm trong $T^{*}$, vì $\mathfrak{B}$ có hai phần tử.
:::

::: solution exr:henk-compactness
1. Một phép suy dẫn ra $\bot$ từ $T$ có hữu hạn giả thiết mở, và chúng tạo thành một tập con hữu hạn của $T$ suy dẫn ra $\bot$.
2. Mỗi tập con hữu hạn có một mô hình, nên nó phi mâu thuẫn theo @cor:fnd-consistent-if-model. Theo phần 1, $T$ phi mâu thuẫn, và theo @thm:henk-model-existence nó có một mô hình.
3. Đặt $T' = T \cup \{\lambda_n : n \geq 1\}$. Một tập con hữu hạn của $T'$ nằm trong $T \cup \{\lambda_1, \dots, \lambda_N\}$ với một $N$ nào đó, và một mô hình của $T$ có ít nhất $N$ phần tử là một mô hình của tập đó, theo @prop:fol-at-least-n. Theo phần 2, $T'$ có một mô hình, và mô hình này vô hạn theo phần 3 của @prop:fol-at-least-n.
:::

::: solution exr:henk-no-equality
Gọi $T^{*}$ là một lý thuyết Henkin phi mâu thuẫn tối đại. Miền là tập các hạng thức đóng của $\mathcal{L}^{+}$, với $c^{\mathfrak{A}} = c$, $f^{\mathfrak{A}}(t_1, \dots, t_n) = f(t_1, \dots, t_n)$, và $R^{\mathfrak{A}}$ là tập các bộ có $R(t_1, \dots, t_n) \in T^{*}$. Không có gì cần xác định tốt, nên không cần đến @prop:henk-congruence, đẳng thức $t^{\mathfrak{A}} = t$ có ngay, và bổ đề chân trị mất đi trường hợp phương trình. Ngôn ngữ $\mathcal{L}^{+}$ có vô hạn nhân chứng, cho các câu $\exists x \, P(x)$, $\exists x \, (P(x) \wedge P(x))$, v.v., và mỗi nhân chứng là một phần tử khác nhau. Vậy miền vô hạn. Cho một cấu trúc $\mathfrak{B}$, gọi $\mathfrak{B}'$ là cấu trúc có hai bản sao của mỗi phần tử, với mỗi quan hệ đúng khi nó đúng với các phần tử gốc. Bằng quy nạp theo công thức, $\mathfrak{B}$ và $\mathfrak{B}'$ thỏa cùng các công thức không có đẳng thức, dưới các phép gán ứng mỗi bản sao với phần tử gốc. Cấu trúc $\mathfrak{B}'$ không bao giờ có đúng một phần tử, nên không câu nào không có đẳng thức nói được “có nhiều nhất một phần tử”.
:::

::: solution exr:henk-free-variables
Với mỗi biến $x$ tự do trong $\Gamma$ hoặc $\varphi$, lấy một hằng mới $c_x$, và viết $\psi'$ cho $\psi$ trong đó mỗi $x$ tự do được thay bằng $c_x$. Khi đó $\Gamma' \models \varphi'$. Một cấu trúc cho ngôn ngữ lớn hơn thỏa $\Gamma'$ thì thỏa $\Gamma$ dưới phép gán $s(x) = c_x^{\mathfrak{A}}$, theo bổ đề thế, nên nó thỏa $\varphi$ dưới $s$, và do đó thỏa $\varphi'$. Ngôn ngữ lớn hơn đếm được, nên @thm:henk-completeness cho một phép suy dẫn ra $\varphi'$ từ hữu hạn câu $\gamma'_1, \dots, \gamma'_k$ trong $\Gamma'$. Theo ${\to}\mathrm{I}$, $\vdash \gamma'_1 \to (\cdots \to (\gamma'_k \to \varphi') \cdots)$. Thay mỗi $c_x$ bằng một biến $z_x$ không xuất hiện ở đâu trong phép suy dẫn, theo @lem:henk-new-constant. Rồi ${\forall}\mathrm{I}$ trên mỗi $z_x$ và ${\forall}\mathrm{E}$ với hạng thức $x$ đưa về $\vdash \gamma_1 \to (\cdots \to \varphi)$. Hạng thức $x$ thế được, vì $z_x$ chỉ đứng ở những chỗ $x$ tự do. Cuối cùng ${\to}\mathrm{E}$ với $\gamma_1, \dots, \gamma_k$ cho $\Gamma \vdash \varphi$.
:::

::: solution exr:henk-henkin
Mỗi bước thêm nhiều nhất hai câu, nên $T_n$ dùng hữu hạn hằng trong các $d_k$. Công thức $\varphi$ cũng hữu hạn, nên có một $d_k$ chưa dùng. Nếu $T_n \cup \{\exists x \, \varphi\}$ phi mâu thuẫn thì theo @lem:henk-one-witness, $T_n \cup \{\exists x \, \varphi, \exists x \, \varphi \to \varphi[d_k/x]\}$ cũng vậy, và tập này suy dẫn ra $\varphi[d_k/x]$. Vậy $T_{n + 1}$ phi mâu thuẫn. Hợp phi mâu thuẫn và tối đại như trong @thm:psc-lindenbaum. Nó là một lý thuyết Henkin: một câu $\exists x \, \varphi$ là một $\sigma_n$ nào đó. Nếu câu đó đã được thêm vào, thì $\varphi[d_k/x]$ với một $d_k$ nào đó được thêm cùng với nó. Nếu không, $\neg \exists x \, \varphi \in T^{*}$, và khi đó $T^{*} \vdash \exists x \, \varphi \to \varphi[d_0/x]$. Trong biến thể này, các nhân chứng không gắn trước với các câu, và ngôn ngữ được cố định trước khi việc xây dựng bắt đầu.
:::

::: solution exr:henk-godel
Gọi $A$ là tập các câu $\varphi(t_i, t_{i + 1})$ với $i \geq 0$, đọc như các công thức mệnh đề với các câu nguyên tử là biến. Một tập con hữu hạn của $A$ nằm trong hội ứng với một $n$ nào đó, hội này thỏa được, nên theo @thm:psc-compactness có một phép gán $v$ làm mọi câu của $A$ đúng. Gọi $\mathfrak{A}$ là cấu trúc có miền $\mathbb{N}$, với $t_i$ chỉ $i$ và $c = t_0$ chỉ $0$, và với $R^{\mathfrak{A}}$ là các bộ $(i_1, \dots, i_m)$ mà $v$ làm $R(t_{i_1}, \dots, t_{i_m})$ đúng. Khi đó mỗi câu nguyên tử theo các $t_i$ có chân trị mà $v$ gán cho nó, và bằng quy nạp, mỗi câu không có lượng từ cũng vậy. Với mỗi $i$, $\varphi(t_i, t_{i + 1})$ đúng, nên $i$ có phần tử $i + 1$ làm nhân chứng cho $\exists y$, và $\mathfrak{A} \models \sigma$.
:::

::: solution exr:henk-hintikka
Lấy miền là tập các hạng thức đóng, mỗi hạng thức chỉ chính nó, và gọi $R^{\mathfrak{A}}$ là tập các bộ có $R(t_1, \dots, t_n) \in H$. Chứng minh bằng quy nạp theo số phép nối và lượng từ: nếu $\sigma \in H$ thì $\mathfrak{A} \models \sigma$, và nếu $\neg \sigma \in H$ thì $\mathfrak{A} \not\models \sigma$. Mỗi trường hợp dùng một điều kiện của định nghĩa. Bổ đề chân trị dùng phần 1 của @prop:henk-maximal-properties, tính đóng dưới $\vdash$, và phần 3, phần nói rằng $T^{*}$ quyết định mỗi câu. Một tập Hintikka không có tính chất nào trong hai tính chất đó. Vì thế bổ đề của nó có một chiều cho $\sigma$ và một chiều cho $\neg \sigma$, và không có “khi và chỉ khi”.
:::

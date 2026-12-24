---
title: Bài tập
source: content/F2-logic/07-first-order-completeness/exercises.md
source_hash: "ce3c83e8"
translator: agent
reviewed_by: ""
---

::: exercise exr:henk-closed-terms {level=1}
Đếm các hạng thức đóng có độ sâu nhiều nhất $2$ trong mỗi ngôn ngữ, và liệt kê các hạng thức có độ sâu nhiều nhất $1$.

1. $\{c, f\}$ với một ký hiệu hằng $c$ và một ký hiệu hàm một ngôi $f$.
2. $\{a, b, g\}$ với hai ký hiệu hằng và một ký hiệu hàm hai ngôi $g$.
3. $\{f, P\}$ với một ký hiệu hàm một ngôi và một ký hiệu quan hệ một ngôi. Nhân chứng của $\exists x \, P(x)$ trong tầng $\mathcal{L}_1$ là gì, và $\mathcal{L}_1$ có những hạng thức đóng nào?
:::

::: exercise exr:henk-two-constants {level=1}
Cho $\mathcal{L}' = \{a, b, f\}$ với các ký hiệu hằng $a$ và $b$ và một ký hiệu hàm một ngôi $f$, và cho $T = \{f(a) = b\}$. Hãy mô tả các lớp của $\sim_T$ và hàm $f^{\mathfrak{A}_T}$. $\mathfrak{A}_T$ có phải là một mô hình của $T$ không? Hãy dùng một mô hình của $T$ và tính đúng đắn để chỉ ra rằng $T \nvdash a = b$.
:::

::: exercise exr:henk-two-derivations {level=1}
Hãy đưa ra các phép suy dẫn của $\neg (\alpha \to \beta) \vdash \alpha$ và $\neg (\alpha \to \beta), \beta \vdash \bot$ bằng các quy tắc của Chương 3. Phép suy dẫn nào dùng RAA?
:::

::: exercise exr:henk-not-model {level=1}
Trong ngôn ngữ $\{c, P\}$, hãy tìm mô hình hạng thức của $T = \{\exists x \, P(x), \neg P(c)\}$. Chứng minh rằng nó không phải là một mô hình của $T$. Bước nào của kế hoạch trong @sec:henk-statement đã bị bỏ qua?
:::

::: exercise exr:henk-witness-tree {level=2}
Hãy viết ra phép suy dẫn của $\chi \vdash \bot$ trong chứng minh của @lem:henk-one-witness với $\varphi = P(x)$ và $\chi = \forall y \, \neg (\exists x \, P(x) \to P(y))$, dưới dạng một cây. Đánh dấu bước ${\exists}\mathrm{E}$ và kiểm tra điều kiện của nó.
:::

::: exercise exr:henk-numerals {level=2}
Cho $\mathcal{L}' = \{0, S\}$ với một ký hiệu hằng $0$ và một ký hiệu hàm một ngôi $S$. Chứng minh rằng mô hình hạng thức của lý thuyết rỗng đẳng cấu với $(\mathbb{N}, 0, n \mapsto n + 1)$. Sau đó hãy tìm một câu của $\mathcal{L}'$ đúng trong $\mathbb{N}$ và sai trong mô hình hạng thức của lý thuyết $\{S(S(0)) = 0\}$.
:::

::: exercise exr:henk-witness-semantic {level=2}
Cho $\mathfrak{B}$ là một mô hình của một lý thuyết $T$ trong $\mathcal{L}$. Chứng minh rằng $\mathfrak{B}$ có thể được mở rộng thành một cấu trúc $\mathfrak{B}^{+}$ cho $\mathcal{L}^{+}$ là một mô hình của $T \cup W$. Hãy định nghĩa các diễn giải của các nhân chứng theo từng tầng. Chứng minh phải chọn ở đâu? Vì sao lập luận này không chứng minh được @thm:henk-witness-conservative cho một lý thuyết mà ta chưa biết mô hình nào?
:::

::: exercise exr:henk-no-witness {level=2}
Trong ngôn ngữ $\{c, P\}$, cho $\mathfrak{B}$ có miền $\{0, 1\}$ với $c^{\mathfrak{B}} = 0$ và $P^{\mathfrak{B}} = \{1\}$, và cho $T^{*}$ là tập các câu đúng trong $\mathfrak{B}$. Chứng minh rằng $T^{*}$ là một lý thuyết phi mâu thuẫn tối đại, rằng $\exists x \, P(x) \in T^{*}$, và rằng $P(t) \notin T^{*}$ với mỗi hạng thức đóng $t$. Vậy $T^{*}$ không phải là một lý thuyết Henkin.
:::

::: exercise exr:henk-equational {level=2}
Cho $E$ là một tập các đẳng thức đóng trong một ngôn ngữ có ít nhất một ký hiệu hằng và không có ký hiệu quan hệ nào. Chứng minh rằng mô hình hạng thức $\mathfrak{A}_E$ là một mô hình của $E$. Từ đó kết luận, không dùng định lý đầy đủ, rằng $E \models t = u$ kéo theo $E \vdash t = u$ với các hạng thức đóng $t$ và $u$. Vì sao lập luận này không dùng được cho câu $\forall x \, (f(x) = x)$ thay cho một đẳng thức đóng?
:::

::: exercise exr:henk-compute {level=2 compute=true}
Với `Closure` của examples/F2/termmodel, hãy tính các lớp cho $E = \{f^3(c) = c, f^5(c) = c\}$ ở độ sâu $5$, và cho $E = \{g(a, b) = a, g(a, a) = b\}$ với $g$ hai ngôi ở các độ sâu $1$ và $3$. Vì sao lần gọi thứ nhất thất bại ở độ sâu $3$? Sau đó hãy viết một hàm nhận $E$ và hai hạng thức đóng $t$ và $u$, lấy $d$ là độ sâu lớn nhất của các hạng thức này, và quyết định $E \vdash t = u$ hay không theo @prop:henk-closure-correct. Với câu trả lời phủ định, hãy cho hàm trả về cấu trúc của `Structure` và kiểm tra bằng `Value` của examples/F2/fol rằng cấu trúc đó là một mô hình của $E$ trong đó $t = u$ sai.
:::

::: exercise exr:henk-truth-lemma-fails {level=3}
Cho $T^{*}$ là lý thuyết của @exr:henk-no-witness. Hãy mô tả mô hình hạng thức $\mathfrak{A}_{T^{*}}$, và tìm trường hợp của chứng minh @thm:henk-truth-lemma không đúng cho nó. Hãy tìm một câu $\sigma$ với $\sigma \in T^{*}$ và $\mathfrak{A}_{T^{*}} \not\models \sigma$, và một câu $\tau$ với $\tau \notin T^{*}$ và $\mathfrak{A}_{T^{*}} \models \tau$.
:::

::: exercise exr:henk-compactness {level=3}
Cho $\mathcal{L}$ đếm được.

1. Chứng minh rằng một lý thuyết phi mâu thuẫn nếu mỗi tập con hữu hạn của nó phi mâu thuẫn.
2. Dùng @cor:henk-strong-completeness để chứng minh định lý compact: nếu mỗi tập con hữu hạn của một lý thuyết $T$ có một mô hình, thì $T$ có một mô hình.
3. Một lý thuyết $T$ có một mô hình có ít nhất $n$ phần tử với mỗi $n$. Chứng minh rằng $T$ có một mô hình vô hạn. Hãy dùng các câu $\lambda_n$ của @prop:fol-at-least-n.
:::

::: exercise exr:henk-no-equality {level=3}
Cho các công thức không có ký hiệu đẳng thức, và cho các quy tắc là các quy tắc của Chương 6 trừ ${=}\mathrm{I}$ và ${=}\mathrm{E}$. Hãy chứng minh định lý tồn tại mô hình cho hệ tính toán này bằng một mô hình hạng thức có miền chính là tập các hạng thức đóng, không lấy thương. Những bước nào của chương này trở nên ngắn hơn? Chứng minh rằng miền của mô hình hạng thức này luôn vô hạn, kể cả với lý thuyết $\{\forall x \, \forall y \, (P(x) \leftrightarrow P(y))\}$ trong $\{P\}$, là lý thuyết có một mô hình một phần tử. Vì sao không câu nào không có đẳng thức có thể nói rằng một cấu trúc có nhiều nhất một phần tử?
:::

::: exercise exr:henk-free-variables {level=3}
Với một tập công thức $\Gamma$, $\Gamma \models \varphi$ nghĩa là mỗi cấu trúc và phép gán thỏa mỗi công thức của $\Gamma$ đều thỏa $\varphi$. Chứng minh rằng $\Gamma \models \varphi$ kéo theo $\Gamma \vdash \varphi$, với một ngôn ngữ đếm được. Hãy thay mỗi biến $x$ tự do trong $\Gamma$ hoặc $\varphi$ bằng một hằng mới $c_x$, áp dụng @thm:henk-completeness, rồi quay về bằng @cor:henk-new-constant.
:::

::: exercise exr:henk-henkin {level=4 source=henkin1949}
Hãy đọc chứng minh của [@henkin1949] và so sánh cách dựng các nhân chứng của nó với @def:henk-witness. Sau đó chứng minh biến thể sau. Thêm vào $\mathcal{L}$ một danh sách $d_0, d_1, d_2, \dots$ các hằng mới, và liệt kê các câu $\sigma_0, \sigma_1, \dots$ của ngôn ngữ lớn hơn. Dựng $T_{n + 1}$ từ $T_n$ như trong @thm:henk-lindenbaum. Ngoài ra, khi $\sigma_n = \exists x \, \varphi$ được thêm vào, thêm cả $\varphi[d_k/x]$ với $d_k$ đầu tiên không xuất hiện trong $T_n$ lẫn trong $\varphi$. Chứng minh rằng một $d_k$ như vậy tồn tại khi $T_0$ nằm trong $\mathcal{L}$, rằng mỗi $T_n$ đều phi mâu thuẫn, và rằng hợp của chúng là một lý thuyết Henkin phi mâu thuẫn tối đại.
:::

::: exercise exr:henk-godel {level=4 source=godel1930}
Chứng minh của [@godel1930] làm việc với các công thức ở dạng tiền tố. Hãy chứng minh trường hợp sau theo cách đó. Cho $\sigma = \forall x \, \exists y \, \varphi(x, y)$, trong đó $\varphi$ không có lượng từ, không có ký hiệu hàm và không có ký hiệu đẳng thức, trong một ngôn ngữ có các ký hiệu quan hệ và một hằng $c$, và viết $t_0 = c$. Giả sử với mỗi $n$, câu không lượng từ $\varphi(t_0, t_1) \wedge \varphi(t_1, t_2) \wedge \cdots \wedge \varphi(t_{n - 1}, t_n)$ là thỏa được, trong đó $t_1, t_2, \dots$ là các hằng mới. Chứng minh rằng $\sigma$ có một mô hình, bằng định lý compact của Chương 4 (@thm:psc-compactness), với các câu nguyên tử được đọc như các biến mệnh đề, và với miền $\{t_0, t_1, t_2, \dots\}$. Hãy đọc bài báo cho trường hợp tổng quát.
:::

::: exercise exr:henk-hintikka {level=4 source=smullyan1968}
Cho $\mathcal{L}'$ là một ngôn ngữ có ít nhất một ký hiệu hằng và không có ký hiệu đẳng thức. Một tập $H$ các câu của $\mathcal{L}'$ là một *tập Hintikka* nếu nó có các tính chất sau. $\bot \notin H$, và không câu nguyên tử nào nằm trong $H$ cùng với phủ định của nó. Nếu $\neg \neg \sigma \in H$, thì $\sigma \in H$. Nếu $\sigma \wedge \tau \in H$, thì $\sigma \in H$ và $\tau \in H$, và nếu $\neg (\sigma \wedge \tau) \in H$, thì $\neg \sigma \in H$ hoặc $\neg \tau \in H$. Nếu $\sigma \vee \tau \in H$, thì $\sigma \in H$ hoặc $\tau \in H$, và nếu $\neg (\sigma \vee \tau) \in H$, thì $\neg \sigma \in H$ và $\neg \tau \in H$. Nếu $\sigma \to \tau \in H$, thì $\neg \sigma \in H$ hoặc $\tau \in H$, và nếu $\neg (\sigma \to \tau) \in H$, thì $\sigma \in H$ và $\neg \tau \in H$. Nếu $\exists x \, \varphi \in H$, thì $\varphi[t/x] \in H$ với một hạng thức đóng $t$ nào đó, và nếu $\neg \forall x \, \varphi \in H$, thì $\neg \varphi[t/x] \in H$ với một hạng thức đóng $t$ nào đó. Nếu $\forall x \, \varphi \in H$, thì $\varphi[t/x] \in H$ với mỗi hạng thức đóng $t$, và nếu $\neg \exists x \, \varphi \in H$, thì $\neg \varphi[t/x] \in H$ với mỗi hạng thức đóng $t$. Hãy chứng minh bổ đề Hintikka, như trong [@smullyan1968]: mỗi tập Hintikka có một mô hình có miền là tập các hạng thức đóng. So sánh với @thm:henk-truth-lemma: chứng minh của bổ đề chân trị dùng những tính chất nào của một lý thuyết Henkin phi mâu thuẫn tối đại, và tập Hintikka thiếu những tính chất nào trong số đó?
:::

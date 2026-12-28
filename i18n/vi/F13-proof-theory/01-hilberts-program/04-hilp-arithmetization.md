---
title: "PRA nói về các chứng minh"
source: content/F13-proof-theory/01-hilberts-program/04-hilp-arithmetization.md
source_hash: "6a09517d"
translator: agent
reviewed_by: ""
---

Lý thuyết $\mathsf{PRA}$ là một lý thuyết về các số. Tính phi mâu thuẫn của một lý thuyết là một mệnh đề về các chứng minh. Để nối hai bên lại, ta dùng ý tưởng của Gödel từ F2: một chứng minh là một đối tượng hữu hạn, nên nó có thể là một số. Khi đó hàm kiểm tra một chứng minh là một hàm trên các số, và $\mathsf{PRA}$ có một ký hiệu cho hàm ấy.

## Một hàm kiểm tra các chứng minh

F2 cho mỗi công thức $A$ của số học một số $\ulcorner A \urcorner$ và cho mỗi phép suy dẫn một số (@def:inc-godel-number). Ta dùng cùng phép mã hóa đó cho các ngôn ngữ khác. Nếu một ngôn ngữ có vô hạn ký hiệu hàm, như ngôn ngữ của $\mathsf{PRA}$, thì ta cần một mã cho mỗi ký hiệu. Với $\mathsf{PRA}$, ta lấy mã của định nghĩa, như trong @sec:prec-diagonal. Ta gọi số ứng với một đối tượng là *mã* của đối tượng đó.

Cho $T$ là một lý thuyết có các tiên đề được cho bởi một danh sách $\alpha(0), \alpha(1), \alpha(2), \dots$, trong đó $\alpha$ là một hàm đệ quy nguyên thủy và $\alpha(n)$ là mã của một tiên đề. Một *chứng minh* trong $T$ là một phép suy dẫn trong suy diễn tự nhiên (@def:fnd-derivable) cùng với một số $n$, sao cho mỗi giả thiết mở là một trong các tiên đề $\alpha(0), \dots, \alpha(n)$. Các lý thuyết $\mathsf{PRA}$ và $\mathsf{PA}$ có một danh sách như vậy. Một phép kiểm tra đệ quy nguyên thủy quyết định $n$ có phải là mã của một tiên đề hay không. Nếu phải, đặt $\alpha(n) = n$, còn nếu không phải, lấy $\alpha(n)$ là một tiên đề cố định. Hàm
$$ \mathrm{Prf}_T(p, a) = \begin{cases} 1 & \text{nếu } p \text{ là mã của một chứng minh trong } T \\ & \text{và } a \text{ là mã của công thức cuối cùng của nó,} \\ 0 & \text{trong các trường hợp còn lại} \end{cases} $$ {#eq:hilp-prf}
là đệ quy nguyên thủy. Để kiểm tra một cây, ta kiểm tra quy tắc cuối cùng rồi kiểm tra các cây nhỏ hơn ở phía trên nó. Mã của các cây này là những số nhỏ hơn, nên đây là một phép đệ quy theo toàn bộ giá trị trước (@prop:prec-course-of-values). Mọi phép tìm kiếm trong sự kiểm tra này đều bị chặn (@thm:prec-closure). F2 viết $\mathrm{Prf}_T$ cho một công thức. Ở đây nó là một ký hiệu hàm của $\mathsf{PRA}$, ứng với định nghĩa mà ta được khi viết ra phép kiểm tra này. Ta cũng viết $\mathrm{Prf}_T(p, a)$ cho công thức $\mathrm{Prf}_T(p, a) = \bar{1}$.

Bên trong $\mathsf{PRA}$ bây giờ có hai loại số hạng số. Ký hiệu $\bar{n}$ là số hạng số của một số cố định $n$. Với một biến $x$, hàm $\operatorname{num}(x)$, với $\operatorname{num}(0) = \ulcorner 0 \urcorner$, cho mã của số hạng số có $x$ ký hiệu $S$. Nếu $A(x)$ là một công thức thì $\ulcorner A(\dot{x}) \urcorner$ là hàm của $x$ cho mã của $A(\bar{n})$ khi $x = n$. Hàm này đệ quy nguyên thủy, vì nó thay biến bằng $\operatorname{num}(x)$ trong một xâu cố định. Dấu chấm nói rằng giá trị của $x$ được đặt vào, chứ không phải chữ $x$. @fig:hilp-levels cho thấy một phép suy dẫn, mã của nó, và một mệnh đề của $\mathsf{PRA}$ về mã đó.

::: figure fig:hilp-levels {fig=f13-hilp-levels width=1.0}
Ba mức. Bên trái là một chứng minh, tức một cây các công thức với $A$ ở gốc. Ở giữa là mã của nó, một số $p$. Bên phải là một công thức về số này: phép kiểm tra $p$ và $\ulcorner A \urcorner$ có giá trị 1. Công thức này là một đẳng thức của $\mathsf{PRA}$, nên nó có thể có một chứng minh trong $\mathsf{PRA}$, và con đường đi sang phải có thể bắt đầu lại.
:::

## PRA biết tính toán

Trước hết ta đứng ở bên ngoài. Nếu một hàm đệ quy nguyên thủy có một giá trị thì $\mathsf{PRA}$ chứng minh đẳng thức đó.

::: lemma lem:hilp-computes ($\mathsf{PRA}$ chứng minh các giá trị đúng) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $f$ là một ký hiệu hàm với $k$ đối số và $f(n_1, \dots, n_k) = m$. Khi đó $\mathsf{PRA} \vdash f(\bar{n}_1, \dots, \bar{n}_k) = \bar{m}$. Vậy $\mathsf{PRA}$ chứng minh mỗi công thức đóng không có lượng từ mà đúng, và bác bỏ mỗi công thức như thế mà sai.
:::

::: proof
Ta dùng quy nạp theo định nghĩa của $f$. Với các hàm ban đầu, đẳng thức là một trường hợp riêng của một tiên đề. Với một phép hợp, $\mathsf{PRA}$ chứng minh các giá trị $f_i(\bar{n}) = \bar{m}_i$ và $g(\bar{m}_1, \dots, \bar{m}_l) = \bar{m}$ theo giả thiết quy nạp, và đẳng thức xác định nối chúng lại. Với một đệ quy $h$ từ $f$ và $g$, ta chứng minh $h(\bar{n}, \bar{j}) = \overline{h(n, j)}$ lần lượt với $j = 0, 1, 2, \dots$. Trường hợp $j = 0$ dùng $f$. Bước từ $j$ đến $j + 1$ dùng giá trị tại $j$, một giá trị của $g$, và đẳng thức xác định thứ hai.

Với khẳng định cuối, cho $m \ne n$. Tiên đề thứ nhất của $\mathsf{PRA}$ bác bỏ $\bar{m} = \bar{n}$: nó bỏ bớt một ký hiệu $S$ ở hai vế cho đến khi một vế là 0. Mỗi hạng thức đóng bằng số hạng số của giá trị của nó, bằng quy nạp theo hạng thức. Vậy mỗi đẳng thức đóng được chứng minh hoặc bị bác bỏ, và từ đó suy ra trường hợp các liên từ.
:::

Chứng minh này là một quy trình. Quy trình này nhận các số $n_1, \dots, n_k$ và viết ra một chứng minh. Chương trình `Prove` trong @sec:hilp-computing làm theo quy trình đó và viết một dòng cho mỗi giá trị cần đến. Với $2 + 2 = 4$ có 10 dòng, với $6 \cdot 7 = 42$ có 212 dòng, và với $2^{10} = 1024$ có 8368 dòng. Bản thân quy trình là một hàm đệ quy nguyên thủy. Vì vậy ta có thể hỏi $\mathsf{PRA}$ xem quy trình này có hoạt động đúng hay không.

## PRA biết rằng mình tính toán

Ta cần hai phép toán trên các chứng minh. Một phép ghép một chứng minh của $A \rightarrow B$ với một chứng minh của $A$. Phép kia đặt các số hạng số vào một định lý.

::: lemma lem:hilp-operations (Hai phép toán trên các chứng minh) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $T$ là một lý thuyết có danh sách tiên đề đệ quy nguyên thủy, trong một ngôn ngữ chứa $0$ và $S$.

1. Có một hàm $\operatorname{mp}$ với tính chất sau, và $\mathsf{PRA}$ chứng minh tính chất đó. Cho $p$ là một chứng minh trong $T$ của một phép kéo theo với tiền đề $a$ và kết luận $b$, và cho $q$ là một chứng minh trong $T$ của $a$. Khi đó $\operatorname{mp}(p, q)$ là một chứng minh trong $T$ của $b$.
2. Với mỗi định lý $A(x_1, \dots, x_k)$ của $T$, có một hàm $\operatorname{inst}_A$ sao cho
$$ \mathsf{PRA} \vdash \mathrm{Prf}_T \bigl( \operatorname{inst}_A(\vec{x}), \ulcorner A(\dot{x}_1, \dots, \dot{x}_k) \urcorner \bigr) . $$
:::

::: proof

1. Hàm $\operatorname{mp}(p, q)$ đặt hai cây cạnh nhau, viết kết luận ở dưới chúng theo quy tắc ${\to}\mathrm{E}$, và lấy số lớn hơn trong hai cận cho các tiên đề. Phép kiểm tra cây mới xét xem bước cuối có phải là một trường hợp riêng của quy tắc này không và hai cây nhỏ hơn có qua được phép kiểm tra không. Đây chính là phép đệ quy định nghĩa $\mathrm{Prf}_T$, nên $\mathsf{PRA}$ chứng minh được điều này. Một cận lớn hơn cho các tiên đề không gây hại gì.
2. Lấy một chứng minh của $\forall x_1 \cdots \forall x_k \, A$ trong $T$. Đó là một đối tượng cố định. Gọi $\operatorname{inst}_A(\vec{x})$ là mã của chứng minh này với thêm $k$ bước theo quy tắc ${\forall}\mathrm{E}$, cho các hạng thức $\operatorname{num}(x_1), \dots, \operatorname{num}(x_k)$. Phép kiểm tra phần cố định có giá trị 1 theo @lem:hilp-computes. Phép kiểm tra $k$ bước cuối so sánh những xâu chỉ khác nhau ở các số hạng số. Để làm điều này, $\mathsf{PRA}$ chứng minh bằng quy nạp theo $x$ rằng $\operatorname{num}(x)$ là mã của một hạng thức đóng.
:::

::: theorem thm:hilp-provable-completeness ($\mathsf{PRA}$ chứng minh rằng mình tính toán) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Với mỗi ký hiệu hàm $f$ của $\mathsf{PRA}$, có một ký hiệu hàm $p_f$ với cùng các đối số sao cho
$$ \mathsf{PRA} \vdash \; y = f(\vec{x}) \rightarrow \mathrm{Prf}_{\mathsf{PRA}} \bigl( p_f(\vec{x}), \ulcorner f(\dot{\vec{x}}) = \dot{y} \urcorner \bigr) . $$ {#eq:hilp-provable-completeness}
:::

Nói bằng lời: $\mathsf{PRA}$ chứng minh cùng một lúc cho mọi $\vec{x}$ rằng đẳng thức đúng cho $f$ tại $\vec{x}$ có một chứng minh trong $\mathsf{PRA}$. Bổ đề đứng trước là một mệnh đề về $\mathsf{PRA}$ cho mỗi bộ số riêng lẻ. Định lý này là một mệnh đề ở bên trong $\mathsf{PRA}$, với các biến.

::: proof
Ta chứng minh bằng quy nạp theo định nghĩa của $f$, như trong @lem:hilp-computes. Trong mỗi trường hợp, ta viết ra $p_f$ từ các phép toán của @lem:hilp-operations và kiểm tra trong $\mathsf{PRA}$ rằng nó có tính chất cần thiết. Trong các công thức có nhiều hơn một mũi tên, hãy đọc $A \rightarrow B \rightarrow C$ là $A \rightarrow (B \rightarrow C)$.

*Các hàm ban đầu.* Công thức $\operatorname{zero}(x) = 0$ là một định lý $A(x)$ của $\mathsf{PRA}$, nên ta lấy được $p_f(x) = \operatorname{inst}_A(x)$. Điều tương tự đúng cho một phép chiếu. Với hàm kế tiếp, lấy $A(x)$ là $\operatorname{succ}(x) = S(x)$. Mã của $S(\bar{n})$ là mã của số hạng số của $n + 1$, tức là $\mathsf{PRA}$ chứng minh rằng $\operatorname{num}(S(x))$ là mã của $S$ áp dụng vào $\operatorname{num}(x)$. Vậy $\ulcorner A(\dot{x}) \urcorner$ là mã của $\operatorname{succ}(\dot{x}) = \dot{y}$ với $y = S(x)$.

*Phép hợp.* Cho $h(\vec{x}) = g(f_1(\vec{x}), \dots, f_l(\vec{x}))$. Công thức
$$ A(\vec{x}, y_1, \dots, y_l, z): \quad f_1(\vec{x}) = y_1 \rightarrow \cdots \rightarrow f_l(\vec{x}) = y_l \rightarrow g(y_1, \dots, y_l) = z \rightarrow h(\vec{x}) = z $$
là một định lý của $\mathsf{PRA}$. Ta làm việc trong $\mathsf{PRA}$ với $\vec{x}$ cho trước. Đặt $y_i = f_i(\vec{x})$ và $z = g(y_1, \dots, y_l) = h(\vec{x})$. Khi đó $\operatorname{inst}_A(\vec{x}, \vec{y}, z)$ là một chứng minh của trường hợp riêng của $A$ tại các số hạng số này. Theo giả thiết quy nạp cho $f_1, \dots, f_l$ và $g$, ta cũng có các chứng minh của $l + 1$ tiền đề của nó, đó là $p_{f_i}(\vec{x})$ và $p_g(\vec{y})$. Dùng $\operatorname{mp}$ tất cả $l + 1$ lần. Kết quả là $p_h(\vec{x})$, một phép hợp của các hàm mà ta đã có.

*Đệ quy.* Cho $h(\vec{x}, 0) = f(\vec{x})$ và $h(\vec{x}, S(y)) = g(\vec{x}, y, h(\vec{x}, y))$. Lý thuyết $\mathsf{PRA}$ chứng minh hai công thức
$$ \begin{aligned} A(\vec{x}, z): \quad & f(\vec{x}) = z \rightarrow h(\vec{x}, 0) = z , \\ B(\vec{x}, y, w, z): \quad & h(\vec{x}, y) = w \rightarrow g(\vec{x}, y, w) = z \rightarrow h(\vec{x}, S(y)) = z . \end{aligned} $$
Ta định nghĩa $p_h$ bằng đệ quy theo $y$. Giá trị $p_h(\vec{x}, 0)$ ghép $\operatorname{inst}_A(\vec{x}, f(\vec{x}))$ với $p_f(\vec{x})$ bằng $\operatorname{mp}$. Giá trị $p_h(\vec{x}, S(y))$ ghép trường hợp riêng của $B$ tại $\vec{x}$, $y$, $w = h(\vec{x}, y)$ và $z = h(\vec{x}, S(y))$ trước hết với $p_h(\vec{x}, y)$ rồi với $p_g(\vec{x}, y, w)$. Đây là một phép đệ quy nguyên thủy, nên $p_h$ có một ký hiệu.

Còn phải chứng minh trong $\mathsf{PRA}$ rằng $p_h(\vec{x}, y)$ là một chứng minh của $h(\dot{\vec{x}}, \dot{y}) = \dot{z}$ với $z = h(\vec{x}, y)$. Khi $\vec{x}$ cố định, đây là một đẳng thức $E(y)$ giữa các giá trị của những hàm đệ quy nguyên thủy, nên quy nạp theo $y$ được phép. Mệnh đề $E(0)$ suy ra từ giả thiết quy nạp cho $f$, và $E(S(y))$ suy ra từ $E(y)$ và giả thiết quy nạp cho $g$. Một đệ quy bắt đầu bằng một số $a$ có tiên đề $h(0) = \bar{a}$ khi $y = 0$, và bước quy nạp vẫn như vậy.
:::

Ở đây có hai phép quy nạp, và chúng ở hai nơi khác nhau. Phép quy nạp theo định nghĩa của $f$ là của chúng ta. Nó cho một định lý của $\mathsf{PRA}$ với mỗi $f$, và $\mathsf{PRA}$ không có một định lý chung nào cho mọi $f$. Phép quy nạp theo $y$ ở bên trong $\mathsf{PRA}$, và công thức của nó không có lượng từ.

## Các lý thuyết chứa PRA

Ta muốn dùng định lý này cho những lý thuyết khác, chẳng hạn $\mathsf{PA}$. Ngôn ngữ của $\mathsf{PA}$ không có ký hiệu cho hàm lũy thừa. Nhưng ngôn ngữ ấy có các công thức định nghĩa đồ thị của mọi hàm tính được (@prop:ginc-graph), nên ta có thể dịch.

::: definition def:hilp-contains-pra (Lý thuyết chứa PRA) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $T$ là một lý thuyết có ngôn ngữ chứa $0$ và $S$. Ta nói $T$ *chứa* $\mathsf{PRA}$ nếu có một phép dịch ứng mỗi công thức $A$ của $\mathsf{PRA}$ với một công thức $A^{\circ}$ của $T$ có cùng các biến tự do, sao cho:

1. công thức $\bot^{\circ}$ là $\bot$, công thức $(A \rightarrow B)^{\circ}$ là $A^{\circ} \rightarrow B^{\circ}$, và $A(\bar{n})^{\circ}$ là $A^{\circ}(\bar{n})$ với mỗi số $n$; mã của $A^{\circ}$ là một hàm đệ quy nguyên thủy của mã của $A$, và $\mathsf{PRA}$ chứng minh các điều này;
2. ta có $T \vdash A^{\circ}$ với mỗi định lý $A$ của $\mathsf{PRA}$.
:::

Ta đọc $\neg A$ là $A \rightarrow \bot$, nên phép dịch cũng tôn trọng phép phủ định. Nếu mọi ký hiệu của $\mathsf{PRA}$ thuộc ngôn ngữ của $T$ và $T$ chứng minh các tiên đề của $\mathsf{PRA}$ thì lấy $A^{\circ} = A$. Với $\mathsf{PA}$, ta thay một đẳng thức $f(s_1, \dots, s_k) = u$ bằng công thức $\Sigma_1$ của đồ thị của $f$ tại $s_1, \dots, s_k, u$, và giữ nguyên một đẳng thức với $+$ hoặc $\cdot$. Nếu một ký hiệu hàm đứng bên trong một ký hiệu hàm khác thì trước hết ta đặt tên cho giá trị bên trong bằng một biến mới. Các ký hiệu $0$ và $S$ được giữ nguyên, nên các số hạng số không bị tách ra. Điều kiện thứ nhất đúng do cách lập các công thức. Điều kiện thứ hai nói rằng $\mathsf{PA}$ chứng minh các đẳng thức xác định và quy nạp của $\mathsf{PRA}$ cho các công thức đã dịch. Đây là một kết quả về hàm $\beta$ của Gödel, và Mục 8.3 chứng minh kết quả này cho một phần nhỏ của $\mathsf{PA}$. Cho đến lúc đó, ta dùng nó như một kết quả được phát biểu mà không chứng minh.

Cho $T$ chứa $\mathsf{PRA}$ và có danh sách tiên đề đệ quy nguyên thủy. Với một câu $A$ của $\mathsf{PRA}$, ta viết
$$ \Box_T A \quad \text{thay cho} \quad \exists p \; \mathrm{Prf}_T \bigl( p, \overline{\ulcorner A^{\circ} \urcorner} \bigr) , \qquad \text{và} \qquad \mathrm{Con}_T = \neg \Box_T \bot . $$ {#eq:hilp-box}
Vậy $\Box_T A$ là một câu $\Sigma_1$ của $\mathsf{PRA}$ nói rằng “$T$ chứng minh $A$”. Nó đóng vai trò của câu $\mathrm{Prov}_T(\overline{\ulcorner A^{\circ} \urcorner})$ trong F2. Câu $\mathrm{Con}_T$ tương đương với một câu $\Pi_1$. Ta cũng có thể dùng $0 = 1$ thay cho $\bot$, vì $T$ bác bỏ $0 = 1$ và $\mathsf{PRA}$ biết chứng minh cụ thể đó.

::: corollary cor:hilp-derivability (Các điều kiện suy dẫn được trong $\mathsf{PRA}$) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $T$ là một lý thuyết chứa $\mathsf{PRA}$ và có danh sách tiên đề đệ quy nguyên thủy. Với mọi câu $A$ và $B$ của $\mathsf{PRA}$:

1. nếu $T \vdash A^{\circ}$ thì $\mathsf{PRA} \vdash \Box_T A$;
2. ta có $\mathsf{PRA} \vdash \Box_T (A \rightarrow B) \rightarrow (\Box_T A \rightarrow \Box_T B)$;
3. ta có $\mathsf{PRA} \vdash \Box_T A \rightarrow \Box_T \Box_T A$.

Hơn nữa, với mỗi công thức $C(\vec{x})$ của $\mathsf{PRA}$ không có lượng từ,
$$ \mathsf{PRA} \vdash C(\vec{x}) \rightarrow \exists p \; \mathrm{Prf}_T \bigl( p, \ulcorner C^{\circ}(\dot{\vec{x}}) \urcorner \bigr) . $$ {#eq:hilp-sigma-complete}
:::

::: proof

1. Một chứng minh của $A^{\circ}$ trong $T$ có một mã $m$, và $\mathrm{Prf}_T(\bar{m}, \overline{\ulcorner A^{\circ} \urcorner})$ là một đẳng thức đóng và đúng. Lý thuyết $\mathsf{PRA}$ chứng minh đẳng thức này theo @lem:hilp-computes.

2. Đây là phần 1 của @lem:hilp-operations, vì $(A \rightarrow B)^{\circ}$ là $A^{\circ} \rightarrow B^{\circ}$.

Ta chứng minh @eq:hilp-sigma-complete trước phần 3. Hãy trở lại chứng minh của @thm:hilp-provable-completeness. Với một hàm $f$, chứng minh ấy dùng hữu hạn định lý $A$ của $\mathsf{PRA}$, các trường hợp riêng của chúng tại các số hạng số, và $\operatorname{mp}$. Các bản dịch $A^{\circ}$ là những định lý của $T$, và theo điều kiện 1 của @def:hilp-contains-pra, các trường hợp riêng của các bản dịch là các bản dịch của các trường hợp riêng. Vì vậy cùng cách dựng đó cho một hàm $p^T_f$, và $\mathsf{PRA}$ chứng minh rằng $p^T_f(\vec{x})$ là một chứng minh trong $T$ của bản dịch của $f(\dot{\vec{x}}) = \dot{y}$ với $y = f(\vec{x})$. Lấy $f = \chi_C$ từ @lem:hilp-indicator. Ta làm việc trong $\mathsf{PRA}$ và giả sử $C(\vec{x})$. Khi đó $\chi_C(\vec{x}) = \bar{1}$, nên $T$ chứng minh bản dịch của $\chi_C(\dot{\vec{x}}) = \bar{1}$. Công thức $\chi_C(\vec{x}) = \bar{1} \rightarrow C(\vec{x})$ là một định lý của $\mathsf{PRA}$. Một trường hợp riêng của bản dịch của nó cùng với $\operatorname{mp}$ cho một chứng minh của $C^{\circ}(\dot{\vec{x}})$ trong $T$.

3. Đặt $a = \ulcorner A^{\circ} \urcorner$, và gọi $C(p)$ là công thức $\mathrm{Prf}_T(p, \bar{a})$. Ta làm việc trong $\mathsf{PRA}$ và giả sử $C(p)$. Theo @eq:hilp-sigma-complete, $T$ chứng minh bản dịch của $C(\dot{p})$. Công thức $C(p) \rightarrow \Box_T A$ là một định lý của $\mathsf{PRA}$, theo quy tắc cho $\exists$. Một trường hợp riêng của bản dịch của nó cùng với $\operatorname{mp}$ cho một chứng minh của $(\Box_T A)^{\circ}$ trong $T$. Vậy $\Box_T \Box_T A$.
:::

F5 có các điều kiện này cho những lý thuyết chứa $\mathsf{PA}$ (@prop:ginc-derivability), và lấy điều kiện thứ hai và thứ ba từ tài liệu. Bây giờ cả ba điều kiện đã được chứng minh, và chúng đúng ngay trong lý thuyết yếu $\mathsf{PRA}$. Một nhà toán học hữu hạn luận có thể kiểm tra lập luận trong mục tiếp theo.

::: pitfall pit:hilp-reflection (Biết về một chứng minh và có chứng minh đó)
Chiều ngược lại của điều kiện thứ ba không có trong danh sách, và $\Box_T A \rightarrow A$ cũng không có. Nếu $\mathsf{PRA}$ chứng minh rằng “$T$ chứng minh $A$” thì một chứng minh của $A$ trong $T$ thật sự tồn tại, vì $\mathsf{PRA}$ chỉ chứng minh những câu đúng. Nhưng phép kéo theo $\Box_T A \rightarrow A$ ở bên trong $T$ là một khẳng định mới. Theo định lý Löb (@thm:ginc-lob), $\mathsf{PA}$ chỉ chứng minh phép kéo theo này khi $\mathsf{PA}$ chứng minh chính $A$.
:::

::: check chk:hilp-arithmetization

1. Biểu thức $\overline{\ulcorner A(x) \urcorner}$ và biểu thức $\ulcorner A(\dot{x}) \urcorner$ khác nhau thế nào?
2. Công thức quy nạp $E(y)$ trong chứng minh của @thm:hilp-provable-completeness nói về các chứng minh. Vì sao nó không có lượng từ?
3. Điều kiện nào trong ba điều kiện cần @thm:hilp-provable-completeness, và điều kiện nào chỉ cần @lem:hilp-computes?
:::

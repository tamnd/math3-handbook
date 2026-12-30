---
title: "Những định nghĩa ẩn"
source: content/F8-model-theory/02-compactness-uses/07-cpct-beth.md
source_hash: "04a88651"
translator: agent
reviewed_by: ""
---

Trong trường các số thực, thứ tự bị ẩn đi. Ký hiệu $<$ không có trong ngôn ngữ, nhưng các phép toán của trường xác định nó: các số dương là các bình phương của các số khác $0$. Khi các ký hiệu khác xác định một vị từ, có phải lúc nào cũng có một công thức như vậy không? Định lý Beth trả lời “có”, và nó suy ra từ một định lý về hai ngôn ngữ.

## Một câu nằm giữa hai câu

Cho $\sigma$ là một câu của $\mathcal{L}_1$ và $\tau$ là một câu của $\mathcal{L}_2$, với $\sigma \models \tau$. Một *câu nội suy* là một câu $\theta$ của ngôn ngữ chung $\mathcal{L}_0 = \mathcal{L}_1 \cap \mathcal{L}_2$ với $\sigma \models \theta$ và $\theta \models \tau$. Dấu bằng là một ký hiệu logic, nên $\mathcal{L}_0$ luôn có công thức.

::: theorem thm:cpct-craig (Định lý nội suy của Craig)
Cho $\sigma$ là một $\mathcal{L}_1$-câu và $\tau$ là một $\mathcal{L}_2$-câu với $\sigma \models \tau$. Khi đó có một câu nội suy $\theta$ trong $\mathcal{L}_1 \cap \mathcal{L}_2$.
:::

::: proof
Cho $\Theta$ là tập mọi $\mathcal{L}_0$-câu $\theta$ có $\sigma \models \theta$. Ta khẳng định rằng $\Theta \models \tau$. Khi đó hữu hạn câu $\theta_1, \dots, \theta_r$ trong $\Theta$ kéo theo $\tau$ (@cor:lsk-compactness-consequence), và hội của chúng là một câu nội suy. Với $r = 0$, lấy $\forall x \, (x = x)$.

Giả sử khẳng định này sai. Khi đó $\Theta \cup \{\neg \tau\}$ có một mô hình $\mathfrak{N}$. Cho $T_0$ là tập mọi $\mathcal{L}_0$-câu đúng trong $\mathfrak{N}$. Đây là một lý thuyết đầy đủ. Lý thuyết $T_2 = T_0 \cup \{\neg \tau\}$ có mô hình $\mathfrak{N}$. Ta chỉ ra rằng $T_1 = T_0 \cup \{\sigma\}$ cũng có một mô hình. Nếu $T_1$ không có mô hình, thì theo tính compact $\sigma \models \neg \rho$, với $\rho$ là hội của hữu hạn câu trong $T_0$. Vậy $\neg \rho \in \Theta$, và $\mathfrak{N} \models \neg \rho$, trái với $\rho \in T_0$. Theo @thm:cpct-robinson, lý thuyết $T_1 \cup T_2$ có một mô hình. Trong mô hình này $\sigma$ đúng và $\tau$ sai, trái với $\sigma \models \tau$.
:::

::: lean thm:cpct-craig
:::

Nếu $\sigma$ không có mô hình, thì $\exists x \, (x \neq x)$ là một câu nội suy. Nếu $\tau$ luôn đúng, thì $\forall x \, (x = x)$ là một câu nội suy.

::: example ex:cpct-interpolant (Một thứ tự và một cách tô màu)
Cho $\mathcal{L}_1 = \{<, P\}$ và cho $\sigma$ nói: $<$ là một thứ tự tuyến tính, và $\forall x \, \exists y \, (x < y \wedge P(y))$. Cho $\mathcal{L}_2 = \{P, Q\}$ và đọc $Q$ như một cách tô bằng hai màu, “thuộc $Q$” và “không thuộc $Q$”. Cho $\tau$ nói rằng có hai phần tử khác nhau của $P$ có cùng màu:
$$ \exists x \, \exists y \, \bigl( x \neq y \wedge P(x) \wedge P(y) \wedge (Q(x) \leftrightarrow Q(y)) \bigr) . $$
Nếu $\sigma$ đúng, ta tìm được các phần tử $p_1 < p_2 < p_3$ trong $P$, và hai trong số chúng có cùng màu. Vậy $\sigma \models \tau$. Ngôn ngữ chung là $\{P\}$. Câu “vị từ $P$ có ít nhất ba phần tử” là một câu nội suy. Câu này không nói gì về thứ tự hay về cách tô màu. Câu “có ít nhất hai phần tử” quá yếu để kéo theo $\tau$. Câu “có ít nhất bốn phần tử” cũng là một câu nội suy, nên có thể có nhiều câu nội suy. @fig:cpct-interpolant cho thấy các ngôn ngữ.
:::

::: figure fig:cpct-interpolant {fig=f8-cpct-interpolant width=0.85}
Hai ngôn ngữ của ví dụ và phần chung $\{P\}$ của chúng. Câu $\sigma$ dùng ngôn ngữ bên trái, câu $\tau$ dùng ngôn ngữ bên phải, và câu nội suy $\theta$ chỉ dùng phần chung. Hình vẽ bỏ qua dấu bằng, vốn thuộc cả ba ngôn ngữ.
:::

## Hai loại định nghĩa

Cho $\mathcal{L}$ là một ngôn ngữ, $R$ là một vị từ $n$ ngôi không thuộc $\mathcal{L}$, với $n \geq 1$, và $T$ là một lý thuyết trong $\mathcal{L} \cup \{R\}$.

::: definition def:cpct-definitions (Định nghĩa tường minh và định nghĩa ẩn)
Một **định nghĩa tường minh** của $R$ trong $T$ là một $\mathcal{L}$-công thức $\varphi(x)$ với $T \models \forall x \, (R(x) \leftrightarrow \varphi(x))$. Lý thuyết $T$ là một **định nghĩa ẩn** của $R$ nếu mỗi $\mathcal{L}$-cấu trúc có nhiều nhất một cách mở rộng ngôn ngữ thành một mô hình của $T$. Ta cũng nói rằng $T$ *định nghĩa ẩn $R$*.
:::

::: lean def:cpct-definitions
:::

Công thức $\varphi$ là một $\mathcal{L}$-công thức không có tham số. Nó phải dùng được trong mọi mô hình của $T$ cùng một lúc. Một định nghĩa ẩn chỉ nói rằng hai mô hình của $T$ có cùng miền và có cùng ý nghĩa của các ký hiệu của $\mathcal{L}$ thì có cùng $R$.

::: theorem thm:cpct-beth (Định lý Beth về tính định nghĩa được)
Lý thuyết $T$ định nghĩa ẩn $R$ khi và chỉ khi $R$ có một định nghĩa tường minh trong $T$.
:::

::: lean thm:cpct-beth
:::

Đây là **định lý Beth về tính định nghĩa được**.

::: proof
Nếu có một định nghĩa tường minh $\varphi$, thì thu hẹp về $\mathcal{L}$ xác định tập $\varphi(\mathfrak{M})$, và tập này là $R$. Ngược lại, giả sử $T$ định nghĩa ẩn $R$. Cho $R'$ là một vị từ $n$ ngôi mới, và cho $T'$ là lý thuyết $T$ với $R'$ thay cho $R$. Cho $c$ là một bộ $n$ hằng mới. Một mô hình của $T \cup T'$ cho hai cách mở rộng ngôn ngữ của cùng một $\mathcal{L}$-cấu trúc thành mô hình của $T$. Hai cách này trùng nhau, nên
$$ T \cup T' \models R(c) \to R'(c) . $$
Theo tính compact, hữu hạn câu của $T \cup T'$ là đủ. Cho $\chi(R)$ là hội của mọi câu của $T$ có mặt trong số đó, dù được viết với $R$ hay với $R'$. Khi đó
$$ \chi(R) \wedge R(c) \; \models \; \chi(R') \to R'(c) . $$
Vế trái là một câu của $\mathcal{L} \cup \{R, c\}$ và vế phải là một câu của $\mathcal{L} \cup \{R', c\}$. Theo @thm:cpct-craig, có một câu nội suy $\varphi(c)$, trong đó $\varphi(x)$ là một $\mathcal{L}$-công thức. Nửa thứ nhất cho $T \models R(c) \to \varphi(c)$. Nửa thứ hai cho $T' \models \varphi(c) \to R'(c)$, và nếu ta lại viết $R$ thay cho $R'$, thì $T \models \varphi(c) \to R(c)$. Vậy $T \models R(c) \leftrightarrow \varphi(c)$, và @lem:mstr-new-constants cho khẳng định với mọi $x$.
:::

Với một ký hiệu hàm $f$, ta áp dụng định lý cho đồ thị $R(x, y)$ của hàm này, tức là quan hệ $f(x) = y$.

::: example ex:cpct-real-order (Thứ tự của các trường)
Cho $\mathcal{L}$ là ngôn ngữ của các trường. Cho $T$ nói rằng $<$ là một thứ tự của một trường mà phép cộng và phép nhân với các phần tử dương giữ nguyên, và rằng mỗi phần tử dương là một bình phương. Trong mỗi trường sắp thứ tự, một bình phương khác $0$ là dương. Vậy trong một mô hình của $T$, các phần tử dương là các bình phương khác $0$, và $T$ định nghĩa ẩn $<$. Định nghĩa tường minh là $\exists z \, (z \neq 0 \wedge x + z \cdot z = y)$, như trong @ex:dfn-reals.

Bây giờ ta bỏ tiên đề về các bình phương. Trường $\mathbb{Q}(\sqrt{2})$ có hai thứ tự, một thứ tự với $\sqrt{2} > 0$ và một thứ tự với $\sqrt{2} < 0$, vì $a + b\sqrt{2} \mapsto a - b\sqrt{2}$ là một tự đẳng cấu. Vậy lý thuyết các trường sắp thứ tự không định nghĩa ẩn thứ tự, và không có công thức nào viết bằng các phép toán của trường định nghĩa được thứ tự trong mọi trường sắp thứ tự.
:::

## Một định nghĩa thất bại

Trong $(\mathbb{N}, <, S)$ với $S(x) = x + 1$, phép cộng dường như được xác định. Chỉ có một hàm thỏa mãn $x + 0 = x$ và $x + S(y) = S(x + y)$ với mọi $x, y \in \mathbb{N}$. Có công thức nào theo $<$ và $S$ định nghĩa quan hệ $x + y = z$ không?

::: example ex:cpct-sum (Phép cộng không định nghĩa được từ hàm kế tiếp và thứ tự)
Cho $T$ là lý thuyết của $(\mathbb{N}, <, S, +)$. Ta chỉ ra rằng $T$ không định nghĩa ẩn $+$. Theo tính compact, có một mở rộng sơ cấp $\mathfrak{M}$ với một phần tử $e$ lớn hơn mỗi số trong $\mathbb{N}$. Cho $E$ là tập mọi phần tử đến được từ $e$ bằng hữu hạn bước của $S$, tiến hoặc lùi. Các bước lùi luôn thực hiện được, vì mỗi phần tử khác $0$ có một phần tử kề trước. Vậy $E$ là một bản sao của $\mathbb{Z}$, và không phần tử nào ngoài $E$ nằm giữa hai phần tử của $E$. Đặt $\alpha(x) = S(x)$ với $x \in E$ và $\alpha(x) = x$ với $x \notin E$. Đây là một song ánh $M \to M$ giữ nguyên $<$ và $S$.

Đặt $d = e + e$. Nếu $d$ thuộc $E$, thì $e + e = e + n$ hoặc $e + e + n = e$ với một $n \in \mathbb{N}$ nào đó. Đẳng thức thứ nhất cho $e = n$, và đẳng thức thứ hai cho $e = 0$, vì các quy tắc này đúng trong $\mathbb{N}$. Vậy $d \notin E$ và $\alpha(d) = d$. Chuyển phép cộng bằng $\alpha$: đặt $\alpha(x) \oplus \alpha(y) = \alpha(x + y)$. Khi đó $\alpha$ là một đẳng cấu, nên $(M, <, S, \oplus)$ là một mô hình của $T$. Nhưng $S(e) \oplus S(e) = \alpha(d) = d$, còn $S(e) + S(e) = S(S(d))$. Vậy cùng một cấu trúc $(M, <, S)$ có hai cách mở rộng ngôn ngữ thành mô hình của $T$.
:::

Theo nửa dễ của @thm:cpct-beth, phép cộng không có định nghĩa tường minh trong $T$. Một công thức theo $<$ và $S$ định nghĩa phép cộng trong $\mathbb{N}$ sẽ là một định nghĩa như vậy, vì $T$ chứa mọi câu đúng trong $\mathbb{N}$. Vậy không có công thức nào như thế. Tham số cũng không giúp được, vì mỗi số trong $\mathbb{N}$ định nghĩa được từ $<$ và $S$.

Phép đệ quy đúng là xác định phép cộng trên $\mathbb{N}$. Nhưng một định nghĩa ẩn nói về mọi mô hình của $T$, và trong $\mathfrak{M}$ phép đệ quy không đến được $e + e$ sau hữu hạn bước.

::: check chk:cpct-beth

1. Nêu một câu nội suy khi $\sigma$ là “tập $P$ rỗng” và $\tau$ là “nếu $Q$ là một tập con của $P$, thì $Q$ rỗng”.
2. Trong chứng minh của định lý Beth, định lý Craig được dùng với những ngôn ngữ nào? Phần chung là gì?
3. Phần tử $0$ có được định nghĩa tường minh trong lý thuyết của $(\mathbb{N}, <)$ không? Còn trong lý thuyết của $(\mathbb{Z}, <, 0)$ trên ngôn ngữ $\{<\}$ thì sao?
:::

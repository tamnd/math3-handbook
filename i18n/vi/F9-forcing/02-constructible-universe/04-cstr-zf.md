---
title: "L là một mô hình"
source: content/F9-forcing/02-constructible-universe/04-cstr-zf.md
source_hash: "94e711a2"
translator: agent
reviewed_by: ""
---

Tiên đề tập lũy thừa có đúng trong $\mathbf{L}$ không? Một tập con mới của $\omega$ xuất hiện trong $L_{\omega + 1}$, một tập con mới khác trong $L_{\omega + 2}$, và ta không biết khi nào điều này kết thúc. Nhưng ta không cần biết. Các tập con của $\omega$ thuộc $\mathbf{L}$ tạo thành một tập trong $\mathbf{V}$. Mỗi tập con này có một tầng đầu tiên, và theo tiên đề thay thế, chỉ số của các tầng này có cận trên nhỏ nhất $\gamma$. Vậy $L_\gamma$ chứa mọi tập con này, và $L_\gamma$ là một phần tử của $\mathbf{L}$. Đây là khuôn mẫu của hầu hết các chứng minh trong mục này: ta tìm một tầng chứa mọi thứ mà ta cần.

Tiên đề tách cần một ý tưởng thứ hai. Cho $A \in \mathbf{L}$, và cho $\varphi(x)$ là một công thức. Tập $\{x \in A : \varphi^{\mathbf{L}}(x)\}$ có thuộc $\mathbf{L}$ không? Các lượng từ của $\varphi^{\mathbf{L}}$ chạy trên toàn bộ $\mathbf{L}$, còn một tầng mới chỉ nhận các tập con định nghĩa được trên tầng trước. Vậy ta muốn có một tầng $L_\beta$ trong đó $\varphi$ có cùng các giá trị chân lý như trong $\mathbf{L}$.

## Sự phản chiếu cho các tầng của L

F3 chứng minh điều này cho các tầng $V_\alpha$ (@thm:cum-reflection). Chứng minh đó chỉ dùng việc các tầng lớn dần, và việc một tầng giới hạn là hợp của các tầng trước đó. Ta lặp lại nó cho $L_\alpha$, và cả với một bản số chính quy thay cho $\mathbf{Ord}$, vì Mục 2.6 cần trường hợp này. Với chính lớp $\mathbf{Ord}$, ta viết $L_{\mathbf{Ord}} = \mathbf{L}$.

::: lemma lem:cstr-reflection (Sự phản chiếu cho các tầng của L)
Cho $\theta$ là $\mathbf{Ord}$ hoặc một bản số chính quy không đếm được, và cho $\varphi_1, \dots, \varphi_k$ là các công thức. Với mỗi $\alpha < \theta$ có một số thứ tự giới hạn $\beta$ với $\alpha < \beta < \theta$ sao cho, với mỗi $i$ và mọi $\bar{a} \in L_\beta$,
$$ \varphi_i^{L_\beta}(\bar{a}) \iff \varphi_i^{L_\theta}(\bar{a}) . $$ {#eq:cstr-reflection}
:::

Với $\theta = \mathbf{Ord}$, đây là một sơ đồ các định lý của ZF, một định lý cho mỗi danh sách công thức.

::: proof
Ta viết các công thức chỉ với $\neg$, $\wedge$ và $\exists$, và ta thêm mọi công thức con của chúng vào danh sách. Với mỗi công thức $\exists y\, \psi(y, \bar{x})$ trong danh sách và mỗi $\bar{a} \in L_\theta$, cho $w_\psi(\bar{a})$ là $\gamma < \theta$ nhỏ nhất sao cho một $b \in L_\gamma$ nào đó thỏa $\psi^{L_\theta}(b, \bar{a})$. Nếu không có $b$ nào như vậy, đặt $w_\psi(\bar{a}) = 0$.

Cho $\beta < \theta$. Các dãy hữu hạn trong $L_\beta$ tạo thành một tập, nên theo tiên đề thay thế, các giá trị $w_\psi(\bar{a})$ với $\bar{a} \in L_\beta$ có cận trên nhỏ nhất $h(\beta)$, lấy trên mọi $\psi$ của danh sách. Ta cần $h(\beta) < \theta$. Với $\theta = \mathbf{Ord}$, điều này rõ ràng. Với một bản số $\theta$, ta có $|L_\beta| < \theta$ theo phần 4 của @prop:cstr-levels, và tập các dãy hữu hạn trong $L_\beta$ cũng có lực lượng nhỏ hơn $\theta$. Vì $\theta$ chính quy, cận trên nhỏ nhất đó nhỏ hơn $\theta$.

Đặt $\beta_0 = \alpha + 1$, và cho $\beta_{n+1}$ là số lớn hơn trong hai số $\beta_n + 1$ và $h(\beta_n)$. Đặt $\beta = \sup_n \beta_n$. Đây là một số thứ tự giới hạn, và $\beta < \theta$, vì $\theta$ là $\mathbf{Ord}$ hoặc là một bản số chính quy không đếm được. Theo cách dựng, nếu $\bar{a} \in L_\beta$ và một $b \in L_\theta$ nào đó thỏa $\psi^{L_\theta}(b, \bar{a})$ thì một $b \in L_\beta$ nào đó cũng thỏa. Thật vậy, hữu hạn phần tử của $\bar{a}$ thuộc cùng một $L_{\beta_n}$, và khi đó có thể tìm được $b$ trong $L_{\beta_{n+1}}$.

Bây giờ ta chứng minh @eq:cstr-reflection bằng quy nạp theo công thức. Với các công thức nguyên tử, điều này rõ ràng, và nó được giữ qua $\neg$ và $\wedge$. Xét $\exists y\, \psi$ với $\bar{a} \in L_\beta$. Nếu công thức này đúng trong $L_\beta$ thì nhân chứng $b \in L_\beta$ thỏa $\psi^{L_\beta}(b, \bar{a})$, nên $\psi^{L_\theta}(b, \bar{a})$ đúng theo giả thiết quy nạp. Nếu nó đúng trong $L_\theta$ thì có một nhân chứng trong $L_\beta$, và ta dùng giả thiết quy nạp theo chiều kia.
:::

@fig:cstr-reflection cho thấy các bước của chứng minh.

::: figure fig:cstr-reflection {fig=f9-cstr-reflection width=0.85}
Một tầng $L_\beta$ phản chiếu một công thức $\exists y\, \psi(y, a)$. Nếu một phần tử $a \in L_{\beta_n}$ có một nhân chứng trong $\mathbf{L}$ thì phần tử này cũng có một nhân chứng trong $L_{\beta_{n+1}}$. Hợp $L_\beta$ của các tầng này chứa một nhân chứng cho mỗi phần tử của nó, nếu phần tử đó có nhân chứng.
:::

Ta không thực hiện phép chọn nào: ta đã lấy số thứ tự nhỏ nhất có một nhân chứng, và không bao giờ lấy một nhân chứng cụ thể.

## Các tiên đề

::: theorem thm:cstr-zf (L là một mô hình của ZF)
Cho $\varphi$ là một tiên đề của ZF. Khi đó ZF chứng minh $\varphi^{\mathbf{L}}$.
:::

Đây là một sơ đồ, một định lý cho mỗi tiên đề. Vì $\mathbf{L}$ bắc cầu và chứa mọi số thứ tự, sơ đồ này nói rằng $\mathbf{L}$ là một [[inner-model|mô hình trong]].

::: proof
Lớp $\mathbf{L}$ bắc cầu và khác rỗng, nên @prop:absm-axiom-tests cho ta biết phải chỉ ra những gì.

*Các tiên đề ngoại diên và chính quy* đúng trong mỗi lớp bắc cầu khác rỗng.

*Cặp.* Cho $a, b \in \mathbf{L}$. Vì các tầng lớn dần, cả hai thuộc cùng một $L_\alpha$. Khi đó $\{a, b\} \in \operatorname{Def}(L_\alpha) = L_{\alpha + 1}$, theo phần 3 của @prop:cstr-def-basic.

*Hợp.* Cho $A \in L_\alpha$. Các phần tử của các phần tử của $A$ thuộc $L_\alpha$, vì $L_\alpha$ bắc cầu. Vậy
$$ \bigcup A = \{x \in L_\alpha : (L_\alpha, \in) \models \exists y\ (y \in A \wedge x \in y)\} \in L_{\alpha + 1} . $$

*Vô hạn.* Ta có $\omega \in L_{\omega + 1}$.

*Tách.* Cho $A, \bar{p} \in \mathbf{L}$, và cho $\varphi(x, \bar{z})$ là một công thức. Lấy $\alpha$ với $A, \bar{p} \in L_\alpha$. Theo @lem:cstr-reflection có $\beta > \alpha$ sao cho, với mỗi $x \in L_\beta$, hai công thức $\varphi^{L_\beta}(x, \bar{p})$ và $\varphi^{\mathbf{L}}(x, \bar{p})$ tương đương. Ta có $A \subseteq L_\beta$. Vậy theo @lem:absm-two-readings,
$$ \{x \in A : \varphi^{\mathbf{L}}(x, \bar{p})\} = \{x \in L_\beta : (L_\beta, \in) \models x \in A \wedge \varphi(x, \bar{p})\} \in L_{\beta + 1} . $$

*Tập lũy thừa.* Cho $A \in \mathbf{L}$. Trong $\mathbf{V}$ có tập $\mathcal{P}(A) \cap \mathbf{L}$. Với mỗi $x$ thuộc tập này, cho $s(x)$ là $\gamma$ nhỏ nhất với $x \in L_\gamma$. Theo tiên đề thay thế trong $\mathbf{V}$, có một số thứ tự $\gamma$ với $s(x) \le \gamma$ cho mọi $x$ này. Vậy $\mathcal{P}(A) \cap \mathbf{L} \subseteq L_\gamma$, và $L_\gamma \in \mathbf{L}$.

*Thay thế.* Cho $A, \bar{p} \in \mathbf{L}$, và giả sử với mỗi $x \in A$ có đúng một $y \in \mathbf{L}$ với $\psi^{\mathbf{L}}(x, y, \bar{p})$. Theo tiên đề thay thế trong $\mathbf{V}$, có $\gamma$ sao cho mọi $y$ này thuộc $L_\gamma$, và $L_\gamma \in \mathbf{L}$.
:::

::: remark rem:cstr-power-set (Tiên đề tập lũy thừa được dùng ở đâu)
Tiên đề tập lũy thừa trong $\mathbf{V}$ chỉ được dùng cho một tiên đề, đó là tiên đề tập lũy thừa trong $\mathbf{L}$. Tiên đề chọn không được dùng ở đâu cả. Vậy lý thuyết ZF không có tiên đề tập lũy thừa chứng minh rằng $\mathbf{L}$ thỏa mọi tiên đề của ZF, trừ tiên đề tập lũy thừa.
:::

::: example ex:cstr-separation (Vì sao một tầng là không đủ)
Cho $\varphi(x)$ nói rằng “$x$ là một tập các số tự nhiên, và có một số thứ tự $\alpha$ với $x \in L_\alpha$ và $x \notin L_{\omega + 1}$”. Với $x = \mathrm{Tr}$, điều này đúng trong $\mathbf{L}$. Để thấy điều này, ta cần một số thứ tự lớn hơn $\omega + 1$ và dãy các tầng đến số đó. Vậy một tầng như $L_{\omega + 2}$, tuy chứa $\mathrm{Tr}$, không thể thấy rằng $\varphi(\mathrm{Tr})$ đúng: nó không có số thứ tự nào lớn hơn $\omega + 1$. Tầng $L_\beta$ của bổ đề nằm cao hơn nhiều so với các tập trong công thức, để nó có thể trả lời câu hỏi.
:::

Có hai điều khác nhau có thể gọi là “sự phản chiếu” ở đây, và một trong hai không có sẵn. Với mỗi công thức, bổ đề cho một tầng phản chiếu công thức đó. Nó không cho một tầng dùng cho mọi công thức cùng một lúc. Một tầng như vậy sẽ là một mô hình của ZF, và ZF không thể chứng minh rằng có một tầng như thế, nếu ZF phi mâu thuẫn (@thm:inc-second).

::: check chk:cstr-zf
1. Cho $a, b \in L_\alpha$. Tìm một tầng chứa cặp có thứ tự $(a, b)$.
2. Trong trường hợp tập lũy thừa, vì sao $\mathcal{P}(A) \cap \mathbf{L}$ là một tập? Nó có bằng $\mathcal{P}(A)$ không?
3. Trong chứng minh của @lem:cstr-reflection, vì sao ta thực hiện vô hạn bước $\beta_0 < \beta_1 < \dots$ mà không phải một bước?
4. Những tiên đề nào của ZF đúng trong $L_{\omega + \omega}$? Hãy thử các tiên đề cặp, hợp, vô hạn và tập lũy thừa.
:::

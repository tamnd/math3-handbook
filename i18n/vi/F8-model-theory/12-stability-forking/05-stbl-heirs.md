---
title: "Kiểu thừa kế và kiểu đối thừa kế"
source: content/F8-model-theory/12-stability-forking/05-stbl-heirs.md
source_hash: "dc62bda7"
translator: agent
reviewed_by: ""
---

Cho $p$ là một kiểu trên một mô hình $\mathfrak{M}$ và cho $B$ là một tập lớn hơn. Kiểu $p$ có ít nhất một mở rộng thành một kiểu đầy đủ trên $B$, và thường có nhiều mở rộng như vậy. Có mở rộng nào không thêm điều gì mới không? Mục này đưa ra hai câu trả lời, và chỉ ra rằng chúng trùng nhau trong một lý thuyết ổn định.

Từ bây giờ, ta làm việc trong mô hình lớn $\mathbb{U}$ của $T$ (@def:mtyp-big-model). Mọi bộ và mọi tập nhỏ đều ở trong $\mathbb{U}$, và một mô hình $\mathfrak{M}$ là một cấu trúc con sơ cấp nhỏ của $\mathbb{U}$. Hai bộ có cùng kiểu trên một tập nhỏ $A$ khi và chỉ khi một tự đẳng cấu của $\mathbb{U}$ giữ cố định $A$ đưa bộ này tới bộ kia (@thm:mtyp-automorphisms). Ta viết $\models \varphi(a)$ thay cho $\mathbb{U} \models \varphi(a)$, và viết $Mb$ cho tập $M$ cùng với các thành phần của $b$.

::: definition def:stbl-heir (Kiểu thừa kế và kiểu đối thừa kế)
Cho $\mathfrak{M}$ là một mô hình, $M \subseteq B$, $p \in S_n(M)$ và $q \in S_n(B)$ với $p \subseteq q$.

1. Kiểu $q$ là một **kiểu thừa kế** (heir) của $p$ nếu với mỗi $\mathcal{L}(M)$-công thức $\varphi(x, y)$ và mỗi bộ $b$ trong $B$ có $\varphi(x, b) \in q$, có một bộ $b'$ trong $M$ sao cho $\varphi(x, b') \in p$.
2. Kiểu $q$ là một **kiểu đối thừa kế** (coheir) của $p$ nếu mỗi công thức trong $q$ có một nghiệm trong $M$.
:::

Một kiểu thừa kế không có loại công thức nào mới. Nếu nó nói một điều gì đó về $x$ và một bộ mới $b$, thì $p$ đã nói cùng điều ấy về $x$ và một bộ cũ nào đó. Một kiểu đối thừa kế thì ở gần $M$. Mọi điều nó nói đều đúng với một bộ nào đó của $M$. Hai ý tưởng này là ảnh đối xứng gương của nhau.

::: lemma lem:stbl-duality (Kiểu thừa kế và kiểu đối thừa kế là đối ngẫu)
Cho $a$ và $b$ là các bộ và $\mathfrak{M}$ là một mô hình. Khi đó $\operatorname{tp}(a / Mb)$ là một kiểu thừa kế của $\operatorname{tp}(a / M)$ khi và chỉ khi $\operatorname{tp}(b / Ma)$ là một kiểu đối thừa kế của $\operatorname{tp}(b / M)$.
:::

::: proof
Phát biểu thứ nhất nói rằng: với mỗi $\mathcal{L}(M)$-công thức $\varphi(x, y)$ có $\models \varphi(a, b)$, có một bộ $b'$ trong $M$ sao cho $\models \varphi(a, b')$. Phát biểu thứ hai nói rằng mỗi công thức $\varphi(a, y)$ đúng với $b$ có một nghiệm trong $M$. Hai điều này là một.
:::

::: example ex:stbl-heir-order (Trong một thứ tự trù mật, hai loại khác nhau)
Cho $\mathfrak{M} = (\mathbb{Q}, <)$ và cho $p$ là kiểu của một phần tử lớn hơn mọi số hữu tỉ. Cho $b$ là một phần tử như vậy, và $B = \mathbb{Q} \cup \{b\}$. Theo @prop:mtyp-cuts, kiểu $p$ có ba mở rộng lên $B$: $x = b$, hoặc $x > b$, hoặc $x < b$ và $x$ lớn hơn mọi số hữu tỉ.

Mở rộng có $x > b$ là một kiểu thừa kế. Các công thức $\varphi(x, b)$ của nó là những công thức đúng với mọi $x$ đủ lớn. Đây là một điều kiện về $b$ thuộc kiểu $p$, nên một $b' \in \mathbb{Q}$ nào đó cũng thỏa mãn điều kiện ấy. Mở rộng này không phải là một kiểu đối thừa kế, vì $x > b$ không có nghiệm trong $\mathbb{Q}$.

Mở rộng có $x < b$ là một kiểu đối thừa kế. Theo @prop:mtyp-cuts và tính compact, một công thức trong kiểu này đúng với mọi $x$ thỏa mãn $c < x < b$, với một số hữu tỉ $c$ nào đó. Vậy công thức ấy có một nghiệm hữu tỉ. Mở rộng này không phải là một kiểu thừa kế: nó chứa $x < b$, nhưng $p$ không chứa $x < b'$ với số hữu tỉ $b'$ nào. Mở rộng thứ ba $x = b$ không thuộc loại nào trong hai loại. @fig:stbl-heir cho thấy đường thẳng này.
:::

::: figure fig:stbl-heir {fig=f8-stbl-heir width=0.85}
Kiểu của một phần tử lớn hơn mọi số hữu tỉ, và một phần tử mới $b$ thực hiện kiểu ấy. Kiểu thừa kế đặt $x$ ở bên phải $b$, còn kiểu đối thừa kế đặt $x$ ở bên trái $b$ nhưng vẫn lớn hơn mọi số hữu tỉ. Các khoảng cách trong hình không có ý nghĩa gì.
:::

Các kiểu đối thừa kế tồn tại trong mỗi lý thuyết. Với các kiểu thừa kế của những kiểu định nghĩa được, ta có một công thức.

::: lemma lem:stbl-definable-heir (Kiểu đối thừa kế tồn tại, và một kiểu định nghĩa được có đúng một kiểu thừa kế)
Cho $\mathfrak{M}$ là một mô hình, $p \in S_n(M)$ và $M \subseteq B$.

1. Kiểu $p$ có một kiểu đối thừa kế trên $B$.
2. Nếu $p$ định nghĩa được, thì nó có đúng một kiểu thừa kế trên $B$. Kiểu này gồm các công thức $\varphi(x, b)$, với $\varphi$ là một $\mathcal{L}$-công thức và $b$ trong $B$, sao cho $\models d_p \varphi(b)$.
:::

::: proof
1. Cho $\Sigma$ gồm $p$ và mọi $\neg \psi$, trong đó $\psi$ là một $\mathcal{L}(B)$-công thức không có nghiệm trong $M$. Một phần hữu hạn của $\Sigma$ gồm các công thức của $p$, mà phép hội của chúng có một nghiệm $m$ trong mô hình $\mathfrak{M}$, và một số $\neg \psi_i$. Bộ $m$ cũng thỏa mãn các công thức $\neg \psi_i$ này. Vậy $\Sigma$ là tập con của một $q \in S_n(B)$ nào đó. Nếu một công thức $\psi$ trong $q$ không có nghiệm trong $M$, thì $\neg \psi$ sẽ thuộc $q$. Vậy $q$ là một kiểu đối thừa kế.

2. Gọi $q$ là tập các công thức này.

*Tập $q$ là một kiểu.* Cho $\varphi_1(x, b), \dots, \varphi_k(x, b)$ thuộc $q$. Ta có thể dùng chung một bộ $b$ cho tất cả các công thức ấy. Với mọi $m$ trong $M$ có $\models d_p \varphi_1(m) \wedge \dots \wedge d_p \varphi_k(m)$, các công thức $\varphi_i(x, m)$ thuộc $p$, nên chúng có một nghiệm chung. Vậy câu
$$ \forall y \, \Big( \bigwedge_{i \leq k} d_p \varphi_i(y) \to \exists x \bigwedge_{i \leq k} \varphi_i(x, y) \Big) $$
đúng trong $\mathfrak{M}$ và trong $\mathbb{U}$. Do đó các $\varphi_i(x, b)$ có một nghiệm chung. Tương tự, $\mathfrak{M}$ thỏa mãn $\forall y \, (d_p \varphi(y) \vee d_p (\neg \varphi)(y))$. Vậy $q$ chứa $\varphi(x, b)$ hoặc $\neg \varphi(x, b)$ với mỗi $\varphi$ và mỗi $b$. Nó là một kiểu đầy đủ trên $B$ và chứa $p$.

*Đó là một kiểu thừa kế.* Cho $\varphi(x, y)$ là một $\mathcal{L}(M)$-công thức. Ta viết nó dưới dạng $\varphi_0(x, y, m)$ với một $\mathcal{L}$-công thức $\varphi_0$ và $m$ trong $M$. Nếu $\varphi_0(x, b, m) \in q$, thì $\models d_p \varphi_0(b, m)$. Vậy $\exists y \, d_p \varphi_0(y, m)$ đúng trong $\mathbb{U}$ và trong $\mathfrak{M}$. Điều này cho ta $b'$ trong $M$ với $\varphi_0(x, b', m) \in p$.

*Đó là kiểu thừa kế duy nhất.* Cho $q'$ là một kiểu thừa kế của $p$ và $\varphi(x, b) \in q'$. Nếu $d_p \varphi(b)$ sai, thì công thức $\varphi(x, b) \wedge \neg d_p \varphi(b)$ sẽ thuộc $q'$. Do đó với một $b'$ nào đó trong $M$, công thức $\varphi(x, b') \wedge \neg d_p \varphi(b')$ sẽ thuộc $p$. Điều này mâu thuẫn với định nghĩa của $d_p \varphi$. Vậy $q' \subseteq q$, và hai kiểu đầy đủ có tính chất này thì bằng nhau.
:::

## Tính đối xứng của các định nghĩa

Cho $p(x)$ và $q(y)$ là hai kiểu trên cùng một mô hình. Định nghĩa $d_p \varphi(y)$ là một câu hỏi về $y$, và $q$ trả lời câu hỏi ấy. Định nghĩa $d_q \varphi^*(x)$ là một câu hỏi về $x$, và $p$ trả lời câu hỏi ấy. Bổ đề tiếp theo nói rằng hai câu trả lời trùng nhau. Chứng minh của nó trực tiếp dựng một bậc thang ở bên trong mô hình.

::: lemma lem:stbl-harrington (Bổ đề Harrington)
Cho $\varphi(x, y)$ là một công thức ổn định, cho $\mathfrak{M}$ là một mô hình, và cho $p(x)$ và $q(y)$ là các kiểu đầy đủ trên $M$. Cho $\delta(y)$ và $\varepsilon(x)$ là các $\mathcal{L}(M)$-công thức sao cho với mọi bộ $a$ và $b$ trong $M$
$$ \varphi(x, b) \in p \iff \models \delta(b), \qquad \varphi(a, y) \in q \iff \models \varepsilon(a) . $$
Khi đó $\delta(y) \in q$ khi và chỉ khi $\varepsilon(x) \in p$.
:::

::: proof
Giả sử $\delta \in q$ và $\varepsilon \notin p$. Ta chọn các bộ $b_0, a_0, b_1, a_1, \dots$ trong $M$, theo thứ tự này.

Giả sử đã có $a_i, b_i$ với $i < n$, thỏa mãn $\models \neg \varepsilon(a_i)$ và $\models \delta(b_i)$. Khi đó $\neg \varphi(a_i, y) \in q$ với mỗi $i < n$, và ta cũng có $\delta(y) \in q$. Hữu hạn công thức này có một nghiệm chung $b_n$ trong $M$. Vậy
$$ \models \delta(b_n) \quad \text{và} \quad \models \neg \varphi(a_i, b_n) \text{ với } i < n . $$
Bây giờ $\varphi(x, b_j) \in p$ với mỗi $j \leq n$, và ta cũng có $\neg \varepsilon(x) \in p$. Lấy $a_n$ trong $M$ là một nghiệm chung. Vậy
$$ \models \neg \varepsilon(a_n) \quad \text{và} \quad \models \varphi(a_n, b_j) \text{ với } j \leq n . $$
Cuối cùng, $\varphi(a_i, b_j)$ sai nếu $i < j$ và đúng nếu $j \leq i$. Vậy các $a_i, b_i$ tạo thành một bậc thang vô hạn cho $\neg \varphi$. Theo phần 2 của @prop:stbl-boolean, $\varphi$ không ổn định, vô lý.

Nếu $\delta \notin q$ và $\varepsilon \in p$, ta dùng cùng lập luận ấy cho công thức ổn định $\neg \varphi$ với các định nghĩa $\neg \delta$ và $\neg \varepsilon$.
:::

::: theorem thm:stbl-unique-heir (Kiểu thừa kế là kiểu đối thừa kế)
Cho $T$ ổn định, cho $\mathfrak{M}$ là một mô hình, $p \in S_n(M)$ và $M \subseteq B$. Khi đó $p$ có đúng một kiểu thừa kế trên $B$ và đúng một kiểu đối thừa kế trên $B$, và hai kiểu này là cùng một kiểu. Kiểu ấy gồm các công thức $\varphi(x, b)$ với $b$ trong $B$ và $\models d_p \varphi(b)$.
:::

::: proof
Kiểu $p$ định nghĩa được theo @thm:stbl-stable-theories, nên nó có đúng một kiểu thừa kế $q$, và $q$ có dạng đã nêu. Kiểu $p$ có một kiểu đối thừa kế theo phần 1 của @lem:stbl-definable-heir. Cho $q'$ là một kiểu đối thừa kế bất kỳ của $p$ trên $B$, và cho $a$ thực hiện $q'$. Cho $\varphi(x, b) \in q'$, với $\varphi$ là một $\mathcal{L}$-công thức. Ta chỉ ra rằng $\models d_p \varphi(b)$.

Đặt $r = \operatorname{tp}(b / M)$. Vì $\operatorname{tp}(a / Mb)$ là một kiểu đối thừa kế của $p$, kiểu $\operatorname{tp}(b / Ma)$ là một kiểu thừa kế của $r$ (@lem:stbl-duality). Kiểu này chứa $\varphi(a, y)$. Vậy theo phần 2 của @lem:stbl-definable-heir, áp dụng cho kiểu $r$ và công thức đối $\varphi^*$, ta có $\models d_r \varphi^*(a)$. Điều này nghĩa là $d_r \varphi^* \in p$. Bây giờ áp dụng @lem:stbl-harrington cho $p$ và $r$. Ta được $d_p \varphi \in r$, nên $\models d_p \varphi(b)$.

Vậy $q' \subseteq q$, và $q' = q$ vì cả hai đều đầy đủ.
:::

Vậy trong một lý thuyết ổn định, với mỗi tập lớn hơn, một kiểu trên một mô hình có đúng một mở rộng lên tập ấy mà không thêm điều gì mới. Tính chất này cũng đặc trưng cho các lý thuyết ổn định: một lý thuyết mà trong đó các kiểu thừa kế và các kiểu đối thừa kế trùng nhau thì ổn định [@casanovas2007, Hệ quả 7.15]. Ta không dùng chiều ngược lại này.

::: pitfall pit:stbl-heir-model
Định lý nói về các kiểu trên một mô hình. Trên các tập khác, nó có thể sai. Cho $E$ là một quan hệ tương đương có hai lớp, cả hai đều vô hạn. Mọi phần tử có cùng kiểu trên $\emptyset$. Trên một mô hình, có hai kiểu của các phần tử mới, mỗi lớp một kiểu. Một tự đẳng cấu đổi chỗ hai kiểu này, nên không kiểu nào tốt hơn kiểu kia. Mục 12.7 nói điều gì đúng trên các tập khác.
:::

::: check chk:stbl-heirs

1. Cho $\mathfrak{M}$ là một tập vô hạn trong ngôn ngữ rỗng, $p$ là kiểu của một phần tử mới, và $b \notin M$. Tìm kiểu thừa kế của $p$ trên $Mb$, và kiểm tra rằng nó là một kiểu đối thừa kế.
2. Bước nào trong chứng minh của @thm:stbl-unique-heir dùng việc $\varphi$ ổn định, chứ không chỉ dùng việc $p$ định nghĩa được?
3. Cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ là các mô hình, $N \subseteq B$, cho $q \in S_n(N)$ là một kiểu thừa kế của $p \in S_n(M)$, và cho $q' \in S_n(B)$ là một kiểu thừa kế của $q$. Chỉ ra rằng $q'$ là một kiểu thừa kế của $p$.
:::

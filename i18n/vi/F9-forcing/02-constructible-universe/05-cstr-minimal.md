---
title: "Mô hình trong nhỏ nhất"
source: content/F9-forcing/02-constructible-universe/05-cstr-minimal.md
source_hash: "f7cfb9f4"
translator: agent
reviewed_by: ""
---

Cho $N$ là một lớp bắc cầu thỏa ZF và chứa mọi số thứ tự. Một người sống trong $N$ có thể thực hiện phép dựng của Mục 2.3 ở đó. Người ấy bắt đầu với $\emptyset$, lặp đi lặp lại việc lấy các tập con định nghĩa được, và thu được các tầng $L_0^N, L_1^N, L_2^N, \dots$ của $N$. Các tầng này có khác các tầng của ta không? Các tập con định nghĩa được của một tập là như nhau đối với người ấy và đối với ta, theo @prop:cstr-def-absolute. Các bước giới hạn là các hợp. Vậy người ấy phải thu được cùng các tầng.

Nếu người ấy sống trong $\mathbf{L}$ thì người ấy thấy rằng mỗi tập thuộc một $L_\alpha$ nào đó. Người ấy nói “mỗi tập đều xây dựng được”.

::: definition def:cstr-v-equals-l (Tiên đề về tính xây dựng được)
**Tiên đề về tính xây dựng được** là phát biểu $\forall x\, \exists \alpha\ (\alpha \text{ là một số thứ tự} \wedge x \in L_\alpha)$. Ta viết $\mathbf{V} = \mathbf{L}$ cho phát biểu này.
:::

Các chữ $\mathbf{V}$ và $\mathbf{L}$ chỉ các lớp, nhưng $\mathbf{V} = \mathbf{L}$ là một câu duy nhất trong ngôn ngữ của lý thuyết tập hợp. Trong câu này, $L_\alpha$ được viết đầy đủ bằng công thức của phép đệ quy.

::: proposition prop:cstr-l-absolute (Các tầng là tuyệt đối)
Cho $M$ là một lớp bắc cầu trong đó các tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng. Khi đó với mỗi số thứ tự $\alpha \in M$ ta có $L_\alpha \in M$, và $L_\alpha^M = L_\alpha$. Một danh sách hữu hạn $\Lambda_L$ nào đó gồm các tiên đề này là đủ cho kết luận.
:::

::: proof
Với mỗi số thứ tự $\alpha$ ta có
$$ L_\alpha = \bigcup_{\beta < \alpha} \operatorname{Def}(L_\beta) . $$ {#eq:cstr-one-clause}
Với $\alpha = 0$, cả hai vế đều rỗng. Với $\alpha = \gamma + 1$, các tập $\operatorname{Def}(L_\beta) = L_{\beta + 1}$ với $\beta \le \gamma$ là các tập con của tập cuối cùng $L_{\gamma + 1}$. Với $\alpha$ giới hạn, hợp của các tầng $L_{\beta + 1}$ là hợp của mọi tầng nằm dưới $\alpha$. Vậy một quy tắc thay thế cho ba trường hợp của @def:cstr-l.

Đây là một phép đệ quy trên $\mathbf{Ord}$ với quan hệ $\in$. Các phần tử đứng trước $\alpha$ tạo thành chính tập $\alpha$. Mỗi bước được cho bởi một công thức không có tham số: $G(\alpha, s) = \bigcup \{\operatorname{Def}(s(\beta)) : \beta \in \alpha\}$ nếu $s$ là một hàm có tập xác định $\alpha$, và $G(\alpha, s) = \emptyset$ nếu không. Nếu $\alpha, s \in M$ thì mỗi $\operatorname{Def}(s(\beta))$ thuộc $M$ và có cùng nghĩa ở đó, theo @prop:cstr-def-absolute. Theo các tiên đề thay thế và hợp trong $M$, ta cũng có $G(\alpha, s) \in M$, và $G$ tuyệt đối đối với $M$. Bây giờ phần 2 của @thm:absm-recursion nói rằng $\alpha \mapsto L_\alpha$ tuyệt đối đối với $M$. Theo @rem:absm-finite-list và cùng nhận xét đó cho @prop:cstr-def-absolute, chứng minh chỉ dùng hữu hạn tiên đề.
:::

Lớp $\mathbf{L}$ theo nghĩa của $M$ là $\mathbf{L}^M = \bigcup_{\alpha \in M} L_\alpha$. Vậy nó chỉ phụ thuộc vào các số thứ tự của $M$. Nếu $M$ chứa mọi số thứ tự thì $\mathbf{L}^M = \mathbf{L}$. Nếu $M$ là một tập với $M \cap \mathbf{Ord} = \delta$ thì $\delta$ là một số thứ tự giới hạn, và $\mathbf{L}^M = L_\delta$.

::: theorem thm:cstr-minimal (L là mô hình trong nhỏ nhất)
1. Câu $\mathbf{V} = \mathbf{L}$ đúng trong $\mathbf{L}$.
2. Nếu $N$ là một mô hình trong thì $\mathbf{L} \subseteq N$ và $\mathbf{L}^N = \mathbf{L}$.
:::

Phần 1 là một định lý của ZF. Trong phần 2, $N$ được cho bởi một công thức, nên đây là một sơ đồ.

::: proof
*Phần 1.* Theo @thm:cstr-zf, các tiên đề của ZF đúng trong $\mathbf{L}$, và $\mathbf{L}$ bắc cầu. Cho $x \in \mathbf{L}$. Có một số thứ tự $\alpha$ với $x \in L_\alpha$, và $\alpha \in \mathbf{L}$. Theo @prop:cstr-l-absolute với $M = \mathbf{L}$, ta có $L_\alpha^{\mathbf{L}} = L_\alpha$. Vậy “$x \in L_\alpha$” đúng trong $\mathbf{L}$. Vì $x$ là một phần tử bất kỳ của $\mathbf{L}$, câu $\forall x\, \exists \alpha\ x \in L_\alpha$ đúng trong $\mathbf{L}$.

*Phần 2.* Cho $x \in \mathbf{L}$, với $x \in L_\alpha$. Khi đó $\alpha \in N$, vì $N$ chứa mọi số thứ tự. Theo @prop:cstr-l-absolute với $M = N$, ta có $L_\alpha \in N$. Vì $N$ bắc cầu, $x \in N$. Vậy $\mathbf{L} \subseteq N$. Hơn nữa, $\mathbf{L}^N$ là hợp của các tập $L_\alpha^N = L_\alpha$ với $\alpha \in N$. Đó là tất cả các tầng.
:::

@fig:cstr-minimal minh họa phần 2 với ba mô hình trong.

::: figure fig:cstr-minimal {fig=f9-cstr-minimal width=0.95}
Ba mô hình trong, mỗi mô hình có $\mathbf{L}$ ở bên trong. Chúng có cùng các số thứ tự, và chúng khác nhau về độ rộng. Trong bất kỳ mô hình nào trong số này, một người dựng các tập xây dựng được sẽ thu được cùng một lớp $\mathbf{L}$.
:::

Trong một vũ trụ có $\mathbf{V} = \mathbf{L}$, không có mô hình trong nào nhỏ hơn chính $\mathbf{V}$. Vậy với các mô hình trong, ta không thể chỉ ra rằng phủ định của $\mathbf{V} = \mathbf{L}$ phi mâu thuẫn. Phương pháp của Cohen năm 1963 đi theo hướng ngược lại và làm cho một mô hình lớn hơn.

::: corollary cor:cstr-v-equals-l (V = L phi mâu thuẫn tương đối với ZF)
1. Nếu lý thuyết ZF cùng với tiên đề $\mathbf{V} = \mathbf{L}$ mâu thuẫn thì ZF mâu thuẫn.
2. Lý thuyết ZF cùng với tiên đề $\mathbf{V} = \mathbf{L}$ chứng minh tiên đề chọn.
:::

::: proof
Với phần 1, ta dùng @thm:absm-relative-consistency với $T = \mathrm{ZF}$, với lý thuyết $S$ gồm ZF và $\mathbf{V} = \mathbf{L}$, và với lớp $\mathbf{L}$. Lớp này được cho bởi một công thức không có tham số, và ZF chứng minh rằng nó khác rỗng. Lý thuyết ZF chứng minh $\varphi^{\mathbf{L}}$ với mỗi tiên đề $\varphi$ của ZF theo @thm:cstr-zf, và chứng minh $(\mathbf{V} = \mathbf{L})^{\mathbf{L}}$ theo @thm:cstr-minimal.

Với phần 2, cho $x$ là một tập. Theo $\mathbf{V} = \mathbf{L}$, có một $\alpha$ vô hạn với $x \in L_\alpha$, và khi đó $x \subseteq L_\alpha$. Theo phần 4 của @prop:cstr-levels, có một song ánh giữa $L_\alpha$ và số thứ tự $|\alpha|$. Song ánh này cho một thứ tự tốt của $x$. Vậy mỗi tập có một thứ tự tốt, và điều này kéo theo tiên đề chọn (@thm:cho-equivalence).
:::

Vậy nếu ZF phi mâu thuẫn thì ZFC cũng phi mâu thuẫn. Tiên đề chọn không mang đến một mâu thuẫn nào chưa có từ trước. Trong phần 2, mỗi tập nhận một thứ tự tốt riêng. Mục 3.2 làm tốt hơn: mục đó định nghĩa một thứ tự tốt chung cho toàn bộ lớp $\mathbf{L}$.

## Các bản số của L

::: example ex:cstr-cardinals (Một bản số của L có thể không phải là một bản số)
Cho $\omega_1^{\mathbf{L}}$ là số thứ tự nhỏ nhất mà $\mathbf{L}$ gọi là không đếm được. Vậy trong $\mathbf{L}$ không có hàm nào từ $\omega$ lên số thứ tự đó.

Mỗi bản số $\kappa$ của $\mathbf{V}$ là một bản số của $\mathbf{L}$: nếu $\mathbf{L}$ có một song ánh từ $\kappa$ lên một số thứ tự nhỏ hơn thì $\mathbf{V}$ cũng có song ánh đó. Vậy $\omega_1$ là một bản số không đếm được của $\mathbf{L}$, và $\omega_1^{\mathbf{L}} \le \omega_1$. Chiều kia có thể sai. Một hàm từ $\omega$ lên $\omega_1^{\mathbf{L}}$ là một tập, và $\mathbf{V}$ có thể có một hàm như vậy trong khi $\mathbf{L}$ không có. Khi đó $\omega_1^{\mathbf{L}}$ là một số thứ tự đếm được.

Trong ZFC ta không quyết định được trường hợp nào xảy ra. Nếu $\mathbf{V} = \mathbf{L}$ thì $\omega_1^{\mathbf{L}} = \omega_1$. Chương 4 và 5 thêm vào một mô hình một hàm mới từ $\omega$ lên một số thứ tự cho trước, và trong một mở rộng như vậy $\omega_1^{\mathbf{L}}$ có thể đếm được.
:::

Cùng ví dụ này cho thấy điều gì không tuyệt đối. Hàm $\alpha \mapsto L_\alpha$ là như nhau trong $\mathbf{L}$ và trong $\mathbf{V}$, nhưng hàm $\alpha \mapsto \omega_\alpha$ thì không nhất thiết như vậy.

::: pitfall
Lớp $\mathbf{L}$ không nhỏ. Mỗi tầng chỉ nhận một ít tập mới, nhưng $\mathbf{L}$ là một lớp thực sự, và nó chứa mọi số thứ tự. Nếu $\mathbf{V} = \mathbf{L}$ thì nó chứa mọi tập. Không có gì trong ZFC cho ta biết rằng có một tập nào đó thiếu trong $\mathbf{L}$.
:::

::: check chk:cstr-minimal
1. Cho $N_1$ và $N_2$ là các mô hình trong. Chỉ ra rằng $\mathbf{L} \subseteq N_1 \cap N_2$.
2. Cho $M$ là một mô hình bắc cầu đếm được của ZF với $M \cap \mathbf{Ord} = \delta$. Tập $\mathbf{L}^M$ là gì? Nó có phải là một mô hình của ZF không?
3. Vì sao chứng minh phần 2 của @thm:cstr-minimal cần việc $N$ chứa mọi số thứ tự?
4. Vì sao khẳng định “$\mathbf{V} = \mathbf{L}$ đúng trong $\mathbf{L}$” không phải là đúng ngay theo định nghĩa?
:::

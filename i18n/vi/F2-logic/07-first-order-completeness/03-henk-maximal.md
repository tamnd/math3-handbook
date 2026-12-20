---
title: Lý thuyết Henkin tối đại
source: content/F2-logic/07-first-order-completeness/03-henk-maximal.md
source_hash: "40470f9c"
translator: agent
reviewed_by: ""
---

Bước thứ hai của kế hoạch lặp lại bổ đề Lindenbaum của Chương 4 cho các câu của $\mathcal{L}^{+}$. Ta cần các câu xếp thành một danh sách, dạng bậc nhất của tính phi mâu thuẫn tối đại, và các tính chất mà tính tối đại cho ta, giờ có thêm hai phần cho các lượng từ.

## Các câu của ngôn ngữ nhân chứng là đếm được

::: lemma lem:henk-formulas-countable (Ngôn ngữ nhân chứng là đếm được)
Cho $\mathcal{L}$ đếm được. Khi đó $\mathcal{L}^{+}$ đếm được, và tập các câu của $\mathcal{L}^{+}$ cũng vậy. Do đó có một danh sách $\sigma_0, \sigma_1, \sigma_2, \dots$ trong đó mỗi câu của $\mathcal{L}^{+}$ đều xuất hiện.
:::

::: proof
Vì $\mathcal{L}$ đếm được, có một ánh xạ đơn ánh $e$ từ các ký hiệu logic và các ký hiệu của $\mathcal{L}$ vào $\mathbb{N}$. Định nghĩa một ánh xạ $e^{+}$ trên các ký hiệu của $\mathcal{L}^{+}$ bằng đệ quy theo các tầng. Một ký hiệu cũ $s$ nhận $e^{+}(s) = 2 e(s)$. Một xâu $s_1 \cdots s_k$ gồm các ký hiệu của $\mathcal{L}_n$ nhận số $\gamma(e^{+}(s_1), \dots, e^{+}(s_k))$, trong đó $\gamma$ là ánh xạ đơn ánh của @prop:card-finite-sequences, và ta viết $\langle \sigma \rangle$ cho số của xâu $\sigma$. Nhân chứng $c_\sigma$ của một câu $\sigma$ của $\mathcal{L}_n$ nhận $e^{+}(c_\sigma) = 2 \langle \sigma \rangle + 1$. Bằng quy nạp theo $n$, $e^{+}$ đơn ánh trên các ký hiệu của $\mathcal{L}_n$, nên $\sigma \mapsto \langle \sigma \rangle$ đơn ánh trên các xâu của $\mathcal{L}_n$. Khi đó $e^{+}$ đơn ánh trên $\mathcal{L}_{n + 1}$, vì các số chẵn và các số lẻ không trùng nhau. Vậy $e^{+}$ đơn ánh trên $\mathcal{L}^{+}$, và $\mathcal{L}^{+}$ đếm được. Ánh xạ $\sigma \mapsto \langle \sigma \rangle$ trên các câu của $\mathcal{L}^{+}$ cũng đơn ánh, nên tập các câu đếm được. Tập này vô hạn, vì nó chứa $c = c$ với mỗi nhân chứng $c$ trong vô hạn nhân chứng.
:::

Chứng minh không phải chọn gì cả: số của mỗi ký hiệu của $\mathcal{L}^{+}$ được cho bằng một công thức. Điều này quan trọng cho @sec:henk-consequences, nơi một chương trình phải liệt kê các câu.

## Lý thuyết phi mâu thuẫn tối đại có nhân chứng

::: definition def:henk-henkin-theory (Lý thuyết phi mâu thuẫn tối đại và lý thuyết Henkin)
Cho $T$ là một lý thuyết trong một ngôn ngữ $\mathcal{L}'$. Khi đó $T$ là một *lý thuyết phi mâu thuẫn tối đại* nếu $T$ phi mâu thuẫn và, với mỗi câu $\sigma$ của $\mathcal{L}'$ mà $\sigma \notin T$, lý thuyết $T \cup \{\sigma\}$ mâu thuẫn. Một lý thuyết $T$ trong $\mathcal{L}'$ là một **lý thuyết Henkin** nếu với mỗi câu $\exists x \, \varphi$ của $\mathcal{L}'$, có một ký hiệu hằng $c$ của $\mathcal{L}'$ với $T \vdash \exists x \, \varphi \to \varphi[c/x]$.
:::

::: lean def:henk-henkin-theory
:::

Với mỗi lý thuyết $T$ trong $\mathcal{L}$, lý thuyết $T \cup W$ trong $\mathcal{L}^{+}$ là một lý thuyết Henkin, vì mỗi câu $\exists x \, \varphi$ của $\mathcal{L}^{+}$ có tiên đề nhân chứng của nó trong $W$. Mỗi lý thuyết lớn hơn trong $\mathcal{L}^{+}$ cũng là một lý thuyết Henkin. Lý thuyết $T$ trong $\mathcal{L}$ thường không phải: trong $\mathcal{L} = \{P\}$ không có hằng nào cả.

::: proposition prop:henk-maximal-properties (Tính chất của lý thuyết Henkin phi mâu thuẫn tối đại)
Cho $T^{*}$ là một lý thuyết Henkin phi mâu thuẫn tối đại trong $\mathcal{L}'$. Với mọi câu $\sigma$ và $\tau$ của $\mathcal{L}'$, và mỗi công thức $\varphi$ của $\mathcal{L}'$ không có biến tự do nào khác $x$:

1. nếu $T^{*} \vdash \sigma$, thì $\sigma \in T^{*}$;
2. $\bot \notin T^{*}$;
3. đúng một trong hai câu $\sigma$ và $\neg \sigma$ nằm trong $T^{*}$;
4. $\sigma \wedge \tau \in T^{*}$ khi và chỉ khi $\sigma \in T^{*}$ và $\tau \in T^{*}$;
5. $\sigma \vee \tau \in T^{*}$ khi và chỉ khi $\sigma \in T^{*}$ hoặc $\tau \in T^{*}$;
6. $\sigma \to \tau \in T^{*}$ khi và chỉ khi $\sigma \notin T^{*}$ hoặc $\tau \in T^{*}$;
7. $\exists x \, \varphi \in T^{*}$ khi và chỉ khi $\varphi[t/x] \in T^{*}$ với một hạng thức đóng $t$ nào đó;
8. $\forall x \, \varphi \in T^{*}$ khi và chỉ khi $\varphi[t/x] \in T^{*}$ với mỗi hạng thức đóng $t$.
:::

::: proof
Các phần 1 tới 6 có chứng minh như trong @prop:psc-maximal-properties, với câu thay cho công thức. Các chứng minh đó dùng các quy tắc của Chương 3, phép cắt và các sự kiện của @prop:psc-consistent-iff, và những điều này đúng cho lý thuyết (@sec:fnd-theories).

7. Cho $\exists x \, \varphi \in T^{*}$. Vì $T^{*}$ là một lý thuyết Henkin, $T^{*} \vdash \exists x \, \varphi \to \varphi[c/x]$ với một hằng $c$ nào đó, nên ${\to}\mathrm{E}$ cho $T^{*} \vdash \varphi[c/x]$. Theo phần 1, $\varphi[c/x] \in T^{*}$, và $c$ là một hạng thức đóng. Ngược lại, cho $\varphi[t/x] \in T^{*}$ với một hạng thức đóng $t$. Một hạng thức đóng thế được cho $x$, nên ${\exists}\mathrm{I}$ cho $T^{*} \vdash \exists x \, \varphi$, và phần 1 cho $\exists x \, \varphi \in T^{*}$.
8. Nếu $\forall x \, \varphi \in T^{*}$, thì ${\forall}\mathrm{E}$ với hạng thức $t$ cho $T^{*} \vdash \varphi[t/x]$, và áp dụng phần 1. Ngược lại, giả sử $\forall x \, \varphi \notin T^{*}$. Theo phần 3, $\neg \forall x \, \varphi \in T^{*}$. Theo phần 1 của @prop:fnd-quantifier-negation và phần 1, $\exists x \, \neg \varphi \in T^{*}$. Theo phần 7, $\neg \varphi[t/x] \in T^{*}$ với một hạng thức đóng $t$ nào đó, vì $(\neg \varphi)[t/x] = \neg \varphi[t/x]$. Theo phần 3, $\varphi[t/x] \notin T^{*}$.
:::

::: lean prop:henk-maximal-properties
:::

Các phần 7 và 8 có dạng của các mệnh đề cho $\exists$ và $\forall$ trong định nghĩa sự thỏa mãn, với hạng thức đóng thay cho phần tử. Các nhân chứng cần cho phần 7 theo chiều từ trái sang phải. Phần 8 khi đó suy ra từ phần 7. Không có nhân chứng thì phần 7 sai: trong $\mathcal{L} = \{c, P\}$, lý thuyết $\{\exists x \, P(x), \neg P(c)\}$ phi mâu thuẫn, và nó có một mở rộng phi mâu thuẫn tối đại chứa $\exists x \, P(x)$ mà không chứa câu $P(t)$ nào (@exr:henk-no-witness).

## Bổ đề Lindenbaum với nhân chứng

::: theorem thm:henk-lindenbaum (Bổ đề Lindenbaum cho lý thuyết Henkin)
Cho $\mathcal{L}$ đếm được, và cho $T$ là một lý thuyết phi mâu thuẫn trong $\mathcal{L}$. Khi đó có một lý thuyết Henkin phi mâu thuẫn tối đại $T^{*}$ trong $\mathcal{L}^{+}$ với $T \cup W \subseteq T^{*}$.
:::

::: proof
Theo @thm:henk-witness-conservative, $T \cup W$ phi mâu thuẫn. Cho $\sigma_0, \sigma_1, \dots$ là danh sách của @lem:henk-formulas-countable, và định nghĩa các lý thuyết $T_n$ trong $\mathcal{L}^{+}$ bằng đệ quy:
$$ T_0 = T \cup W, \qquad T_{n + 1} = \begin{cases} T_n \cup \{\sigma_n\} & \text{nếu } T_n \cup \{\sigma_n\} \text{ phi mâu thuẫn}, \\ T_n & \text{trong trường hợp còn lại}. \end{cases} $$
Cho $T^{*}$ là hợp của mọi $T_n$. Chứng minh của @thm:psc-lindenbaum, giữ nguyên từng chữ, chỉ ra rằng $T^{*}$ phi mâu thuẫn và tối đại. Một phép suy dẫn của $\bot$ từ $T^{*}$ có hữu hạn giả thiết mở, nên tất cả chúng nằm trong một $T_N$. Và một câu $\sigma_n \notin T^{*}$ đã không được thêm vào ở bước $n$, nên $T_n \cup \{\sigma_n\} \subseteq T^{*} \cup \{\sigma_n\}$ mâu thuẫn. Vì $W \subseteq T^{*}$, lý thuyết $T^{*}$ là một lý thuyết Henkin.
:::

Mọi nhân chứng đều có mặt ngay từ đầu, nên phép đệ quy chính là phép đệ quy của Chương 4, không thay đổi gì. @fig:henk-enumeration theo dõi các bước đầu của nó cho một lý thuyết nhỏ.

::: example ex:henk-enumeration (Các bước đầu của phép đệ quy)
Cho $\mathcal{L} = \{P\}$ với một ký hiệu quan hệ một ngôi $P$, và cho $T = \{\exists x \, P(x), \exists x \, \neg P(x)\}$. Viết $a$ và $b$ cho các nhân chứng của $\exists x \, P(x)$ và $\exists x \, \neg P(x)$. Từ $T \cup W$, ${\to}\mathrm{E}$ cho $P(a)$ và $\neg P(b)$. Giả sử danh sách các câu của $\mathcal{L}^{+}$ bắt đầu bằng $a = b$, $P(a)$, $P(b)$, $\forall x \, P(x)$ và $\exists x \, (x = a)$.

- $a = b$ không được thêm vào: từ $a = b$ và $P(a)$, ${=}\mathrm{E}$ cho $P(b)$, và cùng với $\neg P(b)$ điều này cho $\bot$.
- $P(a)$ được thêm vào, vì đã có $T_1 \vdash P(a)$.
- $P(b)$ không được thêm vào, vì $T_2 \vdash \neg P(b)$.
- $\forall x \, P(x)$ không được thêm vào: ${\forall}\mathrm{E}$ với hạng thức $b$ cho $P(b)$.
- $\exists x \, (x = a)$ được thêm vào, nhờ ${=}\mathrm{I}$ và ${\exists}\mathrm{I}$. Nhân chứng $d$ của nó là một hằng của $\mathcal{L}_2$, và tiên đề nhân chứng cho $d = a$.

Các câu không được thêm vào vẫn được quyết định: phủ định của chúng xuất hiện sau trong danh sách và được thêm vào lúc đó. Trong mô hình hạng thức của mục sau, $a$ và $d$ sẽ là tên của cùng một phần tử, còn $b$ là tên của một phần tử khác.
:::

::: figure fig:henk-enumeration {fig=f2-henk-enumeration width=0.95}
Năm bước đầu của chứng minh @thm:henk-lindenbaum cho $T = \{\exists x \, P(x), \exists x \, \neg P(x)\}$. Lý thuyết bắt đầu là $T \cup W$. Mỗi câu của danh sách được thêm vào (dấu đặc) hoặc bị bỏ qua (dấu rỗng). Lý do nằm ở bên phải nó: một câu bị bỏ qua khi lý thuyết hiện có suy dẫn ra phủ định của nó. Khi $\exists x \, (x = a)$ được thêm vào, nhân chứng $d$ của nó và tiên đề từ $W$ cho $d = a$.
:::

Phép đệ quy là một định nghĩa, không phải một chương trình. Để quyết định $T_n \cup \{\sigma_n\}$ có phi mâu thuẫn không, ta phải biết rằng không có phép suy dẫn nào của $\bot$, và việc tìm kiếm qua các phép suy dẫn nói chung không thể chỉ ra điều này. Vậy $T^{*}$ tồn tại, nhưng nói chung ta không tính được nó. @sec:henk-consequences quay lại điểm này.

::: check chk:henk-maximal
1. Cho $T^{*}$ như trong @ex:henk-enumeration. Có phải $\exists x \, \neg (x = a) \in T^{*}$ không? Hãy chỉ ra một hạng thức đóng $t$ với $\neg (t = a) \in T^{*}$.
2. Chứng minh rằng một lý thuyết phi mâu thuẫn tối đại chứa $\sigma \vee \neg \sigma$ với mỗi câu $\sigma$, bằng phần 5 của @prop:henk-maximal-properties và phần 3.
3. Trong chứng minh của phần 8, chiều nào đã dùng việc $T^{*}$ là một lý thuyết Henkin?
:::

---
title: "Một lập luận forcing chứng minh điều gì"
source: content/F9-forcing/05-forcing-theorem/08-fnam-metatheory.md
source_hash: "a5c38545"
translator: agent
reviewed_by: ""
---

Giả sử bạn tìm được một poset sao cho $M[G]$ luôn chứa một tập gồm $\aleph_2$ số thực. Chứng minh của bạn bắt đầu bằng “cho $M$ là một mô hình bắc cầu đếm được của ZFC”. Nhưng ZFC không chứng minh được rằng có một mô hình như vậy, nếu ZFC phi mâu thuẫn (@prop:absm-no-model). Bạn đã chứng minh được điều gì?

## Từ các mô hình đến tính phi mâu thuẫn

Hãy xem một mâu thuẫn có thể có. Nếu ZFC cùng với phủ định của CH là mâu thuẫn, thì có một chứng minh của $\bot$. Đó là một văn bản hữu hạn, và nó chỉ dùng hữu hạn tiên đề, chẳng hạn 20 tiên đề. Vậy ta cần một mở rộng $M[G]$ mà trong đó 20 tiên đề này và $\neg$CH đều đúng. Phần 2 của @thm:fnam-zfc cho một danh sách hữu hạn $\Lambda$ đủ dùng cho $M$, và với một danh sách hữu hạn thì có một mô hình.

::: theorem thm:fnam-consistency (Forcing và tính phi mâu thuẫn)
Cho $\psi$ là một câu của lý thuyết tập hợp. Giả sử có một danh sách hữu hạn $\Lambda_0$ các tiên đề của ZFC sao cho ZFC chứng minh được:

> Với mỗi mô hình bắc cầu đếm được $M$ của $\Lambda_0$, có một poset forcing $\mathbb{P} \in M$ và một bộ lọc generic $G$ trên $\mathbb{P}$ đối với $M$ sao cho $\psi$ đúng trong $M[G]$.

Nếu ZFC phi mâu thuẫn, thì ZFC cùng với tiên đề $\psi$ phi mâu thuẫn.

Giả thiết này đúng nếu ZFC chứng minh được câu “có một poset forcing $\mathbb{P}$ với $\mathbb{1} \Vdash^* \psi$”.
:::

::: proof
Giả sử có một chứng minh của một mâu thuẫn từ ZFC và $\psi$. Đặt $\Delta$ là danh sách hữu hạn các tiên đề của ZFC trong chứng minh này. Phần 2 của @thm:fnam-zfc cho một danh sách hữu hạn $\Lambda_1$ ứng với $\Delta$. Đặt $\Lambda$ là $\Lambda_0$ cùng với $\Lambda_1$.

Bây giờ ta lập luận trong ZFC. Theo @thm:absm-ctm, có một mô hình bắc cầu đếm được $M$ của $\Lambda$. Theo giả thiết, có $\mathbb{P}$ và $G$ sao cho $\psi$ đúng trong $M[G]$. Theo cách chọn $\Lambda_1$, mọi câu của $\Delta$ đúng trong $M[G]$. Vậy ta có một tập khác rỗng mà trong đó $\Delta$ và $\psi$ đều đúng. Các quy tắc logic dẫn từ những câu đúng trong một tập đến những câu đúng trong tập đó. Ta đi theo từng bước của chứng minh đã cho, và $\bot$ đúng trong $M[G]$. Điều này là vô lý. Vậy ZFC chứng minh được một mâu thuẫn.

Với khẳng định cuối, cho $\Lambda_0$ chứa các tiên đề dùng để chứng minh câu đó, và các tiên đề mà chứng minh của định lý forcing cho $\psi$ dùng trong $M$. Nếu $M$ là một mô hình bắc cầu đếm được của $\Lambda_0$, thì có một $\mathbb{P} \in M$ sao cho $\mathbb{1} \Vdash^* \psi$ đúng trong $M$. Lấy một bộ lọc generic $G$. Theo @lem:fnam-star-truth, câu $\psi$ đúng trong $M[G]$.
:::

Chứng minh dùng những gì? Nó biến một chứng minh của mâu thuẫn trong một lý thuyết thành một chứng minh của mâu thuẫn trong lý thuyết kia. Mỗi bước là một thao tác hữu hạn trên các văn bản hữu hạn. Vậy định lý này là một phát biểu về các chứng minh hữu hạn, và một lý thuyết yếu về các đối tượng hữu hạn có thể chứng minh nó. Định lý không cần mô hình nào của ZFC, và các từ “mô hình bắc cầu đếm được của ZFC” trong chương này chỉ là một cách nói ngắn gọn, như Mục 1.7 đã nói.

Lý thuyết cơ sở có thể lớn hơn ZFC. Cho $\chi$ là một câu, chẳng hạn một câu về một bản số lớn. Nếu ZFC cùng với $\chi$ chứng minh được giả thiết trên, cho các mô hình của một danh sách hữu hạn các tiên đề của ZFC cùng với $\chi$, thì tính phi mâu thuẫn của ZFC cùng với $\chi$ cho tính phi mâu thuẫn của ZFC cùng với $\psi$. Chứng minh vẫn như cũ.

## Những phát biểu nào giữ nguyên

Hai mô hình $M$ và $M[G]$ là bắc cầu, và $M \subseteq M[G]$. Vậy Chương 1 cho ta biết điều gì không thể thay đổi. Trong bảng, $x$ và $\alpha$ thuộc $M$.

| phát biểu | từ $M$ sang $M[G]$ | từ $M[G]$ sang $M$ |
|---|---|---|
| phát biểu $\Delta_0$ về $x$ | có | có |
| $\alpha$ là một số thứ tự, $\alpha = \omega$ | có | có |
| $x$ đếm được | có | không |
| $\alpha$ là một bản số | không | có |
| CH | không | không |

*Đếm được.* Một song ánh giữa $x$ và $\omega$ trong $M$ vẫn còn trong $M[G]$. Nhưng $M[G]$ có thể có một song ánh mới. Đặt $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1^M)$. Theo @prop:fpos-generic-function, bộ lọc generic cho một ánh xạ từ $\omega$ lên $\omega_1^M$. Vậy số thứ tự mà $M$ gọi là $\omega_1$ là đếm được trong $M[G]$, và trong mô hình này nó không còn là một bản số.

*Bản số.* Nếu một ánh xạ trong $M$ cho thấy $\alpha$ không phải là một bản số, thì cùng ánh xạ đó thuộc $M[G]$. Vậy mọi bản số của $M[G]$ đều là bản số của $M$.

*CH.* Cả hai câu trả lời “không” đến từ Chương 6. Mục 6.4 làm cho CH sai trong một mở rộng, và Mục 6.6 làm cho CH đúng.

::: pitfall
Câu “$M[G]$ có cùng các số thứ tự với $M$” không nói rằng $M[G]$ có cùng các bản số với $M$. Trong một lập luận forcing, $\aleph_1$ và $2^{\aleph_0}$ phải được đọc trong một mô hình. Hãy viết $\omega_1^M$ hoặc $\omega_1^{M[G]}$ nếu có chỗ chưa rõ.
:::

## Giá trị Boole

Một phát biểu $\varphi$ của ngôn ngữ forcing có thể được một số điều kiện cưỡng bức và không được các điều kiện khác cưỡng bức. Tất cả các điều kiện cưỡng bức $\varphi$ hợp lại thành một đối tượng.

::: definition def:fnam-boolean-value (Giá trị Boole)
Đặt $\mathbb{B} = \operatorname{RO}(\mathbb{P})$, được tính trong $M$. **Giá trị Boole** của một phát biểu $\varphi$ của ngôn ngữ forcing với các tên trong $M^{\mathbb{P}}$ là
$$ \lVert \varphi \rVert = \{p \in \mathbb{P} : p \Vdash \varphi\} . $$
:::

Theo @cor:fnam-rules, tập $U = \lVert \varphi \rVert$ là mở, và $p \in U$ nếu $U$ trù mật dưới $p$. Vậy $U = \neg \neg U$, và $\lVert \varphi \rVert$ là một tập mở chính quy, tức là một phần tử của $\mathbb{B}$. Nhắc lại từ @thm:fpos-completion ánh xạ $e: \mathbb{P} \to \mathbb{B}$ vào bổ sung đầy đủ. Ở đây $\neg U = \{q : q \perp u \text{ với mọi } u \in U\}$.

::: proposition prop:fnam-boolean-rules (Các quy tắc cho giá trị Boole)
Cho $\varphi$ và $\psi$ là các phát biểu của ngôn ngữ forcing.

1. Ta có $e(p) \le \lVert \varphi \rVert$ khi và chỉ khi $p \Vdash \varphi$.
2. Ta có $\lVert \neg \varphi \rVert = \neg \lVert \varphi \rVert$, $\lVert \varphi \wedge \psi \rVert = \lVert \varphi \rVert \wedge \lVert \psi \rVert$ và $\lVert \varphi \vee \psi \rVert = \lVert \varphi \rVert \vee \lVert \psi \rVert$.
3. Ta có $\lVert \forall x\, \varphi(x) \rVert = \bigwedge_\tau \lVert \varphi(\tau) \rVert$ và $\lVert \exists x\, \varphi(x) \rVert = \bigvee_\tau \lVert \varphi(\tau) \rVert$, trong đó $\tau$ chạy trên $M^{\mathbb{P}}$.
4. Nếu $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, thì $\varphi$ đúng trong $M[G]$ khi và chỉ khi $G \cap \lVert \varphi \rVert \ne \emptyset$.
:::

::: proof
*Phần 1.* Tập $\lVert \varphi \rVert$ là mở chính quy. Vậy nó nhận $e(p) = \neg \neg \mathord{\downarrow} p$ làm tập con khi và chỉ khi nó nhận $\mathord{\downarrow} p$ làm tập con, và điều này nghĩa là $p \Vdash \varphi$.

*Phần 2 và 3.* Theo @cor:fnam-rules, $p \Vdash \neg \varphi$ khi và chỉ khi không có $q \le p$ nào thuộc $\lVert \varphi \rVert$. Vì $\lVert \varphi \rVert$ là mở, điều này nói rằng $p$ không tương thích với bất kỳ phần tử nào của tập đó. Trong $\mathbb{B}$, cận dưới lớn nhất là giao, nên các quy tắc cho $\wedge$ và $\forall$ là các quy tắc của @lem:fnam-forces-rules. Cận trên nhỏ nhất của một họ các tập mở chính quy là $\neg \neg$ của hợp, tức là tập các $p$ sao cho hợp trù mật dưới $p$. Đây là quy tắc cho $\vee$ và $\exists$. Các tập $\lVert \varphi(\tau) \rVert$ tạo thành một tập trong $M$, vì chúng là các phần tử của $\mathbb{B}$.

*Phần 4.* Đây là @thm:fnam-truth.
:::

Với $\mathbb{P} = \{\mathbb{1}, a, b\}$, đại số $\mathbb{B}$ có bốn phần tử $\emptyset$, $\{a\}$, $\{b\}$ và $\mathbb{P}$. Tên $\tau = \{(\emptyset, a)\}$ có $\lVert \tau = \check{0} \rVert = \{b\}$ và $\lVert \tau = \check{1} \rVert = \{a\}$. Cận trên nhỏ nhất của hai giá trị này là $\mathbb{P}$, mặc dù ngoài $a$ và $b$ không có điều kiện nào quyết định đẳng thức nào trong hai đẳng thức là đúng.

Vậy “$\varphi$ được $p$ cưỡng bức” là một bất đẳng thức trong một đại số, và mỗi phát biểu có một giá trị chân lý trong $\mathbb{B}$. Các giá trị nằm giữa $0$ và $1$ ứng với các phát biểu mà $\mathbb{1}$ không quyết định.

## Forcing trên vũ trụ

Nhiều cuốn sách viết “cho $G$ generic trên $\mathbf{V}$”. Nếu mỗi điều kiện của $\mathbb{P}$ có hai mở rộng không tương thích, thì không có bộ lọc nào như vậy: tập $\mathbb{P} \setminus G$ trù mật (chứng minh của @prop:fpos-not-in-model). Nhưng quan hệ $\Vdash^*$ và các giá trị Boole có nghĩa trong $\mathbf{V}$. Quan hệ này và các giá trị này chỉ nói về các tên và các điều kiện.

::: proposition prop:fnam-universe (Forcing trên vũ trụ)
Với mỗi tiên đề $\sigma$ của ZFC, ZFC chứng minh được: $\mathbb{1} \Vdash^* \sigma$ với mọi poset forcing $\mathbb{P}$. Nếu $\mathbb{1} \Vdash^* \varphi$ và $\psi$ suy ra được từ $\varphi$ bằng logic, thì $\mathbb{1} \Vdash^* \psi$.
:::

::: proof
Giả sử $\mathbb{1} \Vdash^* \sigma$ là sai với một poset nào đó. Theo phần 3 của @lem:fnam-star-rules, có một điều kiện $p$ với $p \Vdash^* \neg \sigma$. Vậy câu “có $\mathbb{P}$ và $p \in \mathbb{P}$ với $p \Vdash^* \neg \sigma$” là đúng. Theo @cor:absm-ctm-parameters, câu này đúng trong một mô hình bắc cầu đếm được $M$ của một danh sách hữu hạn dài tùy ý. Lấy $\mathbb{P}, p \in M$ như vậy và một bộ lọc generic $G$ với $p \in G$. Khi đó $\sigma$ sai trong $M[G]$, mâu thuẫn với phần 2 của @thm:fnam-zfc. Khẳng định thứ hai có cùng chứng minh: nếu khẳng định này sai, sẽ có một mô hình $M[G]$ thỏa mãn $\varphi$ và $\neg \psi$.
:::

Vậy câu “cho $G$ generic trên $\mathbf{V}$, và làm việc trong $\mathbf{V}[G]$” có thể được đọc như một chứng minh về $\Vdash^*$. Mỗi câu của chứng minh được $\mathbb{1}$ cưỡng bức, hoặc được điều kiện mà văn bản đã đặt trong $G$ cưỡng bức. Mục 12.4 dựng mô hình của các tên với giá trị Boole ứng với cách đọc này. Trong cuốn này, ta tiếp tục dùng các mô hình đếm được, vì khi đó bộ lọc là một tập mà bạn có thể cầm trong tay.

::: check chk:fnam-metatheory
1. Một sinh viên nói: “Forcing chỉ ra rằng ZFC không chứng minh được CH, nhưng chỉ với giả thiết rằng có một mô hình bắc cầu đếm được của ZFC.” Bạn trả lời thế nào?
2. Phát biểu “$x$ là hữu hạn” có như nhau trong $M$ và $M[G]$ không? Còn phát biểu “$x$ là tập mọi tập con của $\omega$” thì sao?
3. Với $\operatorname{Fn}(\omega, 2)$, mô tả tập $\lVert \check{0} \in \dot{c} \rVert$ và phần bù của nó trong $\mathbb{B}$.
4. Giả sử $\mathbb{1}$ không cưỡng bức $\varphi$ và cũng không cưỡng bức $\neg \varphi$. Bạn biết gì về $\lVert \varphi \rVert$?
:::

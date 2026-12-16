---
title: Ngôn ngữ có kích thước bất kỳ
source: content/F2-logic/07-first-order-completeness/06-henk-uncountable.md
source_hash: "d600dd2b"
translator: agent
reviewed_by: ""
---

## Bổ đề Zorn thay cho danh sách {#sec:henk-uncountable-link link=A2}

Mục này nối chương với [[zorns-lemma|bổ đề Zorn]] của A2 (@thm:fld-zorn), và phần còn lại của cuốn sách không phụ thuộc vào nó. Cho tới giờ ngôn ngữ $\mathcal{L}$ là đếm được. Điều này được dùng một lần, trong @thm:henk-lindenbaum, để xếp các câu của $\mathcal{L}^{+}$ thành một danh sách. Các ngôn ngữ có kích thước bất kỳ xuất hiện trong thực tế. Chương 8 thêm một hằng mới cho mỗi phần tử của một cấu trúc, và cấu trúc đó có thể không đếm được.

Hãy xem các bước còn lại với một ngôn ngữ $\mathcal{L}$ có kích thước bất kỳ. Ngôn ngữ nhân chứng $\mathcal{L}^{+}$ và tập $W$ các tiên đề nhân chứng được định nghĩa như trong @def:henk-witness, với một hằng mới cho mỗi câu $\exists x \, \varphi$ của mỗi tầng. Chứng minh của @thm:henk-witness-conservative mỗi lần lấy hữu hạn tiên đề nhân chứng, và không dùng kích thước của ngôn ngữ. Mô hình hạng thức, @prop:henk-well-defined và @thm:henk-truth-lemma cũng không dùng danh sách câu nào. Vậy chỉ bổ đề Lindenbaum phải thay đổi, và bổ đề Zorn thay cho danh sách, như trong mục cuối của Chương 4.

::: proposition prop:henk-any-language (Tính đầy đủ cho ngôn ngữ bất kỳ)
Cho $\mathcal{L}$ là một ngôn ngữ có kích thước bất kỳ. Mỗi lý thuyết phi mâu thuẫn $T$ trong $\mathcal{L}$ đều nằm trong một lý thuyết Henkin phi mâu thuẫn tối đại trong $\mathcal{L}^{+}$. Do đó $T$ có một mô hình, và với mỗi công thức $\varphi$ của $\mathcal{L}$, $T \models \varphi$ kéo theo $T \vdash \varphi$.
:::

::: proof
Cho $P$ là tập các lý thuyết phi mâu thuẫn trong $\mathcal{L}^{+}$ chứa $T \cup W$, được sắp theo $\subseteq$. Tập này khác rỗng, vì $T \cup W \in P$ theo @thm:henk-witness-conservative. Cho $C$ là một [[chain-in-order|xích]] khác rỗng trong $P$ (@def:fld-chain), và cho $U$ là hợp các phần tử của nó. Một phép suy dẫn của $\bot$ từ $U$ sẽ có hữu hạn giả thiết mở. Mỗi giả thiết nằm trong một phần tử của $C$, và vì $C$ là một xích, một trong các phần tử này chứa tất cả chúng. Phần tử đó sẽ mâu thuẫn. Vậy $U \in P$, và $U$ là một cận trên của $C$. Theo bổ đề Zorn, $P$ có một phần tử tối đại $T^{*}$. Nếu $T^{*} \cup \{\sigma\}$ phi mâu thuẫn với một câu $\sigma \notin T^{*}$, thì nó sẽ là một phần tử lớn hơn của $P$. Vậy $T^{*}$ phi mâu thuẫn tối đại, và nó là một lý thuyết Henkin, vì $W \subseteq T^{*}$. Phần còn lại là chứng minh của @thm:henk-model-existence và @thm:henk-completeness, với $T^{*}$ này thay cho $T^{*}$ của @thm:henk-lindenbaum.
:::

Chứng minh không lập danh sách nào, nhưng nó dùng bổ đề Zorn, một dạng của tiên đề chọn. Với một ngôn ngữ đếm được, danh sách của @lem:henk-formulas-countable đã thực hiện mọi lựa chọn bằng một quy tắc, và không cần dạng nào của tiên đề chọn.

Kích thước của mô hình đi theo kích thước của ngôn ngữ. Miền của nó là ảnh của tập các hạng thức đóng của $\mathcal{L}^{+}$, và đây là các xâu hữu hạn gồm các ký hiệu. Nếu $\mathcal{L}$ vô hạn, tập các xâu hữu hạn gồm các ký hiệu của $\mathcal{L}$ có cùng kích thước với $\mathcal{L}$, và mỗi tầng của $\mathcal{L}^{+}$ thêm nhiều nhất chừng đó hằng. Vậy mô hình hạng thức có nhiều nhất $|\mathcal{L}| + \aleph_0$ phần tử, trong đó $|\mathcal{L}| + \aleph_0$ là kích thước lớn hơn trong hai kích thước $|\mathcal{L}|$ và $\aleph_0$. Sự kiện về các xâu là một định lý của số học bản số, mà tập sách này không chứng minh. F3 Lý thuyết tập hợp chứng minh nó, và Chương 8 dùng cận này.

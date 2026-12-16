---
title: Tóm tắt
source: content/F2-logic/07-first-order-completeness/summary.md
source_hash: "53e5b144"
translator: agent
reviewed_by: ""
---

- Định lý đầy đủ của Gödel nói rằng $T \models \varphi$ kéo theo $T \vdash \varphi$ (@thm:henk-completeness). Nó tương đương với định lý tồn tại mô hình: mỗi lý thuyết phi mâu thuẫn đều có một mô hình (@thm:henk-model-existence). Cùng với tính đúng đắn, $\vdash$ và $\models$ là cùng một quan hệ (@cor:henk-strong-completeness).
- Chứng minh có bốn bước (@fig:henk-plan): nhân chứng, một lý thuyết phi mâu thuẫn tối đại, mô hình hạng thức và bổ đề chân trị.
- Mỗi câu $\exists x \, \varphi$ nhận một hằng mới $c$ và tiên đề nhân chứng $\exists x \, \varphi \to \varphi[c/x]$, theo các tầng $\mathcal{L} \subseteq \mathcal{L}_1 \subseteq \mathcal{L}_2 \subseteq \cdots$ (@def:henk-witness). Một hằng mới đóng vai một biến (@lem:henk-new-constant). Vì vậy các tiên đề nhân chứng giữ một lý thuyết phi mâu thuẫn và không chứng minh thêm câu mới nào của $\mathcal{L}$ (@thm:henk-witness-conservative).
- Bổ đề Lindenbaum của Chương 4, áp dụng cho một danh sách các câu của $\mathcal{L}^{+}$, cho một lý thuyết Henkin phi mâu thuẫn tối đại $T^{*}$ (@thm:henk-lindenbaum). Nó chứa $\exists x \, \varphi$ khi và chỉ khi nó chứa một trường hợp riêng $\varphi[t/x]$ nào đó (@prop:henk-maximal-properties).
- Mô hình hạng thức có các phần tử là các hạng thức đóng theo môđun đẳng thức chứng minh được (@def:henk-term-model). Các quy tắc cho đẳng thức làm nó xác định tốt, và nó làm một câu nguyên tử đúng khi và chỉ khi lý thuyết suy dẫn ra câu đó (@prop:henk-well-defined).
- Bổ đề chân trị nói rằng mô hình hạng thức của $T^{*}$ thỏa chính xác các câu của $T^{*}$ (@thm:henk-truth-lemma). Nó được chứng minh bằng quy nạp theo số phép nối và lượng từ, với các nhân chứng trong trường hợp $\exists$.
- Một lý thuyết phi mâu thuẫn trong một ngôn ngữ đếm được có một mô hình đếm được (@cor:henk-countable-model). Với bổ đề Zorn, định lý đúng cho các ngôn ngữ có kích thước bất kỳ (@prop:henk-any-language).
- Bao đóng tương đẳng tính xem một tập hữu hạn các đẳng thức đóng suy dẫn ra những đẳng thức đóng nào, bằng union-find (@alg:henk-congruence-closure, @prop:henk-closure-correct).
- Một chương trình có thể liệt kê các câu hằng đúng logic (@prop:henk-listable), nhưng không chương trình nào quyết định được tính hằng đúng logic (@thm:henk-church). Tính đầy đủ nói về logic. Tính bất toàn của Chương 11 nói về các lý thuyết.

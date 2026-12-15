---
title: Tóm tắt
source: content/F2-logic/03-propositional-deduction/summary.md
source_hash: "1a1fded4"
translator: agent
reviewed_by: ""
---

- Một hệ chứng minh có các chứng minh hữu hạn mà một thuật toán có thể kiểm tra, và nó nên đúng đắn và đầy đủ (@sec:pnd-why). Một bảng có $2^n$ hàng và không có dạng nào cho các lượng từ, còn một chứng minh có thể ngắn.
- Một phép suy dẫn là một cây các công thức được dựng bằng các quy tắc suy luận (@def:pnd-rule, @def:pnd-derivation). Các nhãn ghi lại một quy tắc rút bỏ những giả thiết nào, và các giả thiết mở là các giả thiết còn lại (@def:pnd-open-assumption). $\Gamma \vdash \varphi$ có nghĩa là một phép suy dẫn của $\varphi$ có mọi giả thiết mở nằm trong $\Gamma$ (@def:pnd-derivable).
- Mỗi phép nối có các quy tắc đưa vào và loại bỏ (@fig:pnd-rule-chart). ${\to}\mathrm{I}$ rút bỏ một giả thiết, ${\to}\mathrm{E}$ là modus ponens, ${\vee}\mathrm{E}$ là chứng minh chia trường hợp, và ${\bot}\mathrm{E}$ kết luận một công thức bất kỳ từ $\bot$. $\neg \varphi$ thay cho $\varphi \to \bot$, và $\varphi \leftrightarrow \psi$ thay cho một phép hội của hai phép kéo theo.
- Quy tắc RAA suy dẫn $\varphi$ từ một phép suy dẫn của $\bot$ từ $\neg \varphi$. Với nó ta suy dẫn được $\varphi \vee \neg \varphi$, $\neg \neg \varphi \to \varphi$ và luật Peirce (@prop:pnd-excluded-middle, @prop:pnd-double-negation, @prop:pnd-peirce). Không có nó ta được logic trực giác (@def:pnd-intuitionistic), logic này suy dẫn được $\neg \neg (p \vee \neg p)$ nhưng không suy dẫn được $p \vee \neg p$.
- Các định lý về phép suy dẫn được chứng minh bằng quy nạp trên phép suy dẫn (@lem:pnd-induction-derivations): phép làm yếu, tính hữu hạn của các giả thiết được dùng, phép cắt và $\Gamma \cup \{\varphi\} \vdash \psi \iff \Gamma \vdash \varphi \to \psi$ (@prop:pnd-weakening, @prop:pnd-finite-assumptions, @prop:pnd-cut, @prop:pnd-move-assumption). Các quy tắc dẫn xuất, như modus tollens và các luật De Morgan (@prop:pnd-de-morgan), là cách viết tắt cho các phép suy dẫn.
- Một hệ Hilbert có ba lược đồ tiên đề và modus ponens (@def:pnd-hilbert-system). Định lý suy diễn của nó (@thm:pnd-deduction) cần đúng H1 và H2, và nó suy dẫn ra cùng các công thức trong $\to$ và $\bot$ như suy diễn tự nhiên (@thm:pnd-hilbert-equivalent, @alg:pnd-hilbert-to-nd).
- @alg:pnd-check kiểm tra một phép suy dẫn từ gốc đi lên với một phạm vi các nhãn, trong thời gian tuyến tính (@prop:pnd-check). Cách trình bày theo các dòng đánh số có hộp mang cùng thông tin như cây.
- Trong Lean các quy tắc là các hạng thức: ${\to}\mathrm{I}$ là `fun`, ${\to}\mathrm{E}$ là phép áp dụng, và RAA là `Classical.byContradiction` (@sec:pnd-lean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma \vdash \varphi$ | $\varphi$ suy dẫn được từ $\Gamma$ trong suy diễn tự nhiên | @sec:pnd-trees |
| $\vdash \varphi$ | $\varphi$ suy dẫn được mà không cần giả thiết nào | @sec:pnd-trees |
| $\Gamma \vdash_{\mathrm{i}} \varphi$ | $\varphi$ suy dẫn được từ $\Gamma$ mà không dùng RAA | @sec:pnd-classical |
| $\Gamma \vdash_{\mathrm{H}} \varphi$ | $\varphi$ suy dẫn được từ $\Gamma$ trong hệ Hilbert | @sec:pnd-hilbert |

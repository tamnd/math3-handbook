---
title: "Tóm tắt"
source: content/F9-forcing/09-martins-axiom/summary.md
source_hash: "5a1390d3"
translator: agent
reviewed_by: ""
---

- Với mỗi poset có ccc và không quá $\kappa$ tập trù mật, $\mathrm{MA}(\kappa)$ cho một bộ lọc gặp tất cả các tập đó (@def:itma-ma). Tiên đề này đúng với $\kappa = \aleph_0$ và sai với $\kappa = 2^{\aleph_0}$ (@prop:itma-bounds). Chỉ cần xét các poset có lực lượng không vượt quá $\kappa$ (@lem:itma-small).
- Khi có $\mathrm{MA}(\kappa)$, hợp của $\kappa$ tập có độ đo không là một tập có độ đo không (@thm:itma-null), và hợp của $\kappa$ tập gầy là một tập gầy (@thm:itma-meager).
- Khi có $\mathrm{MA}(\aleph_1)$, không có đường thẳng Suslin nào (@thm:itma-suslin), và tích của hai poset có ccc cũng có ccc (@thm:itma-product).
- Khi có $\mathrm{MA}(\kappa)$, một tập con của $\omega$ mã hóa một tập con của một họ hầu rời nhau có lực lượng $\kappa$. Vậy $2^\kappa = 2^{\aleph_0}$ (@thm:itma-almost-disjoint), và khi có MA, continuum là chính quy (@cor:itma-regular).
- Hai bước forcing là một bước với $\mathbb{P} * \dot{\mathbb{Q}}$ (@thm:itma-two-step). Nếu cả hai bước đều có ccc, thì phép lặp hai bước có ccc (@thm:itma-ccc-two-step).
- Các phép lặp giá hữu hạn giữ ccc (@thm:itma-ccc-iteration). Nếu độ dài chính quy và không đếm được, thì các tập nhỏ xuất hiện trước bước cuối cùng (@lem:itma-reals-last-stage).
- Nhờ sổ phân lượt (@lem:itma-bookkeeping, @alg:itma-bookkeeping), một phép lặp cho một mô hình của MA với $2^{\aleph_0} = \kappa$ (@thm:itma-solovay-tennenbaum). Vậy ZFC, nếu phi mâu thuẫn, không quyết định giả thuyết Suslin (@cor:itma-suslin-independent).
- Ta có $\aleph_1 \le \mathfrak{p} \le \mathfrak{t} \le \mathfrak{b} \le \mathfrak{d} \le 2^{\aleph_0}$ (@thm:itma-inequalities), và khi có MA, bốn dấu cuối là dấu bằng (@prop:itma-ma-characteristics).
- PFA và MM đòi hỏi các bộ lọc cho nhiều poset hơn (@def:itma-pfa). Từ mỗi tiên đề này suy ra $2^{\aleph_0} = \aleph_2$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{MA}(\kappa)$, $\mathrm{MA}$ | tiên đề Martin cho $\kappa$ tập trù mật, và cho mọi $\kappa < 2^{\aleph_0}$ | @sec:itma-axiom |
| $\mathbb{A}_\varepsilon$ | poset các tập mở có độ đo nhỏ hơn $\varepsilon$ | @sec:itma-category-measure |
| $\mathbb{P}_T$ | cây $T$ lật ngược, xem như một poset | @sec:itma-consequences |
| $A_x$ | nhánh của cây nhị phân mà $x \in 2^\omega$ tạo ra | @sec:itma-consequences |
| $\dot{\mathbb{Q}}$ | một tên của một poset | @sec:itma-two-step |
| $\mathbb{P} * \dot{\mathbb{Q}}$ | phép lặp hai bước | @sec:itma-two-step |
| $G * H$ | bộ lọc generic của hai bước $G$ và $H$ | @sec:itma-two-step |
| $\operatorname{supp}(p)$ | giá của điều kiện $p$ | @sec:itma-iteration |
| $i_{\beta\alpha}$ | phép nhúng từ $\mathbb{P}_\beta$ vào $\mathbb{P}_\alpha$ | @sec:itma-iteration |
| $G_\beta$ | hạn chế của $G$ trên $\beta$ bước đầu tiên | @sec:itma-iteration |
| $f \le^* g$, $A \subseteq^* B$ | đúng, trừ một số hữu hạn ngoại lệ | @sec:itma-characteristics |
| $\mathfrak{p}$, $\mathfrak{t}$ | số giả giao và số tháp | @sec:itma-characteristics |
| $\mathfrak{b}$, $\mathfrak{d}$ | số chặn và số trội | @sec:itma-characteristics |

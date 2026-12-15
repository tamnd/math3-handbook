---
title: Tóm tắt
source: content/F2-logic/05-first-order-languages/summary.md
source_hash: "e1c82347"
translator: agent
reviewed_by: ""
---

- Một ngôn ngữ bậc nhất là một tập các ký hiệu hằng, ký hiệu hàm và ký hiệu quan hệ, mỗi ký hiệu hàm và ký hiệu quan hệ có một số ngôi (@def:fol-language). Các biến, các phép nối, $\forall$, $\exists$ và $=$ là như nhau trong mỗi ngôn ngữ.
- Các hạng thức được dựng từ các biến và các ký hiệu hằng bằng các ký hiệu hàm, ở dạng Ba Lan (@def:fol-term). Một phép đếm trọng số cho thấy một hạng thức chỉ có một cách đọc (@thm:fol-unique-readability).
- Các công thức được dựng từ các công thức nguyên tử bằng các phép nối và các lượng từ (@def:fol-formula), và chúng cũng chỉ có một cách đọc (@prop:fol-formula-readability). Một lần xuất hiện của $x$ bên trong một công thức con $\forall x \, \psi$ hoặc $\exists x \, \psi$ là ràng buộc, và các lần xuất hiện khác là tự do (@def:fol-free-occurrence). Một câu không có lần xuất hiện tự do nào (@def:fol-sentence).
- Một cấu trúc có một miền khác rỗng và một diễn giải cho mỗi ký hiệu (@def:fol-structure). Các bảng cho các cấu trúc hữu hạn, và một cấu trúc cho một ký hiệu quan hệ hai ngôi là một đồ thị có hướng.
- Phép đệ quy của Tarski định nghĩa $\mathfrak{A} \models \varphi[s]$, với $s(x \mid a)$ cho mỗi $a$ tại một lượng từ (@def:fol-satisfaction). Chỉ các biến tự do là quan trọng (@thm:fol-coincidence), nên một câu đúng hoặc sai trong một cấu trúc. Trên một cấu trúc hữu hạn, @alg:fol-eval quyết định sự thỏa mãn.
- Một mô hình của một tập câu thỏa mãn mỗi câu trong đó (@def:fol-model). $\Gamma \models \varphi$ khi mỗi cấu trúc và phép gán thỏa mãn $\Gamma$ đều thỏa mãn $\varphi$, và một công thức hằng đúng logic đúng trong mỗi cấu trúc dưới mỗi phép gán (@def:fol-consequence). Các câu có thể nói “có ít nhất $n$ phần tử” và “có đúng $n$ phần tử” (@prop:fol-at-least-n).
- Phép thế $\varphi[t/x]$ thay các lần xuất hiện tự do của $x$ (@def:fol-term-substitution). Khi không biến nào của $t$ bị bắt (@def:fol-substitutable), $\varphi[t/x]$ nói về giá trị của $t$ điều mà $\varphi$ nói về $x$ (@thm:fol-substitution). Đổi tên các biến ràng buộc trước (@prop:fol-renaming) làm mỗi phép thế trở nên an toàn.
- Các cấu trúc con giữ các công thức không có lượng từ (@prop:fol-substructure-qf), và các đẳng cấu giữ mọi công thức (@thm:fol-isomorphism-invariance). Vậy một câu có thể chỉ ra rằng hai cấu trúc không đẳng cấu, như tính trù mật làm với $(\mathbb{Z}, <)$ và $(\mathbb{Q}, <)$.
- Mỗi công thức tương đương logic với một công thức có mọi lượng từ ở đầu (@thm:fol-prenex).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c^{\mathfrak{A}}$ | diễn giải của một ký hiệu trong cấu trúc $\mathfrak{A}$, cũng vậy với $f^{\mathfrak{A}}$ và $R^{\mathfrak{A}}$ | @sec:fol-structures |
| $\operatorname{FV}(\varphi)$ | tập các biến có một lần xuất hiện tự do trong một công thức | @sec:fol-formulas |
| $t^{\mathfrak{A}}[s]$ | giá trị của một hạng thức trong một cấu trúc dưới một phép gán biến | @sec:fol-satisfaction |
| $\mathfrak{A} \models \varphi[s]$ | cấu trúc thỏa mãn công thức dưới phép gán biến | @sec:fol-satisfaction |
| $\Gamma \models \varphi$ | $\varphi$ là một hệ quả của $\Gamma$ trong logic bậc nhất | @sec:fol-models |
| $\varphi[t/x]$ | công thức $\varphi$ với mỗi lần xuất hiện tự do của $x$ được thay bởi hạng thức $t$ | @sec:fol-substitution |
| $\mathfrak{A} \cong \mathfrak{B}$ | các cấu trúc đẳng cấu | @sec:fol-isomorphism |

---
title: "Dãy khớp dài"
source: content/A10-homological-algebra/02-long-exact-sequences/index.md
source_hash: "59d3b368"
translator: agent
reviewed_by: ""
---

Ba phức lập thành một dãy khớp ngắn, và ta biết đối đồng điều của hai trong số đó. Ta có thể nói gì về phức thứ ba? Một lớp của phức thương có thể không nâng lên được, và cản trở là một lớp của phức con ở bậc tiếp theo. @fig:lexh-ladder cho thấy các nhóm ở mọi bậc nối với nhau thành một sợi chỉ như thế nào.

::: figure fig:lexh-ladder {fig=a10-lexh-ladder width=0.95}
Dãy khớp dài dưới dạng một đường xoắn ốc. Mỗi vòng có đối đồng điều của $A$, $B$ và $C$ ở một bậc. Mũi tên có màu $\delta$ dẫn từ $C$ ở một bậc đến $A$ ở bậc tiếp theo.
:::

Chương này dựng sợi chỉ đó trong một phạm trù abel bất kỳ, rồi hỏi mũi tên $\delta$ đến từ đâu. Câu trả lời là một phức, nón của một cấu xạ. Mọi dãy khớp ngắn các phức, sai khác một tựa đẳng cấu, là dãy của một nón. Nón còn có một tính đối xứng mà một dãy khớp ngắn không có: ta có thể xoay nó. Sau ba lần xoay, ta trở lại chỗ xuất phát, cao hơn một bậc.

## Mục tiêu

Sau chương này, bạn có thể:

- viết dãy khớp dài của một dãy khớp ngắn các phức, và tính cấu xạ nối của nó bằng một phép săn;
- tìm đồng điều modulo $n$ của một phức các nhóm không xoắn từ đồng điều nguyên của nó, và nói đồng cấu Bockstein nhìn thấy gì;
- viết nón và trụ của một cấu xạ với dấu đúng, và đọc từ nón xem cấu xạ có phải là một tựa đẳng cấu hay một tương đương đồng luân không;
- thay một dãy khớp ngắn các phức bằng một nón, và nói khi nào phép thay là một tương đương đồng luân;
- xoay một tam giác nón, và viết các dãy khớp dài của các lớp đồng luân;
- dùng dãy của một hình vuông tích thớ và bện của một hợp thành.

## Kiến thức cần có

Bạn cần Chương 1: các [[cochain-complex|phức]] trong một [[abelian-category|phạm trù abel]], các [[homotopy-of-complexes|đồng luân]], các [[quasi-isomorphism|tựa đẳng cấu]], [[shift-of-complex|phép dịch chuyển]] và [[hom-complex|phức Hom]] cùng các dấu của chúng (@sec:chcx-signs), phép săn bằng phủ (@sec:chcx-covers) và [[snake-lemma|bổ đề con rắn]] ở dạng của @thm:chcx-snake. Mục cuối dùng các [[pullback-square|hình vuông tích thớ]] và các [[filtered-colimit|đối giới hạn lọc]] từ F6 (@def:lim-pullback, @def:lim-filtered).

---
title: "Đại số tự do và định lý HSP của Birkhoff"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/index.md
source_hash: "5355a289"
translator: agent
reviewed_by: ""
---

Nhóm, vành và dàn là các lớp đại số được định nghĩa bằng các đồng nhất thức, tức là các đẳng thức đúng với mọi giá trị của các biến. Trường và miền nguyên thì không, dù các tiên đề của chúng trông gần như giống nhau. Chương này tìm tính chất quyết định điều đó. Một lớp được định nghĩa bằng các đồng nhất thức khi và chỉ khi nó đóng với ảnh đồng cấu, đại số con và tích. Đây là định lý HSP của Birkhoff. Chứng minh của định lý xây dựng, với mỗi lớp, một đại số chỉ thỏa mãn các đồng nhất thức mà lớp đó buộc phải có: đại số tự do của lớp. Cũng đại số đó chứng minh rằng năm quy tắc của logic đẳng thức suy dẫn được mọi đồng nhất thức đúng trong mọi mô hình của một tập các đồng nhất thức. @fig:hsp-opening cho thấy ba lớp không được định nghĩa bằng các đồng nhất thức.

::: figure fig:hsp-opening {fig=a14-hsp-opening width=0.85}
Ba lớp mà các đồng nhất thức không định nghĩa được. Với mỗi lớp, một toán tử đưa một thành viên ra khỏi lớp. Ba đại số đó là một tích của hai trường, một thương của một miền nguyên và một thương của một nhóm không xoắn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán với các toán tử lớp $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$, và chứng minh định lý của Tarski rằng $\mathsf{HSP}(\mathcal{K})$ là đa tạp các đại số nhỏ nhất chứa $\mathcal{K}$;
- xây dựng đại số hạng thức, và dùng các phép toán hạng thức để mô tả các đại số con được sinh bởi một tập;
- xây dựng đại số tự do của một lớp và dùng tính chất phổ dụng của nó;
- chứng minh định lý HSP của Birkhoff, và chứng tỏ một lớp cho trước không phải là đa tạp bằng cách tìm toán tử mà lớp đó không đóng với;
- suy dẫn các đồng nhất thức bằng năm quy tắc của logic đẳng thức, và chứng minh rằng các quy tắc đó là đầy đủ;
- tính các đại số tự do của đa tạp sinh bởi một đại số hữu hạn, bên trong một lũy thừa hữu hạn của đại số đó.

## Kiến thức cần có

Từ A3, bạn cần [[group|nhóm]], [[abelian-group|nhóm abel]] và [[free-group|nhóm tự do]] (@def:pres-free-group, @thm:pres-universal). Từ A4, bạn cần [[ring|vành]] (@def:rng-ring) và [[integral-domain|miền nguyên]]. Từ F2, bạn cần [[first-order-term|hạng thức]] và [[unique-readability|tính đọc duy nhất]] (@def:fol-term, @thm:fol-unique-readability), và [[boolean-function|hàm Boole]]. Từ F3, bạn cần [[proper-class|lớp]], [[axiom-of-choice|tiên đề chọn]] và [[set-rank|hạng]] (@def:zfc-class, @def:cum-rank). Từ Chương 1, bạn cần [[closure-operator|toán tử bao đóng]] và [[polarity|phép đối cực]] (@thm:ltc-polarity). Từ Chương 2, bạn cần các dàn phân phối tự do (@prop:mdi-free-distributive). Từ Chương 6, bạn cần toàn bộ chương đó: đại số, đồng cấu, tích, tương đẳng và các định lý đẳng cấu.

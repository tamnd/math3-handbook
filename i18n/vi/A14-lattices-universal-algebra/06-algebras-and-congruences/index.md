---
title: "Đại số, tương đẳng và các định lý đẳng cấu"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/index.md
source_hash: "d2b404e1"
translator: agent
reviewed_by: ""
---

Nhóm, vành và môđun đều có một định lý đẳng cấu thứ nhất, và ba chứng minh đó là cùng một chứng minh. Chương này tìm đối tượng chung đứng sau chúng. Đối tượng đó không phải là nhóm con chuẩn tắc hay iđêan, mà là một quan hệ tương đương tương thích với các phép toán, gọi là một tương đẳng. Với các tương đẳng, các định lý đẳng cấu đúng với các đại số thuộc loại bất kỳ, kể cả các dàn, nơi một lớp không nhất thiết xác định quan hệ. Các tương đẳng của một đại số lập thành một dàn đại số. Chương kết thúc với định lý của Birkhoff: mỗi đại số là một tích trực tiếp con của các đại số bất khả quy trực tiếp con.

::: figure fig:alc-opening {fig=a14-alc-opening width=0.85}
Một định lý trong ba bối cảnh. Một đồng cấu $h \colon A \to B$ phân tích qua đại số thương theo quan hệ $h(a) = h(a')$. Với các nhóm, các vành và các môđun, một lớp xác định quan hệ này: một nhóm con chuẩn tắc, một iđêan hoặc một môđun con.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả các nhóm, vành, môđun, dàn và tựa nhóm như các đại số, và tính các đại số con và các tích;
- tính các tương đẳng của một đại số nhỏ, và tính các tương đẳng chính bằng các xích Mal'cev;
- chứng minh ba định lý đẳng cấu và định lý tương ứng với mọi đại số;
- chứng minh rằng dàn tương đẳng của một đại số là dàn đại số, và phát biểu định lý Grätzer-Schmidt và tình trạng của bài toán biểu diễn dàn hữu hạn;
- tách một đại số thành một tích bằng một cặp tương đẳng nhân tử;
- chứng minh định lý biểu diễn trực tiếp con của Birkhoff, và tìm các đại số Boole và các dàn phân phối bất khả quy trực tiếp con.

## Kiến thức cần có

Từ A3, bạn cần [[group|nhóm]], [[normal-subgroup|nhóm con chuẩn tắc]], [[quotient-group|nhóm thương]] và các định lý đẳng cấu (@thm:hom-first-isomorphism, @thm:hom-second-isomorphism, @thm:hom-third-isomorphism). Từ A4, bạn cần [[ideal|iđêan]] (@def:rng-ideal), [[quotient-ring|vành thương]] và [[module|môđun]] (@def:modh-module). Từ F1, bạn cần [[equivalence-relation|quan hệ tương đương]] và [[quotient-set|tập thương]] (@def:quotient-set). Từ F2, bạn cần [[first-order-language|ngôn ngữ bậc nhất]], hạng thức và [[first-order-structure|cấu trúc]] (@def:fol-language, @def:fol-term, @def:fol-structure), và [[boolean-algebra|đại số Boole]]. Mục 8 dùng [[zorn-lemma|bổ đề Zorn]] (@thm:cho-zorn). Từ Chương 1, bạn cần hệ tập đóng và [[algebraic-lattice|dàn đại số]] (@thm:ltc-algebraic-lattice). Từ Chương 2, bạn cần $N_5$, $M_3$ và định lý biểu diễn các dàn phân phối (@thm:mdi-representation).

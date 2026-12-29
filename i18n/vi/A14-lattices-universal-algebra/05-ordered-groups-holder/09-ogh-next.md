---
title: "Nhóm sắp thứ tự dẫn tới đâu"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/09-ogh-next.md
source_hash: "f4692b35"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả và các mối liên hệ mà không chứng minh.

Một nhóm là sắp thứ tự trái khi nó có một thứ tự toàn phần được phép nhân bên trái bảo toàn. Clay và Rolfsen chứng minh rằng một thứ tự trái Archimedes cũng được phép nhân bên phải bảo toàn, một kết quả mà họ ghi công cho Conrad [@clayrolfsen2015, Lemma 2.2]. Vì vậy định lý Hölder mở rộng được cho các thứ tự trái. Họ cũng mô tả thứ tự trái Dehornoy của nhóm bện $B_n$ [@clayrolfsen2015, Section 7.2] [@dehornoy1994]. Một bện là dương khi nó có một từ trong đó phần tử sinh $\sigma_i$ có chỉ số nhỏ nhất chỉ xuất hiện với các số mũ dương.

Các nhóm-l abel có một đơn vị mạnh liên hệ với các đại số MV. Caramello và Russo bắt đầu từ tương đương của Mundici giữa các phạm trù của hai loại cấu trúc này [@mundici1986]. Họ tổng quát hóa nó thành một tương đương Morita giữa các lý thuyết của hai loại đó [@caramellorusso2013]. Tập F8 xét các nhóm sắp thứ tự được, và lộ trình dự kiến Tập A23 là một tập trọn vẹn về chúng.

Mathlib có, ở commit fc4f59e577f, các lớp `Archimedean` và `MulArchimedean`. Nó có phép nhúng `Archimedean.exists_orderAddMonoidHom_real_injective` của một nhóm abel sắp thứ tự Archimedes vào $\mathbb{R}$, và `hahnEmbedding_isOrderedAddMonoid` cho @thm:ogh-hahn. Nó cũng có `Real.nonemptyOrderRingHom` cho các trường Archimedes, và `oneLePart` và `leOnePart` cho các phần của @eq:ogh-parts. Các bổ đề `inf_mul_sup` và `CommGroup.toDistribLattice` của nó cho @thm:ogh-l-group-distributive với các nhóm-l abel. Cuốn sách này không tìm thấy dạng nào của Bước 1 của @thm:ogh-holder, cho các nhóm không nhất thiết abel, trong Mathlib vào ngày 2026-12-29 [@mathlib2026].

Chương 6 bắt đầu phần thứ hai của tập này, về các đại số thuộc loại bất kỳ.

::: check chk:ogh-next

1. Cuốn sách này không tìm thấy phần nào của @thm:ogh-holder trong Mathlib?
2. Kết quả nào của Mathlib bao gồm @thm:ogh-hahn?
:::

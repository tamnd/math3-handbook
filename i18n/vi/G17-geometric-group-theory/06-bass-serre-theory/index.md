---
title: "Lý thuyết Bass-Serre"
source: content/G17-geometric-group-theory/06-bass-serre-theory/index.md
source_hash: "594d0cfe"
translator: agent
reviewed_by: ""
---

Trong @fig:bsth-opening, ba nhóm tác động lên các cây, và các đồ thị thương ở bên dưới đều nhỏ. Đồ thị thương không cho ta lấy lại nhóm. Nhưng nếu ta ghi thêm các nhóm con ổn định tại các đỉnh và các cạnh của nó, thì ta được toàn bộ nhóm.

::: figure fig:bsth-opening {fig=g17-bsth-opening width=1.0}
Ba nhóm tác động lên các cây. Dưới mỗi cây là đồ thị thương của nó. Với $D_\infty$, các đỉnh rỗng là trung điểm của các cạnh cũ.
:::

Lý thuyết này cho các dạng chuẩn tắc của các tích hỗn hợp và của các nhóm $BS(m, n)$, và nó mô tả các nhóm con của chúng. Với cây của Chương 5, nó chứng minh định lý Stallings: một nhóm hữu hạn sinh có nhiều hơn một đầu thì tách trên một nhóm hữu hạn. Ở cuối chương, ta gặp những nhóm hoàn toàn không tách.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm đồ thị thương và các nhóm con ổn định của một tác động lên một cây;
- dùng các dạng chuẩn tắc và bổ đề Britton để quyết định một từ có bằng $1$ hay không;
- viết một nhóm tác động lên một cây thành một tích hỗn hợp, một mở rộng HNN hoặc một đồ thị các nhóm;
- viết một ma trận của $SL(2, \mathbb{Z})$ thành một từ theo hai phần tử sinh có cấp hữu hạn;
- chứng minh rằng một nhóm cố định một đỉnh của mỗi cây.

## Kiến thức cần có

Bạn cần cây và cây tối đại (@def:svk-graph, @def:svk-maximal-tree), tích hỗn hợp (@def:svk-amalgam), phép trình bày (@def:pres-presentation) và các nhóm của @sec:wmet-gallery. Mục 6.7 dùng các lát cắt và cây cấu trúc của Chương 5 (@thm:gend-structure-tree). Như trước, các nhóm tác động từ bên trái và $[x, y] = xyx^{-1}y^{-1}$.

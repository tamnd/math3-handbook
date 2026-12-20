---
title: Ghi chú
source: content/A6-modules/14-morita-equivalence/notes.md
source_hash: "4711cf77"
translator: agent
reviewed_by: ""
---

## Lịch sử

Morita chứng minh @thm:mrt-morita, chiều đảo của nó và @thm:mrt-center năm 1958 [@morita1958], trong một bài báo về các đối ngẫu của phạm trù môđun. Phép chuyển của @thm:mrt-matrix thì cũ hơn. Bass đưa ra dạng dùng môđun sinh xạ ảnh trong các bài giảng năm 1962 [@bass1962], và cặp song môđun của @exr:mrt-bass1968 trong cuốn sách của ông về K-lý thuyết đại số [@bass1968, Chapter II]. Gabriel [@gabriel1962] và Mitchell [@mitchell1964] mô tả các phạm trù abel tương đương với phạm trù môđun.

## Đi tiếp từ đây

A8 nghiên cứu môđun trên các đại số nhóm và các đại số hữu hạn chiều khác, và ở đó mỗi đại số có thể được thay bằng vành cơ bản của nó. Gabriel đưa quiver vào lý thuyết đại số [@gabriel1972], và theo một định lý của Gabriel, mỗi đại số cơ bản trên một trường đóng đại số là một thương của một đại số đường đi $kQ$. A10 dùng các phép tương đương trong đại số đồng điều: một phép tương đương bảo toàn các môđun xạ ảnh, các môđun nội xạ và các dãy khớp, nên các vành tương đương Morita với nhau có cùng chiều toàn cục.

Trong Mathlib [@mathlib2026], `MoritaEquivalence R A B` là một phép tương đương `R`-tuyến tính `ModuleCat A ≌ ModuleCat B`, và `ModuleCat.matrixEquivalence` là phép tương đương của @thm:mrt-matrix. Môđun sinh xạ ảnh, lũy đẳng đầy đủ và @prop:mrt-brauer vẫn còn là các mục TODO ở đó, và chưa có định lý nào về vành cơ bản.

## Sách khác

[@andersonfuller1992] trình bày lý thuyết Morita ở Chương 6, với môđun sinh xạ ảnh, các định lý Morita và vành cơ bản. [@lam1999] trình bày nó ở Chương 7, với nhiều ví dụ về các tính chất bất biến Morita.

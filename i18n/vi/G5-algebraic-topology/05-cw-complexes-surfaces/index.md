---
title: "Phức CW và sự phân loại mặt"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/index.md
source_hash: "163b2135"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu với một điểm. Dán thêm hai cung, với mọi đầu mút của chúng tại điểm đó, và bạn có hình số tám. Dán một hình vuông vào nó dọc theo vòng $a b a^{-1} b^{-1}$, và bạn có mặt xuyến (@fig:cw-opening). Mỗi bước dán một đĩa có số chiều lớn hơn một dọc theo biên của nó. Các mặt cầu, các không gian xạ ảnh, các đồ thị và mọi mặt đóng đều được dựng theo cách này. Chương này làm cho ý tưởng đó chính xác dưới dạng phức CW. Sau đó chương dùng các từ của đa giác để liệt kê mọi mặt đóng, và chứng minh rằng không có hai mặt nào trong danh sách là như nhau.

::: figure fig:cw-opening {fig=g5-cw-opening width=0.95}
Mặt xuyến từ các ô của nó. (a) Một điểm $v$, khung $0$ chiều. (b) Hai cạnh $a$ và $b$ với các đầu mút tại $v$, khung $1$ chiều, chính là hình số tám. (c) Một hình vuông được dán dọc theo $a b a^{-1} b^{-1}$, cho ra mặt xuyến.
:::

Số đếm đan dấu của các ô, ở đây là $1 - 2 + 1 = 0$, cùng với tính định hướng được quyết định một không gian là mặt đóng nào.

Mục 5.1 dán các ô và dựng các mặt cầu từ chúng. Mục 5.2 định nghĩa phức CW, các khung và các phức con của chúng, và đưa ra các ô của các không gian xạ ảnh thực và phức. Mục 5.3 chứng minh rằng một tập compact chỉ gặp hữu hạn ô, rằng các cặp CW có tính chất mở rộng đồng luân, và rằng $S^\infty$ co rút được. Mục 5.4 đọc ra một phép trình bày của nhóm cơ bản từ các ô. Mục 5.5 biến các từ của đa giác thành các mặt đóng và giới thiệu tổng liên thông. Mục 5.6 chứng minh sự phân loại các mặt đóng bằng cách cắt và dán. Mục 5.7 so sánh nó với giống của các mặt trơn.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng các không gian bằng cách dán các ô, và nhận ra kết quả nhờ một ánh xạ từ các ô;
- phát biểu định nghĩa của một phức CW, với các khung, các ánh xạ đặc trưng và các phức con của nó, và đưa ra các cấu trúc ô trên các mặt cầu, các không gian xạ ảnh và các tích;
- dùng tính hữu hạn của các tập compact và tính chất mở rộng đồng luân của các cặp CW;
- viết một phép trình bày của nhóm cơ bản của một phức CW từ các ô của nó;
- tính đặc trưng Euler và kiểu của một từ của một đa giác, bằng tay và bằng gói Go `surfaces`;
- rút gọn một từ về dạng chuẩn tắc của nó bằng cách cắt và dán, và gọi tên mặt của nó;
- quyết định hai mặt đóng có đồng phôi hay không.

## Kiến thức cần có

Từ Chương 3 bạn cần các đồ thị và các cây tối đại (@def:svk-graph, @lem:svk-maximal-tree, @thm:svk-graph-free), [[cell-attachment|dán một ô]] và tác động của nó lên nhóm (@thm:svk-attach-cell, @prop:svk-higher-cells), và các nhóm của các mặt cùng các abel hóa của chúng (@prop:svk-surfaces, @cor:svk-abelianization-distinguishes). Từ Chương 2 bạn cần tính bất biến đồng luân (@thm:fgrp-homotopy-invariance) và các nhóm của đường tròn và các mặt cầu (@thm:fgrp-circle, @prop:fgrp-sphere). Từ Chương 1 bạn cần tính chất mở rộng đồng luân của đĩa (@thm:htpy-disc-hep), các đồng luân trên các thương (@lem:htpy-quotient-product) và việc co một không gian con co rút được (@thm:htpy-collapse). Từ G1 bạn cần các [[quotient-topology|không gian thương]] và các không gian dán (@thm:spq-quotient-universal, @def:spq-adjunction), tôpô cuối (@def:tmap-final), các tập compact trong các không gian Hausdorff (@thm:tcpt-compact-closed, @thm:tcpt-homeomorphism) và các [[topological-manifold|đa tạp]] (@def:ury-manifold).

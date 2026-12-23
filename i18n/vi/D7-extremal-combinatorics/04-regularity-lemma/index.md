---
title: "Bổ đề chính quy Szemerédi"
source: content/D7-extremal-combinatorics/04-regularity-lemma/index.md
source_hash: "bea270bc"
translator: agent
reviewed_by: ""
---

Ma trận kề của một đồ thị là một bảng vuông có một hàng và một cột cho mỗi đỉnh. Một ô đen ở hàng $u$ và cột $v$ có nghĩa là $u$ và $v$ kề nhau. @fig:szrl-opening cho thấy hai bảng như vậy của cùng một đồ thị.

::: figure fig:szrl-opening {fig=d7-szrl-opening width=1}
Ma trận kề của một đồ thị có 60 đỉnh và 850 cạnh. (a) Các đỉnh được xếp theo một thứ tự ngẫu nhiên. (b) Cùng đồ thị đó sau khi xếp lại thứ tự các hàng, và xếp các cột theo cùng thứ tự ấy. Lúc này các đỉnh đứng thành ba nhóm, mỗi nhóm 20 đỉnh, và các đường kẻ cho thấy ranh giới giữa các nhóm.
:::

Trong hình thứ nhất ta chỉ thấy nhiễu. Trong hình thứ hai có chín khối, và mỗi khối trông như một màu xám đều. Chỉ có thứ tự của các đỉnh đã thay đổi. Một người đứng xa không nhìn thấy từng ô, nhưng vẫn có thể mô tả bức hình bằng vài con số: ba nhóm, và một độ xám cho mỗi cặp nhóm.

Đồ thị này được tạo ra riêng cho bức hình. Điều đáng ngạc nhiên là định lý của chương này. Với mọi đồ thị, ta có thể chia các đỉnh thành một số nhóm sao cho hầu hết các cặp nhóm trông như một màu xám đều, và số nhóm không vượt quá một cận cho trước. Cận này chỉ phụ thuộc vào độ chính xác mà ta muốn, không phụ thuộc vào đồ thị hay số đỉnh của nó. Đó là bổ đề chính quy Szemerédi. Nó biến các câu hỏi về đồ thị lớn thành các câu hỏi về đồ thị nhỏ có trọng số, và Chương 5 dùng nó nhiều lần.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định trong các trường hợp nhỏ xem một cặp tập đỉnh có $\varepsilon$-chính quy hay không, và chuyển từ một cặp chính quy sang các phần lớn của nó;
- tính năng lượng của một phân hoạch, và chỉ ra rằng ta có thể làm nó tăng khi phân hoạch không chính quy;
- chứng minh bổ đề chính quy Szemerédi, kể cả dạng làm mịn một phân hoạch cho trước và dạng với các phần bằng nhau;
- dựng đồ thị rút gọn và đếm các cạnh mà nó bỏ qua;
- giải thích vì sao số phần là một tháp các số 2, và vì sao không thể tránh được các cặp không chính quy;
- chứng minh bổ đề chính quy yếu, vốn cần ít phần hơn rất nhiều;
- chứng minh rằng năm tính chất của đồ thị ngẫu nhiên tương đương với nhau, và kiểm tra chúng trên các đồ thị Paley;
- chạy một phép kiểm tra cho một cặp, tìm ra một nhân chứng khi cặp đó không chính quy.

## Kiến thức cần có

Từ D1, bạn cần [[bipartite-graph|đồ thị hai phía]] và bổ đề bắt tay (@thm:handshake). Bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz) được dùng thường xuyên. @sec:szrl-quasirandom dùng các [[graph-spectrum|trị riêng của một đồ thị]] (@def:gmx-spectrum, @thm:gmx-degree-bounds) và các [[paley-graph|đồ thị Paley]] (@def:srg-paley-graph) từ D3. Từ P1, ta dùng bất đẳng thức Hoeffding (@thm:hoeffding). Chương này không cần các Chương 1 đến 3 của cuốn sách này.

Mọi đồ thị đều hữu hạn, không có khuyên và không có cạnh bội. Nếu không nói gì khác, $G$ là một đồ thị có tập đỉnh $V$, và $n = \lvert V \rvert \ge 1$ là số đỉnh của nó. Một phân hoạch của $V$ chỉ có các phần khác rỗng. Số $\varepsilon > 0$ cho biết một mô tả chính xác đến mức nào. Các định lý về phân hoạch có $0 < \varepsilon \le 1$.

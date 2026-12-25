---
title: "Đại số cờ"
source: content/D7-extremal-combinatorics/10-flag-algebras/index.md
source_hash: "e35b19a9"
translator: agent
reviewed_by: ""
---

Một đồ thị có một triệu đỉnh và không chứa tam giác. Đồ thị đó có thể có bao nhiêu cạnh? Bạn không thể nhìn toàn bộ đồ thị, nên bạn lấy một mẫu. Bạn chọn ngẫu nhiên ba đỉnh và ghi lại số cạnh mà bạn thấy. Sau nhiều lần lấy mẫu, bạn biết mình thấy 0, 1 hoặc 2 cạnh thường xuyên đến mức nào, và bạn không bao giờ thấy 3 cạnh. @fig:flga-opening cho thấy bốn trường hợp.

::: figure fig:flga-opening {fig=d7-flga-opening width=1}
Bốn đồ thị trên ba đỉnh. Dưới mỗi đồ thị là tỉ lệ các cặp là cạnh trong ba cặp đỉnh: $0$, $\frac13$, $\frac23$ và $1$. Nếu $d_0, d_1, d_2, d_3$ là xác suất để thấy các đồ thị này trong một mẫu ngẫu nhiên, thì mật độ cạnh của đồ thị lớn là $\frac13 d_1 + \frac23 d_2 + d_3$. Trong một đồ thị không chứa tam giác, ta có $d_3 = 0$.
:::

Các mẫu cho ta mật độ cạnh của cả đồ thị. Các mẫu cũng tuân theo một quy tắc thứ hai, xuất phát từ một bình phương: trung bình của một bình phương không bao giờ âm. Kết hợp lại, hai quy tắc này đã chứng minh được định lý Mantel, rằng không quá một nửa số cặp đỉnh là cạnh, sai khác một sai số tiến tới 0.

Đây là một trường hợp nhỏ của một cỗ máy. Ta xét các mẫu gồm $m$ đỉnh, với $m$ nhỏ cố định, và ta tìm tổ hợp tốt nhất của các quy tắc xuất phát từ bình phương. Năm 2007, A. A. Razborov đã xây dựng đại số cho cỗ máy này [@razborov2007]. Từ đó, máy tính có thể tìm các bình phương, và máy tính đã tìm ra những chứng minh mà chưa ai tìm được bằng tay.

Một trong các chứng minh đó là trọng tâm của chương này. Một đồ thị không chứa tam giác vẫn có thể có nhiều chu trình độ dài năm. Năm 1984, Erdős hỏi số lớn nhất các chu trình như vậy là bao nhiêu, và ông dự đoán con số đó là $(n/5)^5$ với $n$ đỉnh. Câu trả lời đến sau 28 năm, và nó đến từ cỗ máy này. Bạn sẽ thấy một chứng minh đầy đủ với bảy bình phương, và bạn có thể kiểm tra chứng minh đó bằng bút chì hoặc bằng một chương trình ngắn.

## Mục tiêu

Học xong chương này, bạn có thể:

- liệt kê các cờ của một kiểu, tính mật độ của chúng, và dùng quy tắc dây chuyền;
- nhân các cờ, và nói sai số là bao nhiêu khi nhân các mật độ trong một đồ thị hữu hạn;
- chuyển từ một dãy đồ thị sang một giới hạn, và tính toán với giới hạn đó như với các số;
- lấy trung bình một bình phương theo các đỉnh được đánh dấu, và nhận được một bất đẳng thức cho các mật độ;
- chứng minh định lý Mantel và định lý Goodman trong vài dòng đại số;
- viết và kiểm tra một chứng chỉ cho một cận trên, với các số hữu tỉ chính xác;
- chứng minh rằng một đồ thị không chứa tam giác có $n$ đỉnh có không quá $(n/5)^5$ ngũ giác;
- nói điều gì đã được chứng minh và điều gì chỉ mới được tính toán về $K_4^{(3)}$.

## Kiến thức cần có

Bạn cần [[induced-subgraph|đồ thị con cảm sinh]], [[graph-isomorphism|phép đẳng cấu đồ thị]] và định lý Mantel (@thm:tur-mantel). Từ A1, bạn cần các ma trận [[positive-semidefinite|nửa xác định dương]]. Từ Chương 2, bạn cần [[hypergraph-turan-density|mật độ Turán]] của một siêu đồ thị và đồ thị thổi phồng (@def:esst-blowup). @sec:flga-triangle-density dùng một bài tập của Chương 6 (@exr:sset-lovasz-steps). Về xác suất, bạn chỉ cần không gian mẫu hữu hạn và giá trị trung bình.

Mọi đồ thị đều hữu hạn, không có khuyên và không có cạnh bội. Ta nói một đồ thị không chứa $H$ nếu đồ thị đó không có đồ thị con nào đẳng cấu với $H$, dù là cảm sinh hay không. Ta viết $G[S]$ cho đồ thị con cảm sinh của $G$ trên một tập đỉnh $S$, viết $\overline{G}$ cho đồ thị bù, và viết $[k] = \{1, \dots, k\}$ với $[0] = \emptyset$. Một *ngũ giác* là một chu trình độ dài năm.

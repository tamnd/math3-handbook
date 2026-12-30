---
title: "Ghi chú"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/notes.md
source_hash: "c13dbeca"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. Young đưa ra các bảng mang tên ông trong bài báo đầu tiên của loạt bài về giải tích thay thế của ông [@young1901]. Ông dùng chúng để dựng các phần tử của đại số nhóm của $S_n$, như A8 làm trong chương về bảng Young. Các độ dài móc và tích của chúng xuất hiện nửa thế kỷ sau, trong một bài báo năm 1954 của J. S. Frame, G. de B. Robinson và R. M. Thrall [@frame1954]. Các tác giả phát biểu công thức cho bậc của một biểu diễn bất khả quy của $S_n$. Chứng minh trong A8 là một chứng minh xác suất. Chứng minh của chương này đi qua các phân hoạch phẳng ngược và song ánh năm 1976 của A. P. Hillman và R. M. Grassl [@hillmangrassl1976].

Phép đối hợp của @sec:ptab-skew bắt nguồn từ một bài báo của E. A. Bender và D. E. Knuth về phân hoạch phẳng [@benderknuth1972]. Các toán tử $U$ và $D$ là chủ đề của bài báo năm 1988 của R. P. Stanley về các tập sắp thứ tự vi phân [@stanley1988]. Đó là các tập sắp thứ tự trong đó có một hệ thức $DU - UD = r$ với một số nguyên dương $r$, dưới một số điều kiện hữu hạn. Dàn Young là ví dụ đầu tiên của ông, với $r = 1$. Ông ghi nhận rằng G. Kreweras là người đầu tiên nghiên cứu dàn này vì chính nó.

H. Naruse công bố công thức của ông năm 2014. A. H. Morales, I. Pak và G. Panova đưa ra hai chứng minh, một chứng minh dùng các hàm Schur giai thừa và một chứng minh dùng tương ứng Hillman-Grassl [@moralespakpanova2018]. Theo các tác giả này, các biểu đồ kích thích là của T. Ikeda và Naruse. V. Kreiman, và A. Knutson, E. Miller và A. Yong, đã tìm ra chúng một cách độc lập dưới một dạng hơi khác.

## Đi tiếp từ đây

Chương 4 định nghĩa các hàm Schur bằng các bảng Young lệch và dùng phép đối hợp để chứng minh rằng chúng đối xứng. Chương 6 thay phép đếm của @cor:ptab-sum-squares bằng một song ánh, và Chương 12 đếm các bảng Young lệch mà các số của chúng lập thành một dãy lá phiếu. Hệ thức $DU - UD = 1$ là hệ thức xác định của [[weyl-algebra|đại số Weyl]], nên các tổng hữu hạn các phân hoạch với hệ số trong một trường là một môđun trên vành đó.

## Sách khác

[@stanley1999, Chapter 7] là tài liệu chuẩn về hàm đối xứng và bảng Young. Sách có một tập lớn bài tập kèm tài liệu tham khảo. [@sagan2001, Chapter 3] chứng minh công thức độ dài móc và tương ứng của Chương 6 với ít kiến thức cần có. [@pak2006] khảo sát các chứng minh song ánh cho phân hoạch, loại chứng minh mà @sec:ptab-hillman-grassl đưa ra cho các cách điền. Mathlib có các biểu đồ Young dưới tên `YoungDiagram`, với phân hoạch liên hợp là `YoungDiagram.transpose`, và các bảng Young nửa chuẩn dưới tên `SemistandardYoungTableau` [@mathlib2026]. Mathlib không có công thức độ dài móc.

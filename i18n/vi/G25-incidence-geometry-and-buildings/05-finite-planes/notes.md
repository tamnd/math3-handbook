---
title: "Ghi chú"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/notes.md
source_hash: "125cec0b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cấp $6$ là cấp đầu tiên không phải là một lũy thừa của số nguyên tố. Năm 1900, Tarry chứng minh rằng không có cặp hình vuông Latinh trực giao nào cấp $6$. Theo một kết quả của Bose năm 1938, từ đó suy ra rằng không có mặt phẳng nào cấp $6$. Lam, Thiel và Swiercz kể điều này trong đoạn đầu tiên của bài báo của họ [@lam1989]. Bruck và Ryser nêu cùng kết quả đó của Tarry ở đầu bài báo năm 1949 của hai ông [@bruck1949].

Định lý 1 của Bruck và Ryser có điều kiện dưới một dạng khác [@bruck1949]. Định lý đó đòi hỏi $n \equiv 1$ hoặc $2 \pmod 4$, và phần không có ước chính phương của $n$ có một ước nguyên tố dạng $4k + 3$. Theo @lem:fnpl-two-squares, hai dạng này tương đương. Chứng minh trong bài báo của hai ông dùng lý thuyết của Minkowski và Hasse về tương đương hữu tỉ của các dạng toàn phương. Hai ông cũng ghi nhận rằng với cùng các cấp đó, không có hệ đầy đủ các hình vuông Latinh trực giao. Moorhouse viết rằng với các cấp $14, 21, 22, 30, 33$, kết quả này là mới vào năm 1949 [@moorhouse2007].

Segre viết trong bài báo năm 1955 của ông rằng Järnefelt và Kustaanheimo đã đoán định lý về oval, và rằng một bài điểm báo đã gọi dự đoán của họ là "khó tin" [@segre1955]. Ông cũng viết rằng định lý này lấp một chỗ hổng trong hệ tiên đề về tương đẳng trong một mặt phẳng hữu hạn mà Kustaanheimo đã lập ra. Ta không mở các bài báo của Järnefelt và Kustaanheimo.

Singer dựng các phép cộng tuyến cyclic của $\mathbf{P}^2(\mathbb{F}_q)$, và Hall chứng minh định lý về số nhân. Moorhouse đưa ra hai kết quả này dưới dạng Định lý 15.5 và Định lý 15.7 trong các bài giảng của ông [@moorhouse2007]. Ta không mở các bài báo của Singer và của Hall. Alexeev và Mixon kể một câu chuyện về bài báo năm 1947 của Hall [@alexeevmixon2025]. Một tập Sidon là một tập các số nguyên trong đó các hiệu của hai phần tử khác nhau đều đôi một khác nhau. Erdős đã nhiều lần hỏi liệu mỗi tập Sidon hữu hạn có phải là một phần của một tập hiệu phẳng hữu hạn không. Hall đã đưa ra một tập không như vậy, ba thập kỷ trước khi Erdős hỏi. Alexeev và Mixon chỉ tìm ra điều này một cách tình cờ, và họ đã kiểm tra cả tập của Hall lẫn tập của chính họ trong Lean.

Công việc về mã của một mặt phẳng cấp $10$ bắt đầu năm 1970, và cuộc tìm kiếm kết thúc năm 1989 [@lam1989]. @sec:fnpl-ten trình bày các bước của công việc đó cùng với các nguồn, và @fig:fnpl-timeline đặt các bước đó trên một trục thời gian. Các trường hợp khó năm 1989 chạy trên một siêu máy tính CRAY-1A [@lam1989]. Các chứng chỉ năm 2020 và 2021 cho phép một chương trình khác kiểm tra lại mỗi trường hợp [@bright2020; @bright2020b; @bright2020c; @bright2021].

## Đi tiếp từ đây

Chương 6 dựng các mặt phẳng cấp $9$ không phải là Desargues, từ các tựa thể và các khung trải. Ở đó cấp là một lũy thừa của số nguyên tố, nhưng mặt phẳng không phải là $\mathbf{P}^2(\mathbb{F}_9)$. Hạng của ma trận liên thuộc trên $\mathbb{F}_3$ là một cách để phân biệt các mặt phẳng như vậy, và Moorhouse dùng cách này cho mặt phẳng Hall cấp $9$ [@moorhouse2007]. Chương 8 dựng một tứ giác suy rộng từ một siêu oval của $\mathbf{P}^2(\mathbb{F}_q)$ với $q$ chẵn. Chương 9 đếm bằng các trị riêng của một ma trận, như @prop:fnpl-matrix làm ở đây.

Tập hiệu trong mọi nhóm, thiết kế khối và định lý của Bruck, Ryser và Chowla thuộc về tập D19 đã được lên kế hoạch. Mã nói chung thuộc về tập D5. Chương này chỉ có trường hợp các mặt phẳng.

Mathlib [@mathlib2026] có định lý Lagrange dưới dạng `Nat.sum_four_squares`, và định lý Wilson dưới dạng `ZMod.wilsons_lemma`. Mathlib có định lý rằng một số nguyên tố $p$ với $p \not\equiv 3 \pmod 4$ là tổng hai bình phương dưới dạng `Nat.Prime.sq_add_sq`. Mathlib có cấp của một mặt phẳng dưới dạng `Configuration.ProjectivePlane.order`, và số điểm dưới dạng `Configuration.ProjectivePlane.card_points`. Mathlib không có định lý của Bruck và Ryser, không có oval, không có tập hiệu của các mặt phẳng và không có mã của các mặt phẳng.

## Các sách khác

Các bài giảng của Moorhouse [@moorhouse2007] có thể đọc miễn phí và bao quát phần lớn chương này. Các bài giảng này chứng minh định lý của Bruck và Ryser theo tinh thần của bài báo năm 1949, bằng lý thuyết các dạng toàn phương hữu tỉ, và nói rằng chứng minh này không tự đầy đủ. Các bài giảng này cũng chứng minh định lý Segre, các định lý của Singer và của Hall, và các kết quả về mã. Một bảng trong các bài giảng này liệt kê các mặt phẳng đã biết có cấp nhỏ. Moorhouse ghi nhận rằng không phải mặt phẳng nào cũng có oval: bốn trong hai mươi hai mặt phẳng đã biết cấp $16$ không có siêu oval nào và do đó không có oval nào [@moorhouse2007]. Bài báo của Lam, Thiel và Swiercz [@lam1989] ngắn và dễ đọc, và bài báo đó kể cách một cuộc tìm kiếm lớn có thể được tin cậy. Các bài báo của Bright và các đồng tác giả của ông [@bright2020; @bright2021] cho thấy cùng cuộc tìm kiếm đó được làm ngày nay như thế nào, với các chứng chỉ mà một chương trình khác kiểm tra.

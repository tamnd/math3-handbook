---
title: "Lập luận tô màu và cách lát"
source: content/D11-olympiad-combinatorics/08-colouring-tiling/index.md
source_hash: "87bf189b"
translator: agent
reviewed_by: ""
---

Bỏ hai góc đối diện khỏi một bàn cờ vua, như trong @fig:tile-opening. Liệu 31 quân domino, mỗi quân có kích thước hai ô, có phủ được 62 ô còn lại không? Tìm bằng tay thì không thấy cách phủ nào, nhưng việc tìm kiếm khó chứng minh được rằng không có cách nào. Màu của bàn cờ giải quyết câu hỏi trong hai dòng. Mỗi quân domino phủ một ô tối và một ô sáng, nên 31 quân domino phủ 31 ô mỗi màu. Cả hai góc bị bỏ đều tối, nên bàn cờ có 30 ô tối và 32 ô sáng. Không có cách phủ nào.

::: figure fig:tile-opening {fig=d11-tile-opening}
Bàn cờ vua bị bỏ hai góc đối diện. Cả hai góc đều tối, nên còn lại 30 ô tối và 32 ô sáng. Mỗi quân domino phủ một ô mỗi màu, nên không có tập quân domino nào phủ được bàn cờ này.
:::

Đây là khuôn mẫu của chương. Một cách tô màu gán cho mỗi ô của một bảng một nhãn. Mỗi mảnh lát phủ các nhãn theo một cách cố định, nên các nhãn trên bảng phải thỏa một điều kiện, và một bảng không thỏa điều kiện thì không lát được. Khi điều kiện được thỏa, thường cũng cần một phép xây dựng. Cùng phương pháp đó dùng được cho các quân cờ di chuyển trên bảng, vì một cách tô màu mà mỗi nước đi thay đổi theo một cách đã biết là một bất biến của Chương 2.

Mục 1 chứng minh rằng với bàn cờ vua bớt hai ô, cách tô màu là toàn bộ câu trả lời, bằng đường đi khép kín của Gomory. Mục 2 dùng nhiều màu hơn, cho các thanh độ dài $k$ và cho các viên gạch. Mục 3 lát bằng polyomino: tromino chữ L trên bảng cạnh $2^n$, và tetromino chữ T. Mục 4 thay màu bằng số, trong đó có số phức, và chứng minh rằng một hình chữ nhật được cắt thành các hình chữ nhật có một cạnh nguyên thì có một cạnh nguyên. Mục 5 chuyển sang các quân cờ di chuyển: trò chơi một người của IMO 1993 và quân mã trên bảng bốn hàng. Mục 6 đếm các cách lát bằng domino của các bảng hai hàng và ba hàng, và đưa ra một chương trình cho mọi bảng.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh một bảng không lát được bằng cách so sánh các màu mà bảng có với các màu mà mỗi mảnh lát phủ;
- chọn một cách tô màu cho một mảnh lát cho trước, với hai màu, với $k$ màu dọc theo các đường chéo, hoặc với các số có tổng bằng 0 trên mỗi mảnh lát;
- lát một bảng bằng một phép xây dựng khi cách tô màu cho phép, như đường đi của Gomory làm với domino và phép quy nạp theo các phần tư làm với tromino chữ L;
- dùng một cách tô màu làm bất biến của một trò chơi, như trong trò chơi một người của IMO 1993, Bài 3, và các hành trình của quân mã trên bảng bốn hàng;
- đếm các cách lát bằng domino của các bảng hai hàng và ba hàng bằng hệ thức truy hồi, và của mọi bảng bằng một chương trình làm việc theo từng cột.

## Kiến thức cần có

Bạn cần các [[process-invariant|bất biến]] của Chương 2 và các [[proof-by-induction|chứng minh bằng quy nạp]] của F1. Mục 1 đọc một cách lát bằng domino như một [[perfect-matching|cặp ghép hoàn hảo]] của một [[bipartite-graph|đồ thị hai phía]] và dùng một [[hamiltonian-cycle|chu trình Hamilton]], từ D1 Chương 10 và 12. Mục 2 và 5 dùng các [[congruence|đồng dư]] từ F1 Chương 9. Mục 4 dùng các căn của đơn vị của đại số phổ thông, và Mục 6 dùng các [[linear-recurrence|hệ thức truy hồi tuyến tính]] và các [[fibonacci-number|số Fibonacci]] của D1 Chương 6.

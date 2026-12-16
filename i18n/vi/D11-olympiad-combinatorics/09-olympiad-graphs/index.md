---
title: "Đồ thị trong các bài toán Olympic"
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/index.md
source_hash: "bba40808"
translator: agent
reviewed_by: ""
---

Sáu người chơi gặp nhau trong một giải đấu, và mỗi cặp chơi một ván không có hòa. @fig:ogr-opening vẽ mỗi ván thành một mũi tên từ người thắng đến người thua. Có luôn liệt kê được mọi người chơi sao cho mỗi người đã thắng người kế tiếp trong danh sách không? Trong hình, danh sách 4, 0, 1, 2, 3, 5 thỏa mãn. Rédei chứng minh năm 1934 rằng một danh sách như vậy tồn tại với mọi giải đấu, và chứng minh là một phép quy nạp ngắn mà một chương trình có thể chạy.

::: figure fig:ogr-opening {fig=d11-ogr-opening}
Một giải đấu với sáu người chơi. Giữa hai người chơi bất kỳ có một mũi tên, từ người thắng đến người thua. Các mũi tên tô màu tạo thành một đường đi qua cả sáu người chơi, $4 \to 0 \to 1 \to 2 \to 3 \to 5$, trong đó mỗi người đã thắng người kế tiếp.
:::

Phần lớn các bài toán trong chương này không nhắc đến đồ thị. Chúng nói về những người quen nhau, những người chơi gặp nhau, những lá thư về các chủ đề và những lá bài trên tay. Bước đầu tiên là chọn các đỉnh và các cạnh, và sau bước đó các công cụ của D1 áp dụng được: bổ đề bắt tay, định lý Euler, định lý Hall và định lý Ramsey. Bước thứ hai là dùng chúng theo cách các bài toán Olympic cần, với một ý tưởng đếm, một phép quy nạp hoặc một lựa chọn cực hạn từ các chương trước.

Mục 1 biến các bài toán có lời văn thành đồ thị. Mục 2 nghiên cứu giải đấu: mọi giải đấu có một đường đi qua mọi người chơi, và một người chơi có nhiều trận thắng nhất tới được mọi người chơi khác trong nhiều nhất hai bước. Mục 3 cho thấy nhiều cạnh buộc phải có tam giác, và đếm số tam giác mà chúng buộc phải có. Mục 4 dùng tính chẵn lẻ: cách gán nhãn của IMO 1991 và cách chia của Gallai, chia mọi đồ thị thành hai phần có bậc chẵn bên trong. Mục 5 áp dụng định lý Hall cho một trò ảo thuật với lá bài và cho thời khóa biểu. Mục 6 giải bài toán mười bảy người viết thư của IMO 1964 và chín điểm của IMO 1992.

## Mục tiêu

Học xong chương này, bạn có thể:

- biến một bài toán về người, trận đấu hoặc đồ vật thành một đồ thị, và chọn những gì là đỉnh và những gì là cạnh;
- tìm một đường đi qua mọi người chơi của một giải đấu bằng phép chèn, và chứng minh rằng một người chơi có nhiều trận thắng nhất là một vua;
- chứng minh rằng nhiều hơn $n^2/4$ cạnh buộc phải có một tam giác, và đưa ra một chặn dưới cho số tam giác;
- dùng tính chẵn lẻ của bậc và các hành trình dọc theo các cạnh chưa dùng, và chia các đỉnh của một đồ thị bất kỳ thành hai phần có bậc chẵn bên trong;
- áp dụng định lý Hall thông qua bậc, như trong trò ảo thuật với lá bài của Fitch Cheney và trong thời khóa biểu;
- giải các bài toán kiểu Ramsey bằng cách chia tại một đỉnh và bằng cách đếm các tam giác đơn sắc.

## Kiến thức cần có

Bạn cần các đồ thị của D1 Chương 9 đến 14: [[vertex-degree|bậc]] và bổ đề bắt tay (@thm:handshake), [[connected-graph|đồ thị liên thông]] và [[eulerian-circuit|chu trình Euler]], [[matching|cặp ghép]] và định lý Hall, và các [[ramsey-number|số Ramsey]] của bài toán bữa tiệc. Từ tập này, bạn cần [[proof-by-induction|quy nạp]] theo kiểu của Chương 1, [[pigeonhole-principle|nguyên lý chuồng bồ câu]] của Chương 5 và các phép đếm của Chương 6.

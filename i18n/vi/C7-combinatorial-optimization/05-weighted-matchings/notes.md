---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/05-weighted-matchings/notes.md
source_hash: "95941aaf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp Hungary có tên từ hai bài báo năm 1931. Kőnig chứng minh rằng một cặp ghép lớn nhất của một đồ thị hai phía có cùng cỡ với một phủ đỉnh nhỏ nhất [@konig1931], và Egerváry mở rộng điều này cho các trọng số [@egervary1931]. Năm 1955, Kuhn làm ra một thuật toán từ các ý tưởng của họ và đặt tên cho nó để ghi công họ [@kuhn1955]. Munkres đưa ra các phương pháp cho bài toán phân công và bài toán vận tải năm 1957 [@munkres1957]. Mãi về sau, người ta mới nhận ra rằng Jacobi đã giải cùng bài toán ấy từ thế kỷ mười chín, cho một câu hỏi về phương trình vi phân. Bài báo của ông ra mắt năm 1865, sau khi ông mất [@jacobi1865]. Ollivier giải thích phương pháp của ông và so sánh nó với phương pháp Hungary [@ollivier2022].

Edmonds công bố thuật toán bông hoa năm 1965 [@edmonds1965]. Cùng năm ấy, ông thêm các trọng số và mô tả mọi cặp ghép bằng các bất đẳng thức tuyến tính [@edmonds1965a]. Với người đưa thư, Kwan đặt ra câu hỏi và cho một phép thử: một tập các cạnh được nhân đôi là tốt nhất nếu trên mỗi chu trình, nó chiếm nhiều nhất một nửa độ dài [@kwan1962]. Đó là phép thử của @exr:wmat-negative-join. Edmonds và Johnson giải bài toán bằng các cặp ghép trong một bài báo năm 1973 [@edmondsjohnson1973]. Hadlock dùng các cặp ghép cho các lát cắt của đồ thị phẳng năm 1975 [@hadlock1975]. Jünger và Pulleyblank mô tả các nghiệm đối ngẫu hình học cho cặp ghép, cây và lộ trình năm 1993 [@jungerpulleyblank1993].

Việc tìm các thuật toán nhanh hơn vẫn tiếp tục. Các cận trong @sec:wmat-computing lấy từ các bài báo đã qua bình duyệt. Một báo cáo của công ty OpenAI vào tháng 9 năm 2026 tuyên bố có một thuật toán ngẫu nhiên hóa tìm được một cặp ghép lớn nhất của một đồ thị đơn trong $(n + m)^{1 + o(1)}$ bước, với xác suất ít nhất là $\frac23$ [@openai2026matchtime]. Tính đến ngày 27 tháng 12 năm 2026, chúng tôi không tìm thấy bản nào đã qua bình duyệt, và không có gì trong cuốn sách này dùng đến nó.

## Đi tiếp từ đây

Chương 6 đi theo chiều ngược lại: từ @thm:wmat-edmonds-weighted, ta suy ra đa diện lồi của các cặp ghép hoàn hảo, và ta tìm được một kết quả cùng loại cho các $T$-nối. Trong Chương 10, các hình tròn và các hào lớn lên để giải những bài toán chưa biết thuật toán nào vừa chính xác vừa nhanh, và nghiệm đối ngẫu cho biết câu trả lời cách câu trả lời tốt nhất bao xa. Trong Chương 12, một cặp ghép hoàn hảo rẻ nhất trên các đỉnh bậc lẻ của một cây giúp tìm một lộ trình ngắn qua mọi thành phố.

## Sách khác

[@schrijver2003, Chapter 17] trình bày bài toán phân công, Chương 26 của sách đó trình bày thuật toán Edmonds có trọng số, còn Chương 29 trình bày các $T$-nối và người đưa thư. [@kortevygen2018, Chapter 11] có một phiên bản của thuật toán có trọng số với $O(n^3)$ bước, và [@kortevygen2018, Chapter 12] có các $T$-nối. [@cookcunningham1998, Chapter 5] cũng viết về cặp ghép.

Mathlib có cặp ghép hoàn hảo dưới tên `SimpleGraph.Subgraph.IsPerfectMatching`, và định lý Tutte dưới tên `SimpleGraph.tutte` [@mathlib2026]. Chúng tôi không tìm thấy ở đó các cặp ghép có chi phí.

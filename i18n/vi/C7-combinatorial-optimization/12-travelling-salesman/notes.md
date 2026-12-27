---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/12-travelling-salesman/notes.md
source_hash: "fca3ff48"
translator: agent
reviewed_by: ""
---

## Lịch sử

Khoảng năm 1930 ở Viên, Karl Menger nói về bài toán của một người đưa tin phải ghé các điểm cho trước, và Merrill Flood làm cho bài toán được biết đến ở Hoa Kỳ vào những năm 1940 [@schrijver2005]. Năm 1954, Dantzig, Fulkerson và Johnson giải nó cho 49 thành phố bằng một bài toán quy hoạch tuyến tính, và họ chỉ thêm những bất đẳng thức mà họ cần [@dantzigfulkersonjohnson1954]. Bài báo này là khởi đầu của phương pháp mặt phẳng cắt. Cận với các 1-cây là của Held và Karp [@heldkarp1970; @heldkarp1971], và Held, Wolfe và Crowder thử nghiệm các quy tắc cho độ dài bước [@heldwolfecrowder1974].

Christofides viết báo cáo của ông năm 1976. Báo cáo được in lại trong một tạp chí năm 2022 [@christofides1976]. Van Bevern và Slugina đã xem xét lịch sử này: Christofides trình bày thuật toán năm 1976, và Serdyukov công bố nó một cách độc lập ở Liên Xô năm 1978 [@vanbevernslugina2020; @serdyukov1978]. Vì vậy thuật toán mang cả hai tên. Phân tích các quy tắc đơn giản là của Rosenkrantz, Stearns và Lewis [@rosenkrantzstearnslewis1977].

Năm 1980, Wolsey so sánh thuật toán với bài toán nới lỏng theo lộ trình con [@wolsey1980]. Năm 1990, Shmoys và Williamson đưa ra một chứng minh khác bằng cận của Held và Karp [@shmoyswilliamson1990]. Chứng minh trong Mục 12.5 theo dạng thường dùng hiện nay, với hai tập đa diện [@williamsonshmoys2011, Chương 11]. Bước xuống dưới $\frac32$ là của Karlin, Klein và Oveis Gharan [@karlinkleinoveisgharan2021].

## Các ý tưởng đi tới đâu

Tập C33 nghiên cứu quy hoạch nguyên, và nhánh và cắt là một trong những phương pháp chính của tập đó. D14 có lý thuyết về các giới hạn của việc xấp xỉ, và D15 nghiên cứu các thuật toán dùng ngẫu nhiên, như các thuật toán trong Mục 12.9. Câu hỏi về khe nguyên vẫn còn mở. Cook, Hougardy và Petrich tuyên bố các giá trị chính xác của nó cho đến 16 thị trấn trong một bản thảo năm 2026 [@cookhougardypetrich2026]. Chúng tôi đã xem trang của bản thảo này ngày 27 tháng 12 năm 2026. Khi đó nó chưa qua người phản biện nào, và không có gì trong chương này dùng nó.

## Các sách khác

[@traubvygen2024] là cả một cuốn sách về các thuật toán xấp xỉ cho bài toán này và các biến thể của nó. Sách có chứng minh của phần lớn các kết quả mà ta chỉ phát biểu, kể cả của tỉ số không đổi cho chi phí có chiều. [@williamsonshmoys2011] có các thuật toán với các tỉ số 2 và $\frac32$ trong Chương 2 và bài toán nới lỏng trong Chương 11. [@applegate2006] kể cách người ta giải các thể hiện có hàng nghìn thị trấn, với nhiều chi tiết lịch sử. [@schrijver2003] có lý thuyết đa diện của các lộ trình.

Mathlib có lộ trình trong một đồ thị với tên `SimpleGraph.Walk.IsHamiltonianCycle` và đường đi Euler với tên `SimpleGraph.Walk.IsEulerian` [@mathlib2026]. Theo những gì chúng tôi tìm được, nó không có cây khung rẻ nhất hay cặp ghép với chi phí, và không có tỉ số nào của chương này. @exr:trsp-lean-shortcut chứng minh bước dùng các lối tắt.

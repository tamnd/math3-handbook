---
title: "Bài kiểm tra cột mốc"
source: content/D3-graph-theory/99-back/02-d3-milestone-check.md
source_hash: "d28af3ce"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra cột mốc của cuốn sách: bạn có thể chứng minh định lý Kuratowski, và bạn có thể dùng các công cụ dẫn tới định lý đó. Bài có 15 câu hỏi, một hoặc hai câu cho mỗi chương, trong năm phần của cuốn sách. Hãy làm bằng bút chì, và chỉ dùng các chương trình của sách để kiểm tra đáp án. Hầu hết mọi người cần khoảng 90 phút. Đáp án nằm trong @sec:d3-milestone-answers, và mỗi đáp án nêu tên các mục cần đọc lại.

## Tính liên thông và cặp ghép

1. Trong khối lập phương $Q_3$, tìm ba đường đi từ $000$ tới $111$ không có đỉnh trong chung nào. Vì sao không có bốn đường đi như vậy? Cho một tập đỉnh nhỏ nhất tách $000$ khỏi $111$, và cho biết định lý nào làm cho cỡ của nó bằng số đường đi.
2. Đồ thị $G$ có các tam giác $abv$ và $cdv$, có chung đỉnh $v$, và thêm một cạnh $ce$. Tìm các khối và các đỉnh cắt của $G$, và vẽ cây khối của nó.
3. Đồ thị $G$ có một đỉnh $z$ nối với một đỉnh của mỗi tam giác trong ba tam giác rời nhau, nên nó có 10 đỉnh. Dùng công thức Tutte-Berge để tìm cỡ lớn nhất của một cặp ghép của $G$, và cho một cặp ghép có cỡ đó.
4. Dựng một đồ thị bậc ba không có cặp ghép hoàn hảo. Nó không thỏa mãn giả thiết nào của định lý Petersen?

## Chu trình và tô màu

5. Cho $m < n$. Chứng minh rằng $K_{m,n}$ không có chu trình Hamilton. Sau đó tính bao đóng của $K_{3,3}$, và cho biết định lý Bondy và Chvátal nói gì về $K_{3,3}$.
6. Đồ thị Mycielski $M(C_5)$ có bao nhiêu đỉnh và bao nhiêu cạnh? Sắc số của nó và độ dài chu trình ngắn nhất của nó là bao nhiêu?
7. Tìm chỉ số sắc của $K_5$ và của $K_{3,4}$, và nêu tên định lý đứng sau mỗi đáp án.
8. Cho các danh sách cỡ 2 trên các đỉnh của $K_{2,4}$ mà từ đó không chọn được cách tô màu đúng nào. Mọi đồ thị phẳng có 4-chọn được không? Cho biết sách chứng minh gì về đồ thị phẳng và danh sách.

## Cực trị và có hướng

9. Tìm số cạnh lớn nhất của một đồ thị có 10 đỉnh và không có $K_4$, và đồ thị đạt được số đó. Sau đó làm tương tự với 7 đỉnh và không có tam giác.
10. $(0, 1, 3, 3, 3)$ có phải là dãy điểm của một giải đấu không? Dùng định lý Landau, và dựng giải đấu đó nếu nó tồn tại.

## Đại số tuyến tính

11. Đếm số cây khung của $K_4$ theo hai cách: bằng một định thức con của ma trận Laplace, và bằng các trị riêng của ma trận Laplace.
12. Đồ thị Petersen là chính quy mạnh với các tham số $(10, 3, 0, 1)$. Tìm các trị riêng của nó và các bội của chúng từ bốn tham số này, không dùng hình vẽ.

## Tính phẳng

13. Dùng công thức Euler để chứng minh rằng $K_{3,3}$ không phẳng. Sau đó dùng công thức đó cùng chu vi vòng 5 của đồ thị Petersen để chứng minh rằng đồ thị Petersen không phẳng. Không dùng định lý Kuratowski.
14. Đồ thị Wagner $V_8$ có các đỉnh $0, \dots, 7$, các cạnh $\{i, i + 1\}$ của một chu trình độ dài 8 (modulo 8), và bốn đường chéo dài $\{i, i + 4\}$. Tìm một phép chia nhỏ của $K_{3,3}$ trong $V_8$. Vì sao $V_8$ không thể chứa phép chia nhỏ nào của $K_5$?
15. Vẽ $K_4$ bằng phương pháp của Tutte, với tam giác ngoài tại $(0, 0)$, $(3, 0)$ và $(0, 3)$. Đỉnh thứ tư đi tới đâu? Sau đó tính số Heawood $H(2)$, và cho biết đồ thị nào chỉ ra rằng có thể cần $H(2)$ màu trên mặt có giống 2.

## Bắt đầu từ đâu

Nếu bạn làm đúng từ 12 câu trở lên, bạn đã đạt cột mốc. Khi đó hãy đi tiếp tới các cuốn sách trong @sec:d3-where-next. Nếu bạn làm sai các câu trong một phần, hãy đọc lại các mục mà đáp án của chúng nêu tên, và làm lại các câu hỏi của phần đó sau một tuần.

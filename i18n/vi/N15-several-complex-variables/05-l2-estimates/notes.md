---
title: "Ghi chú"
source: content/N15-several-complex-variables/05-l2-estimates/notes.md
source_hash: "dbef60ea"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ta theo phần mở đầu của McNeal và Varolin [@mcnealvarolin2015]. Trong những năm 1940, Bochner tìm ra một kỹ thuật rút ra các kết quả từ số hạng độ cong trong một phép tích phân từng phần, và Kodaira phát triển tiếp kỹ thuật này. Khoảng năm 1960, hướng nghiên cứu này và công trình của Oka gặp nhau, trong một phương pháp của lý thuyết phương trình đạo hàm riêng.

Trước đó Spencer đã định nghĩa bài toán $\bar\partial$-Neumann. Bài toán này hỏi về nghiệm có chuẩn nhỏ nhất và về các đạo hàm của nghiệm đó cho đến tận biên. Kohn giải bài toán trên các miền giả lồi mạnh, sau công trình của Morrey [@kohn1963; @kohn1964]. Ngay sau đó, Hörmander [@hormander1965] và, một cách độc lập, Andreotti và Vesentini tìm ra các đánh giá với trọng. Các trọng làm cho phương pháp áp dụng được trên mọi miền giả lồi.

Bổ đề của Mục 5.5 bắt nguồn từ một bài báo của Friedrichs về các mở rộng yếu và mở rộng mạnh của toán tử vi phân [@friedrichs1944]. Định lý của @exr:dbar-donnelly-fefferman ra đời trong những năm 1980 [@donnellyfefferman1983]. Ohsawa và Takegoshi điều chỉnh kỹ thuật của định lý này để có một định lý thác triển [@mcnealvarolin2015], là chủ đề của Chương 12.

## Đi tiếp từ đây

Chương 6 giải bài toán Levi bằng @thm:dbar-smooth và @lem:dbar-vanish. Chương 10 dùng @cor:dbar-local cho các bó trên đa tạp Stein. Trong Chương 11, nghiệm có chuẩn nhỏ nhất cho ta các đánh giá đối với nhân Bergman. Chương 12 đưa thêm một hàm nữa vào đồng nhất thức cơ bản, và khi đó các hàm chỉnh hình thác triển được từ một siêu phẳng với một cận.

## Liên hệ: toán tử không bị chặn

Theo ngôn ngữ của N12, $T T^* + S^* S$ là một toán tử tự liên hợp trên không gian các dạng kiểu $(0, 1)$, một toán tử Laplace với một điều kiện biên. Một đánh giá $c \lVert f \rVert^2 \le \lVert T^* f \rVert^2 + \lVert S f \rVert^2$ nói rằng phổ của toán tử này là tập con của $[c, \infty)$. Vậy toán tử này có một nghịch đảo bị chặn $N$, và $u = T^* N f$ là nghiệm có chuẩn nhỏ nhất ứng với một dạng đóng $f$.

## Liên hệ: phương pháp năng lượng

Trong N9, một nghiệm của $- \Delta u = f$ có được từ đồng nhất thức $\int \lvert \nabla u \rvert^2 = \int f u$ và một bất đẳng thức Poincaré. Ở đây số hạng dương là dạng Levi của một trọng do ta chọn.

## Sách khác

Cuốn sách của Hörmander [@hormander1990] có chứng minh với ba trọng trong Chương IV, và chứng minh của ta gần với chứng minh đó. Demailly [@demailly2012] chứng minh định lý trên các đa tạp phức, dùng các mêtric đầy đủ thay cho ba trọng. Một chứng minh khác trong sách giáo khoa có ở Krantz [@krantz2001], Chương 4.

## Lean

Mathlib có các toán tử đóng và toán tử liên hợp cho các toán tử có miền xác định, là `LinearPMap.IsClosed` và `LinearPMap.adjoint`, và có định lý `LinearPMap.adjoint_isClosed` [@mathlib2026]. Định lý Riesz là `InnerProductSpace.toDual`. Trong Mathlib ta không tìm thấy toán tử $\bar\partial$ trên các dạng, đồng nhất thức cơ bản hay một đánh giá nào của chương này.

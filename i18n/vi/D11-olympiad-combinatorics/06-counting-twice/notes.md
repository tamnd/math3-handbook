---
title: Ghi chú
source: content/D11-olympiad-combinatorics/06-counting-twice/notes.md
source_hash: "61ed95ec"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ba bài toán Olympic của chương này đến từ ba kỳ Olympic Toán học Quốc tế. Bài 1 của kỳ Olympic thứ 28, tổ chức tại Havana năm 1987, là tổng theo các điểm bất động của @prop:dbc-fixed-points [@imo1987]. Bài 3 của kỳ Olympic thứ 30, tổ chức tại Braunschweig năm 1989, là bài toán các khoảng cách bằng nhau của @exr:dbc-imo1989 [@imo1989]. Bài 2 của kỳ Olympic thứ 39, tổ chức tại Đài Bắc năm 1998, là bài toán các giám khảo [@imo1998]. Cả ba đều có lời giải ngắn bằng phép đếm bằng hai cách, và lời giải dài hơn nếu không dùng nó.

Mặt phẳng Fano mang tên G. Fano, người đã mô tả một hình học với bảy điểm năm 1892. Câu hỏi những hệ tập đều nào tồn tại có từ T. P. Kirkman và J. Steiner trong những năm 1840 và 1850, cho các hệ bộ ba của @exr:dbc-steiner. Kirkman đã chỉ ra rằng các điều kiện của bài tập đó cũng là đủ.

W. Mantel chứng minh năm 1907 rằng một đồ thị không có tam giác có nhiều nhất $n^2/4$ cạnh. P. Turán mở rộng cận này năm 1941 cho các đồ thị không có đồ thị con đầy đủ với kích thước cho trước. Câu hỏi cho chu trình độ dài 4 là bài toán của K. Zarankiewicz: một bảng các số 0 và 1 có thể chứa bao nhiêu số 1 mà không có khối 2 nhân 2 nào toàn số 1? I. Reiman chứng minh cận của @exr:dbc-bipartite-c4 năm 1958, bằng phép đếm của chương này [@reiman1958]. T. Kővári, V. T. Sós và P. Turán đã chặn các bảng không có khối $t$ nhân $t$ nào toàn số 1 từ năm 1954, bằng cách đếm các hình sao gồm $t$ cạnh, phương pháp của @exr:dbc-kst [@kovari1954].

E. Sperner chứng minh cận của ông cho các phản xích năm 1928 [@sperner1928]. Chứng minh bằng xích tối đại là của D. Lubell năm 1966, trong một bài báo dài một trang [@lubell1966]. K. Yamamoto năm 1954 và L. D. Meshalkin năm 1963 tìm ra bất đẳng thức của @thm:dbc-lym một cách độc lập, và tên của nó ghép ba cái tên lại. P. Erdős, Chao Ko và R. Rado chứng minh định lý của họ năm 1938, nhưng đến năm 1961 mới công bố [@ekr1961]. G. O. H. Katona tìm ra chứng minh bằng vòng tròn năm 1972, lại trong hai trang [@katona1972].

## Đi tiếp từ đây

Chương 9 đếm bậc, tam giác và đường đi trong đồ thị, và quay lại cận Mantel và các giải đấu. D3 Chương 8 chứng minh định lý Turán, dạng tổng quát của cận Mantel, và D7 Chương 3 nghiên cứu bài toán Zarankiewicz và cận Kővári, Sós và Turán. Số mũ $2 - 1/t$ của cận đó đã được biết là sắc với $t = 2$ và $t = 3$, còn trường hợp $t = 4$ vẫn mở. D7 Chương 6 xét các phản xích, bất đẳng thức LYM và định lý Erdős-Ko-Rado như một phần của lý thuyết các họ tập.

Việc đọc một phép đếm bằng hai cách như một kỳ vọng là bước đầu tiên của [[probabilistic-method|phương pháp xác suất]] ở D1 Chương 15. Một phép đếm các tập của một họ nằm trên một xích ngẫu nhiên hoặc một vòng tròn ngẫu nhiên là một giá trị trung bình, và một giá trị trung bình cho một tập mà tại đó đại lượng nhiều nhất bằng giá trị trung bình. Các hệ tập đều của Mục 1 là các thiết kế khối. Sự tồn tại của chúng, với mọi $n$ lớn vượt qua các phép thử chia hết, đã được P. Keevash chứng minh năm 2014.

## Sách khác

[@aigner2018] đưa ra chứng minh định lý Sperner bằng xích và định lý Erdős-Ko-Rado bằng vòng tròn Katona, cùng một chương về đếm bằng hai cách với cận cho các đồ thị không có chu trình độ dài 4. [@engel1998] và [@zeitz2017] xem đếm bằng hai cách là một chiến thuật cho các bài toán Olympic, với nhiều bài tập ở trình độ của chương này.

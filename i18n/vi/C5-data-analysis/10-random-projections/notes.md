---
title: "Ghi chú"
source: content/C5-data-analysis/10-random-projections/notes.md
source_hash: "e6113308"
translator: agent
reviewed_by: ""
---

## Lịch sử

W. Johnson và J. Lindenstrauss chứng minh bổ đề này năm 1984 như một bước trong một câu hỏi về việc mở rộng các ánh xạ Lipschitz [@johnson1984]. Ánh xạ của họ là phép chiếu trực giao lên một không gian con ngẫu nhiên, có nhân với một hệ số tỉ lệ, và hằng số của họ không tường minh. P. Frankl và H. Maehara cho một chứng minh ngắn hơn năm 1988, với số hàng tường minh [@frankl1988]. Bất đẳng thức của W. Hoeffding cho các tổng bị chặn có từ năm 1963 [@hoeffding1963].

P. Indyk và R. Motwani dùng các ma trận Gauss năm 1998 và biến bổ đề thành một công cụ cho việc tìm kiếm láng giềng gần nhất xấp xỉ [@indyk1998]. S. Dasgupta và A. Gupta cho một chứng minh sơ cấp cho một không gian con ngẫu nhiên năm 2003, với hằng số của @thm:jll-lemma [@dasgupta2003]. Chứng minh Gauss của chương này cho cùng hằng số đó. Cũng trong năm đó D. Achlioptas chứng minh rằng các dấu và các dấu thưa cũng dùng được [@achlioptas2003], và N. Ailon và B. Chazelle đưa ra phép biến đổi nhanh [@ailon2009].

T. Sarlós áp dụng bổ đề cho toàn bộ các không gian con năm 2006, và ông giải các bài toán bình phương tối thiểu và các bài toán hạng thấp trên các bản phác thảo [@sarlos2006]. K. Larsen và J. Nelson chứng minh năm 2017 rằng số hàng của bổ đề là nhỏ nhất có thể, sai khác một thừa số hằng, với mọi ánh xạ, tuyến tính hay không [@larsen2017].

## Đi tiếp từ đây

Chương về các phương pháp hàm nhân xấp xỉ một hàm nhân bằng các tích trong của các đặc trưng ngẫu nhiên. Tập C26 Đại số tuyến tính số ngẫu nhiên phát triển các bản phác thảo của @sec:jll-sketch: các phép nhúng nhanh và thưa, việc lấy mẫu các hàng, và các bản phác thảo cho xấp xỉ hạng thấp. Tập P3 Lý thuyết xác suất trình bày sự tập trung của độ đo, mà các cận đuôi của chương này là bước khởi đầu.

## Sách khác

R. Vershynin [@vershynin2018] xây dựng lý thuyết về các biến dưới Gauss, lưới và ma trận ngẫu nhiên, với định lý Gordon và nhiều ứng dụng trong khoa học dữ liệu. A. Blum, J. Hopcroft và R. Kannan [@blumhopcroftkannan2020] chứng minh bổ đề và sự tập trung của độ dài một vectơ ngẫu nhiên trong một chương ngắn về số chiều cao. Bài khảo sát của N. Halko, P. Martinsson và J. Tropp [@halko2011] là tài liệu tham khảo chuẩn cho xấp xỉ hạng thấp ngẫu nhiên.

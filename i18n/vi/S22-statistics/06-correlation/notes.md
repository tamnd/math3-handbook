---
title: Ghi chú
source: content/S22-statistics/06-correlation/notes.md
source_hash: "1b266607"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ý tưởng về tương quan nảy sinh từ việc nghiên cứu di truyền. Khoảng năm 1875, Francis Galton trồng đậu thơm từ hạt có bảy cỡ khác nhau. Ông thấy rằng cây con của những hạt lớn thì lớn, nhưng tính trung bình thì kém lớn hơn cây mẹ: cỡ của chúng quay về phía trung bình [@oconnor2003ga]. Sau đó ông vẽ chiều cao của những người con đã trưởng thành theo chiều cao của cha mẹ họ, và thấy cùng một lực kéo về phía trung bình [@galton1886]. Chương 7 trở lại với hiệu ứng này.

Năm 1888, Galton đặt câu hỏi độ dài của hai bộ phận trên cùng một cơ thể liên hệ với nhau như thế nào, chẳng hạn cẳng tay và chiều cao [@galton1888]. Ông đo mỗi độ dài tính từ trung vị của nó, theo đơn vị là độ phân tán của chính nó, gần giống cách các điểm z của ta làm. Sau đó ông tìm hệ số góc của đường xu hướng theo các đơn vị này và gọi nó là chỉ số đồng liên hệ (index of co-relation). Đây là thước đo đầu tiên cho độ mạnh của mối liên hệ giữa hai phép đo [@stigler1986; @oconnor2003ga].

Karl Pearson đọc cuốn sách Natural Inheritance năm 1889 của Galton và phát triển công trình đó xa hơn [@oconnor2003pe]. Trong một bài báo năm 1896, ông tìm ra giá trị tốt nhất của tương quan cho hai phép đo tuân theo luật chuẩn [@pearson1896; @stigler1986]. Đó là trung bình của các tích độ lệch, chia cho tích của các độ lệch chuẩn. Đây là công thức của @prop:crr-formula, và $r$ đến nay vẫn thường được gọi là hệ số tương quan Pearson. Năm 1901, Pearson, Galton và nhà động vật học Walter Weldon sáng lập tạp chí Biometrika về thống kê của các sinh vật sống [@oconnor2003pe].

Những lời cảnh báo của chương này ra đời muộn hơn. Năm 1950, William Robinson dùng số liệu điều tra dân số để chỉ ra rằng tương quan của các nhóm có thể gây hiểu lầm về từng người [@robinson1950]. Năm 1973, Frank Anscombe công bố bốn bộ số liệu của mình để cho thấy một phép tính cần có một biểu đồ đi kèm [@anscombe1973].

## Đi tiếp đến đâu

Chương 7 tìm đường thẳng tốt nhất đi qua một biểu đồ phân tán. Hệ số góc của nó là $r \frac{\sigma_y}{\sigma_x}$, và $r^2$ đo phần độ phân tán của $y$ mà đường thẳng giải thích được. Trong P1, tương quan của hai biến ngẫu nhiên được định nghĩa theo cùng cách, với giá trị kỳ vọng thay cho trung bình, và chứng minh của @thm:crr-range trở thành bất đẳng thức Cauchy và Schwarz. Trong đại số tuyến tính, $r$ là côsin của góc giữa hai dãy độ lệch, xem như hai vectơ.

## Các sách khác

Freedman, Pisani và Purves [@freedman2007] dành hai chương cho tương quan, với nhiều biểu đồ phân tán của số liệu thật, chẳng hạn chiều cao của các ông bố và con trai, và một phần bàn kỹ về tương quan sinh thái. Diez, Çetinkaya-Rundel và Barr [@diez2019] trình bày tương quan trong Chương 8 của họ, với số liệu thật và các bài tập dùng phần mềm. Stigler [@stigler1986] kể chi tiết câu chuyện của Galton và Pearson.

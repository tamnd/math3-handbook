---
title: Ghi chú
source: content/S22-statistics/10-significance-tests/notes.md
source_hash: "caf2ff78"
translator: agent
reviewed_by: ""
---

## Lịch sử

John Arbuthnot (1667 đến 1735) là một thầy thuốc và một nhà văn ở London. Năm 1710, ông gửi cho Hội Hoàng gia một bài viết về các ca sinh bé trai và bé gái ở London từ 1629 đến 1710 [@arbuthnot1710]. Trong mỗi năm của 82 năm đó, số bé trai sinh ra đều nhiều hơn số bé gái, và ông lập luận rằng ngẫu nhiên không thể giải thích điều này. Kho lưu trữ MacTutor gọi đây có lẽ là phép kiểm định ý nghĩa chính thức đầu tiên [@oconnor2005ar]. Arbuthnot rút ra một kết luận tôn giáo: chính “Nghệ thuật, chứ không phải Ngẫu nhiên, cai quản”. Phần tính toán của @ex:tst-arbuthnot là lập luận của ông dưới dạng hiện đại.

Ronald Fisher (1890 đến 1962) làm việc tại trạm nghiên cứu nông nghiệp Rothamsted từ năm 1919 [@oconnor2003fi]. Cuốn sách Statistical Methods for Research Workers năm 1925 của ông đã biến các phép kiểm định ý nghĩa thành một công cụ cho các nhà khoa học [@fisher1925]. Về đường cong chuẩn, ông viết: “Giá trị mà tại đó P = .05, hay 1 trên 20, là 1.96 hay gần bằng 2”. Ông viết tiếp: “thật tiện lợi khi lấy điểm này làm ngưỡng để phán xét một độ lệch có được coi là có ý nghĩa hay không”. Mức 0.05 của chương này đến từ câu đó. Trong cuốn The Design of Experiments năm 1935, Fisher mở đầu chương thứ hai bằng phép thử trà. Chương ấy bắt đầu: “MỘT QUÝ BÀ tuyên bố rằng khi nếm một tách trà pha với sữa, bà có thể phân biệt được sữa hay trà đã được cho vào tách trước” [@fisher1935]. Cách bố trí của ông là cách bố trí của @fig:tst-opening: 8 tách, mỗi loại 4 tách, theo một thứ tự ngẫu nhiên.

Fisher dùng giá trị p như một thước đo bằng chứng. Jerzy Neyman và Egon Pearson coi một phép kiểm định là một quy tắc để ra quyết định [@neyman1933]. Họ viết: “Nếu ta bác bỏ H0, ta có thể bác bỏ nó khi nó đúng”. Câu văn viết tiếp: “nếu ta chấp nhận H0, ta có thể chấp nhận nó khi nó sai”. Họ gọi chúng là “sai lầm loại thứ nhất” và “sai lầm loại thứ hai”, và họ chọn phép kiểm định có lực lớn nhất với một xác suất cố định cho sai lầm thứ nhất. Fisher và Neyman tranh luận về hai quan điểm này trong nhiều năm [@lehmann1993]. Các phép kiểm định trong chương này kết hợp cả hai: giá trị p của Fisher cùng với mức và các sai lầm của Neyman và Pearson.

## Đi tiếp đến đâu

Chương 11 tập hợp những lỗi mà người ta mắc phải với thống kê, và việc hiểu giá trị p thành xác suất để $H_0$ đúng là một trong số đó. Mối liên hệ giữa $P(\text{dữ liệu} \mid H_0)$ và $P(H_0 \mid \text{dữ liệu})$ là một câu hỏi về xác suất có điều kiện, như trong S21. Các tập sau về xác suất và thống kê chứng minh định lý giới hạn trung tâm, định lý làm cho các giá trị p theo đường cong chuẩn của chương này trở nên chính xác trong giới hạn. Các tập đó cũng dẫn ra kiểm định $t$, kiểm định cho hai trung bình và kiểm định khi bình phương, và chứng minh rằng các phép kiểm định của Neyman và Pearson có lực lớn nhất.

## Các sách khác

Freedman, Pisani và Purves [@freedman2007] giải thích các phép kiểm định ý nghĩa bằng các hộp phiếu và đưa ra nhiều lời cảnh báo về những gì một giá trị p không cho thấy. Diez, Çetinkaya-Rundel và Barr [@diez2019] bắt đầu các phép kiểm định bằng mô phỏng, như Mục 3 làm, và đưa ra nhiều tập dữ liệu thật.

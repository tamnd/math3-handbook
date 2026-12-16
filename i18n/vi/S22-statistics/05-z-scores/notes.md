---
title: Ghi chú
source: content/S22-statistics/05-z-scores/notes.md
source_hash: "7abadbcb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các thuật ngữ của chương này ra đời vào cuối thế kỷ mười chín, khi Francis Galton và những người khác đo đạc con người với số lượng lớn. Năm 1879, Donald McAlister đề xuất các tên gọi “tứ phân vị cao hơn” và “tứ phân vị thấp hơn” cho hai giá trị cùng với trung bình cắt một đường cong sai số thành bốn phần bằng nhau. Ông nhận xét rằng chúng khớp với các “sai số khả dĩ” của lý thuyết sai số [@miller2026q]. Với một đường cong chuẩn, sai số khả dĩ là $0.6745\sigma$, khoảng cách từ trung bình đến một tứ phân vị mà ta đã tìm ở @sec:zsc-percentiles. Galton viết về tứ phân vị trên và tứ phân vị dưới trong một báo cáo năm 1882 [@miller2026q]. Năm 1885, trong một báo cáo về phòng thí nghiệm đo đạc con người của mình, ông gọi giá trị trung vị là “bách phân vị thứ 50” [@miller2026p].

Biểu đồ hộp và các ngưỡng ngoại lai của nó đến từ cuốn sách năm 1977 của John Tukey về phân tích dữ liệu khám phá [@tukey1977]. Tukey đánh dấu các giá trị nằm ngoài các ngưỡng là những giá trị cần xem lại, chứ không phải là lỗi. @prop:zsc-normal-box cho thấy tại sao đây là một quy tắc tốt cho một dãy chuẩn: nó chỉ đánh dấu khoảng 7 trong 1000 giá trị.

## Đi tiếp đến đâu

Chương 6 nhân các điểm z của hai dãy với nhau, từng cặp giá trị một, rồi lấy trung bình. Kết quả là hệ số tương quan. Chương 8 đổi một trung bình mẫu thành một điểm z bằng sai số chuẩn của nó, và Chương 9 và 10 dùng các bách phân vị $z_{97.5} = 1.96$ và $z_{95} = 1.645$ cho khoảng tin cậy và kiểm định. Ở P1, các bách phân vị của một dãy trở thành các phân vị của một phân phối.

## Các sách khác

Freedman, Pisani và Purves [@freedman2007] làm việc với “đơn vị chuẩn” và dùng đường cong chuẩn cho các phần trăm và bách phân vị của dữ liệu, với nhiều bài tập lấy từ các cuộc khảo sát thật. Diez, Çetinkaya-Rundel và Barr [@diez2019] trình bày điểm z và bách phân vị của phân phối chuẩn ở Mục 4.1, với dữ liệu thật. Tukey [@tukey1977] vẽ biểu đồ hộp bằng tay và chỉ ra nhiều cách để thấy hình dạng của một dãy.

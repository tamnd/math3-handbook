---
title: "Những sai lầm với thống kê"
source: content/S22-statistics/11-mistakes/index.md
source_hash: "873e2c2e"
translator: agent
reviewed_by: ""
---

Vào mùa thu năm 1973, 4526 người nộp đơn vào sáu khoa lớn nhất của trường sau đại học thuộc Đại học California ở Berkeley. Trong 2691 người nam, 44.5% được nhận. Trong 1835 người nữ, chỉ 30.4% được nhận [@bickel1975]. Một khoảng chênh 14 điểm phần trăm trông như một bằng chứng mạnh rằng các khoa ưu tiên nam. Nhưng mỗi khoa tự quyết định về những người nộp đơn vào khoa đó. Vì vậy ta phải xét từng khoa một.

::: figure fig:mis-opening {fig=s22-mis-opening width=1}
Tỉ lệ được nhận của nam (các điểm rỗng) và của nữ (các điểm đặc) trong sáu khoa lớn nhất của Berkeley năm 1973 [@bickel1975]. Các đường nét đứt là các tỉ lệ tính chung cho cả sáu khoa.
:::

@fig:mis-opening cho thấy các tỉ lệ của từng khoa. Ở bốn trong sáu khoa, nữ có tỉ lệ cao hơn. Ở khoa A, 82% người nữ được nhận và chỉ 62% người nam được nhận. Như vậy phép so sánh các tổng chỉ về một hướng, còn phép so sánh bên trong các khoa chỉ về hướng ngược lại, hoặc cho thấy gần như không có khác biệt. Cả hai phép so sánh đều dùng cùng những số đếm thật. Chương này giải thích vì sao điều đó có thể xảy ra. Chương cũng tập hợp những cách thường gặp khác mà các con số đúng dẫn đến kết luận sai, kèm một chứng minh cho thấy vì sao mỗi cách gây hiểu lầm.

::: note {for=teachers}
Mỗi mục bắt đầu từ một sai lầm mà học sinh có thể tìm thấy trên báo, rồi chứng minh một mệnh đề ngắn giải thích sai lầm đó. Các chứng minh chỉ dùng trung bình có trọng số, các quy tắc của xác suất trong S21 và đại số của phân số. Dữ liệu Berkeley là dữ liệu thật; các tập dữ liệu khác là dữ liệu bịa ra và được ghi rõ là bịa ra. Chương 7 và Chương 10 trình bày lý thuyết của hồi quy và của kiểm định; chương này xem xét những cách mà người ta đọc sai chúng.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. nhận ra một trục bị cắt hoặc một biểu đồ tranh trong một hình vẽ, và tính xem nó làm một thay đổi trông lớn hơn bao nhiêu;
2. giải thích nghịch lý Simpson bằng công thức viết một tỉ lệ thành một trung bình có trọng số, và so sánh các nhóm với các trọng số bằng nhau;
3. phân biệt một tương quan hoặc một trình tự theo thời gian với một nguyên nhân, và giải thích hiện tượng hồi quy về trung bình;
4. giải thích vì sao các kết quả có ý nghĩa trong khi giả thuyết không là đúng có thể xuất hiện thường xuyên hơn mức mà mức $\alpha$ gợi ý, và hiệu chỉnh mức ý nghĩa khi làm nhiều kiểm định;
5. phân biệt một thay đổi tính bằng điểm phần trăm với một phần trăm thay đổi, và kết hợp các phần trăm thay đổi liên tiếp.

## Những gì bạn cần

Từ Chương 1, bạn cần [[confounding-variable|các biến gây nhiễu]] (@def:sty-confounding), tỉ lệ của một nhóm viết thành một trung bình có trọng số (@prop:sty-rate-mix) và [[randomized-controlled-experiment|các thí nghiệm có đối chứng ngẫu nhiên hóa]] (@def:sty-rce). Từ Chương 2, bạn cần [[weighted-mean|trung bình có trọng số]] (@def:dst-weighted). Từ Chương 6, bạn cần mối liên hệ giữa tương quan và nguyên nhân (@sec:crr-cause), và từ Chương 7 là [[regression-effect|hiệu ứng hồi quy]] (@def:lsl-regression-effect). Từ Chương 10, bạn cần [[p-value-school|giá trị p]] và [[significance-level-school|mức ý nghĩa]] (@def:tst-pvalue, @def:tst-level). Từ S21, bạn cần [[base-rate|tỉ lệ nền]] (@ex:bay-table), xác suất của một hợp (@prop:eql-at-most) và [[percent-change|phần trăm thay đổi]] từ S9.

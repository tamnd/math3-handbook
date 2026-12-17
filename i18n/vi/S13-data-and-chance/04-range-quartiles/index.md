---
title: "Phân tán đến đâu? Khoảng biến thiên và tứ phân vị"
source: content/S13-data-and-chance/04-range-quartiles/index.md
source_hash: "e863fbbd"
translator: agent
reviewed_by: ""
---

Có hai tuyến xe buýt dừng gần trường của Minh. Trong 9 ngày, bạn ấy ghi lại mỗi xe buýt đến muộn bao nhiêu phút. Tuyến A đến muộn 5, 5, 6, 6, 6, 6, 6, 7 và 7 phút. Tuyến B đến muộn 1, 2, 4, 5, 6, 8, 8, 10 và 10 phút. Cả hai tuyến đều có thời gian muộn trung bình là 6 phút, và cả hai đều có số trung vị là 6. Nhưng @fig:spr-opening cho thấy chúng hoàn toàn không giống nhau.

::: figure fig:spr-opening {fig=s13-spr-opening width=1}
Thời gian muộn của hai tuyến xe buýt trong 9 ngày. Cả hai đều có số trung bình cộng là 6 phút. Thời gian muộn của tuyến A nằm sát nhau, còn của tuyến B thì trải rộng từ 1 đến 10 phút.
:::

Với tuyến A, Minh biết khi nào nên ra khỏi nhà: xe buýt đến muộn từ 5 đến 7 phút. Với tuyến B, bạn ấy không thể lên kế hoạch. Xe buýt có thể đến muộn 1 phút hoặc 10 phút. Một số đo xu thế trung tâm không nhìn thấy sự khác biệt này. Ta cần một con số thứ hai: một số đo độ phân tán. Trong chương này, ta học ba số đo như vậy: khoảng biến thiên, khoảng tứ phân vị và độ lệch tuyệt đối trung bình.

::: note {for=teachers}
Chương này đo mức độ phân tán của dữ liệu. Mục thứ nhất định nghĩa khoảng biến thiên và chứng minh rằng cộng một số vào mỗi giá trị không làm nó thay đổi. Mục thứ hai định nghĩa tứ phân vị dưới và tứ phân vị trên là số trung vị của nửa dưới và của nửa trên. Khi số giá trị là số lẻ, số trung vị được bỏ ra khỏi cả hai nửa. Mục này chứng minh rằng năm con số được sắp theo thứ tự. Máy tính cầm tay và các sách khác dùng những quy tắc hơi khác nhau cho tứ phân vị, và chương nói rõ điều đó. Mục thứ ba định nghĩa khoảng tứ phân vị và chứng minh rằng, với ít nhất 6 giá trị, một giá trị lớn nhất lớn hơn không làm nó thay đổi. Mục thứ tư định nghĩa độ lệch tuyệt đối trung bình. Các lỗi hay gặp là đưa ra khoảng biến thiên dưới dạng hai số và lấy tứ phân vị là các điểm chia bốn của khoảng biến thiên. Các lỗi khác là đếm số trung vị vào các nửa của một danh sách lẻ, và các hiệu có dấu so với số trung bình cộng cộng lại bằng 0.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm khoảng biến thiên của dữ liệu và nói vì sao một giá trị có thể làm nó thay đổi;
- tìm tứ phân vị dưới và tứ phân vị trên, với một số lẻ và với một số chẵn giá trị;
- tìm khoảng tứ phân vị và giải thích vì sao các giá trị ngoại lai không làm nó thay đổi;
- tìm độ lệch tuyệt đối trung bình của một bộ dữ liệu nhỏ;
- so sánh độ phân tán của hai nhóm bằng một số đo phù hợp.

## Trước khi bắt đầu

Bạn cần số trung bình cộng của S8, và từ Chương 3, bạn cần [[data-median|số trung vị]], [[measure-of-centre|số đo xu thế trung tâm]] và [[outlier|giá trị ngoại lai]]. Từ Chương 2, bạn cần [[dot-plot|biểu đồ chấm]].

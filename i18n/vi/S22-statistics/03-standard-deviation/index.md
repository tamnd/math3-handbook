---
title: "Độ lệch chuẩn"
source: content/S22-statistics/03-standard-deviation/index.md
source_hash: "d3ee3db7"
translator: agent
reviewed_by: ""
---

Một du khách đến Old Faithful ngay sau một lần phun. Ở Chương 2 ta đã thấy rằng thời gian chờ trung bình đến lần phun kế tiếp là 72.3 phút vào tháng 8 năm 1985 [@azzalini1990]. Nhưng không du khách nào chờ đúng bằng trung bình. Vì vậy du khách còn hỏi: 72 phút, xê dịch bao nhiêu? Câu trả lời cần một con số cho độ phân tán của các thời gian chờ quanh trung bình của chúng.

::: figure fig:sdv-opening {fig=s22-sdv-opening width=1}
Thời gian chờ trước 299 lần phun của Old Faithful vào tháng 8 năm 1985, theo thang mật độ [@azzalini1990]. Các đường nét đứt đánh dấu trung bình và một độ lệch chuẩn về mỗi phía của nó.
:::

Chương này xây dựng con số đó, độ lệch chuẩn, viết tắt là SD (standard deviation). Với các thời gian chờ, nó bằng 13.9 phút, nên câu trả lời là “72 phút, xê dịch khoảng 14 phút”. Trong @fig:sdv-opening, các thời gian chờ từ 58.4 đến 86.2 phút nằm trong phạm vi một độ lệch chuẩn quanh trung bình. Chúng là 178 trong 299 thời gian chờ, tức 59.5%. Ta sẽ thấy vì sao phần lớn các giá trị của một dãy luôn nằm trong phạm vi vài độ lệch chuẩn quanh trung bình, và vì sao máy tính cầm tay có hai phím cho độ lệch chuẩn.

::: note {for=teachers}
Độ lệch chuẩn của một dãy dùng số chia $n$, như trong sách của Freedman, Pisani và Purves. Độ lệch chuẩn mẫu $s$ với số chia $n - 1$ chỉ xuất hiện ở mục cuối, cùng với lý do của nó. Học sinh có máy tính với cả hai phím nên thử chúng trên dãy 1, 2, 3. Mọi khẳng định đều có một chứng minh ngắn chỉ dùng các quy tắc cho $\Sigma$ của S20. Các hình dùng dữ liệu thật của Chương 2, nên các con số đã quen thuộc.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tính căn bậc hai của trung bình bình phương của một dãy số, và tính độ lệch chuẩn của một dãy như căn bậc hai của trung bình bình phương các độ lệch của nó;
2. tính độ lệch chuẩn bằng công thức rút gọn, và cho biết độ lệch chuẩn thay đổi thế nào khi đổi đơn vị;
3. chứng minh rằng trung bình làm cho trung bình bình phương các độ lệch nhỏ nhất;
4. dùng bất đẳng thức Chebyshev để chặn phần trăm của một dãy nằm xa trung bình;
5. phân biệt độ lệch chuẩn $\sigma$ của một dãy với độ lệch chuẩn mẫu $s$, và chọn đúng phím trên máy tính cầm tay.

## Bạn cần gì

Từ Chương 2, bạn cần [[list-mean|trung bình cộng của dãy số liệu]] $\bar{x}$ (@def:dst-mean), các [[deviation-from-mean|độ lệch]] và sự kiện rằng chúng có tổng bằng 0 (@prop:dst-deviations), và quy tắc cho trung bình của $a + b x$ (@prop:dst-linear). Từ S20, bạn cần [[sigma-notation|ký hiệu tổng sigma]] và các quy tắc của nó (@prop:sig-constant, @prop:sig-factor, @prop:sig-add). Bạn cũng cần căn bậc hai.

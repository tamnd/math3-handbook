---
title: "Biến ngẫu nhiên và giá trị kỳ vọng"
source: content/S21-counting-and-probability/11-numbers-from-chance/index.md
source_hash: "163d0e88"
translator: agent
reviewed_by: ""
---

Một lớp 30 học sinh chơi một trò chơi. Mỗi học sinh viết tên mình lên một tấm thẻ. Giáo viên xáo 30 tấm thẻ và phát một tấm cho mỗi học sinh. Bao nhiêu học sinh nhận được thẻ của chính mình? Đáp số thay đổi từ lần phát này sang lần phát khác. Đôi khi không ai nhận được thẻ của mình, đôi khi một học sinh nhận được, và rất lâu mới có một lần năm học sinh nhận được. Nhưng trung bình có bao nhiêu học sinh nhận được thẻ của mình? Đáp số là đúng 1, và nó cũng là 1 với một lớp 5 học sinh hay 500 học sinh.

::: figure fig:rvr-opening {fig=s21-rvr-opening width=0.85}
Xác suất để đúng $k$ trong 30 học sinh nhận được thẻ của mình, với $k = 0$ đến 6. Các cột với $k = 0$ và $k = 1$ đều khoảng 0.368. Trung bình của số học sinh, có trọng số là các xác suất này, bằng đúng 1.
:::

@fig:rvr-opening cho thấy các xác suất với mỗi số học sinh. Để tìm chúng, bạn cần các hoán vị không điểm bất động của Chương 6 và một tổng dài. Để tìm trung bình, bạn chỉ cần một lập luận ngắn, và chương này đưa ra nó trong @sec:rvr-linearity. Số học sinh nhận được thẻ của mình là một số đến từ sự ngẫu nhiên. Ta gọi một số như vậy là một biến ngẫu nhiên. Giá trị kỳ vọng của nó, mà bạn đã gặp ở S13 như số tiền thắng trung bình của một trò chơi, cho biết trung bình các giá trị của nó nằm ở đâu. Độ lệch chuẩn của nó cho biết các giá trị trải rộng bao xa.

::: note {for=teachers}
@sec:rvr-numbers định nghĩa một biến ngẫu nhiên là một quy tắc gán một số cho mỗi kết quả của một không gian mẫu hữu hạn. Học sinh thường nghĩ rằng một biến ngẫu nhiên là một số thay đổi; hãy nhấn mạnh rằng quy tắc là cố định và chỉ có kết quả là ngẫu nhiên. @sec:rvr-distribution gom các xác suất $P(X = x)$ vào phân phối của $X$. @sec:rvr-expected nhắc lại giá trị kỳ vọng của S13 và tính nó theo hai cách: theo các giá trị và theo các kết quả. @sec:rvr-linearity chứng minh rằng giá trị kỳ vọng của một tổng là tổng các giá trị kỳ vọng, không cần điều kiện nào, và dùng các biến chỉ thị để tìm trung bình mà không cần phân phối. @sec:rvr-spread đo độ trải rộng bằng phương sai và độ lệch chuẩn. Chương 12 dùng cả năm mục cho phân phối nhị thức.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. mô tả một biến ngẫu nhiên như một quy tắc gán một số cho mỗi kết quả, và viết các biến cố như $X = 2$ hay $X \ge 2$ thành các tập kết quả;
2. lập bảng phân phối của một biến ngẫu nhiên và kiểm tra rằng các xác suất của nó có tổng bằng 1;
3. tìm giá trị kỳ vọng $E(X)$ từ phân phối hoặc từ các kết quả, và dùng $E(aX + b) = aE(X) + b$;
4. dùng tính tuyến tính của kỳ vọng và các biến chỉ thị để tìm một trung bình mà không cần phân phối;
5. tìm phương sai và độ lệch chuẩn của một biến ngẫu nhiên, và dùng chúng để so sánh độ trải rộng của hai biến ngẫu nhiên.

## Những gì bạn cần

Từ S13, Chương 10, bạn cần [[expected-value|giá trị kỳ vọng]] của một trò chơi. Từ Chương 7, bạn cần [[sample-space-school|không gian mẫu]], các [[event-school|biến cố]] và các mô hình xác suất của @sec:eql-model. Từ Chương 6, bạn cần các [[derangement-school|hoán vị không điểm bất động]] cho một ví dụ, và từ Chương 9, các [[independent-events-school|biến cố độc lập]] cho một quy tắc trong @sec:rvr-spread.

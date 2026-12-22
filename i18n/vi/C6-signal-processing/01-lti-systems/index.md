---
title: "Hệ tuyến tính bất biến theo thời gian"
source: content/C6-signal-processing/01-lti-systems/index.md
source_hash: "e826e323"
translator: agent
reviewed_by: ""
---

Mỗi giây một cảm biến cho một số mới, và số nào cũng mang sai số. Để thấy sự thay đổi chậm nằm sau các sai số, bạn làm trơn bản ghi. Bạn có thể thay mỗi số bằng trung bình cộng của nó và hai số kề bên. Bạn có thể dùng các trọng số $\frac14, \frac12, \frac14$, tức là tin giá trị ở giữa nhiều hơn. Hoặc bạn có thể giữ một giá trị $y$ và mỗi lần dịch nó về phía số mới một phần mười khoảng cách: $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. @fig:ltis-smoothers cho thấy các kết quả. Ba phương pháp này có gì chung?

::: figure fig:ltis-smoothers {fig=c6-ltis-smoothers width=1}
Hai trăm số của một bản ghi có nhiễu, và bản ghi đó sau mỗi bộ làm trơn trong ba bộ. Đường mảnh trong mỗi khung là tín hiệu không có nhiễu, một côsin lặp lại sau 100 mẫu. (a) Bản ghi. Nhiễu có độ lệch chuẩn $0.4$. (b) Trung bình cộng của ba số kề nhau. (c) Các trọng số $\frac14, \frac12, \frac14$. (d) Bộ lọc đệ quy $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. Nó loại bỏ phần lớn nhiễu, nhưng kết quả của nó thấp hơn tín hiệu và trễ khoảng 8 mẫu.
:::

Cả ba đều tuyến tính, và cả ba đối xử như nhau với mọi thời điểm. Hai tính chất này quyết định gần như tất cả. Trong cả ba phương pháp, đáp ứng với một cú gõ ngắn xác định đáp ứng với mọi đầu vào. Một âm thuần đi vào thì chính âm đó đi ra, to hơn hoặc nhỏ hơn và trễ một chút. Vậy một hàm của tần số mô tả được cả hệ.

Chương này cũng hỏi làm sao tìm một hình dạng đã biết trong một bản ghi có nhiễu. Hệ tốt nhất cho việc này chính là hình dạng ấy, chạy ngược theo thời gian.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một hệ có tuyến tính và bất biến theo thời gian không, và tính đầu ra của nó bằng tích chập với đáp ứng xung;
- quyết định một bộ lọc có ổn định không, và tính đầu ra lớn nhất của nó khi đầu vào bị chặn;
- tìm đáp ứng tần số của một bộ lọc, độ lợi của nó theo đêxiben và độ trễ của nó;
- tìm một tín hiệu đã biết trong nhiễu trắng bằng bộ lọc tốt nhất, và chứng minh rằng đó là bộ lọc tốt nhất;
- thay một mạch gồm một điện trở và một tụ điện bằng một hệ thức truy hồi.

## Kiến thức cần có

Bạn cần [[bounded-operator|toán tử bị chặn]] (N7), bất đẳng thức Hölder (@thm:lsp-holder), bất đẳng thức Minkowski (@thm:lsp-minkowski) và tính đầy đủ của $L^2$ (@thm:lsp-riesz-fischer). Từ N8, chương dùng định lý Riesz-Fischer trên đường tròn (@thm:ltwo-riesz-fischer), định lý Fejér (@thm:fejr-fejer) và, ở Mục 1.8, biến đổi Fourier trên đường thẳng (@def:ftr-fourier-transform). Mục 1.2 dùng một giới hạn Banach (@thm:hahn-banach-limit-exists). Mục 1.7 dùng hiệp phương sai và phương sai của một tổng (@def:covariance, @thm:variance-of-sum).

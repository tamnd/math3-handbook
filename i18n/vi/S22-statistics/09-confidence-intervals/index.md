---
title: "Ta chắc chắn đến đâu? Khoảng tin cậy"
source: content/S22-statistics/09-confidence-intervals/index.md
source_hash: "f90f8f93"
translator: agent
reviewed_by: ""
---

Một thị trấn dự định làm một công viên mới, và năm công ty hỏi cử tri của thị trấn xem họ có ủng hộ kế hoạch không. Các cuộc thăm dò cho năm câu trả lời khác nhau: 55%, 49%, 50%, 52% và 51%. Mỗi cuộc thăm dò cũng in kèm một biên sai số, từ 2.5 đến 4.9 điểm phần trăm. @fig:cfi-opening cho thấy năm cuộc thăm dò cùng các biên của chúng.

::: figure fig:cfi-opening {fig=s22-cfi-opening width=1}
Năm cuộc thăm dò giả định ở cùng một thị trấn. Mỗi chấm là ước lượng của một cuộc thăm dò, và mỗi thanh vươn ra mỗi bên một biên sai số. Dải màu xám là phần mà cả năm thanh cùng có.
:::

Năm ước lượng không khớp nhau, nhưng các thanh chồng lên nhau, và cả năm thanh đều chứa các giá trị từ khoảng 0.50 đến 0.53. Cuộc thăm dò nào đúng? Một biên sai số 3 điểm hứa hẹn điều gì? Chương 8 đã cho thấy một tỉ lệ mẫu thường cách sự thật bao xa. Trong chương này, ta đảo ngược kết quả đó và nhận được một khoảng chứa sự thật trong 95% tất cả các mẫu.

::: note {for=teachers}
Mục 1 định nghĩa biên sai số. Mục 2 đảo ngược quy tắc 95% của Chương 8 và xây dựng khoảng $\hat{p} \pm 1.96\sqrt{\hat{p}(1 - \hat{p})/n}$. Mục 3 giải thích “95%” nghĩa là gì bằng 50 khoảng mô phỏng, và đưa ra các mức khác. Mục 4 chứng minh công thức cho cỡ mẫu. Mục 5 cho khoảng của một trung bình, với bảng $t$ của Gosset cho các mẫu nhỏ. Mục 6 so sánh hai tỉ lệ. Lỗi hay gặp nhất là nói “có 95% khả năng $p$ nằm trong khoảng này” sau khi đã tính xong khoảng. Hãy để học sinh tự chạy mô phỏng của Mục 3.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tính biên sai số và khoảng tin cậy 95% cho một tỉ lệ và cho một trung bình;
2. chứng minh rằng khoảng $\hat{p} \pm 1.96\operatorname{SE}$ chứa $p$ khi và chỉ khi $\hat{p}$ cách $p$ không quá $1.96\operatorname{SE}$;
3. giải thích bằng lời của mình “độ tin cậy 95%” có nghĩa là gì và không có nghĩa là gì;
4. dùng các giá trị tới hạn 1.645, 1.960 và 2.576 cho các mức 90%, 95% và 99%;
5. tìm cỡ mẫu cho một biên sai số cho trước, và dùng bảng $t$ cho các mẫu nhỏ;
6. tính một khoảng cho hiệu của hai tỉ lệ, và giải thích vì sao việc hai khoảng chồng lên nhau không phải là một phép kiểm định.

## Bạn cần gì

Từ Chương 8, bạn cần [[sample-proportion|tỉ lệ mẫu]] $\hat{p}$, [[sampling-distribution-school|phân phối mẫu]], [[standard-error-school|sai số chuẩn]] và [[central-limit-theorem-school|định lý giới hạn trung tâm]]. Đặc biệt, bạn cần @prop:sdi-95: một thống kê có phân phối mẫu chuẩn thì cách tâm của nó không quá $1.96\operatorname{SE}$ trong 95% tất cả các mẫu. Từ Chương 4, bạn cần [[normal-curve|đường cong chuẩn]] và diện tích $\Phi(z)$. Từ Chương 3, bạn cần độ lệch chuẩn mẫu $s$, với số chia $n - 1$.

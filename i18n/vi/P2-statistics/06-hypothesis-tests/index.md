---
title: "Kiểm định giả thuyết và giá trị p"
source: content/P2-statistics/06-hypothesis-tests/index.md
source_hash: "1101d248"
translator: agent
reviewed_by: ""
---

Trong nghiên cứu giấc ngủ của Student, mười bệnh nhân ngủ trung bình nhiều hơn 1.58 giờ với thuốc thứ hai so với thuốc thứ nhất (@ex:desc-sleep-data). Chương 5 biến trung bình này thành khoảng $[0.70, 2.46]$ giờ. Một bác sĩ có thể hỏi một câu hẹp hơn: có hiệu ứng nào không, hay sự ngẫu nhiên có thể cho mức tăng trung bình 1.58 giờ khi hai loại thuốc tác dụng như nhau? Một kiểm định giả thuyết trả lời câu hỏi đó bằng một quy tắc được cố định trước khi thấy dữ liệu.

::: figure fig:hyt-opening {fig=p2-hyt-opening width=1}
Phân phối của một thống kê kiểm định $Z$ dưới giả thuyết không, $\mathcal N(0, 1)$, và dưới một giả thuyết đối, $\mathcal N(2.5, 1)$. Kiểm định bác bỏ giả thuyết không khi $Z > 1.645$. Vùng tối có diện tích 0.05 là xác suất bác bỏ một giả thuyết không đúng; vùng sáng có diện tích 0.196 là xác suất bỏ lỡ giả thuyết đối.
:::

Một kiểm định bác bỏ giả thuyết không khi dữ liệu rơi vào một miền khó xảy ra dưới giả thuyết đó. Nó có thể sai theo hai cách, và @fig:hyt-opening cho thấy cả hai như các diện tích. Chương này giữ một diện tích nhỏ và làm cho diện tích kia nhỏ nhất có thể.

S22 đã gặp kiểm định như một phương pháp ở trường phổ thông. Chương này chứng minh các sự kiện mà phương pháp đó dùng. Vì sao giá trị p có phân phối đều khi giả thuyết không đúng? Vì sao kiểm định $t$ là kiểm định đúng cho trung bình của phân phối chuẩn? Số bậc tự do của một kiểm định khi bình phương đến từ đâu?

Chương bắt đầu với các thành phần của một kiểm định và hai loại sai lầm của nó (@sec:hyt-logic), cùng với giá trị p (@sec:hyt-p-values). Bổ đề Neyman-Pearson tìm kiểm định tốt nhất của một phân phối đối với một phân phối khác (@sec:hyt-neyman-pearson), và tỉ số hợp lý đơn điệu mở rộng nó cho các giả thuyết một phía (@sec:hyt-ump). Tiếp theo là các kiểm định cho dữ liệu chuẩn (@sec:hyt-t-tests). Với các mô hình khác, tỉ số hợp lý cho một kiểm định, với phân phối giới hạn khi bình phương (@sec:hyt-likelihood-ratio); các kiểm định của Pearson cho số đếm là một trường hợp của nó (@sec:hyt-chi-squared). Mục cuối nối các kiểm định với các khoảng của Chương 5, và xử lý nhiều kiểm định cùng lúc (@sec:hyt-duality).

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu giả thuyết không và giả thuyết đối của một bài toán, và cho kích thước và hàm lực của một kiểm định;
- tính một giá trị p, và nói nó đo gì và không đo gì;
- chứng minh bổ đề Neyman-Pearson, và dùng một tỉ số hợp lý đơn điệu để tìm kiểm định mạnh nhất đều của một giả thuyết một phía;
- thực hiện kiểm định $t$ một mẫu, kiểm định $t$ cặp và kiểm định $t$ hai mẫu, kiểm định Welch và kiểm định $F$, và tính lực của kiểm định $t$ bằng Go;
- xây dựng một kiểm định tỉ số hợp lý, và dùng định lý Wilks để có mức xấp xỉ của nó;
- kiểm định độ phù hợp của một mô hình và tính độc lập của hai yếu tố bằng thống kê của Pearson;
- biến một kiểm định thành một tập tin cậy và ngược lại, và kiểm soát xác suất có bất kỳ bác bỏ sai nào trong nhiều kiểm định bằng thủ tục Holm.

## Kiến thức cần có

Bạn cần các phân phối nhị thức, Poisson và chuẩn (@def:binomial, @def:poisson, @def:normal-law), hàm phân phối và phép biến đổi phân vị (@def:distribution-function, @thm:quantile-transform). Bạn cũng cần cận hợp (@thm:union-bound), định lý giới hạn trung tâm (@thm:clt), và thống kê khi bình phương của một bảng số đếm (@def:sim-chi-squared). Tất cả đều từ P1. Từ Chương 1, bạn cần dữ liệu giấc ngủ (@ex:desc-sleep-pairs). Từ Chương 2, bạn cần các phân phối của một mẫu chuẩn (@thm:sdist-normal-sample, @cor:sdist-t-normal-sample), các phân phối $t$ và $F$ (@def:sdist-t, @def:sdist-f) và định lý Slutsky (@thm:sdist-slutsky). Từ Chương 3, bạn cần các họ mũ (@def:pest-exponential-family). Từ Chương 4, bạn cần hàm hợp lý và phân phối tiệm cận của ước lượng hợp lý cực đại (@def:mle-likelihood, @thm:mle-asymptotic-normal). Từ Chương 5, bạn cần các đại lượng trục và các khoảng hai mẫu (@thm:cint-pivot-interval, @thm:cint-two-sample-t, @prop:cint-welch) và khoảng hợp lý (@prop:cint-likelihood-asymptotic). Các điểm $z_\alpha$, $t_{k,\alpha}$, $\chi^2_{k,\alpha}$ và $F_{m,n,\alpha}$ nằm trong các bảng ở cuối tập sách (@sec:p2-tables).

---
title: "Khoảng tin cậy"
source: content/P2-statistics/05-interval-estimation/index.md
source_hash: "ce667c41"
translator: agent
reviewed_by: ""
---

Trong nghiên cứu về giấc ngủ của Student, mười bệnh nhân ngủ thêm trung bình $\bar x = 1.58$ giờ với loại thuốc thứ hai so với loại thứ nhất (@ex:desc-sleep-data). Số 1.58 là một giá trị ước lượng điểm. Mười bệnh nhân khác sẽ cho một trung bình khác, nên một báo cáo cần một khoảng các giá trị hợp lý. Phương pháp của Student cho khoảng $[0.70, 2.46]$ giờ. Khoảng này được dựng sao cho, trên mọi mẫu có thể, 95 phần trăm các khoảng mà phương pháp tạo ra chứa trung bình thật. @fig:cint-hundred-intervals cho thấy phương pháp này hoạt động trên 100 nghiên cứu mô phỏng.

::: figure fig:cint-hundred-intervals {fig=p2-cint-opening width=1}
Một trăm khoảng $t$ 95 phần trăm, mỗi khoảng lấy từ một mẫu chuẩn mô phỏng cỡ 10 với trung bình $\mu = 1.58$ và độ lệch chuẩn $\sigma = 1.23$. Đường thẳng đứng là $\mu$. Sáu khoảng, tô màu nhấn, bỏ lỡ nó; số khoảng bỏ lỡ kỳ vọng là 5.
:::

P1 đã gặp khoảng đầu tiên, $\bar X_n \pm 1.96 \frac{S_n}{\sqrt n}$, như một ứng dụng của định lý giới hạn trung tâm (@def:confidence-interval). Mức của nó chỉ đúng xấp xỉ, và chỉ khi $n$ lớn. Chương này dựng các khoảng có mức chính xác cho các mẫu chuẩn nhỏ, từ các phân phối của Chương 2. Chương xét hai mẫu, một tỉ lệ, và mọi mô hình có hàm hợp lý. Chương cũng cho thấy một phương pháp có thể trượt xa mức đã nêu của nó, và cách tính mức thật.

Chương bắt đầu với ý nghĩa của mức như một tính chất của phương pháp (@sec:cint-meaning). Một đại lượng trục biến một phân phối thành một khoảng (@sec:cint-pivots), trước hết cho một mẫu chuẩn rồi cho hai mẫu (@sec:cint-two-samples). Các tỉ lệ cần được xử lý cẩn thận, vì dữ liệu rời rạc (@sec:cint-proportion). Với mẫu lớn, ước lượng hợp lý cực đại của Chương 4 cho các khoảng trong mọi mô hình chính quy, hoặc từ sai số chuẩn của nó (@sec:cint-wald), hoặc từ chính hàm hợp lý (@sec:cint-likelihood). Hai mục cuối dự báo một quan sát mới, chọn cỡ mẫu, và cho nhiều khoảng cùng lúc.

## Mục tiêu

Sau chương này, bạn có thể:

- nói mức của một khoảng tin cậy có nghĩa gì, và không có nghĩa gì;
- dựng một khoảng từ một đại lượng trục, và suy ra khoảng $t$, khoảng cho một phương sai và khoảng cho cường độ của phân phối mũ;
- so sánh hai trung bình bằng khoảng gộp, khoảng Welch và khoảng ghép cặp, và so sánh hai phương sai bằng phân phối $F$;
- đưa ra các khoảng Wald, Wilson và Clopper-Pearson cho một tỉ lệ, và tính độ phủ chính xác của chúng trong Go;
- dựng các khoảng Wald và các khoảng hợp lý từ ước lượng hợp lý cực đại, và dùng một phép biến đổi ổn định phương sai;
- đưa ra một khoảng dự báo, tìm cỡ mẫu cho một độ rộng đã chọn, và làm cho nhiều khoảng cùng đúng một lúc.

## Kiến thức cần có

Từ P1, bạn cần khoảng tin cậy đầu tiên (@def:confidence-interval), các phân phối nhị thức, Poisson, chuẩn và beta (@def:binomial, @def:poisson, @def:normal-law, @def:beta-law), cận hợp (@thm:union-bound), định lý giới hạn trung tâm (@thm:clt) và hội tụ theo phân phối (@def:convergence-in-distribution). Từ Chương 1, bạn cần dữ liệu giấc ngủ (@ex:desc-sleep-pairs), phân phối của một thống kê thứ tự (@prop:desc-order-statistic-cdf) và bất đẳng thức DKW (@thm:desc-dkw). Từ Chương 2, bạn cần các phân phối của một mẫu chuẩn (@thm:sdist-normal-sample, @cor:sdist-t-normal-sample), các phân phối $t$ và $F$ (@def:sdist-t, @def:sdist-f), định lý Slutsky (@thm:sdist-slutsky) và phương pháp delta (@prop:sdist-delta-method). Từ Chương 4, bạn cần thông tin Fisher và tính chuẩn tiệm cận của ước lượng hợp lý cực đại (@def:mle-fisher-information, @thm:mle-asymptotic-normal). Các điểm $z_\alpha$, $t_{k,\alpha}$, $\chi^2_{k,\alpha}$ và $F_{m,n,\alpha}$ có trong các bảng ở cuối tập (@sec:p2-tables).

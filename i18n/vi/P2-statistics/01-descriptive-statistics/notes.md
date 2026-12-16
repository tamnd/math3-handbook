---
title: Ghi chú
source: content/P2-statistics/01-descriptive-statistics/notes.md
source_hash: "8291ec55"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hai tập dữ liệu của chương này cũ hơn lý thuyết. Ladislaus von Bortkiewicz công bố số người chết do bị ngựa đá trong quân đội Phổ năm 1898, trong một cuốn sách về luật của các số nhỏ [@bortkiewicz1898]. W. S. Gosset công bố dữ liệu giấc ngủ năm 1908, trong bài báo tìm ra phân phối của thống kê $t$ [@student1908]. Chương 2 của tập sách này quay lại câu hỏi của ông.

Các định lý về hàm phân phối thực nghiệm đến từ một tập của một tạp chí. Năm 1933, tạp chí Giornale dell'Istituto Italiano degli Attuari đăng ba bài báo có tiêu đề gần như giống nhau. Andrey Kolmogorov tìm ra phân phối giới hạn của $\sqrt{n} D_n$ với $F$ liên tục [@kolmogorov1933b]. Valery Glivenko chứng minh rằng $D_n \to 0$ hầu chắc chắn với $F$ liên tục [@glivenko1933]. Francesco Paolo Cantelli mở rộng kết quả cho mọi $F$ [@cantelli1933].

## Đi tiếp từ đây

Chương 2 tìm phân phối chính xác của trung bình mẫu và của $S_n^2$ với một mẫu chuẩn. Chương 3 hỏi những số tóm tắt nào là ước lượng tốt của một tham số, và vì sao $S_n^2$ chia cho $n - 1$. Chương 8 xây dựng các kiểm định từ các hạng, tức là các thống kê thứ tự không kèm giá trị của chúng. Chương 9 thay $F$ bằng $F_n$ trong mọi công thức, theo nguyên lý thế vào của @prop:desc-ecdf-quantile, và lấy mẫu lại từ $F_n$. Chương 10 khớp một đường thẳng qua một biểu đồ phân tán.

Môn học P7 Thống kê toán học nghiên cứu quá trình thực nghiệm $\sqrt{n}(F_n - F)$ và giới hạn của nó, và là nơi trình bày các dạng tổng quát của các định lý trong tập sách này. P17 Thống kê Bayes phi tham số đặt một phân phối tiên nghiệm lên chính $F$. Lý thuyết các ước lượng bền vững nghiên cứu điểm sụp đổ và ảnh hưởng của một giá trị trong trường hợp tổng quát, và @exr:desc-breakdown là bài tập đầu tiên của lý thuyết đó [@huber1981].

## Đọc thêm

Cuốn sách năm 1977 của John Tukey là một khóa học dài về vẽ dữ liệu bằng tay, với biểu đồ thân và lá, biểu đồ hộp và làm trơn [@tukey1977]. Cuốn sách của Bernard Silverman vẫn là văn bản ngắn tốt nhất về ước lượng hạt nhân [@silverman1986]. Peter Huber (1981) là văn bản kinh điển về các ước lượng bền vững trước các giá trị bất thường [@huber1981].

## Lean

Trong Mathlib, hàm phân phối của một độ đo xác suất trên $\mathbb{R}$ là `ProbabilityTheory.cdf`, với `ProbabilityTheory.monotone_cdf`, `ProbabilityTheory.tendsto_cdf_atBot` và `ProbabilityTheory.tendsto_cdf_atTop`. `MeasureTheory.Measure.eq_of_cdf` nói rằng hàm phân phối xác định phân phối. @thm:desc-ecdf-pointwise là `ProbabilityTheory.strong_law_ae_real` áp dụng cho các biến chỉ thị $\mathbf{1}\{X_i \le x\}$, vốn độc lập cùng phân phối và bị chặn. Số đếm trong @prop:desc-order-statistic-cdf có phân phối nhị thức, và Mathlib có phân phối nhị thức dưới dạng `PMF.binomial` và dưới dạng độ đo `ProbabilityTheory.binomial`. Mathlib không có hàm phân phối thực nghiệm của một mẫu: `MeasureTheory.empiricalMeasure` trong `Mathlib/Dynamics/Ergodic/EmpiricalMeasure.lean` là độ đo thực nghiệm của một quỹ đạo của một ánh xạ. Người viết Lean có thể định nghĩa $F_n$ là trung bình của các biến chỉ thị, và phải chứng minh @thm:desc-glivenko-cantelli, @prop:desc-mean-minimizes và @prop:desc-order-statistic-cdf như những kết quả mới.

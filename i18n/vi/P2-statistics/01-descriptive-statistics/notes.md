---
title: Ghi chú
source: content/P2-statistics/01-descriptive-statistics/notes.md
source_hash: "a775986b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hai tập dữ liệu của chương này cũ hơn lý thuyết. Ladislaus von Bortkiewicz công bố số người chết do bị ngựa đá trong quân đội Phổ năm 1898, trong một cuốn sách về luật của các số nhỏ [@bortkiewicz1898]. W. S. Gosset công bố dữ liệu giấc ngủ năm 1908, trong bài báo tìm ra phân phối của thống kê $t$ [@student1908]. Chương 2 của tập sách này quay lại câu hỏi của ông.

Các định lý về hàm phân phối thực nghiệm đến từ một tập của một tạp chí. Năm 1933, tạp chí Giornale dell'Istituto Italiano degli Attuari đăng ba bài báo có tiêu đề gần như giống nhau. Andrey Kolmogorov tìm ra phân phối giới hạn của $\sqrt{n} D_n$ với $F$ liên tục [@kolmogorov1933b]. Valery Glivenko chứng minh rằng $D_n \to 0$ hầu chắc chắn với $F$ liên tục [@glivenko1933]. Francesco Paolo Cantelli mở rộng kết quả cho mọi $F$ [@cantelli1933].

Năm 1956, Aryeh Dvoretzky, Jack Kiefer và Jacob Wolfowitz chứng minh rằng $\mathbb{P}(D_n > \varepsilon) \le C e^{-2n\varepsilon^2}$ với một hằng số $C$ nào đó mà họ không nêu ra [@dvoretzky1956]. Năm 1990, Pascal Massart chứng minh rằng $C = 2$ đúng với mọi $n$, và không hằng số nào nhỏ hơn đúng được [@massart1990].

Murray Rosenblatt đưa ra ước lượng hạt nhân của một mật độ năm 1956 [@rosenblatt1956]. Emanuel Parzen chứng minh tính vững của nó năm 1962, khi độ rộng băng dần tới 0 và $nh \to \infty$ [@parzen1962]. Cuốn sách năm 1986 của Bernard Silverman đưa ra các quy tắc kinh nghiệm cho độ rộng băng của @sec:desc-density [@silverman1986, pp. 45 to 48]. B. P. Welford đưa ra phép cập nhật của @alg:desc-welford trong một ghi chú dài hai trang năm 1962 [@welford1962].

John Tukey đưa biểu đồ hộp và bản tóm tắt năm số vào phân tích dữ liệu khám phá của ông, một phong cách xem xét dữ liệu trước khi mô hình hóa chúng [@tukey1977]. Bốn tập dữ liệu năm 1973 của Frank Anscombe nêu cùng quan điểm đó về hệ số tương quan [@anscombe1973]. Năm 1996, Rob Hyndman và Yanan Fan đếm được chín định nghĩa của phân vị mẫu trong các chương trình thống kê, và khuyến nghị một định nghĩa trong số đó [@hyndman1996].

## Đi tiếp từ đây

Chương 2 tìm phân phối chính xác của trung bình mẫu và của $S_n^2$ với một mẫu chuẩn. Chương 3 hỏi những số tóm tắt nào là ước lượng tốt của một tham số, và vì sao $S_n^2$ chia cho $n - 1$. Chương 8 xây dựng các kiểm định từ các hạng, tức là các thống kê thứ tự không kèm giá trị của chúng. Chương 9 thay $F$ bằng $F_n$ trong mọi công thức, theo nguyên lý thế vào của @prop:desc-ecdf-quantile, và lấy mẫu lại từ $F_n$. Chương 10 khớp một đường thẳng qua một biểu đồ phân tán.

Môn học P7 Thống kê toán học nghiên cứu quá trình thực nghiệm $\sqrt{n}(F_n - F)$ và giới hạn của nó, và là nơi trình bày các dạng tổng quát của các định lý trong tập sách này. P17 Thống kê Bayes phi tham số đặt một phân phối tiên nghiệm lên chính $F$. Lý thuyết các ước lượng bền vững nghiên cứu điểm sụp đổ và ảnh hưởng của một giá trị trong trường hợp tổng quát, và @exr:desc-breakdown là bài tập đầu tiên của lý thuyết đó [@huber1981]. Học máy dùng sự hội tụ đều của @thm:desc-glivenko-cantelli trên một lớp các tập thay cho các nửa đường thẳng, tức là lý thuyết của Vapnik và Chervonenkis. Các ước lượng hạt nhân của mật độ trong nhiều chiều là nền tảng của phân cụm dịch chuyển trung bình và của phát hiện bất thường.

## Đọc thêm

Cuốn sách năm 1977 của John Tukey là một khóa học dài về vẽ dữ liệu bằng tay, với biểu đồ thân và lá, biểu đồ hộp và làm trơn [@tukey1977]. Cuốn sách của Bernard Silverman vẫn là văn bản ngắn tốt nhất về ước lượng hạt nhân [@silverman1986]. David Freedman, Robert Pisani và Roger Purves (2007) đọc dữ liệu và hệ số tương quan một cách cẩn thận và với ít công thức [@freedman2007]. Joseph Blitzstein và Jessica Hwang (2019) trình bày thống kê thứ tự và phân phối Beta với nhiều ví dụ [@blitzstein2019]. Peter Huber (1981) là văn bản kinh điển về các ước lượng bền vững trước các giá trị bất thường [@huber1981]. Bradley Efron và Trevor Hastie (2016) cho thấy máy tính đã thay đổi các số tóm tắt và suy luận của thống kê như thế nào [@efron2016].

## Lean

Trong Mathlib, hàm phân phối của một độ đo xác suất trên $\mathbb{R}$ là `ProbabilityTheory.cdf`, với `ProbabilityTheory.monotone_cdf`, `ProbabilityTheory.tendsto_cdf_atBot` và `ProbabilityTheory.tendsto_cdf_atTop`. `MeasureTheory.Measure.eq_of_cdf` nói rằng hàm phân phối xác định phân phối. @thm:desc-ecdf-pointwise là `ProbabilityTheory.strong_law_ae_real` áp dụng cho các biến chỉ thị $\mathbf{1}\{X_i \le x\}$, vốn độc lập cùng phân phối và bị chặn. Số đếm trong @prop:desc-order-statistic-cdf có phân phối nhị thức, và Mathlib có phân phối nhị thức dưới dạng `PMF.binomial` và dưới dạng độ đo `ProbabilityTheory.binomial`. Mathlib không có hàm phân phối thực nghiệm của một mẫu: `MeasureTheory.empiricalMeasure` trong `Mathlib/Dynamics/Ergodic/EmpiricalMeasure.lean` là độ đo thực nghiệm của một quỹ đạo của một ánh xạ. Người viết Lean có thể định nghĩa $F_n$ là trung bình của các biến chỉ thị, và phải chứng minh @thm:desc-glivenko-cantelli, @prop:desc-mean-minimizes và @prop:desc-order-statistic-cdf như những kết quả mới.

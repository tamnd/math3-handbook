---
title: Ghi chú
source: content/P1-probability/08-conditional-expectation/notes.md
source_hash: "49f75dea"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kỳ vọng của một đại lượng ứng với mỗi giá trị của một đại lượng khác xuất phát từ dữ liệu. Năm 1886, Francis Galton so sánh chiều cao của 928 người con trưởng thành với chiều cao của cha mẹ họ [@galton1886]. Ông gọi hiệu ứng mà mình tìm thấy là sự hồi quy về mức tầm thường. Từ hồi quy cho hàm $x \mapsto \mathbb{E}[Y \mid X = x]$ đến từ bài báo của ông.

Việc lấy điều kiện theo một biến cố có xác suất 0 đã gây rắc rối trong một thời gian dài. Émile Borel bàn về điểm trên mặt cầu trong cuốn giáo trình năm 1909 của ông [@borel1909elements]. Andrey Kolmogorov đưa ra định nghĩa tổng quát của @sec:ce-general năm 1933, bằng định lý Radon và Nikodym [@kolmogorov1933]. Ông dùng mặt cầu để chỉ ra rằng một phân phối có điều kiện cần biến mà ta quan sát, không chỉ biến cố. Joseph Doob đã biến kỳ vọng có điều kiện khi biết một σ-đại số thành công cụ chính trong cuốn sách năm 1953 của ông về các quá trình ngẫu nhiên, và cùng với nó là lý thuyết martingale [@doob1953].

Abraham Wald chứng minh năm 1944 đẳng thức của @thm:wald-identity cho một tổng dừng tại một thời điểm ngẫu nhiên [@wald1944]. Ông cần nó cho phân tích tuần tự, trong đó một phép kiểm định lấy từng quan sát một và dừng khi bằng chứng đủ mạnh.

## Đi tiếp từ đây

Chương 9 tìm hàm sinh của một tổng ngẫu nhiên bằng cách lấy điều kiện theo số số hạng. Chương 12 xây dựng xích Markov, và phân tích bước đầu, như trong ví dụ rô bốt, cho các xác suất chạm và thời gian chạm trung bình của chúng. Trong thống kê, dự đoán tốt nhất dẫn đến hồi quy bình phương tối thiểu, và kỳ vọng hậu nghiệm trong ví dụ đồng xu là một ước lượng Bayes. Học phần giải tích N6 chứng minh @thm:conditional-expectation-exists bằng định lý Radon và Nikodym. Tập P3 nghiên cứu kỳ vọng có điều kiện khi biết một σ-đại số, martingale và định lý dừng tùy chọn, định lý chứa @exr:ce-wald-proof.

## Đọc thêm

Joseph Blitzstein và Jessica Hwang (2019) đưa ra nhiều ví dụ về lấy điều kiện và về quy tắc tháp, với tên gọi luật Adam cho nó và luật Eve cho @thm:total-variance [@blitzstein2019]. Geoffrey Grimmett và David Stirzaker (2020) trình bày chủ đề này ở các Mục 3.7 và 4.6 [@grimmett2020]. William Feller (1968) dùng việc lấy điều kiện và phân tích bước đầu trong nhiều bài toán về trò chơi và thời gian chờ [@feller1968]. Charles Grinstead và Laurie Snell (1997) đưa ra các mô phỏng của phân phối có điều kiện [@grinstead1997]. Patrick Billingsley (1995) chứng minh sự tồn tại của kỳ vọng có điều kiện và bàn về nghịch lý Borel và Kolmogorov ở Mục 33 [@billingsley1995].

## Lean

Trong Mathlib, kỳ vọng có điều kiện khi biết một σ-đại số `m` là `MeasureTheory.condExp`, viết là `P[Y | m]`; nó là một hàm đo được đối với `m`, được xác định sai khác một tập có độ đo không như trong @thm:conditional-expectation-exists. σ-đại số của một biến ngẫu nhiên `X` là `MeasurableSpace.comap X`, nên $\mathbb{E}[Y \mid X]$ là `P[Y | MeasurableSpace.comap X inferInstance]`. Quy tắc tháp là `MeasureTheory.integral_condExp`, được dùng trong @exr:ce-lean-tower, và dạng của nó cho hai σ-đại số là `MeasureTheory.condExp_condExp_of_le`. @prop:independent-conditioning là `MeasureTheory.condExp_indep_eq`. Phương sai có điều kiện là `ProbabilityTheory.condVar`. Phân phối có điều kiện của $Y$ khi biết $X$ là hạch `ProbabilityTheory.condDistrib`. Khi `Y` không khả tích, `P[Y | m]` bằng 0 theo quy ước, nên một phát biểu Lean cần `Integrable Y P` ở chỗ cuốn sách nói “nếu $Y$ có kỳ vọng”.

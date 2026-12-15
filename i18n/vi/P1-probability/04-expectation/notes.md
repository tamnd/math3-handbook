---
title: Ghi chú
source: content/P1-probability/04-expectation/notes.md
source_hash: "2f0e0971"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kỳ vọng còn lâu đời hơn xác suất. Năm 1657, Christiaan Huygens tính giá công bằng của một trò chơi như trung bình có trọng số của các khoản tiền thắng, và bản dịch tiếng Latinh của cuốn sách của ông gọi giá này là kỳ vọng [@huygens1657]. Trong một thế kỷ, các bài toán xác suất là các bài toán về giá công bằng, và kỳ vọng có trước xác suất của một biến cố.

Trò chơi St Petersburg cho thấy giới hạn của cách nhìn này. Daniel Bernoulli viết về nó năm 1738 trong các kỷ yếu của viện hàn lâm St Petersburg, và ông đề nghị đo giá trị của tiền bằng logarit của nó [@bernoulli1738]. Ý tưởng về độ thỏa dụng này đến nay vẫn là nền tảng của kinh tế học. Năm 1945, William Feller đưa ra câu trả lời của @exr:exp-st-petersburg, một luật số lớn với cách chuẩn hóa khác thường $n \log_2 n$ [@feller1945].

Bất đẳng thức của @thm:chebyshev-inequality xuất hiện lần đầu trong một bài báo của Irénée-Jules Bienaymé năm 1853 [@bienayme1853]. Pafnuty Chebyshev tìm lại nó năm 1867 và dùng nó để chứng minh một luật số lớn cho các biến độc lập [@chebyshev1867]. Bất đẳng thức đơn giản hơn của @thm:markov-inequality mang tên học trò của ông, Andrei Markov, người đã nghiên cứu những cận như vậy và các ứng dụng của chúng trong nhiều năm [@markov1906]. Johan Jensen chứng minh bất đẳng thức cho hàm lồi năm 1906, cho các trung bình hữu hạn [@jensen1906].

Định nghĩa tổng quát của @sec:exp-general bắt nguồn từ tích phân mà Henri Lebesgue xây dựng năm 1902 [@lebesgue1902]. Năm 1933, Andrey Kolmogorov định nghĩa kỳ vọng là tích phân này, và nhờ đó mỗi định lý về giá trị trung bình trở thành một định lý của lý thuyết tích phân [@kolmogorov1933].

## Đi tiếp từ đây

Chương 5 và Chương 6 tính giá trị trung bình và phương sai của các phân phối kinh điển, chủ yếu bằng hàm chỉ thị, công thức đuôi và @thm:lotus. Chương 7 bổ sung hiệp phương sai, và chứng minh rằng kỳ vọng của tích các biến độc lập bằng tích các kỳ vọng, nhờ đó phương sai của chúng cộng được với nhau. Chương 8 định nghĩa kỳ vọng có điều kiện. Chương 9 gói mọi mômen vào các hàm sinh. Chương 10 áp dụng bất đẳng thức Chebyshev cho trung bình của nhiều phép thử và chứng minh luật yếu số lớn. Chương 11 cho thấy độ lệch chuẩn quyết định thang đo của các độ lệch của một giá trị trung bình. Giáo trình giải tích N6 xây dựng tích phân Lebesgue và chứng minh phần 1 của @thm:exp-general-agrees, tính tuyến tính tổng quát và công thức đuôi tổng quát.

## Đọc thêm

William Feller (1968) bàn sâu về trò chơi St Petersburg và kỳ vọng của các biến rời rạc [@feller1968]. Joseph Blitzstein và Jessica Hwang (2019) đưa ra nhiều ví dụ về tính tuyến tính với hàm chỉ thị, như ở @ex:exp-hats [@blitzstein2019]. Charles Grinstead và Laurie Snell (1997) trình bày giá trị trung bình và phương sai kèm mô phỏng [@grinstead1997]. Geoffrey Grimmett và David Stirzaker (2020) đưa ra định nghĩa tổng quát bằng xấp xỉ, như ở đây [@grimmett2020]. Patrick Billingsley (1995) chứng minh các định lý mà ta để lại cho N6 [@billingsley1995].

## Lean

Trong Mathlib, kỳ vọng là tích phân Bochner `∫ ω, X ω ∂P`, được viết là `P[X]` khi `open ProbabilityTheory`, và `MeasureTheory.Integrable X P` nói rằng $X$ khả tích. Tính tuyến tính là `MeasureTheory.integral_add` cùng với `MeasureTheory.integral_smul`, và tính đơn điệu là `MeasureTheory.integral_mono`. Bất đẳng thức Markov là `MeasureTheory.mul_meas_ge_le_integral_of_nonneg`, và bất đẳng thức Chebyshev là `ProbabilityTheory.meas_ge_le_variance_div_sq`, được dùng trong @exr:exp-lean-chebyshev. Phương sai là `ProbabilityTheory.variance`, và `ProbabilityTheory.variance_eq_sub` là @prop:variance-formula. Có một khác biệt quan trọng. Theo quy ước, tích phân Bochner của một hàm không khả tích bằng 0. Vì vậy một phát biểu Lean về `P[X]` cần điều kiện `Integrable X P` ở những chỗ sách nói “nếu $X$ có kỳ vọng”.

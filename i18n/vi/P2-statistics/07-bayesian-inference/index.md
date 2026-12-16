---
title: "Suy luận Bayes với tiên nghiệm liên hợp"
source: content/P2-statistics/07-bayesian-inference/index.md
source_hash: "7496a330"
translator: agent
reviewed_by: ""
---

Minh gieo 20 hạt của một giống mới, và 14 hạt nảy mầm. Giờ anh biết gì về tỉ lệ nảy mầm $p$? Chương 4 cho một con số duy nhất $\hat p = 0.7$, và Chương 5 cho một khoảng với một độ phủ đã nêu. Chương này coi chính $p$ là bất định và gán cho nó một phân phối. Trước thí nghiệm, niềm tin của Minh về $p$ là một mật độ, gọi là tiên nghiệm. Sau thí nghiệm, công thức Bayes biến nó thành một mật độ mới, gọi là hậu nghiệm. @fig:conj-opening cho thấy hai mật độ này và hàm hợp lý nối chúng với nhau.

::: figure fig:conj-opening {fig=p2-conj-opening width=0.8}
Tỉ lệ nảy mầm sau khi 14 trong 20 hạt nảy mầm. Tiên nghiệm $\operatorname{Beta}(2, 2)$ (nét đứt) trải rộng và có tâm tại $\frac12$. Hàm hợp lý $p^{14}(1-p)^6$, co giãn để có diện tích 1 (nét chấm), đạt đỉnh tại giá trị ước lượng hợp lý cực đại 0.7. Hậu nghiệm $\operatorname{Beta}(16, 8)$ (nét liền) nằm giữa hai đường kia và hẹp hơn cả hai.
:::

Hậu nghiệm là một câu trả lời đầy đủ: nó cho xác suất của mọi mệnh đề về $p$, chẳng hạn $P(p > 0.5 \mid \text{dữ liệu}) = 0.953$. Với phần lớn các tiên nghiệm, hậu nghiệm không có dạng đóng. Với một số cặp mô hình và tiên nghiệm, hậu nghiệm thuộc cùng họ với tiên nghiệm, và phép cập nhật chỉ thay đổi các tham số. Các cặp liên hợp này là chủ đề của chương. Chúng cho các câu trả lời chính xác bằng giấy bút, và chúng cho thấy hành vi chung của suy luận Bayes mà các tập sau tính bằng mô phỏng.

Ba mục đầu tìm các hậu nghiệm: công thức Bayes cho một tham số, cặp beta-nhị thức, và các cặp gamma, chuẩn và họ mũ. Ba mục tiếp theo dùng chúng: các đại lượng tóm tắt và khoảng tin cậy Bayes, các ước lượng Bayes từ một hàm tổn thất, và dự báo dữ liệu mới. Ba mục cuối bàn về việc chọn tiên nghiệm, mô hình chuẩn với hai tham số chưa biết, và hành vi khi mẫu lớn, khi hậu nghiệm quên tiên nghiệm và các hệ số Bayes so sánh các mô hình.

## Mục tiêu

Sau chương này, bạn có thể:

- tính một hậu nghiệm từ một tiên nghiệm và một hàm hợp lý, trên một lưới hoặc ở dạng đóng;
- cập nhật các tiên nghiệm liên hợp beta, gamma và chuẩn, và giải thích kỳ vọng hậu nghiệm như một trung bình có trọng số;
- tìm tiên nghiệm liên hợp của một họ mũ;
- tính các khoảng đuôi bằng nhau và các khoảng mật độ hậu nghiệm cao nhất, và giải thích chúng khác khoảng tin cậy ra sao;
- suy ra các ước lượng Bayes cho tổn thất bình phương và tổn thất tuyệt đối;
- tính các xác suất dự báo hậu nghiệm;
- chọn giữa tiên nghiệm phẳng, tiên nghiệm có thông tin và tiên nghiệm Jeffreys, và kiểm tra xem một tiên nghiệm phi chính quy có cho một hậu nghiệm chính quy hay không;
- chứng minh rằng hậu nghiệm tập trung tại giá trị thật, và tính một hệ số Bayes.

## Kiến thức cần có

Từ P1, bạn cần công thức Bayes (@thm:bayes), công thức xác suất toàn phần (@thm:total-probability), mật độ có điều kiện (@def:conditional-density), quy tắc tháp (@thm:tower-rule) và bất đẳng thức Chebyshev (@thm:chebyshev-inequality). Bạn cũng cần các phân phối nhị thức, Poisson và chuẩn (@def:binomial, @def:poisson, @def:normal-law) và các phân phối gamma và beta (@def:gamma-law, @def:beta-law, @prop:cl-beta-function). Từ Chương 2, bạn cần phân phối $t$ (@def:sdist-t) và các phân phối của một mẫu chuẩn (@thm:sdist-normal-sample). Từ Chương 3, bạn cần họ mũ (@def:pest-exponential-family), tính đủ (@thm:pest-factorization) và độ chệch (@def:pest-bias). Từ Chương 4, bạn cần hàm hợp lý (@def:mle-likelihood) và thông tin Fisher (@def:mle-fisher-information). Từ Chương 5, bạn cần khoảng $t$ (@thm:cint-t-interval) và độ phủ (@def:cint-coverage).

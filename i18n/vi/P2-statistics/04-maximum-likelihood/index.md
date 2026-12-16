---
title: "Hợp lý cực đại"
source: content/P2-statistics/04-maximum-likelihood/index.md
source_hash: "d953c9fa"
translator: agent
reviewed_by: ""
---

Minh gieo 20 hạt giống của một loại lúa mới, và 7 hạt nảy mầm. Tỉ lệ nảy mầm $p$ là bao nhiêu? Trước thí nghiệm, số hạt $X$ nảy mầm có phân phối nhị thức, với xác suất của giá trị 7 là $\binom{20}{7} p^7 (1-p)^{13}$. Sau thí nghiệm, số 7 đã cố định và $p$ chưa biết. Hãy đọc cùng công thức đó như một hàm của $p$. @fig:mle-opening vẽ hàm này. Nó bằng 0 tại $p = 0$ và tại $p = 1$, nơi dữ liệu là không thể, và nó lớn nhất tại $p = 0.35$. Giá trị $0.35$ là tỉ lệ làm cho kết quả quan sát được có xác suất cao nhất.

::: figure fig:mle-opening {fig=p2-mle-opening width=1}
Xác suất $L(p) = \binom{20}{7} p^7 (1 - p)^{13}$ của 7 hạt nảy mầm trong 20 lần thử, đọc như một hàm của tỉ lệ chưa biết $p$. Nó lớn nhất tại $\hat p = \frac{7}{20} = 0.35$, với giá trị $0.1844$.
:::

Chương này biến ý tưởng đó thành một phương pháp tổng quát. Hàm hợp lý là xác suất hay mật độ của dữ liệu quan sát được, đọc như một hàm của tham số. Ước lượng hợp lý cực đại là điểm mà tại đó hàm hợp lý lớn nhất. Phương pháp này không cần một phỏng đoán khéo léo nào: nó áp dụng cho mọi mô hình có hàm mật độ, và nó cho cùng câu trả lời như lẽ thường trong các mô hình đơn giản.

Nửa sau của chương giải thích vì sao phương pháp này hoạt động. Hàm điểm và thông tin Fisher đo hàm hợp lý thay đổi nhanh thế nào theo tham số. Cận Cramér-Rao nói rằng không ước lượng không chệch nào có phương sai nhỏ hơn nghịch đảo của thông tin. Khi mẫu lớn lên, ước lượng hợp lý cực đại hội tụ tới giá trị thật, phân phối của nó xấp xỉ chuẩn, và phương sai của nó tiến tới cận đó. Hai mục cuối tính ước lượng bằng phương pháp Newton khi không có công thức, và cho nó một sai số chuẩn.

## Mục tiêu

Sau chương này, bạn có thể:

- viết hàm hợp lý và hàm log hợp lý của một mô hình, và tìm ước lượng hợp lý cực đại bằng giải tích hoặc tại một điểm biên;
- dùng tính bất biến của ước lượng để ước lượng một hàm của tham số;
- tính hàm điểm và thông tin Fisher, và chứng minh đẳng thức giữa hai dạng của thông tin;
- chứng minh cận Cramér-Rao, và quyết định xem một ước lượng không chệch có đạt cận đó hay không;
- giải thích tính vững bằng độ phân kỳ Kullback-Leibler, và chứng minh bất đẳng thức Gibbs;
- phát biểu và chứng minh tính chuẩn tiệm cận của ước lượng, và dùng nó để đưa ra một sai số chuẩn;
- tính ước lượng bằng phương pháp Newton và phương pháp điểm Fisher, bằng Go, và nhận ra một cực đại địa phương không phải toàn cục;
- lập hàm hợp lý profile của một tham số khi mô hình có các tham số khác.

## Kiến thức cần có

Từ P1, bạn cần các phân phối cổ điển (@def:bernoulli, @def:binomial, @def:poisson, @def:normal-law, @def:exponential-law, @def:uniform-law, @def:gamma-law, @def:cauchy-law). Bạn cũng cần bất đẳng thức Jensen (@thm:jensen), bất đẳng thức Cauchy-Schwarz cho kỳ vọng (@thm:cauchy-schwarz-expectation), các luật số lớn (@thm:weak-law, @thm:strong-law), định lý giới hạn trung tâm (@thm:clt) và các kiểu hội tụ (@def:convergence-in-probability, @def:convergence-in-distribution). Từ N1, bạn cần định lý Taylor (@thm:taylor-lagrange), phương pháp Newton (@def:newton-iteration, @thm:newton-quadratic), hàm gamma (@def:gamma-function) và phép lấy đạo hàm dưới dấu tích phân (@lem:tech-differentiate-under). Từ N2, bạn cần ma trận Hesse và tiêu chuẩn đạo hàm cấp hai (@def:hessian, @thm:second-derivative-test-rn). Từ Chương 3, bạn cần mô hình thống kê, ước lượng, tính vững, tính đủ và họ mũ (@def:pest-model, @def:pest-estimator, @def:pest-consistent, @thm:pest-factorization, @def:pest-exponential-family, @prop:pest-expfam-moments). Từ Chương 2, bạn cần định lý Slutsky (@thm:sdist-slutsky) và phương pháp delta (@prop:sdist-delta-method).

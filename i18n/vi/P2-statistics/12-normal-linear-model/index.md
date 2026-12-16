---
title: "Mô hình tuyến tính chuẩn: Gauss-Markov và Cochran"
source: content/P2-statistics/12-normal-linear-model/index.md
source_hash: "abb70e25"
translator: agent
reviewed_by: ""
---

Chương 10 kiểm định từng hệ số một bằng một thống kê $t$. Nhiều câu hỏi trong khoa học hỏi về nhiều hệ số cùng lúc. Có cần một đường cong không, hay một đường thẳng là đủ? Bốn loại phân bón có cho cùng một sản lượng trung bình không? Một mô hình với mười biến hồi quy có giải thích nhiều hơn một mô hình với ba biến không? Mỗi câu hỏi so sánh một mô hình nhỏ với một mô hình lớn hơn chứa nó. @fig:nlm-opening cho thấy phép so sánh này trong $\mathbb{R}^3$. Vectơ dữ liệu $\mathbf{y}$ được chiếu lên mặt phẳng của mô hình lớn và lên đường thẳng của mô hình nhỏ. Hai phần dư và hiệu của hai phép khớp tạo thành một tam giác vuông.

::: figure fig:nlm-opening {fig=p2-nlm-opening width=1}
Dữ liệu $\mathbf{y} = (1, 3, 2)$ trong $\mathbb{R}^3$, mặt phẳng $L$ sinh bởi $\mathbf{1}$ và $\mathbf{x} = (1, 2, 3)$, và đường thẳng $L_0$ của $\mathbf{1}$. Phép khớp trong mặt phẳng là $\hat{\mathbf{y}} = (1.5, 2, 2.5)$ và phép khớp trên đường thẳng là $\hat{\mathbf{y}}_0 = (2, 2, 2)$. Các phần dư có bình phương độ dài $\operatorname{RSS} = 1.5$ và $\operatorname{RSS}_0 = 2$, và cạnh góc vuông $\hat{\mathbf{y}} - \hat{\mathbf{y}}_0$ có bình phương độ dài $0.5 = 2 - 1.5$.
:::

Thống kê $F$ so sánh hai bình phương độ dài, mỗi số chia cho số hướng tự do của nó. Khi các sai số có phân phối chuẩn và mô hình nhỏ đúng, phân phối của tỉ số này là chính xác, với mọi cỡ mẫu. Chứng minh dựa trên hai định lý. Định lý của Gauss và Markov nói rằng phương pháp bình phương tối thiểu cho các ước lượng tuyến tính không chệch tốt nhất, hoàn toàn không cần tính chuẩn. Định lý Cochran tách một tổng bình phương của các biến chuẩn thành các mảnh khi bình phương độc lập, và phân phối $F$ được suy ra ngay.

## Mục tiêu

Sau chương này, bạn có thể:

- viết mô hình tuyến tính chuẩn, tìm các ước lượng hợp lý cực đại của nó, và giải thích vì sao ước lượng $\frac{\operatorname{RSS}}{n}$ của $\sigma^2$ bị chệch;
- quyết định một hàm tuyến tính của các hệ số có ước lượng được hay không, và tìm mọi ước lượng tuyến tính không chệch của nó;
- chứng minh định lý Gauss-Markov ở dạng vô hướng và ở dạng ma trận, và giải thích vì sao hồi quy ridge không mâu thuẫn với nó;
- khớp một mô hình có các sai số tương quan hoặc có phương sai khác nhau bằng bình phương tối thiểu tổng quát hoặc có trọng số, và chứng minh định lý Aitken bằng phép làm trắng;
- tìm phân phối của một dạng toàn phương của một vectơ chuẩn, chứng minh định lý Cochran, và dùng phân phối khi bình phương không trung tâm;
- suy ra kiểm định $F$ chính xác cho một giả thuyết tuyến tính, tính lực của nó, và chứng tỏ rằng nó là kiểm định tỉ số hợp lý;
- vẽ một elip tin cậy cho hai hệ số, và dùng các khoảng Scheffé và dải Working-Hotelling;
- nói những kết quả nào cần tính chuẩn, và dùng các sai số chuẩn sandwich khi các phương sai khác nhau;
- tính các kiểm định $F$, các phép khớp bình phương tối thiểu tổng quát và các elip tin cậy bằng Go.

## Kiến thức cần có

Từ A1 bạn cần các ma trận chiếu (@def:orthogonal-projection, @prop:orth-projection-matrix), hạng và vết (@def:rank, @def:trace) và các dạng toàn phương (@def:quadratic-form). Bạn cũng cần định lý phổ (@thm:spectral-real), các ma trận xác định dương và nửa xác định dương (@def:positive-definite, @def:positive-semidefinite), phân tích Cholesky (@thm:cholesky) và bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz). Từ A2 bạn cần các tổng trực tiếp (@thm:inv-direct-sum-many) và căn bậc hai của một toán tử dương (@thm:spec-square-root). Từ P1 bạn cần các hàm sinh mômen (@thm:mgf-uniqueness). Từ Chương 2 bạn cần các vectơ chuẩn và các hình chiếu của chúng (@thm:sdist-mvn-affine, @thm:sdist-mvn-independence, @prop:sdist-orthogonal-invariance, @cor:sdist-independent-projections, @thm:sdist-projection-chi-squared) và phân phối $F$ (@def:sdist-f). Từ Chương 4 và Chương 6 bạn cần phương pháp hợp lý cực đại (@def:mle-mle) và kiểm định tỉ số hợp lý (@def:hyt-lrt). Từ Chương 10 bạn cần mô hình tuyến tính, ước lượng bình phương tối thiểu và các mômen của nó (@def:ols-linear-model, @thm:ols-estimator-formula, @thm:ols-moments, @thm:ols-normal-inference).

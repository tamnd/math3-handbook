---
title: "Tóm tắt"
source: content/C6-signal-processing/09-sparse-representations/summary.md
source_hash: "d89aeb43"
translator: agent
reviewed_by: ""
---

- Một xấp xỉ tốt nhất với $k$ số hạng giữ $k$ thành phần có độ lớn lớn nhất (@def:sprs-sparse). Sai số của nó không vượt quá $\frac{\lVert x \rVert_1}{2\sqrt k}$ (@thm:sprs-stechkin).
- Với các hàm có bước nhảy và có các đoạn Lipschitz, sai số Haar nhiều nhất cỡ $\frac1k$, và sai số Fourier có cỡ $k^{-1/2}$ (@prop:sprs-piecewise).
- Trong $N$ biến chuẩn tắc, độ lớn lớn nhất hiếm khi vượt quá $\sqrt{2 \log N}$ (@prop:sprs-largest-noise). Sai số trung bình của phép lấy ngưỡng ở mức này không vượt quá $2 \log N + 1$ lần tổng của $\sigma^2$ và sai số của một nhà tiên tri (@thm:sprs-oracle, @alg:sprs-denoise).
- Một từ điển dư thừa cho nhiều biểu diễn của mỗi vectơ (@def:sprs-dictionary). Một biểu diễn có số thành phần khác không nhỏ hơn một nửa spark là biểu diễn thưa nhất duy nhất, và spark ít nhất là $1 + \frac1\mu$ (@def:sprs-spark, @def:sprs-coherence, @thm:sprs-uniqueness). Cận Welch là một cận dưới của độ kết hợp (@prop:sprs-welch).
- Trong hai cơ sở trực chuẩn, một vectơ khác không có $pq \ge \frac1{\mu^2}$ và $p + q \ge \frac2\mu$ (@thm:sprs-uncertainty).
- Một chương trình tìm được nghiệm thưa nhất cho mọi ma trận cũng quyết định được các bài toán phủ đúng một lần (@prop:sprs-exact-cover).
- Với $k < \frac12(1 + \frac1\mu)$, theo đuổi khớp trực giao tìm ra $x$ trong $k$ bước (@def:sprs-pursuit, @alg:sprs-pursuit, @thm:sprs-pursuit), và theo đuổi cơ sở có $x$ là nghiệm duy nhất (@def:sprs-basis-pursuit, @thm:sprs-basis-pursuit). Một chứng chỉ đối ngẫu chứng minh điều này cho một $x$ (@prop:sprs-dual-certificate).
- Việc học từ điển luân phiên giữa mã hóa thưa và bình phương tối thiểu. Sai số của nó không bao giờ tăng, và giới hạn của sai số phụ thuộc vào điểm bắt đầu (@alg:sprs-dictionary-learning, @prop:sprs-dictionary-learning).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{supp} x$ | giá của một vectơ, tập các chỉ số có thành phần khác không | @sec:sprs-opening |
| $\lVert x \rVert_0$ | số thành phần khác không của $x$ | @sec:sprs-opening |
| $\sigma_k(x)$ | sai số của xấp xỉ tốt nhất của $x$ với $k$ thành phần khác không; với chỉ số 1 ở ngoài là sai số theo chuẩn 1 | @sec:sprs-opening |
| $S_\lambda$ | ngưỡng mềm ở mức $\lambda$ | @sec:sprs-denoising |
| $\operatorname{spark}(A)$ | số nhỏ nhất các cột phụ thuộc tuyến tính của $A$ | @sec:sprs-dictionary |
| $\mu(A)$ | độ kết hợp tương hỗ của $A$ | @sec:sprs-dictionary |
| $A_S$, $x_S$ | các cột của $A$ và các thành phần của $x$ có chỉ số trong $S$ | @sec:sprs-hardness |
| $\lVert M \rVert_F$ | chuẩn Frobenius của một ma trận | @sec:sprs-learning |

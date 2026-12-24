---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/11-applications/summary.md
source_hash: "431adcf9"
translator: agent
reviewed_by: ""
---

- Với một vectơ dưới Gauss, một mẫu có cỡ của số chiều là đủ để tìm ma trận hiệp phương sai với một độ chính xác tương đối cố định (@thm:aps-covariance). Với các vectơ Gauss, một mẫu có cỡ nhỏ hơn thì không đủ (@prop:aps-covariance-lower).
- Với một vectơ bị chặn, cỡ mẫu trong trường hợp xấu nhất là $n \log n$ (@thm:aps-covariance-general), và cơ sở nhân với $\sqrt n$ cần đến lôgarit này (@ex:aps-basis).
- Thành phần chính thứ nhất được tìm với sai số không vượt quá cỡ của sai số của $\Sigma_N$ chia cho khe (@prop:aps-components).
- Hạng hữu hiệu thay cho số chiều nếu độ phân tán tập trung theo một số ít hướng (@thm:aps-effective-rank).
- Một vectơ được khôi phục chính xác khi và chỉ khi hạt nhân của $A$ chỉ cắt nón giảm của vectơ đó tại $0$ (@prop:aps-kernel). Với một ma trận Gauss $A$, chỉ cần nhiều hơn $w(T)^2$ một ít phép đo là đủ (@thm:aps-escape-recovery).
- Với các vectơ $s$-thưa, $w(T)^2$ không vượt quá khoảng $2s \log(n/s)$ (@lem:aps-descent-width), và với các ma trận hạng $r$, số này không vượt quá $3r(n_1 + n_2 - r)$ (@prop:aps-low-rank).
- Một ma trận ngẫu nhiên có khoảng $s \log(en/s)$ hàng, sai khác một nhân tử hằng số, gần như giữ nguyên độ dài của mọi vectơ $s$-thưa (@thm:aps-isometry). Khi đó một ma trận khôi phục được tất cả các vectơ này (@thm:aps-isometry-recovery).
- Một lát cắt ngẫu nhiên có số đối chiều $m$ của một tập bị chặn có đường kính với kỳ vọng nhiều nhất là cỡ $w(T)/\sqrt m$ (@thm:aps-section), và kết quả này chặn được sai số khi có nhiễu (@cor:aps-noise).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Sigma$ | ma trận các mômen cấp hai | @sec:aps-opening |
| $\Sigma_N$ | ước lượng của $\Sigma$ từ một mẫu gồm $N$ điểm | @sec:aps-opening |
| $K$ | một cận cho các đuôi của các hình chiếu của $X$, hoặc cho độ dài của $X$ | @sec:aps-covariance |
| $r(\Sigma)$ | hạng hữu hiệu, $\operatorname{tr} \Sigma / \lVert \Sigma \rVert$ | @sec:aps-general |
| $\gamma$ | khe giữa hai giá trị riêng đầu tiên | @sec:aps-components |
| $D_x$ | nón giảm của một chuẩn tại $x$ | @sec:aps-recovery |
| $\Delta_A(T)$ | khoảng cách lớn nhất giữa hai điểm của $T$ có cùng các phép đo | @sec:aps-noise |
| $\lVert X \rVert_*$ | chuẩn hạt nhân, tổng của các giá trị kỳ dị | @sec:aps-low-rank |
| $\operatorname{sd}(D)$ | số chiều thống kê của một nón | @sec:aps-low-rank |

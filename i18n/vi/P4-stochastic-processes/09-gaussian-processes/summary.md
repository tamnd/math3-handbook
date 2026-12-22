---
title: Tóm tắt
source: content/P4-stochastic-processes/09-gaussian-processes/summary.md
source_hash: "ccfaca91"
translator: agent
reviewed_by: ""
---

- Các hàm hiệp phương sai trên một tập là các hàm đối xứng có các ma trận nửa xác định dương. Mỗi hàm như vậy, cùng với mỗi kỳ vọng, ứng với một quá trình Gauss có các phân phối hữu hạn chiều duy nhất (@thm:gpr-existence).
- Tổng với các hệ số không âm, tích, giới hạn theo từng điểm và phép đổi thời gian cho các hàm hiệp phương sai mới (@prop:gpr-closure).
- Hiệp phương sai liên tục trên đường chéo nghĩa là liên tục theo trung bình bình phương. Điều đó không làm cho các quỹ đạo liên tục (@lem:gpr-mean-square).
- Với các quá trình Gauss, tính dừng yếu và tính dừng ngặt trùng nhau. Các hiệp phương sai dừng liên tục trên $\mathbb{R}$ là các biến đổi cosin của các độ đo đối xứng hữu hạn (@prop:gpr-stationary, @thm:gpr-spectral).
- Một quá trình Gauss dừng có tính chất Markov và liên tục theo xác suất có hiệp phương sai $\sigma^2 e^{-\lambda |s - t|}$. Với $\sigma, \lambda > 0$, đây là quá trình Ornstein-Uhlenbeck, một phép đổi thời gian của chuyển động Brown (@prop:gpr-doob, @prop:gpr-ou-time-change).
- Cầu Brown $B_t - tB_1$ độc lập với $B_1$, và phân phối của nó là giới hạn của các phân phối của $B$ khi biết $|B_1| \le \varepsilon$, khi $\varepsilon \to 0$ (@prop:gpr-bridge). Chuyển động Brown phân thứ tồn tại với $0 < H < 1$ (@prop:gpr-fbm).
- Một quá trình Gauss quy tâm trên $[0, 1]$ với quỹ đạo liên tục và hiệp phương sai liên tục là một chuỗi theo trung bình bình phương. Các số hạng là các bội chuẩn độc lập của các hàm cố định (@thm:gpr-karhunen-loeve).
- Khi biết các giá trị có nhiễu, với một ma trận $A$ khả nghịch, một quá trình Gauss lại là quá trình Gauss, với kỳ vọng và hiệp phương sai tường minh (@thm:gpr-posterior). Dải chỉ tốt bằng hiệp phương sai đã chọn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K(s, t)$, $m(t)$ | hàm hiệp phương sai và kỳ vọng | @sec:gpr-covariance |
| $r(h)$ | hiệp phương sai của một quá trình dừng tại hiệu $h$ | @sec:gpr-stationary |
| $\ell$ | độ dài của hiệp phương sai mũ bình phương | @sec:gpr-covariance |
| $\mu$ | độ đo phổ | @sec:gpr-stationary |
| $\sigma$, $\lambda$ | độ lệch chuẩn và tốc độ của một quá trình Ornstein-Uhlenbeck | @sec:gpr-ou |
| $H$, $K_H$ | chỉ số Hurst và hiệp phương sai của chuyển động Brown phân thứ | @sec:gpr-bridge |
| $\lambda_k$, $e_k$, $Z_k$ | các trị riêng, các hàm riêng và các hệ số của khai triển | @sec:gpr-karhunen |
| $\hat m_y$, $\hat K$ | kỳ vọng và hiệp phương sai khi biết các giá trị $y$ | @sec:gpr-regression |
| $\theta$ | các tham số của một hiệp phương sai | @sec:gpr-regression |

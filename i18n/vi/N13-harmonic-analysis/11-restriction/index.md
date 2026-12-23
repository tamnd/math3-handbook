---
title: "Hạn chế của biến đổi Fourier và định lý Stein-Tomas"
source: content/N13-harmonic-analysis/11-restriction/index.md
source_hash: "508fe452"
translator: agent
reviewed_by: ""
---

Ta thấy được bao nhiêu phần của biến đổi Fourier của một hàm $f \in L^p(\mathbb{R}^n)$ trên một mặt cầu?

Với $p = 1$ biến đổi liên tục, và nó có giá trị tại mỗi điểm (@fig:hrs-opening). Với $p = 2$ nó có thể là một hàm bất kỳ trong $L^2$, và một hàm như vậy không có giá trị trên một tập có độ đo $0$. Ở khoảng giữa, câu trả lời phụ thuộc vào hình dạng của mặt. Với một số $p > 1$ biến đổi có giá trị tại hầu mọi điểm của mặt cầu, vì mặt cầu cong. Với một mặt phẳng thì điều này sai.

::: figure fig:hrs-opening {fig=n13-hrs-opening width=0.95}
Trái: hàm $f(x) = \sum_{j=1}^3 e^{-\pi |x - x_j|^2}$ trong mặt phẳng. Nó có ba bướu. Phải: $e^{\pi} |\hat f|$ trên đường tròn đơn vị theo góc $\theta$. Đó là môđun của tổng ba sóng $e^{-2\pi i x_j \cdot \xi}$, và giá trị lớn nhất có thể của nó là $3$.
:::

Câu hỏi này có nhiều dạng. Trong dạng đối ngẫu ta cộng các sóng phẳng có tần số trên một mặt và hỏi tổng lớn đến mức nào. Với một mặt paraboloid các tổng này là các nghiệm của phương trình Schrödinger. Với một đường tròn và các tần số nguyên chúng là các đa thức lượng giác.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu bài toán hạn chế dưới ba dạng tương đương với các toán tử $R$, $E$ và $E R$;
- tìm các số mũ mà một hàm hằng và một chỏm nhỏ cho phép;
- chứng minh định lý Stein-Tomas, kể cả tại đầu mút;
- chứng minh cận trong không gian và thời gian cho phương trình Schrödinger, và tính cả hai vế với một hàm Gauss;
- chứng minh định lý đầy đủ cho các đường cong trong mặt phẳng;
- suy ra các cận cho các trung bình Bochner-Riesz từ bài toán hạn chế;
- chặn chuẩn $L^4$ của các đa thức có tần số trên một đường tròn bằng cách đếm các tổng;
- tính các thác triển bằng các tổng, và tính chính xác các chuẩn $L^4$.

## Kiến thức cần có

Bạn cần các định lý nội suy và bất đẳng thức Hardy-Littlewood-Sobolev của Chương 2 (@thm:hip-riesz-thorin, @cor:hip-hausdorff-young, @thm:hip-hls), và sự giảm của biến đổi của một độ đo mặt trong Chương 10 (@thm:hos-surface-decay, @eq:hos-sphere). Mục 11.5 dùng nghiệm của phương trình Schrödinger (@thm:fpde-schrodinger, @prop:fpde-dispersion).

Như trước đây, $p'$ là số mũ liên hợp của $p$, và $\check\mu(x) = \hat\mu(-x)$ là biến đổi ngược. Các chữ $R$ và $E$ chỉ toán tử hạn chế và toán tử thác triển, không phải các biến đổi Riesz. Dấu sao trong $TT^*$ chỉ toán tử liên hợp. Hằng số $C$ có thể thay đổi từ dòng này sang dòng khác, và nó không phụ thuộc vào các hàm.

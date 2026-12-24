---
title: "Phương pháp xâu chuỗi tổng quát và định lý độ đo trội"
source: content/P8-high-dimensional-probability/12-generic-chaining/index.md
source_hash: "220ed1b8"
translator: agent
reviewed_by: ""
---

Xét các điểm $t_k = e_k/\sqrt{1 + \log k}$, $k \ge 1$, trên các trục tọa độ của $\ell^2$. Quá trình Gauss $X_k = \langle g, t_k \rangle$ có cận trên đúng hữu hạn: kỳ vọng của cận trên đúng này không vượt quá $2.1$. Bất đẳng thức Dudley cho cận $\infty$. Ta mất gì ở đây, và có thể sửa được không? @fig:gnc-opening cho thấy câu trả lời của Mục 12.1. Chi phí của từng điểm riêng lẻ bị chặn, nhưng các mức có chi phí lớn nhất tại những điểm khác nhau, và cận Dudley cộng các chi phí lớn nhất này.

::: figure fig:gnc-opening {fig=p8-gnc-opening width=1.0 panels=2}
Với một số $n$ lớn, $n$ điểm $t_k$ đầu tiên theo $\log_2 \log_2 k$. (a) Độ dài $a_k$ của $t_k$. Các đường thẳng đứng nét đứt nằm tại $k = 2^{2^m}$, và số $m$ được ghi ở phần gồm các điểm được đạt tới ở mức $m$. (b) Tổng @eq:gnc-one-point của điểm $t_k$ (nét liền), số $5.8$ (nét đứt) và các tổng riêng của @eq:gnc-sup-inside (các chấm).
:::

Trong chương này, mỗi điểm có một chuỗi riêng. Số thu được là $\gamma_2(T, d)$, và số này chỉ phụ thuộc vào các khoảng cách của tập $T$. Định lý chính nói rằng số này bằng kỳ vọng của cận trên đúng của một quá trình Gauss, sai khác các hằng số tuyệt đối.

Định lý cũng chặn được các quá trình không phải là quá trình Gauss. Ta dùng điều này cho một ma trận ngẫu nhiên trên một tập bị chặn, và chứng minh cận cho ma trận hiệp phương sai mẫu mà Chương 11 còn để ngỏ.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao tích phân entropy có thể quá lớn;
- chặn một quá trình dưới Gauss bằng một dãy chấp nhận được do bạn chọn;
- chứng minh định lý độ đo trội bằng điều kiện tăng trưởng và một dãy phân hoạch;
- so sánh một quá trình dưới Gauss với một quá trình Gauss;
- kiểm soát các độ dài $\lvert Ax \rvert$ với mọi $x$ trong một tập cùng một lúc;
- phát biểu những kết quả đã biết về các tổng có dấu ngẫu nhiên và về các tập con ngẫu nhiên.

## Kiến thức cần có

Chương 1: @prop:sgv-norm, @thm:sgv-equivalence, @prop:sgv-sum, @prop:sgv-maximum, @lem:sgv-product, @eq:sgv-bernstein-weights. Chương 2: @thm:rvd-norm, @def:rvd-isotropic. Chương 3: @thm:cms-gauss. Chương 6: @def:rmn-covering, @prop:rmn-volume. Chương 8: @def:gcp-canonical-metric, @thm:gcp-sudakov-fernique, @thm:gcp-sudakov, @thm:gcp-chevet, @prop:gcp-width, @prop:gcp-width-table. Chương 10: @def:chn-process, @prop:chn-separable, @thm:chn-dudley, @prop:chn-gap. P1: @thm:borel-cantelli-first.

Các chữ $c$ và $C$ chỉ các hằng số tuyệt đối dương, và giá trị của các hằng số này có thể thay đổi từ dòng này sang dòng khác. Một khoảng cách $d$ trên $T$ có thể bằng $0$ với hai điểm khác nhau, giống như mêtric chính tắc của một quá trình. Mọi lôgarit là lôgarit tự nhiên, trừ $\log_2$. Các chương trình nằm trong `examples/P8/generic/`.

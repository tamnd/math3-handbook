---
title: "Điều khiển ngẫu nhiên và phương trình Hamilton-Jacobi-Bellman"
source: content/P6-stochastic-calculus/10-stochastic-control/index.md
source_hash: "e9d931aa"
translator: agent
reviewed_by: ""
---

Một người điều khiển lái một quá trình khuếch tán. Tại mỗi thời điểm, người đó chọn một điều khiển $u$ dựa trên những gì đã thấy, trạng thái chuyển động theo $dX = b(X, u) \, dt + \sigma(X, u) \, dB$, và người đó trả một chi phí tức thời và một chi phí cuối. Chi phí trung bình nhỏ nhất tính từ thời điểm $t$ và trạng thái $x$ là hàm giá trị $v(t, x)$. Chương này tìm $v$ và điều khiển tốt nhất từ một phương trình đạo hàm riêng duy nhất, phương trình Hamilton-Jacobi-Bellman. @fig:hjb-fraction cho thấy ví dụ đầu tiên: một nhà đầu tư giữ tỉ lệ $0.75$ tài sản của mình trong một cổ phiếu thì đạt kết quả tốt hơn khi giữ bất kỳ tỉ lệ cố định nào khác, ở mọi thời hạn.

::: figure fig:hjb-fraction {fig=p6-hjb-fraction width=0.75}
Độ thỏa dụng kỳ vọng $\mathbb{E}[-1/X_T]$ của một nhà đầu tư giữ một tỉ lệ cố định $\pi$ tài sản của mình trong cổ phiếu, xuất phát từ $X_0 = 1$, với $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$, cho $T = 1$ (nét liền), $T = 5$ (nét đứt) và $T = 10$ (nét chấm). Cả ba đường cong đều đạt cực đại tại $\pi = 0.75$ (đường thẳng đứng).
:::

Khi $v$ trơn, nguyên lý quy hoạch động (Mục 10.3) cho phương trình. Định lý kiểm chứng (Mục 10.4) đi theo hướng ngược lại: một nghiệm trơn chính là hàm giá trị. Các Mục 10.5 đến 10.7 giải chính xác ba bài toán: bộ điều chỉnh tuyến tính bậc hai, danh mục đầu tư của Merton và quyền chọn bán kiểu Mỹ vĩnh viễn. Khi $v$ có một điểm gãy, nó là nghiệm của phương trình theo nghĩa nhớt của Mục 10.8.

## Mục tiêu

Sau chương này, bạn có thể:

- thiết lập một bài toán điều khiển cho một quá trình khuếch tán và hàm giá trị của nó;
- phát biểu nguyên lý quy hoạch động và suy ra từ đó phương trình Hamilton-Jacobi-Bellman;
- chứng minh định lý kiểm chứng, và dùng nó để giải một bài toán điều khiển;
- giải bài toán của bộ điều chỉnh tuyến tính bậc hai bằng một phương trình Riccati;
- tìm danh mục đầu tư tối ưu của Merton cho hàm thỏa dụng lũy thừa;
- giải bài toán quyền chọn bán kiểu Mỹ vĩnh viễn bằng điều kiện khớp trơn;
- kiểm tra xem một hàm có điểm gãy có phải là nghiệm nhớt hay không.

## Kiến thức cần có

Từ Chương 2: tích phân Itô và các quy tắc của nó (@thm:itoi-integral, @cor:itoi-isometry, @prop:itoi-stopping, @thm:itoi-dominated). Từ Chương 3: công thức Itô cùng với dạng có biến thời gian và dạng cho tích của nó, và hàm mũ ngẫu nhiên (@thm:itof-ito, @cor:itof-time, @thm:itof-product, @thm:itof-exponential). Từ Chương 5: nghiệm mạnh và chuyển động Brown hình học (@thm:ssde-existence, @prop:ssde-moments, @prop:ssde-gbm). Từ P4 và N6: thời điểm dừng, bất đẳng thức Doob và các định lý hội tụ (@def:ctm-stopping-time, @eq:ctm-doob-lp, @thm:mct-monotone, @thm:mct-dominated).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions), và $B$ là một chuyển động Brown trong $\mathbb{R}^m$ đối với $(\mathcal{F}_t)$. Thời hạn $T > 0$ là cố định. Với một ma trận $s$, $\lvert s \rvert = (\sum_{i, j} s_{ij}^2)^{1/2}$, và $s^{\top}$ là ma trận chuyển vị của nó. Trong chương này, $v$ là một hàm giá trị và $\pi$ là một tỉ lệ tài sản. Một bài toán tìm giá trị lớn nhất là bài toán tìm giá trị nhỏ nhất với các chi phí được đổi dấu, nên mỗi kết quả dưới đây cũng đúng khi thay $\inf$ bằng $\sup$ và đổi chiều các bất đẳng thức.

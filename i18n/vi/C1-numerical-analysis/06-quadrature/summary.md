---
title: "Tóm tắt"
source: content/C1-numerical-analysis/06-quadrature/summary.md
source_hash: "32079464"
translator: agent
reviewed_by: ""
---

- Sai phân tiến có sai số $O(h)$ và sai phân trung tâm có sai số $O(h^{2})$ (@prop:qdr-central-error). Làm tròn thêm một sai số cỡ $\varepsilon/h$, nên bước tốt nhất khoảng $u^{1/3}$ với sai phân trung tâm, khi đó nó cho khoảng 10 chữ số (@prop:qdr-best-step). Bước phức không trừ gì và cho độ chính xác đầy đủ (@def:qdr-complex-step).
- Một công thức $Q_n(f) = \sum_j w_j f(x_j)$ có bậc chính xác $d$ nếu nó chính xác với mọi đa thức bậc không quá $d$ (@def:qdr-degree-exactness). Với $n$ nút cố định, công thức nội suy có bậc ít nhất $n - 1$ và các trọng số $\int \omega \ell_j$ (@prop:qdr-interpolatory).
- Các công thức Newton-Cotes đóng dùng các nút cách đều (@def:qdr-newton-cotes). Từ $n = 8$, một số trọng số âm, nên các công thức bậc cao khuếch đại sai số và có thể phân kỳ.
- Nhân Peano $K(t)$ viết sai số của một công thức bậc $m$ dưới dạng $\int K f^{(m + 1)}$ (@thm:qdr-peano). Nếu $K$ giữ một dấu thì sai số là $E(x^{m + 1}) f^{(m + 1)}(\xi)/(m + 1)!$, điều này cho các hằng số chính xác của công thức hình thang và công thức Simpson.
- Công thức Euler-Maclaurin khai triển sai số của công thức hình thang ghép theo các lũy thừa chẵn của $h$, với các số Bernoulli làm hệ số và các đạo hàm tại hai đầu (@thm:qdr-euler-maclaurin). Nó giải thích phương pháp Romberg và sự hội tụ nhanh với các hàm tuần hoàn trên một chu kỳ đầy đủ.
- Công thức Gauss với $n$ nút tại các không điểm của đa thức trực giao chính xác đến bậc $2n - 1$ (@thm:qdr-gauss-exact), mức cao nhất có thể. Các trọng số của nó dương (@prop:qdr-gauss-weights-positive), sai số của nó là $f^{(2n)}(\xi)/(2n)! \int \omega \ell^{2}$, trong đó $\ell$ là đa thức nút đơn khởi (@thm:qdr-gauss-error), và nó hội tụ với mọi $f$ liên tục (@thm:qdr-gauss-convergence). Các nút và các trọng số là các giá trị riêng và các phần tử vectơ riêng của ma trận Jacobi (@prop:qdr-golub-welsch).
- Cầu phương Clenshaw-Curtis lấy tích phân đa thức nội suy Chebyshev bằng một FFT (@def:qdr-clenshaw-curtis). Các trọng số của nó dương (@prop:qdr-clenshaw-curtis-weights), và với phần lớn các hàm, nó chính xác gần như Gauss.
- Cầu phương thích nghi ước lượng sai số trên mỗi khoảng con từ hai công thức và chỉ chia ở nơi ước lượng quá lớn (@def:qdr-adaptive, @alg:qdr-adaptive-simpson). Ước lượng có thể sai, và không công thức nào dùng hữu hạn giá trị an toàn trước một gai nhọn hẹp. Trong $d$ chiều, các công thức tích cần $m^{d}$ giá trị.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Q_{n}(f)$ | một công thức cầu phương với $n$ giá trị của $f$ | @sec:qdr-interpolatory |
| $K(t)$ | nhân Peano của sai số của một công thức | @sec:qdr-peano |
| $B_{k}$ | số Bernoulli $B_k(0)$ | @sec:qdr-euler-maclaurin |
| $B_{k}(x)$ | đa thức Bernoulli bậc $k$ | @sec:qdr-euler-maclaurin |

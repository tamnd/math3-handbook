---
title: "Sự tập trung độ đo trên mặt cầu và trong không gian Gauss"
source: content/P8-high-dimensional-probability/03-concentration/index.md
source_hash: "ec6390e9"
translator: agent
reviewed_by: ""
---

Trên Trái Đất, đới cầu nằm giữa các độ cao $-\frac1{10}$ và $\frac1{10}$ bán kính ở quanh xích đạo chiếm $10$ phần trăm diện tích. Trên mặt cầu đơn vị của $\mathbb{R}^{1000}$, cũng đới cầu $\lvert x_1 \rvert \le \frac1{10}$ đó chiếm $99.8$ phần trăm độ đo. Không có hướng nào đặc biệt, nên điều này cũng đúng với đới cầu quanh mỗi xích đạo khác. @fig:cms-opening cho thấy các điểm ngẫu nhiên của mặt cầu với bốn giá trị của $n$.

::: figure fig:cms-opening {fig=p8-cms-opening width=1.0 panels=4}
Đới cầu $\lvert x_1 \rvert \le \frac1{10}$ của mặt cầu trong $\mathbb{R}^n$ với $n = 3$, $30$, $100$ và $1000$. Trục đứng là $x_1$, trục ngang là độ dài của các tọa độ còn lại với một dấu ngẫu nhiên, và mỗi hình nhỏ có $200$ điểm ngẫu nhiên. Đới cầu có các độ đo $0.100$, $0.408$, $0.680$ và $0.998$.
:::

Tọa độ $x_1$ là một hàm trên mặt cầu. Chương này chứng minh kết luận tương tự cho mọi hàm không thay đổi nhanh. Nếu $f$ thay đổi không quá $\lvert x - y \rvert$ giữa hai điểm $x$ và $y$ thì $f$ gần với một số duy nhất trên phần lớn không gian.

## Mục tiêu

Sau chương này bạn có thể:

- chặn độ đo của một chỏm cầu, và tính độ đo này trong mỗi số chiều;
- chuyển qua lại giữa hai phát biểu: các tập lớn có lân cận lớn, và các hàm Lipschitz gần như hằng số;
- chứng minh sự tập trung của một hàm Lipschitz của một vectơ Gauss bằng phép quay hai bản sao độc lập;
- chuyển sự tập trung sang mặt cầu, sang hình lập phương và sang hình cầu bằng các ánh xạ Lipschitz;
- chiếu $N$ điểm lên một không gian có số chiều cỡ $\log N$, sao cho mọi khoảng cách chỉ thay đổi ít;
- tìm cỡ của các dao động của một chuẩn của một vectơ Gauss, và biết khi nào không có sự tập trung.

## Kiến thức cần có

Bạn cần chuẩn $\psi_2$ (@def:sgv-psi2, @thm:sgv-equivalence) và hướng của một vectơ Gauss (@lem:rvd-direction). Từ P1 và P3 bạn cần trung vị (@sec:rv-quantiles), cận Chernoff (@thm:chernoff-bound) và các ánh xạ tuyến tính của vectơ Gauss (@prop:lind-gaussian-linear). Từ N6 bạn cần độ đo mặt (@def:cvar-surface-measure), bất đẳng thức Jensen (@prop:lsp-jensen) và định lý Tonelli (@thm:fub-tonelli). Từ N3 bạn cần các [[lipschitz-map|ánh xạ Lipschitz]] giữa các không gian mêtric.

Một hàm $f$ là $L$-Lipschitz nếu $\lvert f(x) - f(y) \rvert \le L \, d(x, y)$ với mọi $x$ và $y$. Trên $\mathbb{R}^n$ và trên các tập con của nó, $d$ là khoảng cách Euclid $\lvert x - y \rvert$, trừ khi ta nêu rõ một khoảng cách khác. Như trước đây, $g$ là một vectơ Gauss chuẩn tắc, $\theta$ có phân phối đều $\sigma_{n-1}$ trên $S^{n-1}$, còn $C$ và $c$ là các hằng số tuyệt đối dương. Ta viết $\gamma^n$ cho phân phối của $g$ và $\Phi$ cho hàm phân phối của $N(0, 1)$.

Các chương trình nằm trong `examples/P8/concentration/`.

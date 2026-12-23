---
title: "Ma trận ngẫu nhiên và ε-lưới"
source: content/P8-high-dimensional-probability/06-random-matrices/index.md
source_hash: "f36a7cb1"
translator: agent
reviewed_by: ""
---

Các bất đẳng thức của Chương 1 đến Chương 4 chặn từng số ngẫu nhiên một. Chuẩn của một ma trận lại là một giá trị lớn nhất trên một mặt cầu. Trong chương này, ta chặn chuẩn đó cho các ma trận có phần tử ngẫu nhiên, có hàng ngẫu nhiên hoặc ứng với một mạng có các cạnh ngẫu nhiên. Công cụ đầu tiên là một tập hữu hạn các điểm sao cho mỗi điểm của mặt cầu đều ở gần một điểm của tập.

@fig:rmn-opening so sánh các hướng cố định với tất cả các hướng, đối với một ma trận ngẫu nhiên $A$ cỡ $m \times n$.

::: figure fig:rmn-opening {fig=p8-rmn-opening width=1.0 panels=2}
Một ma trận $A$ gồm $1000 \times 250$ dấu ngẫu nhiên. (a) Biểu đồ tần số của các độ dài $\lvert Ax \rvert$ ứng với $250$ vectơ đơn vị ngẫu nhiên độc lập $x$. (b) Biểu đồ tần số của $250$ giá trị kỳ dị. Các đường nét đứt nằm tại $\sqrt m - \sqrt n$ và $\sqrt m + \sqrt n$, còn đường nét liền trong mỗi hình nằm tại $\sqrt m$.
:::

Xét một ma trận ngẫu nhiên lớn cỡ $m \times n$ với $m \ge n$, có các phần tử độc lập, đuôi nhẹ và phương sai $1$. Với xác suất gần $1$, mọi giá trị kỳ dị của ma trận này nằm trong hoặc nằm gần đoạn từ $\sqrt m - \sqrt n$ đến $\sqrt m + \sqrt n$. Vậy một ma trận ngẫu nhiên có số hàng lớn hơn nhiều so với số cột nhân mọi độ dài với những hệ số gần bằng nhau. Ngoài ra, so với tín hiệu thì nhiễu trong một bảng là nhỏ, nên các vectơ riêng của bảng cho thấy tín hiệu.

## Mục tiêu

Sau chương này bạn có thể:

- chặn số phủ và số xếp bằng thể tích và bằng phép đếm;
- chặn chuẩn của một ma trận ngẫu nhiên bằng một lưới;
- chứng minh rằng một ma trận có số hàng lớn hơn nhiều so với số cột, với các hàng độc lập, đẳng hướng và dưới Gauss, gần như là một phép đẳng cự;
- xử lý một dạng toàn phương bằng phép tách rời và bất đẳng thức Hanson-Wright;
- chặn sự thay đổi của một vectơ riêng nhờ khe giữa các giá trị riêng, và tìm hai nhóm trong một mạng;
- chặn nghịch đảo của một ma trận Gauss vuông;
- tính giá trị kỳ dị lớn nhất và giá trị kỳ dị nhỏ nhất.

## Kiến thức cần có

Chương 1: @thm:sgv-equivalence, @prop:sgv-norm, @thm:sgv-hoeffding, @lem:sgv-product, @thm:sgv-bernstein. Chương 2: @thm:rvd-norm, @def:rvd-isotropic, @def:rvd-sub-gaussian, @thm:rvd-sphere. P1: @thm:union-bound, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:hoeffding. P3: @prop:lind-gaussian-linear, @thm:cexp-conditional-jensen. A1 và A2: @thm:svd, @thm:norm-sigma, @thm:spectral-real, @cor:man-weyl. N3: @def:cpt-epsilon-net. N6: @thm:fub-tonelli, @prop:lsp-jensen.

Trong chương này, $\lvert x \rvert$ là độ dài Euclid, $\lVert A \rVert$ là giá trị kỳ dị lớn nhất của $A$, và $\lVert A \rVert_F$ là chuẩn Frobenius. Các giá trị kỳ dị của một ma trận $m \times n$ là $s_1(A) \ge \cdots \ge s_n(A)$. Các chữ $C$ và $c$ chỉ những hằng số tuyệt đối dương, có thể thay đổi từ phát biểu này sang phát biểu khác. Một dấu ngẫu nhiên luôn có chỉ số, như trong $\varepsilon_1$, còn $\varepsilon$ không có chỉ số là một số nhỏ.

Các chương trình nằm trong `examples/P8/matrices/`.

---
title: "Bất đẳng thức khoảng cách lồi của Talagrand"
source: content/P8-high-dimensional-probability/04-convex-distance/index.md
source_hash: "8ae48586"
translator: agent
reviewed_by: ""
---

Một ma trận có $200$ hàng và $200$ cột thì có $40000$ phần tử. Chọn mỗi phần tử là $1$ hoặc $-1$ bằng cách tung một đồng xu cân đối. Chuẩn toán tử của ma trận có thể lớn đến $200$. Trong $1000$ lần chạy, chuẩn này luôn nằm giữa $26.9$ và $28.8$. @fig:tcd-norms cho thấy các giá trị này, và các giá trị ứng với ba cỡ nhỏ hơn.

::: figure fig:tcd-norms {fig=p8-tcd-norms width=1.0 panels=4}
Các biểu đồ tần suất của chuẩn toán tử của các ma trận cỡ $n \times n$ gồm các dấu ngẫu nhiên, với $n = 25$, $50$, $100$ và $200$, mỗi $n$ có $1000$ ma trận. Các hình nhỏ có cùng bề rộng, là $4$ đơn vị. Các trung vị (đường thẳng đứng) là $9.19$, $13.43$, $19.39$ và $27.79$, còn các độ lệch chuẩn là $0.34$, $0.35$, $0.34$ và $0.31$.
:::

Khi một phần tử thay đổi, chuẩn thay đổi không quá $2$. Bất đẳng thức hiệu bị chặn chỉ dùng điều này, và nó cho phép các dao động cỡ $200$. Vậy ở đây bất đẳng thức đó gần như không cho thông tin gì. Nhưng chuẩn còn là một hàm lồi, và là một hàm Lipschitz của các phần tử đối với khoảng cách Euclid.

Chương này đo khoảng cách từ một điểm đến một tập của một không gian tích theo một cách nhận ra được tính lồi. Một bất đẳng thức cho khoảng cách này đúng với mọi phân phối tích và không chứa số chiều. Bất đẳng thức đó cho các cửa sổ có bề rộng không đổi đối với chuẩn của một ma trận ngẫu nhiên và đối với độ dài của lộ trình ngắn nhất qua $N$ điểm ngẫu nhiên.

## Mục tiêu

Sau chương này bạn có thể:

- tính khoảng cách lồi từ một điểm đến một tập hữu hạn, bằng tay với các tập nhỏ và bằng một thuật toán với các tập lớn hơn;
- chứng minh bất đẳng thức Talagrand bằng quy nạp theo số tọa độ;
- chứng minh rằng một hàm Lipschitz lồi của các biến độc lập bị chặn tập trung quanh trung vị của nó, trong mọi số chiều;
- tìm các trọng số chứng nhận giá trị của một hàm, rồi từ đó suy ra một cận cho các đuôi của hàm;
- áp dụng các kết quả này cho chuẩn của các ma trận ngẫu nhiên, cho các dãy con tăng và cho các lộ trình ngắn nhất;
- nêu được những điều mà phương pháp này không cho biết.

## Kiến thức cần có

Chương 3: @lem:cms-median-mean, @prop:cms-cube, @thm:cms-gauss. P1: @sec:rv-quantiles, @thm:markov-inequality, @thm:union-bound, @thm:hoeffding, @thm:clt. P3: @exr:mart-mcdiarmid. A1: @thm:norm-sigma, @thm:spectral-real. N3: @thm:cpt-heine-borel, @thm:cpt-sequential-equivalence. N6: @thm:lsp-holder, @thm:fub-tonelli, @thm:rmk-regular, @thm:lsp-projection. N7: @thm:hahn-norming.

Trong chương này, $S_1, \ldots, S_n$ là các tập con đóng khác rỗng của $\mathbb{R}^d$, và $S = S_1 \times \cdots \times S_n$. Điểm ngẫu nhiên $X = (X_1, \ldots, X_n)$ có các tọa độ độc lập, và $X_i$ nhận giá trị trong $S_i$. Ta viết $\mathbb{P}(A)$ thay cho $\mathbb{P}(X \in A)$. Như trong Chương 3, $\lvert x - y \rvert$ là khoảng cách Euclid, $d_H(x, y)$ là số tọa độ mà tại đó $x$ và $y$ khác nhau, còn $Mf$ là một [[median|trung vị]] của $f(X)$. Số $\mathbf{1}_{x_i \ne y_i}$ bằng $1$ nếu $x_i \ne y_i$ và bằng $0$ nếu không.

Các chương trình nằm trong `examples/P8/convexdist/`.

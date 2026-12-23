---
title: "Nhiều vectơ gần như trực giao"
source: content/P8-high-dimensional-probability/02-random-vectors/07-rvd-almost-orthogonal.md
source_hash: "804031e1"
translator: agent
reviewed_by: ""
---

Có không quá $n$ vectơ khác không trong $\mathbb{R}^n$ trực giao từng đôi, vì chúng độc lập tuyến tính. Giả sử ta chấp nhận mọi côsin có giá trị tuyệt đối nhỏ hơn một số nhỏ $\varepsilon$ cố định, chẳng hạn các góc giữa $84.3$ và $95.7$ độ với $\varepsilon = 0.1$. Khi đó có thể có bao nhiêu vectơ? Câu trả lời là một hàm mũ của $n$.

::: proposition prop:rvd-almost-orthogonal (Số hướng tăng theo hàm mũ) {lean="none: một phép dựng ngẫu nhiên, chưa có tệp nào được dự định"}
Cho $0 < \varepsilon < 1$, và cho $N \ge 1$ là một số nguyên với $N \le e^{n \varepsilon^2 / 4}$. Khi đó tồn tại các vectơ đơn vị $x_1, \ldots, x_N$ trong $\mathbb{R}^n$ sao cho $\lvert \langle x_i, x_j \rangle \rvert < \varepsilon$ với mọi $i \ne j$.
:::

Ta chọn các đỉnh ngẫu nhiên của hình lập phương và chứng tỏ cách chọn này thành công với một xác suất dương.

::: proof
Cho các tọa độ của $x_1, \ldots, x_N$ là các dấu ngẫu nhiên độc lập, chia cho $\sqrt n$. Đây là các vectơ đơn vị. Với $i \ne j$, $n \langle x_i, x_j \rangle$ là một tổng của $n$ biến độc lập: các tích của hai dấu độc lập lại là các dấu độc lập. Theo @thm:hoeffding, với các giá trị trong $[-1, 1]$,
$$ \mathbb{P}\big( \lvert \langle x_i, x_j \rangle \rvert \ge \varepsilon \big) \le 2 e^{-n \varepsilon^2/2} . $$
Có $\frac{N(N-1)}{2}$ cặp. Theo cận hợp (@thm:union-bound), xác suất có một cặp với $\lvert \langle x_i, x_j \rangle \rvert \ge \varepsilon$ không vượt quá $N(N-1) \, e^{-n \varepsilon^2/2}$. Giá trị này nhỏ hơn $N^2 e^{-n \varepsilon^2/2} \le 1$. Vậy với một xác suất dương, không có cặp nào như thế, và các vectơ cần tìm tồn tại.
:::

Với $n = 10000$ và $\varepsilon = 0.1$, cận là $e^{25}$, tức là hơn $7 \cdot 10^{10}$ vectơ.

Với $n = 50$ và $\varepsilon = 0.3$, mệnh đề cho $N = 3$, nhưng một phép tìm kiếm tham lam tìm được hơn $200$ vectơ (@exr:rvd-greedy). Khi $n$ lớn, điều quan trọng là cỡ: số chiều cỡ $\varepsilon^{-2} \log N$ là đủ cho $N$ vectơ. Chương 3 tìm ra cùng điều kiện này cho các khoảng cách giữa $N$ điểm bất kỳ dưới một phép chiếu ngẫu nhiên.

Trong @fig:rvd-angles, các góc giữa những cặp ngẫu nhiên dồn lại quanh $90$ độ khi $n$ tăng.

::: figure fig:rvd-angles {fig=p8-rvd-angles width=0.9}
Mật độ của góc giữa hai hướng ngẫu nhiên độc lập trong số chiều $n = 3$, $30$ và $300$. Mật độ này tỉ lệ với $\sin^{n-2} \alpha$. Các đường nét đứt ở $80$ và $100$ độ. Xác suất để góc nằm giữa hai giá trị này là $0.17$ với $n = 3$, $0.65$ với $n = 30$ và $0.997$ với $n = 300$.
:::

Mật độ trong hình suy ra từ @prop:rvd-coordinates. Do tính bất biến dưới các phép quay, ta có thể cố định một hướng là $e_1$. Côsin $y$ của góc có mật độ tỉ lệ với $(1 - y^2)^{(n-3)/2}$, và $y = \cos \alpha$ cho $\lvert dy \rvert = \sin \alpha \, d\alpha$, nên góc có mật độ tỉ lệ với $\sin^{n-2} \alpha$.

Các côsin nhỏ hơn nhiều so với $1/\sqrt n$ gần như không cho thêm vectơ nào so với một cơ sở trực chuẩn.

::: example ex:rvd-rank (Côsin rất nhỏ không có ích)
Cho $x_1, \ldots, x_N$ là các vectơ đơn vị trong $\mathbb{R}^n$ với $\lvert \langle x_i, x_j \rangle \rvert \le \varepsilon$ khi $i \ne j$, và gọi $G$ là ma trận các tích trong của chúng. Ma trận này có không quá $n$ giá trị riêng khác $0$, với tổng $\operatorname{tr} G = N$. Theo bất đẳng thức Cauchy-Schwarz, $N^2 \le n \operatorname{tr}(G^2)$, và $\operatorname{tr}(G^2) = \sum \langle x_i, x_j \rangle^2 \le N + N^2 \varepsilon^2$. Vậy
$$ N \, (1 - n \varepsilon^2) \le n . $$
Với $\varepsilon = \frac{1}{2 \sqrt n}$, bất đẳng thức này cho $N \le \frac43 n$.
:::

::: check chk:rvd-almost-orthogonal
1. Với số chiều nào thì mệnh đề cho một triệu vectơ với $\varepsilon = 0.1$?
2. Vì sao chứng minh có thể dùng tích của tất cả các cặp, dù tích của các cặp khác nhau không độc lập?
3. Hãy tìm $2n$ vectơ đơn vị trong $\mathbb{R}^n$ sao cho $\langle x_i, x_j \rangle \le 0$ với mọi $i \ne j$. Vì sao chúng không mâu thuẫn với cận của mục này cho các vectơ trực giao chính xác?
:::

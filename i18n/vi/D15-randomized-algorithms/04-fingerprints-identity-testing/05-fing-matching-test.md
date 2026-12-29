---
title: "Cặp ghép hoàn hảo qua định thức"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/05-fing-matching-test.md
source_hash: "1161557e"
translator: agent
reviewed_by: ""
---

Bây giờ ta dùng phép kiểm tra đồng nhất thức đa thức cho một bài toán của lý thuyết đồ thị. Cho $G$ là một [[bipartite-graph|đồ thị hai phía]] với các đỉnh trái $u_1, \dots, u_n$ và các đỉnh phải $v_1, \dots, v_n$. Một [[perfect-matching|cặp ghép hoàn hảo]] của $G$ là một tập gồm $n$ cạnh phủ mỗi đỉnh đúng một lần. Nó chính là một hoán vị $\sigma$ của $\{1, \dots, n\}$ sao cho $u_i v_{\sigma(i)}$ là một cạnh với mỗi $i$. Ta hỏi $G$ có một cặp ghép như vậy không.

## Ma trận Edmonds

::: definition def:fing-edmonds-matrix (Ma trận Edmonds) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Lấy một biến $x_{ij}$ cho mỗi cạnh $u_i v_j$ của $G$. **Ma trận Edmonds** $E(G)$ là ma trận $n \times n$ có phần tử $x_{ij}$ tại $(i, j)$ nếu $u_i v_j$ là một cạnh, và $0$ nếu không.
:::

::: proposition prop:fing-edmonds (Định lý Edmonds) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $F$ là một trường, và đọc $\det E(G)$ như một đa thức trong $F[x_{ij}]$. Khi đó $\det E(G)$ không phải là đa thức không khi và chỉ khi $G$ có một cặp ghép hoàn hảo. Mỗi cặp ghép hoàn hảo $\sigma$ cho đơn thức $x_{1\sigma(1)} \cdots x_{n\sigma(n)}$ với hệ số $\operatorname{sgn}(\sigma)$.
:::

::: proof
Theo công thức Leibniz (@eq:det-formula),
$$ \det E(G) = \sum_{\sigma} \operatorname{sgn}(\sigma) \,
    E_{1\sigma(1)} E_{2\sigma(2)} \cdots E_{n\sigma(n)} , $$
trong đó $\sigma$ chạy qua mọi hoán vị của $\{1, \dots, n\}$. Tích ứng với $\sigma$ khác $0$ khi và chỉ khi mọi $u_i v_{\sigma(i)}$ là một cạnh, tức là khi $\sigma$ là một cặp ghép hoàn hảo. Khi đó tích là đơn thức $x_{1\sigma(1)} \cdots x_{n\sigma(n)}$. Đơn thức này xác định $\sigma$, vì biến của nó có chỉ số thứ nhất $i$ là $x_{i\sigma(i)}$. Vậy các cặp ghép hoàn hảo khác nhau cho các đơn thức khác nhau, và không có hai số hạng nào của tổng triệt tiêu nhau. Mỗi số hạng có hệ số $\pm 1$, khác $0$ trong mọi trường. Do đó đa thức là tổng của một đơn thức với hệ số $\pm 1$ cho mỗi cặp ghép hoàn hảo. Nó bằng không khi và chỉ khi không có cặp ghép hoàn hảo nào.
:::

Đa thức $\det E(G)$ có thể có $n!$ số hạng, nên ta không khai triển nó. Ta kiểm tra nó như trong @sec:fing-pit. Cho $p$ là một số nguyên tố. Chọn mỗi $x_{ij}$ độc lập và đều từ $\mathbb{F}_p$, rồi tính định thức của ma trận số theo môđun $p$ bằng phép khử Gauss, với $O(n^3)$ phép toán. Nếu kết quả khác $0$ thì đồ thị có một cặp ghép hoàn hảo. Nếu $G$ có một cặp ghép hoàn hảo thì $\det E(G)$ là một đa thức khác không bậc $n$, nên theo @thm:gmx-schwartz-zippel, kết quả là $0$ với xác suất nhiều nhất $n/p$. Vậy với $p > 2n$, phép kiểm tra có sai số một phía nhiều nhất $\frac{1}{2}$.

::: example ex:fing-edmonds-k33 (Ba nhân ba thiếu một cạnh)
Cho $G$ là $K_{3,3}$ bỏ đi cạnh $u_1 v_1$. Ma trận Edmonds và định thức của nó là
$$ E(G) = \begin{pmatrix} 0 & x_{12} & x_{13} \\
    x_{21} & x_{22} & x_{23} \\ x_{31} & x_{32} & x_{33} \end{pmatrix}, $$
$$ \det E(G) = -x_{12}x_{21}x_{33} + x_{12}x_{23}x_{31}
    + x_{13}x_{21}x_{32} - x_{13}x_{22}x_{31} . $$
Bốn số hạng là bốn cặp ghép hoàn hảo, tức là các hoán vị với $\sigma(1) \ne 1$. Các dấu đến từ $\operatorname{sgn}(213) = -1$, $\operatorname{sgn}(231) = 1$, $\operatorname{sgn}(312) = 1$ và $\operatorname{sgn}(321) = -1$. Tại các giá trị $x_{12} = 2$, $x_{13} = 3$, $x_{21} = 4$, $x_{22} = 5$, $x_{23} = 6$, $x_{31} = 7$, $x_{32} = 8$, $x_{33} = 9$, định thức là $-72 + 84 + 96 - 105 = 3$. Số này khác $0$, nên phép kiểm tra chứng minh rằng $G$ có một cặp ghép hoàn hảo. @fig:fing-edmonds cho thấy đồ thị và ma trận của nó.
:::

::: figure fig:fing-edmonds {fig=d15-fing-edmonds width=0.85}
Bên trái: đồ thị $K_{3,3}$ bỏ đi cạnh $u_1 v_1$, với các đỉnh trái $u_1, u_2, u_3$ ở trên và các đỉnh phải $v_1, v_2, v_3$ ở dưới. Bên phải: ma trận Edmonds của nó, với biến $x_{ij}$ trong ô $(i, j)$ cho mỗi cạnh và $0$ trong ô $(1, 1)$.
:::

::: pitfall pit:fing-all-ones (Mọi giá trị bằng 1)
Với mọi giá trị là $1$, ma trận $E(G)$ trở thành ma trận $0$-$1$ của các cạnh. Định thức của nó đếm các cặp ghép hoàn hảo kèm dấu, và các dấu có thể triệt tiêu nhau. Trong @ex:fing-edmonds-k33 nó là $-1 + 1 + 1 - 1 = 0$, dù $G$ có bốn cặp ghép hoàn hảo. Các giá trị phải ngẫu nhiên, hoặc ít nhất được chọn sao cho không đa thức nào thuộc loại này bằng không ở đó.
:::

Phép kiểm tra ngẫu nhiên chỉ sai theo một phía. Lấy $n = 3$, chỉ nối $u_1$ và $u_2$ với $v_1$, và nối $u_3$ với $v_1$, $v_2$ và $v_3$. Hai đỉnh $u_1$ và $u_2$ gộp lại chỉ có một đỉnh kề, nên không có cặp ghép hoàn hảo. Mọi số hạng của @eq:det-formula cần $\sigma(1) = \sigma(2) = 1$, nên $\det E(G)$ là đa thức không, và phép kiểm tra luôn trả lời đúng.

## Liên hệ với ma trận Tutte

D3, Chương 10 chứng minh cùng phép kiểm tra này cho mọi đồ thị, với ma trận Tutte $T(G)$ (@def:gmx-tutte-matrix và @thm:gmx-tutte-matrix). Với một đồ thị hai phía, hai ma trận khớp nhau. Đánh số các đỉnh $u_1, \dots, u_n, v_1, \dots, v_n$ là $1, \dots, 2n$, và viết $x_{ij}$ cho biến của cạnh $u_i v_j$. Khi đó
$$ T(G) = \begin{pmatrix} 0 & E(G) \\
    -E(G)^{\mathsf T} & 0 \end{pmatrix} . $$
Ta chuyển $n$ cột cuối lên đầu, lần lượt từng cột một, qua $n$ cột đầu. Việc này cần $n^2$ lần đổi chỗ hai cột, và nó cho một ma trận chéo khối. Vậy $\det T(G) = (-1)^{n^2} \det E(G) \cdot \det(-E(G)^{\mathsf T}) = (-1)^{n^2 + n} (\det E(G))^2 = (\det E(G))^2$. Vậy phép kiểm tra Tutte cho $0$ khi và chỉ khi phép kiểm tra Edmonds cho $0$, và cận $n/p$ đúng cho cả hai, trong khi phép kiểm tra ngẫu nhiên của @cor:gmx-random-matching-test trên $2n$ đỉnh cho $2n/p$. Ma trận Edmonds có cỡ bằng một nửa.

Phép kiểm tra quyết định có cặp ghép hoàn hảo hay không. Nó không tìm ra một cặp ghép. Một chương trình tuần tự tìm một cặp ghép với nhiều nhất $n^2$ phép kiểm tra như vậy: xóa từng cạnh một, và giữ mỗi phép xóa nếu phép kiểm tra vẫn nói có. Một câu trả lời “không” sai chỉ giữ lại một cạnh thừa. Nếu còn lại nhiều hơn $n$ cạnh, hãy chạy lại phép tìm kiếm, hoặc lấy $p > 2n^3$ để cả $n^2$ phép kiểm tra đều đúng với xác suất ít nhất $\frac{1}{2}$. Hai mục tiếp theo tìm một cặp ghép với mọi phép kiểm tra cùng một lúc.

::: check chk:fing-matching-test

1. Viết ma trận Edmonds của $K_{2,2}$ và định thức của nó. Với những giá trị nào của bốn biến thì định thức bằng $0$?
2. Với $n = 100$ và $p = 1000003$, hãy chặn xác suất để phép kiểm tra ngẫu nhiên bỏ sót một cặp ghép hoàn hảo.
3. Bước nào của chứng minh @prop:fing-edmonds hỏng nếu hai hoán vị có thể cho cùng một đơn thức?
:::

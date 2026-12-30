---
title: "Các dấu thay cho các số Gauss"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/03-dimr-achlioptas.md
source_hash: "26768d41"
translator: agent
reviewed_by: ""
---

Một số chuẩn tắc tốn nhiều hơn một lần tung đồng xu, và một ma trận gồm các số chuẩn tắc thì dày đặc. Achlioptas đã chỉ ra rằng các dấu ngẫu nhiên cũng tốt như vậy [@achlioptas2003]. Gọi $R$ là một ma trận $k \times d$ gồm các phần tử độc lập, mỗi phần tử bằng $1$ hoặc $-1$ với xác suất $\frac12$, và đặt $f(x) = Rx/\sqrt k$. Mỗi phần tử có trung bình $0$ và phương sai $1$, nên $\mathbb{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$ như trước. Cố định một vectơ đơn vị $x$. Các tọa độ của $\sqrt k f(x)$ là các bản sao độc lập của
$$ Q = r_1 x_1 + \dots + r_d x_d , $$
trong đó $r_1, \dots, r_d$ là các dấu ngẫu nhiên độc lập. Vậy $\lVert f(x) \rVert^2 = (Q_1^2 + \dots + Q_k^2)/k$ với các bản sao độc lập $Q_i$ của $Q$.

::: theorem thm:dimr-achlioptas (Các dấu ngẫu nhiên) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $0 < \varepsilon < 1$, $D = \varepsilon^2/2 - \varepsilon^3/3$, và cho $x$ là một vectơ đơn vị của $\mathbb{R}^d$. Với $f(x) = Rx/\sqrt k$ như trên,
$$ \mathbb{P}\bigl(\lVert f(x) \rVert^2 \ge 1 + \varepsilon\bigr)
    \le \bigl((1 + \varepsilon)e^{-\varepsilon}\bigr)^{k/2} \le e^{-kD/2} ,
    \qquad \mathbb{P}\bigl(\lVert f(x) \rVert^2 \le 1 - \varepsilon\bigr)
    \le e^{-kD/2} . $$
Vậy @thm:dimr-jl đúng khi thay $G$ bằng $R$, với cùng $k$ và cùng các xác suất.
:::

Chúng tôi chứng minh đuôi trên. Achlioptas chứng minh đuôi dưới trong Mục 5 của bài báo, với cận $\mathbb{E}[Q^4] \le 3$ [@achlioptas2003]; @exr:dimr-achlioptas-lower đưa ra các bước của ông. Câu cuối của định lý khi đó suy ra như trong chứng minh của @thm:dimr-jl, vì mỗi cặp thất bại với xác suất nhiều nhất là $2e^{-kD/2}$.

::: proof
Đặt $N = g_1 x_1 + \dots + g_d x_d$ với các $g_j$ chuẩn tắc độc lập. Khi đó $N$ có phân phối chuẩn tắc, như trong @sec:dimr-jl. Ta chỉ ra rằng $\mathbb{E}[Q^{2m}] \le \mathbb{E}[N^{2m}]$ với mọi $m \ge 1$. Khai triển cả hai lũy thừa:
$$ \mathbb{E}[Q^{2m}]
    = \sum_{j_1, \dots, j_{2m}} x_{j_1} \cdots x_{j_{2m}} \,
    \mathbb{E}[r_{j_1} \cdots r_{j_{2m}}] , $$
và cũng như vậy khi thay $r$ bằng $g$. Cố định một bộ chỉ số, và gọi $a_j$ là số lần chỉ số $j$ xuất hiện trong bộ đó. Theo tính độc lập, $\mathbb{E}[r_{j_1} \cdots r_{j_{2m}}] = \prod_j \mathbb{E}[r_j^{a_j}]$. Giá trị này bằng $1$ nếu mọi $a_j$ đều chẵn, vì $r_j^2 = 1$, và bằng $0$ trong trường hợp ngược lại, vì $\mathbb{E}[r_j^{a}] = \mathbb{E}[r_j] = 0$ với $a$ lẻ. Tương tự, $\mathbb{E}[g_{j_1} \cdots g_{j_{2m}}]$ bằng $0$ nếu có một $a_j$ lẻ. Nếu mọi $a_j$ đều chẵn, giá trị này là $\prod_j \mathbb{E}[g_j^{a_j}] \ge 1$, vì phép lấy tích phân từng phần cho $\mathbb{E}[g^{2b}] = (2b - 1)\mathbb{E}[g^{2b-2}]$, nên $\mathbb{E}[g^{2b}] = (2b-1)(2b-3) \cdots 1 \ge 1$. Trong một bộ có mọi $a_j$ chẵn, $x_{j_1} \cdots x_{j_{2m}} = \prod_j x_j^{a_j} \ge 0$. Vậy mỗi số hạng của $Q$ nhiều nhất bằng số hạng tương ứng của $N$.

Cho $0 \le s < \frac12$. Mọi số hạng của chuỗi $e^{sQ^2} = \sum_m s^m Q^{2m}/m!$ đều không âm, nên ta có thể lấy kỳ vọng từng số hạng:
$$ \mathbb{E}\bigl[e^{sQ^2}\bigr]
    = \sum_{m \ge 0} \frac{s^m \, \mathbb{E}[Q^{2m}]}{m!}
    \le \sum_{m \ge 0} \frac{s^m \, \mathbb{E}[N^{2m}]}{m!}
    = \mathbb{E}\bigl[e^{sN^2}\bigr] = (1 - 2s)^{-1/2} $$
theo @eq:dimr-mgf. Các $Q_i$ độc lập, nên $\mathbb{E}[e^{s(Q_1^2 + \dots + Q_k^2)}] = \mathbb{E}[e^{sQ^2}]^k \le (1 - 2s)^{-k/2}$. Bây giờ nửa đầu của chứng minh của @lem:dimr-chi-square áp dụng được cho $Q_1^2 + \dots + Q_k^2$ thay cho $Y$, với cùng $s = \varepsilon/(2(1 + \varepsilon))$. Các bước vẫn như cũ, chỉ có $\le$ thay cho $=$.
:::

Đuôi dưới cần một lập luận khác, vì $\mathbb{E}[e^{-sQ^2}]$ không thể chặn được bằng cách so sánh các mômen: chuỗi này có các số hạng mang cả hai dấu. Achlioptas dùng $e^{-y} \le 1 - y + y^2/2$ với $y \ge 0$, nên ông chỉ cần $\mathbb{E}[Q^2] = 1$ và $\mathbb{E}[Q^4] = 3 - 2\sum_j x_j^4 \le 3$ (@exr:dimr-fourth-moment).

Hãy chạy lại thí nghiệm mở đầu của @sec:dimr-opening với một ma trận dấu có $300$ hàng và hạt giống $(2026, 301)$. Thay đổi lớn nhất của một khoảng cách là $18.94\%$, và $98.71\%$ các cặp thay đổi ít hơn $10\%$. Ma trận Gauss cho $19.63\%$ và $98.68\%$. Một ma trận dấu cần một bit ngẫu nhiên cho mỗi phần tử, và các tích với nó chỉ cần các phép cộng và phép trừ.

::: check chk:dimr-achlioptas

1. Cho $d = 1$ và $x = 1$. $\lVert f(x) \rVert^2$ bằng bao nhiêu?
2. Vì sao một bộ chỉ số trong đó có một chỉ số xuất hiện một số lẻ lần cho $\mathbb{E}[r_{j_1} \cdots r_{j_{2m}}] = 0$?
:::

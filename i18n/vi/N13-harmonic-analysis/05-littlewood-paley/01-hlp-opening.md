---
title: "Các tần số theo quãng tám"
source: content/N13-harmonic-analysis/05-littlewood-paley/01-hlp-opening.md
source_hash: "37c48eb4"
translator: agent
reviewed_by: ""
---

Hai tổng lượng giác có $N$ số hạng có cùng các hệ số nhưng có các tần số khác nhau:
$$ f_N = \sum_{j=1}^N e_{2^j} , \qquad g_N = \sum_{j=1}^N e_j . $$ {#eq:hlp-two-sums}
Cả hai có chuẩn $\sqrt N$ trong $L^2(\mathbb{T})$. Chúng lớn đến mức nào trong $L^4(\mathbb{T})$?

Cho $f = \sum_j e_{k_j}$ với các số nguyên $k_j$ đôi một khác nhau. Hàm $f^2$ có hệ số $r(m)$ tại $e_m$, ở đó $r(m)$ là số cặp $(i, j)$ với $k_i + k_j = m$. Vậy công thức Parseval cho $f^2$ cho
$$ \lVert f \rVert_4^4 = \lVert f^2 \rVert_2^2 = \sum_m r(m)^2 , $$ {#eq:hlp-count}
và đây là số nghiệm của $k_i + k_j = k_{i'} + k_{j'}$.

::: example ex:hlp-opening (Lũy thừa bậc bốn bằng cách đếm)
Với $f_N$ tổng $2^i + 2^j$ xác định tập $\{i, j\}$, vì mỗi số chỉ có một khai triển nhị phân và $2^i + 2^i = 2^{i+1}$ là một lũy thừa duy nhất. Vậy $r(m) = 2$ với $\frac12 N(N - 1)$ tổng có $i \ne j$, và $r(m) = 1$ với $N$ tổng có $i = j$. Do đó
$$ \frac{\lVert f_N \rVert_4^4}{\lVert f_N \rVert_2^4} = \frac{4 \cdot \frac12 N(N - 1) + N}{N^2} = 2 - \frac1N . $$ {#eq:hlp-ratio}
Với $g_N$ các số $r(m)$ với $m = 2, \dots, 2N$ là $1, 2, \dots, N, \dots, 2, 1$. Tổng các bình phương của chúng là $\frac{2N^3 + N}{3}$, và tỉ số là $\frac13 \big( 2N + \frac1N \big)$. Với $N = 16$ hai tỉ số là $1.9375$ và $10.6875$.
:::

Cả hai tổng có giá trị $N$ tại $x = 0$. Các số hạng của $g_N$ chỉ cùng hướng ở gần $0$, còn độ lớn trung bình của $|f_N|$ gần với $\sqrt N$ trên mỗi khoảng ngắn (@fig:hlp-opening).

Cận $2$ trong @eq:hlp-ratio không phụ thuộc vào $N$. Ta tìm được một số tương tự cho một tổng các dấu ngẫu nhiên. Tung một đồng xu cân đối $N$ lần và đặt $\varepsilon_j = 1$ hoặc $-1$. Trung bình của $\big( \sum \varepsilon_j \big)^4$ là tổng các trung bình của $\varepsilon_i \varepsilon_j \varepsilon_k \varepsilon_l$. Trung bình này bằng $0$ trừ khi các chỉ số trùng nhau theo từng cặp, nên còn lại không quá $3N^2$ số hạng. Với các hàm mũ lý do cũng như vậy. Tích phân của một tích bằng $0$ trừ khi các tần số triệt tiêu nhau, và các lũy thừa của $2$ chỉ triệt tiêu nhau theo từng cặp.

Vậy các hàm mũ có tần số nằm trong những quãng tám khác nhau xử sự gần như thể chúng độc lập.

::: check chk:hlp-opening
1. Tìm $r(m)$ với $f = e_1 + e_2 + e_4$, và từ đó tính $\lVert f \rVert_4^4$.
2. Vì sao cách đếm này sai với các tần số $1, 2, 3$?
3. Chứng minh rằng $\lVert f_N \rVert_\infty = N$. Có một cận của $\lVert f_N \rVert_\infty$ theo $\lVert f_N \rVert_2$ hay không?
:::

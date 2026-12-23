---
title: "Một dạng yếu với ít phần"
source: content/D7-extremal-combinatorics/04-regularity-lemma/06-szrl-weak.md
source_hash: "e5ee13e3"
translator: agent
reviewed_by: ""
---

Tháp đến từ một đòi hỏi mạnh: hầu như mọi cặp phần đều phải chính quy. Nhưng để tìm lát cắt lớn nhất của một đồ thị dày với sai số nhỏ, ta chỉ cần biết các số $e(X, Y)$ với $X, Y \subseteq V$. Bổ đề tiếp theo cho các số này với ít phần hơn rất nhiều.

## Các tổng trên mọi cặp tập

Một phân hoạch $\mathcal{P} = \{V_1, \dots, V_k\}$ dự đoán số $e(X, Y)$. Nếu mỗi khối là một màu xám đều thì dự đoán là
$$ e_{\mathcal{P}}(X, Y) = \sum_{i=1}^k \sum_{j=1}^k d(V_i, V_j) \, \lvert V_i \cap X \rvert \, \lvert V_j \cap Y \rvert . $$ {#eq:szrl-prediction}

::: theorem thm:szrl-weak (Bổ đề chính quy yếu của Frieze và Kannan)
Cho $0 < \varepsilon \le 1$, và cho $\mathcal{P}_0$ là một phân hoạch thành $m_0$ phần của tập đỉnh $V$ của một đồ thị có $n \ge 1$ đỉnh. Khi đó có một phân hoạch $\mathcal{P}$ mịn hơn $\mathcal{P}_0$ với không quá $m_0 \, 4^{1/\varepsilon^2}$ phần sao cho
$$ \lvert e(X, Y) - e_{\mathcal{P}}(X, Y) \rvert \le \varepsilon n^2 $$
đồng thời với mọi tập $X, Y \subseteq V$. Nói riêng, với $\mathcal{P}_0 = \{V\}$ có không quá $4^{1/\varepsilon^2}$ phần.
:::

::: proof
Kế hoạch: bây giờ chỉ cần một cặp xấu $(X, Y)$ là đã có một nhân chứng cho cả phân hoạch. Ta cắt tất cả các phần theo $X$ và theo $Y$. Khi đó số phần mới không quá 4 lần số phần cũ, còn năng lượng tăng thêm $\varepsilon^2$.

Cho $\mathcal{P}$ là một phân hoạch, và cho $X, Y \subseteq V$ với $\lvert e(X, Y) - e_{\mathcal{P}}(X, Y) \rvert > \varepsilon n^2$. Gọi $\mathcal{Q}$ là phân hoạch mịn chung của $\mathcal{P}$, $\{X, V \setminus X\}$ và $\{Y, V \setminus Y\}$, bỏ đi các tập rỗng. Nó có không quá bốn phần trong mỗi phần của $\mathcal{P}$. Với các đỉnh $u, v$, đặt $p(u, v) = d(V_i, V_j)$ nếu $u \in V_i$ và $v \in V_j$, và gọi $p'(u, v)$ là số tương tự đối với các phần của $\mathcal{Q}$. Khi đó $e_{\mathcal{P}}(X, Y)$ là tổng của $p(u, v)$ trên mọi $(u, v) \in X \times Y$. Vì $X$ và $Y$ là hợp của các phần của $\mathcal{Q}$, tổng của $p'(u, v)$ trên $X \times Y$ là $e(X, Y)$. Theo @lem:szrl-energy-pair, áp dụng cho tất cả các cặp phần của $\mathcal{P}$,
$$ q(\mathcal{Q}) - q(\mathcal{P}) = \frac{1}{n^2} \sum_{u, v \in V} \big( p'(u, v) - p(u, v) \big)^2 . $$ {#eq:szrl-energy-distance}
Ta chỉ giữ lại các số hạng có $(u, v) \in X \times Y$ và dùng bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz):
$$ q(\mathcal{Q}) - q(\mathcal{P}) \ge \frac{1}{n^2} \cdot \frac{\big( e(X, Y) - e_{\mathcal{P}}(X, Y) \big)^2}{\lvert X \rvert \, \lvert Y \rvert} > \frac{1}{n^2} \cdot \frac{\varepsilon^2 n^4}{n^2} = \varepsilon^2 . $$

Bắt đầu với $\mathcal{P}_0$ và lặp lại bước này chừng nào còn một cặp xấu $(X, Y)$. Sau $s$ bước, năng lượng ít nhất là $s \varepsilon^2$. Nó không quá 1, nên $s \le \frac{1}{\varepsilon^2}$. Quá trình dừng ở một phân hoạch không có cặp xấu nào và có không quá $m_0 \, 4^s \le m_0 \, 4^{1/\varepsilon^2}$ phần.
:::

Đây là **bổ đề chính quy yếu**. Với $\varepsilon = \frac{1}{4}$ và $m_0 = 1$, có không quá 16 bước, và không quá $4^{16} = 4\,294\,967\,296$ phần. Cận của @prop:szrl-tower cho cùng $\varepsilon$ đó là một tháp có hơn 1000 tầng.

## Một tổng gồm ít hình chữ nhật

Với $m_0 = 1$, các phần của $\mathcal{P}$ trong chứng minh được tạo ra từ không quá $\frac{2}{\varepsilon^2}$ tập $X$ và $Y$. Ta cũng có thể dùng trực tiếp các tập này. Một *hình chữ nhật* là một hàm trên $V \times V$ có một giá trị không đổi $c$ trên $X \times Y$ và có giá trị 0 ở bên ngoài.

::: proposition prop:szrl-rectangles (Một tổng gồm ít hình chữ nhật)
Cho $0 < \varepsilon \le 1$, và cho $G$ là một đồ thị có $n \ge 1$ đỉnh. Có $s \le \frac{1}{\varepsilon^2}$ số thực $c_1, \dots, c_s$ và các tập $X_1, Y_1, \dots, X_s, Y_s \subseteq V$ sao cho
$$ \Big\lvert e(X, Y) - \sum_{t=1}^s c_t \, \lvert X \cap X_t \rvert \, \lvert Y \cap Y_t \rvert \Big\rvert \le \varepsilon n^2 \quad \text{với mọi } X, Y \subseteq V . $$
:::

::: proof
Với một hàm thực $f$ trên $V \times V$, gọi $f(X, Y)$ là tổng các giá trị của nó trên $X \times Y$, và gọi $\lVert f \rVert^2$ là tổng của tất cả các $f(u, v)^2$. Đặt $f_0(u, v) = 1$ nếu $uv$ là một cạnh và bằng $0$ nếu không. Khi đó $\lVert f_0 \rVert^2 \le n^2$. Giả sử $\lvert f_t(X, Y) \rvert > \varepsilon n^2$ với hai tập $X$ và $Y$ nào đó. Gọi $c = \frac{f_t(X, Y)}{\lvert X \rvert \, \lvert Y \rvert}$ là trung bình của $f_t$ trên $X \times Y$, và gọi $f_{t+1}$ là $f_t$ trừ đi hình chữ nhật có giá trị $c$ trên $X \times Y$. Khi đó
$$ \lVert f_{t+1} \rVert^2 = \lVert f_t \rVert^2 - 2c \, f_t(X, Y) + c^2 \lvert X \rvert \, \lvert Y \rvert = \lVert f_t \rVert^2 - \frac{f_t(X, Y)^2}{\lvert X \rvert \, \lvert Y \rvert} < \lVert f_t \rVert^2 - \varepsilon^2 n^2 . $$
Vậy có không quá $\frac{1}{\varepsilon^2}$ bước. Cuối cùng, $\lvert f_s(X, Y) \rvert \le \varepsilon n^2$ với mọi $X$ và $Y$, và $f_0 - f_s$ là tổng của $s$ hình chữ nhật.
:::

@fig:szrl-weak cho thấy năm bước đầu tiên cho đồ thị ở phần mở đầu. Các hình chữ nhật chồng lên nhau.

::: figure fig:szrl-weak {fig=d7-szrl-weak width=1}
Đồ thị của @fig:szrl-opening và xấp xỉ của nó bằng năm hình chữ nhật. (a) Ma trận, với các đỉnh xếp theo nhóm. (b) Tổng của năm hình chữ nhật, giá trị càng lớn thì màu càng đậm. Trong mỗi bước, chương trình tìm một $\lvert f_t(X, Y) \rvert$ lớn bằng một phép tìm kiếm cải thiện lần lượt $X$ và $Y$. (c) Tổng $\lVert f_t \rVert^2 / n^2$ sau $t$ bước. Nó bắt đầu ở $0.472$, là mật độ của đồ thị.
:::

::: pitfall pit:szrl-weak-is-weak (Điều mà bổ đề yếu không nói)
Sai số $\varepsilon n^2$ là nhỏ so với cả ma trận, nhưng không nhỏ so với một khối đơn lẻ. Nếu $\mathcal{P}$ có $k > \frac{1}{\sqrt{\varepsilon}}$ phần thì một khối có khoảng $\frac{n^2}{k^2} < \varepsilon n^2$ ô, và bổ đề không cho biết gì về nó. Vậy các cặp phần không nhất thiết phải chính quy, và kế hoạch cho bổ đề xóa bỏ ở cuối @sec:szrl-regularity không dùng được.
:::

::: check chk:szrl-weak
1. Với $\varepsilon = \frac{1}{2}$, @thm:szrl-weak cho bao nhiêu phần và @prop:szrl-rectangles cho bao nhiêu hình chữ nhật?
2. Cho $\mathcal{P}$ là một phân hoạch $\varepsilon$-chính quy. Chứng minh rằng $\lvert e(X, Y) - e_{\mathcal{P}}(X, Y) \rvert \le 2 \varepsilon n^2$ với mọi $X, Y \subseteq V$.
3. Vì sao $e_{\mathcal{P}}(V, V) = e(V, V)$ với mỗi phân hoạch $\mathcal{P}$?
:::

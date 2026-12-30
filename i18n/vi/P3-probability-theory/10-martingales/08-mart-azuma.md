---
title: Bất đẳng thức Azuma-Hoeffding
source: content/P3-probability-theory/10-martingales/08-mart-azuma.md
source_hash: "7caacc05"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Hoeffding (P1, @thm:hoeffding) cho một đuôi Gauss đối với tổng của các số hạng độc lập bị chặn. Cùng cận đó, **bất đẳng thức Azuma-Hoeffding**, đúng cho một martingale có số gia bị chặn, và do đó đúng cho nhiều hàm của các biến độc lập không phải là tổng.

## Martingale có số gia bị chặn

::: proposition prop:mart-azuma (Bất đẳng thức Azuma-Hoeffding) {lean="none: chứng minh cần dạng có điều kiện của bổ đề Hoeffding, mà Mathlib không có và thư viện này chưa chứng minh"}
1. Cho $(M_n)$ là một martingale với $\lvert M_k - M_{k-1} \rvert \le c_k$ cho các hằng số $c_k$ và mọi $k \ge 1$. Khi đó với mỗi $s > 0$,
$$ \mathbb{P}(M_n - M_0 \ge s) \le \exp\Big(-\frac{s^2}{2 \sum_{k=1}^n c_k^2}\Big) , $$ {#eq:mart-azuma}
và cùng cận đó đúng cho $\mathbb{P}(M_n - M_0 \le -s)$.
2. Hiệu bị chặn: cho $\xi_1, \ldots, \xi_n$ là các biến ngẫu nhiên độc lập với giá trị trong các không gian đo được $E_1, \ldots, E_n$. Cho $f \colon E_1 \times \cdots \times E_n \to \mathbb{R}$ đo được, và giả sử $\lvert f(x) - f(x') \rvert \le c_k$ mỗi khi $x$ và $x'$ chỉ khác nhau ở tọa độ $k$. Khi đó $Z = f(\xi_1, \ldots, \xi_n)$ thỏa mãn @eq:mart-azuma với $Z - \mathbb{E}[Z]$ thay cho $M_n - M_0$.
:::

::: proof
1. Đặt $D_k = M_k - M_{k-1}$. Trước hết ta tìm một cận cho một bước. Với $\lvert x \rvert \le c$, viết $x$ dưới dạng tổ hợp lồi $\frac{c - x}{2c}(-c) + \frac{c + x}{2c} c$. Tính lồi của $e^{\theta x}$ cho
$$ e^{\theta x} \le \frac{c - x}{2c} e^{-\theta c} + \frac{c + x}{2c} e^{\theta c} . $$
Thay $x = D_k$ và $c = c_k$, rồi lấy $\mathbb{E}[\,\cdot \mid \mathcal{F}_{k-1}]$. Vì $\mathbb{E}[D_k \mid \mathcal{F}_{k-1}] = 0$, ta được $\mathbb{E}[e^{\theta D_k} \mid \mathcal{F}_{k-1}] \le \cosh(\theta c_k)$. So sánh hai chuỗi theo từng số hạng: $(2j)! \ge 2^j j!$, nên $\cosh y \le e^{y^2/2}$.

Bây giờ $M_n - M_0$ bị chặn bởi $\sum_k c_k$, nên mọi hàm mũ dưới đây đều bị chặn. Theo quy tắc lấy ra phần đã biết,
$$ \mathbb{E}\big[e^{\theta(M_n - M_0)}\big] = \mathbb{E}\big[e^{\theta(M_{n-1} - M_0)} \, \mathbb{E}[e^{\theta D_n} \mid \mathcal{F}_{n-1}]\big] \le e^{\theta^2 c_n^2 / 2} \, \mathbb{E}\big[e^{\theta(M_{n-1} - M_0)}\big] , $$
và bằng quy nạp, $\mathbb{E}[e^{\theta(M_n - M_0)}] \le e^{\theta^2 v / 2}$ với $v = \sum_k c_k^2$. Bất đẳng thức Markov cho $\mathbb{P}(M_n - M_0 \ge s) \le e^{-\theta s + \theta^2 v/2}$ với mỗi $\theta > 0$, và $\theta = s/v$ cho @eq:mart-azuma. Với đuôi dưới, áp dụng điều này cho $-M$.

2. Cố định một điểm $y$. Lần lượt đổi từng tọa độ của $x$ thành tọa độ tương ứng của $y$, ta được $\lvert f(x) - f(y) \rvert \le \sum_k c_k$ với mỗi $x$, nên $Z$ bị chặn. Đặt $\mathcal{F}_k = \sigma(\xi_1, \ldots, \xi_k)$ và $M_k = \mathbb{E}[Z \mid \mathcal{F}_k]$, một martingale theo phần 4 của @prop:mart-examples, với $M_0 = \mathbb{E}[Z]$ và $M_n = Z$. Phân phối đồng thời của $(\xi_1, \ldots, \xi_n)$ là tích của các phân phối $\mu_j$ của các $\xi_j$ (@prop:indep-product-law). Vậy theo định lý Fubini (N6, @thm:fub-fubini), $M_k = g_k(\xi_1, \ldots, \xi_k)$ với
$$ g_k(x_1, \ldots, x_k) = \int f(x_1, \ldots, x_k, y_{k+1}, \ldots, y_n) \, \mu_{k+1}(dy_{k+1}) \cdots \mu_n(dy_n) . $$
Tương tự, $M_{k-1} = \int g_k(\xi_1, \ldots, \xi_{k-1}, y) \, \mu_k(dy)$. Hai giá trị của $g_k$ tại hai điểm chỉ khác nhau ở tọa độ $k$ sai khác nhau nhiều nhất $c_k$, nên $\lvert M_k - M_{k-1} \rvert \le c_k$. Phần 1 kết thúc chứng minh.
:::

Với tổng các biến độc lập, phần 1 chính là P1, @thm:hoeffding cho các khoảng giá trị có độ dài $2c_k$. Nếu mỗi $D_k$ nằm trong một khoảng có độ dài $c_k$ với hai đầu mút $\mathcal{F}_{k-1}$-đo được, bổ đề Hoeffding (P1, @lem:lln-hoeffding-lemma) cải thiện cận thành $\exp(-2s^2 / \sum_k c_k^2)$ (@exr:mart-mcdiarmid).

## Các hộp rỗng

Ném $m$ bi một cách độc lập vào $n$ hộp, mỗi bi có phân phối đều trên các hộp, và cho $Z$ là số hộp rỗng. Khi đó $\mathbb{E}[Z] = n(1 - \frac1n)^m$. Các hộp rỗng phụ thuộc lẫn nhau, nhưng $Z$ là một hàm của các hộp $\xi_1, \ldots, \xi_m$ chứa các bi, và việc di chuyển một bi làm $Z$ thay đổi nhiều nhất $1$. Phần 2 với $c_k = 1$ cho
$$ \mathbb{P}(Z - \mathbb{E}[Z] \ge s) \le e^{-s^2/(2m)} . $$
Hàm Go `EmptyBins` ném $100$ bi vào $100$ hộp, lặp lại $100\,000$ lần với hạt giống $6$. Ở đây $\mathbb{E}[Z] = 36.6032$, trung bình mẫu là $36.6002$, và độ lệch chuẩn mẫu là $3.1221$.

| $s$ | $2$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(Z - \mathbb{E}[Z] \ge s)$, mô phỏng | $0.26987$ | $0.10633$ | $0.02899$ | $0.00560$ | $0.00080$ |
| $e^{-s^2/200}$ | $0.9802$ | $0.9231$ | $0.8353$ | $0.7261$ | $0.6065$ |

Cận này có dạng Gauss nhưng sai thang đo: phần lớn các bi không làm thay đổi $Z$ khi chúng di chuyển, và độ lệch chuẩn là $3.1$ chứ không phải $10$. @fig:mart-azuma so sánh cận này với một bước ngẫu nhiên công bằng, nơi nó chặt theo thang mũ, và với các hộp rỗng.

::: figure fig:mart-azuma {fig=p3-mart-azuma width=1.0 panels=2}
Cận Azuma-Hoeffding $e^{-s^2/200}$ cho $n = 100$ số gia bị chặn bởi $1$, trên thang lôgarit. (a) Đuôi chính xác $\mathbb{P}(S_{100} \ge s)$ của bước ngẫu nhiên công bằng (các chấm): nó giảm với tốc độ của cận. (b) Đuôi của số $Z$ các hộp rỗng khi ném $100$ bi vào $100$ hộp, từ $20\,000$ lần ném với hạt giống numpy $12$ (các chấm). Cận vẫn đúng nhưng còn xa thực tế, vì $Z$ có độ lệch chuẩn $3.1$.
:::

## Ứng dụng tổ hợp

::: example ex:mart-chromatic (Sắc số của một đồ thị ngẫu nhiên)
Cho $G$ là đồ thị ngẫu nhiên $G(n, p)$ trên các đỉnh $1, \ldots, n$, và cho $\chi(G)$ là sắc số của nó. Đây là số màu nhỏ nhất trong một cách tô màu không có cạnh nào nối hai đỉnh cùng màu. Với $k = 2, \ldots, n$, cho $\xi_k$ là vectơ các cạnh giữa $k$ và các đỉnh $1, \ldots, k - 1$. Các vectơ này độc lập, và chúng xác định $G$. Thay đổi các cạnh tại một đỉnh $k$ làm $\chi$ thay đổi nhiều nhất $1$: hãy cho $k$ một màu mới của riêng nó. Phần 2 của @prop:mart-azuma với $n - 1$ tọa độ và $c_k = 1$ cho
$$ \mathbb{P}\big(\lvert \chi(G) - \mathbb{E}[\chi(G)] \rvert \ge \lambda \sqrt{n - 1}\big) \le 2 e^{-\lambda^2/2} . $$
Không ai biết chính xác $\mathbb{E}[\chi(G)]$, nhưng với xác suất cao, $\chi(G)$ cách giá trị đó không quá vài lần $\sqrt{n}$ [@shamirspencer1987]. Với $p = \frac12$, giá trị trung bình tăng như $n / (2 \log_2 n)$ [@alon2016, Chapter 7].
:::

Tương tự, độ dài $L_n$ của một dãy con chung dài nhất của hai từ ngẫu nhiên có độ dài $n$ cách giá trị trung bình của nó không quá $O(\sqrt n)$ với xác suất cao (@exr:mart-azuma-lcs). Giới hạn của $\mathbb{E}[L_n]/n$ tồn tại [@chvatalsankoff1975], nhưng giá trị của nó chưa được biết.

::: check chk:mart-azuma
1. Một bước ngẫu nhiên công bằng có $\lvert S_k - S_{k-1} \rvert = 1$. @eq:mart-azuma cho gì đối với $\mathbb{P}(S_{100} \ge 30)$?
2. Với các hộp rỗng, vì sao việc di chuyển một bi làm $Z$ thay đổi nhiều nhất $1$?
3. Số độc lập của một đồ thị là kích thước lớn nhất của một tập đỉnh không có cạnh nào giữa chúng. Chứng minh rằng nó cũng thay đổi nhiều nhất $1$ khi các cạnh tại một đỉnh thay đổi.
:::

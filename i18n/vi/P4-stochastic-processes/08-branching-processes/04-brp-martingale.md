---
title: Giới hạn martingale
source: content/P4-stochastic-processes/08-branching-processes/04-brp-martingale.md
source_hash: "d8bd5a9a"
translator: agent
reviewed_by: ""
---

Một dòng trên tới hạn sống sót thì tiến ra vô cùng. Kích thước của nó tại thời điểm $n$ có cỡ $m^n$ không? Cho $1 < m < \infty$. Theo @prop:mconv-branching, các tỉ số $W_n = Z_n / m^n$ là một martingale không âm, nên chúng hội tụ hầu chắc chắn tới một giới hạn $W$ với $\mathbb{E}[W] \le 1$. Nếu giới hạn dương thì kích thước là $Z_n \approx W m^n$. Còn lại một thừa số ngẫu nhiên từ các thế hệ đầu, và mọi sự tăng trưởng về sau đều đều đặn.

@fig:brp-martingale cho thấy điều này với phân phối Lotka. Nếu $\sigma^2 < \infty$ thì $\mathbb{E}[W] = 1$ và $\operatorname{Var}(W) = \sigma^2/(m(m - 1))$ (@exr:mconv-branching-l2). Với phân phối Lotka, phương sai là $15.3$. Một dòng sống sót với xác suất $0.1203$, nên khi biết dòng sống sót, trung bình của $W$ là $1/0.1203 = 8.31$. Tính trung bình, một dòng họ sống sót lớn hơn $m^n$ tám lần.

::: figure fig:brp-martingale {fig=p4-brp-martingale width=1.0}
Các tỉ số $W_n = Z_n / m^n$ với 60 dòng mô phỏng theo phân phối Lotka. Các dòng còn sống sau 60 thế hệ được tô màu, các dòng khác màu xám. Lúc đầu các quỹ đạo có màu dao động mạnh. Sau thế hệ 40, mỗi quỹ đạo gần như nằm ngang, ở độ cao riêng của nó.
:::

Với một họ phân phối, ta biết chính xác phân phối của $W$.

::: example ex:brp-geometric-limit (Giới hạn với số con có phân phối hình học)
Cho $p_k = (1 - r) r^k$ với $k \ge 0$, trong đó $\frac12 < r < 1$. Trung bình là $m = \frac{r}{1 - r} > 1$, và $f(s) = \frac{1}{1 + m (1 - s)}$. Như trong @ex:brp-geometric, ta nhìn vào một chia cho $1 - f$. Ở đây $\frac{1}{1 - f(s)} = 1 + \frac{1}{m (1 - s)}$, và $n$ bước như vậy cho
$$ \frac{1}{1 - f_n(s)} = 1 + \frac1m + \cdots + \frac{1}{m^{n-1}} + \frac{1}{m^n (1 - s)} . $$
Với $s = 0$ và $n \to \infty$, vế phải tiến tới $\frac{m}{m - 1}$. Vậy dòng sống sót với xác suất $a = 1 - q = \frac{m - 1}{m}$, và $q = \frac1m$.

Bây giờ lấy $u > 0$ và $s = e^{-u/m^n}$, sao cho $f_n(s) = \mathbb{E}[e^{-u W_n}]$. Khi đó $m^n (1 - s) \to u$, và $W_n \to W$ cho
$$ \mathbb{E}[e^{-uW}] = 1 - \frac{1}{1/a + 1/u} = q + (1 - q) \, \frac{a}{a + u} . $$
Phân số cuối thuộc về phân phối mũ với trung bình $\frac1a$. Các trung bình này xác định phân phối, theo lập luận với các đa thức cho @prop:brp-yaglom. Vậy $W = 0$ với xác suất $q$, và khi biết dòng sống sót, $W$ có phân phối mũ với trung bình $\frac{m}{m - 1}$. Với $m = 2$, một nửa số dòng tuyệt chủng, và một dòng sống sót có kích thước khoảng $2^n$ nhân với một biến mũ có trung bình 2. Quá trình Yule của Chương 6 có một giới hạn cùng loại trong thời gian liên tục (@prop:ctq-yule).
:::

Nhưng với các phân phối khác, giới hạn có thể bằng $0$ trên biến cố sống sót. Khi đó $m^n$ là thước đo sai cho kích thước. Định lý của mục này nói chính xác khi nào điều đó xảy ra. Điều kiện của nó mạnh hơn một chút so với trung bình hữu hạn.

::: theorem thm:brp-kesten-stigum (Định lý Kesten-Stigum) {lean="none: định lý Kesten-Stigum không có trong Mathlib và cần phương pháp xương sống"}
Cho $1 < m < \infty$, và cho $\log^+ x = \max(\log x, 0)$ với $\log^+ 0 = 0$.

1. Nếu $\mathbb{E}[\xi \log^+ \xi] < \infty$ thì $\mathbb{E}[W] = 1$, và hầu chắc chắn $W > 0$ nếu dòng sống sót.
2. Nếu $\mathbb{E}[\xi \log^+ \xi] = \infty$ thì $W = 0$ hầu chắc chắn.
:::

Kesten và Stigum công bố **định lý Kesten-Stigum** vào năm 1966 [@kestenstigum1966]. Ta theo chứng minh của Lyons, Pemantle và Peres [@lyonspemantleperes1995], chứng minh này nhìn dòng theo một cách thứ hai: từ góc nhìn của một thành viên ngẫu nhiên của một thế hệ muộn. Một thành viên như vậy có nhiều khả năng xuất thân từ một gia đình lớn hơn.

::: definition def:brp-size-biased (Phân phối thiên lệch theo kích thước)
Cho $0 < m < \infty$. Ta gọi phân phối sau là **phân phối thiên lệch theo kích thước** của phân phối số con $(p_k)$:
$$ \hat p_k = \frac{k p_k}{m} , \qquad k = 1, 2, \ldots $$
:::

::: lean def:brp-size-biased
:::

Với phân phối Lotka, $\hat p_1 = 0.184$ và $\hat p_2 = 0.222$. Trung bình của phân phối thiên lệch theo kích thước là $\mathbb{E}[\xi^2]/m = 3.37$. Vậy nếu bạn chọn ngẫu nhiên một người con trai trong tất cả các con trai, thì cha của anh ta có trung bình $3.37$ con trai, chứ không phải $1.15$.

## Cây có xương sống

Vẽ một dòng thành một cây, như trong @fig:brp-opening, và sắp thứ tự các con của mỗi cá thể. Gọi $\mathbb{P}$ là phân phối của cây này, và $\mathcal{F}_n$ là σ-đại số của các thế hệ đến $n$. Bây giờ ta dựng một cây ngẫu nhiên thứ hai với một đường đi được đánh dấu, gọi là xương sống (@fig:brp-spine).

1. Cá thể gốc $v_0$ nằm trên xương sống.
2. Số con của mỗi cá thể $v_j$ trên xương sống có phân phối thiên lệch theo kích thước. Một trong các con, được chọn đều, là cá thể kế tiếp $v_{j+1}$ của xương sống.
3. Với mọi cá thể khác, số con có phân phối $(p_k)$. Mọi lựa chọn này đều độc lập.

Vì $\hat p_0 = 0$ nên xương sống không bao giờ kết thúc. Gọi $\mathbb{Q}$ là phân phối của cây thứ hai khi ta quên đi đường nào đã được đánh dấu.

::: figure fig:brp-spine {fig=p4-brp-spine width=0.85}
Một cây có xương sống, đến thế hệ 4. Xương sống $v_0, v_1, \ldots, v_4$ được tô màu. Các cá thể $v_0, \ldots, v_3$ có số con theo $\hat p$, và các cây con màu xám treo trên xương sống là các cây phân nhánh thông thường.
:::

::: lemma lem:brp-spine (Phép đổi phân phối) {lean="none: chứng minh cần cây Galton-Watson và một phép đổi độ đo trên cây đó, mà Mathlib không có"}
Với mỗi $n$, $\mathbb{Q}(A) = \mathbb{E}[W_n ; A]$ với $A \in \mathcal{F}_n$. Hơn nữa
$$ \mathbb{E}[W] = \mathbb{Q}\big( \liminf_n W_n < \infty \big) . $$
:::

::: proof
*Hàm mật độ.* Cho $t$ là một cây hữu hạn có nhiều nhất $n$ thế hệ sau cá thể gốc, và cho $c(v)$ là số con của $v$. Xác suất để $n$ thế hệ đầu trùng với $t$ là $\mathbb{P}(t) = \prod_v p_{c(v)}$, với tích lấy trên các cá thể $v$ ở các thế hệ trước $n$. Với cây thứ hai, ta cố định thêm điểm cuối $v_n$ của xương sống, một thành viên của thế hệ $n$ của $t$. Điều này cố định $v_0, \ldots, v_n$. Xác suất của $t$ cùng xương sống này là
$$ \prod_{j=0}^{n-1} \hat p_{c(v_j)} \frac{1}{c(v_j)} \prod_{v \ne v_0, \ldots, v_{n-1}} p_{c(v)} = m^{-n} \, \mathbb{P}(t) , $$
vì $\hat p_k / k = p_k / m$. Có $Z_n(t)$ cách chọn $v_n$, nên $\mathbb{Q}(t) = Z_n(t) \, m^{-n} \, \mathbb{P}(t)$. Có đếm được các cây như vậy, và mỗi biến cố trong $\mathcal{F}_n$ là một hợp của chúng.

*Sự hội tụ dưới $\mathbb{Q}$.* Theo phần thứ nhất, $W_n > 0$ hầu chắc chắn dưới $\mathbb{Q}$. Với $A \in \mathcal{F}_n$,
$$ \mathbb{E}_{\mathbb{Q}}[1/W_{n+1} ; A] = \mathbb{P}(A \cap \{Z_{n+1} > 0\}) \le \mathbb{P}(A \cap \{Z_n > 0\}) = \mathbb{E}_{\mathbb{Q}}[1/W_n ; A] . $$
Vậy $1/W_n$ là một martingale trên không âm dưới $\mathbb{Q}$, và nó hội tụ (@prop:mconv-supermartingale). Do đó $W_n$ hội tụ trong $(0, \infty]$, và $\liminf_n W_n < \infty$ cũng là $\sup_n W_n < \infty$, sai khác một tập có độ đo không của $\mathbb{Q}$.

*Trung bình.* Cho $K > 0$ và $B_n = \{W_j \le K \text{ với } j \le n\} \in \mathcal{F}_n$. Khi đó $\mathbb{E}[W_n ; B_n] = \mathbb{Q}(B_n)$. Các biến $W_n \mathbf{1}_{B_n}$ bị chặn bởi $K$. Dưới $\mathbb{P}$ chúng hội tụ tới $W \mathbf{1}_{B}$ với $B = \{\sup_j W_j \le K\}$. Vậy $\mathbb{E}[W ; \sup_j W_j \le K] = \mathbb{Q}(\sup_j W_j \le K)$. Cho $K \to \infty$. Dưới $\mathbb{P}$ cận trên đúng hữu hạn hầu chắc chắn, và vế trái tiến tới $\mathbb{E}[W]$.
:::

Phần thứ nhất có một ứng dụng riêng. Lấy $A = \{Z_n > 0\}$ và biến $1/W_n$: ta được $\mathbb{P}(Z_n > 0) = \mathbb{E}_{\mathbb{Q}}[1/W_n] = m^n \, \mathbb{E}_{\mathbb{Q}}[1/Z_n]$, với mọi $m \in (0, \infty)$. Với một trung bình cho trước, các dòng sống sót thường xuyên hơn nếu cây có xương sống tăng chậm.

Vậy câu hỏi “$W = 0$ dưới $\mathbb{P}$ không?” trở thành câu hỏi “$W_n$ có không bị chặn dưới $\mathbb{Q}$ không?”. Dưới $\mathbb{Q}$ ta có thể thấy câu trả lời: các gia đình lớn dọc theo xương sống quyết định.

::: proof (Chứng minh @thm:brp-kesten-stigum)
Gọi $X_j$ là số con của $v_{j-1}$. Dưới $\mathbb{Q}$, các $X_1, X_2, \ldots$ độc lập cùng phân phối với phân phối $\hat p$, và
$$ \mathbb{E}_{\mathbb{Q}}[\log X_1] = \sum_{k \ge 1} \frac{k p_k}{m} \log k = \frac1m \, \mathbb{E}[\xi \log^+ \xi] . $$
Với $c > 0$, công thức đuôi (@prop:tail-formula), áp dụng cho phần nguyên của $(\log X_1)/c$, cho thấy $\sum_n \mathbb{Q}(\log X_n > cn)$ hữu hạn nếu trung bình này hữu hạn, và vô hạn nếu không. Theo hai bổ đề của Borel và Cantelli, khi đó hầu chắc chắn $\log X_n > cn$ chỉ xảy ra với hữu hạn $n$, hoặc với vô số giá trị, tương ứng.

*Phần 2.* Trung bình vô hạn. Thế hệ $n$ chứa mọi con của $v_{n-1}$, nên $W_n \ge X_n / m^n$. Với mỗi $c$ có vô hạn $n$ với $X_n > e^{cn}$, và với $c > \log m$ điều này cho $\sup_n W_n = \infty$ hầu chắc chắn dưới $\mathbb{Q}$. Bổ đề cho $\mathbb{E}[W] = 0$.

*Phần 1.* Trung bình hữu hạn. Thế hệ $n$ gồm $v_n$ và con cháu của $X_j - 1$ anh em của $v_j$, với $j = 1, \ldots, n$. Một người anh em của $v_j$ khởi đầu một dòng thông thường, với trung bình $m^{n - j}$ con cháu ở thế hệ $n$. Vậy, khi biết mọi $X_j$,
$$ \mathbb{E}_{\mathbb{Q}}[W_n \mid X_1, X_2, \ldots] = m^{-n} + \sum_{j=1}^{n} (X_j - 1) \, m^{-j} \le B = 1 + \sum_{j=1}^{\infty} X_j \, m^{-j} . $$
Lấy $0 < c < \log m$. Hầu chắc chắn $X_j \le e^{cj}$ với mọi $j$ đủ lớn, nên $B < \infty$. Với $b > 0$, bổ đề Fatou cho $\mathbb{E}_{\mathbb{Q}}[\liminf_n W_n ; B \le b] \le b$. Vậy $\liminf_n W_n < \infty$ hầu chắc chắn trên $\{B \le b\}$ với mỗi $b$, và do đó hầu chắc chắn. Bổ đề cho $\mathbb{E}[W] = 1$.

*Dương trên biến cố sống sót.* Đặt $r = \mathbb{P}(W = 0)$. Theo @eq:brp-property với $j = 1$, khi biết $Z_1 = k$, giới hạn $W$ bằng $\frac1m$ nhân với tổng của $k$ bản sao độc lập của $W$. Nó bằng $0$ đúng khi mọi bản sao bằng $0$, nên $r = \sum_k p_k r^k = f(r)$. Vì $m > 1$ nên có một $p_k$ với $k \ge 2$ là dương, $f$ lồi ngặt, và $f(s) = s$ có nhiều nhất hai nghiệm $q$ và $1$ trong $[0, 1]$. Trong phần 1, $\mathbb{E}[W] = 1$ loại trừ $r = 1$. Vậy $r = q$. Sự tuyệt chủng kéo theo $W = 0$ và có cùng xác suất $q$, nên hai biến cố bằng nhau sai khác một tập có độ đo không.
:::

::: example ex:brp-log-heavy (Trung bình hữu hạn là chưa đủ)
Cho $p_k = \frac{C}{k^2 (\log k)^2}$ với $k \ge 3$, và $p_0 = 1 - \sum_{k \ge 3} p_k$, với một hằng số $C > 0$. Trung bình là $C \sum_{k \ge 3} \frac{1}{k (\log k)^2} < \infty$, và nó lớn hơn 1 với một $C$ thích hợp, vì $k p_k \ge 3 p_k$ cho phép $p_0 = \frac12$ và $m \ge \frac32$. Nhưng $\mathbb{E}[\xi \log^+ \xi] = C \sum_{k \ge 3} \frac{1}{k \log k} = \infty$. Vậy $Z_n / m^n \to 0$ ngay cả trên biến cố sống sót. Trung bình $m^n$ đến từ những gia đình khổng lồ. Chúng hiếm đến mức một dòng đơn lẻ không gặp chúng đủ thường xuyên.
:::

Khi đó kích thước nhỏ hơn $m^n$, nhưng không nhỏ hơn một thừa số mũ: trên biến cố sống sót, $\frac1n \log Z_n \to \log m$ trong mọi trường hợp với $1 < m < \infty$ (@exr:brp-growth-rate).

::: check chk:brp-martingale
1. Cho $p_0 = \frac14$ và $p_2 = \frac34$. Hãy tìm $\hat p$, và mô tả cây dưới $\mathbb{Q}$.
2. Trong chứng minh phần 1, ta dùng $m > 1$ ở đâu?
3. @lem:brp-spine và chứng minh của nó đúng với mọi $m \in (0, \infty)$. Bổ đề nói gì với $m = 1$? Hãy so sánh với @thm:brp-criticality.
:::

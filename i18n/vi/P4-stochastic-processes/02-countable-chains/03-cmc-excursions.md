---
title: Các chuyến đi
source: content/P4-stochastic-processes/02-countable-chains/03-cmc-excursions.md
source_hash: "528687f6"
translator: agent
reviewed_by: ""
---

Một xích hồi quy xuất phát tại $x$ quay lại $x$ hết lần này đến lần khác. Các lần quay lại cắt quỹ đạo thành từng mảnh, mỗi mảnh bắt đầu tại $x$ và kết thúc một bước trước lần thăm $x$ kế tiếp. Theo tính Markov mạnh, mỗi mảnh quên các mảnh trước nó. Vậy các mảnh độc lập và có cùng phân phối, và các định lý giới hạn cho tổng các biến độc lập áp dụng được cho chúng. Đây là công cụ của chương. Chương 7 dùng lại nó cho các quá trình đổi mới.

::: definition def:cmc-excursion (Chuyến đi của xích)
Cho $x$ là một trạng thái hồi quy của một xích trên $S$, và cho $0 = \tau_x^{(0)} < \tau_x^{(1)} < \cdots$ là các thời điểm thăm $x$ dưới $\mathbb{P}_x$ (@def:cmc-return-time). Với $k \ge 1$, **chuyến đi của xích** thứ $k$ từ $x$ là dãy hữu hạn
$$ E_k = \big(X_{\tau_x^{(k-1)}}, X_{\tau_x^{(k-1)} + 1}, \ldots, X_{\tau_x^{(k)} - 1}\big) , $$ {#eq:cmc-excursion}
và $L_k = \tau_x^{(k)} - \tau_x^{(k-1)}$ là độ dài của nó.
:::

::: lean def:cmc-excursion
:::

Mỗi chuyến đi bắt đầu tại $x$ và không thăm lại $x$. Nó nhận giá trị trong tập $W$ các dãy hữu hạn trạng thái, một tập đếm được. Vậy mỗi $E_k$ là một phần tử ngẫu nhiên của một tập đếm được, và phân phối của nó là một danh sách các xác suất. Vì $x$ hồi quy, mọi thời điểm $\tau_x^{(k)}$ đều hữu hạn với xác suất $1$ (@prop:markov-returns-geometric), nên mọi chuyến đi đều được xác định. @fig:cmc-excursions cắt một quỹ đạo của bước ngẫu nhiên phản xạ thành các chuyến đi của nó từ $0$.

::: figure fig:cmc-excursions {fig=p4-cmc-excursions width=1.0 panels=2}
Bước ngẫu nhiên phản xạ với $p = 0.4$ xuất phát từ $0$, từ hạt giống numpy $3$. (a) $120$ bước đầu tiên, với các chuyến đi từ $0$ được tô bóng lần lượt. Một chuyến đi độ dài $1$ là một bước từ $0$ sang $0$. (b) Tần suất các độ dài của $20\,000$ chuyến đi đầu tiên của một quỹ đạo (các cột), so với phân phối của độ dài (các chấm). Hai bên chênh nhau nhiều nhất $0.01$.
:::

::: proposition prop:cmc-excursions-iid (Các chuyến đi độc lập cùng phân phối) {lean="none: chứng minh cần tính Markov mạnh cho xích, mà Mathlib không có"}
Cho $x$ là một trạng thái hồi quy. Dưới $\mathbb{P}_x$, các chuyến đi $E_1, E_2, \ldots$ từ $x$ độc lập, và chúng đều có phân phối của $E_1$. Nói riêng, các độ dài $L_1, L_2, \ldots$ là i.i.d. với phân phối của $\tau_x^+$.
:::

::: proof
Viết $T_k = \tau_x^{(k)}$. Mỗi $T_k$ là một thời điểm dừng, vì biến cố $\{T_k = n\}$ được quyết định bởi số lần thăm $x$ trong số $X_1, \ldots, X_n$. Cố định $k \ge 1$ và các dãy hữu hạn $w_1, \ldots, w_{k+1}$ trong $W$. Các chuyến đi $E_1, \ldots, E_k$ là hàm của $X_0, \ldots, X_{T_k}$, nên biến cố $A = \{E_1 = w_1, \ldots, E_k = w_k\}$ thuộc $\mathcal{F}_{T_k}$. Chuyến đi $E_{k+1}$ là chuyến đi đầu tiên của quỹ đạo $X \circ \theta_{T_k}$, tức là $E_{k+1} = E_1 \circ \theta_{T_k}$. Trên $\{T_k < \infty\}$ ta có $X_{T_k} = x$. Tính Markov mạnh (@thm:mkv-strong-markov) với $F = \mathbf{1}_{\{E_1 = w_{k+1}\}}$ cho
$$ \mathbb{P}_x(A \cap \{E_{k+1} = w_{k+1}\}) = \mathbb{P}_x(A) \, \mathbb{P}_x(E_1 = w_{k+1}) , $$
vì $T_k < \infty$ hầu chắc chắn. Quy nạp theo $k$ cho
$$ \mathbb{P}_x(E_1 = w_1, \ldots, E_k = w_k) = \prod_{j=1}^{k} \mathbb{P}_x(E_1 = w_j) $$
với mọi $k$ và mọi $w_j$. Đây chính là tính độc lập của $E_1, \ldots, E_k$, với phân phối chung là phân phối của $E_1$. Độ dài $L_k$ là một hàm của $E_k$, và $L_1 = \tau_x^+$.
:::

::: example ex:cmc-rain-excursions (Các chuyến đi từ một ngày mưa)
Trong xích mưa @eq:cmc-rain-chain, một chuyến đi từ trạng thái mưa có độ dài $1$ khi ngày hôm sau là ngày mưa, với xác suất $1 - b$. Trong trường hợp còn lại, nó là một ngày mưa theo sau bởi một đợt khô, mà độ dài có phân phối hình học với kỳ vọng $1/a$. Vậy
$$ m_{\text{mưa}} = \mathbb{E}_{\text{mưa}}[\tau_{\text{mưa}}^+] = (1 - b) + b \Big(1 + \frac1a\Big) = 1 + \frac{b}{a} = \frac{1343}{269} \approx 4.993 . $$
Số này bằng $1/\pi(1)$, theo @eq:cmc-rain-wet. Bản ghi có $506$ cặp ngày mưa liên tiếp trong cùng một mùa đông. Khoảng cách bằng $1$ ngày ở $265$ cặp trong số đó, một tỉ lệ $0.524$ so với $1 - b = 0.5$. Khoảng cách trung bình là $4.42$ ngày. Cũng như với các đợt khô của @ex:cmc-rain-spells, các khoảng cách vắt qua cuối một mùa đông bị mất, và đó là những khoảng cách dài.
:::

Với bước ngẫu nhiên phản xạ @eq:cmc-reflected-walk, một chuyến đi từ $0$ có độ dài $1$ khi bước ngẫu nhiên đứng yên tại $0$, với xác suất $1 - p$. Trong trường hợp còn lại, nó bước sang $1$, và độ dài của nó bằng $1$ cộng thời gian bước ngẫu nhiên cần để đi xuống từ $1$ về $0$. Khi $p < \frac12$, thời gian này có kỳ vọng $1/(1 - 2p)$, theo đẳng thức Wald (@thm:mart-wald) áp dụng cho bước ngẫu nhiên trên $\mathbb{Z}$ với các bước $\pm 1$. Đẳng thức Wald cần thời gian này có kỳ vọng hữu hạn, và @exr:cmc-descent chứng minh điều đó. Vậy
$$ m_0 = (1 - p) + p \Big(1 + \frac{1}{1 - 2p}\Big) = \frac{1 - p}{1 - 2p} , $$ {#eq:cmc-reflected-m0}
và số này bằng $3$ khi $p = 0.4$.

::: pitfall pit:cmc-first-excursion (Mảnh đầu tiên của một quỹ đạo xuất phát từ trạng thái khác)
Cho xích là tối giản và hồi quy. Dưới $\mathbb{P}_\mu$ với $\mu \ne \delta_x$, phần quỹ đạo trước lần thăm $x$ đầu tiên không phải là một chuyến đi từ $x$, và phân phối của nó khác phân phối của $E_1$. Các mảnh sau lần thăm đó là các chuyến đi i.i.d. từ $x$, theo tính Markov mạnh tại $\tau_x$, và chúng độc lập với mảnh đầu tiên. Các định lý giới hạn cho các mảnh phải xử lý riêng mảnh đầu tiên. Trong chứng minh của @thm:cmc-ergodic, độ dài của mảnh này hữu hạn, nên nó không làm thay đổi giới hạn nào của một trung bình.
:::

Ứng dụng đầu tiên của @prop:cmc-excursions-iid là đếm các lần thăm. Cho $V_x(n) = \sum_{k=0}^{n-1} \mathbf{1}_{\{X_k = x\}}$ là số lần thăm $x$ trước thời điểm $n$. Dưới $\mathbb{P}_x$, các thời điểm $\tau_x^{(k)} = L_1 + \cdots + L_k$ là tổng của các độ dài i.i.d. với kỳ vọng $m_x$ trong $[1, \infty]$. Theo luật mạnh cho các biến i.i.d. có kỳ vọng hữu hạn (@prop:slaw-iid-truncation), hoặc theo @prop:slaw-infinite-mean khi $m_x = \infty$, ta có $\tau_x^{(k)} / k \to m_x$ hầu chắc chắn. Các lần thăm trước thời điểm $n$ là các lần thăm tại các thời điểm $\tau_x^{(k)} < n$, nên $\tau_x^{(V_x(n) - 1)} < n \le \tau_x^{(V_x(n))}$. Chia cho $V_x(n)$, đại lượng tiến ra vô cùng, và cho $n \to \infty$. Khi đó
$$ \frac{V_x(n)}{n} \to \frac{1}{m_x} \quad \mathbb{P}_x\text{-hầu chắc chắn} , $$ {#eq:cmc-visit-fraction}
với $1/\infty = 0$. Vậy một trạng thái hồi quy được thăm trong một tỉ lệ thời gian dương khi và chỉ khi thời gian quay lại trung bình của nó hữu hạn.

::: check chk:cmc-excursions
1. Với xích mưa, hãy tìm phân phối của độ dài một chuyến đi từ trạng thái khô, và kiểm tra rằng kỳ vọng của nó là $1/\pi(0) = 1343/1074$.
2. Dãy các độ dài của các đợt khô của xích mưa có i.i.d. không? Chúng là một phần của những chuyến đi nào?
3. Vì sao chứng minh của @prop:cmc-excursions-iid cần $x$ là hồi quy?
:::

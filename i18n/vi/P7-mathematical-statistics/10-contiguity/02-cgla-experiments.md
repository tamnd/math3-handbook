---
title: "Thí nghiệm và tính liền kề"
source: content/P7-mathematical-statistics/10-contiguity/02-cgla-experiments.md
source_hash: "ec2d836a"
translator: agent
reviewed_by: ""
---

Khi nào một xác suất nhỏ dưới một phân phối vẫn nhỏ dưới một phân phối khác, nếu cả hai phân phối thay đổi theo cỡ mẫu?

## Tỉ số hợp lý

::: definition def:cgla-experiment (Thí nghiệm)
Một **thí nghiệm thống kê** (statistical experiment) là một họ $(P_h : h \in H)$ các phân phối trên cùng một không gian đo được $(\mathcal{X}, \mathcal{A})$. Tập $H$ là tập tham số.
:::

Đây là một mô hình thống kê với một câu hỏi mới: dữ liệu có thể phân biệt các tham số tốt đến mức nào? Chẳng hạn, $n$ giá trị từ $N(\theta, 1)$ cho biết về $\theta$ cũng nhiều như một giá trị từ $N(\theta, \frac1n)$, tức là trung bình của chúng.

Cho $P$ và $Q$ là hai phân phối có các mật độ $p$ và $q$ đối với một độ đo σ-hữu hạn $\mu$. Ta luôn có thể lấy $\mu = P + Q$. *Tỉ số hợp lý* là
$$ \frac{dQ}{dP} = \frac qp \qquad \text{tại nơi } p > 0 . $$
Tập $\{p = 0\}$ có xác suất $0$ dưới $P$. Ta chỉ dùng $dQ/dP$ dưới $P$, khi đó tỉ số này hữu hạn với xác suất $1$. Với mỗi hàm đo được $f \ge 0$,
$$ E_Q f = E_P \Big[ f \, \frac{dQ}{dP} \Big] + E_Q \big[ f \, \mathbf{1} \{ p = 0 \} \big] . $$ {#eq:cgla-split}
Số hạng thứ nhất ứng với phần của $Q$ có mật độ đối với $P$. Với $f = 1$, ta được
$$ E_P \frac{dQ}{dP} = 1 - Q(p = 0) \le 1 . $$ {#eq:cgla-mean-ratio}

## Tính liền kề

Với mỗi $n$, cho $P_n$ và $Q_n$ là các phân phối trên một không gian đo được có thể thay đổi theo $n$, chẳng hạn các phân phối của một mẫu cỡ $n$ dưới hai tham số.

::: definition def:cgla-contiguous (Các phân phối liền kề)
Dãy $Q_n$ được gọi là **liền kề** (contiguous) với dãy $P_n$ nếu, với mọi dãy tập đo được $A_n$, điều kiện $P_n(A_n) \to 0$ kéo theo $Q_n(A_n) \to 0$. Nếu $P_n$ cũng liền kề với $Q_n$ thì hai dãy được gọi là *liền kề lẫn nhau*.
:::

Đối với hai phân phối cố định, điều này nói rằng $P(A) = 0$ kéo theo $Q(A) = 0$. Vậy tính liền kề là tính liên tục tuyệt đối dành cho các giới hạn.

::: lemma lem:cgla-epsilon (Các xác suất nhỏ) {lean="none: không có trong Mathlib"}
Dãy $Q_n$ liền kề với $P_n$ khi và chỉ khi với mọi $\varepsilon > 0$ tồn tại $\delta > 0$ và $n_0$ sao cho $P_n(A) < \delta$ kéo theo $Q_n(A) < \varepsilon$, với mọi $n \ge n_0$ và mọi tập đo được $A$.
:::

::: proof
Điều kiện thứ hai kéo theo điều kiện thứ nhất. Bây giờ giả sử điều kiện thứ hai sai với một $\varepsilon$ nào đó. Khi đó với $j = 1, 2, \ldots$ có các số $n_1 < n_2 < \cdots$ và các tập $A_{n_j}$ thỏa mãn $P_{n_j}(A_{n_j}) < \frac1j$ và $Q_{n_j}(A_{n_j}) \ge \varepsilon$. Đặt $A_n = \emptyset$ với các $n$ còn lại. Khi đó $P_n(A_n) \to 0$, nhưng $Q_n(A_n)$ không tiến tới $0$.
:::

::: example ex:cgla-normal-shift (Một độ dịch chuyển cấp $1/\sqrt n$ của phân phối chuẩn)
Cho $P_n$ và $Q_n$ là các phân phối của $n$ giá trị độc lập từ $N(0, 1)$ và từ $N(h/\sqrt n, 1)$. Với $Z_n = \sqrt n \, \bar X$, tỉ số hợp lý là
$$ \frac{dQ_n}{dP_n} = \exp \big( h Z_n - \tfrac12 h^2 \big) . $$ {#eq:cgla-normal-ratio}
Dưới $P_n$, ta có $Z_n \sim N(0, 1)$, nên phân phối của tỉ số này không phụ thuộc vào $n$. Gọi $V$ là một biến có phân phối đó. Với mọi số $M > 0$ và mọi tập $A_n$,
$$ Q_n(A_n) = E_{P_n} \Big[ \mathbf{1}_{A_n} \frac{dQ_n}{dP_n} \Big] \le M \, P_n(A_n) + E \big[ V \, \mathbf{1} \{ V > M \} \big] . $$
Cho $P_n(A_n) \to 0$, rồi cho $M \to \infty$. Vì $E V$ hữu hạn nên $Q_n(A_n) \to 0$. Do tính đối xứng, hai dãy liền kề lẫn nhau.
:::

::: example ex:cgla-not-contiguous (Hai cách để không liền kề)
1. Cho $P_n = N(0, 1)$ và $Q_n = N(1, \frac1n)$. Với mỗi $n$, hai phân phối có cùng các tập không đáng kể. Gọi $A_n$ là khoảng có bán kính $n^{-1/4}$ quanh $1$. Khi đó $P_n(A_n) \to 0$ và $Q_n(A_n) \to 1$. Vậy $Q_n$ không liền kề với $P_n$, và các phần bù của $A_n$ cho thấy $P_n$ không liền kề với $Q_n$.
2. Cho $P_n$ và $Q_n$ là các phân phối của $n$ giá trị độc lập có phân phối đều trên $(0, 1)$ và trên $(0, 1 + \frac hn)$ với $h > 0$. Gọi $A_n$ là biến cố $\max_i X_i > 1$. Khi đó $P_n(A_n) = 0$ và
$$ Q_n(A_n) = 1 - \big( 1 + \tfrac hn \big)^{-n} \to 1 - e^{-h} > 0 . $$
Vậy $Q_n$ không liền kề với $P_n$. Như @fig:cgla-contiguity (c) cho thấy, chiều ngược lại thì đúng: ta có $P_n(A) \le (1 + \frac hn)^n Q_n(A) \le e^h Q_n(A)$ với mọi $A$.
:::

::: figure fig:cgla-contiguity {fig=p7-cgla-contiguity width=0.98 panels=3}
Các mật độ của $P_n$ (đường liền) và $Q_n$ (đường nét đứt) trong ba cặp. (a) Phân phối của $\sqrt n \, \bar X$ trong @ex:cgla-normal-shift với $h = 1$ và mọi $n$. (b) Cặp thứ nhất của @ex:cgla-not-contiguous với $n = 25$: $Q_n$ đi vào một tập có xác suất nhỏ dưới $P_n$. (c) Cặp thứ hai với $h = 1$ theo thang $n (\max_i X_i - 1)$, với $n = 25$: phần tô màu của $Q_n$ nằm ở nơi $P_n$ không có khối lượng.
:::

## Các mẫu có phân phối gần nhau

Bây giờ cho $P_n$ và $Q_n$ là các phân phối của *một* quan sát, và cho $P_n^n$ và $Q_n^n$ là các phân phối của $n$ quan sát độc lập. Tổng nhỏ nhất của hai sai lầm của một kiểm định là $1 - d_{TV}$ (@prop:umpt-error-sum). Với các tích thì độ tương hợp dễ dùng hơn (@def:umpt-hellinger).

::: proposition prop:cgla-products (Mẫu từ các phân phối gần nhau) {lean="none: Mathlib không có khoảng cách Hellinger"}
Gọi $H_n = H(P_n, Q_n)$ là khoảng cách Hellinger, và đặt $d_n = d_{TV}(P_n^n, Q_n^n)$.

1. Ta có $d_n \to 0$ khi và chỉ khi $n H_n^2 \to 0$, và $d_n \to 1$ khi và chỉ khi $n H_n^2 \to \infty$.
2. Các số $d_n$ cách xa $0$ và $1$ khi và chỉ khi $n H_n^2$ nằm giữa hai số dương cố định, với mọi $n$ đủ lớn.
:::

::: proof
*Phần 1.* Độ tương hợp của $P_n$ và $Q_n$ là $\rho_n = 1 - \frac12 H_n^2$, và độ tương hợp của hai phân phối của mẫu là $\rho_n^n$. Theo @prop:umpt-affinity-bounds,
$$ 1 - \rho_n^n \le d_n \le \sqrt{1 - \rho_n^{2n}} . $$ {#eq:cgla-product-bounds}
Vậy $d_n \to 0$ khi và chỉ khi $\rho_n^n \to 1$, và $d_n \to 1$ khi và chỉ khi $\rho_n^n \to 0$. Từ $1 - u \le e^{-u}$, ta được $\rho_n^n \le \exp(-\frac12 n H_n^2)$. Nếu $H_n^2 \le 1$ thì bất đẳng thức $1 - u \ge e^{-2u}$ với $u = \frac12 H_n^2 \le \frac12$ cho ta $\rho_n^n \ge \exp(-n H_n^2)$. Nếu $H_n^2 > 1$ thì $n H_n^2 > n$ và $\rho_n^n \le 2^{-n}$. Kết hợp các cận này, ta được phần 1.

*Phần 2.* Phần 1 đúng dọc theo mọi dãy con. Các số $d_n$ đến gần $0$ hoặc $1$ dọc theo một dãy con khi và chỉ khi $n H_n^2$ tiến tới $0$ hoặc tới $\infty$ dọc theo một dãy con.
:::

Nếu ở gần $\theta_0$, khoảng cách $H(P_\theta, P_{\theta_0})$ nằm giữa hai bội dương của $\lvert \theta - \theta_0 \rvert$, thì $d_n$ cách xa $0$ và $1$ đối với các tham số có khoảng cách cấp $1/\sqrt n$. Điều này xảy ra trong các mô hình trơn có ma trận thông tin khả nghịch (@sec:cgla-dqm). Với $N(0, 1)$ và $N(h/\sqrt n, 1)$, độ tương hợp là $e^{-h^2/(8n)}$, nên $n H_n^2 \to \frac{h^2}{4}$. Với các phân phối đều trên $(0, 1)$ và trên $(0, 1 + t)$, $t > 0$, độ tương hợp là $(1 + t)^{-1/2}$. Vậy $H^2 \approx t$, và cấp là $\frac1n$.

Khoảng cách này không quyết định tính liền kề. Trong cặp thứ hai của @ex:cgla-not-contiguous, dãy $n H_n^2 \to h$ bị chặn, nhưng $Q_n^n$ không liền kề với $P_n^n$.

::: check chk:cgla-experiments
1. Cho $P_n = N(0, 1)$ và $Q_n = N(0, 2)$ với mọi $n$. Hai dãy này có liền kề lẫn nhau không? Hai dãy phân phối của mẫu $P_n^n$ và $Q_n^n$ thì sao?
2. Tính $E_P \frac{dQ}{dP}$ và $E_Q \frac{dP}{dQ}$ với phân phối đều $P$ trên $(0, 1)$ và phân phối đều $Q$ trên $(0, 2)$.
3. Cho $Q_n$ liền kề với $P_n$, và $R_n$ liền kề với $Q_n$. Dãy $R_n$ có liền kề với $P_n$ không?
:::

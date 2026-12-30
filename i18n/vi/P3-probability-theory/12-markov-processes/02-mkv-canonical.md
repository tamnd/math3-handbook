---
title: Xích chính tắc
source: content/P3-probability-theory/12-markov-processes/02-mkv-canonical.md
source_hash: "ffad2da2"
translator: agent
reviewed_by: ""
---

Xích AR(1) được dựng từ một dãy các biến chuẩn độc lập. Nếu chỉ có một hạch $P$ và một phân phối ban đầu $\mu$, liệu có một xích không? Phân phối của nó trên các quỹ đạo đã được xác định sẵn. Nếu $(X_n)$ là một xích với hạch $P$ và phân phối ban đầu $\mu$, thì theo phần 3 của @prop:mkv-kernel-compose và quy tắc tháp,
$$ \mathbb{P}(X_0 \in B_0, \ldots, X_n \in B_n) = \int_{B_0} \mu(dx_0) \int_{B_1} P(x_0, dx_1) \cdots \int_{B_n} P(x_{n-1}, dx_n) . $$ {#eq:mkv-fdd}
Với $n = 1$, vế phải là $\mathbb{E}[\mathbf{1}_{B_0}(X_0) P(X_0, B_1)]$, và mỗi bước tiếp theo thêm vào một tích phân theo cùng cách.

::: definition def:mkv-canonical (Xích chính tắc)
Cho $\Omega = E^{\mathbb{N}}$ với σ-đại số tích, cho $X_n(\omega) = \omega_n$ là các tọa độ, và cho $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$. **Xích chính tắc** với hạch $P$ và phân phối ban đầu $\mu$ là dãy $(X_n)$ dưới một xác suất $\mathbb{P}_\mu$ trên $\Omega$ thỏa mãn @eq:mkv-fdd với mọi $n$ và $B_0, \ldots, B_n \in \mathcal{E}$. Ta viết $\mathbb{P}_x$ cho $\mathbb{P}_{\delta_x}$, và $\mathbb{E}_\mu$ và $\mathbb{E}_x$ cho các trung bình tương ứng.
:::

::: lean def:mkv-canonical
:::

Các tập $\{X_0 \in B_0, \ldots, X_n \in B_n\}$ tạo thành một π-hệ sinh ra σ-đại số tích. Vậy có nhiều nhất một $\mathbb{P}_\mu$ như vậy (@thm:pspace-law-unique), và mỗi xích với hạch $P$ và phân phối ban đầu $\mu$ có phân phối $\mathbb{P}_\mu$ trên $E^{\mathbb{N}}$. Sự tồn tại là định lý tiếp theo.

::: theorem thm:mkv-ionescu-tulcea (Định lý Ionescu-Tulcea)
Cho $(E, \mathcal{E})$ là một không gian đo được, $\mu$ là một phân phối trên $E$, và $P$ là một hạch Markov trên $E$. Khi đó có đúng một xác suất $\mathbb{P}_\mu$ trên $E^{\mathbb{N}}$ thỏa mãn @eq:mkv-fdd. Điều tương tự đúng khi hạch của bước $n$ phụ thuộc vào toàn bộ quá khứ, như một hạch xác suất $P_n$ từ $E^{n+1}$ đến $E$.
:::

::: lean thm:mkv-ionescu-tulcea
:::

Đây là **định lý Ionescu-Tulcea**. Ta chỉ chứng minh nó cho một tập đếm được $S$. Đánh số các trạng thái, sao cho $S \subseteq \mathbb{N} \subseteq \mathbb{R}$. Cho $\nu_{n+1}$ là phân phối trên $\mathbb{R}^{n+1}$ gán cho điểm $(x_0, \ldots, x_n)$ của $S^{n+1}$ khối lượng $\mu(x_0) P(x_0, x_1) \cdots P(x_{n-1}, x_n)$. Vì mỗi hàng của $P$ có tổng bằng $1$, ta có $\nu_{n+2}(B \times \mathbb{R}) = \nu_{n+1}(B)$. Định lý mở rộng Kolmogorov (@thm:indep-kolmogorov-extension) cho một xác suất trên $\mathbb{R}^{\mathbb{N}}$ với các phân phối này, và nó tập trung trên $S^{\mathbb{N}}$. Với một $E$ tổng quát thì không có tôpô, nên các tập compact trong chứng minh của Kolmogorov không dùng được. Chứng minh của Ionescu Tulcea dùng các hạch thay cho chúng, và nó không cần điều kiện nào trên $E$ [@ionescutulcea1949].

Phép dịch $\theta \colon \Omega \to \Omega$ là $\theta(\omega_0, \omega_1, \ldots) = (\omega_1, \omega_2, \ldots)$, và $\theta_n$ là $\theta$ áp dụng $n$ lần. Vậy $X_k \circ \theta_n = X_{n+k}$, và $F \circ \theta_n$ là biến $F$ tính trên quỹ đạo từ thời điểm $n$ trở đi. Với một hàm đo được bị chặn $F$ trên $\Omega$, ánh xạ $x \mapsto \mathbb{E}_x[F]$ là đo được. Điều này đúng với $F = \mathbf{1}_{\{X_0 \in B_0, \ldots, X_k \in B_k\}}$ theo @eq:mkv-fdd và phần 1 của @prop:mkv-kernel-compose, định lý π-λ (N6, @thm:salg-pi-lambda) mở rộng nó cho mọi hàm chỉ thị của các tập đo được, và các hàm đơn giản cùng hội tụ đơn điệu mở rộng nó cho mọi $F$.

Tính chất Markov bây giờ được phát biểu thành một mệnh đề về các phân phối có điều kiện: khi biết $\mathcal{F}_n$, quỹ đạo tương lai $X \circ \theta_n$ có phân phối $\mathbb{P}_{X_n}$. Bằng ký hiệu, với mỗi $F$ đo được bị chặn,
$$ \mathbb{E}_\mu[F \circ \theta_n \mid \mathcal{F}_n] = \mathbb{E}_{X_n}[F] \quad \text{hầu chắc chắn} . $$ {#eq:mkv-simple-markov}
Với $F = \mathbf{1}_{\{X_0 \in B_0, \ldots, X_k \in B_k\}}$ và $A = \{X_0 \in A_0, \ldots, X_n \in A_n\}$, cả $\mathbb{E}_\mu[F \circ \theta_n ; A]$ và $\mathbb{E}_\mu[\mathbb{E}_{X_n}[F] ; A]$ đều được cho bởi @eq:mkv-fdd với $n + k + 1$ tích phân. Định lý π-λ mở rộng đẳng thức cho mọi $A \in \mathcal{F}_n$ và mọi hàm chỉ thị $F$, và các hàm đơn giản cùng hội tụ đơn điệu mở rộng nó cho mọi $F$ đo được bị chặn.

::: check chk:mkv-canonical
1. Hãy viết @eq:mkv-fdd với $n = 2$ trên một tập hữu hạn dưới dạng một tổng.
2. Với xích chính tắc, hãy viết biến cố $X_n \in B$ với một $n \ge 5$ nào đó dưới dạng $\theta_5^{-1}(C)$ với một tập quỹ đạo $C$.
3. Trong trường hợp đếm được, vì sao phân phối của định lý mở rộng gán xác suất $1$ cho $S^{\mathbb{N}}$?
:::

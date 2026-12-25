---
title: Các biến cố tăng có hỗ trợ lẫn nhau không?
source: content/D4-probabilistic-method/08-correlation-inequalities/01-corr-opening.md
source_hash: "e175b9eb"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu với trường hợp nhỏ nhất. Trong $G(3, p)$, ba cặp $12$, $13$ và $23$ là cạnh một cách độc lập, mỗi cặp với xác suất $p$. Gọi $C$ là biến cố đồ thị liên thông, và $E$ là biến cố $12$ là một cạnh. Đồ thị liên thông khi nó có ít nhất hai cạnh, nên
$$ \mathbb{P}_p(C) = 3p^2(1 - p) + p^3 = 3p^2 - 2p^3 . $$
Biến cố $C \cap E$ đòi hỏi cạnh $12$ và ít nhất một trong hai cạnh còn lại, nên $\mathbb{P}_p(C \cap E) = p\big(1 - (1 - p)^2\big) = 2p^2 - p^3$. Khi đó
$$ \mathbb{P}_p(C \cap E) - \mathbb{P}_p(C) \, \mathbb{P}_p(E) = 2p^2 - p^3 - 3p^3 + 2p^4 = 2p^2(1 - p)^2 \ge 0 . $$ {#eq:corr-g3}
Vậy hai biến cố tương quan dương với mọi $p$. Cả hai biến cố vẫn đúng khi ta thêm cạnh. Mục này đặt tên cho những biến cố như vậy.

## Các tập con của một tập hữu hạn

Cho $n \ge 0$ và $[n] = \{1, \dots, n\}$, với $[0] = \emptyset$. Tập lũy thừa $\mathcal{P}([n])$ (@def:power-set) có $2^n$ phần tử, và quan hệ bao hàm là một thứ tự bộ phận trên nó (@def:partial-order). Ta gọi một tập con của $\mathcal{P}([n])$ là một *họ*.

Trong chương này, một *độ đo* trên $\mathcal{P}([n])$ là một hàm $\mu \colon \mathcal{P}([n]) \to [0, \infty)$, và một độ đo xác suất là một độ đo có tổng khối lượng $1$. Với một họ $\mathcal{A}$ và một hàm $f$, ta viết
$$ \mu(\mathcal{A}) = \sum_{S \in \mathcal{A}} \mu(S) , \qquad \mathbb{E}[f] = \sum_{S \subseteq [n]} \mu(S) \, f(S) , $$
trong đó độ đo $\mu$ được ngữ cảnh xác định. Như vậy một độ đo xác suất là phân phối của một tập con ngẫu nhiên $R$ của $[n]$, và $\mu(\mathcal{A}) = \mathbb{P}(R \in \mathcal{A})$.

Ví dụ chính là phân phối của một tập con ngẫu nhiên có các điểm được chọn độc lập. Cho $p = (p_1, \dots, p_n)$ với mỗi $p_i$ thuộc $[0, 1]$, và đưa mỗi $i$ vào $R$ với xác suất $p_i$, một cách độc lập. Khi đó $R = S$ với xác suất
$$ \mu_p(S) = \prod_{i \in S} p_i \prod_{i \notin S} (1 - p_i) . $$ {#eq:corr-product}
Đây là [[product-measure|độ đo tích]] của N6 (@def:fub-product-measure) trên $\{0, 1\}^n$ ứng với các phân phối Bernoulli có tham số $p_i$, đọc trên các tập hợp. Khi mỗi $p_i = 1/2$, nó là *độ đo đều* $\mu(S) = 2^{-n}$, và khi đó $\mu(\mathcal{A}) = |\mathcal{A}|/2^n$. Khi mọi $p_i$ bằng cùng một số $p$, ta cũng viết $\mu_p$.

Đồ thị ngẫu nhiên $G(n, p)$ (@def:gnp-model) chính là không gian này. Tập nền của nó là tập $N = \binom{n}{2}$ cặp đỉnh, và một đồ thị là tập các cạnh của nó. Vậy $G(n, p)$ là $\mu_p$ trên các tập con của một tập có $N$ phần tử, và một tính chất đồ thị là một họ.

## Tập trên và tập dưới

::: definition def:corr-up-set (Tập trên và tập dưới)
Cho $n \ge 0$, và cho $\mathcal{A}$ là một họ các tập con của $[n]$. Khi đó $\mathcal{A}$ là một **tập trên** khi $S \in \mathcal{A}$ và $S \subseteq T \subseteq [n]$ kéo theo $T \in \mathcal{A}$. Nó là một **tập dưới** khi $S \in \mathcal{A}$ và $T \subseteq S$ kéo theo $T \in \mathcal{A}$. Một hàm $f \colon \mathcal{P}([n]) \to \mathbb{R}$ là *tăng* khi $S \subseteq T$ kéo theo $f(S) \le f(T)$, và là *giảm* khi $S \subseteq T$ kéo theo $f(S) \ge f(T)$.
:::

::: lean def:corr-up-set
:::

Trong ngôn ngữ xác suất, một tập trên là một *biến cố tăng* và một tập dưới là một *biến cố giảm*. Một họ là tập trên khi và chỉ khi hàm chỉ thị $\mathbf{1}_{\mathcal{A}}$ của nó là một hàm tăng. Phần bù $\mathcal{P}([n]) \setminus \mathcal{A}$ của một tập trên là một tập dưới, vì một tập nằm dưới một tập ở ngoài $\mathcal{A}$ cũng ở ngoài $\mathcal{A}$. Hợp và giao của các tập trên là tập trên. Một hàm $f$ giảm khi và chỉ khi $-f$ tăng.

::: example ex:corr-upsets (Các tập trên của hình lập phương)
@fig:corr-opening vẽ $\mathcal{P}([3])$ như một hình lập phương. Họ $\mathcal{U}$ gồm các tập chứa $1$ hoặc chứa cả $2$ và $3$ là một tập trên. Nó là tập trên nhỏ nhất chứa $\{1\}$ và $\{2, 3\}$, gọi là *tập trên sinh bởi* hai tập này. Họ $\mathcal{D}$ gồm các tập có nhiều nhất một phần tử là một tập dưới. Họ rỗng và toàn bộ họ $\mathcal{P}([n])$ vừa là tập trên vừa là tập dưới. Với mỗi $i$, họ $\{S : i \in S\}$ là một tập trên, và với mỗi $k$, họ $\{S : |S| \ge k\}$ là một tập trên.
:::

Với $n \ge 2$, họ $\{S : |S| = 1\}$ không là tập trên cũng không là tập dưới, vì nó chứa $\{1\}$ nhưng không chứa $\emptyset$ hay $\{1, 2\}$.

Với đồ thị, một tập trên gồm các tập cạnh là một [[monotone-graph-property|tính chất đồ thị đơn điệu]] tăng của Chương 4 (@def:gnp-monotone), nhưng không đòi hỏi tính bất biến khi đánh số lại đỉnh. Liên thông, chứa một tam giác và có một cặp ghép hoàn hảo là các tính chất tăng. Không có tam giác, phẳng và có sắc số nhiều nhất $3$ là các tính chất giảm. Với $n \ge 4$, chứa đúng một tam giác không là tính chất tăng cũng không là tính chất giảm.

Trong @fig:corr-opening, tập trên và tập dưới tương quan âm: $\mu(\mathcal{U} \cap \mathcal{D}) = 1/8$ nhỏ hơn $\mu(\mathcal{U}) \, \mu(\mathcal{D}) = 5/16$.

## Tính liên thông và tam giác

Hai biến cố $\mathcal{A}$ và $\mathcal{B}$ *tương quan dương* khi $\mu(\mathcal{A} \cap \mathcal{B}) \ge \mu(\mathcal{A}) \, \mu(\mathcal{B})$, và *tương quan âm* khi bất đẳng thức ngược lại đúng. Với các hàm, hiệu $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g]$ là [[covariance|hiệp phương sai]] của $f$ và $g$ (@def:covariance). Khi $0 < \mu(\mathcal{B})$, tương quan dương nói rằng $\mu(\mathcal{A} \cap \mathcal{B})/\mu(\mathcal{B}) \ge \mu(\mathcal{A})$: biết $\mathcal{B}$ làm $\mathcal{A}$ có khả năng xảy ra ít nhất như trước.

::: example ex:corr-g6 (Tính liên thông và một tam giác trong G(6, p))
Gọi $C$ là biến cố $G(6, p)$ liên thông và $T$ là biến cố nó chứa một tam giác. Một chương trình duyệt qua $2^{15} = 32768$ đồ thị trên $6$ đỉnh có nhãn và, với mỗi số cạnh $m$, đếm các đồ thị thuộc $C$, thuộc $T$ và thuộc cả hai. Với các số đếm này, mỗi xác suất là một đa thức theo $p$, như trong @eq:gnp-polynomial. Tại $p = 1/2$, ta có $\mathbb{P}_{1/2}(C) = 1669/2048 \approx 0.815$, $\mathbb{P}_{1/2}(T) = 26979/32768 \approx 0.823$ và $\mathbb{P}_{1/2}(C \cap T) = 23133/32768 \approx 0.706$. Tích $\mathbb{P}_{1/2}(C) \, \mathbb{P}_{1/2}(T)$ khoảng $0.671$, nên khoảng chênh khoảng $0.035$. Khi biết $C$, đồ thị chứa một tam giác với xác suất $23133/26704 \approx 0.866$. @fig:corr-graph-events vẽ các đường cong với mọi $p$.
:::

::: figure fig:corr-graph-events {fig=d4-corr-graph-events width=1}
Xác suất để $G(6, p)$ liên thông ($C$) và để nó chứa một tam giác ($T$) là các đường mảnh, xác suất của cả hai là đường liền, và tích $\mathbb{P}_p(C) \, \mathbb{P}_p(T)$ là đường nét đứt. Các đường cong đến từ phép đếm chính xác trên cả $32768$ đồ thị. Đường liền nằm trên đường nét đứt với mọi $p$; khoảng chênh lớn nhất, khoảng $0.07$, đạt gần $p = 0.36$.
:::

Hình vẽ gợi ý một sự kiện tổng quát: trong $G(n, p)$, hai tính chất tăng tương quan dương. @sec:corr-harris chứng minh điều đó cho mọi độ đo tích.

Không phải độ đo tự nhiên nào cũng hành xử như vậy. Cho $N = \binom{n}{2}$ và $1 \le m < N$. Trong đồ thị ngẫu nhiên đều $G(n, m)$ (@def:gnp-model), hai cặp $e \ne f$ cùng là cạnh với xác suất $\binom{N - 2}{m - 2}/\binom{N}{m} = m(m - 1)/(N(N - 1))$. Số này nhỏ hơn $(m/N)^2$, vì $(m - 1) N < m (N - 1)$. Vậy các biến cố tăng “$e$ là một cạnh” và “$f$ là một cạnh” tương quan âm, và tương quan dương cần một giả thiết về độ đo. Với độ đo tích, đó là @sec:corr-harris, và @sec:corr-fkg tìm ra một giả thiết yếu hơn.

::: check chk:corr-opening
1. Họ các tập con của $[4]$ chứa ít nhất hai trong ba điểm $1, 2, 3$ có phải là một tập trên không? Họ các tập không chứa $4$ có phải là một tập dưới không?
2. Chứng minh rằng giao của một tập trên và một tập dưới có thể không là tập trên cũng không là tập dưới.
3. Trong $G(3, p)$, gọi $A$ là biến cố đồ thị có ít nhất một cạnh và $B$ là biến cố nó không có cạnh $13$. Hai biến cố $A$ và $B$ tương quan dương hay tương quan âm?
:::

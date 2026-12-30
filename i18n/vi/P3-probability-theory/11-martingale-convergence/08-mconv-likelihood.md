---
title: Tỉ số hợp lý và định lý Kakutani
source: content/P3-probability-theory/11-martingale-convergence/08-mconv-likelihood.md
source_hash: "a46aa28e"
translator: agent
reviewed_by: ""
---

Cho $X_1, X_2, \ldots$ độc lập có phân phối chuẩn tắc dưới một phân phối $\mathbb{P}$. Dưới một phân phối thứ hai $\mathbb{Q}$, cho chúng độc lập với $X_k$ có phân phối chuẩn với kỳ vọng $a_k$ và phương sai $1$. Tỉ số hợp lý
$$ L_n = \prod_{k=1}^n \frac{\varphi(X_k - a_k)}{\varphi(X_k)} = \exp\Big( \sum_{k=1}^n \big(a_k X_k - \tfrac12 a_k^2\big) \Big) $$ {#eq:mconv-gauss-ratio}
là một $\mathbb{P}$-martingale với kỳ vọng $1$, như trong @exr:mart-likelihood, trong đó $\varphi$ là hàm mật độ chuẩn tắc. Dưới $\mathbb{P}$, $\log L_n$ có phân phối chuẩn với kỳ vọng $-\frac12 s_n$ và phương sai $s_n = \sum_{k \le n} a_k^2$. Hàm Go `Likelihood` sinh $100\,000$ quỹ đạo dưới $\mathbb{P}$ cho hai cách chọn $(a_k)$.

1. $a_k = 1/k$, hạt giống $7$, $n = 1000$. Ở đây $s_n = 1.6439$. Lần chạy cho kỳ vọng $-0.8291$ và phương sai $1.6323$ của $\log L_n$, so với $-0.8220$ và $1.6439$, và trung bình mẫu $0.9885$ của $L_n$, gần $1$.
2. $a_k = \frac12$, hạt giống $8$, $n = 100$. Ở đây $s_n = 25$. Lần chạy cho kỳ vọng $-12.4934$ và phương sai $24.91$ của $\log L_n$, so với $-12.5$ và $25$. Trung bình mẫu của $L_n$ là $0.2814$, và với $n = 1000$ nó là $3.6 \cdot 10^{-30}$.

Trong trường hợp thứ nhất, $L_n$ ổn định tại một giới hạn ngẫu nhiên dương với kỳ vọng $1$. Trong trường hợp thứ hai, $L_n \to 0$, và kỳ vọng $1$ nằm trên những quỹ đạo quá hiếm để sinh ra được. @fig:mconv-kakutani cho thấy cả hai. Căn bậc hai quyết định trường hợp nào xảy ra: $\mathbb{E}\sqrt{L_n} = e^{-s_n/8}$, bằng $0.8142$ trong trường hợp thứ nhất và $0.04394$ trong trường hợp thứ hai, so với các trung bình mẫu $0.8103$ và $0.04143$.

::: figure fig:mconv-kakutani {fig=p3-mconv-kakutani width=1.0 panels=2}
Hai mươi quỹ đạo của $\log L_n$ dưới $\mathbb{P}$, hạt giống numpy $9$. (a) $a_k = 1/k$: mỗi quỹ đạo ổn định tại một mức hữu hạn. (b) $a_k = \frac12$: các quỹ đạo đi xuống theo đường thẳng $-n/8$, nên $L_n \to 0$.
:::

::: theorem thm:mconv-kakutani (Định lý Kakutani về tích) {lean="none: thư viện này chưa viết chứng minh bằng kỳ vọng của các căn bậc hai"}
Cho $\xi_1, \xi_2, \ldots$ độc lập với $\xi_k \ge 0$ và $\mathbb{E}[\xi_k] = 1$, đặt $M_n = \xi_1 \cdots \xi_n$, và đặt $\rho_k = \mathbb{E}\sqrt{\xi_k}$. Khi đó $M_n \to M_\infty$ hầu chắc chắn, và:

1. nếu $\prod_k \rho_k > 0$, thì $(M_n)$ khả tích đều, $M_n \to M_\infty$ trong $L^1$ và $\mathbb{E}[M_\infty] = 1$;
2. nếu $\prod_k \rho_k = 0$, thì $M_\infty = 0$ hầu chắc chắn.
:::

::: proof
$(M_n)$ là một martingale không âm (@prop:mart-examples), nên nó hội tụ hầu chắc chắn theo @prop:mconv-supermartingale. Theo bất đẳng thức Jensen, $\rho_k \le \sqrt{\mathbb{E}[\xi_k]} = 1$, nên các tích $\prod_{k \le n} \rho_k$ giảm về $\rho = \prod_k \rho_k$. Mỗi $\rho_k > 0$, vì $\xi_k \ge 0$ và $\mathbb{E}[\xi_k] = 1$, nên $\xi_k$ không bằng $0$ hầu chắc chắn. Đặt $N_n = \prod_{k \le n} \sqrt{\xi_k} / \rho_k$. Đây là một martingale không âm theo phần 3 của @prop:mart-examples, với $\mathbb{E}[N_n^2] = \prod_{k \le n} \rho_k^{-2}$.

1. Lúc này $\mathbb{E}[N_n^2] \le \rho^{-2}$, nên theo @prop:mconv-lp, $\mathbb{E}[\sup_n N_n^2] \le 4 \rho^{-2}$. Vì $M_n = N_n^2 \prod_{k \le n} \rho_k^2 \le N_n^2$, họ $(M_n)$ bị trội bởi một biến khả tích, và nó khả tích đều (@prop:pexp-bounded-lp-ui). @thm:mconv-ui cho sự hội tụ trong $L^1$, nên $\mathbb{E}[M_\infty] = \lim_n \mathbb{E}[M_n] = 1$.
2. $N_n$ hội tụ hầu chắc chắn về một giới hạn hữu hạn theo @prop:mconv-supermartingale. Vậy $\sqrt{M_n} = N_n \prod_{k \le n} \rho_k \to 0$ hầu chắc chắn.
:::

Với các tỉ số Gauss, $\xi_k = \varphi(X_k - a_k)/\varphi(X_k)$, và đưa về bình phương đủ cho
$$ \rho_k = \int \sqrt{\varphi(x - a_k) \, \varphi(x)} \, dx = e^{-a_k^2 / 8} . $$
Vậy $\prod_k \rho_k > 0$ khi và chỉ khi $\sum_k a_k^2 < \infty$. Khi đó định lý cho biết hai phân phối $\mathbb{P}$ và $\mathbb{Q}$ của cả dãy liên hệ với nhau như thế nào.

::: proposition prop:mconv-kakutani-measures (Các phân phối tích hoặc tương đương hoặc kỳ dị) {lean="none: chứng minh cần định lý Kakutani, mà thư viện này chưa chứng minh"}
Cho $\mathbb{P}$ và $\mathbb{Q}$ là hai phân phối trên $\mathbb{R}^{\mathbb{N}}$ mà dưới chúng các tọa độ $X_k$ độc lập, với các phân phối $\mu_k$ dưới $\mathbb{P}$ và $\nu_k$ dưới $\mathbb{Q}$. Giả sử $\nu_k = g_k \, \mu_k$ với một hàm mật độ $g_k > 0$, và đặt $\rho_k = \int \sqrt{g_k} \, d\mu_k$ và $L_n = \prod_{k \le n} g_k(X_k)$.

1. Nếu $\prod_k \rho_k > 0$, thì $\mathbb{Q} \ll \mathbb{P}$, với hàm mật độ $L_\infty = \lim_n L_n$.
2. Nếu $\prod_k \rho_k = 0$, thì $\mathbb{Q} \perp \mathbb{P}$.
:::

::: proof
Đặt $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$. Dưới $\mathbb{P}$, các thừa số $\xi_k = g_k(X_k)$ độc lập với $\mathbb{E}[\xi_k] = 1$ và $\mathbb{E}\sqrt{\xi_k} = \rho_k$. Với $A \in \mathcal{F}_n$, $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[L_n ; A]$, vì cả hai vế đều là phân phối tích của $n$ tọa độ đầu tiên. Đẳng thức này cũng làm cho $(L_n)$ là một martingale đối với $(\mathcal{F}_n)$ dưới $\mathbb{P}$, vì $\mathbb{E}_{\mathbb{P}}[L_{n+1} ; A] = \mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[L_n ; A]$ với $A \in \mathcal{F}_n$.

1. Theo @thm:mconv-kakutani, $L_n \to L_\infty$ trong $L^1(\mathbb{P})$, nên $L_n = \mathbb{E}_{\mathbb{P}}[L_\infty \mid \mathcal{F}_n]$ theo @thm:mconv-ui. Vậy $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[L_\infty ; A]$ với $A$ thuộc π-hệ $\bigcup_n \mathcal{F}_n$. Cả hai vế đều là độ đo xác suất theo $A$, nên chúng trùng nhau trên σ-đại số tích (N6, @thm:salg-pi-lambda).
2. Theo @thm:mconv-kakutani, $L_n \to 0$ $\mathbb{P}$-hầu chắc chắn. Dưới $\mathbb{Q}$, các thừa số $1/g_k(X_k)$ độc lập với kỳ vọng $\int g_k^{-1} \, d\nu_k = 1$ và $\int g_k^{-1/2} \, d\nu_k = \rho_k$. Vậy $1/L_n \to 0$ $\mathbb{Q}$-hầu chắc chắn, lại theo định lý. Biến cố $\{L_n \to 0\}$ có xác suất $1$ dưới $\mathbb{P}$ và $0$ dưới $\mathbb{Q}$.
:::

Đây là **lưỡng phân Kakutani** [@kakutani1948]: hai phân phối tích với các thừa số tương đương thì hoặc tương đương hoặc kỳ dị, không có gì ở giữa. Với các phép dịch Gauss, $\mathbb{Q} \ll \mathbb{P}$ khi $\sum_k a_k^2 < \infty$, và khi đó cũng có $\mathbb{P} \ll \mathbb{Q}$ do tính đối xứng. Khi $\sum_k a_k^2 = \infty$, hai phân phối sống trên các tập dãy rời nhau, và một kiểm định nhìn thấy cả dãy sẽ phân biệt được chúng mà không mắc sai lầm nào. Trong trường hợp thứ nhất, không kiểm định nào làm được điều đó, dù dãy dài đến đâu.

## Định lý Radon-Nikodym bằng martingale

Hàm mật độ $L_\infty$ của trường hợp 1 là giới hạn của các hàm mật độ trên các σ-đại số hữu hạn. Cùng ý tưởng này chứng minh định lý Radon-Nikodym (N6, @thm:radn-radon-nikodym) khi σ-đại số được sinh bởi một dãy các phân hoạch hữu hạn, như σ-đại số Borel của $[0, 1)$ được sinh bởi các khoảng nhị phân.

::: proposition prop:mconv-radon-nikodym (Định lý Radon-Nikodym bằng martingale) {lean="none: Mathlib có định lý Radon-Nikodym, nhưng thư viện này chưa viết chứng minh bằng martingale trên các phân hoạch hữu hạn"}
Cho $\mathbb{P}$ và $\mathbb{Q}$ là các độ đo xác suất trên $(\Omega, \mathcal{F})$ với $\mathbb{Q} \ll \mathbb{P}$. Cho $\mathcal{F} = \sigma\big(\bigcup_n \mathcal{F}_n\big)$, trong đó $\mathcal{F}_n$ được sinh bởi một phân hoạch hữu hạn $\pi_n$ và $\pi_{n+1}$ mịn hơn $\pi_n$. Đặt $X_n = \mathbb{Q}(A)/\mathbb{P}(A)$ trên mỗi khối $A \in \pi_n$ với $\mathbb{P}(A) > 0$, và $X_n = 0$ trên các khối còn lại. Khi đó $X_n$ hội tụ $\mathbb{P}$-hầu chắc chắn và trong $L^1(\mathbb{P})$ về một giới hạn $X_\infty$, và $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[X_\infty ; A]$ với mỗi $A \in \mathcal{F}$.
:::

::: proof
Với một khối $A \in \pi_n$, $\mathbb{E}_{\mathbb{P}}[X_n ; A] = \mathbb{Q}(A)$. Điều này cũng đúng khi $\mathbb{P}(A) = 0$, vì khi đó $\mathbb{Q}(A) = 0$. Mỗi $A \in \mathcal{F}_n$ là hợp hữu hạn của các khối, nên $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[X_n ; A]$ với $A \in \mathcal{F}_n$. Với $A \in \mathcal{F}_n \subseteq \mathcal{F}_{n+1}$, điều này cho $\mathbb{E}[X_{n+1} ; A] = \mathbb{E}[X_n ; A]$, nên $(X_n)$ là một $\mathbb{P}$-martingale.

Cho $\varepsilon > 0$, và lấy $\delta$ từ N6, @thm:radn-epsilon-delta, sao cho $\mathbb{P}(A) < \delta$ kéo theo $\mathbb{Q}(A) < \varepsilon$. Theo bất đẳng thức Markov, $\mathbb{P}(X_n > K) \le \mathbb{E}[X_n] / K = 1/K$. Với $K > 1/\delta$, biến cố $\{X_n > K\}$ thuộc $\mathcal{F}_n$, nên $\mathbb{E}[X_n ; X_n > K] = \mathbb{Q}(X_n > K) < \varepsilon$ với mỗi $n$. Vậy $(X_n)$ khả tích đều. Theo @thm:mconv-ui, nó hội tụ hầu chắc chắn và trong $L^1$, và $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$. Vậy $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[X_\infty ; A]$ trên π-hệ $\bigcup_n \mathcal{F}_n$, và định lý π-λ (N6, @thm:salg-pi-lambda) mở rộng điều này lên $\mathcal{F}$.
:::

Chứng minh tính ra hàm mật độ: $X_n$ là tỉ số của hai số, và định lý nói rằng các tỉ số này hội tụ. Với $\mathbb{P}$ là độ đo Lebesgue trên $[0, 1)$ và các phân hoạch nhị phân, $X_n$ là độ dốc của hàm phân phối của $\mathbb{Q}$ trên một khoảng nhị phân.

::: check chk:mconv-likelihood
1. Tìm $\rho_k$ khi $\mu_k$ là một đồng xu cân đối trên $\{0, 1\}$ và $\nu_k$ là một đồng xu với $\nu_k(\{1\}) = \frac12 + \varepsilon_k$.
2. Cho $\mu_k = \nu_k$ với mỗi $k$. $L_n$ và $L_\infty$ là gì?
3. Trong trường hợp 2 của @thm:mconv-kakutani, kỳ vọng của $M_n$ bằng $1$ với mỗi $n$. Vì sao điều này không mâu thuẫn với $M_\infty = 0$?
:::

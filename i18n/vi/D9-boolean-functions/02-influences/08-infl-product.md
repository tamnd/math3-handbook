---
title: "Độ ảnh hưởng trên các không gian tích"
source: content/D9-boolean-functions/02-influences/08-infl-product.md
source_hash: "744d5bad"
translator: agent
reviewed_by: ""
---

Chương 8 và Chương 9 cần độ ảnh hưởng cho các bit lệch và cho các biến ngẫu nhiên thực. Công thức $\operatorname{Inf}_i[f] = \mathbb{E}[(L_i f)^2]$ trong @sec:infl-derivative chỉ dùng một trung bình theo một tọa độ, nên nó có nghĩa trên mọi tích của các không gian xác suất.

## Bối cảnh

Cho $(\Omega_i, \mathcal{F}_i, \pi_i)$ là các không gian xác suất với $i \in [n]$. Cho $\Omega = \Omega_1 \times \dots \times \Omega_n$, với σ-đại số tích, sinh bởi các hộp $B_1 \times \dots \times B_n$ có $B_i \in \mathcal{F}_i$. Độ đo tích $\pi = \pi_1 \otimes \dots \otimes \pi_n$ được dựng bằng cách thêm từng thừa số một, theo @def:fub-product-measure. Theo @thm:fub-product-measure và quy nạp theo $n$, nó là một độ đo xác suất với

$$ \pi(B_1 \times \dots \times B_n) = \pi_1(B_1) \cdots \pi_n(B_n) . $$

Các hộp tạo thành một π-hệ, nên theo @thm:salg-uniqueness, $\pi$ là độ đo xác suất duy nhất có tính chất này. Từ đó có hai hệ quả.

- Cho $I \subseteq [n]$ và $J = [n] \setminus I$. Viết một điểm thành $\omega = (\omega_I, \omega_J)$. Khi đó $\pi$ là tích của $\pi_I = \bigotimes_{i \in I} \pi_i$ và $\pi_J = \bigotimes_{j \in J} \pi_j$, vì hai độ đo trùng nhau trên các hộp. Vậy định lý Tonelli (@thm:fub-tonelli) và định lý Fubini (@thm:fub-fubini) áp dụng được cho mỗi cách tách các tọa độ.
- Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên độc lập, có giá trị trong $\Omega_1, \dots, \Omega_n$ và có các phân phối $\pi_1, \dots, \pi_n$. Với các giá trị thực, đây là @def:independent-random-variables, và với các giá trị khác, định nghĩa vẫn như vậy với các tập $B_i \in \mathcal{F}_i$. Khi đó phân phối của $(X_1, \dots, X_n)$ trùng với $\pi$ trên các hộp, nên nó là $\pi$. Mỗi khẳng định dưới đây về một hàm $f$ trên $(\Omega, \pi)$ là một khẳng định về $f(X_1, \dots, X_n)$.

Ta viết $\mathbb{E}$ cho tích phân theo $\pi$, và $L^2$ cho tập các hàm đo được $f \colon \Omega \to \mathbb{R}$ có $\mathbb{E}[f^2] < \infty$. Một hàm $f$ như vậy khả tích, vì $(\mathbb{E}|f|)^2 \le \mathbb{E}[f^2]$ theo @thm:cauchy-schwarz-expectation. Một hàm *không phụ thuộc vào* các tọa độ trong $I$ nếu nó chỉ là một hàm của $\omega_J$.

Với một hàm khả tích $g$ và $I \subseteq [n]$, đặt

$$ (\mathbb{E}_I g)(\omega) = \int_{\Omega_I} g(\eta_I, \omega_J) \, d\pi_I(\eta_I) $$

tại các điểm mà lát cắt $\eta_I \mapsto g(\eta_I, \omega_J)$ khả tích, và đặt bằng $0$ tại các điểm khác. Theo @thm:fub-fubini, các điểm khác này tạo thành một tập có độ đo không, và theo @thm:fub-tonelli, áp dụng cho phần dương và phần âm của $g$, hàm $\mathbb{E}_I g$ đo được. Nó không phụ thuộc vào các tọa độ trong $I$. Trên hình lập phương với các dấu cân đối, nó là trung bình $\mathbb{E}_I f$ trong @sec:wcub-restrictions. Ta viết $\mathbb{E}_i = \mathbb{E}_{\{i\}}$, và $\mathbb{E}_{\emptyset} g = g$.

::: lemma lem:infl-averages (Trung bình theo một số tọa độ) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $g$ khả tích, và cho $I$ và $K$ là hai tập con rời nhau của $[n]$. Khi đó, hầu khắp nơi:

1. $\mathbb{E}[\mathbb{E}_I g] = \mathbb{E}[g]$;
2. $\mathbb{E}_K (\mathbb{E}_I g) = \mathbb{E}_{I \cup K} \, g$;
3. nếu $h$ không phụ thuộc vào các tọa độ trong $I$ và $hg$ khả tích, thì $\mathbb{E}_I (hg) = h \, \mathbb{E}_I g$;
4. nếu $g \in L^2$ thì $(\mathbb{E}_I g)^2 \le \mathbb{E}_I (g^2)$, nên $\mathbb{E}_I g \in L^2$ và $\mathbb{E}[(\mathbb{E}_I g)^2] \le \mathbb{E}[g^2]$.
:::

::: proof
Phần 1. Dùng cách tách $\Omega = \Omega_I \times \Omega_J$. Theo @thm:fub-fubini, $\mathbb{E}[g]$ là tích phân theo $\omega_J$ của tích phân trong theo $\eta_I$, và tích phân trong này là $\mathbb{E}_I g$. Hàm $\mathbb{E}_I g$ chỉ phụ thuộc vào $\omega_J$, và tích phân của nó theo $\pi_J$ bằng tích phân của nó theo $\pi = \pi_I \otimes \pi_J$, lại theo @thm:fub-tonelli hoặc @thm:fub-fubini. Vậy $\mathbb{E}[\mathbb{E}_I g] = \mathbb{E}[g]$.

Phần 2. Cho $M = [n] \setminus (I \cup K)$, và viết $\omega = (\omega_I, \omega_K, \omega_M)$. Theo @thm:fub-fubini cho cách tách $(\Omega_I \times \Omega_K) \times \Omega_M$, với hầu hết mọi $\omega_M$, lát cắt $g(\cdot, \cdot, \omega_M)$ khả tích theo $\pi_I \otimes \pi_K$. Với các $\omega_M$ như vậy, @thm:fub-fubini trên $\Omega_I \times \Omega_K$ nói rằng tích phân trong theo $\eta_I$ tồn tại với hầu hết mọi $\eta_K$, và tích phân lặp, theo $\eta_I$ rồi theo $\eta_K$, bằng tích phân theo $\pi_I \otimes \pi_K$. Tích phân lặp là $\mathbb{E}_K(\mathbb{E}_I g)$, còn tích phân sau là $\mathbb{E}_{I \cup K} \, g$.

Phần 3. Tại một điểm mà các lát cắt của $g$ và của $hg$ khả tích, $h(\omega_J)$ là một hằng số trong tích phân theo $\eta_I$. Vậy $\mathbb{E}_I(hg)(\omega) = h(\omega_J) (\mathbb{E}_I g)(\omega)$. Theo @thm:fub-fubini, các điểm khác tạo thành một tập có độ đo không.

Phần 4. Theo @thm:fub-tonelli, $\mathbb{E}_I(g^2)$ hữu hạn hầu khắp nơi, nên hầu hết mọi lát cắt của $g$ có mômen bậc hai hữu hạn theo $\pi_I$. Với một lát cắt như vậy, @thm:cauchy-schwarz-expectation trên $(\Omega_I, \pi_I)$, với biến thứ hai bằng $1$, cho $(\int g \, d\pi_I)^2 \le \int g^2 \, d\pi_I$. Đó là $(\mathbb{E}_I g)^2 \le \mathbb{E}_I(g^2)$. Lấy trung bình hai vế và dùng phần 1.
:::

## Độ ảnh hưởng và bất đẳng thức

::: definition def:infl-product-influence (Độ ảnh hưởng trên một không gian tích) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $f \in L^2$ và $i \in [n]$. Đặt $L_i f = f - \mathbb{E}_i f$. *Phương sai của $f$ theo tọa độ $i$* là $\operatorname{Var}_i f = \mathbb{E}_i[(L_i f)^2]$, một hàm của các tọa độ khác. Độ ảnh hưởng của $i$ là

$$ \operatorname{Inf}_i[f] = \mathbb{E}[\operatorname{Var}_i f] , $$

và tổng độ ảnh hưởng là $\mathbf{I}[f] = \sum_{i = 1}^n \operatorname{Inf}_i[f]$.
:::

Theo phần 4 của @lem:infl-averages, $L_i f \in L^2$, nên $\operatorname{Var}_i f$ xác định hầu khắp nơi. Theo phần 1, $\operatorname{Inf}_i[f] = \mathbb{E}[(L_i f)^2]$. Trên hình lập phương với các dấu cân đối, $L_i f = x_i D_i f$ theo @sec:infl-derivative, nên $\operatorname{Var}_i f = (D_i f)^2$, và định nghĩa này phù hợp với @def:infl-derivative.

::: proposition prop:infl-product (Bất đẳng thức Poincaré trên một không gian tích) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $f \in L^2$ trên không gian tích $(\Omega, \pi)$. Khi đó:

1. $\operatorname{Inf}_i[f] = \mathbb{E}[(f - \mathbb{E}_i f)^2]$, và $\operatorname{Inf}_i[f] = 0$ khi và chỉ khi $f$ bằng hầu khắp nơi một hàm không phụ thuộc vào $\omega_i$;
2. $\operatorname{Var}(f) \le \mathbf{I}[f]$;
3. dấu bằng xảy ra ở phần 2 khi $f = \sum_{i} g_i(\omega_i)$ với $g_i \in L^2(\pi_i)$.
:::

Chứng minh của phần 2 viết $f - \mathbb{E} f$ thành tổng của $n$ bước trực giao. Bước $k$ là thay đổi của trung bình của $f$ khi ta biết thêm $\omega_k$. Mỗi bước là một trung bình của $L_k f$, nên nó không vượt quá $L_k f$ theo bình phương trung bình.

::: proof
Phần 1. Khẳng định thứ nhất đã được chứng minh ngay sau @def:infl-product-influence. Nếu $\operatorname{Inf}_i[f] = 0$ thì $f = \mathbb{E}_i f$ hầu khắp nơi, và $\mathbb{E}_i f$ không phụ thuộc vào $\omega_i$. Ngược lại, cho $f = g$ hầu khắp nơi, trong đó $g$ không phụ thuộc vào $\omega_i$. Theo phần 1 của @lem:infl-averages, $\mathbb{E}[\mathbb{E}_i |f - g|] = \mathbb{E}|f - g| = 0$, nên $\mathbb{E}_i f = \mathbb{E}_i g$ hầu khắp nơi. Ngoài ra $\mathbb{E}_i g = g$, vì mỗi lát cắt của $g$ theo $\omega_i$ là một hằng số. Vậy $f - \mathbb{E}_i f = 0$ hầu khắp nơi, và $\operatorname{Inf}_i[f] = 0$.

Phần 2. Với $0 \le k \le n$, đặt $F_k = \mathbb{E}_{\{k + 1, \dots, n\}} f$. Khi đó $F_n = f$, $F_0 = \mathbb{E}[f]$ là một hằng số, và $F_k$ chỉ phụ thuộc vào $\omega_1, \dots, \omega_k$. Theo phần 4 của @lem:infl-averages, mỗi $F_k$ thuộc $L^2$. Đặt $\Delta_k = F_k - F_{k - 1}$ với $k \in [n]$. Khi đó

$$ f - \mathbb{E}[f] = \Delta_1 + \dots + \Delta_n . $$

Thứ nhất, các bước trực giao với nhau. Theo phần 2 của @lem:infl-averages, $\mathbb{E}_k F_k = F_{k - 1}$. Ngoài ra $\mathbb{E}_k F_{k - 1} = F_{k - 1}$, vì $F_{k - 1}$ không phụ thuộc vào $\omega_k$. Vậy $\mathbb{E}_k \Delta_k = 0$. Cho $j < k$. Khi đó $\Delta_j$ không phụ thuộc vào $\omega_k$, và $\Delta_j \Delta_k$ khả tích theo @thm:cauchy-schwarz-expectation. Theo các phần 1 và 3 của bổ đề,

$$ \mathbb{E}[\Delta_j \Delta_k] = \mathbb{E}\big[ \mathbb{E}_k (\Delta_j \Delta_k) \big] = \mathbb{E}\big[ \Delta_j \, \mathbb{E}_k \Delta_k \big] = 0 . $$

Vậy $\operatorname{Var}(f) = \mathbb{E}[(\Delta_1 + \dots + \Delta_n)^2] = \sum_k \mathbb{E}[\Delta_k^2]$.

Thứ hai, mỗi bước đều nhỏ. Ta viết $\mathbb{E}_{> k}$ cho $\mathbb{E}_{\{k + 1, \dots, n\}}$. Theo phần 2 của bổ đề, dùng với cả hai thứ tự, $F_{k - 1} = \mathbb{E}_{\{k, \dots, n\}} f = \mathbb{E}_{> k} (\mathbb{E}_k f)$. Ánh xạ $\mathbb{E}_{> k}$ là tuyến tính hầu khắp nơi, nên $\Delta_k = \mathbb{E}_{> k}(f - \mathbb{E}_k f) = \mathbb{E}_{> k}(L_k f)$. Theo các phần 4 và 1 của bổ đề,

$$ \mathbb{E}[\Delta_k^2] \le \mathbb{E}[(L_k f)^2] = \operatorname{Inf}_k[f] . $$

Cộng theo $k$.

Phần 3. Cho $f = \sum_j g_j(\omega_j)$. Khi đó $\mathbb{E}_i f = \sum_{j \ne i} g_j + \mathbb{E}[g_i]$, nên $L_i f = g_i - \mathbb{E}[g_i]$ và $\operatorname{Inf}_i[f] = \operatorname{Var}(g_i)$. Các hàm $g_j(\omega_j)$ là các biến ngẫu nhiên độc lập trên $(\Omega, \pi)$, nên các hiệp phương sai của chúng bằng $0$, và $\operatorname{Var}(f) = \sum_i \operatorname{Var}(g_i) = \mathbf{I}[f]$.
:::

Với các dấu cân đối, phần 2 là bất đẳng thức Poincaré (@thm:infl-poincare). Phần 3 là trường hợp dấu bằng của nó, vì một hàm có bậc không quá $1$ là một tổng của các hàm, mỗi hàm chỉ phụ thuộc vào một tọa độ. Phần 2 cũng là bất đẳng thức Efron-Stein, mà P8 trình bày.

::: example ex:infl-biased (Các bit lệch)
Cho $\Omega_i = \{a, b\}$ với $\pi_i(a) = p$ và $\pi_i(b) = 1 - p$. Cố định các tọa độ khác, và gọi $u$ và $v$ là các giá trị của $f$ tại $\omega_i = a$ và tại $\omega_i = b$. Khi đó $\mathbb{E}_i f = pu + (1 - p)v$, và $L_i f$ bằng $(1 - p)(u - v)$ tại $a$ và bằng $-p(u - v)$ tại $b$. Vậy

$$ \operatorname{Var}_i f = p(1 - p)^2 (u - v)^2 + (1 - p) p^2 (u - v)^2 = p(1 - p)(u - v)^2 . $$

Với hàm chỉ thị $f = 1_A$ của một tập, $(u - v)^2$ bằng $1$ khi việc đổi $\omega_i$ làm đổi giá trị của $f$, và bằng $0$ trong trường hợp ngược lại. Trong trường hợp thứ nhất, ta gọi $i$ là tọa độ then chốt tại $\omega$, và $\Pr$ là xác suất theo $\pi$. Vậy $\operatorname{Inf}_i[1_A] = p(1 - p) \Pr[i \text{ là tọa độ then chốt}]$, và phần 2 cho $\pi(A)(1 - \pi(A)) \le p(1 - p) \sum_i \Pr[i \text{ là tọa độ then chốt}]$.
:::

::: example ex:infl-multilinear (Các đa thức đa tuyến tính)
Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên thực độc lập với $\mathbb{E}[X_i] = 0$ và $\mathbb{E}[X_i^2] = 1$. Với $S \subseteq [n]$, đặt $X_S = \prod_{i \in S} X_i$, và cho $F = \sum_S c_S X_S$ với các số thực $c_S$. Khi đó

$$ \operatorname{Inf}_i[F] = \sum_{S \ni i} c_S^2 , \qquad \operatorname{Var}(F) = \sum_{S \ne \emptyset} c_S^2 . $$

Với một tích của các hàm của những tọa độ khác nhau, @thm:fub-tonelli và @thm:fub-fubini trên $\pi$ cho $\mathbb{E}[\prod_i h_i(X_i)] = \prod_i \mathbb{E}[h_i(X_i)]$ khi mỗi thừa số khả tích. Vậy $\mathbb{E}[X_S^2] = 1$, và $\mathbb{E}[X_S X_T] = 0$ với $S \ne T$, vì một tọa độ chỉ nằm trong một trong hai tập cho một thừa số $\mathbb{E}[X_i] = 0$. Các $X_S$ là trực chuẩn. Tiếp theo, $\mathbb{E}_i X_S$ bằng $0$ nếu $i \in S$ và bằng $X_S$ nếu $i \notin S$. Vậy $L_i F = \sum_{S \ni i} c_S X_S$, và $\operatorname{Inf}_i[F] = \mathbb{E}[(L_i F)^2] = \sum_{S \ni i} c_S^2$. Công thức của phương sai suy ra theo cùng cách. Với các dấu cân đối, đây là @prop:infl-fourier.
:::

Điều ta chưa biết: một hàm Boole cân bằng có thể có mọi độ ảnh hưởng cỡ $\frac{1}{n}$ hay không. Bất đẳng thức Poincaré cho phép điều đó, và các hàm bộ lạc, vốn gần cân bằng, chỉ còn cách một thừa số cỡ $\ln n$. Chương 7 chứng minh rằng câu trả lời là không.

::: check chk:infl-product

1. Trên hình lập phương với các dấu cân đối, $\mathbb{E}_i f$ và $\operatorname{Var}_i f$ là gì với $f = x_1 x_2$?
2. Cho $X_1, X_2$ độc lập và có phân phối đều trên $[0, 1]$, và $f = X_1 + X_2$. Tìm $\operatorname{Inf}_1[f]$ và $\operatorname{Var}(f)$.
3. Vì sao chứng minh của phần 2 cần thứ tự $1, \dots, n$ của các tọa độ, còn kết quả thì không cần?
:::

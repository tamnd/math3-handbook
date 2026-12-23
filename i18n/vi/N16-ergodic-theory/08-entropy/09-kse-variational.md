---
title: "Nguyên lý biến phân"
source: content/N16-ergodic-theory/08-entropy/09-kse-variational.md
source_hash: "8fad2736"
translator: agent
reviewed_by: ""
---

Cho $X$ là một không gian mêtric compact và $T : X \to X$ liên tục. Khi đó $T$ có hai loại entropy. [[topological-entropy|Entropy tôpô]] $h(T)$ của @def:chao-entropy đếm các quỹ đạo và không cần độ đo nào. Với mỗi $\mu \in M(X, T)$ có con số $h_\mu(T)$. Nó có thể nhỏ hơn $h(T)$ nhiều, vì một độ đo có thể bỏ qua hầu hết các quỹ đạo.

Nhắc lại rằng $s(n, \varepsilon)$ là cỡ lớn nhất của một tập $(n, \varepsilon)$-tách $E$: với hai điểm $x \neq y$ của $E$ có một $j < n$ sao cho $d(T^j x, T^j y) \ge \varepsilon$. Giới hạn trên của $\frac1n \log s(n, \varepsilon)$ khi $n \to \infty$ tăng tới $h(T)$ khi $\varepsilon \to 0$.

::: theorem thm:kse-variational (Nguyên lý biến phân)
Cho $T : X \to X$ là một ánh xạ liên tục của một không gian mêtric compact. Khi đó
$$ h(T) = \sup \{ h_\mu(T) : \mu \in M(X, T) \} . $$ {#eq:kse-variational}
Đây là **nguyên lý biến phân cho entropy**.
:::

::: proof
*Không độ đo nào có entropy lớn hơn $h(T)$.* Cho $\mu \in M(X, T)$ và cho $\xi = \{ A_1, \dots, A_k \}$ là một phân hoạch hữu hạn thành các tập Borel. Theo @thm:rmk-regular có các tập compact $K_i \subseteq A_i$ sao cho $K_0 = X \setminus (K_1 \cup \dots \cup K_k)$ có $\mu(K_0) \log k \le 1$. Đặt $\eta = \{ K_0, K_1, \dots, K_k \}$. Ô $K_i$ với $i \ge 1$ nằm trong $A_i$, nên chỉ $K_0$ góp phần vào $H(\xi \mid \eta)$. Theo phần 1 của @thm:kse-entropy-rules entropy này không quá $\mu(K_0) \log k \le 1$.

Các tập $U_i = K_0 \cup K_i$ với $1 \le i \le k$ là mở, vì phần bù của chúng là hợp của hữu hạn tập compact. Chúng phủ $X$. Gọi $\varepsilon$ là một số Lebesgue của phủ này (@thm:cpt-lebesgue-number): mỗi hình cầu mở bán kính $\varepsilon$ nằm trong một trong các $U_i$, nên nó gặp không quá hai ô của $\eta$. Gọi $E$ là một tập $(n, \varepsilon)$-tách có cỡ $s(n, \varepsilon)$. Vì không thể làm $E$ lớn hơn, với mỗi $x$ có một $y \in E$ sao cho $d(T^j x, T^j y) < \varepsilon$ với mọi $j < n$. Với một $y$ cố định, các điểm $x$ này nằm trong không quá $2^n$ ô của $\eta_0^{n-1}$. Vậy $\eta_0^{n-1}$ có không quá $2^n s(n, \varepsilon)$ ô khác rỗng, và
$$ h_\mu(T, \xi) \le h_\mu(T, \eta) + 1 \le \log 2 + h(T) + 1 . $$ {#eq:kse-goodwyn}
Do đó $h_\mu(T) \le h(T) + \log 2 + 1$ với mỗi ánh xạ $T$ và mỗi $\mu \in M(X, T)$. Hãy dùng điều này cho $T^m$. Một tập $(n, \varepsilon)$-tách đối với $T^m$ là $(mn, \varepsilon)$-tách đối với $T$, nên $h(T^m) \le m \, h(T)$. Cùng với phần 1 của @prop:kse-rules, ta được $m \, h_\mu(T) = h_\mu(T^m) \le m \, h(T) + \log 2 + 1$. Chia cho $m$ và cho $m \to \infty$.

*Có các độ đo với entropy gần $h(T)$ tùy ý.* Cho $\varepsilon > 0$. Ta tìm một $\mu \in M(X, T)$ với $h_\mu(T) \ge \limsup_n \frac1n \log s(n, \varepsilon)$, và như vậy là đủ. Gọi $E_n$ là một tập $(n, \varepsilon)$-tách có cỡ $s(n, \varepsilon)$. Gọi $\nu_n$ là độ đo xác suất cho mỗi điểm của $E_n$ cùng một khối lượng, và đặt
$$ \mu_n = \frac1n \sum_{i=0}^{n-1} T^i_* \nu_n . $$ {#eq:kse-misiurewicz-measure}
Chọn các số nguyên $n_1 < n_2 < \dots$ sao cho dọc theo chúng $\frac1n \log s(n, \varepsilon)$ dần tới giới hạn trên của nó, và sao cho $\mu_{n_l}$ hội tụ yếu tới một độ đo xác suất $\mu$. Theo @thm:wconv-prokhorov ta chọn được như vậy. Với $f \in C(X)$, các tích phân của $f \circ T$ và của $f$ đối với $\mu_n$ khác nhau không quá $\frac2n \lVert f \rVert_\infty$. Vậy $\mu$ là bất biến (@prop:uqe-integrals).

Tiếp theo ta cần một phân hoạch hữu hạn $\xi$ thành các tập có đường kính nhỏ hơn $\varepsilon$ mà biên có độ đo không đối với $\mu$. Với một điểm $x$, biên của hình cầu bán kính $t$ nằm trong mặt cầu $\{ d(x, \cdot) = t \}$. Các mặt cầu này rời nhau, nên chỉ đếm được mặt cầu trong số đó có độ đo dương. Với mỗi $x$, chọn một bán kính $t < \frac\varepsilon2$ có mặt cầu với độ đo $0$. Hữu hạn hình cầu trong số này phủ $X$, và ta làm cho chúng rời nhau bằng cách bỏ khỏi mỗi hình cầu những hình cầu trước nó. Gọi $k$ là số ô của $\xi$.

Hai điểm trong cùng một ô của $\xi_0^{n-1}$ có khoảng cách nhỏ hơn $\varepsilon$ tại mọi thời điểm $j < n$. Vậy một ô chứa không quá một điểm của $E_n$, và $H_{\nu_n}(\xi_0^{n-1}) = \log s(n, \varepsilon)$. Chỉ số dưới cho biết ta lấy entropy đối với độ đo nào.

Cố định $q \ge 1$ và cho $n > q$. Với mỗi $i$ thỏa mãn $0 \le i < q$, ta phủ các thời điểm $0, \dots, n - 1$ bằng các khối có độ dài $q$ bắt đầu tại $i, i + q, i + 2q, \dots$ và nằm trong $[0, n)$. Còn lại không quá $2q$ thời điểm, và mỗi thời điểm đó thêm không quá $\log k$. Theo @eq:kse-subadditive ta có
$$ \log s(n, \varepsilon) = H_{\nu_n}(\xi_0^{n-1}) \le \sum_{r} H_{\nu_n}\big( T^{-(i + rq)} \xi_0^{q-1} \big) + 2q \log k , $$
trong đó tổng chạy trên các khối (@fig:kse-tiling). Entropy của $T^{-p}\xi_0^{q-1}$ đối với $\nu_n$ là entropy của $\xi_0^{q-1}$ đối với $T^p_* \nu_n$. Cộng các bất đẳng thức này với $i = 0, \dots, q - 1$. Mỗi thời điểm $p \le n - q$ là điểm bắt đầu của đúng một khối. Vậy
$$ q \log s(n, \varepsilon) \le \sum_{p=0}^{n-1} H_{T^p_* \nu_n}(\xi_0^{q-1}) + 2q^2 \log k \le n \, H_{\mu_n}(\xi_0^{q-1}) + 2q^2 \log k . $$ {#eq:kse-tiling}
Bước cuối đúng vì $\phi$ lõm và $\mu_n$ là trung bình của các độ đo $T^p_* \nu_n$.

Chia cho $qn$ và cho $n = n_l$ dần tới vô cực. Biên của một ô của $\xi_0^{q-1}$ nằm trong hợp của các tập $T^{-j}(\partial A)$ với $A \in \xi$ và $j < q$. Đây là các tập có độ đo không đối với độ đo bất biến $\mu$. Vậy $\mu_{n_l}(C) \to \mu(C)$ với mỗi ô $C$ theo @thm:wconv-portmanteau, và
$$ \limsup_n \frac1n \log s(n, \varepsilon) \le \frac1q H_\mu(\xi_0^{q-1}) . $$
Bây giờ cho $q \to \infty$. Vế phải dần tới $h_\mu(T, \xi) \le h_\mu(T)$.
:::

::: figure fig:kse-tiling {fig=n16-kse-tiling width=0.85}
Các thời điểm $0, \dots, n - 1$ với $n = 23$ và các khối có độ dài $q = 5$, với mỗi điểm bắt đầu $i$. Các điểm riêng lẻ là các thời điểm mà không khối nào phủ. Mỗi thời điểm $p \le n - q$ là điểm bắt đầu của một khối trong một trong các hàng.
:::

::: definition def:kse-maximal-entropy (Độ đo có entropy cực đại)
Một độ đo $\mu \in M(X, T)$ với $h_\mu(T) = h(T)$ là một **độ đo có entropy cực đại**.
:::

Cận trên đúng này không nhất thiết đạt được.

::: example ex:kse-no-maximum (Một hệ không có độ đo có entropy cực đại)
Với $n \ge 2$ gọi $X_n$ là tập các dãy gồm các số $0$ và $1$ không có $n$ số $1$ liên tiếp, với một mêtric có đường kính không quá $1$. Cho $X$ gồm một điểm bất động $p$ và một bản sao của mỗi $X_n$. Trong bản sao của $X_n$ hãy chia các khoảng cách cho $n$. Mỗi điểm của nó có khoảng cách $\frac1n$ tới $p$. Các điểm của các bản sao của $X_n$ và $X_m$ với $n \ne m$ có khoảng cách $\frac1n + \frac1m$. Khi đó $X$ là một không gian mêtric compact, và các phép dịch của các bản sao cho một ánh xạ liên tục $T$ với $T(p) = p$.

*Entropy tôpô là $\log 2$.* Hãy lấy các từ có độ dài $kn$ có $0$ tại mỗi vị trí $n, 2n, \dots, kn$ và có ký hiệu tự do tại các vị trí khác. Chúng thuộc các dãy của $X_n$, và có $2^{k(n-1)}$ từ như vậy. Vậy $h(T) \ge (1 - \frac1n) \log 2$ với mỗi $n$. Ngược lại, cho $\varepsilon > 0$. Các bản sao với $\frac1n < \varepsilon$ ở lại trong hình cầu bán kính $\varepsilon$ quanh $p$. Chỉ còn lại hữu hạn bản sao. Trong mỗi bản sao đó, không quá $c \, 2^k$ điểm là đủ để ở $\varepsilon$-gần mỗi quỹ đạo trong $k$ bước, với $c$ không phụ thuộc $k$. Vậy $h(T) \le \log 2$.

*Không độ đo nào có entropy này.* Cho $\nu$ là bất biến. Nếu $\nu = \delta_p$, entropy của nó bằng $0$. Nếu không, $a = \nu(X_n) > 0$ với một $n$ nào đó. Gọi $\nu_n$ là thu hẹp trên $X_n$, chia cho $a$. Ký hiệu đầu tiên cho một phân hoạch sinh của $X_n$ có hai ô, và có không quá $2^n - 1$ từ có độ dài $n$ xuất hiện. Theo @prop:kse-rate ta có $h_{\nu_n}(T) \le \frac1n \log(2^n - 1) < \log 2$. Theo @exr:kse-affine và @thm:kse-variational ta có $h_\nu(T) \le a h_{\nu_n}(T) + (1 - a) \log 2 < \log 2$.
:::

## Các dịch con kiểu hữu hạn

Cho $A$ là một ma trận bất khả quy gồm các số $0$ và $1$ với các hàng $i = 1, \dots, k$. Không gian $\Sigma_A$ của @def:symb-sft gồm các dãy một phía $x$ thỏa mãn $A_{x_n x_{n+1}} = 1$ với mọi $n$. Entropy tôpô của nó là $\log \lambda$, trong đó $\lambda$ là giá trị Perron của $A$ (@thm:chao-sft-entropy). Độ đo nào có entropy này? Áp dụng @thm:man-perron-frobenius cho $A$ và chuyển vị của nó, ta được các vectơ $r > 0$ và $l > 0$ với $Ar = \lambda r$ và $lA = \lambda l$. Ta nhân chúng với các hằng số sao cho $\sum_i l_i r_i = 1$, và đặt
$$ P_{ij} = \frac{A_{ij} r_j}{\lambda r_i} , \qquad \pi_i = l_i r_i . $$ {#eq:kse-parry}
Các hàng của $P$ có tổng $1$ vì $Ar = \lambda r$, và $\pi P = \pi$ vì $lA = \lambda l$.

::: definition def:kse-parry (Độ đo Parry)
**Độ đo Parry** của $\Sigma_A$ là độ đo của phép dịch Markov của $P$ và $\pi$ trong @eq:kse-parry.
:::

::: proposition prop:kse-parry (Độ đo có entropy cực đại)
Cho $A$ là bất khả quy. Độ đo Parry là độ đo duy nhất có entropy cực đại của phép dịch trên $\Sigma_A$.
:::

::: proof
Cho $\nu$ là một độ đo xác suất bất biến trên $\Sigma_A$, và cho $\xi$ là phân hoạch theo $x_0$. Viết $\nu(i)$ và $\nu(ij)$ cho độ đo của các tập trụ của các từ $i$ và $ij$. Theo @prop:kse-rate và quy tắc dây chuyền ta có
$$ h_\nu(\sigma) = \lim_{n \to \infty} \big( H(\xi_0^n) - H(\xi_0^{n-1}) \big) \le H(\xi_0^1) - H(\xi) = -\sum_{i,j} \nu(ij) \log \frac{\nu(ij)}{\nu(i)} , $$ {#eq:kse-parry-one}
vì các hiệu này giảm. Với mỗi $i$ có $\nu(i) > 0$, các số $\frac{\nu(ij)}{\nu(i)}$ tạo thành một vectơ xác suất, và nó bằng $0$ ở nơi $P_{ij} = 0$. Bất đẳng thức Gibbs (@prop:ldev-gibbs) cho
$$ -\sum_{i,j} \nu(ij) \log \frac{\nu(ij)}{\nu(i)} \le -\sum_{i,j} \nu(ij) \log P_{ij} = \log \lambda + \sum_{i,j} \nu(ij) (\log r_i - \log r_j) = \log \lambda . $$ {#eq:kse-parry-two}
Tổng cuối bằng $0$, vì $\nu(i) = \sum_j \nu(ij)$ và, do $\nu$ bất biến, $\nu(j) = \sum_i \nu(ij)$.

Bây giờ giả sử $h_\nu(\sigma) = \log \lambda$. Khi đó cả hai bất đẳng thức là đẳng thức. Dấu bằng trong @eq:kse-parry-two cho $\nu(ij) = \nu(i) P_{ij}$ với mọi $i, j$. Vậy vectơ gồm các $\nu(i)$ là dừng đối với $P$. Ma trận $P$ bất khả quy, nên vectơ này là $\pi$ (@thm:man-perron-frobenius). Dấu bằng trong @eq:kse-parry-one nói rằng mọi hiệu đều bằng nhau. Hiệu $H(\xi_0^n) - H(\xi_0^{n-1})$ là entropy của $x_n$ khi biết $x_0, \dots, x_{n-1}$. Theo phần 4 của @thm:kse-entropy-rules, phân phối có điều kiện của $x_n$ chỉ phụ thuộc vào $x_{n-1}$. Vậy tập trụ của $x_0 \dots x_n$ có độ đo $\pi_{x_0} P_{x_0 x_1} \cdots P_{x_{n-1} x_n}$, và $\nu$ là độ đo Parry. Với chính độ đo Parry, mọi bất đẳng thức là đẳng thức.
:::

::: example ex:kse-golden-shift (Phép dịch tỉ số vàng)
Cho $A$ có các hàng $(1, 1)$ và $(1, 0)$: không có hai số một liền nhau. Với $\varphi = \frac{1 + \sqrt 5}{2}$ ta được $\lambda = \varphi$ và $r = l = (\varphi, 1)$, sai khác một thừa số. Vậy $P$ có các hàng $(\frac1\varphi, \frac{1}{\varphi^2}) = (0.6180, 0.3820)$ và $(1, 0)$, và $\pi = (0.7236, 0.2764)$. Entropy là $\log \varphi = 0.4812$. Một độ đo Markov bất biến trên $\Sigma_A$ có các hàng $(p, 1 - p)$ và $(1, 0)$, và có entropy $\frac{H(p, 1 - p)}{2 - p}$. @fig:kse-variational cho thấy hàm này.
:::

::: figure fig:kse-variational {fig=n16-kse-variational width=0.75}
Entropy của các độ đo Markov trên phép dịch tỉ số vàng. Giá trị lớn nhất là $\log \varphi = 0.4812$ tại $p = \frac1\varphi = 0.6180$, và nó bằng entropy tôpô.
:::

::: check chk:kse-variational
1. Độ đo Parry và entropy của nó là gì với phép dịch đầy đủ trên $k$ ký hiệu?
2. Phép quay của đường tròn theo $\alpha$ có entropy tôpô bằng $0$ (@prop:chao-rotation). Điều này nói gì về các độ đo bất biến của nó?
3. Trong nửa thứ hai của chứng minh, ta dùng $\mu(\partial A) = 0$ ở đâu?
:::

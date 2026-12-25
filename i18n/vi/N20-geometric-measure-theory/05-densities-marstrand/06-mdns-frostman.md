---
title: "Năng lượng và bổ đề Frostman"
source: content/N20-geometric-measure-theory/05-densities-marstrand/06-mdns-frostman.md
source_hash: "ee6b3fbd"
translator: agent
reviewed_by: ""
---

Nếu $\mu$ tập trung trên $A$ và các hình cầu nhỏ có ít khối lượng thì mọi phép phủ của $A$ cần nhiều tập. Đây là nguyên lý phân bố khối lượng (@thm:haus-mass-distribution). Với các tập compact, bổ đề Frostman nói rằng phương pháp này không bao giờ thất bại.

## Tải trên các hình lập phương nhị phân

Các *hình lập phương nhị phân* của $\mathbb{R}^n$ có cạnh $\ell = 2^{-k}$, $k \in \mathbb{Z}$, là các tích của các khoảng $[i 2^{-k}, (i + 1) 2^{-k})$ với $i \in \mathbb{Z}$. Hai hình như vậy rời nhau, hoặc một hình chứa hình kia. Ta viết $\ell(Q)$ cho cạnh của $Q$. Số $\ell(Q)^s$ là *dung lượng* của $Q$, tức là tải lớn nhất mà $Q$ có thể mang.

::: lemma lem:mdns-greedy (Đầy tải)
Cho $0 < s \le n$, và cho $Q_0$ là một hình lập phương nhị phân. Cho $I_1, I_2, \dots$ là các hình lập phương nhị phân rời nhau trong $Q_0$, với số lượng hữu hạn hoặc đếm được và ít nhất là một. Khi đó có các số $t_i \ge 0$ sao cho độ đo $\mu(B) = \sum_i t_i \, |B \cap I_i|$ thỏa mãn

1. Ta có $\mu(Q) \le \ell(Q)^s$ với mọi hình lập phương nhị phân $Q \subset Q_0$;
2. Ta có $\mu(Q_0) = \sum_j \ell(Q_j)^s$ với một số đếm được các hình lập phương nhị phân rời nhau $Q_j \subset Q_0$ có hợp chứa mọi $I_i$.

Vậy $\mu(Q_0) \ge \dfrac{2^s}{\omega_s n^{s/2}} \, \mathcal{H}^s_\infty \Big( \bigcup_i I_i \Big)$.
:::

::: proof
Ta chọn lần lượt từng số. Đặt $\mu_i(B) = \sum_{j \le i} t_j |B \cap I_j|$, và cho $t_i$ là số $t \ge 0$ lớn nhất thỏa mãn
$$ \mu_{i-1}(Q) + t \, |I_i| \le \ell(Q)^s \qquad \text{với mọi hình nhị phân } Q \text{ có } I_i \subset Q \subset Q_0 . $$
Đây là hữu hạn điều kiện, và $t = 0$ thỏa mãn chúng vì tải trước đó đã hợp lệ. Vậy $t_i$ tồn tại, và một trong các điều kiện trở thành đẳng thức. Hình lập phương $Q$ này *đầy tải*, tức là $\mu_i(Q) = \ell(Q)^s$.

*Phần 1.* Cho $Q \subset Q_0$ là một hình lập phương nhị phân. Nếu $Q$ chứa một vài hình $I_i$, hoặc nếu nó rời với tất cả các hình đó, thì $\mu_i(Q) \le \ell(Q)^s$ với mọi $i$ theo cách dựng, và $\mu(Q)$ là giới hạn. Nếu không, $Q$ là một phần thực sự của một $I_i$. Khi đó, vì $s \le n$, ta có
$$ \mu(Q) = \mu(I_i) \, \frac{\ell(Q)^n}{\ell(I_i)^n} \le \ell(I_i)^s \Big( \frac{\ell(Q)}{\ell(I_i)} \Big)^s = \ell(Q)^s . $$

*Phần 2.* Mỗi $I_i$ nằm trong một hình lập phương đầy tải, và nó nằm trong một hình lập phương đầy tải tối đại, vì tất cả đều ở trong $Q_0$. Các hình lập phương đầy tải tối đại $Q_j$ rời nhau, và chúng chứa mọi $I_i$. Do đó $\mu(Q_0) = \sum_j \mu(Q_j) = \sum_j \ell(Q_j)^s$. Đường kính của $Q_j$ là $\sqrt{n} \, \ell(Q_j)$. Vậy dung tích của hợp không quá $\frac{\omega_s}{2^s} n^{s/2} \sum_j \ell(Q_j)^s$.
:::

Theo phần 1, không tải nào có thể lớn hơn chi phí của một phép phủ, và ở đây hai số này bằng nhau. @fig:mdns-frostman cho thấy một ví dụ với $s = 1$ trong mặt phẳng. Một thứ tự khác có thể thay đổi tải của một hình vuông, nhưng không thay đổi tổng.

::: figure fig:mdns-frostman {fig=n20-mdns-frostman width=0.95}
(a) Một tập các hình vuông cạnh $\frac18$, và tải của mỗi hình tính theo đơn vị $\frac18$, với $s = 1$. Các đường đậm chỉ các hình vuông đầy tải lớn nhất. (b) Tải và dung lượng của mỗi hình vuông, theo từng mức. Tổng tải $\frac78$ là tổng $\frac12 + \frac14 + \frac18$ các cạnh của các hình vuông đầy tải lớn nhất.
:::

## Bổ đề Frostman

::: theorem thm:mdns-frostman (Bổ đề Frostman)
Cho $A \subset \mathbb{R}^n$ là compact và $s > 0$. Các điều sau tương đương.

1. Ta có $\mathcal{H}^s(A) > 0$.
2. Ta có $\mathcal{H}^s_\infty(A) > 0$.
3. Có một độ đo Radon $\mu$ trên $\mathbb{R}^n$ với $\mu(\mathbb{R}^n \setminus A) = 0$, $\mu(A) > 0$ và
$$ \mu(\overline{B}(x, r)) \le r^s \qquad \text{với mọi } x \in \mathbb{R}^n \text{ và } r > 0 . $$ {#eq:mdns-frostman}

Nếu các điều này đúng thì có thể chọn độ đo sao cho $\mu(A) \ge \dfrac{\mathcal{H}^s_\infty(A)}{2^{n+s} \, n^{s/2} \, \omega_s}$.
:::

Bước từ 2 sang 3 là **bổ đề Frostman**.

::: proof
*Từ 1 sang 2.* Giả sử $\mathcal{H}^s_\infty(A) = 0$. Với mọi $\varepsilon > 0$ có một phép phủ của $A$ với $\frac{\omega_s}{2^s} \sum_j (\operatorname{diam} U_j)^s < \varepsilon$. Mỗi đường kính nhỏ hơn $2 (\varepsilon/\omega_s)^{1/s}$. Vậy $\mathcal{H}^s_\delta(A) = 0$ với mọi $\delta > 0$, và $\mathcal{H}^s(A) = 0$.

*Từ 3 sang 1.* Cho $U$ là một tập đóng bị chặn chứa một điểm $x$, và đặt $d = \operatorname{diam} U$. Với $d > 0$ ta có $\mu(U) \le \mu(\overline{B}(x, d)) \le d^s$. Với $d = 0$, cho $r \to 0$ trong @eq:mdns-frostman, nên $\mu(U) = 0$. Bây giờ @thm:haus-mass-distribution với hằng số của N20 cho $\mathcal{H}^s(A) \ge \omega_s 2^{-s} \mu(A) > 0$.

*Từ 2 sang 3.* Nếu $s > n$ thì $\mathcal{H}^s(A) = 0$, và không có gì phải chứng minh. Cho $s \le n$. Sau một phép tịnh tiến, $A \subset Q_0 = [0, L)^n$ với $L$ là một lũy thừa của $2$. Với $k$ có $2^{-k} \le L$, cho $I_1, I_2, \dots$ là các hình lập phương nhị phân cạnh $2^{-k}$ có điểm chung với $A$. Có hữu hạn hình như vậy, và chúng phủ $A$. Cho $\mu_k$ là độ đo của @lem:mdns-greedy. Khi đó
$$ \frac{2^s}{\omega_s n^{s/2}} \, \mathcal{H}^s_\infty(A) \le \mu_k(\mathbb{R}^n) \le L^s . $$ {#eq:mdns-frostman-mass}

Ta ước lượng khối lượng của một hình cầu $\overline{B}(x, r)$. Cho $\ell$ là lũy thừa của $2$ với $2r < \ell \le 4r$. Theo mỗi tọa độ, hình cầu có bề rộng $2r < \ell$, nên nó gặp không quá $2$ trong các khoảng độ dài $\ell$. Do đó nó gặp không quá $2^n$ hình lập phương nhị phân cạnh $\ell$. Nếu $\ell \le L$ thì mỗi hình trong số đó có khối lượng không quá $\ell^s \le (4r)^s$. Nếu $\ell > L$ thì toàn bộ khối lượng không quá $L^s \le (4r)^s$. Trong cả hai trường hợp, $\mu_k(\overline{B}(x, r)) \le 2^n (4r)^s$.

Theo @thm:hcov-weak-compactness, một dãy con hội tụ yếu-sao tới một độ đo Radon $\mu'$. Mọi $\mu_k$ tập trung trên tập bị chặn $Q_0$. Vậy tổng khối lượng của chúng hội tụ tới tổng khối lượng của $\mu'$, như ta thấy với một hàm bằng $1$ trên $\overline{Q_0}$. Độ đo $\mu_k$ tập trung trên tập các điểm có khoảng cách không quá $\sqrt{n} \, 2^{-k}$ đến $A$. Một tập mở bị chặn có khoảng cách dương đến $A$ có độ đo $0$ khi $k$ lớn, và theo @prop:hcov-weak-limits, điều này cũng đúng cho $\mu'$. Vậy $\mu'(\mathbb{R}^n \setminus A) = 0$. Cũng mệnh đề đó cho $\mu'(B(x, r')) \le 2^n (4r')^s$ với mọi $r'$, và $r' \to r$ từ phía trên cho cận của hình cầu đóng.

Độ đo $\mu = 2^{-n-2s} \mu'$ thỏa mãn @eq:mdns-frostman, và cận dưới trong @eq:mdns-frostman-mass trở thành cận của $\mu(A)$.
:::

## Năng lượng

::: definition def:mdns-energy (Năng lượng)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$ với $\mu(\mathbb{R}^n) < \infty$ và cho $s > 0$. **Năng lượng của độ đo** $\mu$ bậc $s$ là
$$ I_s(\mu) = \int \int \frac{d\mu(x) \, d\mu(y)}{|x - y|^s} \in [0, \infty] , $$ {#eq:mdns-energy}
trong đó $|x - y|^{-s} = \infty$ khi $x = y$.
:::

Nếu $\mu$ có một điểm $x$ với $\mu(\{x\}) > 0$ thì $I_s(\mu) = \infty$.

::: example ex:mdns-segment-energy (Năng lượng của một đoạn thẳng)
Cho $\mu$ là độ đo Lebesgue trên $[0, 1]$. Với $0 < s < 1$ ta có
$$ I_s(\mu) = 2 \int_0^1 \int_0^x (x - y)^{-s} \, dy \, dx = 2 \int_0^1 \frac{x^{1-s}}{1 - s} \, dx = \frac{2}{(1 - s)(2 - s)} . $$
Với $s \ge 1$, tích phân bên trong là $\infty$ với mọi $x > 0$, nên $I_s(\mu) = \infty$.
:::

::: lemma lem:mdns-energy (Năng lượng, hình cầu và phép phủ)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$ với $0 < M = \mu(\mathbb{R}^n) < \infty$, và cho $s > 0$.

1. Nếu $\mu(\overline{B}(x, r)) \le b \, r^t$ với mọi $x$ và $r > 0$, trong đó $b$ và $t > s$ là các hằng số, thì $I_s(\mu) \le M^2 + \frac{b s}{t - s} M$.
2. Nếu $I_s(\mu) < \infty$ và $\mu(\mathbb{R}^n \setminus A) = 0$ với một tập Borel $A$ thì
$$ \mathcal{H}^s_\infty(A) \ge \frac{\omega_s}{2^s} \cdot \frac{M^2}{4 \, I_s(\mu)} . $$ {#eq:mdns-energy-content}
:::

::: proof
*Phần 1.* Với $x$ cố định, công thức bánh nhiều tầng (@prop:fub-layer-cake) cho
$$ \int \frac{d\mu(y)}{|x - y|^s} = \int_0^\infty \mu \{ y : |x - y|^{-s} > u \} \, du \le M + \int_1^\infty b \, u^{-t/s} \, du = M + \frac{b s}{t - s} , $$
trong đó ta đã dùng tổng khối lượng với $u \le 1$ và hình cầu bán kính $u^{-1/s}$ với $u > 1$. Lấy tích phân theo $x$.

*Phần 2.* Đặt $E = I_s(\mu)$ và $p(x) = \int |x - y|^{-s} \, d\mu(y)$. Tập $G = \{ x \in A : p(x) \le 2E/M \}$ có khối lượng ít nhất là $M/2$. Nếu không, $p > 2E/M$ trên một tập có khối lượng lớn hơn $M/2$, và năng lượng sẽ lớn hơn $E$. Cho $A \subset \bigcup_j U_j$. Ta có thể lấy các $U_j$ đóng, vì bao đóng có cùng đường kính. Với mỗi $j$ có $U_j \cap G \ne \emptyset$, chọn $x_j$ trong tập này, và đặt $d_j = \operatorname{diam} U_j$. Nếu $d_j > 0$ thì
$$ \frac{\mu(U_j)}{d_j^s} \le \int_{U_j} \frac{d\mu(y)}{|x_j - y|^s} \le \frac{2E}{M} . $$
Nếu $d_j = 0$ thì $\mu(U_j) = 0$, vì năng lượng hữu hạn loại trừ các khối lượng điểm. Ta cộng các cận này: $\frac M2 \le \mu(G) \le \frac{2E}{M} \sum_j d_j^s$. Vậy $\sum_j d_j^s \ge \frac{M^2}{4E}$ với mọi phép phủ.
:::

::: corollary cor:mdns-energy-dimension (Số chiều qua năng lượng)
Cho $A \subset \mathbb{R}^n$ là compact. Khi đó $\dim_H A$ là cận trên đúng của các số $s > 0$ sao cho có một độ đo Radon $\mu$ với $0 < \mu(A) < \infty$, $\mu(\mathbb{R}^n \setminus A) = 0$ và $I_s(\mu) < \infty$. Nếu không có $s$ nào như vậy thì cận trên đúng là $0$.
:::

::: proof
Nếu $I_s(\mu) < \infty$ với một độ đo như vậy thì $\mathcal{H}^s(A) \ge \mathcal{H}^s_\infty(A) > 0$ theo @lem:mdns-energy, nên $\dim_H A \ge s$. Ngược lại, cho $0 < s < \dim_H A$, và chọn $t$ với $s < t < \dim_H A$. Khi đó $\mathcal{H}^t(A) > 0$, và @thm:mdns-frostman cho một độ đo khác không trên $A$ với $\mu(\overline{B}(x, r)) \le r^t$. Theo phần thứ nhất của @lem:mdns-energy, năng lượng bậc $s$ của nó hữu hạn.
:::

Với chính $s = \dim_H A$, năng lượng bậc $s$ chỉ có thể hữu hạn khi $\mathcal{H}^s(A) = \infty$ (@exr:mdns-infinite-measure).

::: check chk:mdns-frostman
1. Với những $s$ nào, độ đo tự nhiên của tập Cantor thỏa mãn một cận $\nu(\overline{B}(x, r)) \le b \, r^s$?
2. Trong chứng minh của @thm:mdns-frostman, các độ đo $\mu_k$ không tập trung trên $A$. Vì sao giới hạn thì có?
3. Tính $I_{1/2}$ của độ đo Lebesgue trên $[0, L]$.
:::

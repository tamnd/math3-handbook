---
title: "Công thức Margulis-Russo"
source: content/D9-boolean-functions/08-sharp-thresholds/03-shth-russo.md
source_hash: "9b95eb9a"
translator: agent
reviewed_by: ""
---

Cho hai bit của $\{0, 1\}^2$ có độ lệch khác nhau: $x_1 = 1$ với xác suất $p_1$ và $x_2 = 1$ với xác suất $p_2$, độc lập. Với hàm OR, $A = \{ x : x \ne 0 \}$,

$$ \mu(A) = 1 - (1 - p_1)(1 - p_2) , \qquad \frac{\partial \mu(A)}{\partial p_1} = 1 - p_2 . $$

Số $1 - p_2$ là xác suất để $x_2 = 0$, nghĩa là xác suất để tọa độ $1$ là tọa độ then chốt đối với $A$. Khi $p_1$ tăng một chút, một số điểm đi vào $A$, nhưng việc đổi giá trị của $x_1$ chỉ có tác dụng tại những điểm như vậy. @fig:shth-russo cho thấy các đường mức của $\mu(A)$ trong hình vuông của tất cả các cặp $(p_1, p_2)$.

::: figure fig:shth-russo {fig=d9-shth-russo width=0.7}
Các đường mức $\mu(A) = 0.2$, $0.4$, $0.6$ và $0.8$ của hàm OR của hai bit, trong hình vuông của các cặp $(p_1, p_2)$. Tại điểm $(0.3, 0.3)$, mũi tên chỉ gradient $(1 - p_2, 1 - p_1) = (0.7, 0.7)$, vẽ với độ dài bằng $0.3$ độ dài của nó. Các thành phần của gradient là xác suất để tọa độ $1$ và tọa độ $2$ là tọa độ then chốt. Đường chéo nét đứt là đường thẳng $p_1 = p_2 = p$, trên đó $\mu(A) = \mu_p(A)$.
:::

Với một vectơ $\mathbf{p} = (p_1, \dots, p_n) \in [0, 1]^n$, cho $\mu_{\mathbf{p}}$ là độ đo tích trên $\{0, 1\}^n$ theo đó $x_i = 1$ với xác suất $p_i$, độc lập. Đây là @eq:corr-product viết bằng ngôn ngữ của các điểm. Viết $\Pr_{\mathbf{p}}$ cho các xác suất theo độ đo này. Định lý tiếp theo là **công thức Margulis-Russo**.

::: theorem thm:shth-margulis-russo (Công thức Margulis-Russo) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A \subseteq \{0, 1\}^n$.

1. Hàm $\mathbf{p} \mapsto \mu_{\mathbf{p}}(A)$ là một đa thức theo $p_1, \dots, p_n$ có bậc nhiều nhất là $1$ theo mỗi $p_i$. Với mỗi $i$ và mỗi $\mathbf{p} \in [0, 1]^n$,
$$ \frac{\partial \mu_{\mathbf{p}}(A)}{\partial p_i} = \Pr_{\mathbf{p}}[x^{i \to 1} \in A] - \Pr_{\mathbf{p}}[x^{i \to 0} \in A] . $$
2. Nếu $A$ là một tập trên, đạo hàm riêng này bằng $\Pr_{\mathbf{p}}[i \text{ là tọa độ then chốt đối với } A \text{ tại } x] \ge 0$.
3. Nếu $A$ là một tập trên, thì với $0 \le p \le 1$
$$ \frac{d}{dp} \mu_p(A) = \sum_{i = 1}^n \operatorname{Inf}_i^{(p)}[A] = \mathbf{I}^{(p)}[A] , $$ {#eq:shth-margulis-russo}
trong đó tại $p = 0$ và $p = 1$, đạo hàm là đạo hàm một phía, lần lượt bên phải và bên trái.
:::

::: proof
Phần 1. Theo định nghĩa của độ đo tích,
$$ \mu_{\mathbf{p}}(A) = \sum_{x \in A} \prod_{j = 1}^n p_j^{x_j} (1 - p_j)^{1 - x_j} , $$
với $0^0 = 1$. Mỗi tích có bậc nhiều nhất là $1$ theo mỗi $p_j$, nên tổng là một đa thức loại này. Cố định $i$. Các điểm $x^{i \to 0}$ và $x^{i \to 1}$ không phụ thuộc vào $x_i$, nên các số $a = \Pr_{\mathbf{p}}[x^{i \to 0} \in A]$ và $b = \Pr_{\mathbf{p}}[x^{i \to 1} \in A]$ không phụ thuộc vào $p_i$. Lấy điều kiện theo giá trị của $x_i$. Nếu $x_i = 0$ thì $x = x^{i \to 0}$, và nếu $x_i = 1$ thì $x = x^{i \to 1}$. Bit $x_i$ độc lập với các bit khác, nên

$$ \mu_{\mathbf{p}}(A) = (1 - p_i) \, a + p_i \, b . $$

Đẳng thức này đúng như một đồng nhất thức của các đa thức, nên đúng với mọi $\mathbf{p} \in [0, 1]^n$. Đạo hàm riêng của nó theo $p_i$ là $b - a$.

Phần 2. Viết $b - a = \mathbb{E}_{\mathbf{p}}[1_A(x^{i \to 1}) - 1_A(x^{i \to 0})]$. Vì $x^{i \to 0} \le x^{i \to 1}$ và $A$ là một tập trên, từ $x^{i \to 0} \in A$ ta được $x^{i \to 1} \in A$. Vậy hiệu bên trong kỳ vọng bằng $0$ hoặc $1$. Nó bằng $1$ khi và chỉ khi một trong hai điểm thuộc $A$ và điểm kia không thuộc $A$, nghĩa là khi $i$ là tọa độ then chốt tại $x$.

Phần 3. Hàm $p \mapsto \mu_p(A)$ là đa thức của phần 1 tại $p_1 = \dots = p_n = p$. Theo quy tắc dây chuyền, đạo hàm của nó là tổng các đạo hàm riêng tại $(p, \dots, p)$, và theo phần 2 tổng này bằng $\sum_i \operatorname{Inf}_i^{(p)}[A]$. Một đa thức khả vi trên $\mathbb{R}$, và thu hẹp của nó lên $[0, 1]$ có các đạo hàm một phía tại $0$ và $1$ bằng đạo hàm của đa thức tại các điểm đó.
:::

Tại $p = 0$, chỉ điểm $0$ có khối lượng, và với một tập trên không tầm thường, $\mathbf{I}^{(0)}[A]$ là số các $i$ có $e_i \in A$, trong đó $e_i$ có đúng một số $1$, tại vị trí $i$. Với hàm OR, số này là $n$, độ dốc của $1 - (1 - p)^n$ tại $0$. Với một tập không phải là tập trên, đạo hàm có thể âm. Hàm OR loại trừ (exclusive OR) của hai bit có $\mu_p = 2p(1 - p)$ và đạo hàm $2 - 4p$, trong khi $\mathbf{I}^{(p)} = 2$ (@exr:shth-signed).

::: example ex:shth-majority (Hàm đa số trên các bit lệch)
Cho $n = 2m + 1$ và cho $A$ là tập các điểm có ít nhất $m + 1$ số một. Tọa độ $i$ là tọa độ then chốt khi và chỉ khi $2m$ bit còn lại có $m$ số một. Vậy
$$ \frac{d}{dp} \mu_p(A) = n \binom{2m}{m} \big( p(1 - p) \big)^m . $$
Ánh xạ $x \mapsto 1 - x$ biến $A$ thành phần bù của nó và biến $\mu_p$ thành $\mu_{1 - p}$. Vậy $\mu_{1 - p}(A) = 1 - \mu_p(A)$, và $p_c = \frac{1}{2}$. Tại $p = \frac{1}{2}$, độ dốc là $n \binom{2m}{m} 4^{-m}$, tổng độ ảnh hưởng của $\mathrm{Maj}_n$ trong @eq:infl-majority-total. Với $n = 3$, $11$ và $101$, độ dốc này là $1.5$, $2.707$ và $8.039$. Các cửa sổ là $W(0.1) = 0.6084$, $0.3646$ và $0.1267$. @fig:shth-majority cho thấy ba đường cong.
:::

::: figure fig:shth-majority {fig=d9-shth-majority width=0.75}
Xác suất $\mu_p(A)$ với hàm đa số của $3$, $11$ và $101$ bit, cùng với hàm độc tài $\mu_p = p$ vẽ bằng nét chấm. Mọi đường cong đều đi qua $(\frac{1}{2}, \frac{1}{2})$. Độ dốc của chúng tại đó là $1$, $1.5$, $2.707$ và $8.039$, các tổng độ ảnh hưởng tại $p = \frac{1}{2}$.
:::

## Một cận đầu tiên cho mọi cửa sổ

Công thức này biến các kết quả về độ ảnh hưởng thành các kết quả về đường cong $\mu_p(A)$. Kết quả thứ nhất là bất đẳng thức Poincaré, @cor:shth-influence-fourier. Bất đẳng thức này đúng với mọi tập và cho một cận đúng với mọi tập trên. Viết $\operatorname{logit}(u) = \ln(u/(1 - u))$ với $0 < u < 1$.

::: corollary cor:shth-window (Không tập trên nào chậm hơn một hàm độc tài) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A$ là một tập trên không tầm thường, và viết $\mu(p) = \mu_p(A)$.

1. Với $0 < p < 1$, $p(1 - p) \, \mu'(p) \ge \mu(p) (1 - \mu(p))$.
2. Hàm $p \mapsto \operatorname{logit}(\mu(p)) - \operatorname{logit}(p)$ không giảm trên $(0, 1)$.
3. Với $0 < s < t < 1$, $\operatorname{logit}(p_t) - \operatorname{logit}(p_s) \le \operatorname{logit}(t) - \operatorname{logit}(s)$. Nói riêng, với $0 < \varepsilon < \frac{1}{2}$,
$$ \operatorname{logit}(p_{1 - \varepsilon}) - \operatorname{logit}(p_\varepsilon) \le 2 \ln \frac{1 - \varepsilon}{\varepsilon} . $$

Với hàm độc tài, các phần 1 và 3 là đẳng thức, và hàm trong phần 2 bằng $0$.
:::

::: proof
Phần 1. Theo @thm:shth-margulis-russo, $\mu'(p) = \mathbf{I}^{(p)}[A]$, và @cor:shth-influence-fourier cho $\mu(1 - \mu) \le p(1 - p) \, \mathbf{I}^{(p)}[A]$.

Phần 2. Trên $(0, 1)$ ta có $0 < \mu(p) < 1$, vì $\mu$ tăng ngặt từ $\mu(0) = 0$ đến $\mu(1) = 1$. Vậy $\operatorname{logit}(\mu(p))$ khả vi, với đạo hàm $\mu'/(\mu (1 - \mu))$. Theo phần 1, đạo hàm này ít nhất là $1/(p(1 - p))$, đạo hàm của $\operatorname{logit}(p)$. Vậy hiệu có đạo hàm $\ge 0$, và theo định lý giá trị trung bình, hiệu này không giảm.

Phần 3. Áp dụng phần 2 tại $p_s < p_t$. Vì $\mu(p_s) = s$ và $\mu(p_t) = t$, ta được $\operatorname{logit}(s) - \operatorname{logit}(p_s) \le \operatorname{logit}(t) - \operatorname{logit}(p_t)$. Với $s = \varepsilon$ và $t = 1 - \varepsilon$, $\operatorname{logit}(1 - \varepsilon) - \operatorname{logit}(\varepsilon) = 2 \ln((1 - \varepsilon)/\varepsilon)$. Với hàm độc tài, $\mu(p) = p$, và hai vế bằng nhau.
:::

Trên thang đo của $\operatorname{logit}(p)$, mọi tập trên không tầm thường đi lên từ $\varepsilon$ đến $1 - \varepsilon$ ít nhất cũng nhanh như hàm độc tài. Với $t = \frac{1}{2}$ và tỉ số cược $u/(1 - u)$, phần 3 cho

$$ \frac{p_{1 - \varepsilon}}{1 - p_{1 - \varepsilon}} \le \frac{1 - \varepsilon}{\varepsilon} \cdot \frac{p_c}{1 - p_c} , \qquad \frac{p_\varepsilon}{1 - p_\varepsilon} \ge \frac{\varepsilon}{1 - \varepsilon} \cdot \frac{p_c}{1 - p_c} . $$

Vậy với $p_c \le \frac{1}{2}$, cửa sổ nhiều nhất là $p_c$ nhân với một hằng số chỉ phụ thuộc vào $\varepsilon$. Đây là một dạng của định lý Bollobás và Thomason, mà Chương 12 của D4 phát biểu cho mọi tập trên sau @def:kkc-critical.

Cận của @cor:shth-window là chính xác với hàm độc tài. Một cận tốt hơn cần một lý do để $\mathbf{I}^{(p)}[A]$ lớn so với $\mu(1 - \mu)/(p(1 - p))$. Với hàm đa số, nhiều tọa độ cùng góp phần. Mục tiếp theo chứng minh rằng tính đối xứng buộc điều này xảy ra.

::: check chk:shth-russo

1. Cho $A = \{ x \in \{0, 1\}^3 : x_1 = 1 \text{ hoặc } x_2 = x_3 = 1 \}$. Tìm $\operatorname{Inf}_i^{(p)}[A]$ với $i = 1, 2, 3$, và kiểm tra @eq:shth-margulis-russo với $\mu_p(A)$.
2. Chứng minh của phần 2 của @thm:shth-margulis-russo dùng việc $A$ là một tập trên ở đâu?
3. Cho $A$ là một tập trên không tầm thường với $p_c = 0.01$. @cor:shth-window nói gì về $p_{0.9}$?
:::

---
title: "Tập nhỏ, tính không tuần hoàn và trường hợp đếm được"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/04-drmc-countable.md
source_hash: "9a5aff46"
translator: agent
reviewed_by: ""
---

Định lý Harris đòi hỏi một điều kiện chặn dưới trên toàn bộ tập mức $\{V \le R\}$ với $R > 2K/(1 - \gamma)$. Một độ trôi về một tập nhỏ là chưa đủ, ngay cả trên hai điểm. Hairer và Mattingly đưa ra ví dụ sau [@hairermattingly2011, Remark 3.3].

## Một xích tuần hoàn

Cho $E = \{0, 1\}$, $P(0, 1) = P(1, 0) = 1$ và $V(x) = 1 + x$. Khi đó $PV(0) = 2$ và $PV(1) = 1$, nên @eq:drmc-drift đúng với $\gamma = 1/2$ và $K = 3/2$. Ngoài ra $PV \le \frac12 V + \frac32 \mathbf{1}_{\{0\}}$, một độ trôi về tập $\{0\}$, và tập này là $(1, 1, \delta_1)$-nhỏ. Xích là tối giản, và phân phối bất biến của nó gán khối lượng $1/2$ cho mỗi điểm. Nhưng $P^n(0, \cdot)$ bằng $\delta_0$ với $n$ chẵn và bằng $\delta_1$ với $n$ lẻ, nên $d_{TV}(P^n(0, \cdot), \pi) = 1/2$ với mọi $n$. Ở đây $2K/(1 - \gamma) = 6$, và với $R > 6$ tập mức $\{V \le R\}$ là toàn bộ $E$, và đó không phải là một tập nhỏ (@exr:drmc-periodic). Xích này tuần hoàn, và tính tuần hoàn chính là điều mà một điều kiện chặn dưới trên tập mức loại trừ.

Trên một tập đếm được, tính không tuần hoàn cho một điều kiện chặn dưới như vậy, với một lũy thừa $P^m$ nào đó thay cho $P$. Điều này chứng minh định lý của P4 về độ trôi hình học (@prop:drift-geometric), định lý mà P4 chỉ phát biểu không chứng minh.

## Định lý cho trường hợp đếm được

Trong mục này $S$ là đếm được, mọi tập con của nó đều đo được, và $P$ là một ma trận chuyển trên $S$. Một phân phối trên $S$ là một hàm $\mu \ge 0$ với $\sum_y \mu(y) = 1$, và theo công thức của @sec:drmc-drift cho các mật độ đối với độ đo đếm,
$$ \rho_\beta(\mu_1, \mu_2) = \sum_{y \in S} (1 + \beta V(y)) \, |\mu_1(y) - \mu_2(y)| . $$ {#eq:drmc-rho-countable}

::: proposition prop:drmc-countable-geometric (Độ trôi hình học trên một tập đếm được) {lean="none: not in Mathlib; Mathlib has no recurrence theory for chains on countable sets"}
Cho $P$ tối giản và không tuần hoàn trên $S$. Cho $F \subseteq S$ hữu hạn và khác rỗng, $V : S \to [1, \infty)$, $0 < \lambda < 1$ và $0 \le b < \infty$ với
$$ PV \le \lambda V + b \mathbf{1}_F \quad \text{trên } S . $$
Khi đó $b > 0$, $P$ hồi quy dương, và phân phối dừng $\pi$ của nó có $\pi(V) \le b/(1 - \lambda)$. Cho $R = 2b/(1 - \lambda) + 1$. Có một số nguyên $m \ge 1$, một trạng thái $y_0$ và một số $\theta > 0$ với $P^m(x, y_0) \ge \theta/2$ với mọi $x$ có $V(x) \le R$. Cho $\beta$ và $\bar\alpha_m$ là các hằng số của @cor:drmc-m-step ứng với $\gamma = \lambda$, $K = b$, $R$ này, $\varepsilon = \theta/2$ và $\nu = \delta_{y_0}$. Khi đó với mọi $x \in S$ và $n \ge 0$,
$$ \sum_{y \in S} |P^n(x, y) - \pi(y)| \, V(y) \le C \, V(x) \, r^n , \qquad r = \bar\alpha_m^{1/m} , \quad C = \frac{(1 + \beta b)^{m-1}}{\beta \, \bar\alpha_m} \Bigl( 2 + \beta + \frac{\beta b}{1 - \lambda} \Bigr) . $$
:::

::: proof
*Kế hoạch.* (i) Tính không tuần hoàn và tính tối giản cho $N$ và $y_0$ với $P^n(z, y_0) > 0$ với mọi $z \in F$ và $n \ge N$. (ii) Độ trôi ở ngoài $F$ làm cho thời điểm chạm $\tau_F$ nhỏ khi xuất phát từ tập mức: $\mathbb{P}_x(\tau_F \ge k) \le R \lambda^k \le 1/2$. (iii) Gộp lại, chúng cho $P^{N+k}(x, y_0) \ge \theta/2$ trên tập mức. (iv) @cor:drmc-m-step cho tốc độ, và $V \ge 1$ biến trọng $1 + \beta V$ thành $V$.

*Hằng số $b$.* Nếu $b = 0$, thì $P^n V \le \lambda^n V \to 0$, mâu thuẫn với $P^n V \ge 1$. Vậy $b > 0$.

*Bước 1.* Cố định $y_0 \in S$, và cho $A = \{n \ge 1 : P^n(y_0, y_0) > 0\}$. Vì $P^{n + n'}(y_0, y_0) \ge P^n(y_0, y_0) P^{n'}(y_0, y_0)$, tập $A$ đóng với phép cộng, và ước chung lớn nhất của nó là chu kỳ tuần hoàn của $y_0$, tức là $1$. Theo @lem:markov-aperiodic-power, có $N_0$ sao cho $n \in A$ với mọi $n \ge N_0$. Theo tính tối giản, mỗi $z \in F$ có một $k_z \ge 0$ với $P^{k_z}(z, y_0) > 0$. Cho $N = N_0 + \max_{z \in F} k_z$, một số hữu hạn vì $F$ hữu hạn. Với $z \in F$ và $n \ge N$,
$$ P^n(z, y_0) \ge P^{k_z}(z, y_0) \, P^{n - k_z}(y_0, y_0) > 0 , $$
vì $n - k_z \ge N_0$.

*Bước 2.* Cho $\tau_F = \inf\{n \ge 0 : X_n \in F\}$. Ở ngoài $F$ độ trôi có dạng $PV \le \lambda V$, nên @eq:drift-exponential-moment cho $\mathbb{P}_x(\tau_F \ge k) \le V(x) \lambda^k$. Cho $k$ là số nguyên nhỏ nhất với $R \lambda^k \le 1/2$. Khi $V(x) \le R$, ta có $\mathbb{P}_x(\tau_F \le k) \ge 1/2$.

*Bước 3.* Cho $m = N + k$ và $\theta = \min\{P^n(z, y_0) : z \in F, \ N \le n \le N + k\}$, cực tiểu của hữu hạn số dương. Cho $V(x) \le R$. Các biến cố $\{\tau_F = j, X_j = z\}$ với $0 \le j \le k$ và $z \in F$ rời nhau và chỉ phụ thuộc vào $X_0, \ldots, X_j$. Theo tính chất Markov tại thời điểm $j$,
$$ P^m(x, y_0) \ge \sum_{j=0}^{k} \sum_{z \in F} \mathbb{P}_x(\tau_F = j, X_j = z) \, P^{m-j}(z, y_0) \ge \theta \, \mathbb{P}_x(\tau_F \le k) \ge \frac{\theta}{2} , $$
vì $N \le m - j \le N + k$. Vậy $\{V \le R\}$ là $(m, \theta/2, \delta_{y_0})$-nhỏ.

*Bước 4.* Độ trôi cho @eq:drmc-drift với $\gamma = \lambda$ và $K = b > 0$, và $R > 2b/(1 - \lambda)$. Theo @cor:drmc-m-step, $P$ có đúng một xác suất bất biến $\pi$, với $\pi(V) \le b/(1 - \lambda)$. Theo @thm:cmc-positive-recurrence, $P$ hồi quy dương và $\pi$ là phân phối dừng của nó. Theo @eq:drmc-rho-countable, $V \le (1 + \beta V)/\beta$ và @cor:drmc-m-step,
$$ \sum_y |P^n(x, y) - \pi(y)| \, V(y) \le \frac1\beta \rho_\beta(\delta_x P^n, \pi) \le \frac{(1 + \beta b)^{m-1}}{\beta} \, \bar\alpha_m^{\lfloor n/m \rfloor} \rho_\beta(\delta_x, \pi) . $$
Bây giờ $\bar\alpha_m^{\lfloor n/m \rfloor} \le \bar\alpha_m^{n/m - 1}$, và theo @eq:drmc-rho-point và $V(x) \ge 1$,
$$ \rho_\beta(\delta_x, \pi) \le 2 + \beta V(x) + \frac{\beta b}{1 - \lambda} \le \Bigl( 2 + \beta + \frac{\beta b}{1 - \lambda} \Bigr) V(x) . $$
:::

@fig:drmc-countable minh họa Bước 3 cho bước ngẫu nhiên dưới đây. Từ một trạng thái của tập mức, quỹ đạo đến $F$ không muộn hơn thời điểm $k$ với xác suất ít nhất $1/2$. Từ $F$, nó ở tại $y_0$ vào thời điểm $m$ với xác suất ít nhất $\theta$.

## Một bước ngẫu nhiên phản xạ

Cho $S = \{0, 1, 2, \ldots\}$, $0 < p < 1/2$ và $q = 1 - p$. Bước ngẫu nhiên đi từ $x$ đến $x + 1$ với xác suất $p$, và đến $\max(x - 1, 0)$ với xác suất $q$. Nó tối giản, và không tuần hoàn vì $P(0, 0) = q > 0$. Cho $z = \sqrt{q/p} > 1$ và $V(x) = z^x$. Với $x \ge 1$,
$$ PV(x) = p z^{x+1} + q z^{x-1} = (pz + q/z) \, V(x) = 2\sqrt{pq} \, V(x) , $$
và $PV(0) = q + pz$. Vậy độ trôi đúng với $F = \{0\}$, $\lambda = 2\sqrt{pq}$ và $b = q + pz - \lambda$. Trong Bước 1 lấy $y_0 = 0$: khi đó $P^n(0, 0) \ge q^n > 0$ với mọi $n \ge 0$, nên $N = 0$.

Với $p = 0.3$, chương trình cho $z = 1.5275$, $\lambda = 0.9165$, $b = 0.2417$ và $R = 6.7913$. Tập mức là $\{0, 1, 2, 3, 4\}$, và $k = m = 30$. Giá trị nhỏ nhất của $P^n(0, 0)$ với $0 \le n \le 30$ là $\theta = 0.5723$, nên $\varepsilon = 0.2862$. Với $P^{30}$, $\gamma^{30} = 0.0731$ và $K_{30} = 2.6838$, và $\varepsilon_0$ tốt nhất cho $\bar\alpha_{30} = 0.9669$ và $r = \bar\alpha_{30}^{1/30} = 0.99888$. Khoảng cách chính xác từ $0$, tính từ các lũy thừa của ma trận, là $d_{TV}(P^n(0, \cdot), \pi) = 1.71 \cdot 10^{-2}$ với $n = 10$, $5.21 \cdot 10^{-7}$ với $n = 100$ và $3.29 \cdot 10^{-11}$ với $n = 200$. Vậy nó giảm với tốc độ khoảng $(d_{200}/d_{100})^{1/100} = 0.908$ mỗi bước. Chứng minh cho một tốc độ hình học, nhưng là một tốc độ kém, vì điều kiện chặn dưới của $P^{30}$ bằng một điểm là yếu.

::: figure fig:drmc-countable {fig=c13-drmc-countable width=0.85}
Bước 3 của chứng minh cho bước ngẫu nhiên phản xạ với $p = 0.3$. Một quỹ đạo xuất phát trong tập mức $\{V \le R\} = \{0, \ldots, 4\}$ (tô bóng), chạm $F = \{0\}$ tại một thời điểm $j \le k = 30$, và ở tại $y_0 = 0$ vào thời điểm $m = 30$.
:::

## Định lý tổng quát

Trên một không gian tổng quát, độ trôi thường hướng về một tập nhỏ $C$. Khi đó Bước 3 cần một đường đi từ một tập mức của $V$ đến $C$ rồi tiếp tới một phân phối chung. Điều này cần nhiều lý thuyết hồi quy hơn những gì cuốn sách này xây dựng, nên ta phát biểu kết quả theo dạng của Roberts và Rosenthal.

::: theorem thm:drmc-meyn-tweedie (Tính ergodic hình học từ một độ trôi về một tập nhỏ) {lean="none: stated without proof; Mathlib has no recurrence theory for kernels"}
Cho $P$ là $\varphi$-tối giản (@def:gssc-phi-irreducible) và không tuần hoàn (@def:gssc-aperiodic), với một xác suất bất biến $\pi$. Cho $C \in \mathcal{E}$ là $(m, \varepsilon, \nu)$-nhỏ. Cho $V : E \to [1, \infty]$ đo được và hữu hạn tại ít nhất một điểm, và cho $0 < \lambda < 1$ và $b < \infty$ với $PV \le \lambda V + b \mathbf{1}_C$. Khi đó $P$ ergodic hình học. Hơn nữa, có $r < 1$ và một hằng số $c$ với
$$ \sup_{|\varphi| \le V} |P^n \varphi(x) - \pi(\varphi)| \le c \, V(x) \, r^n \qquad \text{với mọi } x \text{ và } n . $$
:::

Phần thứ nhất là Theorem 9 của [@robertsrosenthal2004]. Cận là Fact 10 của các tác giả, mà họ thu được từ các Theorem 15.0.1, 16.0.1 và 14.3.7 của Meyn và Tweedie và từ một bài báo nữa. Họ cũng lưu ý rằng $\pi(V) < \infty$. Theo ký hiệu của chương này, cận có dạng $\|P^n\varphi - \pi(\varphi)\|_{V} \le c \, r^n$ khi $\|\varphi\|_V \le 1$, với trọng $V$ thay cho $1 + \beta V$.

::: check chk:drmc-countable

1. Với bước ngẫu nhiên phản xạ với $p = 0.3$, hãy kiểm tra $\lambda = 0.9165$ và $V(4) \le R < V(5)$.
2. Trong Bước 1, vì sao $F$ cần phải hữu hạn?
3. Chỉ ra rằng bước ngẫu nhiên phản xạ với $p = 1/2$ không thỏa mãn điều kiện trôi hình học nào với $V \ge 1$ và một tập hữu hạn $F$. (Gợi ý: nó có hồi quy dương không?)
:::

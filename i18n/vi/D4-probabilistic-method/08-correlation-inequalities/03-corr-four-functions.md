---
title: Định lý bốn hàm
source: content/D4-probabilistic-method/08-correlation-inequalities/03-corr-four-functions.md
source_hash: "2c37be5f"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Harris so sánh $\mathcal{A} \cap \mathcal{B}$ với $\mathcal{A}$ và $\mathcal{B}$. Với các họ không đơn điệu, những họ khác thay thế cho giao. Với hai họ $\mathcal{A}, \mathcal{B}$ gồm các tập con của $[n]$, đặt
$$ \mathcal{A} \vee \mathcal{B} = \{ S \cup T : S \in \mathcal{A}, \ T \in \mathcal{B} \} , \qquad \mathcal{A} \wedge \mathcal{B} = \{ S \cap T : S \in \mathcal{A}, \ T \in \mathcal{B} \} , $$
lần lượt là họ các *hợp* và họ các *giao*. Với một hàm $\varphi \colon \mathcal{P}([n]) \to [0, \infty)$ và một họ $\mathcal{A}$, ta viết $\varphi(\mathcal{A}) = \sum_{S \in \mathcal{A}} \varphi(S)$, như với độ đo.

## Định lý

Chứng minh của định lý dưới đây dựa trên trường hợp một điểm, khi mỗi hàm chỉ có hai giá trị.

::: lemma lem:corr-four-one (Trường hợp một điểm)
Cho $\alpha_j, \beta_j, \gamma_j, \delta_j \ge 0$ với $j = 0, 1$, thỏa mãn
$$ \alpha_0 \beta_0 \le \gamma_0 \delta_0 , \quad \alpha_0 \beta_1 \le \gamma_1 \delta_0 , \quad \alpha_1 \beta_0 \le \gamma_1 \delta_0 , \quad \alpha_1 \beta_1 \le \gamma_1 \delta_1 . $$
Khi đó $(\alpha_0 + \alpha_1)(\beta_0 + \beta_1) \le (\gamma_0 + \gamma_1)(\delta_0 + \delta_1)$.
:::

::: proof
Đặt $a = \alpha_0 \beta_0$, $b = \alpha_1 \beta_1$, $c = \alpha_0 \beta_1$ và $d = \alpha_1 \beta_0$, khi đó $ab = cd$ và vế trái bằng $a + b + c + d$. Đặt $x = \gamma_1 \delta_0$. Nếu $x = 0$ thì $c = d = 0$, và vế trái bằng $a + b \le \gamma_0 \delta_0 + \gamma_1 \delta_1$, không vượt quá vế phải.

Cho $x > 0$. Khi đó $\gamma_1 > 0$ và $\delta_0 > 0$, và $\gamma_0 \delta_1 = (\gamma_0 \delta_0)(\gamma_1 \delta_1)/x \ge ab/x$. Vậy vế phải bằng
$$ \gamma_0 \delta_0 + \gamma_1 \delta_1 + \gamma_1 \delta_0 + \gamma_0 \delta_1 \ge a + b + x + \frac{ab}{x} = a + b + x + \frac{cd}{x} . $$
Vì $c \le x$ và $d \le x$, ta có $x + cd/x - c - d = (x - c)(x - d)/x \ge 0$. Vậy vế phải ít nhất là $a + b + c + d$.
:::

::: lean lem:corr-four-one
:::

**Định lý bốn hàm** của Ahlswede và Daykin, còn gọi là bất đẳng thức Ahlswede-Daykin, biến một bất đẳng thức tại mỗi cặp tập hợp thành một bất đẳng thức cho mỗi cặp họ.

::: theorem thm:corr-four-functions (Định lý bốn hàm)
Cho $n \ge 0$, và cho $\alpha, \beta, \gamma, \delta \colon \mathcal{P}([n]) \to [0, \infty)$ thỏa mãn
$$ \alpha(S) \, \beta(T) \le \gamma(S \cup T) \, \delta(S \cap T) \qquad \text{với mọi } S, T \subseteq [n] . $$ {#eq:corr-four-hyp}
Khi đó, với mọi họ $\mathcal{A}, \mathcal{B}$ gồm các tập con của $[n]$,
$$ \alpha(\mathcal{A}) \, \beta(\mathcal{B}) \le \gamma(\mathcal{A} \vee \mathcal{B}) \, \delta(\mathcal{A} \wedge \mathcal{B}) . $$ {#eq:corr-four}
:::

::: proof
Kế hoạch: đưa về trường hợp $\mathcal{A} = \mathcal{B} = \mathcal{P}([n])$, rồi quy nạp theo $n$ nhờ @lem:corr-four-one.

Trước hết là phép đưa về. Đặt $\alpha' = \alpha \, \mathbf{1}_{\mathcal{A}}$, $\beta' = \beta \, \mathbf{1}_{\mathcal{B}}$, $\gamma' = \gamma \, \mathbf{1}_{\mathcal{A} \vee \mathcal{B}}$ và $\delta' = \delta \, \mathbf{1}_{\mathcal{A} \wedge \mathcal{B}}$. Các hàm này thỏa mãn @eq:corr-four-hyp. Nếu $S \notin \mathcal{A}$ hoặc $T \notin \mathcal{B}$ thì vế trái bằng $0$. Nếu không thì $S \cup T \in \mathcal{A} \vee \mathcal{B}$ và $S \cap T \in \mathcal{A} \wedge \mathcal{B}$, nên cả hai vế không đổi giá trị. Bây giờ @eq:corr-four cho $\alpha, \beta, \gamma, \delta, \mathcal{A}, \mathcal{B}$ chính là trường hợp $\mathcal{A} = \mathcal{B} = \mathcal{P}([n])$ cho $\alpha', \beta', \gamma', \delta'$.

Vậy ta chứng minh $\alpha(\mathcal{P}([n])) \, \beta(\mathcal{P}([n])) \le \gamma(\mathcal{P}([n])) \, \delta(\mathcal{P}([n]))$ bằng quy nạp theo $n$. Với $n = 0$, đây là @eq:corr-four-hyp với $S = T = \emptyset$. Cho $n \ge 1$. Với mỗi $\varphi \in \{\alpha, \beta, \gamma, \delta\}$ và $S \subseteq [n - 1]$, đặt $\varphi^*(S) = \varphi(S) + \varphi(S \cup \{n\})$. Khi đó $\varphi^*(\mathcal{P}([n - 1])) = \varphi(\mathcal{P}([n]))$, và theo giả thiết quy nạp, chỉ cần chứng minh @eq:corr-four-hyp cho $\alpha^*, \beta^*, \gamma^*, \delta^*$ trên $\mathcal{P}([n - 1])$.

Cố định $S, T \subseteq [n - 1]$, và viết $S + n$ thay cho $S \cup \{n\}$. Áp dụng @lem:corr-four-one với $\alpha_0, \alpha_1$ là các giá trị của $\alpha$ tại $S$ và $S + n$, và với $\beta_0, \beta_1$ là các giá trị của $\beta$ tại $T$ và $T + n$. Lấy $\gamma_0, \gamma_1$ là các giá trị của $\gamma$ tại $S \cup T$ và $S \cup T + n$, và $\delta_0, \delta_1$ là các giá trị của $\delta$ tại $S \cap T$ và $S \cap T + n$. Bốn giả thiết của bổ đề chính là @eq:corr-four-hyp cho các cặp $(S, T)$, $(S, T + n)$, $(S + n, T)$ và $(S + n, T + n)$. Chẳng hạn $S \cup (T + n) = S \cup T + n$ và $S \cap (T + n) = S \cap T$, vì $n \notin S$. Bổ đề cho $\alpha^*(S) \, \beta^*(T) \le \gamma^*(S \cup T) \, \delta^*(S \cap T)$.
:::

::: lean thm:corr-four-functions
:::

@fig:corr-four-functions kiểm tra giả thiết bằng tay. Ở đây $\alpha(S) \beta(T) = f(S) g(T) \le f(S \cup T) \, g(S \cup T)$, vì $f$ và $g$ tăng. Chia cho $16$, kết luận trở thành $\mathbb{E}[f] \, \mathbb{E}[g] = 4 \le 4.5 = \mathbb{E}[fg]$ theo độ đo đều. @sec:corr-fkg biến ví dụ này thành một chứng minh.

::: figure fig:corr-four-functions {fig=d4-corr-four-functions width=1}
Bốn hàm $\alpha = f$, $\beta = g$, $\gamma = fg$ và $\delta = 1$ trên $\mathcal{P}([2])$, với các hàm tăng $f = (1, 2, 2, 3)$ và $g = (1, 1, 3, 3)$ trên $\emptyset, \{1\}, \{2\}, [2]$. (a) Các giá trị $(\alpha, \beta, \gamma, \delta)$ tại mỗi tập. (b) Giả thiết @eq:corr-four-hyp tại mỗi cặp trong $16$ cặp $(S, T)$, với $6$ đẳng thức được tô màu nhấn. Kết luận cho $\mathcal{A} = \mathcal{B} = \mathcal{P}([2])$ là $8 \cdot 8 = 64 \le 72 = 18 \cdot 4$.
:::

## Hàm log-siêu môđula

Trường hợp $\alpha = \beta = \gamma = \delta$ có một tên riêng.

::: definition def:corr-log-supermodular (Hàm log-siêu môđula)
Cho $n \ge 0$. Một hàm $\varphi \colon \mathcal{P}([n]) \to [0, \infty)$ là một **hàm log-siêu môđula** khi
$$ \varphi(S) \, \varphi(T) \le \varphi(S \cup T) \, \varphi(S \cap T) \qquad \text{với mọi } S, T \subseteq [n] . $$ {#eq:corr-lsm}
Một độ đo trên $\mathcal{P}([n])$ là log-siêu môđula khi nó là một hàm log-siêu môđula.
:::

::: lean def:corr-log-supermodular
:::

Khi $\varphi > 0$, điều kiện này nói rằng $\log \varphi(S \cup T) + \log \varphi(S \cap T) \ge \log \varphi(S) + \log \varphi(T)$, tức là $\log \varphi$ *siêu môđula*. Nếu $S \subseteq T$ thì @eq:corr-lsm là một đẳng thức, nên điều kiện chỉ có nội dung với các tập không so sánh được.

Mỗi độ đo tích đều log-siêu môđula, với dấu bằng trong @eq:corr-lsm. Với $\varphi = \mu_p$, một điểm $i$ đóng góp cùng một thừa số cho cả hai vế của @eq:corr-lsm. Thừa số đó là $p_i^2$ nếu $i \in S \cap T$, là $p_i (1 - p_i)$ nếu $i$ thuộc đúng một trong hai tập $S, T$, và là $(1 - p_i)^2$ nếu $i$ không thuộc tập nào. Với các độ đo dương, điều ngược lại cũng đúng (@exr:corr-product-lsm). Một hàm có $\varphi(\{1\}) \, \varphi(\{2\}) > \varphi([2]) \, \varphi(\emptyset)$ thì không log-siêu môđula, chẳng hạn hàm chỉ thị của họ các tập có kích thước $1$.

Với một hàm log-siêu môđula $\varphi$, @thm:corr-four-functions với bốn bản sao của $\varphi$ cho $\varphi(\mathcal{A}) \, \varphi(\mathcal{B}) \le \varphi(\mathcal{A} \vee \mathcal{B}) \, \varphi(\mathcal{A} \wedge \mathcal{B})$ với mọi họ. Với $\varphi = 1$, đây là một khẳng định về kích thước của các họ.

::: corollary cor:corr-daykin (Bất đẳng thức Daykin)
Cho $n \ge 0$. Với mọi họ $\mathcal{A}, \mathcal{B}$ gồm các tập con của $[n]$,
$$ |\mathcal{A}| \, |\mathcal{B}| \le |\mathcal{A} \vee \mathcal{B}| \, |\mathcal{A} \wedge \mathcal{B}| . $$ {#eq:corr-daykin}
:::

::: proof
Hàm $\varphi = 1$ thỏa mãn @eq:corr-four-hyp với $\alpha = \beta = \gamma = \delta = \varphi$, và $\varphi(\mathcal{A}) = |\mathcal{A}|$. Áp dụng @thm:corr-four-functions.
:::

::: lean cor:corr-daykin
:::

@fig:corr-daykin cho một ví dụ. Với hai tập dưới, @cor:corr-daykin lại cho dạng Kleitman @eq:corr-kleitman, như @exr:corr-daykin-downsets chỉ ra.

::: figure fig:corr-daykin {fig=d4-corr-daykin width=1}
(a) Các họ $\mathcal{A} = \{1, 12, 13\}$ và $\mathcal{B} = \{2, 12, 23\}$ trên hình lập phương $\mathcal{P}([3])$. (b) Họ các hợp $\mathcal{A} \vee \mathcal{B} = \{12, 123\}$ và họ các giao $\mathcal{A} \wedge \mathcal{B} = \{\emptyset, 1, 2, 3, 12\}$. Khi đó $|\mathcal{A}| \, |\mathcal{B}| = 9 \le 2 \cdot 5$.
:::

## Kiểm tra định lý bằng chương trình

Gói kiểm tra giả thiết tại cả $4^n$ cặp tập hợp rồi so sánh hai vế của @eq:corr-four. Một sai số tương đối cho phép hấp thụ sai số làm tròn của các tích.

::: algorithm alg:corr-check-four (Kiểm tra định lý bốn hàm)
1. với mỗi cặp $(S, T)$ gồm các tập con của $[n]$, so sánh $\alpha(S) \beta(T)$ với $\gamma(S \cup T) \delta(S \cap T)$, và ghi nhận một vi phạm khi vế trái lớn hơn
2. lập các họ $\mathcal{A} \vee \mathcal{B}$ và $\mathcal{A} \wedge \mathcal{B}$
3. trả về việc giả thiết có đúng hay không, cùng hai vế của @eq:corr-four
:::

```go file=examples/D4/correlation/correlation.go region=check-four
hyp = true
for s := range alpha {
    for t := range beta {
        if alpha[s]*beta[t] > gamma[s|t]*delta[s&t]*(1+tol) {
            hyp = false // a pair (S, T) breaks the hypothesis
        }
    }
}
lhs = sumOn(alpha, a) * sumOn(beta, b)
rhs = sumOn(gamma, Join(a, b)) * sumOn(delta, Meet(a, b))
return hyp, lhs, rhs
```

Bài kiểm thử rút ngẫu nhiên $\alpha$, $\beta$ và $\delta$, và lấy mỗi $\gamma(C)$ ít nhất bằng giá trị lớn nhất của $\alpha(S) \beta(T)/\delta(S \cap T)$ với $S \cup T = C$. Kết luận đúng trên $1000$ trường hợp như vậy với các họ ngẫu nhiên. Dữ liệu $\alpha = (1, 2)$ và $\beta = \gamma = \delta = (1, 1)$ trên $\mathcal{P}([1])$ vi phạm giả thiết, và chương trình phát hiện điều đó.

::: check chk:corr-four-functions
1. Tìm $\mathcal{A} \vee \mathcal{B}$ và $\mathcal{A} \wedge \mathcal{B}$ với $\mathcal{A} = \{\emptyset\}$ và một họ $\mathcal{B}$ bất kỳ. Khi đó @eq:corr-daykin nói gì?
2. Giả thiết nào trong bốn giả thiết của @lem:corr-four-one không thỏa mãn khi $\alpha_0 = \alpha_1 = \beta_0 = \beta_1 = 1$, $\gamma = (1, 1)$ và $\delta = (2, 0)$? Kết luận có đúng không?
3. Hàm $\varphi(S) = 2^{|S|^2}$ trên $\mathcal{P}([n])$ có log-siêu môđula không?
:::

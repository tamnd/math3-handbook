---
title: Hội tụ về phân phối dừng
source: content/P1-probability/12-markov/07-markov-convergence.md
source_hash: "cf2e2f74"
translator: agent
reviewed_by: ""
---

Các phân phối trong @fig:n-step tiến đến phân phối dừng, còn trong @fig:periodic-chain thì không. Mục này chứng minh rằng phân phối của một xích hữu hạn tối giản không tuần hoàn hội tụ về phân phối dừng của nó từ mọi điểm xuất phát. Chứng minh không dùng ma trận hay trị riêng. Nó chạy hai bản sao của xích cho đến khi chúng gặp nhau, một ý tưởng của Wolfgang Doeblin từ năm 1938 [@doeblin1938].

## Khoảng cách giữa các phân phối

::: definition def:total-variation (Khoảng cách biến phân toàn phần)
**Khoảng cách biến phân toàn phần** giữa hai phân phối $\mu$ và $\nu$ trên $S$ là
$$ d_{TV}(\mu, \nu) = \max_{B \subseteq S} |\mu(B) - \nu(B)| . $$
:::

Khoảng cách là hiệu lớn nhất giữa các xác suất mà hai phân phối gán cho một biến cố. Nó nằm giữa 0 và 1. Nó bằng 0 chỉ khi $\mu = \nu$, và nó bằng 1 khi hai phân phối sống trên hai tập rời nhau. Khi $S$ vô hạn, giá trị lớn nhất là một cận trên đúng, nhưng mệnh đề tiếp theo cho thấy nó đạt được.

::: proposition prop:markov-tv-formula (Một công thức cho khoảng cách)
Cho $B^* = \{i : \mu(i) > \nu(i)\}$. Khi đó
$$ d_{TV}(\mu, \nu) = \mu(B^*) - \nu(B^*) = \frac12 \sum_{i \in S} |\mu(i) - \nu(i)| . $$ {#eq:markov-tv}
:::

::: proof
Cho $B$ là một biến cố. Các điểm của $B$ nằm ngoài $B^*$ có $\mu(i) - \nu(i) \le 0$, và các điểm của $B^*$ nằm ngoài $B$ có $\mu(i) - \nu(i) > 0$. Vậy
$$ \mu(B) - \nu(B) \le \sum_{i \in B \cap B^*} (\mu(i) - \nu(i)) \le \sum_{i \in B^*} (\mu(i) - \nu(i)) = \mu(B^*) - \nu(B^*) . $$
Cùng lập luận với vai trò của $\mu$ và $\nu$ đổi chỗ cho $\nu(B) - \mu(B) \le \nu(C) - \mu(C)$ với phần bù $C$ của $B^*$. Cả hai phân phối có tổng khối lượng 1, nên $\nu(C) - \mu(C) = \mu(B^*) - \nu(B^*)$. Điều này chứng minh đẳng thức thứ nhất, và biến cố $B^*$ đạt giá trị lớn nhất. Với đẳng thức thứ hai, $\sum_i |\mu(i) - \nu(i)|$ là tổng theo $B^*$ của $\mu(i) - \nu(i)$ cộng với tổng theo $C$ của $\nu(i) - \mu(i)$, và hai tổng này bằng nhau.
:::

Hàm `TV` của gói Go tính @eq:markov-tv. Trong xích thời tiết, các phân phối sau một bước từ nắng và từ mưa là $(0.7, 0.2, 0.1)$ và $(0.2, 0.3, 0.5)$. Khoảng cách của chúng là $\frac12 (0.5 + 0.1 + 0.4) = 0.5$, đạt được tại biến cố “nắng”.

## Ghép cặp

::: definition def:coupling (Ghép cặp)
Một **ghép cặp** của hai phân phối $\mu$ và $\nu$ trên $S$ là một cặp $(X, Y)$ các biến ngẫu nhiên trên cùng một không gian xác suất, với $X \sim \mu$ và $Y \sim \nu$.
:::

Mỗi cặp phân phối có một ghép cặp: lấy $X$ và $Y$ độc lập. Các ghép cặp khác làm cho $X$ và $Y$ bằng nhau thường xuyên nhất có thể.

::: lemma lem:coupling-inequality (Bất đẳng thức ghép cặp)
Nếu $(X, Y)$ là một ghép cặp của $\mu$ và $\nu$ thì $d_{TV}(\mu, \nu) \le \mathbb{P}(X \ne Y)$.
:::

::: proof
Với mọi biến cố $B$,
$$ \mu(B) - \nu(B) = \mathbb{P}(X \in B) - \mathbb{P}(Y \in B) \le \mathbb{P}(X \in B, Y \notin B) \le \mathbb{P}(X \ne Y) , $$
vì $\{X \in B\}$ chứa trong hợp của $\{X \in B, Y \notin B\}$ và $\{Y \in B\}$. Đổi chỗ $X$ và $Y$ cho dấu còn lại.
:::

Để chặn khoảng cách giữa hai phân phối, hãy xây dựng hai biến có các phân phối này và bằng nhau với xác suất cao. Với xích Markov, các biến là hai bản sao của xích.

## Định lý hội tụ

::: theorem thm:markov-convergence (Định lý hội tụ)
Cho $P$ là ma trận chuyển của một xích tối giản không tuần hoàn trên một tập hữu hạn $S$, với phân phối dừng $\pi$. Có các hằng số $C$ và $\alpha < 1$ với
$$ d_{TV}(\mu P^n, \pi) \le C \alpha^n $$
với mọi phân phối ban đầu $\mu$ và mọi $n \ge 0$. Đặc biệt, $P^n(i, j) \to \pi(j)$ với mọi trạng thái $i$ và $j$.
:::

::: proof
Cho $\nu$ là một phân phối bất kỳ trên $S$. Cho $(X_n)$ là xích từ $\mu$ và $(Y_n)$ là xích từ $\nu$, độc lập với nhau. Cặp $W_n = (X_n, Y_n)$ là một xích Markov trên $S \times S$ với ma trận chuyển
$$ Q\big((x, y), (x', y')\big) = P(x, x') \, P(y, y') , $$
vì theo @prop:markov-path xác suất của một đường đi của cặp là tích các xác suất đường đi của hai thành phần. Theo quy nạp, $Q^n((x, y), (x', y')) = P^n(x, x') P^n(y, y')$. Theo @prop:markov-positive-power có một $n_0$ với $P^n > 0$ ở mọi phần tử khi $n \ge n_0$, nên $Q^{n_0}$ dương ở mọi phần tử và xích cặp là tối giản. Cố định một trạng thái $k$, và cho $T$ là thời điểm $n$ đầu tiên với $X_n = Y_n$. Khi đó $T \le H_{(k, k)}$, thời điểm chạm trạng thái $(k, k)$ của xích cặp. Theo @lem:markov-geometric-tail cho xích cặp, có $m$ và $\varepsilon > 0$ với $\mathbb{P}(T > tm) \le (1 - \varepsilon)^t$.

Tại thời điểm $T$ hai bản sao ở cùng một trạng thái, và từ đó trở đi chúng có cùng phân phối tương lai. Chính xác hơn: cho $m \le n$ và $l, j \in S$. Biến cố $\{T = m, X_m = l\}$ chỉ phụ thuộc vào $W_0, \dots, W_m$, và nó chứa trong $\{W_m = (l, l)\}$. Biết biến cố đó, cặp bắt đầu lại tại $(l, l)$ theo @prop:markov-restart, nên cả $X_n$ và $Y_n$ bằng $j$ với xác suất $P^{n-m}(l, j)$. Cộng theo $m \le n$ và $l$:
$$ \mathbb{P}(X_n = j, \ T \le n) = \mathbb{P}(Y_n = j, \ T \le n) . $$
Vậy các phân phối của $X_n$ và $Y_n$ chỉ khác nhau qua biến cố $\{T > n\}$:
$$ \sum_j |\mathbb{P}(X_n = j) - \mathbb{P}(Y_n = j)| = \sum_j |\mathbb{P}(X_n = j, T > n) - \mathbb{P}(Y_n = j, T > n)| \le 2 \, \mathbb{P}(T > n) . $$
Theo @prop:markov-tv-formula, $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$. Bây giờ lấy $\nu = \pi$, nên $\nu P^n = \pi$. Với $tm \le n < (t + 1) m$,
$$ d_{TV}(\mu P^n, \pi) \le (1 - \varepsilon)^t \le \frac{1}{1 - \varepsilon} \big((1 - \varepsilon)^{1/m}\big)^n , $$
đây là khẳng định với $C = \frac{1}{1 - \varepsilon}$ và $\alpha = (1 - \varepsilon)^{1/m}$. Các hằng số $m$ và $\varepsilon$ của bổ đề đúng với mọi điểm xuất phát của xích cặp, nên $C$ và $\alpha$ không phụ thuộc vào $\mu$. Với $\mu$ là khối lượng điểm tại $i$, $|P^n(i, j) - \pi(j)| \le d_{TV}(\mu P^n, \pi) \to 0$.
:::

Chứng minh cho nhiều hơn sự hội tụ: $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$ với hai điểm xuất phát bất kỳ. @exr:markov-coupling-glue xây dựng ghép cặp của bổ đề đứng sau bất đẳng thức này: một xích đi theo $Y$ cho đến thời điểm $T$ và theo $X$ sau đó lại là một xích từ $\nu$, và nó khác $X_n$ chỉ khi $T > n$.

Hàm `CouplingTime` của gói Go chạy hai bản sao cho đến khi chúng gặp nhau.

```go file=examples/P1/markov/markov.go region=coupling
for t := 0; t <= maxSteps; t++ {
    if x == y {
        return t // from now on the two copies move together
    }
    x, y = c.Step(rng, x), c.Step(rng, y)
}
return -1
```

::: example ex:markov-coupling-weather (Ghép cặp hai xích thời tiết)
Cho một bản sao của xích thời tiết bắt đầu tại nắng và một bản sao tại mưa. @fig:coupling cho thấy một lần chạy, trong đó chúng gặp nhau tại thời điểm 6, và đuôi chính xác $\mathbb{P}(T > n)$, tính từ xích cặp trên 6 cặp với $x \ne y$. Thời điểm gặp trung bình là $\mathbb{E}[T] = 3.572$, và $\mathbb{P}(T > 5) = 0.1886$. Phép kiểm thử `TestCoupling` chạy $10^5$ cặp và tìm được trung bình $3.567$ và tỉ lệ $0.1877$ các cặp chưa gặp nhau tại thời điểm 5. Khoảng cách giữa hai phân phối sau $n$ bước là $0.5$ tại $n = 1$, $0.24$ tại $n = 2$ và $0.0256$ tại $n = 5$, thấp hơn nhiều so với $\mathbb{P}(T > 5)$. Các bản sao độc lập là một ghép cặp kém: chúng chỉ gặp nhau một cách tình cờ. Một ghép cặp tốt hơn làm cho cận chặt hơn.
:::

::: figure fig:coupling {fig=p1-coupling width=1}
(a) Hai bản sao của xích thời tiết, từ nắng và từ mưa (S, C, R cho nắng, nhiều mây, mưa). Chúng di chuyển độc lập cho đến lần đầu tiên chung một trạng thái, tại $T = 6$, và cùng nhau sau đó. (b) Trên thang lôga, đuôi $\mathbb{P}(T > n)$ của thời điểm gặp (các chấm) và khoảng cách $d_n$ giữa các phân phối sau $n$ bước từ nắng và từ mưa (các vòng tròn). Bất đẳng thức ghép cặp đặt mỗi vòng tròn dưới chấm của nó. Khoảng cách bằng $0.5$, $0.24$ và $0.0121$ tại $n = 1$, 2 và 6.
:::

@fig:convergence-tv cho thấy khoảng cách đến phân phối dừng của xích thời tiết và của xích Ehrenfest. Với xích thời tiết từ nắng, nó bằng $0.01196$ tại $n = 5$, $2.837 \cdot 10^{-4}$ tại $n = 10$ và $1.597 \cdot 10^{-7}$ tại $n = 20$. Các giá trị này giảm khoảng theo hệ số $\lambda_2 = 0.4732$ mỗi bước, trị riêng thứ hai của Mục 2. Chứng minh bằng ghép cặp cho một tốc độ $\alpha < 1$ nào đó, và các trị riêng cho tốc độ tốt nhất.

::: figure fig:convergence-tv {fig=p1-convergence-tv width=1}
Khoảng cách $d_{TV}(\mu P^n, \pi)$ trên thang lôga. (a) Xích thời tiết từ mỗi trạng thái của nó, với đường nét đứt $\lambda_2^n$, $\lambda_2 = 0.4732$. Từ nắng, khoảng cách bằng $0.01196$ tại $n = 5$ và $1.597 \cdot 10^{-7}$ tại $n = 20$. (b) Xích Ehrenfest với 3 quả bóng từ trạng thái 0 (các vòng tròn) có chu kỳ 2, và khoảng cách của nó giữ ở $\frac12$ với $n \ge 2$. Xích lười $\frac12 (P + I)$ (các chấm) là không tuần hoàn, và khoảng cách của nó giảm như $\left(\frac23\right)^n$; nó bằng $\frac{8}{81}$ tại $n = 5$.
:::

Xích Ehrenfest tuần hoàn cho thấy vì sao định lý cần tính không tuần hoàn. Từ 0, tại mỗi thời điểm chẵn xích ở trong $\{0, 2\}$, tập có xác suất dừng $\frac18 + \frac38 = \frac12$, nên khoảng cách ít nhất là $\frac12$. Hai bản sao từ 0 và từ 1 không bao giờ gặp nhau: các trạng thái của chúng luôn khác tính chẵn lẻ. Xích lười ở yên với xác suất $\frac12$, các bản sao có thể gặp nhau, và khoảng cách tiến đến 0.

Bao nhiêu bước làm cho khoảng cách nhỏ? Thời gian trộn là $n$ đầu tiên với $d_{TV}(\mu P^n, \pi) \le \frac14$ với mọi điểm xuất phát $\mu$. Đó là câu hỏi chính của lý thuyết hiện đại về xích Markov, trong cuốn sách của David Levin, Yuval Peres và Elizabeth Wilmer [@levin2017]. Một câu trả lời nổi tiếng: khoảng 7 lần xáo bài kiểu riffle trộn đều một bộ bài 52 lá.

::: pitfall pit:markov-convergence-path
Định lý nói về các phân phối, không nói về các đường đi. Phân phối của $X_n$ hội tụ về $\pi$, nhưng bản thân xích vẫn tiếp tục di chuyển: thời tiết cứ thay đổi mãi, và $X_n$ không có giới hạn. Cái hội tụ là xác suất của mỗi trạng thái. Ngoài ra, tốc độ của định lý phụ thuộc vào xích. Một xích hiếm khi di chuyển giữa hai nhóm trạng thái thì trộn chậm, ngay cả khi nó tối giản và không tuần hoàn.
:::

::: check chk:markov-convergence
1. Hãy tính $d_{TV}(\mu, \nu)$ với $\mu = (0.5, 0.3, 0.2)$ và $\nu = (0.2, 0.3, 0.5)$.
2. Với xích thời tiết, hãy tính $d_{TV}(P(0, \cdot), \pi)$ với $\pi = \frac{1}{46}(21, 13, 12)$.
3. Vì sao hai bản sao độc lập của bước ngẫu nhiên đơn giản trên chu trình 6 đỉnh, bắt đầu tại hai đỉnh kề nhau, không bao giờ gặp nhau?
:::

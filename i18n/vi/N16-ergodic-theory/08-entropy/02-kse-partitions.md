---
title: "Thông tin của một phân hoạch"
source: content/N16-ergodic-theory/08-entropy/02-kse-partitions.md
source_hash: "bc85f3ce"
translator: agent
reviewed_by: ""
---

Cho $(X, \mathcal{B}, \mu)$ là một không gian xác suất. Trong chương này, một phân hoạch là một họ hữu hạn hoặc đếm được $\xi$ gồm các tập đo được đôi một rời nhau có hợp là $X$. Các tập của nó là các ô của $\xi$, và $\xi(x)$ là ô chứa điểm $x$. Ta bỏ qua các tập có độ đo không. Hai phân hoạch bằng nhau nếu các ô của chúng trùng nhau sai khác các tập không. Một tập thuộc một σ-đại số nếu nó chỉ khác một tập nào đó của σ-đại số ấy trên một tập có độ đo không. Một phân hoạch $\eta$ làm mịn $\xi$ nếu mỗi ô của $\xi$ là một hợp của các ô của $\eta$. **Phân hoạch mịn chung** của $\xi$ và $\eta$ là phân hoạch $\xi \vee \eta$ thành các tập $A \cap B$ với $A \in \xi$ và $B \in \eta$. Nó là phân hoạch thô nhất làm mịn cả hai. @fig:kse-join cho một ví dụ.

::: figure fig:kse-join {fig=n16-kse-join width=0.9 panels=3}
Hai phân hoạch $\xi$ và $\eta$ của hình vuông đơn vị, và phân hoạch mịn chung $\xi \vee \eta$ của chúng. Các số là độ đo của các ô theo đơn vị $\frac1{16}$.
:::

Ta biết thêm được bao nhiêu khi được cho biết một điểm ngẫu nhiên nằm trong ô nào của $\xi$? Lượng thông tin phải lớn hơn với một ô nhỏ hơn, và với hai phân hoạch độc lập thì các lượng thông tin phải cộng lại. Hàm $-\log \mu(\xi(x))$ có cả hai tính chất.

::: definition def:kse-partition-entropy (Entropy của phân hoạch)
Cho $\mathcal{A} \subseteq \mathcal{B}$ là một σ-đại số, và viết $\mu(A \mid \mathcal{A}) = \mathbb{E}[1_A \mid \mathcal{A}]$. **Hàm thông tin** của $\xi$ theo $\mathcal{A}$ là
$$ I(\xi \mid \mathcal{A})(x) = -\log \mu(A \mid \mathcal{A})(x) \qquad \text{với } x \in A \in \xi . $$
Tích phân của nó là **entropy có điều kiện** $H(\xi \mid \mathcal{A})$ của $\xi$ theo $\mathcal{A}$. Với $\mathcal{A} = \{\emptyset, X\}$ ta viết $I(\xi)$ và $H(\xi)$, và $H(\xi)$ là **entropy của phân hoạch** $\xi$. Khi $\mathcal{A}$ là σ-đại số gồm các hợp của các ô của $\eta$, ta viết $H(\xi \mid \eta)$.
:::

Đặt $\phi(t) = -t \log t$ với $0 < t \le 1$ và $\phi(0) = 0$. Hàm này liên tục, bị chặn và lõm ngặt trên $[0, 1]$, và nó chỉ bằng $0$ tại $0$ và $1$. Tập các $x \in A$ với $\mu(A \mid \mathcal{A})(x) = 0$ là một tập có độ đo không, nên hàm thông tin hữu hạn hầu khắp nơi. Theo quy tắc đưa phần đã biết ra ngoài (@thm:cexp-properties) và hội tụ đơn điệu ta có
$$ H(\xi \mid \mathcal{A}) = \sum_{A \in \xi} \int \phi\big( \mu(A \mid \mathcal{A}) \big) \, d\mu , \qquad H(\xi) = -\sum_{A \in \xi} \mu(A) \log \mu(A) . $$ {#eq:kse-entropy-sum}
Giá trị $\infty$ có thể xảy ra với một phân hoạch đếm được. Với một phân hoạch thứ hai $\eta$, công thức này cho
$$ H(\xi \mid \eta) = -\sum_{A, B} \mu(A \cap B) \log \frac{\mu(A \cap B)}{\mu(B)} . $$ {#eq:kse-conditional-sum}
Với một vectơ xác suất hữu hạn $p$, ta cũng viết $H(p) = \sum_i \phi(p_i)$.

::: example ex:kse-coin (Các đồng xu)
Các đồng xu của Mục 8.1 có $H(\frac12, \frac12) = \log 2 = 0.6931$, $H(\frac13, \frac13, \frac13) = \log 3 = 1.0986$ và $H(0.9, 0.1) = 0.3251$. Tính bằng bit, các giá trị này là $1$, $1.5850$ và $0.4690$. @fig:kse-entropy-function cho thấy $H(p, 1 - p)$.
:::

::: figure fig:kse-entropy-function {fig=n16-kse-entropy-function width=0.7}
Entropy $H(p, 1 - p)$ tính bằng bit, và tiếp tuyến của nó tại $p = 0.2$. Đường cong là lõm, nên nó nằm dưới mỗi tiếp tuyến của nó.
:::

## Các quy tắc

::: theorem thm:kse-entropy-rules (Các quy tắc cho entropy)
Cho $\xi, \eta$ là các phân hoạch, và cho $\mathcal{A} \subseteq \mathcal{C}$ là các σ-đại số trong $\mathcal{B}$.

1. Nếu $\xi$ có $k$ ô, thì $0 \le H(\xi) \le \log k$, và $H(\xi) = \log k$ khi và chỉ khi mỗi ô có độ đo $\frac1k$.
2. Ta có $I(\xi \vee \eta \mid \mathcal{A}) = I(\xi \mid \mathcal{A}) + I(\eta \mid \sigma(\xi) \vee \mathcal{A})$ hầu khắp nơi, và do đó
$$ H(\xi \vee \eta \mid \mathcal{A}) = H(\xi \mid \mathcal{A}) + H(\eta \mid \sigma(\xi) \vee \mathcal{A}) . $$ {#eq:kse-chain}
3. Nếu $\eta$ làm mịn $\xi$, thì $H(\xi \mid \mathcal{A}) \le H(\eta \mid \mathcal{A})$.
4. Ta có $H(\xi \mid \mathcal{C}) \le H(\xi \mid \mathcal{A})$. Nếu $H(\xi \mid \mathcal{A}) < \infty$, dấu bằng xảy ra khi và chỉ khi $\mu(A \mid \mathcal{C}) = \mu(A \mid \mathcal{A})$ hầu khắp nơi với mỗi $A \in \xi$.
5. Ta có $H(\xi \mid \mathcal{A}) = 0$ khi và chỉ khi mỗi ô của $\xi$ thuộc $\mathcal{A}$.
6. Nếu $T$ bảo toàn $\mu$, thì $I(T^{-1}\xi \mid T^{-1}\mathcal{A}) = I(\xi \mid \mathcal{A}) \circ T$ và $H(T^{-1}\xi \mid T^{-1}\mathcal{A}) = H(\xi \mid \mathcal{A})$.
7. Cho $H(\xi) < \infty$ và $\mathcal{A}_1 \subseteq \mathcal{A}_2 \subseteq \dots$, và gọi $\mathcal{A}_\infty$ là σ-đại số mà chúng sinh ra. Khi đó $H(\xi \mid \mathcal{A}_n)$ giảm tới $H(\xi \mid \mathcal{A}_\infty)$.
:::

Ở đây $\sigma(\xi)$ là σ-đại số gồm các hợp của các ô của $\xi$, và $\sigma(\xi) \vee \mathcal{A}$ là σ-đại số mà $\sigma(\xi)$ và $\mathcal{A}$ sinh ra.

::: proof
*Phần 1.* Vì $\phi$ lõm, ta có $\frac1k \sum_A \phi(\mu(A)) \le \phi(\frac1k) = \frac1k \log k$. Vì nó lõm ngặt, dấu bằng chỉ xảy ra khi mọi $\mu(A)$ bằng nhau.

*Phần 2.* Các tập $\bigcup_{A \in \xi} (A \cap D_A)$ với $D_A \in \mathcal{A}$ tạo thành một σ-đại số, và đó là $\sigma(\xi) \vee \mathcal{A}$. Ta khẳng định rằng với $B \in \eta$ ta có
$$ \mu(B \mid \sigma(\xi) \vee \mathcal{A}) = \frac{\mu(A \cap B \mid \mathcal{A})}{\mu(A \mid \mathcal{A})} \qquad \text{hầu khắp nơi trên } A \in \xi . $$ {#eq:kse-bayes}
Gọi $g$ là vế phải. Với $D \in \mathcal{A}$, ta đưa phần đã biết ra ngoài và được $\int_{A \cap D} g \, d\mu = \int_D g \, \mu(A \mid \mathcal{A}) \, d\mu = \int_D \mu(A \cap B \mid \mathcal{A}) \, d\mu = \mu(A \cap B \cap D)$. Cộng theo $A$, ta thấy $g$ là xác suất có điều kiện này. Lôgarit của @eq:kse-bayes với dấu âm là khẳng định thứ nhất, và tích phân của nó là khẳng định thứ hai.

*Phần 3.* Ở đây $\xi \vee \eta = \eta$, và theo phần 2 entropy của $\xi \vee \eta$ không nhỏ hơn entropy của $\xi$.

*Phần 4.* Cố định $A \in \xi$. Đặt $y = \mu(A \mid \mathcal{C})$ và $z = \mu(A \mid \mathcal{A})$, nên $z = \mathbb{E}[y \mid \mathcal{A}]$. Với $s \ge 0$ và $t > 0$, đặt $d(s, t) = s \log \frac{s}{t} - s + t$. Khảo sát hàm số cho $d(s, t) \ge 0$, và dấu bằng chỉ xảy ra khi $s = t$. Đặt $D_m = \{ z > \frac1m \} \in \mathcal{A}$. Trên $D_m$ hàm $\log z$ bị chặn và đo được theo $\mathcal{A}$, nên $\int_{D_m} y \log z \, d\mu = \int_{D_m} z \log z \, d\mu$, và
$$ \int_{D_m} \phi(z) \, d\mu - \int_{D_m} \phi(y) \, d\mu = \int_{D_m} d(y, z) \, d\mu \ge 0 . $$
Cho $m \to \infty$. Ở nơi $z = 0$ ta có $y = 0$ hầu khắp nơi, nên công thức đúng trên $X$. Tổng theo $A$ cho bất đẳng thức cần chứng minh. Nếu cả hai tổng hữu hạn và bằng nhau, thì mỗi tích phân của $d(y, z)$ bằng $0$, nên $y = z$ hầu khắp nơi.

*Phần 5.* Theo @eq:kse-entropy-sum entropy này bằng $0$ khi và chỉ khi mỗi $\mu(A \mid \mathcal{A})$ chỉ nhận các giá trị $0$ và $1$. Điều này đúng nếu $A \in \mathcal{A}$. Ngược lại, đặt $D = \{ \mu(A \mid \mathcal{A}) = 1 \} \in \mathcal{A}$. Khi đó $\mu(A \cap D) = \int_D \mu(A \mid \mathcal{A}) \, d\mu = \mu(D)$ và $\mu(A) = \int \mu(A \mid \mathcal{A}) \, d\mu = \mu(D)$. Vậy $A$ và $D$ chỉ khác nhau trên một tập có độ đo không.

*Phần 6.* Vì $T$ bảo toàn $\mu$, hàm $\mu(A \mid \mathcal{A}) \circ T$ có tính chất định nghĩa $\mu(T^{-1}A \mid T^{-1}\mathcal{A})$.

*Phần 7.* Các số này giảm theo phần 4, và chúng không nhỏ hơn $H(\xi \mid \mathcal{A}_\infty)$. Với mỗi ô ta có $\mu(A \mid \mathcal{A}_n) \to \mu(A \mid \mathcal{A}_\infty)$ hầu khắp nơi, theo định lý Lévy (@thm:mconv-levy-upward). Vì $\phi$ bị chặn và liên tục, $\int \phi(\mu(A \mid \mathcal{A}_n)) \, d\mu$ dần tới $\int \phi(\mu(A \mid \mathcal{A}_\infty)) \, d\mu$ với mỗi $A$. Theo chứng minh của phần 4, mỗi tích phân này không quá $\phi(\mu(A))$, và $\sum_A \phi(\mu(A)) = H(\xi) < \infty$. Vậy ta có thể đổi chỗ giới hạn và tổng, theo hội tụ bị trội cho chuỗi (@thm:mct-dominated).
:::

Phần 4 với σ-đại số nhỏ nhất cho $H(\xi \mid \eta) \le H(\xi)$, nên
$$ H(\xi \vee \eta) \le H(\xi) + H(\eta) , $$ {#eq:kse-subadditive}
và khi cả hai entropy hữu hạn, dấu bằng xảy ra khi và chỉ khi $\xi$ và $\eta$ độc lập. Các phần 2, 3 và 4 cũng cho
$$ H(\xi \mid \mathcal{A}) \le H(\eta \mid \mathcal{A}) + H(\xi \mid \eta) . $$ {#eq:kse-triangle}

Có công thức nào khác cho thông tin không? Shannon tìm một hàm của một vectơ xác suất hữu hạn thỏa mãn ba điều kiện. Hàm phải liên tục, và nó phải tăng theo $k$ với vectơ $(\frac1k, \dots, \frac1k)$. Điều kiện thứ ba là quy tắc @eq:kse-chain cho một lựa chọn gồm hai bước. Ông chứng minh rằng chỉ các bội dương của $H$ thỏa mãn cả ba điều kiện [@shannon1948].

::: check chk:kse-partitions
1. Tính $H(\xi)$, $H(\eta)$ và $H(\xi \vee \eta)$ bằng bit cho các phân hoạch trong @fig:kse-join. Hai phân hoạch này có độc lập không?
2. Khi nào $H(\xi \mid \eta) = H(\xi \vee \eta)$?
3. Hãy nêu một phân hoạch đếm được có entropy vô hạn. Bạn có thể dùng sự kiện rằng $\sum \frac{1}{n (\log n)^2}$ hội tụ và $\sum \frac{1}{n \log n}$ phân kỳ.
:::

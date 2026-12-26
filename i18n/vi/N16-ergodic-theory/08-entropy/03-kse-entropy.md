---
title: "Entropy của một ánh xạ"
source: content/N16-ergodic-theory/08-entropy/03-kse-entropy.md
source_hash: "d325ecdb"
translator: agent
reviewed_by: ""
---

Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $\xi$ là một phân hoạch. Tập $T^{-1}A$ gồm các điểm sẽ ở trong $A$ sau một bước. Vậy ô của $x$ trong $T^{-j}\xi = \{ T^{-j}A : A \in \xi \}$ cho biết $T^j x$ nằm ở đâu. Ta viết
$$ \xi_m^n = T^{-m}\xi \vee T^{-(m + 1)}\xi \vee \dots \vee T^{-n}\xi . $$ {#eq:kse-join}
Ô của $x$ trong $\xi_0^{n-1}$ cho biết $n$ ký hiệu đầu tiên của $x$: đó là các ô của $x, Tx, \dots, T^{n-1}x$. Vậy $H(\xi_0^{n-1})$ là lượng thông tin của $n$ bước. @fig:kse-cat-partition cho thấy ba phân hoạch như vậy.

::: figure fig:kse-cat-partition {fig=n16-kse-cat-partition width=1.0 panels=3}
Ánh xạ con mèo của xuyến, và phân hoạch $\xi$ thành bốn hình vuông. Từ trái sang phải: $\xi$, $\xi \vee T^{-1}\xi$ và $\xi \vee T^{-1}\xi \vee T^{-2}\xi$. Các màu chỉ bốn ô của $\xi$ tại thời điểm cuối cùng: ô của $x$, của $Tx$ và của $T^2x$.
:::

Thông thường $H(\xi_0^{n-1})$ tăng như một hằng số nhân với $n$. Hằng số đó là lượng thông tin trong mỗi bước. Quá khứ của $\xi$ là σ-đại số mà mọi $T^{-j}\xi$ với $j \ge 1$ sinh ra, và ta viết $\xi_1^\infty$ cho nó. Lượng thông tin trong mỗi bước phải là phần mà $\xi$ thêm vào quá khứ.

Từ “quá khứ” hợp với ánh xạ $\sigma^{-1}$ trên các dãy hai phía. Với phép dịch $\sigma$ và phân hoạch theo ký hiệu $x_0$, σ-đại số $\xi_1^\infty$ biết các ký hiệu $x_1, x_2, \dots$, là các ký hiệu đến sau.

::: proposition prop:kse-rate (Lượng thông tin trong mỗi bước)
Cho $H(\xi) < \infty$.

1. Các số $\frac1n H(\xi_0^{n-1})$ hội tụ tới cận dưới đúng của chúng, mà ta gọi là $h_\mu(T, \xi)$.
2. Các số $H(\xi \mid \xi_1^n)$ giảm tới $H(\xi \mid \xi_1^\infty)$, và $H(\xi \mid \xi_1^\infty) = h_\mu(T, \xi)$.
3. Nếu $H(\eta) < \infty$, thì $h_\mu(T, \xi) \le h_\mu(T, \eta) + H(\xi \mid \eta)$.
:::

::: proof
Viết $a_n = H(\xi_0^{n-1})$. Trong phần 1 ta có $\xi_0^{m+n-1} = \xi_0^{m-1} \vee T^{-m} \xi_0^{n-1}$, nên $a_{m+n} \le a_m + a_n$ theo @eq:kse-subadditive và phần 6 của @thm:kse-entropy-rules. Bổ đề Fekete (@lem:bkh-fekete) cho giới hạn.

Trong phần 2, đặt $b_0 = H(\xi)$ và $b_n = H(\xi \mid \xi_1^n)$. Theo phần 7 của @thm:kse-entropy-rules các số $b_n$ giảm tới $H(\xi \mid \xi_1^\infty)$. Quy tắc dây chuyền @eq:kse-chain cho
$$ a_n = H(\xi_1^{n-1}) + H(\xi \mid \xi_1^{n-1}) = a_{n-1} + b_{n-1} , \qquad \text{nên} \qquad a_n = b_0 + b_1 + \dots + b_{n-1} . $$ {#eq:kse-increments}
Vậy $\frac{a_n}{n}$ là trung bình của $n$ số $b_j$ đầu tiên, và nó có cùng giới hạn với $b_n$.

Trong phần 3, phần 3 của @thm:kse-entropy-rules và quy tắc dây chuyền cho $H(\xi_0^{n-1}) \le H(\eta_0^{n-1}) + H(\xi_0^{n-1} \mid \eta_0^{n-1})$. Theo quy tắc dây chuyền và phần 4, số hạng cuối không quá $\sum_{j < n} H(T^{-j}\xi \mid T^{-j}\eta) = n H(\xi \mid \eta)$. Hãy chia cho $n$.
:::

Vì $b_n$ giảm, ta có $b_{n-1} \le \frac{a_n}{n}$. Vậy với cùng số ký hiệu, entropy có điều kiện là cận tốt hơn.

::: example ex:kse-rate (Tốc độ của một phép dịch Markov)
Hãy lấy [[markov-shift|phép dịch Markov]] của @ex:mps-markov với các hàng $(0.9, 0.1)$ và $(0.5, 0.5)$, và phân hoạch theo $x_0$. Một ký hiệu có $H(\frac56, \frac16) = 0.6500$ bit. Hai ký hiệu có $1.2075$ bit, nên $b_1 = 0.5575$ bit. @cor:kse-markov cho thấy mọi $b_n$ về sau có giá trị này. Các trung bình $\frac{a_n}{n} = 0.5575 + \frac{0.0925}{n}$ cần $n = 93$ để cách giới hạn không quá $0.001$ bit (@fig:kse-rate).
:::

::: figure fig:kse-rate {fig=n16-kse-rate width=0.8}
Phép dịch Markov của @ex:kse-rate. Các trung bình $\frac1n H(\xi_0^{n-1})$ giảm chậm, và các entropy có điều kiện $H(\xi \mid \xi_1^{n-1})$ bằng giới hạn kể từ $n = 2$.
:::

::: definition def:kse-entropy (Entropy của hệ)
**Entropy của hệ** $(X, \mathcal{B}, \mu, T)$ là
$$ h_\mu(T) = \sup_\xi h_\mu(T, \xi) , $$
trong đó $\xi$ chạy trên các phân hoạch hữu hạn của $X$. Nó còn được gọi là entropy Kolmogorov-Sinai. Giá trị $\infty$ có thể xảy ra.
:::

Cận trên đúng lấy trên các phân hoạch đếm được có entropy hữu hạn cũng có giá trị này. Thật vậy, cho $\xi = \{ A_1, A_2, \dots \}$, và gọi $\xi^{(k)}$ là phân hoạch có các ô $A_1, \dots, A_k$ và hợp của các ô còn lại. Các σ-đại số $\sigma(\xi^{(k)})$ tăng và sinh ra $\sigma(\xi)$. Vậy $H(\xi \mid \xi^{(k)}) \to 0$ theo các phần 5 và 7 của @thm:kse-entropy-rules, và $h_\mu(T, \xi) \le h_\mu(T, \xi^{(k)}) + H(\xi \mid \xi^{(k)})$.

::: proposition prop:kse-invariant (Các nhân tử và các hệ đẳng cấu)
Cho $(Y, \mathcal{C}, \nu, S)$ là một [[factor-of-system|nhân tử]] của $(X, \mathcal{B}, \mu, T)$. Khi đó $h_\nu(S) \le h_\mu(T)$. Các hệ đẳng cấu có cùng entropy.
:::

::: proof
Cho $\varphi : X \to Y$ là ánh xạ nhân tử, và cho $\eta$ là một phân hoạch hữu hạn của $Y$. Khi đó $\xi = \varphi^{-1}\eta$ là một phân hoạch của $X$. Sai khác các tập có độ đo không ta có $T^{-j}\varphi^{-1}B = \varphi^{-1}S^{-j}B$, nên $\xi_0^{n-1} = \varphi^{-1}(\eta_0^{n-1})$. Vì $\varphi$ đưa $\mu$ tới $\nu$, hai phân hoạch mịn chung này có cùng entropy, và $h_\nu(S, \eta) = h_\mu(T, \xi) \le h_\mu(T)$. Mỗi hệ trong hai hệ đẳng cấu là một nhân tử của hệ kia.
:::

Chiều ngược lại đúng với các phép dịch Bernoulli hai phía có hữu hạn ký hiệu. Đây là định lý Ornstein trong Chương 9. Nó sai với các phép dịch một phía. Các trọng số $(\frac14, \frac14, \frac14, \frac14)$ và $(\frac12, \frac18, \frac18, \frac18, \frac18)$ đều cho $2$ bit, nhưng một điểm có $4$ nghịch ảnh trong phép dịch thứ nhất và có $5$ nghịch ảnh trong phép dịch thứ hai.

::: check chk:kse-entropy
1. Entropy của ánh xạ đồng nhất là bao nhiêu?
2. Với một hệ, $H(\xi_0^{0}) = 1$ và $H(\xi_0^{1}) = 1.4$ bit. Các cận trên tốt nhất cho $h_\mu(T, \xi)$ từ $a_1$, từ $a_2$ và từ $b_1$ là gì?
3. Cho $\xi$ và mọi nghịch ảnh $T^{-j}\xi$ của nó độc lập với nhau. Tìm $h_\mu(T, \xi)$.
:::

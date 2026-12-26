---
title: "Phân tích ergodic"
source: content/N16-ergodic-theory/10-ergodic-decomposition/04-edc-ergodic.md
source_hash: "82a4e843"
translator: agent
reviewed_by: ""
---

Bây giờ cho $\mathcal{Y} = \mathcal{I}$, [[invariant-sigma-algebra|σ-đại số các tập bất biến]]. Định lý ergodic từng điểm cho $\mathbb{E}[f \mid \mathcal{I}]$ dưới dạng một giới hạn của các trung bình, và điều này làm cho các phần là ergodic.

::: theorem thm:edc-ergodic-decomposition (Phân tích ergodic)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ chuẩn, khả nghịch hoặc không, và cho $\mu_x$ là các độ đo có điều kiện của $\mathcal{I}$.

1. Với hầu mọi $x$ ánh xạ $T$ bảo toàn $\mu_x$, và $(X, \mathcal{B}, \mu_x, T)$ là ergodic.
2. Với mỗi hàm khả tích $f$ và hầu mọi $x$, các trung bình $A_N f(z)$ hội tụ tới $\int f \, d\mu_x$ với $\mu_x$-hầu mọi $z$.
3. Với mỗi $A \in \mathcal{B}$
$$ \mu(A) = \int_X \mu_x(A) \, d\mu(x) . $$ {#eq:edc-decomposition}
:::

Ta gọi @eq:edc-decomposition là **phân tích ergodic** của $\mu$, và gọi các độ đo $\mu_x$ là các phần ergodic của $\mu$.

::: proof
Phần 3 là phần 2 của @thm:edc-disintegration với $f = 1_A$. Ta có thể giả sử $X$ là một tập con Borel của một không gian mêtric compact $K$. Cho $D$ là tập con đếm được trù mật của $C(K)$ trong chứng minh của định lý đó.

*Các phần là bất biến.* Cho $f \in D$. Hàm $f \circ T$ bị chặn và đo được, dù nó không nhất thiết liên tục. Theo phần 3 của @lem:bkh-invariant, với hầu mọi $x$
$$ \int f \circ T \, d\mu_x = \mathbb{E}[f \circ T \mid \mathcal{I}](x) = \mathbb{E}[f \mid \mathcal{I}](x) = \int f \, d\mu_x . $$
Ta chỉ cần một tập có độ đo không cho mọi $f \in D$. Vậy $T_* \mu_x$ và $\mu_x$ cho cùng một tích phân với mỗi $f \in D$, do đó với mỗi $f \in C(K)$, và $T_* \mu_x = \mu_x$.

*Phần 2.* Theo @thm:bkh-birkhoff, tập $Z$ các điểm $z$ mà $A_N f(z)$ không hội tụ tới $\mathbb{E}[f \mid \mathcal{I}](z)$ có độ đo $0$. Theo phần 1 của @lem:edc-constant, $\mu_x(Z) = 0$ với hầu mọi $x$. Hàm $\mathbb{E}[f \mid \mathcal{I}]$ đo được theo $\mathcal{I}$. Vậy theo phần 2 của bổ đề, giá trị của nó tại $\mu_x$-hầu mọi $z$ là giá trị của nó tại $x$, tức là $\int f \, d\mu_x$.

*Các phần là ergodic.* Lấy $x$ sao cho $T$ bảo toàn $\mu_x$ và sao cho phần 2 đúng với mọi $f \in D$. Với các $f$ này các trung bình bị chặn, nên $A_N f \to \int f \, d\mu_x$ trong $L^2(\mu_x)$ theo định lý hội tụ bị trội. Tập $D$ trù mật trong $L^2(\mu_x)$ theo @thm:rmk-cc-dense, và $A_N$ là một phép co ở đó, vì $T$ bảo toàn $\mu_x$. Vậy $A_N f \to \int f \, d\mu_x$ trong $L^2(\mu_x)$ với mỗi $f \in L^2(\mu_x)$. Cho $A = T^{-1}A$. Khi đó $A_N 1_A = 1_A$, nên $1_A = \mu_x(A)$ hầu khắp nơi đối với $\mu_x$, và $\mu_x(A)$ là $0$ hoặc $1$.
:::

Nếu hệ là ergodic, thì $\mu_x = \mu$ với hầu mọi $x$.

::: example ex:edc-third (Phép quay theo $\frac13$)
Cho $T x = x + \frac13$ trên đường tròn. Một tập $A$ là bất biến khi và chỉ khi cùng với $x$ nó chứa $x + \frac13$ và $x + \frac23$. Vậy $\mathbb{E}[f \mid \mathcal{I}](x)$ là trung bình của $f$ trên ba điểm này, và
$$ \mu_x = \tfrac13 \big( \delta_x + \delta_{x + 1/3} + \delta_{x + 2/3} \big) . $$
Trên ba điểm đó $T$ là một chu trình, và chu trình là ergodic. Có một phần cho mỗi $x \in [0, \frac13)$.
:::

::: example ex:edc-markov (Một phép dịch Markov với hai lớp đóng)
Cho ma trận ngẫu nhiên $P$ có hai khối
$$ \begin{pmatrix} 0.9 & 0.1 \\ 0.5 & 0.5 \end{pmatrix} \ \text{cho các trạng thái } 0, 1 , \qquad \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \ \text{cho các trạng thái } 2, 3 , $$
và mọi phần tử ở các vị trí khác bằng không. Các phân phối dừng của hai khối là $(\frac56, \frac16)$ và $(\frac12, \frac12)$. Trung bình của chúng $p = (\frac5{12}, \frac1{12}, \frac14, \frac14)$ là một phân phối dừng của $P$. Các tập $\{ x_0 \in \{0, 1\} \}$ và $\{ x_0 \in \{2, 3\} \}$ bất biến, sai khác các tập có độ đo không, và mỗi tập có độ đo $\frac12$. Trên mỗi tập đó phép dịch Markov là ergodic (@thm:wmx-markov). Vậy $\mu$ có hai phần ergodic, là các phép dịch Markov của hai khối. Ký hiệu $0$ có xác suất $\frac5{12}$. Nhưng một dãy điển hình có tỉ lệ của ký hiệu này là $\frac56$ trong phần thứ nhất và là $0$ trong phần thứ hai.
:::

::: pitfall pit:edc-mean (Trung bình trên nhiều lần chạy)
Hãy cho một hệ có nhiều phần ergodic xuất phát nhiều lần và lấy trung bình của $f$ trên mọi lần chạy. Kết quả gần với $\int f \, d\mu$. Một lần chạy dài cho $\int f \, d\mu_x$ với phần chứa điểm xuất phát của nó. Hai số này chỉ bằng nhau với hầu mọi điểm xuất phát nếu các tích phân trên hầu mọi phần đều bằng nhau.
:::

::: check chk:edc-ergodic
1. Tìm các phần ergodic của $Tx = x + \frac25$ trên đường tròn.
2. Cho $T$ là ánh xạ đồng nhất trên $[0, 1)$ với độ đo Lebesgue. Độ đo $\mu_x$ là gì?
3. Trong ví dụ với phép dịch Markov, tính $\lim A_N f(x)$ với hàm $f$ bằng $1$ nếu $x_0 = x_1$ và bằng $0$ nếu không.
:::

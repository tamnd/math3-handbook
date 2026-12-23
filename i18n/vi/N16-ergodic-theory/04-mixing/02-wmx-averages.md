---
title: "Tính ergodic qua các trung bình"
source: content/N16-ergodic-theory/04-mixing/02-wmx-averages.md
source_hash: "0cc6f7d0"
translator: agent
reviewed_by: ""
---

Với một phép tịnh tiến, độ đo $\mu(A \cap T^{-n}B)$ của phần chung không có giới hạn, nhưng trung bình của nó theo $n$ thì có. Điều này đặc trưng cho tính ergodic, và ta chỉ cần thử một họ nhỏ các hàm. Bổ đề sau cung cấp những họ như vậy.

::: lemma lem:wmx-pi-dense (Bao tuyến tính trù mật)
Cho $\mathcal{C} \subseteq \mathcal{B}$ là một π-hệ sinh ra $\mathcal{B}$ và có $X \in \mathcal{C}$. Khi đó các tổ hợp tuyến tính của các hàm $1_C$ với $C \in \mathcal{C}$ trù mật trong $L^2(\mu)$.
:::

::: proof
Cho $f \in L^2$ trực giao với mọi $1_C$. Phần thực và phần ảo của nó cũng vậy, nên cho $f = f^+ - f^-$ là hàm thực. Các độ đo hữu hạn $E \mapsto \int_E f^+ \, d\mu$ và $E \mapsto \int_E f^- \, d\mu$ trùng nhau trên $\mathcal{C}$. Theo @thm:salg-uniqueness chúng bằng nhau, nên $f^+ = f^-$ hầu khắp nơi, và $f = 0$. Theo @prop:hilb-perp-perp bao tuyến tính đóng của các hàm $1_C$ là $L^2$.
:::

Các hình chữ nhật $A \times B$ trong một không gian tích là một π-hệ như vậy. Các tập trụ trong $\Sigma_k$, cùng với $\emptyset$ và $\Sigma_k$, cũng vậy.

::: proposition prop:wmx-cesaro (Tính ergodic qua các trung bình)
Với mỗi hệ, khả nghịch hay không, các mệnh đề sau tương đương.

1. Hệ là ergodic.
2. Với mọi $f, g \in L^2$ ta có $\frac1N \sum_{n=0}^{N-1} \langle U^n f, g \rangle \to \int f \, d\mu \int \overline{g} \, d\mu$.
3. Giới hạn ở 2 đúng với mọi $f, g$ trong một họ $\mathcal{F} \subseteq L^2$ nào đó có bao tuyến tính trù mật trong $L^2$.
4. Với mọi $A, B \in \mathcal{B}$ ta có $\frac1N \sum_{n=0}^{N-1} \mu(A \cap T^{-n}B) \to \mu(A)\mu(B)$.
:::

::: proof
*Từ 1 suy ra 2.* Trong một hệ ergodic các vectơ bất động của $U$ là các hằng số, và phép chiếu lên chúng là $f \mapsto \int f \, d\mu$. Theo @thm:bkh-von-neumann các trung bình $A_N f$ dần tới $\int f \, d\mu$ trong $L^2$. Lấy tích vô hướng với $g$.

*Từ 2 suy ra 4.* Lấy $f = 1_B$ và $g = 1_A$.

*Từ 4 suy ra 3.* Cho $\mathcal{F}$ là họ các hàm chỉ thị.

*Từ 3 suy ra 2.* Đặt $b_N(f, g) = \frac1N \sum_{n<N} \langle U^n f, g \rangle - \int f \, d\mu \int \overline{g} \, d\mu$. Biểu thức này tuyến tính theo $f$ và tuyến tính liên hợp theo $g$, và $\lvert b_N(f, g) \rvert \le 2 \lVert f \rVert \lVert g \rVert$. Vậy $b_N(f, g) \to 0$ đúng với $f$ và $g$ trong bao tuyến tính của $\mathcal{F}$. Với $f, g$ tổng quát, chọn $f', g'$ trong bao tuyến tính ở gần chúng. Hiệu $b_N(f - f', g) + b_N(f', g - g')$ nhỏ, đều theo $N$.

*Từ 4 suy ra 1.* Cho $T^{-1}A = A$ và lấy $B = A$. Mọi số hạng của trung bình là $\mu(A)$, nên $\mu(A) = \mu(A)^2$.
:::

## Các phép dịch Markov

Cho $P$ là một ma trận ngẫu nhiên với một phân phối dừng $\pi$. Các trạng thái có $\pi_i = 0$ xuất hiện với xác suất $0$, nên chỉ những trạng thái khác là đáng kể. Với một từ $u$ có độ dài $a$, một từ $v$ và với $n \ge a$, ta cộng độ đo của mọi từ bắt đầu bằng $u$ và có $v$ ở vị trí $n$. Theo @eq:mps-markov điều này cho
$$ \mu([u] \cap \sigma^{-n}[v]) = \mu[u] \, (P^{n-a+1})_{u_{a-1} v_0} \, \frac{\mu[v]}{\pi_{v_0}} \qquad \text{nếu } \pi_{v_0} > 0 . $$ {#eq:wmx-markov-correlation}

::: theorem thm:wmx-markov (Các phép dịch Markov ergodic)
Cho $P$ là một ma trận ngẫu nhiên cỡ $k \times k$, $\pi P = \pi$ là một phân phối dừng và $S = \{ i : \pi_i > 0 \}$.

1. Nếu $i \in S$ và $P_{ij} > 0$, thì $j \in S$. Vậy phần $P_S$ của $P$ có các hàng và các cột trong $S$ là một ma trận ngẫu nhiên.
2. Phép dịch Markov của $P$ và $\pi$, một phía hay hai phía, là ergodic khi và chỉ khi $P_S$ bất khả quy. Đặc biệt, nó là ergodic nếu $P$ bất khả quy.
:::

::: proof
1. Nếu $j \notin S$, thì $0 = \pi_j = \sum_i \pi_i P_{ij}$, nên $P_{ij} = 0$ với mỗi $i \in S$.
2. Hầu mọi dãy có mọi ký hiệu thuộc $S$, nên ta có thể bỏ các trạng thái khác và giả sử $S = \{0, \dots, k - 1\}$ và $P_S = P$. Bây giờ mọi $\pi_i$ đều dương.

   Cho $P$ bất khả quy, và cho $q_N$ là hàng $i$ của $\frac1N \sum_{n=1}^{N} P^n$. Đó là một vectơ xác suất. Vectơ $q_N P - q_N$ là $\frac1N$ nhân với hiệu giữa hàng $i$ của $P^{N+1}$ và hàng tương ứng của $P$, nên nó dần tới $0$. Do đó mỗi giới hạn của một dãy con của $(q_N)$ là một phân phối dừng. Theo @thm:stationary-exists-unique chỉ có một phân phối dừng, nên $q_N \to \pi$. Bây giờ lấy trung bình @eq:wmx-markov-correlation theo $n$. Hữu hạn số $n < a$ không ảnh hưởng gì, nên các trung bình của $\mu([u] \cap \sigma^{-n}[v])$ dần tới $\mu[u] \, \pi_{v_0} \mu[v] / \pi_{v_0} = \mu[u] \mu[v]$. Với phép dịch một phía, @lem:wmx-pi-dense và dạng 3 của @prop:wmx-cesaro kết thúc chứng minh. Với phép dịch hai phía, hãy dùng các tập trụ cố định các ký hiệu từ $-s$ đến $s$, với mọi $s \ge 0$. Đó là các tập $\sigma^s[u]$ với $u$ có độ dài $2s + 1$, và $\mu(\sigma^s[u] \cap \sigma^{-n} \sigma^t[v]) = \mu([u] \cap \sigma^{-(n+s-t)}[v])$ với $n \ge t$. Vậy các trung bình có cùng giới hạn.

   Cho $P$ không bất khả quy. Khi đó có các trạng thái $i, j$ sao cho $(P^n)_{ij} = 0$ với mọi $n \ge 1$. Theo @eq:wmx-markov-correlation $\mu([i] \cap \sigma^{-n}[j]) = \pi_i (P^n)_{ij} = 0$ với mọi $n \ge 1$, mặc dù $[i]$ và $[j]$ có độ đo dương. Điều này mâu thuẫn với dạng 5 của @thm:mps-ergodic-forms.
:::

## Các ánh xạ của xuyến

Cho $M$ là một ma trận nguyên cỡ $d \times d$ với $\det M \ne 0$. Theo @thm:mps-toral ánh xạ $Tx = Mx$ của $\mathbb{T}^d$ bảo toàn $m$. Nó chỉ khả nghịch khi $\lvert \det M \rvert = 1$. Ánh xạ nhân đôi là trường hợp $d = 1$, $M = 2$. Một số phức $\lambda$ là một căn của đơn vị nếu $\lambda^p = 1$ với một $p \ge 1$ nào đó.

::: theorem thm:wmx-toral (Các ánh xạ ergodic của xuyến)
Ánh xạ $Tx = Mx$ của $\mathbb{T}^d$ với $\det M \ne 0$ là ergodic khi và chỉ khi không có trị riêng nào của $M$ là một căn của đơn vị.
:::

::: proof
Đặt $B = M^{\mathsf T}$. Ma trận này có cùng các trị riêng với $M$, nó ánh xạ $\mathbb{Z}^d$ vào chính nó một cách đơn ánh, và $e_k \circ T = e_{Bk}$ theo @eq:mps-wave-toral.

Trước hết giả sử $B^p k \ne k$ với mọi $p \ge 1$ và mọi $k \in \mathbb{Z}^d \setminus \{0\}$. Cho $f \in L^2$ là hàm bất biến, với các hệ số Fourier $c_k$. Trong $f \circ T = \sum_k c_k e_{Bk}$ sóng $e_{Bk}$ có hệ số $c_k$, nên $c_{Bk} = c_k$. Cho $k \ne 0$. Các điểm $k, Bk, B^2k, \dots$ đều khác nhau, vì $B^i k = B^j k$ với $i < j$ cho $B^{j-i} k = k$. Tất cả chúng có hệ số $c_k$, và tổng của các $\lvert c_l \rvert^2$ là hữu hạn, nên $c_k = 0$. Như vậy $f = c_0$, và $T$ là ergodic.

Bây giờ cho $B^p k = k$ với một $p \ge 1$ và một $k \ne 0$ nào đó, trong đó $p$ nhỏ nhất có thể. Hàm $e_k + e_{Bk} + \dots + e_{B^{p-1}k}$ là bất biến. Nó là tổng của $p$ sóng khác nhau, không sóng nào là hằng, nên $T$ không ergodic.

Khi nào một cặp $p, k$ như vậy tồn tại? Nếu $B^p k = k$, thì $1$ là một trị riêng của $B^p$, và các trị riêng của $B^p$ là các lũy thừa $\lambda^p$ của các trị riêng $\lambda$ của $B$. Vậy một $\lambda$ nào đó là một căn của đơn vị. Ngược lại, cho $\lambda^p = 1$ với một trị riêng $\lambda$. Khi đó $\det(B^p - 1) = 0$. Một ma trận suy biến có các phần tử hữu tỉ có một vectơ hữu tỉ $k \ne 0$ trong hạt nhân của nó, và một bội của $k$ thuộc $\mathbb{Z}^d$.
:::

Ánh xạ con mèo có các trị riêng $\frac{3 \pm \sqrt5}{2}$, nên nó là ergodic. @fig:wmx-characters cho thấy hai trường hợp của chứng minh.

::: figure fig:wmx-characters {fig=n16-wmx-characters width=0.95}
Các quỹ đạo của các số sóng $k \in \mathbb{Z}^2$ dưới $M^{\mathsf T}$. Trái: với ánh xạ con mèo, quỹ đạo của $(1, 0)$ chạy ra vô cực. Phải: với ma trận có các hàng $(0, -1)$ và $(1, 0)$, quỹ đạo có bốn điểm.
:::

::: check chk:wmx-averages
1. Một ma trận ngẫu nhiên có các hàng $(\frac12, \frac12, 0)$, $(\frac13, \frac23, 0)$ và $(0, \frac12, \frac12)$. Phép dịch Markov của nó có ergodic không?
2. Với những số nguyên $a \ne 0$ nào thì $x \mapsto ax$ trên $\mathbb{T}$ là ergodic?
3. Cho $R$ là phép quay của đường tròn theo $\frac12$. Tìm $\lim_N \frac1N \sum_{n<N} m(A \cap R^{-n}A)$ với $A = [0, \frac12)$ và với $A = [0, \frac14)$. Giá trị thứ nhất có cho thấy rằng $R$ là ergodic không?
:::

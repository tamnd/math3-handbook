---
title: "Các hệ ergodic"
source: content/N16-ergodic-theory/01-measure-preserving/08-mps-ergodic.md
source_hash: "d2c4da98"
translator: agent
reviewed_by: ""
---

Phép quay theo $\frac13$ biến tập $E = [0, \frac16) \cup [\frac13, \frac12) \cup [\frac23, \frac56)$ lên chính nó (@fig:mps-ergodic). Vậy một điểm của $E$ ở lại trong $E$ mãi mãi, và phần bù của tập này cũng có tính chất như vậy. Hệ gồm hai hệ nhỏ hơn. Mục này nghiên cứu các hệ không thể tách ra như thế.

Một tập $A \in \mathcal{B}$ là [[invariant-set|bất biến]] nếu $T^{-1}A = A$: một điểm nằm trong $A$ khi và chỉ khi ảnh của nó nằm trong $A$.

::: definition def:mps-ergodic (Hệ ergodic)
Một hệ $(X, \mathcal{B}, \mu, T)$ là một **hệ ergodic** nếu $\mu(A) = 0$ hoặc $\mu(A) = 1$ với mọi tập bất biến $A \in \mathcal{B}$. Ta cũng nói rằng $T$ hoặc $\mu$ là ergodic.
:::

::: theorem thm:mps-ergodic-forms (Năm dạng của tính ergodic)
Với mỗi hệ, khả nghịch hay không và chuẩn hay không, các điều sau tương đương.

1. Hệ là ergodic.
2. Nếu $\mu(A \mathbin{\triangle} T^{-1}A) = 0$, thì $\mu(A)$ là $0$ hoặc $1$.
3. Nếu $\mu(A) > 0$, thì $\mu \big( \bigcup_{n \ge 1} T^{-n}A \big) = 1$: hầu mọi quỹ đạo ghé thăm $A$ tại một thời điểm $n \ge 1$.
4. Nếu $f : X \to \mathbb{C}$ đo được và $f \circ T = f$ hầu khắp nơi, thì $f$ là hằng hầu khắp nơi.
5. Nếu $\mu(A) > 0$ và $\mu(B) > 0$, thì $\mu(T^{-n}A \cap B) > 0$ với một $n \ge 1$ nào đó.
:::

::: proof
*Từ 1 tới 2.* Các tập $T^{-j}A \mathbin{\triangle} T^{-j-1}A = T^{-j}(A \mathbin{\triangle} T^{-1}A)$ là các tập không, nên $A \mathbin{\triangle} T^{-n}A$ là một tập không với mọi $n$. Gọi $A^* = \bigcap_{N} \bigcup_{n \ge N} T^{-n}A$ là tập các điểm ghé thăm $A$ vô hạn lần. Do đó tập này bằng $A$, sai khác một tập không. Nhưng $T^{-1}A^* = A^*$, nên $\mu(A) = \mu(A^*)$ là $0$ hoặc $1$.

*Từ 2 tới 3.* Đặt $B = \bigcup_{n \ge 1} T^{-n}A$. Khi đó $T^{-1}B \subseteq B$ và $\mu(T^{-1}B) = \mu(B)$, nên $\mu(B \mathbin{\triangle} T^{-1}B) = 0$. Vì $\mu(B) \ge \mu(T^{-1}A) > 0$, ta được $\mu(B) = 1$.

*Từ 3 tới 5.* Theo 3 các tập $T^{-n}A \cap B$ với $n \ge 1$ phủ $B$ sai khác một tập không, nên một trong các tập đó có độ đo dương.

*Từ 5 tới 1.* Nếu $A$ bất biến, mọi tập $T^{-n}A \cap (X \setminus A)$ đều rỗng. Theo 5, $\mu(A) = 0$ hoặc $\mu(X \setminus A) = 0$.

*Từ 2 tới 4.* Hãy xét phần thực và phần ảo, nên có thể coi $f$ là hàm thực. Với $q \in \mathbb{Q}$ tập $\{ f > q \}$ và nghịch ảnh $\{ f \circ T > q \}$ của nó bằng nhau, sai khác một tập không, nên $\mu \{ f > q \}$ là $0$ hoặc $1$. Nó bằng $1$ với một $q$ nào đó và bằng $0$ với một $q$ khác nào đó. Gọi $c$ là cận trên đúng của các $q$ ứng với giá trị $1$. Khi đó $f = c$ hầu khắp nơi.

*Từ 4 tới 2.* Áp dụng 4 cho $f = 1_A$.
:::

Theo dạng 4, một hệ là ergodic khi và chỉ khi phương trình $U_T f = f$ chỉ có các nghiệm hằng trong $L^2$: ở bước cuối, hàm $1_A$ thuộc $L^2$. Các chuỗi Fourier có thể kiểm tra điều này.

::: theorem thm:mps-rotation (Các phép quay)
Phép quay $R_\alpha$ của đường tròn với độ đo Lebesgue là ergodic khi và chỉ khi $\alpha$ vô tỉ.
:::

::: proof
Cho $f \in L^2$ có chuỗi Fourier $\sum_n c_n e_n$. Chuỗi của $U_T f$ là $\sum_n c_n e^{2 \pi i n \alpha} e_n$. Vậy $U_T f = f$ nói rằng $c_n (e^{2 \pi i n \alpha} - 1) = 0$ với mọi $n$. Nếu $\alpha$ vô tỉ, biểu thức trong ngoặc khác $0$ với $n \ne 0$, nên $f = c_0$. Nếu $\alpha = \frac pq$, thì $e_q$ bất biến và không phải là hằng.
:::

::: figure fig:mps-ergodic {fig=n16-mps-ergodic width=0.95}
Tập $A = [0, \frac16)$ và các nghịch ảnh $R_\alpha^{-n}A$ của nó, một hàng cho mỗi $n$ từ $0$ tới $11$. Trái, $\alpha = \frac13$: các hàng lặp lại, và hợp của chúng là $E$, có độ đo $\frac12$. Phải, $\alpha = \sqrt2 - 1$: $12$ hàng này phủ đường tròn.
:::

::: proposition prop:mps-doubling (Ánh xạ nhân đôi)
Ánh xạ nhân đôi với độ đo Lebesgue là ergodic.
:::

::: proof
Cho $f \in L^2$ với $f \circ T = f$ và các hệ số $c_n$. Chuỗi của $f \circ T$ là $\sum_n c_n e_{2n}$. Ta so sánh các hệ số của $e_{2n}$ và được $c_{2n} = c_n$. Vậy $c_n = c_{2n} = c_{4n} = \cdots$ với $n \ne 0$. Theo @thm:hilb-parseval các hệ số dần tới $0$, nên $c_n = 0$ với $n \ne 0$.
:::

::: proposition prop:mps-bernoulli-ergodic (Các phép dịch Bernoulli)
Mỗi phép dịch Bernoulli, một phía hay hai phía, là ergodic.
:::

::: proof
Cho $\sigma^{-1}A = A$. Trong phép dịch một phía, $A = \sigma^{-n}A$ chỉ phụ thuộc vào $x_n, x_{n+1}, \dots$, với mọi $n$. Vậy $A$ là một biến cố đuôi của các biến độc lập, và $\mu(A)$ là $0$ hoặc $1$ theo @thm:indep-kolmogorov-01.

Trong phép dịch hai phía cho $\varepsilon > 0$. Theo @lem:indep-approximation có một tập $C$ chỉ phụ thuộc vào hữu hạn tọa độ $x_{-N}, \dots, x_N$ với $\mu(A \mathbin{\triangle} C) < \varepsilon$. Đặt $n = 2N + 1$. Các tập $C$ và $\sigma^{-n}C$ phụ thuộc vào các khối tọa độ rời nhau, nên $\mu(C \cap \sigma^{-n}C) = \mu(C)^2$. Bây giờ $A = A \cap \sigma^{-n}A$ chỉ khác $C \cap \sigma^{-n}C$ ở một tập có độ đo nhỏ hơn $2 \varepsilon$, và $\lvert \mu(A)^2 - \mu(C)^2 \rvert < 2 \varepsilon$. Vậy $\lvert \mu(A) - \mu(A)^2 \rvert < 4 \varepsilon$ với mọi $\varepsilon > 0$, và $\mu(A) = \mu(A)^2$.
:::

::: pitfall pit:mps-product (Tích của các hệ ergodic)
Tích của hai hệ ergodic không nhất thiết là ergodic. Cho $\alpha$ vô tỉ. Trên $\mathbb{T}^2$ ánh xạ $R_\alpha \times R_\alpha$ không làm thay đổi hiệu $x - y$, nên hàm $e^{2 \pi i (x - y)}$ bất biến và không phải là hằng. Chương 4 nghiên cứu các hệ mà tích với mỗi hệ ergodic đều là ergodic.
:::

Bốn hệ sau đây trở lại trong mọi phần của cuốn sách.

| Hệ | Độ đo | Khả nghịch | Ergodic |
| --- | --- | --- | --- |
| phép quay theo một $\alpha$ vô tỉ | $m$ trên $\mathbb{T}$ | có | có, @thm:mps-rotation |
| ánh xạ nhân đôi | $m$ trên $[0, 1)$ | không | có, @prop:mps-doubling |
| phép dịch Bernoulli, $p_j < 1$ với mọi $j$ | $\mu_p$ | hai phía: có; một phía: không | có, @prop:mps-bernoulli-ergodic |
| ánh xạ con mèo | $m$ trên $\mathbb{T}^2$ | có | có, chứng minh trong Chương 4 |

::: check chk:mps-ergodic
1. Những ánh xạ nào của $\{1, \dots, n\}$ với độ đo $\frac1n$ cho mỗi điểm là ergodic?
2. Ánh xạ lều có ergodic không? Hãy viết một hàm bất biến thành một chuỗi $\sum_{n \ge 0} a_n \cos(\pi n x)$.
3. Một phép dịch Markov có ma trận $P = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ và $\pi = (\frac12, \frac12)$. Tìm một tập bất biến có độ đo $\frac12$.
:::

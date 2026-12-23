---
title: "Trộn yếu"
source: content/N16-ergodic-theory/04-mixing/04-wmx-weak.md
source_hash: "a9d67371"
translator: agent
reviewed_by: ""
---

Giữa giới hạn của các trung bình và giới hạn của mọi số hạng có một trường hợp trung gian, trong đó bạn bỏ đi một tập thưa các thời điểm. Một tập $J \subseteq \{0, 1, 2, \dots\}$ có mật độ $0$ nếu $\frac1N \lvert J \cap [0, N) \rvert \to 0$. Các số chính phương có mật độ $0$, vì nhiều nhất $\sqrt N + 1$ số trong chúng nhỏ hơn $N$. Hợp của hai tập có mật độ $0$ cũng có mật độ $0$.

::: definition def:wmx-density (Hội tụ theo mật độ)
Một dãy $(a_n)$ các số phức có giới hạn $a$ theo nghĩa **hội tụ theo mật độ** nếu có một tập $J$ có mật độ $0$ sao cho $a_n \to a$ khi $n \to \infty$ với $n \notin J$.
:::

::: lemma lem:wmx-density-one (Các trung bình và mật độ)
Cho $(a_n)$ là một dãy số phức.

1. Nếu $\frac1N \sum_{n<N} \lvert a_n \rvert \to 0$, thì $a_n \to 0$ theo mật độ.
2. Nếu $(a_n)$ bị chặn và $a_n \to 0$ theo mật độ, thì $\frac1N \sum_{n<N} \lvert a_n \rvert \to 0$.
3. Nếu $(a_n)$ bị chặn, cả hai đều tương đương với $\frac1N \sum_{n<N} \lvert a_n \rvert^2 \to 0$.
:::

::: proof
1. Với $m \ge 1$ cho $D_m = \{ n : \lvert a_n \rvert \ge \frac1m \}$. Khi đó $\frac1N \lvert D_m \cap [0, N) \rvert \le m \cdot \frac1N \sum_{n<N} \lvert a_n \rvert$, nên $D_m$ có mật độ $0$. Ngoài ra $D_1 \subseteq D_2 \subseteq \cdots$. Chọn các số nguyên $0 < N_1 < N_2 < \cdots$ sao cho $\lvert D_m \cap [0, N) \rvert \le N/m$ với mọi $N \ge N_m$. Cho $J$ là hợp của các tập $D_m \cap [N_m, N_{m+1})$. Nếu $N_m \le N < N_{m+1}$, thì $J \cap [0, N) \subseteq D_m$, nên $J$ có nhiều nhất $N/m$ phần tử nhỏ hơn $N$. Do đó $J$ có mật độ $0$. Nếu $n \notin J$ và $n \ge N_m$, thì $n$ nằm trong một $[N_j, N_{j+1})$ nào đó với $j \ge m$ và không nằm trong $D_j$, nên $\lvert a_n \rvert < \frac1j \le \frac1m$.
2. Cho $\lvert a_n \rvert \le C$, và cho $J$ là tập có mật độ $0$ nói trên. Các số hạng với $n \in J$ đóng góp nhiều nhất $\frac{C}{N} \lvert J \cap [0, N) \rvert$ vào trung bình. Các số hạng khác dần tới $0$, và các trung bình của chúng cũng vậy.
3. Ta có $a_n \to 0$ theo mật độ khi và chỉ khi $\lvert a_n \rvert^2 \to 0$ theo mật độ. Áp dụng 1 và 2 cho cả hai dãy.
:::

Dãy trong @fig:wmx-density chỉ hội tụ tới $0$ theo mật độ. Phần 2 cần dãy bị chặn. Nếu $a_n = n$ tại các số chính phương và $a_n = 0$ tại các chỗ khác, thì trung bình theo $n < N$ vào khoảng $\frac13 \sqrt N$.

::: figure fig:wmx-density {fig=n16-wmx-density width=0.9}
Dãy có $a_n = 1$ tại các số chính phương và $a_n = 0$ tại các chỗ khác, với $n < 100$. Đường kẻ cho thấy các trung bình $\frac1N \sum_{n<N} a_n$ của dãy.
:::

::: definition def:wmx-weak (Hệ trộn yếu)
Một hệ là một **hệ trộn yếu** nếu với mọi $A, B \in \mathcal{B}$
$$ \frac1N \sum_{n=0}^{N-1} \lvert \mu(A \cap T^{-n}B) - \mu(A)\mu(B) \rvert \to 0 . $$ {#eq:wmx-weak}
Ta cũng nói rằng $T$ trộn yếu.
:::

Một hệ trộn là trộn yếu, bởi vì các trung bình của một dãy dần tới $0$ cũng dần tới $0$. Một hệ trộn yếu là ergodic, theo dạng 4 của @prop:wmx-cesaro.

::: theorem thm:wmx-forms (Năm dạng của tính trộn yếu)
Với mỗi hệ, khả nghịch hay không và chuẩn hay không, các mệnh đề sau tương đương.

1. Ánh xạ $T$ trộn yếu.
2. Với mọi $A, B \in \mathcal{B}$ ta có $\mu(A \cap T^{-n}B) \to \mu(A)\mu(B)$ theo mật độ.
3. Ánh xạ $T \times T$ trộn yếu đối với $\mu \times \mu$.
4. Ánh xạ $T \times S$ là ergodic với mỗi hệ ergodic $(Y, \mathcal{C}, \nu, S)$.
5. Ánh xạ $T \times T$ là ergodic đối với $\mu \times \mu$.
:::

::: proof
*Từ 1 suy ra 2.* Đây là phần 1 của @lem:wmx-density-one.

*Từ 2 suy ra 3.* Tập $(A \times B) \cap (T \times T)^{-n}(C \times D)$ có độ đo $\mu(A \cap T^{-n}C) \, \mu(B \cap T^{-n}D)$. Mỗi thừa số trong hai thừa số hội tụ bên ngoài một tập có mật độ $0$. Bên ngoài hợp của hai tập ấy tích dần tới $\mu(A)\mu(C)\mu(B)\mu(D)$. Đặt $V = U_{T \times T}$. Theo phần 2 của bổ đề, các trung bình của $\lvert \langle V^n F, G \rangle - \int F \int \overline{G} \rvert$ dần tới $0$ với $F = 1_{C \times D}$ và $G = 1_{A \times B}$, trong đó các tích phân lấy theo $\mu \times \mu$. Điều này truyền sang các tổ hợp tuyến tính. Các hình chữ nhật sinh ra một không gian con trù mật (@lem:wmx-pi-dense), và như trong chứng minh của @prop:wmx-cesaro giới hạn đúng với mọi $F, G \in L^2(\mu \times \mu)$.

*Từ 3 suy ra 4.* Với các tập $A \times X$ và $C \times X$ dạng 3 cho @eq:wmx-weak, nên $T$ trộn yếu. Với $A, C \in \mathcal{B}$ và $B, D \in \mathcal{C}$ đặt $a_n = \mu(A \cap T^{-n}C)$ và $a = \mu(A)\mu(C)$, và đặt $c_n = \nu(B \cap S^{-n}D)$ và $c = \nu(B)\nu(D)$. Khi đó $\frac1N \sum_{n<N} a_n c_n - ac$ là tổng của $\frac1N \sum_{n<N} (a_n - a) c_n$ và $a \big( \frac1N \sum_{n<N} c_n - c \big)$. Số hạng thứ nhất dần tới $0$ bởi vì $0 \le c_n \le 1$ và $T$ trộn yếu. Số hạng thứ hai dần tới $0$ bởi vì $S$ ergodic. Theo @lem:wmx-pi-dense và dạng 3 của @prop:wmx-cesaro ánh xạ $T \times S$ là ergodic.

*Từ 4 suy ra 5.* Hệ có một điểm là ergodic, nên trước hết 4 nói rằng $T$ là ergodic. Bây giờ lấy $S = T$.

*Từ 5 suy ra 1.* Đặt $a_n = \mu(A \cap T^{-n}B)$ và $a = \mu(A)\mu(B)$. Dạng 4 của @prop:wmx-cesaro cho $T \times T$ và các tập $A \times X, B \times X$ dẫn đến $\frac1N \sum_{n<N} a_n \to a$. Với các tập $A \times A, B \times B$ nó dẫn đến $\frac1N \sum_{n<N} a_n^2 \to a^2$. Khai triển bình phương: các trung bình của $(a_n - a)^2$ dần tới $a^2 - 2a \cdot a + a^2 = 0$. Theo phần 3 của @lem:wmx-density-one các trung bình của $\lvert a_n - a \rvert$ dần tới $0$.
:::

Nếu $F$ và $G$ chỉ phụ thuộc vào điểm thứ nhất, bước từ 2 suy ra 3 nói rằng trong một hệ trộn yếu
$$ \frac1N \sum_{n=0}^{N-1} \Big\lvert \langle U^n f, g \rangle - \int f \, d\mu \int \overline{g} \, d\mu \Big\rvert \to 0 \qquad \text{với mọi } f, g \in L^2(\mu) . $$ {#eq:wmx-weak-functions}

Bước này cũng dùng được như thế cho hai hệ trộn yếu khác nhau, nên tích của chúng trộn yếu.

::: example ex:wmx-rotation-square (Một phép quay nhân với chính nó)
Cho $\alpha$ là số vô tỉ. Ánh xạ $R_\alpha \times R_\alpha$ bảo toàn hiệu $x - y$, nên mỗi quỹ đạo ở lại trên một đường thẳng của xuyến có hệ số góc $1$ (@fig:wmx-product). Tập $\{ (x, y) : x - y \in [0, \frac12) \}$ là bất biến và có độ đo $\frac12$. Vậy $R_\alpha$ ergodic và không trộn yếu, như @pit:mps-product cho thấy bằng một hàm.
:::

::: figure fig:wmx-product {fig=n16-wmx-product width=0.95}
Hình vẽ $120$ điểm đầu tiên của một quỹ đạo trong xuyến. Trái: dưới $R_\alpha \times R_\alpha$ với $\alpha = \sqrt2 - 1$ chúng ở lại trên đường thẳng $x - y = 0.3$. Phải: dưới $R_\alpha \times R_\beta$ với $\beta = \sqrt3 - 1$ chúng trải ra khắp xuyến.
:::

::: example ex:wmx-swap (Hai trạng thái luân phiên)
Cho $P$ có các hàng $(0, 1)$ và $(1, 0)$, nên $\pi = (\frac12, \frac12)$. Độ đo tập trung trên hai dãy $0101\dots$ và $1010\dots$, và phép dịch đổi chỗ chúng. Ma trận $P$ bất khả quy, nên hệ là ergodic. Nhưng $\mu([0] \cap \sigma^{-n}[0])$ là $\frac12$ với $n$ chẵn và là $0$ với $n$ lẻ. Khoảng cách tới $\frac14$ luôn là $\frac14$, nên hệ không trộn yếu. Hàm $f(x) = (-1)^{x_0}$ thỏa mãn $f \circ \sigma = -f$ hầu khắp nơi.
:::

::: proposition prop:wmx-markov-weak (Các phép dịch Markov trộn yếu)
Một phép dịch Markov trộn yếu khi và chỉ khi nó trộn.
:::

::: proof
Cho nó trộn yếu, và cho $S$ là tập các trạng thái có $\pi_i > 0$. Với $i, j \in S$ ta có $\pi_i (P^n)_{ij} = \mu([i] \cap \sigma^{-n}[j]) \to \pi_i \pi_j > 0$ theo mật độ. Vậy $(P^n)_{ij} > 0$ với mọi $n$ bên ngoài một tập có mật độ $0$. Chỉ có hữu hạn cặp, nên có một $n$ dùng được cho tất cả các cặp, và $P_S$ nguyên thủy. Theo @thm:wmx-mixing-examples phép dịch là trộn.
:::

Trong @fig:wmx-implications, hệ thứ nhất trong ba hệ đến từ @sec:wmx-chacon.

::: figure fig:wmx-implications {fig=n16-wmx-implications width=0.95}
Các tính chất của một hệ, từ mạnh đến yếu. Bên dưới mỗi mũi tên là một hệ có tính chất ở bên phải mà không có tính chất ở bên trái.
:::

::: check chk:wmx-weak
1. Tập các số $2^j$ với $j \ge 0$ có mật độ $0$ không? Còn tập các số $n$ có chữ số thập phân đầu tiên là $1$ thì sao?
2. Cho $a_n \to a$ và $b_n \to b$ theo mật độ. Có phải $a_n + b_n \to a + b$ theo mật độ không?
3. Cho $T \times S$ là ergodic. Các ánh xạ $T$ và $S$ có ergodic không?
:::

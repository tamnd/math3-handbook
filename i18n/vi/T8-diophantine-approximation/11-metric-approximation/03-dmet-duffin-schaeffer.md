---
title: "Phần chồng nhau theo trung bình"
source: content/T8-diophantine-approximation/11-metric-approximation/03-dmet-duffin-schaeffer.md
source_hash: "da413a0a"
translator: agent
reviewed_by: ""
---

Nếu tổng các độ đo phân kỳ và các tập độc lập, thì hầu mọi số nằm trong vô hạn tập. Các tập $A_q$ không độc lập. Nhưng chỉ cần rằng theo trung bình, chúng chồng lên nhau không nhiều hơn mấy so với các tập độc lập.

::: lemma lem:dmet-quasi-independence (Các tập độc lập theo trung bình) {lean="none: Mathlib has the second Borel-Cantelli lemma only for independent sets"}
Cho $A_1, A_2, \dots$ là các tập con đo được của $[0, 1)^N$ với $\sum_q\operatorname{leb}(A_q) = \infty$, và gọi $E$ là tập các điểm nằm trong vô hạn $A_q$. Đặt
$$ S_Q = \sum_{q\leq Q}\operatorname{leb}(A_q), \qquad D_Q = \sum_{q\leq Q}\sum_{r\leq Q}\operatorname{leb}(A_q \cap A_r) . $$ {#eq:dmet-sums}
Khi đó $\operatorname{leb}(E) \geq \limsup_{Q\to\infty}S_Q^2/D_Q$.
:::

::: proof
Cho $M < Q$, và gọi $f(x)$ là số các $q$ với $M < q \leq Q$ và $x \in A_q$. Gọi $U$ là tập mà trên đó $f > 0$. Bất đẳng thức Cauchy-Schwarz cho $f = f \cdot 1_U$ cho $(\int f)^2 \leq \operatorname{leb}(U)\int f^2$. Ở đây $\int f = S_Q - S_M$ và $\int f^2 \leq D_Q$. Vậy hợp của các $A_q$ với $q > M$ có độ đo ít nhất là $(S_Q - S_M)^2/D_Q$ với mỗi $Q > M$. Khi $Q \to \infty$, thương của $S_Q - S_M$ và $S_Q$ tiến đến $1$. Vậy độ đo của hợp ít nhất là $\limsup S_Q^2/D_Q$, với mỗi $M$. Tập $E$ là giao của các hợp này, và chúng giảm theo $M$. Bây giờ hãy dùng tính liên tục của độ đo (N6, @thm:salg-continuity).
:::

Nếu $\operatorname{leb}(A_q \cap A_r) = \operatorname{leb}(A_q)\operatorname{leb}(A_r)$ với mọi $q \neq r$, thì $D_Q \leq S_Q^2 + S_Q$, và bổ đề cho $\operatorname{leb}(E) = 1$. Đây là bổ đề Borel-Cantelli thứ hai, cho các tập độc lập từng đôi.

## Phần chồng nhau của hai tập

::: lemma lem:dmet-overlap (Phần chồng nhau cho $q$ và $r$) {lean="none: Mathlib has no estimate of these overlaps"}
Với mọi $\psi \geq 0$ và mọi $q \neq r$, ta có $\operatorname{leb}(A_q \cap A_r) \leq 8\psi(q)\psi(r)$.
:::

::: proof
Gọi $\delta$ và $\Delta$ là số nhỏ hơn và số lớn hơn trong hai số $\psi(q)/q$ và $\psi(r)/r$. Nếu $\Delta = 0$ thì không có gì phải chứng minh. Tập $A_q \cap A_r$ được phủ bởi các giao của một khoảng quanh $\frac aq$ và một khoảng quanh $\frac br$. Mỗi giao có độ dài không quá $2\delta$, và nó rỗng trừ khi khoảng cách giữa $\frac aq$ và $\frac br$ trên đường tròn nhỏ hơn $\delta + \Delta \leq 2\Delta$. Ta đếm các cặp như vậy.

Số $k = ar - bq$ theo môđun $qr$ mô tả hiệu $\frac aq - \frac br = \frac k{qr}$ trên đường tròn. Nó khác $0$, vì hai phân số tối giản bằng nhau có cùng mẫu số. Nó là một bội của $d = \gcd(q, r)$. Ánh xạ $(a, b) \mapsto ar - bq$ từ $\mathbb{Z}/q \times \mathbb{Z}/r$ đến $\mathbb{Z}/qr$ là một đồng cấu nhóm, và ảnh của nó gồm $qr/d$ bội của $d$. Vậy mỗi giá trị đến từ đúng $d$ cặp. Số các bội $k \neq 0$ của $d$ với $\lvert k\rvert < 2\Delta qr$ không quá $2 \cdot 2\Delta qr/d$. Vậy có không quá $4\Delta qr$ cặp, và độ đo không quá $2\delta \cdot 4\Delta qr = 8\psi(q)\psi(r)$.
:::

Cận này không có các thừa số $\varphi(q)/q$ và $\varphi(r)/r$ của tích $\operatorname{leb}(A_q)\operatorname{leb}(A_r)$. Đây là điểm yếu của bổ đề, và là lý do của giả thiết trong định lý Duffin-Schaeffer.

::: example ex:dmet-overlap (Phần chồng nhau cho 12 và 18)
Có $\varphi(12)\varphi(18) = 4 \cdot 6 = 24$ cặp phân số tối giản, và $\frac a{12} - \frac b{18} = \frac{3a - 2b}{36}$. Vì $a$ và $b$ nguyên tố cùng nhau với $6$, số $3a - 2b$ cũng vậy. Các khoảng cách $\frac1{36}, \frac5{36}, \frac7{36}, \frac{11}{36}, \frac{13}{36}, \frac{17}{36}$ xuất hiện, mỗi khoảng cách ở bốn cặp. Lấy $\psi(12) = \psi(18) = \frac12$. Các bán kính là $\frac1{24}$ và $\frac1{36}$, với tổng $\frac5{72}$. Vậy chỉ khoảng cách $\frac1{36}$ được tính, và mỗi cặp trong bốn cặp của nó có giao với độ dài $\frac5{72} - \frac2{72} = \frac1{24}$. Tổng cộng là $\frac16$ (@fig:dmet-overlap). Các tập độc lập sẽ có $\frac13 \cdot \frac13 = \frac19$. Một phép tính từ các khoảng cũng cho $\frac16$.

Với $\psi = \frac14$ ở cả hai chỗ, phần chồng nhau là $4 \cdot \frac1{144} = \frac1{36}$, đúng bằng tích của các độ đo. Với $\psi = \frac18$, nó là $0$.
:::

::: figure fig:dmet-overlap {fig=t8-dmet-overlap width=0.95}
Các tập $A_{12}$ và $A_{18}$ với $\psi(12) = \psi(18) = \frac12$, và giao của chúng. Giao này gồm bốn khoảng có độ dài $\frac1{24}$.
:::

## Định lý

::: theorem thm:dmet-duffin-schaeffer (Duffin và Schaeffer) {lean="none: Mathlib has no divergent half for reduced fractions"}
Cho $\psi \geq 0$ với $\sum_q\psi(q) = \infty$. Giả sử có $c > 0$ sao cho
$$ \sum_{q\leq Q}\psi(q)\frac{\varphi(q)}q \geq c\sum_{q\leq Q}\psi(q) $$ {#eq:dmet-average}
với vô hạn $Q$. Khi đó $\operatorname{leb}(W(\psi)) = 1$.
:::

Kế hoạch như sau: ta bỏ đi các $q$ có $\varphi(q)/q$ nhỏ, và cắt $\psi$ tại $\frac12$. Khi đó ta biết chính xác các độ đo. Ta chặn $D_Q$ qua $S_Q^2$ và được một tập có độ đo dương. Luật 0-1 làm phần còn lại.

::: proof
*Bước đưa về $\psi \leq \frac12$.* Gọi $G$ là tập mọi $q$ với $\varphi(q)/q \geq \frac c2$. Với mỗi $Q$ thỏa mãn @eq:dmet-average, các $q \leq Q$ ngoài $G$ đóng góp không quá $\frac c2\sum_{q\leq Q}\psi(q)$ vào vế trái. Vậy các $q \in G$ đóng góp ít nhất $\frac c2\sum_{q\leq Q}\psi(q)$. Số này không bị chặn, do đó $\sum_{q\in G}\psi(q) = \infty$. Đặt $\psi_1(q) = \min(\psi(q), \frac12)$ với $q \in G$ và $\psi_1(q) = 0$ với $q \notin G$. Khi đó $\sum_q\psi_1(q) = \infty$: hoặc $\psi_1(q) = \frac12$ vô hạn lần, hoặc $\psi_1 = \psi$ trên $G$ từ một chỗ nào đó trở đi. Vì $\psi_1 \leq \psi$, ta có $W(\psi_1) \subseteq W(\psi)$. Từ đây trở đi, $A_q$ là các tập ứng với $\psi_1$.

*Các tổng.* Đặt $T_Q = \sum_{q\leq Q}\psi_1(q)$. Theo @eq:dmet-measure và cách chọn $G$, ta có $S_Q \geq cT_Q$ với mọi $Q$. Trong $D_Q$, các số hạng với $q = r$ có tổng $S_Q \leq 2T_Q$. Theo @lem:dmet-overlap, các số hạng khác có tổng không quá $8T_Q^2$. Vậy
$$ \frac{S_Q^2}{D_Q} \geq \frac{c^2T_Q^2}{8T_Q^2 + 2T_Q} \to \frac{c^2}8 > 0 . $$ {#eq:dmet-ds-quotient}
Theo @lem:dmet-quasi-independence, $\operatorname{leb}(W(\psi_1)) \geq c^2/8$. Vậy $\operatorname{leb}(W(\psi)) > 0$, và theo @thm:dmet-gallagher, nó là $1$.
:::

Đây là **định lý Duffin-Schaeffer** từ năm 1941 [@duffinschaeffer1941]. Chứng minh cần ít hơn @eq:dmet-average: chỉ cần rằng với một $c > 0$ nào đó, tổng của $\psi(q)$ trên các $q$ có $\varphi(q)/q \geq c$ phân kỳ. Vậy định lý đúng với mọi $\psi$ bằng $0$ ngoài các số nguyên tố, nếu tổng phân kỳ.

::: corollary cor:dmet-khinchin (Khinchin) {lean="none: Mathlib has only the convergent half"}
Cho $\psi \geq 0$ không tăng. Khi đó $\operatorname{leb}(W(\psi)) = 1$ nếu $\sum_q\psi(q) = \infty$, và $\operatorname{leb}(W(\psi)) = 0$ nếu $\sum_q\psi(q) < \infty$.
:::

::: proof
Khẳng định thứ hai là một phần của @prop:dmet-convergence. Cho tổng phân kỳ, và gọi $B_k$ là khối các $q$ với $2^k < q \leq 2^{k+1}$. Theo @eq:dmet-phi-block, có $k_0$ sao cho với $k \geq k_0$,
$$ \sum_{q\in B_k}\psi(q)\frac{\varphi(q)}q \geq \psi(2^{k+1})\frac{4^k/2}{2^{k+1}} = \frac{2^{k+1}\psi(2^{k+1})}8 \geq \frac18\sum_{q\in B_{k+1}}\psi(q) . $$ {#eq:dmet-khinchin-blocks}
Cộng bất đẳng thức này theo $k_0 \leq k < K$. Tổng của $\psi(q)\varphi(q)/q$ trên $q \leq 2^K$ ít nhất bằng $\frac18$ tổng của $\psi(q)$ trên $2^{k_0+1} < q \leq 2^{K+1}$. Số này ít nhất là $\frac1{16}\sum_{q\leq2^K}\psi(q)$ với $K$ đủ lớn. Vậy @eq:dmet-average đúng với $c = \frac1{16}$ và $Q = 2^K$.
:::

Bạn thắng cuộc cược thứ nhất của @sec:dmet-opening với xác suất $1$. Khi $q\psi(q)$ không tăng, N16 chứng minh điều này bằng liên phân số (@thm:gkm-khinchin-approx).

## Không có điều kiện về trung bình

Định lý Khinchin cần $\psi$ không tăng. Duffin và Schaeffer tìm thấy lý do ở các phân số không tối giản.

::: example ex:dmet-counterexample (Một tổng phân kỳ mà hầu như không có nghiệm)
Cho $N$ là một tích các số nguyên tố khác nhau và $\varepsilon > 0$. Với các ước $q > 1$ của $N$, đặt $\psi(q) = \frac{\varepsilon q}N$. Nếu $\lvert\xi - \frac aq\rvert < \frac{\psi(q)}q = \frac\varepsilon N$ với một số nguyên $a$ bất kỳ, thì $\xi$ cách một phân số có mẫu số $N$ một khoảng nhỏ hơn $\frac\varepsilon N$. Vậy mọi $\xi$ này nằm trong một tập có độ đo không quá $2\varepsilon$, nhưng
$$ \sum_{q\mid N,\,q>1}\psi(q) = \varepsilon\Bigl(\prod_{p\mid N}\bigl(1 + \tfrac1p\bigr) - \frac1N\Bigr), \qquad \sum_{q\mid N,\,q>1}\psi(q)\frac{\varphi(q)}q = \varepsilon\Bigl(1 - \frac1N\Bigr) . $$ {#eq:dmet-block-sums}
Với $N = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 = 30030$ và $\varepsilon = \frac14$, tổng thứ nhất là $0.8055\ldots$ và tổng thứ hai là $0.2499\ldots$.

Tích trong @eq:dmet-block-sums có thể lớn tùy ý, vì $\sum\frac1p$ phân kỳ (T1, @prop:cheb-reciprocals). Vậy hãy chọn $N_1, N_2, \dots$ không có thừa số nguyên tố chung, sao cho tích ứng với $N_j$ ít nhất là $2^j + 1$, và lấy $\varepsilon_j = 2^{-j}$. Cho $\psi$ bằng $0$ tại mọi $q$ khác. Mỗi khối đóng góp ít nhất $1$ vào $\sum\psi(q)$, nên tổng phân kỳ. Các tập của các khối có độ đo không quá $2 \cdot 2^{-j}$. Theo bổ đề Borel-Cantelli, hầu mọi $\xi$ chỉ có hữu hạn nghiệm của $\lVert q\xi\rVert < \psi(q)$, dù các phân số có tối giản hay không. Và $\sum\psi(q)\varphi(q)/q \leq \sum2^{-j} < \infty$, đúng như phải có.
:::

::: check chk:dmet-duffin-schaeffer
1. Vì sao phép đếm trong @lem:dmet-overlap không đúng với $q = r$?
2. @lem:dmet-quasi-independence cho gì nếu mọi $A_q$ là cùng một tập có độ đo $\frac12$?
3. Với những $c$ nào @eq:dmet-average đúng nếu $\psi$ bằng $0$ ngoài các lũy thừa của $2$?
:::

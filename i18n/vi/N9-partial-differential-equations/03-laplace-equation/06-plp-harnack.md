---
title: "Bất đẳng thức Harnack"
source: content/N9-partial-differential-equations/03-laplace-equation/06-plp-harnack.md
source_hash: "27d00710"
translator: agent
reviewed_by: ""
---

## Một bước

Một hàm điều hòa với các giá trị $u \ge 0$ không thể lớn tại một điểm và nhỏ tại một điểm ở gần đó. Lý do là một hình cầu quanh điểm thứ hai chứa một hình cầu quanh điểm thứ nhất.

::: lemma lem:plp-harnack-step (Một bước) {lean="none: needs the mean value property for harmonic functions on balls of R^n, which Mathlib has only in the plane"}
Cho $u \ge 0$ điều hòa trên $U$. Cho $|x - y| \le r$ và $\bar B(x, 2r) \subseteq U$. Khi đó $u(y) \le 2^n u(x)$.
:::

::: proof
Ta có $B(y, r) \subseteq B(x, 2r)$, và $\bar B(y, r) \subseteq \bar B(x, 2r) \subseteq U$. Vì $u \ge 0$ nên
$$ u(y) = \frac{1}{\omega_n r^n} \int_{B(y, r)} u \, d\xi \le \frac{1}{\omega_n r^n} \int_{B(x, 2r)} u \, d\xi = 2^n \, \frac{1}{\omega_n (2r)^n} \int_{B(x, 2r)} u \, d\xi = 2^n u(x) . $$
:::

## Tập compact

::: theorem thm:plp-harnack (Bất đẳng thức Harnack) {lean="none: Mathlib has no Harnack inequality"}
Cho $U$ mở và liên thông, và cho $K \subset U$ compact và khác rỗng. Có một hằng số $C$, chỉ phụ thuộc vào $n$, $U$ và $K$, sao cho
$$ \max_K u \le C \min_K u $$ {#eq:plp-harnack}
với mỗi hàm điều hòa $u$ trên $U$ có $u \ge 0$.
:::

::: proof
Kế hoạch có ba bước. Bao $K$ trong một tập compact liên thông $L \subset U$. Nối hai điểm bất kỳ của $L$ bằng một chuỗi hình cầu có cùng một bán kính cố định, với một số bước bị chặn. Sau đó dùng @lem:plp-harnack-step ở mỗi bước.

*Bước 1.* Phủ $K$ bằng hữu hạn hình cầu mở có bao đóng nằm trong $U$. Theo @thm:mcon-open-path-connected, tâm của hình cầu thứ nhất nối được với mỗi tâm khác bằng một đường gấp khúc trong $U$. Gọi $L$ là hợp của các hình cầu đóng và các đường này. Khi đó $L$ compact, $K \subseteq L \subset U$, và hai điểm bất kỳ của $L$ nối được với nhau bằng một đường trong $L$. Vậy $L$ liên thông.

*Bước 2.* Chọn $r > 0$ với $\bar B(x, 2r) \subseteq U$ với mọi $x \in L$. Điều này làm được vì tập compact $L$ có khoảng cách dương đến phần bù của $U$. (Nếu $U = \mathbb{R}^n$, lấy $r = 1$.) Phủ $L$ bằng hữu hạn hình cầu $B_j = B(x_j, \frac{r}{2})$ với $x_j \in L$, $1 \le j \le N$.

Ta gọi $j$ và $k$ là láng giềng nếu $B_j \cap B_k \ne \emptyset$. Khi đó từ mỗi chỉ số có thể đi tới mỗi chỉ số khác qua các láng giềng. Nếu không, các chỉ số chia thành hai lớp khác rỗng, không có cặp láng giềng nào giữa hai lớp. Hợp các hình cầu của hai lớp sẽ là hai tập mở rời nhau. Mỗi tập cắt $L$, và cùng nhau chúng phủ $L$. Điều này không thể xảy ra, vì $L$ liên thông.

*Bước 3.* Cho $x, y \in L$, với $x \in B_j$ và $y \in B_k$. Lấy một chuỗi láng giềng ngắn nhất từ $j$ đến $k$. Chuỗi này có không quá $N$ chỉ số. Điểm $x$, rồi các tâm của các hình cầu trong chuỗi, rồi $y$ tạo thành một chuỗi điểm của $L$ với không quá $N + 1$ bước. Mỗi bước có độ dài nhỏ hơn $r$: bước đầu và bước cuối nhỏ hơn $\frac{r}{2}$, các bước khác nhỏ hơn $\frac{r}{2} + \frac{r}{2}$. @lem:plp-harnack-step áp dụng được cho mỗi bước, nên
$$ u(x) \le 2^{n(N+1)} u(y) . $$
Số $N$ phụ thuộc vào $U$ và $K$ qua cách chọn $L$, $r$ và phép phủ, nhưng không phụ thuộc vào $u$. Lấy $x$ là một điểm cực đại và $y$ là một điểm cực tiểu của $u$ trên $K$. Điều này chứng minh @eq:plp-harnack với $C = 2^{n(N+1)}$.
:::

Vậy nếu $u \ge 0$ bằng $0$ tại một điểm của một tập liên thông thì nó bằng $0$ trên toàn tập. Đây lại là nguyên lý cực đại mạnh, nay có kèm theo các con số. Mỗi giả thiết đều cần thiết. Trên hai hình cầu rời nhau, lấy $u = 1$ trên hình cầu này và $0$ trên hình cầu kia. Với một hàm đổi dấu, như $x_1$, cực tiểu có thể bằng $0$ trong khi cực đại thì không. Và $C$ có thể tăng không bị chặn khi $K$ tiến gần tới biên.

## Độ lớn của hằng số

::: example ex:plp-harnack-ball (Các chặn trong một hình cầu)
Cho $u \ge 0$ điều hòa trên $B(0, R)$, và cho $|x| = \rho < R$. Với mỗi $s < R - \rho$ ta có $B(x, s) \subseteq B(0, s + \rho)$. Như trong @lem:plp-harnack-step, điều này cho $u(x) \le \big( \frac{s + \rho}{s} \big)^n u(0)$. Cho $s \to R - \rho$:
$$ u(x) \le \Big( \frac{R}{R - \rho} \Big)^n u(0) . $$ {#eq:plp-harnack-simple}
Với $n = 3$ và $\rho = \frac{R}{2}$, thừa số bằng $8$. Thừa số tốt nhất là $6$, và chặn dưới tốt nhất là $\frac29 u(0)$.

Chương 4 chứng minh các chặn tốt nhất bằng nhân Poisson của hình cầu. Với $n = 3$ chúng là
$$ \frac{R(R - \rho)}{(R + \rho)^2} \, u(0) \le u(x) \le \frac{R(R + \rho)}{(R - \rho)^2} \, u(0) . $$ {#eq:plp-harnack-r3}
Ở đây ta không dùng chúng. Chúng không thể cải thiện được: với $|e| = 1$, hàm $\frac{R(R^2 - |x|^2)}{|x - Re|^3}$ dương và điều hòa trên hình cầu, và bằng $1$ tại $0$. Hàm này đạt hai chặn tại $x = -\rho e$ và $x = \rho e$. @fig:plp-harnack so sánh các chặn.
:::

::: figure fig:plp-harnack {fig=n9-plp-harnack width=0.75}
Các chặn tốt nhất @eq:plp-harnack-r3 cho một hàm điều hòa dương trên một hình cầu bán kính $R$ trong $\mathbb{R}^3$ với $u(0) = 1$, theo $\rho/R$. Tại $\rho = \frac{R}{2}$ chúng bằng $\frac29$ và $6$. Đường nét đứt là chặn đơn giản @eq:plp-harnack-simple. Các chặn trên dần tới $\infty$ tại biên, và chặn dưới dần tới $0$.
:::

Trong mặt phẳng, các chặn là $\frac{R - \rho}{R + \rho}$ và $\frac{R + \rho}{R - \rho}$ (@thm:harm-harnack).

## Dãy đơn điệu

::: corollary cor:plp-harnack-principle (Nguyên lý Harnack) {lean="none: Mathlib has no Harnack inequality and no Harnack principle"}
Cho $U$ mở và liên thông, và cho $u_1 \le u_2 \le \dots$ là các hàm điều hòa trên $U$. Nếu các số $u_k(x_0)$ bị chặn tại một điểm $x_0 \in U$ thì $u_k$ hội tụ đều trên mỗi tập con compact của $U$ tới một hàm điều hòa. Trong trường hợp ngược lại, $u_k \to \infty$ đều trên mỗi tập con compact của $U$.
:::

::: proof
Cho $K \subset U$ compact. Ta có thể thêm $x_0$ vào $K$. Gọi $C$ là hằng số của @thm:plp-harnack cho $K$. Với $m > k$, hàm $u_m - u_k$ điều hòa và lớn hơn hay bằng $0$, nên
$$ \max_K (u_m - u_k) \le C \big( u_m(x_0) - u_k(x_0) \big) , \qquad \min_K (u_m - u_k) \ge \frac1C \big( u_m(x_0) - u_k(x_0) \big) . $$
Nếu $(u_k(x_0))$ bị chặn thì nó hội tụ, vì nó đơn điệu. Khi đó bất đẳng thức thứ nhất cho thấy $(u_k)$ là dãy Cauchy đều trên $K$. Vậy dãy hội tụ đều trên $K$ (@prop:nsp-uniformly-cauchy), và giới hạn điều hòa theo @prop:plp-limits. Nếu $(u_k(x_0))$ không bị chặn thì nó dần tới $\infty$. Bất đẳng thức thứ hai với $k = 1$ cho thấy $\min_K u_m \to \infty$, vì $u_1$ bị chặn trên $K$.
:::

Một điểm quyết định cho cả tập. Chương 4 dùng nguyên lý này để dựng một nghiệm của bài toán Dirichlet như giới hạn của một dãy hàm tăng.

::: check chk:plp-harnack
1. Một hàm điều hòa dương trên $B(0, 1) \subset \mathbb{R}^3$ có $u(0) = 2$. Khi $|x| = \frac13$, giá trị $u(x)$ nằm giữa hai số nào?
2. Cho $u_k = k x_1$ trên $\mathbb{R}^n$. Dãy này bị chặn tại $0$, nhưng nó không hội tụ. Giả thiết nào của nguyên lý Harnack không thỏa mãn?
3. Với một khoảng $U \subset \mathbb{R}$, các hàm điều hòa là các hàm afin. Tìm $C$ tốt nhất trong @eq:plp-harnack cho $U = (-1, 1)$ và $K = [-\frac12, \frac12]$.
:::

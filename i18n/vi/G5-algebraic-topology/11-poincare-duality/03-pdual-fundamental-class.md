---
title: "Lớp cơ bản"
source: content/G5-algebraic-topology/11-poincare-duality/03-pdual-fundamental-class.md
source_hash: "871d5c21"
translator: agent
reviewed_by: ""
---

Một định hướng là một họ các lớp địa phương, mỗi điểm một lớp. Trên một đa tạp đóng, mục này dán chúng lại thành một lớp $[M] \in H_n(M)$. Công cụ là một bổ đề về các tập compact, được chứng minh bằng Mayer-Vietoris và quy nạp.

## Các họ nhất quán

Cho $A \subseteq M$, và cho $s$ gán cho mỗi $x \in A$ một phần tử $s(x) \in H_n(M \mid x; R)$. Ta nói $s$ nhất quán trên $A$ nếu mỗi $x \in A$ có một hình cầu $B$ và một lớp $s_B \in H_n(M \mid B; R)$ với $(s_B)_y = s(y)$ với mọi $y \in A \cap B$. Một $R$-định hướng là một họ nhất quán trên $M$ mà các giá trị là phần tử sinh.

Hai họ nhất quán $s$ và $t$ trên $A$ trùng nhau trên một tập vừa mở vừa đóng trong $A$. Thật vậy, gần $x$ cả hai đều đến từ các lớp $s_B$ và $t_B$ của cùng một hình cầu $B$. Theo @lem:pdual-convex, lớp $s_B - t_B$ bằng $0$ khi và chỉ khi ảnh của nó tại $x$ bằng $0$. Vậy $s = t$ trên toàn bộ $A \cap B$ hoặc không tại điểm nào của nó. Trên một tập liên thông $A$, hai họ nhất quán trùng nhau tại một điểm thì trùng nhau khắp nơi.

Mỗi lớp $\alpha \in H_n(M \mid A; R)$ cho họ $x \mapsto \alpha_x$ trên $A$, và họ này nhất quán. Để thấy điều đó, cho một xích $z$ biểu diễn $\alpha$. Biên $\partial z$ là một xích trong $M \setminus A$. Hợp $|\partial z|$ của các ảnh của các đơn hình của nó là compact và không giao $A$. Với $x \in A$, lấy một hình cầu $B$ quanh $x$ không giao $|\partial z|$. Khi đó $z$ là một chu trình tương đối của $(M, M \setminus B)$, và lớp $\beta$ của nó có $\beta_y = \alpha_y$ với $y \in A \cap B$, vì cả hai đều là lớp của $z$ trong $H_n(M \mid y; R)$.

## Dãy Mayer-Vietoris của hai tập đóng

Phép quy nạp chạy trên các hợp của các tập đóng. Nó cần một dãy Mayer-Vietoris cho các nhóm $H_k(M \mid A)$.

::: lemma lem:pdual-relative-mv (Mayer-Vietoris cho các cặp) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $A$ và $B$ là các tập con đóng của một không gian $X$. Có một dãy khớp dài
$$ \begin{gathered} \cdots \to H_{k+1}(X \mid A \cap B) \to H_k(X \mid A \cup B) \xrightarrow{\Phi} H_k(X \mid A) \oplus H_k(X \mid B) \\ \xrightarrow{\Psi} H_k(X \mid A \cap B) \to H_{k-1}(X \mid A \cup B) \to \cdots \end{gathered} $$ {#eq:pdual-relative-mv}
với $\Phi(\alpha) = (\alpha|_A, \alpha|_B)$ và $\Psi(\beta, \gamma) = \beta|_{A \cap B} - \gamma|_{A \cap B}$, các ánh xạ đều là phép hạn chế. Điều tương tự đúng với hệ số trong $R$. Trong đối đồng điều có một dãy khớp dài
$$ \begin{gathered} \cdots \to H^k(X \mid A \cap B; R) \to H^k(X \mid A; R) \oplus H^k(X \mid B; R) \to H^k(X \mid A \cup B; R) \\ \xrightarrow{\delta} H^{k+1}(X \mid A \cap B; R) \to \cdots \end{gathered} $$
với các ánh xạ $\varphi \mapsto (\varphi, \varphi)$ và $(\varphi, \psi) \mapsto \varphi - \psi$ trên các đối xích, trong đó $H^k(X \mid A; R) = H^k(X, X \setminus A; R)$.
:::

::: proof
Đặt $U = X \setminus A$ và $V = X \setminus B$. Đây là các tập mở, $U \cup V = X \setminus (A \cap B)$ và $U \cap V = X \setminus (A \cup B)$. Dãy
$$ 0 \to C_\bullet(X) / C_\bullet(U \cap V) \to C_\bullet(X) / C_\bullet(U) \oplus C_\bullet(X) / C_\bullet(V) \to C_\bullet(X) / (C_\bullet(U) + C_\bullet(V)) \to 0 , $$
với các ánh xạ $x \mapsto (x, x)$ và $(y, z) \mapsto y - z$, là khớp. Một xích nằm trong $U$ và trong $V$ thì nằm trong $U \cap V$, vì một đơn hình nằm trong $U$ và trong $V$ thì nằm trong $U \cap V$. Nếu $y - z = u + v$ với $u$ trong $U$ và $v$ trong $V$, thì $(y, z)$ là lớp của $(y - u, z + v)$, có hai thành phần bằng nhau. Theo @prop:exc-small-chains và bổ đề năm, phức bên phải có đồng điều của $(X, U \cup V)$. Dãy khớp dài của @thm:exc-long-exact cho @eq:pdual-relative-mv.

Cả ba thương đều tự do, với các cơ sở lần lượt là các đơn hình không nằm trong $U \cap V$, không nằm trong $U$ hoặc $V$, và không nằm trong tập nào. Vậy dãy vẫn khớp sau khi lấy $\otimes R$, và, theo phần 2 của @lem:coh-dual, sau khi lấy $\operatorname{Hom}(\cdot, R)$. Theo @cor:coh-quasi-iso, phức bên phải có cùng đồng điều và đối đồng điều với hệ số như $C_\bullet(X, U \cup V)$. Điều này cho hai dãy còn lại.
:::

## Các tập compact

::: lemma lem:pdual-compact (Các lớp trên các tập compact) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $A$ là một tập con compact của đa tạp $n$ chiều $M$.

1. $H_k(M \mid A; R) = 0$ với $k > n$.
2. Một lớp $\alpha \in H_n(M \mid A; R)$ với $\alpha_x = 0$ với mọi $x \in A$ thì bằng $0$.
3. Với mỗi họ nhất quán $s$ trên $M$ có một lớp $\alpha \in H_n(M \mid A; R)$ với $\alpha_x = s(x)$ với mọi $x \in A$. Theo phần 2, lớp này là duy nhất.
:::

::: proof
Chứng minh gồm bốn bước.

1. *Hợp.* Cho $A$ và $B$ là compact, và giả sử bổ đề đúng cho $A$, $B$ và $A \cap B$. Trong @eq:pdual-relative-mv, các nhóm của $A$, $B$ và $A \cap B$ triệt tiêu ở các bậc trên $n$, và các nhóm của $A \cup B$ cũng vậy. Ở bậc $n$, $H_{n+1}(M \mid A \cap B; R) = 0$, nên $\Phi$ là đơn ánh. Nếu $\alpha_x = 0$ với mọi $x \in A \cup B$, thì $\alpha|_A = 0$ và $\alpha|_B = 0$ theo phần 2, nên $\alpha = 0$. Với phần 3, lấy các lớp $\alpha_A$ và $\alpha_B$ của $s$. Mọi ảnh của $\Psi(\alpha_A, \alpha_B)$ tại các điểm của $A \cap B$ đều là $s(x) - s(x) = 0$, nên $\Psi(\alpha_A, \alpha_B) = 0$. Tính khớp cho $\alpha$ với $\Phi(\alpha) = (\alpha_A, \alpha_B)$, và khi đó $\alpha_x = s(x)$ trên $A \cup B$.
2. *Các tập lồi.* Cho $M = W$ là một tập con mở của $\mathbb{R}^n$, và cho $A = K$ là compact và lồi. Theo phép cắt bỏ $H_k(W \mid K) \cong H_k(\mathbb{R}^n \mid K)$, và @lem:pdual-convex cho các phần 1 và 2. Với phần 3, chọn $y \in K$ và lấy $\alpha$ với $\alpha_y = s(y)$. Các họ $x \mapsto \alpha_x$ và $s$ trùng nhau tại $y$, và $K$ liên thông, nên chúng trùng nhau trên $K$. Theo bước 1 và quy nạp theo $m$, bổ đề đúng cho $K_1 \cup \cdots \cup K_m$ với mọi $K_i$ compact và lồi. Giao của $K_1 \cup \cdots \cup K_{m-1}$ với $K_m$ là hợp của $m - 1$ tập compact lồi $K_i \cap K_m$.
3. *Các tập compact của một tập mở W của R^n.* Cho $\alpha \in H_k(W \mid A; R)$ với $k > n$, hoặc với $k = n$ và mọi $\alpha_x = 0$. Biểu diễn $\alpha$ bởi một xích $z$. Phủ $A$ bằng hữu hạn hình cầu đóng $D_1, \ldots, D_m$ trong $W$ có tâm $a_i \in A$ và không giao $|\partial z|$, và đặt $K = D_1 \cup \cdots \cup D_m$. Khi đó $z$ xác định $\alpha_K \in H_k(W \mid K; R)$ với $\alpha_K|_A = \alpha$. Nếu $k > n$, thì $\alpha_K = 0$ theo bước 2. Nếu $k = n$, ảnh của $\alpha_K$ trong $H_n(W \mid D_i; R)$ được ánh xạ thành $\alpha_{a_i} = 0$, nên nó bằng $0$ theo @lem:pdual-convex. Vậy $(\alpha_K)_y = 0$ với mọi $y \in K$, và $\alpha_K = 0$ theo bước 2. Trong cả hai trường hợp $\alpha = 0$. Với phần 3, phủ $A$ bằng một $K$ như vậy, lấy lớp của bước 2 cho $K$ và hạn chế nó về $A$.
4. *Trường hợp tổng quát.* Mỗi $x \in A$ có một bản đồ $h \colon U \to \mathbb{R}^n$ và một hình cầu đóng quanh $h(x)$ trong $h(U)$. Hữu hạn phần trong của chúng phủ $A$. Vậy $A = A_1 \cup \cdots \cup A_m$, với mỗi $A_i$ compact và nằm trong miền xác định $U_i$ của một bản đồ. Với một tập compact $C \subseteq U_i$, phép cắt bỏ cho $H_k(U_i \mid C) \cong H_k(M \mid C)$, tương thích với các phép hạn chế về các điểm. Vậy bước 3 đúng cho $C$. Tập $(A_1 \cup \cdots \cup A_{i-1}) \cap A_i$ là một tập con compact của $U_i$, và bước 1 cùng quy nạp theo $i$ hoàn tất chứng minh.
:::

## Nhóm đồng điều bậc cao nhất

::: theorem thm:pdual-top-homology (Đồng điều bậc cao nhất của một đa tạp đóng) {lean="none: phát biểu dùng đồng điều địa phương, mà Mathlib không có"}
Cho $M$ là một đa tạp đóng liên thông $n$ chiều.

1. Nếu $M$ định hướng được, ánh xạ $H_n(M) \to H_n(M \mid x)$ là một đẳng cấu với mỗi $x$, và $H_n(M) \cong \mathbb{Z}$.
2. Nếu $M$ không định hướng được, thì $H_n(M) = 0$.
3. $H_n(M; \mathbb{Z}/2) \cong \mathbb{Z}/2$, và $H_k(M; R) = 0$ với mọi $k > n$.
:::

::: proof
Lấy $A = M$ trong @lem:pdual-compact, sao cho $H_k(M \mid M; R) = H_k(M; R)$. Theo các phần 2 và 3, $\alpha \mapsto (x \mapsto \alpha_x)$ là một đẳng cấu từ $H_n(M; R)$ đến nhóm các họ nhất quán trên $M$. Phần 1 cho sự triệt tiêu ở trên $n$.

Cho $s$ là một họ nhất quán với $R = \mathbb{Z}$. Gần mỗi điểm $s(x) = c \, \mu_x$ với $\mu_x$ là một phần tử sinh và $c \ge 0$, và $c$ là hằng địa phương, nên nó là hằng trên $M$. Nếu $c > 0$, thì $s / c$ là một định hướng. Vậy nếu $M$ không định hướng được thì $s = 0$. Nếu $\mu$ là một định hướng, thì $s / c$ là $\mu$ hoặc $- \mu$ theo phần 3 của @prop:pdual-orientation-cover. Vậy các họ là các bội của $\mu$, và giá trị tại $x$ xác định chúng. Với $R = \mathbb{Z}/2$, một họ nhất quán là hằng địa phương, nên nó là $0$ hoặc là họ của @prop:pdual-z2-orientable.
:::

Theo @prop:shom-rp2 và phần 3 của @prop:cell-surfaces, $H_2 = 0$ với $\mathbb{R}P^2$, chai Klein và mọi mặt $N_h$. Vậy các mặt này không định hướng được. Các mặt $M_g$ có $H_2 \cong \mathbb{Z}$, nên chúng định hướng được.

## Lớp cơ bản

::: definition def:pdual-fundamental-class (Lớp cơ bản) {lean="none: định nghĩa dùng đồng điều địa phương, mà Mathlib không có"}
Cho $M$ là một đa tạp đóng với một $R$-định hướng $\mu$. Khi đó **lớp cơ bản** của $M$ là lớp duy nhất $[M] \in H_n(M; R)$ với $[M]_x = \mu_x$ với mọi $x \in M$.
:::

Nó tồn tại và duy nhất theo @lem:pdual-compact với $A = M$. Tổng quát hơn, với một tập compact $A \subseteq M$ trong một đa tạp đã định hướng bất kỳ, ta viết $\mu_A$ cho lớp duy nhất trong $H_n(M \mid A; R)$ với $(\mu_A)_x = \mu_x$ trên $A$. Với $A \subseteq B$, lớp $\mu_B$ hạn chế về $\mu_A$.

::: theorem thm:pdual-fundamental-class (Các lớp cơ bản) {lean="none: phát biểu dùng lớp cơ bản, mà thư viện này chưa định nghĩa"}
Cho $M$ là một đa tạp đóng.

1. Nếu $M$ liên thông và định hướng được, lớp cơ bản của mỗi định hướng sinh ra $H_n(M) \cong \mathbb{Z}$, và điều này cho một song ánh từ hai định hướng đến hai phần tử sinh.
2. Mỗi đa tạp đóng có một lớp cơ bản $[M] \in H_n(M; \mathbb{Z}/2)$. Nếu $M$ liên thông, nó là phần tử khác không của $H_n(M; \mathbb{Z}/2) \cong \mathbb{Z}/2$.
3. Nếu $M$ đã định hướng với các thành phần $M_1, \ldots, M_r$, thì $[M] = [M_1] + \cdots + [M_r]$, với các lớp được đẩy vào $H_n(M)$.
:::

::: proof
1. $[M]$ được ánh xạ thành phần tử sinh $\mu_x$ qua đẳng cấu $H_n(M) \to H_n(M \mid x)$ của @thm:pdual-top-homology. Ngược lại, một phần tử sinh $g$ cho họ $x \mapsto g_x$, có các giá trị là phần tử sinh, nên nó là một định hướng với $[M] = g$.
2. Đây là @prop:pdual-z2-orientable cùng với phần 3 của @thm:pdual-top-homology.
3. Tổng có ảnh $\mu_x$ tại mỗi điểm $x$, vì các lớp của các thành phần khác nằm trong $M \setminus x$. Tính duy nhất cho đẳng thức.
:::

## Các mặt

Cho $\mathcal{K}$ tam giác phân một mặt đóng liên thông $M$ như trong Mục 11.1. Giả sử các tam giác được định hướng sao cho $\Sigma = \sum_t t$ là một chu trình. Cho $x$ là một điểm trong của một tam giác $t$. Các tam giác khác nằm trong $M \setminus x$, nên ảnh của $\Sigma$ trong $H_2(M \mid x)$ là lớp của $t$. Theo @lem:exc-simplex-pair và phép cắt bỏ, lớp này là một phần tử sinh. Vậy $[\Sigma] \ne 0$, và $M$ định hướng được theo phần 2 của @thm:pdual-top-homology. Vì $M$ liên thông, chứng minh của định lý đó viết $[\Sigma] = c \, \mu$ với một định hướng $\mu$ và một số nguyên $c \ge 0$. Giá trị của $[\Sigma]$ tại $x$ là một phần tử sinh, nên $c = 1$. Vậy $[\Sigma]$ sinh ra $H_2(M)$, và $[\Sigma] = [M]$ đối với định hướng mà nó xác định.

Ngược lại, cho $M$ đã định hướng. Theo @thm:shom-simplicial-singular, $[M]$ là lớp của một chu trình đơn hình $\sum_t c_t \, t$. Tại một điểm trong của $t$, ảnh của nó là $c_t$ nhân một phần tử sinh, nên $c_t = \pm 1$. Vậy các tam giác của $\mathcal{K}$ có thể được định hướng như trong phần 3 của @prop:pdual-dual-surface khi và chỉ khi $M$ định hướng được. Với mặt xuyến xem như một phức Delta, điều này cho $[T] = [\sigma - \tau]$, như trong @prop:cup-torus, và với $M_g$ nó cho lớp $[X_w]$ của @prop:cell-surfaces. Khi không có định hướng, mỗi cạnh vẫn nằm trong hai tam giác, nên $\sum_t t$ là một chu trình theo modulo $2$. Nó là lớp cơ bản trong $H_2(M; \mathbb{Z}/2)$.

::: algorithm alg:pdual-orient (Định hướng các tam giác của một mặt)
1. đầu vào: các tam giác của một mặt tam giác phân đóng liên thông
2. gán cho tam giác đầu tiên dấu $+1$ với các đỉnh theo thứ tự tăng dần, và đưa nó vào một hàng đợi
3. lấy một tam giác $t$ ra khỏi hàng đợi; với mỗi cạnh $e$ của $t$ và tam giác còn lại $u$ tại $e$, dấu của $u$ phải làm cho $[\partial u : e] = - [\partial t : e]$
4. nếu $u$ chưa có dấu, gán cho nó dấu này và đưa nó vào hàng đợi; nếu nó có dấu ngược lại, trả về “không định hướng được”
5. khi hàng đợi rỗng, trả về các dấu $\varepsilon_t$ và chu trình $\sum_t \varepsilon_t \, t$
:::

Dấu của tam giác đầu tiên quyết định mọi dấu khác, nên một xung đột ở bước 4 có nghĩa là không tồn tại định hướng nào. Hàm `FundamentalClass` của gói `duality` chạy thuật toán này và kiểm tra rằng kết quả là một chu trình. Trên mặt xuyến với $7$ đỉnh, nó cho $7$ tam giác mỗi dấu. Trên $\mathbb{R}P^2$ với $6$ đỉnh, nó gặp một xung đột.

::: check chk:pdual-fundamental-class
1. Hãy giải thích vì sao mỗi tập con mở của một đa tạp định hướng được là định hướng được, trong khi một đa tạp đóng với $H_n(M) = 0$ thì không định hướng được.
2. Hãy tìm $[S^2]$ cho biên của tứ diện $[0, 1, 2, 3]$ dưới dạng tổng có dấu của bốn tam giác của nó.
3. $\mathbb{R}P^3$ có định hướng được không? Hãy dùng @prop:cell-rpn.
:::

---
title: "Xích của Broder"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/06-canp-broder.md
source_hash: "94058f3a"
translator: agent
reviewed_by: ""
---

Số cặp ghép hoàn hảo là hệ số $m_n$ của lũy thừa cao nhất trong $Z(\lambda)$. Với một đồ thị hai phía, số này là vĩnh thức của một ma trận $0/1$, và D14 Chương 7 chỉ ra rằng việc tính chính xác vĩnh thức của các ma trận như vậy là #P-đầy đủ. Xích trên mọi cặp ghép không đếm trực tiếp số này, vì cận của nó tăng theo hoạt độ. Trong mục này và hai mục tiếp theo, $G$ có $2n$ đỉnh và $m$ cạnh, nên các kết quả của hai mục trước áp dụng được với $2n$ thay cho $n$. Chúng ta viết $\mathcal{M}_k$ cho tập các cặp ghép có $k$ cạnh, nên $m_k = |\mathcal{M}_k|$, và $\mathcal{M}_n$ là tập các cặp ghép hoàn hảo.

::: definition def:canp-near-perfect (Cặp ghép gần hoàn hảo) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Subgraph.IsMatching whose support misses exactly two vertices"}
Một **cặp ghép gần hoàn hảo** của một đồ thị có $2n$ đỉnh là một cặp ghép có $n - 1$ cạnh. Nó để lại đúng hai đỉnh $u, v$ không được phủ, gọi là các *lỗ* của nó. Chúng ta viết $\mathcal{M}(u, v)$ cho tập các cặp ghép gần hoàn hảo với các lỗ $u$ và $v$, và
$$
q = \frac{m_{n-1}}{m_n}
$$
cho tỉ số giữa số cặp ghép gần hoàn hảo và số cặp ghép hoàn hảo khi $m_n \ge 1$.
:::

Trong một đồ thị hai phía với các phía $U$ và $W$, mỗi phía có $n$ đỉnh, một lỗ nằm trong $U$ và một lỗ nằm trong $W$. Cho đồ thị có $m_n \ge 1$. Một cặp ghép hoàn hảo $M$ cho $n$ cặp ghép gần hoàn hảo, $M - e$ với $e \in M$. Mỗi cặp ghép gần hoàn hảo $N$ với các lỗ $u, v$ đến theo cách này từ nhiều nhất một cặp ghép hoàn hảo, cụ thể là $N + uv$. Vậy
$$
q \ge n .
$$ {#eq:canp-q-at-least-n}
Lập luận không dùng hai phía, nên $q \ge n$ đúng với mọi đồ thị có $2n$ đỉnh và $m_n \ge 1$. @fig:canp-near-perfect cho thấy cả hai loại trên chu trình $C_6$.

::: figure fig:canp-near-perfect {fig=d15-canp-near-perfect width=0.9}
Chu trình $C_6$ có $2$ cặp ghép hoàn hảo và $9$ cặp ghép gần hoàn hảo, nên $q = \frac92$. Bên trái: một cặp ghép hoàn hảo. Bên phải: một cặp ghép gần hoàn hảo với các lỗ $u$ và $v$.
:::

::: definition def:canp-broder-chain (Xích Broder) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Matrix.rowStochastic matrix on the perfect and near-perfect matchings"}
Cho $G$ có $2n$ đỉnh và $m_n \ge 1$, và cho $\Omega = \mathcal{M}_n \cup \mathcal{M}_{n-1}$. **Xích Broder** trên $\Omega$ đi từ $M$ như sau. Với xác suất $\frac12$, nó ở lại $M$. Nếu không, nó chọn một cạnh $e$ của $G$ một cách ngẫu nhiên đều và tạo đề xuất $M'$ của @def:canp-js-chain. Nó đi tới $M'$ nếu $M' \in \Omega$, và nếu không thì nó ở lại $M$.
:::

Từ một cặp ghép hoàn hảo, chỉ các nước đi xuống là có thể. Từ một cặp ghép gần hoàn hảo, các nước đi xuống rời khỏi $\Omega$, nên chỉ còn lại nước đi lên tại hai lỗ và các nước đi trượt. Đây là xích của Broder theo dạng của Jerrum và Sinclair [@jerrumsinclair1989, Section 3]. Theo chứng minh của @prop:canp-js-reversible, mỗi nước đi giữa hai trạng thái khác nhau có xác suất $\frac{1}{2m}$, và nước đi ngược của nó có cùng xác suất. Vậy $P$ là đối xứng, và phân phối đều $\pi$ trên $\Omega$ là dừng. Xích là tối giản: các đường chính tắc dưới đây dẫn từ mỗi trạng thái tới mỗi cặp ghép hoàn hảo, và vì $P$ đối xứng nên mỗi đường cũng có thể được chạy theo chiều ngược lại.

::: example ex:canp-broder-small (Hai xích nhỏ)
Đồ thị $K_{3,3}$ có $3! = 6$ cặp ghép hoàn hảo. Một cặp ghép gần hoàn hảo được xác định bởi các lỗ $u \in U$, $v \in W$ của nó và một cặp ghép hoàn hảo của $K_{2,2}$ còn lại, nên $m_2 = 9 \cdot 2 = 18$ và $q = 3$. Chu trình $C_6$ có $2$ cặp ghép hoàn hảo và $9$ cặp ghép gần hoàn hảo. Với $C_6$, ta có $q = \frac92 > n = 3$, và với $K_{3,3}$, ta có $q = n$. @exr:canp-k22 và @exr:canp-even-cycle yêu cầu tìm các số đếm trên $K_{2,2}$ và trên các chu trình chẵn.
:::

Để chứng minh định lý, chúng ta cần một sự kiện về các số $m_k$. Nó đúng với mọi đồ thị, hai phía hay không.

::: lemma lem:canp-log-concave (Tính lõm lôgarit) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with a double count by Finset.card_mul_eq_card_mul"}
Với mọi đồ thị và mọi $k \ge 1$,
$$
m_{k-1} \, m_{k+1} \le m_k^2 .
$$
Vậy nếu $m_n \ge 1$ thì các tỉ số $m_{k-1}/m_k$ không giảm khi $k$ tăng từ $1$ đến $n$, và $m_k \le q^{n-k} m_n$ với $0 \le k \le n$.
:::

::: proof
Cho $A = \mathcal{M}_{k+1} \times \mathcal{M}_{k-1}$ và $B = \mathcal{M}_k \times \mathcal{M}_k$. Với một cặp $(M, M')$ gồm hai cặp ghép, các thành phần của $M \oplus M'$ là các đường đi và các chu trình có các cạnh luân phiên. Gọi một thành phần là một *đường-$M$* nếu nó có số cạnh của $M$ nhiều hơn số cạnh của $M'$ một đơn vị, và là một *đường-$M'$* nếu nó có số cạnh của $M'$ nhiều hơn một đơn vị. Mọi thành phần khác có số cạnh của $M$ bằng số cạnh của $M'$. Vậy số đường-$M$ trừ số đường-$M'$ bằng $|M| - |M'|$. Với $r \ge 1$, cho $A_r$ là tập các cặp trong $A$ có $r + 1$ đường-$M$ và $r - 1$ đường-$M'$. Với $r \ge 0$, cho $B_r$ là tập các cặp trong $B$ có $r$ đường thuộc mỗi loại. Các tập $A_r$ phủ $A$, và các tập $B_r$ phủ $B$.

Nếu $P$ là một đường-$M$ của $(M, M') \in A_r$ thì $L = M \oplus P$ và $L' = M' \oplus P$ là các cặp ghép, vì các đầu mút của $P$ không gặp cạnh nào khác của $M$ hoặc $M'$. Ngoài ra $|L| = |L'| = k$, và $P$ là một đường-$L'$, nên $(L, L') \in B_r$. Ta nói $(L, L')$ *đạt tới được* từ $(M, M')$. Mỗi cặp trong $A_r$ đạt tới đúng $r + 1$ cặp, một cặp cho mỗi đường-$M$. Ngược lại, $(M, M')$ được tìm lại từ $(L, L')$ và đường-$L'$ $P$ dưới dạng $(L \oplus P, L' \oplus P)$, nên mỗi cặp trong $B_r$ đạt tới được từ đúng $r$ cặp trong $A_r$, một cặp cho mỗi đường-$L'$ của nó. Đếm các cặp đạt tới được theo hai cách cho $(r + 1) |A_r| = r |B_r|$, nên $|A_r| \le |B_r|$. Lấy tổng trên $r \ge 1$ cho $|A| \le |B|$, và đây là bất đẳng thức cần chứng minh.

Nếu $m_n \ge 1$ thì $m_k \ge 1$ với $k \le n$, vì chúng ta có thể xóa các cạnh của một cặp ghép hoàn hảo. Vậy bất đẳng thức cho $m_{k-1}/m_k \le m_k / m_{k+1}$ với $1 \le k \le n - 1$. Do đó mỗi tỉ số $m_{k-1}/m_k$ không quá tỉ số cuối cùng, $m_{n-1}/m_n = q$, và $m_k \le q^{n-k} m_n$ suy ra bằng quy nạp đi xuống từ $k = n$.
:::

Đây là [@jerrumsinclair1989, Theorem 5.1], và chứng minh ở trên là của họ. Phép thử `TestLogConcave` kiểm tra bất đẳng thức với một số đồ thị nhỏ.

## Định lý

Bây giờ chúng ta định lộ trình từ mỗi trạng thái $x \in \Omega$ đến mỗi cặp ghép hoàn hảo $y$. Chúng ta dùng các đường chính tắc của @sec:canp-monomer-dimer với một thay đổi về thứ tự: các thành phần là đường đi của $x \oplus y$ đứng trước, rồi đến các chu trình, mỗi nhóm theo thứ tự của các đỉnh nhỏ nhất. Nếu $x$ hoàn hảo thì mỗi đỉnh có một cạnh của $x$ và một cạnh của $y$, nên $x \oplus y$ chỉ có các chu trình. Nếu $x$ có các lỗ $u, v$ thì $u$ và $v$ là hai đầu mút của một đường đi của $x \oplus y$, đường đi này bắt đầu và kết thúc bằng các cạnh của $y$, và mọi thành phần khác là các chu trình. Vậy đường đi được tháo trước, bằng các nước đi trượt và một nước đi lên, qua các cặp ghép gần hoàn hảo tới một cặp ghép hoàn hảo. Sau đó mỗi chu trình được tháo bằng một nước đi xuống, các nước đi trượt và một nước đi lên, qua các cặp ghép gần hoàn hảo. Mọi trạng thái đều ở trong $\Omega$. Đây là lý do đường đi đứng trước: một nước đi xuống trên một cặp ghép gần hoàn hảo sẽ rời khỏi $\Omega$.

Chứng minh của @lem:canp-encoding áp dụng cho thứ tự này mà không cần thay đổi, vì bộ giải mã tìm toàn bộ $I \oplus F$ trước khi nó dùng thứ tự. Chúng ta dùng các phần 1, 2 và 4 của bổ đề.

::: theorem thm:canp-broder (Sự trộn của xích Broder) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from the variance bound through the perfect matchings and lem:canp-log-concave"}
Cho $G$ có $2n$ đỉnh, $m$ cạnh và $m_n \ge 1$. Khi đó xích Broder có $\pi(\mathcal{M}_n) = 1/(1 + q)$, và khe phổ của nó thỏa mãn
$$
\gamma \ge \frac{1}{8 m n (1 + q)^2} .
$$
:::

Kế hoạch của chứng minh như sau. Chúng ta chặn phương sai bởi một tổng chỉ trên các cặp $(x, y)$ với $y$ hoàn hảo, với cái giá là một thừa số $1/\pi(\mathcal{M}_n) = 1 + q$. Chúng ta định lộ trình cho các cặp này, và chặn tải trên một bước chuyển bởi số các tên $\eta$ có thể có. Các tên là các cặp ghép có ít nhất $n - 2$ cạnh, và tính lõm lôgarit chặn số lượng của chúng bởi $(1 + q) |\Omega|$.

::: proof
Vì $\pi$ đều, $\pi(\mathcal{M}_n) = m_n / (m_n + m_{n-1}) = 1/(1 + q)$. Viết $p = \pi(\mathcal{M}_n)$.

Bước 1. Với mọi hằng số $c$, $\operatorname{Var}_\pi(f) \le \sum_x \pi(x) (f(x) - c)^2$, vì trung bình làm cực tiểu vế phải. Lấy $c = f(y)$ với $y \in \mathcal{M}_n$, nhân với $\pi(y)/p$, và lấy tổng trên $y \in \mathcal{M}_n$:
$$
\operatorname{Var}_\pi(f) \le \frac1p \sum_{x \in \Omega} \sum_{y \in \mathcal{M}_n} \pi(x) \pi(y) \big(f(x) - f(y)\big)^2 .
$$

Bước 2. Cho $B$ là giá trị lớn nhất trên các bước chuyển $t$ của $\frac{1}{Q(t)} \sum \pi(x) \pi(y)$, trong đó tổng chạy trên các cặp $x \in \Omega$, $y \in \mathcal{M}_n$, $x \ne y$, mà đường của cặp đó dùng $t$. Cho $\ell$ là độ dài lớn nhất của các đường này. Bước Cauchy-Schwarz và phép đổi thứ tự của các tổng trong chứng minh của @thm:canp-canonical-paths cho
$$
\sum_{x \in \Omega} \sum_{y \in \mathcal{M}_n} \pi(x) \pi(y) \big(f(x) - f(y)\big)^2 \le 2 \ell B \, \mathcal{E}(f) .
$$
Vậy $\operatorname{Var}_\pi(f) \le (2 \ell B / p) \, \mathcal{E}(f)$, và $\gamma \ge p / (2 \ell B)$ theo @prop:canp-variational.

Bước 3. Chúng ta chặn $B$. Cố định một bước chuyển $t = (M, M')$. Mọi nước đi của xích đi giữa các cặp ghép có $n$ và $n - 1$ cạnh hoặc giữa hai cặp ghép có $n - 1$ cạnh, nên $|M \cup M'| = n$. Một cặp $(I, F)$ đi qua $t$ có $|I| \ge n - 1$ và $|F| = n$, nên phần 2 của @lem:canp-encoding cho
$$
|\eta| = |I| + |F| - |M \cup M'| - \tau \ge (n - 1) + n - n - 1 = n - 2 .
$$
Theo phần 4, các cặp khác nhau đi qua $t$ có các tên khác nhau. Vậy số cặp đi qua $t$ không quá $|\Omega'|$, trong đó $\Omega' = \mathcal{M}_n \cup \mathcal{M}_{n-1} \cup \mathcal{M}_{n-2}$. Theo @lem:canp-log-concave, $m_{n-2} \le q \, m_{n-1}$, nên
$$
|\Omega'| \le m_n + (1 + q) m_{n-1} \le (1 + q) |\Omega| .
$$
Mỗi cặp có trọng số $\pi(x) \pi(y) = |\Omega|^{-2}$, và $Q(t) = \frac{1}{2m |\Omega|}$. Vậy
$$
B \le 2 m |\Omega| \cdot \frac{(1 + q) |\Omega|}{|\Omega|^2} = 2 m (1 + q) .
$$

Bước 4. Đồ thị có $2n$ đỉnh, nên $\ell \le 2n$ như trong @sec:canp-monomer-dimer. Các bước 2 và 3 cho $\gamma \ge \frac{1}{1 + q} \cdot \frac{1}{2 \cdot 2n \cdot 2m (1 + q)} = \frac{1}{8 m n (1 + q)^2}$.
:::

Vậy xích Broder trộn trong thời gian đa thức trên mọi lớp đồ thị mà trên đó $q$ bị chặn bởi một đa thức theo $n$. Theo @eq:canp-lazy-mixing với $\pi_{\min} = 1/|\Omega|$ và $|\Omega| \le 2^m$, nó đạt tới khoảng cách $\varepsilon$ sau
$$
\big\lceil 8 m n (1 + q)^2 \big(m \ln 2 + \ln(1/\varepsilon)\big) \big\rceil
$$
bước. Jerrum và Sinclair đã chứng minh một cận loại này qua độ dẫn [@jerrumsinclair1989, Theorem 3.6]. Trên các đồ thị nhỏ, cận này yếu. Với $K_{3,3}$, chương trình tìm được $B = 9$ so với cận $72$, $\ell = 4$, và khe phổ chính xác $0.0904$, trong khi định lý hứa hẹn $1/3456 \approx 2.9 \cdot 10^{-4}$.

## Đếm các cặp ghép hoàn hảo

Một bộ lấy mẫu cho $\Omega$ tự nó không đếm được $\mathcal{M}_n$. Thay vào đó, chúng ta đếm bằng xích trên mọi cặp ghép, tại một hoạt độ lớn tới mức các cặp ghép hoàn hảo mang hơn một nửa trọng số.

::: corollary cor:canp-perfect-count (Đếm các cặp ghép hoàn hảo) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from thm:canp-count-matchings and lem:canp-log-concave"}
Cho $G$ có $2n$ đỉnh, $m$ cạnh và $m_n \ge 1$, và cho $\hat q \ge q$ là một số đã biết. Đặt $\lambda^* = 2 \hat q$. Khi đó $\pi_{\lambda^*}(\mathcal{M}_n) > \frac12$. Có một thuật toán Monte Carlo nhận $G$, $\hat q$, $\varepsilon \in (0, 1]$ và $\delta \in (0, 1)$, và với xác suất ít nhất là $1 - \delta$ cho ra một số nằm trong phạm vi thừa số $1 \pm \varepsilon$ của $m_n$. Thời gian chạy của nó bị chặn bởi một đa thức theo $n$, $m$, $\hat q$, $1/\varepsilon$ và $\max\{1, \ln(1/\delta)\}$.
:::

::: proof
Theo @lem:canp-log-concave, $m_{n-j} \le q^j m_n \le \hat q^j m_n$. Vậy
$$
Z(\lambda^*) = \sum_{j = 0}^{n} m_{n-j} \lambda^{*\,n-j} \le m_n \lambda^{*\,n} \sum_{j = 0}^{n} \Big(\frac{\hat q}{\lambda^*}\Big)^j = m_n \lambda^{*\,n} \sum_{j = 0}^{n} 2^{-j} < 2 \, m_n \lambda^{*\,n} ,
$$
và $p := \pi_{\lambda^*}(\mathcal{M}_n) = m_n \lambda^{*\,n} / Z(\lambda^*) > \frac12$. Ngoài ra $m_n = Z(\lambda^*) \, p / \lambda^{*\,n}$, nên chỉ cần ước lượng $Z(\lambda^*)$ và $p$, mỗi số trong phạm vi thừa số $1 \pm \varepsilon/3$, với xác suất thất bại không quá $\delta/2$ cho mỗi số. Khi đó tích nằm trong phạm vi $(1 \pm \varepsilon/3)^2$, và $(1 + \varepsilon/3)^2 \le 1 + \varepsilon$ và $(1 - \varepsilon/3)^2 \ge 1 - \varepsilon$ với $\varepsilon \le 1$.

Với $Z(\lambda^*)$, hãy để ý rằng $\lambda^* \ge 2n \ge 1/m$ theo @eq:canp-q-at-least-n, và dùng @thm:canp-count-matchings với $\varepsilon/3$ và $\delta/2$.

Với $p$, hãy rút $s' = \lceil 200/\varepsilon^2 \rceil$ cặp ghép, mỗi cặp ghép bằng một lần chạy mới của xích Jerrum-Sinclair với hoạt độ $\lambda^*$, đủ dài để đạt khoảng cách $\varepsilon/16$ theo @thm:canp-monomer-dimer. Cho $\hat p$ là tỉ phần các cặp ghép hoàn hảo trong số đó. Phân phối của một mẫu cho $\mathcal{M}_n$ một xác suất $p'$ với $|p' - p| \le \varepsilon/16$, nên $|p'/p - 1| \le \varepsilon/8$ và $p' \ge \frac12 - \frac1{16} = \frac{7}{16}$. Theo bất đẳng thức Chebyshev,
$$
\mathbb{P}\Big(|\hat p - p'| > \frac{\varepsilon}{6} p'\Big) \le \frac{36 \, (1 - p')}{s' \varepsilon^2 p'} \le \frac{36 \cdot 9}{7 \cdot 200} < \frac14 .
$$
Ngoài biến cố này, $\hat p / p$ nằm giữa $(1 - \varepsilon/8)(1 - \varepsilon/6) \ge 1 - \varepsilon/3$ và $(1 + \varepsilon/8)(1 + \varepsilon/6) \le 1 + \varepsilon/3$, bất đẳng thức sau đúng vì $\frac18 + \frac16 + \frac{1}{48} = \frac{5}{16} < \frac13$. Theo @prop:bins-median-trick, trung vị của $2k + 1 \ge 8 \ln(2/\delta)$ bản sao độc lập của $\hat p$ thất bại với xác suất không quá $\delta/2$.

Mọi lần chạy đều dùng các hoạt độ của @prop:canp-activity-steps cho tới $\lambda^* = 2 \hat q$, trên một đồ thị có $2n$ đỉnh. Vậy $\bar\lambda \le 2 \hat q$, và $|\ln \lambda_i| \le \max\{\ln m, \ln(2 \hat q)\}$. Theo @thm:canp-monomer-dimer, mỗi lần chạy cần một số bước đa thức theo $n$, $m$, $\hat q$ và $\ln(1/\varepsilon)$. Số các lần chạy là đa thức theo $n$, $\ln(m \hat q)$, $1/\varepsilon$ và $\max\{1, \ln(1/\delta)\}$.
:::

Với một đồ thị hai phía $G_A$ có ma trận kề hai phía $A$, số đếm $m_n$ là vĩnh thức $\operatorname{per} A$. Vậy hệ quả là một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho vĩnh thức trên mọi lớp ma trận $0/1$ mà trên đó $q$ có một cận đa thức đã biết. Mục tiếp theo cho một lớp như vậy.

::: check chk:canp-broder

1. Trong xích Broder trên $K_{3,3}$, có bao nhiêu nước đi rời một cặp ghép hoàn hảo, và có bao nhiêu nước đi rời một cặp ghép gần hoàn hảo với các lỗ $u, v$?
2. Tại sao đường chính tắc từ một cặp ghép gần hoàn hảo đến một cặp ghép hoàn hảo không thể bắt đầu bằng một chu trình?
:::

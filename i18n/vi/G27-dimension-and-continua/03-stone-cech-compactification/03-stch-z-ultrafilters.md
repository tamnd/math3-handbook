---
title: "Điểm từ các tập không điểm"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/03-stch-z-ultrafilters.md
source_hash: "4a9401aa"
translator: agent
reviewed_by: ""
---

Mục này dựng lại $\beta X$ từ các tập không điểm của $X$, như Gillman và Jerison đã làm [@gillmanjerison1960]. Mỗi điểm là một họ cực đại các tập không điểm.

Trong mục này, $X$ là một không gian Tychonoff và $\mathcal{Z}(X)$ là họ các tập không điểm của nó. Với $x \in X$, ta đặt $p_x = \{ Z \in \mathcal{Z}(X) : x \in Z \}$.

## Các z-bộ lọc

::: definition def:stch-z-filter (Z-bộ lọc, z-siêu lọc) {lean="none: the filters of Mathlib are filters of sets, and z-filters are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Một **z-bộ lọc** trên $X$ là một họ khác rỗng $\mathcal{F} \subseteq \mathcal{Z}(X)$ có ba tính chất sau.

1. $\varnothing \notin \mathcal{F}$.
2. Nếu $Z_1, Z_2 \in \mathcal{F}$ thì $Z_1 \cap Z_2 \in \mathcal{F}$.
3. Nếu $Z \in \mathcal{F}$ và $Z \subseteq Z'$ với $Z' \in \mathcal{Z}(X)$ thì $Z' \in \mathcal{F}$.

Một **z-siêu lọc** là một z-bộ lọc không phải là tập con thực sự của một z-bộ lọc khác. Một z-bộ lọc $\mathcal{F}$ là nguyên tố khi từ $Z_1 \cup Z_2 \in \mathcal{F}$ suy ra $Z_1 \in \mathcal{F}$ hoặc $Z_2 \in \mathcal{F}$.
:::

Đây là định nghĩa của một bộ lọc (@def:club-filter), với các tập không điểm thay cho mọi tập con. Khi $X$ rời rạc, hai định nghĩa trùng nhau (@exr:stch-discrete-z).

Họ $p_x$ là một z-siêu lọc. Thật vậy, cho $\mathcal{F} \supseteq p_x$ là một z-bộ lọc và $Z \in \mathcal{F}$. Nếu $x \notin Z$ thì hàm $f$ trong chứng minh của @lem:stch-zero-sets, phần 5, với $F = Z$, cho tập không điểm $W = \{ f \le \tfrac12 \}$; tập này chứa $x$ và không giao $Z$. Khi đó $W \in p_x$ và $\varnothing = W \cap Z \in \mathcal{F}$, điều này sai. Vậy $\mathcal{F} = p_x$.

::: lemma lem:stch-z-ultra (Các z-siêu lọc) {lean="none: the filters of Mathlib are filters of sets, and z-filters are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. Mỗi họ $\mathcal{S} \subseteq \mathcal{Z}(X)$ có tính chất giao hữu hạn là tập con của một z-siêu lọc.
2. Một z-bộ lọc $p$ là một z-siêu lọc khi và chỉ khi mỗi tập không điểm giao với mọi phần tử của $p$ đều thuộc $p$.
3. Mỗi z-siêu lọc là nguyên tố.
4. Mỗi z-bộ lọc nguyên tố là tập con của đúng một z-siêu lọc.
5. Nếu $X$ compact thì mỗi z-siêu lọc là $p_x$ với đúng một $x \in X$.
:::

::: proof
1. Các tập không điểm chứa một giao hữu hạn của những phần tử của $\mathcal{S}$ tạo thành một z-bộ lọc (@lem:stch-zero-sets). Sắp thứ tự các z-bộ lọc chứa $\mathcal{S}$ theo quan hệ bao hàm. Hợp của một xích khác rỗng các z-bộ lọc đó là một z-bộ lọc, vì hai phần tử bất kỳ của hợp nằm trong cùng một bộ lọc của xích. Xích rỗng có cận trên là z-bộ lọc của câu thứ nhất. Bổ đề Zorn (@thm:cho-zorn) cho một z-bộ lọc cực đại $p$. Mỗi z-bộ lọc chứa $p$ thì chứa $\mathcal{S}$, nên nó là $p$.

2. Cho $p$ là một z-siêu lọc, và cho $Z$ giao với mỗi phần tử của $p$. Các tập không điểm chứa một tập $Z \cap A$ với $A \in p$ tạo thành một z-bộ lọc chứa $p$ và $Z$. Do tính cực đại, z-bộ lọc này là $p$, nên $Z \in p$. Ngược lại, cho $p$ có tính chất trên, và cho $q \supseteq p$ là một z-bộ lọc. Mỗi $Z \in q$ giao với mỗi $A \in p$, vì $Z \cap A \in q$. Vậy $Z \in p$, và $q = p$.

3. Cho $Z_1 \cup Z_2 \in p$ với $Z_1, Z_2 \notin p$. Theo phần 2 có $A_1, A_2 \in p$ với $Z_1 \cap A_1 = Z_2 \cap A_2 = \varnothing$. Khi đó tập $(Z_1 \cup Z_2) \cap A_1 \cap A_2 = \varnothing$ thuộc $p$, điều này sai.

4. Theo phần 1, một z-bộ lọc nguyên tố $\mathcal{F}$ nằm trong một z-siêu lọc $p$. Cho $q \ne p$ là một z-siêu lọc thứ hai. Có $A \in p$ với $A \notin q$, và theo phần 2 có $B \in q$ với $A \cap B = \varnothing$. Theo @lem:stch-zero-sets, phần 4, có các tập không điểm $W_1, W_2$ với $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ và $W_2 \cap B = \varnothing$. Vì $X \in \mathcal{F}$ nên một trong hai tập $W_1, W_2$ thuộc $\mathcal{F}$. Tập đó không phải là $W_1$, vì $W_1 \cap A = \varnothing$ và $A \in p \supseteq \mathcal{F}$. Vậy $W_2 \in \mathcal{F}$, và $W_2 \notin q$ vì $W_2 \cap B = \varnothing$. Vậy $q \not\supseteq \mathcal{F}$.

5. Theo @thm:tcpt-fip có $x \in \bigcap p$. Khi đó $p \subseteq p_x$, nên $p = p_x$. Với $x \ne y$, @lem:stch-zero-sets, phần 5, cho một tập không điểm chứa $y$ và không chứa $x$, nên $p_x \ne p_y$.
:::

::: example ex:stch-z-interval (Các z-siêu lọc của hai khoảng)
Theo phần 5, các z-siêu lọc của $[0, 1]$ là các họ $p_x$. Không gian $(0, 1]$ có nhiều z-siêu lọc hơn. Các tập không điểm $(0, \frac1n] = Z(\max(t - \frac1n, 0))$ có tính chất giao hữu hạn và có giao rỗng. Theo phần 1, chúng nằm trong một z-siêu lọc $p$, và $p \ne p_x$ với mỗi $x$, vì $(0, \frac1n] \notin p_x$ khi $\frac1n < x$.
:::

## Phép dựng

Với $Z \in \mathcal{Z}(X)$, đặt $\hat{Z} = \{ p \in \beta_z X : Z \in p \}$, trong đó $\beta_z X$ là tập các z-siêu lọc trên $X$. Với một không gian rời rạc, đây là tập $\hat{A}$ của @thm:tych-beta-n.

::: theorem thm:stch-z-construction (Compact hóa Stone-Čech từ các z-siêu lọc) {lean="none: Mathlib builds StoneCech from ultrafilters of sets, not of zero sets; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $X$ là một không gian Tychonoff.

1. Các tập $\hat{Z}$ với $Z \in \mathcal{Z}(X)$ là một cơ sở của các tập đóng của một tôpô trên $\beta_z X$, và với tôpô này, $\beta_z X$ là một không gian Hausdorff compact.
2. Ánh xạ $\iota \colon X \to \beta_z X$, $\iota(x) = p_x$, là một phép nhúng có ảnh trù mật, và $\overline{\iota(Z)} = \hat{Z}$ với mỗi tập không điểm $Z$.
3. Cho $f \colon X \to [a, b]$ liên tục. Với mỗi $p \in \beta_z X$ có đúng một $r \in [a, b]$ sao cho $f^{-1}([r - \varepsilon, r + \varepsilon]) \in p$ với mọi $\varepsilon > 0$. Đặt $\bar{f}(p) = r$. Khi đó $\bar{f}$ liên tục và $\bar{f} \circ \iota = f$.
4. $(\beta_z X, \iota)$ là một compact hóa Stone-Čech của $X$. Nếu $(\beta X, \iota')$ là một compact hóa Stone-Čech thì có một phép đồng phôi $h \colon \beta_z X \to \beta X$ với $h \circ \iota = \iota'$.
:::

::: proof
*Bước 1: tôpô.* Theo @lem:stch-z-ultra, phần 3, và các tính chất của một z-bộ lọc, $\hat{Z}_1 \cup \hat{Z}_2 = (Z_1 \cup Z_2)^{\wedge}$ và $\hat{Z}_1 \cap \hat{Z}_2 = (Z_1 \cap Z_2)^{\wedge}$. Ngoài ra $\hat{\varnothing} = \varnothing$ và $\hat{X} = \beta_z X$. Ta gọi các tập đóng là các giao của những họ tập $\hat{Z}$. Chúng đóng với phép hợp hữu hạn, vì $\bigcap_i \hat{Z}_i \cup \bigcap_j \hat{W}_j = \bigcap_{i, j} (Z_i \cup W_j)^{\wedge}$, nên chúng là các tập đóng của một tôpô.

*Bước 2: tính compact.* Mỗi tập đóng là một giao của các tập đóng cơ sở, nên theo @thm:tcpt-fip, chỉ cần xét một họ $\{ \hat{Z}_i : i \in I \}$ các tập đóng cơ sở có tính chất giao hữu hạn. Thật vậy, nếu các tập đóng $C_j$ có tính chất giao hữu hạn và $C_j = \bigcap_i \hat{Z}_{j,i}$ thì họ tất cả các tập $\hat{Z}_{j,i}$ có tính chất giao hữu hạn và có cùng giao. Vì $\hat{Z}_1 \cap \dots \cap \hat{Z}_n = (Z_1 \cap \dots \cap Z_n)^{\wedge} \ne \varnothing$ nên họ $\{ Z_i \}$ có tính chất giao hữu hạn. Theo @lem:stch-z-ultra, phần 1, có một z-siêu lọc $p$ chứa mọi $Z_i$, và $p \in \bigcap_i \hat{Z}_i$.

*Bước 3: tính Hausdorff.* Cho $p \ne q$. Như trong chứng minh của @lem:stch-z-ultra, phần 4, có $A \in p$, $B \in q$ và các tập không điểm $W_1, W_2$ với $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ và $W_2 \cap B = \varnothing$. Khi đó $W_1 \notin p$ và $W_2 \notin q$. Vậy $U = \beta_z X \setminus \hat{W}_1$ và $V = \beta_z X \setminus \hat{W}_2$ là các lân cận mở của $p$ và $q$, và $U \cap V$ là phần bù của $(W_1 \cup W_2)^{\wedge} = \beta_z X$.

*Bước 4: phép nhúng.* Ánh xạ $\iota$ là đơn ánh theo @lem:stch-z-ultra, phần 5, và chứng minh của phần đó. Với mỗi tập không điểm, $\iota^{-1}(\hat{Z}) = Z$, nên $\iota$ liên tục, và $\iota(Z) = \hat{Z} \cap \iota(X)$. Mỗi tập đóng của $X$ là một giao $\bigcap_i Z_i$ của các tập không điểm (@lem:stch-zero-sets, phần 5), nên ảnh của nó là tập đóng $\bigcap_i \hat{Z}_i \cap \iota(X)$ của $\iota(X)$. Vậy $\iota$ là một phép nhúng.

Tập đóng $\hat{Z}$ chứa $\iota(Z)$. Nếu $p \in \hat{Z}$ và $\hat{W} \supseteq \iota(Z)$ thì $Z \subseteq W$, nên $W \in p$ và $p \in \hat{W}$. Vậy $\hat{Z} = \overline{\iota(Z)}$, và với $Z = X$, đẳng thức này nói rằng $\iota(X)$ trù mật.

*Bước 5: phép mở rộng.* Với $p \in \beta_z X$, đặt $p_f = \{ Z' \in \mathcal{Z}([a, b]) : f^{-1}(Z') \in p \}$. Vì $f^{-1}(Z(g)) = Z(g \circ f)$ và nghịch ảnh giữ nguyên giao, hợp và quan hệ bao hàm nên $p_f$ là một z-bộ lọc nguyên tố trên $[a, b]$. Theo @lem:stch-z-ultra, phần 4 và phần 5, nó nằm trong đúng một z-siêu lọc, và z-siêu lọc này là $p_r$ với một $r \in [a, b]$.

Với $s \in [a, b]$ và $\varepsilon > 0$, đặt $J_\varepsilon(s) = \{ t \in [a, b] : \lvert t - s \rvert \le \varepsilon \}$ và $K_\varepsilon(s) = \{ t \in [a, b] : \lvert t - s \rvert \ge \varepsilon \}$. Chúng là các tập không điểm (@lem:stch-zero-sets, phần 3) có hợp là $[a, b] \in p_f$. Vì $p_f \subseteq p_r$ và $r \notin K_\varepsilon(r)$ nên tính nguyên tố cho $J_\varepsilon(r) \in p_f$, nghĩa là $f^{-1}(J_\varepsilon(r)) \in p$. Ngược lại, nếu $J_\varepsilon(s) \in p_f \subseteq p_r$ với mỗi $\varepsilon$ thì $r \in J_\varepsilon(s)$ với mỗi $\varepsilon$, và $s = r$. Vì $x \in f^{-1}(J_\varepsilon(f(x)))$ với mỗi $\varepsilon$ nên $\bar{f}(p_x) = f(x)$.

Để chứng minh tính liên tục tại $p$, cho $r = \bar{f}(p)$ và $\varepsilon > 0$. Tập không điểm $W = f^{-1}(K_\varepsilon(r))$ không giao tập $f^{-1}(J_{\varepsilon/2}(r)) \in p$, nên $W \notin p$, và $U = \beta_z X \setminus \hat{W}$ là một lân cận mở của $p$. Cho $q \in U$ và $s = \bar{f}(q)$ với $\lvert s - r \rvert > \varepsilon$. Với $\delta = \lvert s - r \rvert - \varepsilon$ ta có $J_\delta(s) \subseteq K_\varepsilon(r)$, nên $W \supseteq f^{-1}(J_\delta(s)) \in q$, và $q \notin U$. Vậy $\lvert \bar{f} - r \rvert \le \varepsilon$ trên $U$.

*Bước 6: phép đồng nhất.* Một hàm liên tục bị chặn $g$ trên $\iota(X)$ có mở rộng $\bar{f}$ với $f = g \circ \iota$. Vậy $\iota(X)$ nhúng C* trong $\beta_z X$, và @prop:stch-c-star-criterion cùng @thm:tych-stone-cech cho phần 4.
:::

Vậy ta có thể lấy $\beta X = \beta_z X$, và $p$ trong @ex:stch-z-interval là một điểm của phần dư của $(0, 1]$.

::: check chk:stch-z-ultrafilters
1. Chỉ ra trực tiếp rằng $p_x$ là một z-bộ lọc nguyên tố.
2. Cho $X = (0, 1]$ và $f(t) = \sin(1/t)$. Cho $p$ là một z-siêu lọc chứa các tập $\{ 1/(2 \pi n + \pi/2) : n \ge k \}$ với mọi $k \ge 1$. Tìm $\bar{f}(p)$.
3. Cho $X$ rời rạc. Chỉ ra rằng mỗi tập $\hat{Z}$ vừa mở vừa đóng trong $\beta_z X$.
:::

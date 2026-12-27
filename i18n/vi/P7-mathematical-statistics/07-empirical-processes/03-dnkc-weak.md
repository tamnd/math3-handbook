---
title: "Hội tụ trong một không gian hàm"
source: content/P7-mathematical-statistics/07-empirical-processes/03-dnkc-weak.md
source_hash: "8090d4f9"
translator: agent
reviewed_by: ""
---

Ta muốn toàn bộ hàm $f \mapsto G_n f = \sqrt n \, (P_n f - P f)$ hội tụ theo phân phối.

## Một ánh xạ không đo được

Với một tập khác rỗng $T$, gọi $\ell^\infty(T)$ là không gian các hàm bị chặn $z : T \to \mathbb{R}$, với chuẩn $\lVert z \rVert_T = \sup_t \lvert z(t) \rvert$. Nếu $P F < \infty$ thì mỗi quỹ đạo của $G_n$ thuộc $\ell^\infty(\mathcal{F})$.

::: example ex:dnkc-not-measurable (Một quan sát)
Cho $\Omega = [0, 1]$ với các tập Borel và phân phối đều, và đặt $X(\omega) = \omega$. Với $n = 1$ và các nửa đường thẳng, quỹ đạo của $G_1$ là $z_s(t) = \mathbf{1}\{s \le t\} - t$ với $s = X$. Hai quỹ đạo có $s \ne s'$ cách nhau một khoảng bằng $1$. Cho $A \subset [0, 1]$ là một tập không phải là tập Borel, và gọi $U$ là hợp của các hình cầu mở bán kính $\frac12$ quanh mọi $z_s$ với $s \in A$. Khi đó $U$ là tập mở trong $\ell^\infty([0, 1])$, nhưng biến cố $\{z_X \in U\}$ là $A$. Vậy ánh xạ $\omega \mapsto z_{X(\omega)}$ không đo được đối với các tập Borel của $\ell^\infty([0, 1])$.
:::

Với một ánh xạ thực $Y$ trên một không gian xác suất, gọi *kỳ vọng ngoài* $E^* Y$ là cận dưới đúng của $E Z$ trên mọi hàm đo được $Z \ge Y$ có kỳ vọng tồn tại. Đặt $P^*(A) = E^* \mathbf{1}_A$. Ta dùng bốn quy tắc, cho các ánh xạ bị chặn hoặc không âm: $E^* Y = E Y$ nếu $Y$ đo được; $Y \le Y'$ kéo theo $E^* Y \le E^* Y'$; $E^*(Y + Y') \le E^* Y + E^* Y'$; và $P^*(Y \ge a) \le E^* Y / a$ với $Y \ge 0$ và $a > 0$. Ta nói rằng $Y_n \to 0$ *theo xác suất ngoài* nếu $P^*(\lvert Y_n \rvert > \varepsilon) \to 0$ với mọi $\varepsilon > 0$.

::: definition def:dnkc-weak (Hội tụ yếu với kỳ vọng ngoài) {lean="none: Mathlib chỉ có hội tụ yếu cho các phân phối Borel"}
Cho $\mathbb{D}$ là một không gian mêtric với khoảng cách $d$. Một *phần tử ngẫu nhiên* $X$ của $\mathbb{D}$ là một ánh xạ đo được Borel có mọi giá trị thuộc cùng một tập con khả li. Với các ánh xạ tùy ý $X_n$ từ các không gian xác suất vào $\mathbb{D}$, ta viết $X_n \Rightarrow X$ và gọi đây là *hội tụ yếu với kỳ vọng ngoài*, hay **hội tụ yếu trong không gian các hàm bị chặn** khi $\mathbb{D}$ là một không gian gồm các hàm bị chặn, nếu
$$ E^* h(X_n) \to E h(X) \qquad \text{với mọi hàm liên tục bị chặn } h : \mathbb{D} \to \mathbb{R} . $$
:::

Đối với các vectơ ngẫu nhiên, đây là [[weak-convergence-of-measures|hội tụ yếu]] thông thường (@def:wconv-weak).

Cho $\rho$ là một khoảng cách trên $T$, trong đó cho phép $\rho(s, t) = 0$ với $s \ne t$. Giả sử $T$ *hoàn toàn bị chặn*: với mỗi $\delta > 0$, có hữu hạn hình cầu bán kính $\delta$ phủ $T$. Gọi $UC_\rho(T)$ là tập các hàm liên tục đều trên $T$. Các hàm này đều bị chặn.

Tập này là khả li: các hàm bậc thang có giá trị hữu tỉ trên hữu hạn ô nhỏ xấp xỉ mỗi phần tử của tập với độ chính xác tùy ý. Giả sử mọi quỹ đạo của $X$ thuộc $UC_\rho(T)$, và mỗi $X(t)$ là một biến ngẫu nhiên. Khi đó với mỗi $z \in UC_\rho(T)$, chuẩn $\lVert X - z \rVert_T$ là cận trên đúng trên một tập đếm được và trù mật, nên chuẩn này đo được. Vì mỗi tập con mở của $UC_\rho(T)$ là hợp của đếm được hình cầu, $X$ là một phần tử ngẫu nhiên.

::: lemma lem:dnkc-portmanteau (Hàm Lipschitz và tập đóng) {lean="none: Mathlib chỉ có kết quả này cho các phân phối Borel"}
Cho $X$ là một phần tử ngẫu nhiên của $\mathbb{D}$. Các khẳng định sau tương đương:

1. $X_n \Rightarrow X$;
2. $E^* h(X_n) \to E h(X)$ với mọi hàm Lipschitz bị chặn $h$;
3. $\limsup_n P^*(X_n \in C) \le P(X \in C)$ với mọi tập đóng $C \subseteq \mathbb{D}$.
:::

::: proof
Phần 1 bao hàm phần 2. Giả sử phần 2 đúng, và cho $C \ne \emptyset$ là tập đóng. Các hàm Lipschitz $h_k(z) = \max(0, 1 - k \, d(z, C))$ giảm về $\mathbf{1}_C$. Vậy $\limsup_n P^*(X_n \in C) \le E h_k(X)$ với mỗi $k$, và vế phải tiến tới $P(X \in C)$.

Giả sử phần 3 đúng, và cho $h$ là một hàm liên tục bị chặn. Sau một phép tịnh tiến và một phép co giãn, ta có $0 \le h \le 1$. Với số nguyên $m \ge 1$, đặt $C_i = \{h \ge \frac im\}$, đây là một tập đóng. Khi đó
$$ \frac1m \sum_{i=1}^m \mathbf{1}_{C_i} \le h \le \frac1m + \frac1m \sum_{i=1}^m \mathbf{1}_{C_i} . $$
Vậy $\limsup_n E^* h(X_n) \le \frac1m + E h(X)$ với mỗi $m$. Áp dụng kết quả này cho $1 - h$, cùng với $1 \le E^* h(X_n) + E^* (1 - h(X_n))$, ta được $\liminf_n E^* h(X_n) \ge E h(X)$.
:::

## Tiêu chuẩn hội tụ

Với $z \in \ell^\infty(T)$ và $\delta > 0$, đặt $w_\delta(z) = \sup \{ \lvert z(s) - z(t) \rvert : \rho(s, t) < \delta \}$. Một dãy ánh xạ $X_n$ vào $\ell^\infty(T)$ được gọi là một **quá trình đồng liên tục tiệm cận** đối với $\rho$ nếu với mọi $\varepsilon > 0$
$$ \lim_{\delta \to 0} \, \limsup_{n \to \infty} \, P^* \big( w_\delta(X_n) > \varepsilon \big) = 0 . $$ {#eq:dnkc-equicontinuity}
Các quỹ đạo có thể có bước nhảy, nhưng các bước nhảy phải trở nên nhỏ (@fig:dnkc-equicontinuity).

::: figure fig:dnkc-equicontinuity {fig=p7-dnkc-equicontinuity width=1.0 panels=2}
Các quỹ đạo của $\sqrt n \, (F_n(t) - t)$ với dữ liệu đều. Dải tô màu có độ rộng $\delta = 0.05$ và nằm ở nơi quỹ đạo thay đổi nhiều nhất trên một khoảng cách nhỏ hơn $\delta$. (a) $n = 10$, với một thay đổi lớn. (b) $n = 1000$, với một thay đổi nhỏ hơn.
:::

::: theorem thm:dnkc-criterion (Tiêu chuẩn cho hội tụ yếu) {lean="none: Mathlib không có loại hội tụ yếu này"}
Cho $X_n$ là các ánh xạ vào $\ell^\infty(T)$ sao cho mỗi $X_n(t)$ là một biến ngẫu nhiên. Giả sử

1. với mọi $t_1, \ldots, t_k \in T$, các vectơ $(X_n(t_1), \ldots, X_n(t_k))$ hội tụ theo phân phối;
2. có một khoảng cách $\rho$ trên $T$ sao cho $T$ hoàn toàn bị chặn và $(X_n)$ đồng liên tục tiệm cận đối với $\rho$.

Khi đó có một phần tử ngẫu nhiên $X$ có mọi quỹ đạo thuộc $UC_\rho(T)$ sao cho $X_n \Rightarrow X$, và các vectơ của $X$ có các phân phối giới hạn của phần 1.
:::

::: proof
*Giới hạn.* Cho $T_0 \subseteq T$ là một tập đếm được và trù mật. Các phân phối giới hạn trong phần 1 tương thích với nhau, nên theo định lý Kolmogorov (@thm:indep-kolmogorov-extension), có các biến $X(t)$, $t \in T_0$, mà các vectơ của chúng có các phân phối này. Cho $T_1 \subseteq T_0$ là một tập hữu hạn. Biến cố $\lvert X(s) - X(t) \rvert > \varepsilon$ với một cặp $s, t \in T_1$ nào đó có $\rho(s, t) < \delta$ được cho bởi một tập mở của $\mathbb{R}^{T_1}$. Vậy theo @thm:wconv-portmanteau, xác suất của biến cố này không vượt quá $p(\delta, \varepsilon) = \limsup_n P^*(w_\delta(X_n) > \varepsilon)$. Cho $T_1$ tăng đến $T_0$. Ta được cùng một cận cho cận trên đúng trên mọi cặp $s, t \in T_0$ như vậy. Theo phần 2, có các số $\delta_m \to 0$ với $p(\delta_m, 2^{-m}) \le 2^{-m}$. Theo bổ đề Borel-Cantelli thứ nhất, hầu chắc chắn với mọi $m$ đủ lớn, các giá trị của $X$ tại những điểm của $T_0$ có khoảng cách nhỏ hơn $\delta_m$ khác nhau nhiều nhất là $2^{-m}$. Vậy $X$ liên tục đều trên $T_0$ và có thác triển là một phần tử của $UC_\rho(T)$; trên tập không đáng kể còn lại, đặt $X = 0$. Mỗi $X(t)$ là giới hạn của các biến ngẫu nhiên, nên $X$ là một phần tử ngẫu nhiên.

*So sánh.* Theo @lem:dnkc-portmanteau, ta chỉ cần xét các hàm $h$ có $\lvert h \rvert \le 1$ và $\lvert h(y) - h(z) \rvert \le \lVert y - z \rVert_T$. Cho $\delta > 0$. Chọn $t_1, \ldots, t_k \in T_0$ sao cho các hình cầu bán kính $\delta$ quanh các điểm này phủ $T$, và với mỗi $t$, chọn một chỉ số $j(t)$ có $\rho(t, t_{j(t)}) < \delta$. Đặt $(\pi z)(t) = z(t_{j(t)})$. Khi đó $\lVert z - \pi z \rVert_T \le w_\delta(z)$, và $h(\pi z)$ là một hàm liên tục bị chặn của vectơ $(z(t_1), \ldots, z(t_k))$. Vậy với mọi $\varepsilon > 0$
$$ \begin{aligned} \lvert E^* h(X_n) - E h(X) \rvert \le {} & \lvert E h(\pi X_n) - E h(\pi X) \rvert + 2 \varepsilon \\ & + 2 P^*( w_\delta(X_n) > \varepsilon ) + 2 P( w_\delta(X) > \varepsilon ) . \end{aligned} $$
Theo phần 1, số hạng thứ nhất tiến tới $0$ khi $n \to \infty$. Khi $\delta \to 0$, hai số hạng cuối tiến tới $0$, theo phần 2 và vì mọi quỹ đạo của $X$ liên tục đều. Sau đó cho $\varepsilon \to 0$. Vậy $X_n \Rightarrow X$. Ánh xạ từ $z$ đến $(z(t_1), \ldots, z(t_k))$ liên tục với mọi $t_j \in T$, nên các vectơ của $X$ có các phân phối giới hạn đó.
:::

Chiều đảo cũng đúng. Cho $X_n \Rightarrow X$ với các quỹ đạo của $X$ thuộc $UC_\rho(T)$. Tập $\{w_\delta \ge \varepsilon\}$ là đóng, vì $\lvert w_\delta(y) - w_\delta(z) \rvert \le 2 \lVert y - z \rVert_T$. Vậy theo @lem:dnkc-portmanteau, $\limsup_n P^*(w_\delta(X_n) \ge \varepsilon) \le P(w_\delta(X) \ge \varepsilon)$, và vế phải tiến tới $0$ khi $\delta \to 0$.

## Ánh xạ của các quá trình

::: proposition prop:dnkc-mapping (Định lý ánh xạ liên tục) {lean="none: Mathlib chỉ có kết quả này cho các phân phối Borel"}
Cho $X_n \Rightarrow X$ trong $\mathbb{D}$, giả sử mọi giá trị của $X$ thuộc $\mathbb{D}_0 \subseteq \mathbb{D}$, và cho $g : \mathbb{D} \to \mathbb{E}$ là một ánh xạ vào một không gian mêtric, liên tục tại mỗi điểm của $\mathbb{D}_0$. Khi đó $g(X_n) \Rightarrow g(X)$.
:::

::: proof
Trên $\mathbb{D}_0$, ánh xạ $g$ liên tục, nên $g(X)$ là một phần tử ngẫu nhiên. Cho $C \subseteq \mathbb{E}$ là tập đóng, và gọi $B$ là bao đóng của $g^{-1}(C)$. Nếu $z \in B \cap \mathbb{D}_0$ thì có các điểm $z_k \to z$ với $g(z_k) \in C$, nên $g(z) = \lim_k g(z_k) \in C$. Theo @lem:dnkc-portmanteau
$$ \limsup_n P^*(g(X_n) \in C) \le \limsup_n P^*(X_n \in B) \le P(X \in B) \le P(g(X) \in C) , $$
và bổ đề cho $g(X_n) \Rightarrow g(X)$.
:::

Chẳng hạn, từ $X_n \Rightarrow X$ trong $\ell^\infty(T)$, ta suy ra $\lVert X_n \rVert_T \Rightarrow \lVert X \rVert_T$.

::: corollary cor:dnkc-slutsky (Sai số nhỏ và các cặp độc lập) {lean="none: Mathlib không có loại hội tụ yếu này"}
1. Cho $X_n \Rightarrow X$ và $d(X_n, Y_n) \to 0$ theo xác suất ngoài. Khi đó $Y_n \Rightarrow X$.
2. Cho $X_n \Rightarrow X$ trong $\ell^\infty(T)$ và $Y_n \Rightarrow Y$ trong $\ell^\infty(S)$ như trong @thm:dnkc-criterion, và giả sử các vectơ của $X_n$ và của $Y_n$ độc lập với nhau với mỗi $n$. Khi đó $(X_n, Y_n) \Rightarrow (X, Y)$ với $X$ và $Y$ độc lập.
:::

::: proof
1. Với $\lvert h \rvert \le 1$ có hằng số Lipschitz $1$, ta có $\lvert E^* h(Y_n) - E^* h(X_n) \rvert \le \varepsilon + 2 P^*(d(X_n, Y_n) > \varepsilon)$.
2. Cặp này là một hàm trên hợp rời của $T$ và $S$. Đặt khoảng cách giữa hai điểm thuộc hai phần khác nhau bằng $1$, và thay mỗi khoảng cách đã cho bằng giá trị nhỏ hơn giữa nó và $1$. Hợp rời này hoàn toàn bị chặn. Nhờ tính độc lập, các vectơ đồng thời hội tụ đến những vectơ có hai phần độc lập, và @eq:dnkc-equicontinuity đúng trên hợp rời, vì hệ thức này đúng trên mỗi phần. Vậy ta áp dụng được @thm:dnkc-criterion.
:::

::: pitfall pit:dnkc-pointwise (Giới hạn tại từng điểm là chưa đủ)
Cho $U$ có phân phối đều trên $[0, 1]$ và $X_n(t) = \max(0, 1 - n \lvert t - U \rvert)$ trên $T = [0, 1]$. Tại hữu hạn điểm, vectơ các giá trị tiến tới $0$ theo xác suất. Nhưng $\sup_t X_n(t) = 1$ với mọi $n$. Đỉnh của đồ thị hẹp dần nhưng không thấp đi, nên @eq:dnkc-equicontinuity không đúng.
:::

::: check chk:dnkc-weak
1. Với những ánh xạ $X_n$ nào thì $E^* h(X_n) = E h(X_n)$ với mỗi hàm liên tục bị chặn $h$?
2. Chứng minh của @thm:dnkc-criterion dùng giả thiết $T$ hoàn toàn bị chặn ở đâu?
3. Quá trình $X_n(t) = \sin(nt + U)$ trên $[0, 1]$, với $U$ có phân phối đều trên $[0, 2\pi]$, có thỏa mãn @eq:dnkc-equicontinuity đối với khoảng cách thông thường không?
:::

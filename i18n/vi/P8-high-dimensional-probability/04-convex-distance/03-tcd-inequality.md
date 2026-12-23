---
title: "Bất đẳng thức Talagrand"
source: content/P8-high-dimensional-probability/04-convex-distance/03-tcd-inequality.md
source_hash: "93501de1"
translator: agent
reviewed_by: ""
---

Định lý của mục này chặn một mômen mũ của khoảng cách lồi, với các tập có xác suất bất kỳ.

::: theorem thm:tcd-talagrand (Bất đẳng thức Talagrand) {lean="none: không có trong Mathlib; phép quy nạp cần các độ đo trên các lát cắt"}
Cho $X = (X_1, \ldots, X_n)$ có các tọa độ độc lập nhận giá trị trong các tập đóng $S_i \subseteq \mathbb{R}^d$, và cho $A \subseteq S$ là một tập compact khác rỗng. Khi đó
$$ \mathbb{P}(A) \; \mathbb{E} \exp\Big( \frac{d_T(X, A)^2}4 \Big) \le 1 . $$ {#eq:tcd-talagrand}
:::

Đây là **bất đẳng thức khoảng cách lồi**. Theo bất đẳng thức Markov, từ đó suy ra $\mathbb{P}(A) \, \mathbb{P}(d_T(X, A) \ge t) \le e^{-t^2/4}$ với $t \ge 0$.

Để có kỳ vọng, ta cần một hàm đo được. Vì thế ta lấy một tập compact $A$.

::: lemma lem:tcd-measurable (Các tập compact) {lean="none: dùng khoảng cách lồi"}
Cho $A \subseteq S$ là một tập compact khác rỗng. Khi đó $\{ x \in S : d_T(x, A) \le a \}$ là một tập đóng với mỗi $a \ge 0$. Nói riêng, $x \mapsto d_T(x, A)$ là một hàm Borel.
:::

Khi qua giới hạn, các tọa độ khác nhau có thể trở thành bằng nhau, nhưng các tọa độ bằng nhau không thể trở thành khác nhau. Vì thế khi qua giới hạn, $d_T$ có thể nhảy xuống nhưng không thể nhảy lên. Một ví dụ là $A = \{0\}$ trong $[0, 1]$ với các điểm $\frac1k \to 0$. @exr:tcd-measurable trình bày các bước.

## Một bất đẳng thức cho các số

::: lemma lem:tcd-exponent (Trọng số tốt nhất) {lean="none: một liên kết mới, dự định cho chương này"}
Với mỗi $r \in (0, 1]$ có một $\lambda \in [0, 1]$ sao cho
$$ r^{-\lambda} e^{(1 - \lambda)^2/4} \le 2 - r . $$ {#eq:tcd-exponent}
Khi $r \le e^{-1/2}$ ta có thể lấy $\lambda = 0$, và khi $r \ge e^{-1/2}$ ta có thể lấy $\lambda = 1 + 2 \log r$.
:::

Hai cách chọn này là các vị trí mà tại đó vế trái nhỏ nhất. @exr:tcd-exponent chứng minh bổ đề, và @fig:tcd-exponent cho thấy hai vế gần nhau đến mức nào.

::: figure fig:tcd-exponent {fig=p8-tcd-exponent width=0.62}
Giá trị nhỏ nhất của $r^{-\lambda} e^{(1-\lambda)^2/4}$ theo $\lambda \in [0, 1]$ (nét liền) và đường thẳng $2 - r$ (nét đứt). Khi $r \le e^{-1/2} = 0.607$ (đường mảnh), giá trị nhỏ nhất là $e^{1/4} = 1.284$. Hai đường tiếp xúc nhau tại $r = 1$ (chấm).
:::

## Chứng minh

Ta chứng minh bằng quy nạp theo $n$. Cắt tập $A \subseteq S' \times S_{n+1}$ tại tọa độ cuối $\omega$. Lát cắt $A_\omega$ có thể nhỏ. Hình chiếu $B$ của $A$ xuống $S'$ thì lớn hơn, nhưng dùng nó ta phải trả thêm một lần đổi, ở tọa độ cuối. Ta đi đến $A_\omega$ với trọng số $\lambda$ và đến $B$ với trọng số $1 - \lambda$. @fig:tcd-induction cho thấy các tập này.

::: figure fig:tcd-induction {fig=p8-tcd-induction width=0.72}
Một tập compact $A$ (tô màu) trong tích $S' \times S_{n+1}$, lát cắt $A_\omega$ của nó ở độ cao $\omega$ (nét đậm) và hình chiếu $B$ của nó xuống $S'$ (nét đậm, nằm trên trục, dưới các đường nét đứt). Đường nằm ngang mảnh là độ cao $\omega$. Từ $(x, \omega)$ ta có thể đi ở độ cao $\omega$ đến $A_\omega$, hoặc đổi tọa độ cuối và đi đến một điểm của $A$ nằm phía trên $B$.
:::

::: proof (Chứng minh @thm:tcd-talagrand)
Nếu $\mathbb{P}(A) = 0$ thì không có gì phải chứng minh, vì $d_T^2 \le n$. Giả sử $\mathbb{P}(A) > 0$.

*Một tọa độ.* Với $n = 1$, giá duy nhất là $\alpha_1 = 1$, nên $d_T(x, A)$ bằng $0$ trên $A$ và bằng $1$ ở ngoài $A$. Đặt $p = \mathbb{P}(A)$. Vì $e^{1/4} \le 2$, ta được
$$ p \; \mathbb{E} \, e^{d_T(X, A)^2/4} = p \big( p + (1 - p) e^{1/4} \big) \le p (2 - p) \le 1 . $$

*Khoảng cách trong một tích có thêm một tọa độ.* Giả sử định lý đúng với $n$ tọa độ. Đặt $S' = S_1 \times \cdots \times S_n$, và cho $A \subseteq S' \times S_{n+1}$ là một tập compact. Với $\omega \in S_{n+1}$, đặt
$$ A_\omega = \{ y \in S' : (y, \omega) \in A \} , \qquad B = \{ y \in S' : (y, \omega') \in A \text{ với một } \omega' \in S_{n+1} \text{ nào đó} \} . $$
Cả hai tập đều compact, $B$ khác rỗng, và $A_\omega \subseteq B$. Ta khẳng định rằng với $x \in S'$, $\omega \in S_{n+1}$ và $0 \le \lambda \le 1$,
$$ d_T((x, \omega), A)^2 \le (1 - \lambda)^2 + \lambda \, d_T(x, A_\omega)^2 + (1 - \lambda) \, d_T(x, B)^2 , $$ {#eq:tcd-step}
nếu $A_\omega \ne \emptyset$. Nếu $A_\omega = \emptyset$ thì khẳng định là @eq:tcd-step với $\lambda = 0$ và không có số hạng ở giữa.

Gọi $u \in V(x, A_\omega)$ và $w \in V(x, B)$ là các điểm gần $0$ nhất. Với $y \in A_\omega$, vectơ sai khác của $(x, \omega)$ và $(y, \omega)$ là $(h(x, y), 0)$, nên $(u, 0) \in V((x, \omega), A)$. Với mỗi $y \in B$ có một $\omega'$ sao cho $(y, \omega') \in A$, và vectơ sai khác là $(h(x, y), \mathbf{1}_{\omega \ne \omega'})$. Lấy trung bình của các vectơ này với các trọng số của $w$. Kết quả là $(w, s) \in V((x, \omega), A)$ với một $s \in [0, 1]$ nào đó. Bao lồi là một tập lồi, nên nó chứa $\lambda (u, 0) + (1 - \lambda)(w, s)$. Theo @prop:tcd-hull và tính lồi của $\lvert \cdot \rvert^2$,
$$ d_T((x, \omega), A)^2 \le \lvert \lambda u + (1 - \lambda) w \rvert^2 + (1 - \lambda)^2 s^2 \le \lambda \lvert u \rvert^2 + (1 - \lambda) \lvert w \rvert^2 + (1 - \lambda)^2 . $$
Đây là khẳng định cần chứng minh. Khi $A_\omega = \emptyset$, ta chỉ dùng $(w, s)$.

*Kỳ vọng theo các tọa độ đầu.* Gọi $X'$ là $n$ tọa độ đầu của $X$, và viết $\mathbb{P}'$ cho phân phối của chúng. Cố định $\omega$, rồi đặt $q = \mathbb{P}'(B)$ và $p(\omega) = \mathbb{P}'(A_\omega)$. Theo @thm:fub-tonelli, hàm $p$ đo được và $\mathbb{P}(A) = \mathbb{E} \, p(X_{n+1}) \le q$, nên $q > 0$. Ta chứng minh rằng
$$ I(\omega) := \mathbb{E} \exp\Big( \frac{d_T((X', \omega), A)^2}4 \Big) \le \frac1q \Big( 2 - \frac{p(\omega)}q \Big) . $$ {#eq:tcd-section}
Nếu $p(\omega) = 0$ thì từ @eq:tcd-step với $\lambda = 0$ và giả thiết quy nạp cho $B$, ta được $I(\omega) \le e^{1/4}/q \le 2/q$. Bây giờ giả sử $p(\omega) > 0$, và lấy $0 < \lambda < 1$. Theo @eq:tcd-step và bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $\frac1\lambda$ và $\frac1{1-\lambda}$,
$$ I(\omega) \le e^{(1-\lambda)^2/4} \Big( \mathbb{E} \, e^{d_T(X', A_\omega)^2/4} \Big)^\lambda \Big( \mathbb{E} \, e^{d_T(X', B)^2/4} \Big)^{1-\lambda} \le e^{(1-\lambda)^2/4} \, p(\omega)^{-\lambda} \, q^{-(1-\lambda)} . $$
Với $\lambda = 0$ và $\lambda = 1$, cận này vẫn đúng mà không cần bất đẳng thức Hölder. Vế phải bằng $\frac1q r^{-\lambda} e^{(1-\lambda)^2/4}$ với $r = p(\omega)/q \in (0, 1]$. Bây giờ @lem:tcd-exponent cho ta @eq:tcd-section.

*Kỳ vọng theo tọa độ cuối.* Biến $X_{n+1}$ độc lập với $X'$. Theo @thm:fub-tonelli, kỳ vọng của $I(X_{n+1})$ chính là kỳ vọng trong định lý. Đặt $r = \mathbb{P}(A)/q$. Khi đó
$$ \mathbb{P}(A) \, \mathbb{E} \exp\Big( \frac{d_T(X, A)^2}4 \Big) \le \frac{\mathbb{P}(A)}q \Big( 2 - \frac{\mathbb{P}(A)}q \Big) = r(2 - r) \le 1 . $$
:::

## Mọi tập Borel

Dạng tiếp theo của bất đẳng thức tránh mọi câu hỏi về việc khoảng cách có đo được hay không.

::: corollary cor:tcd-borel (Hai tập cách nhau một khoảng) {lean="none: dựa trên thm:tcd-talagrand"}
Cho $A, B \subseteq S$ là các tập Borel, trong đó $A \ne \emptyset$, và cho $t \ge 0$. Nếu $d_T(x, A) \ge t$ với mỗi $x \in B$ thì
$$ \mathbb{P}(A) \, \mathbb{P}(B) \le e^{-t^2/4} . $$ {#eq:tcd-borel}
:::

::: proof
Giả sử $\mathbb{P}(A) > 0$, và lấy $0 < \delta < \mathbb{P}(A)$. Phân phối của $X$ là một độ đo Borel trên $\mathbb{R}^{nd}$ có tổng khối lượng $1$, nên theo @thm:rmk-regular có một tập compact $K \subseteq A$ sao cho $\mathbb{P}(K) \ge \mathbb{P}(A) - \delta$. Với $x \in B$ ta có $d_T(x, K) \ge d_T(x, A) \ge t$. Vậy từ @thm:tcd-talagrand và bất đẳng thức Markov, ta được $\mathbb{P}(K) \, \mathbb{P}(B) \le e^{-t^2/4}$. Cho $\delta \to 0$.
:::

Với $\mathbb{P}(A) = \frac12$, ta được $\mathbb{P}(B) \le 2e^{-t^2/4}$, và cận này nhỏ hơn $1$ phần trăm khi $t \ge 4.61$.

::: remark rem:tcd-general (Các tích khác)
Talagrand chứng minh @eq:tcd-talagrand với các không gian xác suất bất kỳ thay cho các tập đóng $S_i$, và với mỗi tập đo được $A$ của tích [@talagrand1995, Mục 4.1]. Khi đó $d_T(\cdot, A)$ không nhất thiết đo được, và một tích phân trên thay cho kỳ vọng.
:::

::: check chk:tcd-inequality
1. Chứng minh dùng tính độc lập của các tọa độ ở đâu?
2. Vì sao chứng minh không lấy $\lambda = 1$ với mỗi $\omega$, và vì sao không lấy $\lambda = 0$?
:::

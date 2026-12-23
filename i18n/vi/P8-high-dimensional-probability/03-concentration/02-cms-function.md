---
title: "Các tập lớn lấp đầy không gian"
source: content/P8-high-dimensional-probability/03-concentration/02-cms-function.md
source_hash: "d19a5e8d"
translator: agent
reviewed_by: ""
---

Nửa $\{ \xi_1 \le 0 \}$ của mặt cầu trong $\mathbb{R}^{1000}$ có độ đo $\frac12$. Theo @prop:cms-cap, các điểm có $\xi_1 \le \frac1{10}$ có độ đo lớn hơn $0.99$. Vậy nửa mặt cầu đó cùng với các điểm ở gần nó chiếm gần như toàn bộ độ đo. Có phải mọi tập có một nửa độ đo đều có tính chất này không?

::: definition def:cms-concentration-function (Hàm tập trung) {lean="none: một định nghĩa mới của bộ sách này, không có trong Mathlib"}
Cho $(T, d)$ là một không gian mêtric với một độ đo xác suất $\mu$ trên các tập Borel của nó. Lân cận mở bán kính $t$ của một tập khác rỗng $A \subseteq T$ là $A_t = \{ x \in T : d(x, A) < t \}$. **Hàm tập trung** của $(T, d, \mu)$ là
$$ \alpha(t) = \sup \big\{ 1 - \mu(A_t) : A \subseteq T \text{ là một tập Borel với } \mu(A) \ge \tfrac12 \big\} \qquad (t > 0) . $$ {#eq:cms-alpha}
:::

Vậy với mỗi tập chiếm ít nhất một nửa độ đo, phần nằm ngoài lân cận bán kính $t$ của tập đó có độ đo không vượt quá $\alpha(t)$. Hàm $\alpha$ không tăng, và không vượt quá $\frac12$. @fig:cms-function cho thấy một tập và hai lân cận trong mặt phẳng với độ đo Gauss.

::: figure fig:cms-function {fig=p8-cms-function width=0.62}
Một tập $A$ trong mặt phẳng với $\gamma^2(A) = 0.50$ (màu đậm) và các lân cận $A_{1/2}$ và $A_1$ của nó. Độ đo của hai lân cận là $0.83$ và $0.95$. Chúng tôi lấy $400$ điểm theo phân phối $\gamma^2$; các điểm nằm ngoài khung hình bị bỏ qua.
:::

Các không gian của chương này đi thành từng họ, với một không gian cho mỗi số chiều $n$. Ta nói đến **sự tập trung độ đo** khi $\alpha(t)$ đã gần $0$ với một $t$ nhỏ so với khoảng cách giữa hai điểm điển hình. Trên mặt cầu, hai điểm điển hình cách nhau khoảng $\sqrt2$, và ta sẽ tìm được $\alpha(t) \le 2e^{-cnt^2}$. Trong không gian Gauss, khoảng cách điển hình gần bằng $\sqrt{2n}$, và ta sẽ tìm được $\alpha(t) \le 2e^{-ct^2}$ với một $c$ không phụ thuộc vào $n$.

## Từ tập đến hàm và ngược lại

Dạng hữu ích của sự tập trung nói về các hàm. Ta viết $Mf$ cho một [[median|trung vị]] của $f$ đối với $\mu$, nên $\mu(f \le Mf) \ge \frac12$ và $\mu(f \ge Mf) \ge \frac12$.

::: proposition prop:cms-equivalence (Các tập và các hàm Lipschitz) {lean="none: một liên kết mới, dự định cho chương này"}
Gọi $\alpha$ là hàm tập trung của $(T, d, \mu)$, và cho $t > 0$.

1. Với mỗi hàm $1$-Lipschitz $f : T \to \mathbb{R}$ và mỗi trung vị $Mf$ của $f$,
$$ \mu(f \ge Mf + t) \le \alpha(t) , \qquad \mu(f \le Mf - t) \le \alpha(t) , \qquad \mu(\lvert f - Mf \rvert \ge t) \le 2\alpha(t) . $$ {#eq:cms-median-tail}
2. Cho $\beta \ge 0$ là một số sao cho $\mu(f \ge Mf + t) \le \beta$ với mỗi hàm $1$-Lipschitz $f$ và mỗi trung vị $Mf$ của $f$. Khi đó $\alpha(t) \le \beta$.
:::

Với một hàm $f$, ta dùng tập $\{ f \le Mf \}$; với một tập $A$, ta dùng khoảng cách đến $A$.

::: proof
1. Tập $A = \{ f \le Mf \}$ có độ đo ít nhất là $\frac12$. Nếu $x \in A_t$ thì có một $y \in A$ với $d(x, y) < t$, nên $f(x) \le f(y) + d(x, y) < Mf + t$. Vậy $\{ f \ge Mf + t \}$ và $A_t$ rời nhau. Hàm $-f$ có trung vị $-Mf$, và điều này cho đuôi dưới. Tập ứng với cận hai phía là hợp của hai tập trên. @exr:cms-sets-functions yêu cầu bạn trình bày chi tiết, và xét cả trường hợp hàm $L$-Lipschitz.

2. Cho $\mu(A) \ge \frac12$. Hàm $f(x) = d(x, A)$ là $1$-Lipschitz, vì $d(x, a) \le d(x, y) + d(y, a)$ với mỗi $a \in A$. Hàm này bằng $0$ trên $A$ và không âm ở mọi nơi, nên $0$ là một trung vị. Tập $\{ f \ge t \}$ là phần bù của $A_t$. Vậy $1 - \mu(A_t) = \mu(f \ge 0 + t) \le \beta$. Lấy cận trên đúng theo $A$.
:::

Vậy $\alpha(t)$ là cận trên đúng của $\mu(f \ge Mf + t)$ lấy theo các hàm $1$-Lipschitz $f$ và các trung vị của chúng.

## Kỳ vọng thay cho trung vị

Trung vị phù hợp với các tập, nhưng các chứng minh bằng mômen mũ lại cho kỳ vọng. Ta có thể đổi trung vị lấy kỳ vọng và ngược lại, và chỉ mất một nhân tử hằng số trong số mũ.

::: lemma lem:cms-median-mean (Trung vị và kỳ vọng) {lean="none: một liên kết mới, dự định cho chương này"}
Cho $Y$ là một biến ngẫu nhiên và cho $K > 0$.

1. Giả sử $\mathbb{P}(\lvert Y - m \rvert \ge t) \le 2e^{-t^2/K^2}$ với một $m \in \mathbb{R}$ nào đó và mọi $t \ge 0$. Khi đó $Y$ khả tích, $\lvert \mathbb{E} Y - m \rvert \le \sqrt\pi \, K$, và $\mathbb{P}(\lvert Y - \mathbb{E} Y \rvert \ge t) \le 2e^{-t^2/(12K^2)}$ với mọi $t \ge 0$.
2. Giả sử $Y$ khả tích và $\mathbb{P}(\lvert Y - \mathbb{E} Y \rvert \ge t) \le 2e^{-t^2/K^2}$ với mọi $t \ge 0$. Khi đó mỗi trung vị $m$ của $Y$ có $\lvert m - \mathbb{E} Y \rvert \le K \sqrt{\log 4}$, và $\mathbb{P}(\lvert Y - m \rvert \ge t) \le 2e^{-t^2/(10K^2)}$ với mọi $t \ge 0$.
:::

Các giả thiết chặn một chuẩn $\psi_2$, và bất đẳng thức tam giác cho phép đổi tâm. @exr:cms-median-mean trình bày các bước.

::: check chk:cms-function
1. Tính $\alpha(t)$ cho không gian gồm hai điểm cách nhau một khoảng $1$, mỗi điểm có độ đo $\frac12$.
2. Cho $f$ là $L$-Lipschitz với $L > 0$. Bạn thu được cận nào cho $\mu(f \ge Mf + t)$?
3. Phần 1 của mệnh đề cho biết điều gì về một hàm hằng?
:::

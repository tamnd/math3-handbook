---
title: "Các hàm lồi"
source: content/P8-high-dimensional-probability/04-convex-distance/04-tcd-convex.md
source_hash: "604d191d"
translator: agent
reviewed_by: ""
---

Cho $K$ là một tập lồi trong hình lập phương $[0, 1]^n$, và cho $x$ là một điểm của hình lập phương. Nếu $x$ ở xa $K$ theo khoảng cách Euclid thì $x$ cũng ở xa $K$ theo khoảng cách lồi, và khoảng cách lồi có thể lớn hơn nhiều (@fig:tcd-convex).

::: lemma lem:tcd-convex-set (Khoảng cách Euclid đến một tập lồi) {lean="none: dùng khoảng cách lồi"}
Cho $K \subseteq [0, 1]^n$ là một tập lồi khác rỗng, và cho $x \in [0, 1]^n$. Khi đó $d(x, K) \le d_T(x, K)$, trong đó $d$ là khoảng cách Euclid.
:::

::: proof
Cho $v = \sum_j \lambda_j h(x, y_j)$ là một điểm của $V(x, K)$, với $y_j \in K$. Điểm $z = \sum_j \lambda_j y_j$ thuộc $K$. Với mỗi tọa độ, $\lvert x_i - y_{j,i} \rvert \le \mathbf{1}_{x_i \ne y_{j,i}}$, vì cả hai số đều thuộc $[0, 1]$. Vậy
$$ \lvert x_i - z_i \rvert \le \sum_j \lambda_j \lvert x_i - y_{j,i} \rvert \le \sum_j \lambda_j \mathbf{1}_{x_i \ne y_{j,i}} = v_i , $$
và $d(x, K) \le \lvert x - z \rvert \le \lvert v \rvert$. Lấy giá trị nhỏ nhất theo $v$ (@prop:tcd-hull).
:::

::: figure fig:tcd-convex {fig=p8-tcd-convex width=0.98 panels=2}
Một tập lồi $K$ trong hình vuông và đỉnh $x = (1, 1)$. Bên trái: khoảng cách Euclid từ $x$ đến $K$ (đoạn thẳng) là $0.45$. Bên phải: không có điểm nào của $K$ có tọa độ bằng $1$, nên vectơ sai khác duy nhất là $(1, 1)$, và khoảng cách lồi (mũi tên) là $\sqrt2$.
:::

::: theorem thm:tcd-convex (Các hàm Lipschitz lồi) {lean="none: dựa trên thm:tcd-talagrand"}
Cho $X_1, \ldots, X_n$ là các biến ngẫu nhiên độc lập nhận giá trị trong $[0, 1]$, cho $f : [0, 1]^n \to \mathbb{R}$ là một hàm lồi và $1$-Lipschitz đối với khoảng cách Euclid, và cho $Mf$ là một trung vị của $f(X)$. Khi đó với mỗi $t \ge 0$,
$$ \mathbb{P}\big( \lvert f(X) - Mf \rvert \ge t \big) \le 4e^{-t^2/4} . $$ {#eq:tcd-convex}
:::

Định lý không có giả thiết nào về phân phối của các $X_i$. Các phân phối này có thể rời rạc, và có thể khác nhau.

::: proof
Cho $a \in \mathbb{R}$ và $t > 0$. Đặt $A = \{ x : f(x) \le a \}$ và $D = \{ x : f(x) \ge a + t \}$. Ta chứng minh rằng
$$ \mathbb{P}\big( f(X) \le a \big) \, \mathbb{P}\big( f(X) \ge a + t \big) \le e^{-t^2/4} . $$ {#eq:tcd-two-levels}
Điều này hiển nhiên khi $A = \emptyset$. Giả sử $A \ne \emptyset$. Tập $A$ lồi vì $f$ lồi, và cả hai tập đều đóng. Với $x \in D$ và $y \in A$ ta có $t \le f(x) - f(y) \le \lvert x - y \rvert$. Vậy $d_T(x, A) \ge d(x, A) \ge t$ theo @lem:tcd-convex-set, và @cor:tcd-borel cho ta @eq:tcd-two-levels.

Lấy $a = Mf$. Thừa số thứ nhất ít nhất là $\frac12$, nên $\mathbb{P}(f(X) \ge Mf + t) \le 2e^{-t^2/4}$. Bây giờ lấy $a = Mf - t$. Thừa số thứ hai là $\mathbb{P}(f(X) \ge Mf) \ge \frac12$, nên $\mathbb{P}(f(X) \le Mf - t) \le 2e^{-t^2/4}$. Cộng hai cận này, ta được @eq:tcd-convex. Với $t = 0$, cận lớn hơn $1$.
:::

Nếu các giá trị của $X_i$ nằm trong một khoảng có độ dài $\ell$, còn $f$ là một hàm lồi và $L$-Lipschitz với $L > 0$ thì ta đổi thang cả các biến và hàm. Cận trở thành $4 \exp\big( -\frac{t^2}{4\ell^2L^2} \big)$. Với các dấu ngẫu nhiên, $\ell = 2$. @exr:tcd-mean thay trung vị bằng kỳ vọng.

## Chuẩn của một ma trận ngẫu nhiên

::: corollary cor:tcd-matrix-norm (Chuẩn của một ma trận có các phần tử bị chặn) {lean="none: dựa trên thm:tcd-convex"}
Cho $R$ là một ma trận cỡ $m \times n$ có các phần tử ngẫu nhiên độc lập thuộc $[-1, 1]$, và cho $M$ là một trung vị của [[operator-norm|chuẩn toán tử]] $\lVert R \rVert$. Khi đó với mỗi $t \ge 0$,
$$ \mathbb{P}\big( \big\lvert \lVert R \rVert - M \big\rvert \ge t \big) \le 4e^{-t^2/16} . $$ {#eq:tcd-matrix-norm}
:::

::: proof
Chuẩn là một hàm lồi của $mn$ phần tử, theo bất đẳng thức tam giác. Với hai ma trận $R$ và $R'$ ta có $\big\lvert \lVert R \rVert - \lVert R' \rVert \big\rvert \le \lVert R - R' \rVert$. Số này không vượt quá căn bậc hai của tổng bình phương các phần tử của $R - R'$ (@thm:norm-sigma), và căn đó chính là khoảng cách Euclid. Vậy chuẩn là một hàm $1$-Lipschitz, và ta áp dụng @thm:tcd-convex với $\ell = 2$ và $L = 1$.
:::

Cận không chứa $m$ và cũng không chứa $n$. Bản thân chuẩn thì tăng: với các dấu ngẫu nhiên, $\lVert R \rVert \ge \sqrt n$, vì mỗi hàng có độ dài $\sqrt n$.

::: example ex:tcd-signs (Các ma trận ở đầu chương)
Với $m = n = 200$ và các dấu ngẫu nhiên, cận @eq:tcd-matrix-norm nhỏ hơn $0.05$ khi $t = 8.4$. Độ lệch chuẩn trong @fig:tcd-norms là $0.31$, nên ở đây cận còn xa mới chặt.
:::

## Tổng các vectơ với các dấu ngẫu nhiên

Cho $v_1, \ldots, v_n$ là các vectơ của một không gian định chuẩn $E$, và gọi $E^*$ là không gian các phiếm hàm tuyến tính bị chặn. *Phương sai yếu* của tổng $\sum \varepsilon_i v_i$ là
$$ \sigma^2 = \sup \Big\{ \sum_{i=1}^n \varphi(v_i)^2 : \varphi \in E^*, \ \lVert \varphi \rVert \le 1 \Big\} . $$ {#eq:tcd-weak-variance}
Đây là cận trên đúng của các phương sai của các biến thực $\varphi\big( \sum \varepsilon_i v_i \big)$ với $\lVert \varphi \rVert \le 1$.

::: corollary cor:tcd-banach (Một tổng ngẫu nhiên trong một không gian định chuẩn) {lean="none: dựa trên thm:tcd-convex"}
Cho $\varepsilon_1, \ldots, \varepsilon_n$ là các dấu ngẫu nhiên độc lập, giả sử $\sigma > 0$, và cho $M$ là một trung vị của $Z = \big\lVert \sum \varepsilon_i v_i \big\rVert$. Khi đó $\mathbb{P}(\lvert Z - M \rvert \ge t) \le 4e^{-t^2/(16\sigma^2)}$ với mỗi $t \ge 0$.
:::

Hàm $x \mapsto \lVert \sum x_i v_i \rVert$ lồi, và @exr:tcd-banach chứng minh rằng $\sigma$ là hằng số Lipschitz nhỏ nhất của hàm này. Với ma trận gồm các dấu ngẫu nhiên, các $v_i$ là $mn$ ma trận có đúng một phần tử bằng $1$ và các phần tử khác bằng $0$. Khi đó $\sigma = 1$, vì chuẩn là một hàm $1$-Lipschitz và không hằng số nào nhỏ hơn dùng được: một ma trận có một phần tử bằng $1$ và các phần tử khác bằng $0$ thì có chuẩn $1$. Nhưng $M \ge \sqrt n$.

::: check chk:tcd-convex
1. Cho $f$ là một hàm lõm và $1$-Lipschitz trên $[0, 1]^n$. Bất đẳng thức @eq:tcd-convex có đúng với $f$ không?
2. Hàm $f(x) = d(x, A)$ của @sec:tcd-opening là $1$-Lipschitz. Vì sao không áp dụng được @thm:tcd-convex, và nếu thay $A$ bằng tập nào thì áp dụng được?
:::

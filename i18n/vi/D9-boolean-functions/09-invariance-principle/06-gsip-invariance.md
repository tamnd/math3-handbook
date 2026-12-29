---
title: "Nguyên lý bất biến"
source: content/D9-boolean-functions/09-invariance-principle/06-gsip-invariance.md
source_hash: "52ff5ff1"
translator: agent
reviewed_by: ""
---

Chứng minh của @prop:gsip-sums thay từng biến một và trả giá cho mỗi bước bằng một mômen bậc ba. Với một đa thức bậc cao hơn, cùng kế hoạch đó vẫn dùng được, với hai thay đổi. Đa thức không tuyến tính theo mọi biến cùng lúc, nhưng nó tuyến tính theo từng biến riêng lẻ, và điều đó đủ cho bước Taylor. Độ lớn của bước không còn là $\lvert a_t \rvert$ nhân với một biến, mà là một đa thức bậc $k$, và bổ đề Bonami chặn các mômen của nó.

## Các độ ảnh hưởng của một đa thức đa tuyến tính

Trong mục này, một đa thức đa tuyến tính là một đối tượng hình thức $F(x) = \sum_{\lvert S \rvert \le k} c_S \, x^S$, với các hệ số thực $c_S$ và $x^S = \prod_{i \in S} x_i$, như trong @sec:gsip-hermite. Ta thay vào nó các vectơ ngẫu nhiên thuộc loại sau. Một vectơ ngẫu nhiên $Z = (Z_1, \dots, Z_n)$ có các tọa độ độc lập, và mỗi tọa độ có
$$ \mathbb{E}[Z_i] = 0 , \qquad \mathbb{E}[Z_i^2] = 1 , \qquad \mathbb{E}[Z_i^3] = 0 , \qquad \mathbb{E}[Z_i^4] \le 9 . $$ {#eq:gsip-moments}
Với các dấu có phân phối đều, $\mathbb{E}[Z_i^4] = 1$. Với các biến chuẩn tắc, mômen này bằng $3$, và với một biến có phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$, nó bằng $\frac{9}{5}$. Các tọa độ không nhất thiết có cùng phân phối, nên một vectơ có thể có các dấu ở một số vị trí và các biến Gauss ở các vị trí khác. Các hàng $Z^{(t)}$ của @fig:gsip-replace là những vectơ hỗn hợp như vậy.

::: definition def:gsip-influence (Độ ảnh hưởng trong một đa thức đa tuyến tính) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $F = \sum_S c_S \, x^S$ là một đa thức đa tuyến tính theo $n$ biến và cho $t \in [n]$. Số $\operatorname{Inf}_t[F] = \sum_{S \ni t} c_S^2$ là **độ ảnh hưởng trong một đa thức đa tuyến tính** của tọa độ $t$, ở đây là đa thức $F$.
:::

Số này chỉ phụ thuộc vào các hệ số, và không phụ thuộc vào các biến mà ta thay vào $F$. Bổ đề sau nói rằng số này là độ ảnh hưởng của @def:infl-product-influence với mỗi vectơ thuộc loại của ta, và bổ đề gom lại các cận mômen mà chứng minh cần.

::: lemma lem:gsip-bonami (Các mômen của các đa thức đa tuyến tính) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $Z$ là một vectơ ngẫu nhiên có các tọa độ độc lập thỏa mãn @eq:gsip-moments, và cho $F = \sum_{\lvert S \rvert \le k} c_S \, x^S$. Khi đó:

1. $\mathbb{E}[F(Z)^2] = \sum_S c_S^2$ và $\operatorname{Var}(F(Z)) = \sum_{S \ne \emptyset} c_S^2$;
2. độ ảnh hưởng của tọa độ $t$ lên hàm $F(Z)$, theo nghĩa của @def:infl-product-influence, bằng $\operatorname{Inf}_t[F]$;
3. $\mathbb{E}[F(Z)^4] \le 9^k \, \mathbb{E}[F(Z)^2]^2$;
4. $\sum_t \operatorname{Inf}_t[F] \le k \operatorname{Var}(F(Z))$.
:::

::: proof
Phần 1 và phần 2 là @ex:infl-multilinear, một ví dụ chỉ cần tính độc lập, trung bình $0$ và phương sai $1$. Phần 3 là phần 2 của @prop:hypc-biased. Mỗi $Z_i$ có mômen bậc bốn hữu hạn, nên mọi mômen trong đó đều hữu hạn. Với phần 4, mỗi tập $S$ được đếm một lần cho mỗi phần tử trong $\lvert S \rvert \le k$ phần tử của nó, nên
$$ \sum_{t = 1}^n \operatorname{Inf}_t[F] = \sum_S \lvert S \rvert \, c_S^2 \le k \sum_{S \ne \emptyset} c_S^2 = k \operatorname{Var}(F(Z)) . $$
:::

Bổ đề cần dạng đa tuyến tính. Đa thức $x_1^2$ là hằng số $1$ trên hình lập phương, nhưng không phải hằng với một biến Gauss $Z_1$ (@eq:gsip-multilinear và nhận xét ngay sau nó).

## Định lý

Bây giờ, với các hàm thử, ta cần một cận cho sự thay đổi của đạo hàm cấp ba. Nếu $\psi$ có đạo hàm cấp ba liên tục và $\lvert \psi'''(v) - \psi'''(w) \rvert \le M \lvert v - w \rvert$ với mọi $v, w$, thì công thức Taylor với phần dư dạng tích phân cho
$$ \Big\lvert \psi(w + d) - \sum_{j = 0}^3 \frac{\psi^{(j)}(w)}{j!} \, d^j \Big\rvert = \Big\lvert \int_0^d \big( \psi'''(w + u) - \psi'''(w) \big) \frac{(d - u)^2}{2} \, du \Big\rvert \le \frac{M d^4}{24} , $$ {#eq:gsip-taylor4}
vì $\int_0^D u (D - u)^2 \, du = D^4/12$ với $D = \lvert d \rvert$. Nếu $\psi$ có đạo hàm cấp bốn bị chặn, thì có thể lấy $M = \lVert \psi'''' \rVert_\infty$. Vì $\lvert \psi'''(w) \rvert \le \lvert \psi'''(0) \rvert + M \lvert w \rvert$, phép lấy tích phân cho $\lvert \psi^{(j)}(w) \rvert \le C (1 + \lvert w \rvert^{4 - j})$ với $0 \le j \le 3$, với một hằng số $C$.

::: theorem thm:gsip-invariance (Nguyên lý bất biến) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $F = \sum_{\lvert S \rvert \le k} c_S \, x^S$ là một đa thức đa tuyến tính theo $n$ biến. Cho $X$ và $Y$ là các vectơ ngẫu nhiên trong $\mathbb{R}^n$, mỗi vectơ có các tọa độ độc lập thỏa mãn @eq:gsip-moments. Cho $\psi : \mathbb{R} \to \mathbb{R}$ có đạo hàm cấp ba liên tục, và $\psi'''$ Lipschitz với hằng số $M$. Khi đó
$$ \big\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \big\rvert \le \frac{M}{12} \, 9^k \sum_{t = 1}^n \operatorname{Inf}_t[F]^2 . $$ {#eq:gsip-invariance}
:::

::: proof
Hai trung bình chỉ phụ thuộc vào các phân phối của $X$ và $Y$. Vậy ta có thể lấy $X$ và $Y$ độc lập với nhau, trên tích của hai không gian xác suất (@thm:fub-fubini). Với $0 \le t \le n$, đặt $Z^{(t)} = (Y_1, \dots, Y_t, X_{t+1}, \dots, X_n)$. Khi đó $Z^{(0)} = X$ và $Z^{(n)} = Y$, và mỗi $Z^{(t)}$ có các tọa độ độc lập thỏa mãn @eq:gsip-moments. Mọi trung bình dưới đây đều hữu hạn, vì $\lvert \psi(w) \rvert \le C (1 + w^4)$ và $F(Z^{(t)})$ có mômen bậc bốn hữu hạn theo phần 3 của @lem:gsip-bonami. Theo bất đẳng thức tam giác, chỉ cần chỉ ra rằng, với mỗi $t \in [n]$,
$$ \big\lvert \mathbb{E}[\psi(F(Z^{(t-1)}))] - \mathbb{E}[\psi(F(Z^{(t)}))] \big\rvert \le \frac{M}{12} \, 9^k \operatorname{Inf}_t[F]^2 . $$ {#eq:gsip-one-step}

Cố định $t$. Chia các tập $S$ theo việc chúng có chứa $t$ hay không, và viết $F(x) = A(x) + x_t B(x)$ với
$$ A(x) = \sum_{S \not\ni t} c_S \, x^S , \qquad B(x) = \sum_{S \ni t} c_S \, x^{S \setminus \{t\}} . $$
Cả $A$ lẫn $B$ đều không chứa $x_t$. Thay vectơ $V = (Y_1, \dots, Y_{t-1}, X_{t+1}, \dots, X_n)$ vào $A$ và $B$, và viết $a = A(V)$ và $b = B(V)$. Khi đó $F(Z^{(t-1)}) = a + b X_t$ và $F(Z^{(t)}) = a + b Y_t$. Hai biến $X_t$ và $Y_t$ đều độc lập với $V$.

Áp dụng @eq:gsip-taylor4 với $w = a$ và $d = b X_t$, rồi lấy trung bình. Với $j \le 3$, tính độc lập cho $\mathbb{E}\big[ \psi^{(j)}(a) \, (b X_t)^j \big] = \mathbb{E}\big[ \psi^{(j)}(a) \, b^j \big] \, \mathbb{E}[X_t^j]$. Các trung bình này hữu hạn. Thật vậy, $\lvert \psi^{(j)}(a) b^j \rvert \le C (1 + \lvert a \rvert^{4 - j}) \lvert b \rvert^j$, và bất đẳng thức Hölder chặn $\mathbb{E}[\lvert a \rvert^{4 - j} \lvert b \rvert^j]$ bởi $\mathbb{E}[a^4]^{(4 - j)/4} \, \mathbb{E}[b^4]^{j/4}$, một số hữu hạn theo phần 3 của @lem:gsip-bonami. Điều tương tự đúng với $Y_t$. Ta có $\mathbb{E}[X_t^j] = \mathbb{E}[Y_t^j]$ với $j = 0, 1, 2, 3$, với các giá trị $1, 0, 1, 0$. Vậy trong hiệu của hai trung bình, mọi số hạng của đa thức Taylor triệt tiêu nhau, và
$$ \big\lvert \mathbb{E}[\psi(a + b X_t)] - \mathbb{E}[\psi(a + b Y_t)] \big\rvert \le \frac{M}{24} \Big( \mathbb{E}\big[ (b X_t)^4 \big] + \mathbb{E}\big[ (b Y_t)^4 \big] \Big) . $$

Còn lại việc chặn hai mômen bậc bốn. Biến $b X_t = \sum_{S \ni t} c_S \, (Z^{(t-1)})^S$ là giá trị của đa thức đa tuyến tính $x_t B(x)$, có bậc không quá $k$, tại vectơ $Z^{(t-1)}$. Theo phần 3 và phần 1 của @lem:gsip-bonami,
$$ \mathbb{E}\big[ (b X_t)^4 \big] \le 9^k \Big( \sum_{S \ni t} c_S^2 \Big)^2 = 9^k \operatorname{Inf}_t[F]^2 . $$
Tương tự, $b Y_t$ là giá trị của $x_t B(x)$ tại vectơ $Z^{(t)}$, với cùng cận đó. Gộp lại, ta được @eq:gsip-one-step.
:::

Khi $k = 0$, đa thức là một hằng số, mọi độ ảnh hưởng bằng $0$, và cả hai vế của @eq:gsip-invariance bằng $0$. Khi $k = 1$ và $F = \sum_i a_i x_i$, vế phải là $\frac{3}{4} M \sum_i a_i^4$. Đây là dạng tương tự của phần 1 của @prop:gsip-sums, với lũy thừa bậc bốn thay cho lũy thừa bậc ba, và với thêm một đạo hàm của $\psi$.

Tổng bình phương của các độ ảnh hưởng nhỏ khi mỗi độ ảnh hưởng đều nhỏ. Nếu $\operatorname{Inf}_t[F] \le \tau$ với mọi $t$, thì phần 4 của @lem:gsip-bonami cho
$$ \sum_{t = 1}^n \operatorname{Inf}_t[F]^2 \le \tau \sum_{t = 1}^n \operatorname{Inf}_t[F] \le \tau \, k \operatorname{Var}(F(X)) . $$ {#eq:gsip-sum-squares}
Vậy với một đa thức bậc $k$ có phương sai không quá $1$, vế phải của @eq:gsip-invariance không vượt quá $\frac{1}{12} M \, 9^k k \tau$. Thừa số $9^k$ tăng nhanh. Định lý chỉ có ích khi $\tau$ nhỏ hơn nhiều so với $9^{-k}$, và @sec:gsip-bounded chọn $k$ có tính tới điều này.

::: example ex:gsip-fourth-moment (Lũy thừa bậc bốn của tổng vòng)
Lấy $\psi(s) = s^4$. Khi đó $\psi'''(s) = 24 s$ Lipschitz với $M = 24$, và $\psi$ không bị chặn, một điều mà định lý cho phép. Cho $n \ge 5$ và cho $f$ là tổng vòng của @sec:gsip-opening, với $k = 2$, $\operatorname{Inf}_t[f] = 2/n$ và $\sum_t \operatorname{Inf}_t[f]^2 = 4/n$. Định lý chặn hiệu của các mômen bậc bốn bởi $\frac{24}{12} \cdot 81 \cdot \frac{4}{n} = \frac{648}{n}$. Theo @eq:gsip-cyclic-moments, hiệu thật sự là $(3 + 18/n) - (3 - 2/n) = 20/n$, nên cận này lớn gấp khoảng $32$ lần hiệu đó. @exr:gsip-cyclic-moments suy ra hai mômen bằng cách đếm các bộ bốn cạnh mà mọi đỉnh đều có bậc chẵn.
:::

## Vai trò của các giả thiết

Mỗi giả thiết có một nhiệm vụ trong chứng minh. Tính độc lập tách các trung bình thành tích trong bước Taylor. Trung bình $0$ và phương sai $1$ làm cho các tích $x^S$ trực chuẩn, nên $X$ và $Y$ cho cùng các độ ảnh hưởng. Các mômen bậc ba bằng nhau triệt tiêu số hạng Taylor bậc ba, và giá trị $0$ là điều mà phần 2 của @prop:hypc-biased cần. Với các biến bị chặn khác, phần 1 của mệnh đề đó cho một hằng số phụ thuộc vào xác suất nhỏ nhất của một giá trị (@exr:gsip-third-moment). Điều kiện mômen bậc bốn không quá $9$ cho thừa số $9^k$. Tính đa tuyến tính làm cho $F$ tuyến tính theo mỗi $x_t$.

Hai vectơ đóng vai trò đối xứng, và không vectơ nào nhất thiết phải là vectơ Gauss. Trong phần lớn các ứng dụng, $X$ là một vectơ các dấu có phân phối đều và $Y$ là vectơ Gauss. Khi đó $F(X)$ là hàm $f$ trên hình lập phương với $\hat{f}(S) = c_S$, và @thm:gsip-invariance là **nguyên lý bất biến cho đa thức đa tuyến tính**. Một hàm bậc thấp trên hình lập phương mà mọi tọa độ đều có độ ảnh hưởng nhỏ có phân phối gần như giống phân phối của dạng Gauss của nó, trong phạm vi mà các hàm thử trơn phân biệt được. Định lý thuộc về Mossel, O'Donnell và Oleszkiewicz [@mosselodonnelloleszkiewicz2010]. Cuốn sách [@odonnell2014, Section 11.6] cho cùng hằng số với các hàm thử có $\lvert \psi'''' \rvert \le M$.

::: check chk:gsip-invariance

1. Với $F = (x_1 + x_2 + x_3 + x_4)/2$, tính vế phải của @eq:gsip-invariance với $\psi(s) = s^4$.
2. Bước nào của chứng minh không còn đúng nếu $X_t$ có $\mathbb{E}[X_t^2] = 2$?
3. Vì sao đa thức $x_t B(x)$ có bậc không quá $k$, mà không phải $k - 1$?
:::

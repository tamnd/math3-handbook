---
title: "Tích cap"
source: content/G5-algebraic-topology/11-poincare-duality/04-pdual-cap.md
source_hash: "cf648ff2"
translator: agent
reviewed_by: ""
---

Tích cup nhân hai đối xích. Tích cap cho một đối xích tác động lên một xích và hạ số chiều của nó. Lấy tích cap với lớp cơ bản chính là ánh xạ của định lý đối ngẫu.

## Định nghĩa

Như trong Mục 10.2, với một đơn hình kỳ dị $\sigma \colon \Delta^n \to X$, ta viết $\sigma | [v_0, \ldots, v_p]$ cho mặt trước $p$ chiều của nó và $\sigma | [v_p, \ldots, v_n]$ cho mặt sau $(n - p)$ chiều của nó.

::: definition def:pdual-cap (Tích cap) {lean="none: định nghĩa dùng đối xích kỳ dị, mà Mathlib không có"}
Cho $\varphi \in C^p(X; R)$ và cho $\sigma$ là một đơn hình kỳ dị $n$ chiều với $n \ge p$. Ta gọi xích sau đây là **tích cap** của $\varphi$ và $\sigma$:
$$ \varphi \frown \sigma = \varphi(\sigma | [v_0, \ldots, v_p]) \, \sigma | [v_p, \ldots, v_n] \in C_{n-p}(X; R) . $$ {#eq:pdual-cap}
Nó mở rộng tuyến tính thành một ánh xạ $C^p(X; R) \times C_n(X; R) \to C_{n-p}(X; R)$.
:::

Đối xích đọc mặt trước, và mặt sau là phần còn lại (@fig:pdual-cap). Với $p = 0$, đối xích là một hàm trên các điểm, và $\varphi \frown \sigma = \varphi(\sigma(v_0)) \, \sigma$. Với $p = n$, kết quả là một bội của đỉnh cuối, và phép tăng $\varepsilon \colon C_0(X; R) \to R$, tức tổng các hệ số, cho
$$ \varepsilon(\varphi \frown \sigma) = \varphi(\sigma) . $$ {#eq:pdual-cap-top}

::: figure fig:pdual-cap {fig=g5-pdual-cap width=0.8}
Tích cap của một đối xích bậc $1$ là $\varphi$ với một đơn hình $2$ chiều $\sigma$. Đối xích đọc cạnh trước $[v_0, v_1]$. Kết quả là cạnh sau $[v_1, v_2]$, với hệ số $\varphi(\sigma | [v_0, v_1])$.
:::

## Công thức biên

::: proposition prop:pdual-cap-boundary (Biên của một tích cap) {lean="none: phát biểu dùng tích cap, mà thư viện này chưa định nghĩa"}
Với $\varphi \in C^p(X; R)$ và $\sigma \in C_n(X; R)$,
$$ \partial (\varphi \frown \sigma) = (-1)^p \left( \varphi \frown \partial \sigma - \delta \varphi \frown \sigma \right) . $$ {#eq:pdual-cap-boundary}
:::

::: proof
Chỉ cần lấy $\sigma$ là một đơn hình. Viết $[i, \ldots, j]$ cho $\sigma | [v_i, \ldots, v_j]$, và dùng dấu mũ cho một đỉnh bị bỏ đi. Mặt của $\sigma$ không chứa $v_i$ có mặt trước $p$ chiều là $[0, \ldots, \hat{i}, \ldots, p+1]$ nếu $i \le p$, và là $[0, \ldots, p]$ nếu $i > p$. Vậy
$$ \varphi \frown \partial \sigma = \sum_{i=0}^{p} (-1)^i \varphi([0, \ldots, \hat{i}, \ldots, p+1]) \, [p+1, \ldots, n] + \sum_{i=p+1}^{n} (-1)^i \varphi([0, \ldots, p]) \, [p, \ldots, \hat{i}, \ldots, n] . $$
Ngoài ra $\delta \varphi \frown \sigma = \sum_{i=0}^{p+1} (-1)^i \varphi([0, \ldots, \hat{i}, \ldots, p+1]) \, [p+1, \ldots, n]$. Trong hiệu, các số hạng với $i \le p$ triệt tiêu nhau. Số hạng $i = p + 1$ của $- \delta \varphi \frown \sigma$ là $(-1)^p \varphi([0, \ldots, p]) \, [p+1, \ldots, n]$, chính là số hạng $i = p$ còn thiếu của tổng thứ hai. Vậy
$$ \varphi \frown \partial \sigma - \delta \varphi \frown \sigma = \sum_{i=p}^{n} (-1)^i \varphi([0, \ldots, p]) \, [p, \ldots, \hat{i}, \ldots, n] = (-1)^p \, \partial(\varphi \frown \sigma) . $$
:::

Cho $\varphi$ là một đối chu trình. Nếu $\sigma$ là một chu trình, @eq:pdual-cap-boundary cho thấy $\varphi \frown \sigma$ là một chu trình. Nếu $\sigma = \partial \tau$, thì $\varphi \frown \sigma = (-1)^p \partial(\varphi \frown \tau)$ là một biên. Nếu $\sigma$ là một chu trình và $\psi$ là một đối xích bậc $(p-1)$, thì $\delta \psi \frown \sigma = (-1)^p \partial(\psi \frown \sigma)$ là một biên. Vậy tích cap của các lớp được định nghĩa tốt:
$$ H^p(X; R) \times H_n(X; R) \to H_{n-p}(X; R) , \qquad [\varphi] \frown [\sigma] = [\varphi \frown \sigma] . $$
Nó song tuyến tính trên $R$.

Có hai dạng tương đối. Nếu $\sigma$ nằm trong $A \subseteq X$ thì $\varphi \frown \sigma$ cũng vậy. Vậy tích cap chuyển xuống $C_\bullet(X, A)$, và nó cho $H^p(X; R) \times H_n(X, A; R) \to H_{n-p}(X, A; R)$. Nếu $\varphi$ triệt tiêu trên các xích của $A$, thì $\varphi \frown \sigma = 0$ với $\sigma$ trong $A$, vì mặt trước của $\sigma$ nằm trong $A$. Điều này cho
$$ H^p(X, A; R) \times H_n(X, A; R) \to H_{n-p}(X; R) . $$ {#eq:pdual-cap-relative}
Dạng thứ hai là dạng mà phép đối ngẫu dùng, với $A = M \setminus K$ cho một tập compact $K$.

## Tính tự nhiên và tích cup

::: proposition prop:pdual-cap-cup (Tính tự nhiên và tích cup) {lean="none: phát biểu dùng tích cap, mà thư viện này chưa định nghĩa"}
Cho $f \colon X \to Y$ là một ánh xạ, $\varphi \in C^p(Y; R)$, $\psi \in C^q(X; R)$ và $\sigma \in C_n(X; R)$.

1. *Tính tự nhiên.* $f_\sharp(f^\sharp \varphi \frown \sigma) = \varphi \frown f_\sharp \sigma$. Vậy $f_*(f^* a \frown x) = a \frown f_* x$ với các lớp, và điều tương tự đúng cho các ánh xạ giữa các cặp trong cả hai dạng tương đối.
2. *Phép đánh giá.* Với $\varphi \in C^p(X; R)$ và $\psi \in C^{n-p}(X; R)$, $\psi(\varphi \frown \sigma) = (\varphi \smile \psi)(\sigma)$. Với các lớp, $\langle b, a \frown x \rangle = \langle a \smile b, x \rangle$, trong đó $\langle b, y \rangle$ là giá trị của $b$ trên $y$.
3. *Tích.* Với $\varphi \in C^p(X; R)$ và $\psi \in C^q(X; R)$, $(\varphi \smile \psi) \frown \sigma = \psi \frown (\varphi \frown \sigma)$, và $1 \frown \sigma = \sigma$.
:::

::: proof
1. Với một đơn hình $\sigma$, $(f \circ \sigma) | [v_0, \ldots, v_p] = f \circ (\sigma | [v_0, \ldots, v_p])$, và tương tự cho mặt sau. Vậy cả hai vế đều bằng $\varphi(f \circ \sigma | [v_0, \ldots, v_p]) \, f \circ \sigma | [v_p, \ldots, v_n]$.
2. Cả hai vế đều bằng $\varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_n])$, theo @eq:pdual-cap và @eq:cup-cup.
3. Cả hai vế đều bằng $\varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_{p+q}]) \, \sigma | [v_{p+q}, \ldots, v_n]$. Với phần tử đơn vị, đối xích $1$ có giá trị $1$ trên đỉnh $v_0$.
:::

Phần 3 biến $H_\bullet(X; R)$ thành một môđun phải trên vành $H^\bullet(X; R)$, với $x \cdot a = a \frown x$, vì khi đó $(x \cdot a) \cdot b = x \cdot (a \smile b)$. Phần 2 sẽ biến phép đối ngẫu thành một phát biểu về tích cup trong Mục 11.6.

Cuốn sách này đặt đối xích ở bên trái và cho nó đọc mặt trước, như trong [@hatcher2002, Section 3.3]. Một số sách lại cho đối xích đọc mặt sau. Khi đó phần 2 có dạng $\langle \alpha \smile \beta, \mu \rangle = \langle \alpha, \beta \frown \mu \rangle$, với cùng nội dung.

## Mặt xuyến

Lấy phức Delta của mặt xuyến $T$ trong @prop:cup-torus, với $[T] = [\sigma - \tau]$. Các cạnh trước và sau là $a$ và $b$ đối với $\sigma$, và là $b$ và $a$ đối với $\tau$. Với đối chu trình $a^* + c^*$ của $\alpha$,
$$ (a^* + c^*) \frown \sigma = 1 \cdot b , \qquad (a^* + c^*) \frown \tau = 0 \cdot a , $$
nên $\alpha \frown [T] = [b]$. Tương tự, $\beta \frown [T] = - [a]$ với $\beta = [b^* + c^*]$. Đối chu trình $a^* + c^*$ đếm số giao điểm với đường cong thẳng đứng $A'$ của @fig:cup-torus-delta, và lấy tích cap của nó với $[T]$ cho lớp của đường cong đó, vì $A'$ song song với $b$. Với phần tử sinh $\gamma = [\sigma^*]$ của $H^2(T)$, $\sigma^* \frown (\sigma - \tau)$ là đỉnh $v$, nên $\gamma \frown [T]$ là lớp của một điểm. Ở mọi bậc, $a \mapsto a \frown [T]$ là một đẳng cấu $H^k(T) \to H_{2-k}(T)$.

::: check chk:pdual-cap
1. Hãy tính $\varphi \frown \sigma$ với một đối xích bậc $2$ là $\varphi$ và đơn hình $3$ chiều $\sigma = [v_0, v_1, v_2, v_3]$.
2. Cho $\varphi$ là một đối xích bậc $0$ và $\sigma = [v_0, v_1]$ là một đơn hình $1$ chiều. Hãy tính cả hai vế của @eq:pdual-cap-boundary, và kiểm tra rằng chúng bằng nhau.
3. Trên mặt xuyến, hãy tìm $(\alpha \smile \beta) \frown [T]$ theo hai cách, bằng phần 3 của @prop:pdual-cap-cup và bằng @eq:cup-torus.
:::

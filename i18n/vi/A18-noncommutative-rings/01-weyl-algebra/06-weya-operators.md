---
title: "Toán tử vi phân trên một đại số giao hoán"
source: content/A18-noncommutative-rings/01-weyl-algebra/06-weya-operators.md
source_hash: "7f8e00d0"
translator: agent
reviewed_by: ""
---

Một định nghĩa thứ hai của $A_n(k)$ không cần phần tử sinh. Nó mô tả một toán tử qua cách toán tử đó không giao hoán với các phép nhân, và nó áp dụng được cho mọi đại số giao hoán.

## Toán tử qua hoán tử

Cho $S$ là một $k$-đại số giao hoán. Với $s \in S$, ta cũng viết $s$ cho ánh xạ $t \mapsto st$ trong $\operatorname{End}_k(S)$. Với $\varphi \in \operatorname{End}_k(S)$, hoán tử $[\varphi, s]$ là ánh xạ $t \mapsto \varphi(st) - s \varphi(t)$. Một đạo hàm $\delta$ của $S$, tức là một ánh xạ tuyến tính với $\delta(st) = \delta(s) t + s \delta(t)$, có $[\delta, s] = \delta(s)$, một phép nhân. Định nghĩa dưới đây bắt đầu từ nhận xét này.

::: definition def:weya-differential-operators (Vành các toán tử vi phân) {lean="none: Mathlib has Derivation, the operators of order one, but no ring of differential operators"}
Cho $S$ là một $k$-đại số giao hoán. Gọi $D_0(S)$ là tập các $\varphi \in \operatorname{End}_k(S)$ với $[\varphi, s] = 0$ cho mọi $s \in S$. Với $m \geq 1$, gọi $D_m(S)$ là tập các $\varphi \in \operatorname{End}_k(S)$ với $[\varphi, s] \in D_{m-1}(S)$ cho mọi $s \in S$. Các phần tử của $D_m(S)$ là các toán tử vi phân có cấp không quá $m$. Hợp $D(S)$ của mọi $D_m(S)$ là **vành các toán tử vi phân** của $S$.
:::

Mỗi $D_m(S)$ là một không gian con, vì $[\varphi, s]$ tuyến tính theo $\varphi$. Quy nạp theo $m$ cho $D_{m-1}(S) \subseteq D_m(S)$. Ta nêu ba sự kiện.

1. $D_0(S) = S$. Một phép nhân giao hoán với mọi phép nhân, vì $S$ giao hoán. Ngược lại, nếu $\varphi \in D_0(S)$, thì $\varphi(s) = \varphi(s \cdot 1) = s\, \varphi(1)$, nên $\varphi$ là phép nhân với $\varphi(1)$.
2. Mọi đạo hàm đều nằm trong $D_1(S)$, theo nhận xét ở trên.
3. $D_i(S)\, D_j(S) \subseteq D_{i+j}(S)$, nên $D(S)$ là một vành con của $\operatorname{End}_k(S)$. Ta chứng minh điều này bằng quy nạp theo $i + j$. Với $i + j = 0$, đó là sự kiện thứ nhất. Trong trường hợp tổng quát, @eq:weya-leibniz cho $[\varphi \psi, s] = \varphi [\psi, s] + [\varphi, s] \psi$. Với $\varphi \in D_i(S)$ và $\psi \in D_j(S)$, hai số hạng nằm trong $D_i D_{j-1}$ và $D_{i-1} D_j$, được hiểu là $0$ khi một chỉ số bằng $-1$. Theo giả thiết quy nạp, cả hai nằm trong $D_{i+j-1}(S)$.

## Vành đa thức trong đặc số không

Bây giờ cho $S = k[x_1, \dots, x_n]$, và cho $\theta \colon A_n(k) \to \operatorname{End}_k(S)$ là ánh xạ của @prop:weya-operators. Trước hết ta chỉ ra rằng một toán tử có cấp không quá $m$ được xác định bởi các giá trị của nó trên các đa thức bậc không quá $m$. Bước này đúng trong mọi đặc số.

::: lemma lem:weya-low-degree (Toán tử được xác định bởi các bậc thấp) {lean="none: Mathlib has no ring of differential operators"}
Cho $k$ là một trường bất kỳ và $S = k[x_1, \dots, x_n]$. Nếu $\psi \in D_m(S)$ và $\psi(x^c) = 0$ với mọi $c$ có $\lvert c \rvert \leq m$, thì $\psi = 0$.
:::

::: proof
Ta quy nạp theo $m$. Với $m = 0$, $\psi$ là phép nhân với $\psi(1) = 0$. Cho $m \geq 1$ và cố định $i$. Ánh xạ $\psi_i = [\psi, x_i]$ nằm trong $D_{m-1}(S)$. Với $\lvert c \rvert \leq m - 1$, ta có $\psi_i(x^c) = \psi(x^{c + e_i}) - x_i \psi(x^c) = 0 - 0$. Theo giả thiết quy nạp, $\psi_i = 0$. Vậy $\psi$ giao hoán với mỗi $x_i$, do đó với mọi đa thức, và $\psi \in D_0(S)$. Khi đó $\psi$ là phép nhân với $\psi(1) = 0$.
:::

::: proposition prop:weya-dkx (Toán tử vi phân trên một vành đa thức) {lean="none: Mathlib has Polynomial.derivative and Derivation but no ring of differential operators"}
Cho $k$ là một trường có đặc số $0$ và $S = k[x_1, \dots, x_n]$. Khi đó $\theta(F_m A_n) = D_m(S)$ với mọi $m \geq 0$, trong đó $F_m A_n$ là lọc theo cấp. Do đó $\theta$ là một đẳng cấu từ $A_n(k)$ lên $D(S)$.
:::

::: proof
Trước hết, $\theta(F_m A_n) \subseteq D_m(S)$, bằng quy nạp theo $m$. Với $m = 0$, $F_0 A_n$ là tập các đa thức $f(x)$, và $\theta(f(x))$ là một phép nhân. Cho $m \geq 1$ và $P \in F_m A_n$. Với $s \in S$, ta có $[\theta(P), s] = \theta([P, s(x)])$. Đa thức $s(x)$ nằm trong $F_0 A_n$, và $\operatorname{gr} A_n$ giao hoán, nên $[P, s(x)] \in F_{m-1} A_n$ theo @lem:weya-symbol-product. Theo giả thiết quy nạp, $\theta([P, s(x)]) \in D_{m-1}(S)$, nên $\theta(P) \in D_m(S)$.

Ngược lại, cho $\varphi \in D_m(S)$. Ta tìm $P = \sum_{\lvert b \rvert \leq m} g_b(x)\, \partial^b$ với $\theta(P)(x^c) = \varphi(x^c)$ cho mọi $\lvert c \rvert \leq m$. Viết $b \leq c$ khi $b_i \leq c_i$ với mọi $i$. Từ công thức cho $\theta(\partial^b)$ trong @sec:weya-basis,

$$
\theta(P)(x^c) = \sum_{b \leq c} g_b\, \frac{c!}{(c - b)!}\, x^{c - b} .
$$

Số hạng với $b = c$ là $c!\, g_c$. Các số hạng khác có $\lvert b \rvert < \lvert c \rvert$. Vậy ta chọn các $g_c$ theo thứ tự $\lvert c \rvert$ tăng dần:

$$
g_c = \frac{1}{c!} \Bigl( \varphi(x^c) - \sum_{b \leq c,\ b \neq c} g_b\, \frac{c!}{(c - b)!}\, x^{c - b} \Bigr) .
$$

Ở đây ta chia cho số nguyên $c!$, số này khác $0$ trong $k$ vì $k$ có đặc số $0$. Với các $g_b$ này, $\theta(P)$ và $\varphi$ trùng nhau trên mọi $x^c$ với $\lvert c \rvert \leq m$. Mà $P \in F_m A_n$, nên theo phần đầu, $\psi = \varphi - \theta(P)$ nằm trong $D_m(S)$. Theo @lem:weya-low-degree, $\psi = 0$, và $\varphi = \theta(P)$.

Vậy $\theta(F_m A_n) = D_m(S)$ với mỗi $m$, và $\theta(A_n) = D(S)$. Theo @prop:weya-operators, $\theta$ là đơn ánh trong đặc số $0$.
:::

Theo @prop:weya-dkx, một phần tử của $A_n(k)$ có cấp không quá $m$ khi và chỉ khi toán tử của nó có cấp không quá $m$ theo nghĩa của @def:weya-differential-operators.

## Đặc số p

Trong đặc số $p$, cách xây dựng này hỏng tại $c = p e_i$, vì $c! = p!$ bằng $0$ trong $k$. Đạo hàm Hasse $\partial^{(p)}$, biến $x^c$ thành $\binom{c}{p} x^{c - p}$, nằm trong $D_p(k[x])$ nhưng không nằm trong $\theta(A_1(k))$ (@exr:weya-hasse). Các đạo hàm của $k[x]$ là các ánh xạ $f \frac{d}{dx}$, và cùng với $k[x]$ chúng chỉ sinh ra $\theta(A_1(k))$. Vậy trong đặc số $p$, với một đại số giao hoán $S$, vành $D(S)$ không nhất thiết sinh bởi $S$ và các đạo hàm của nó, và $D(k[x])$ thậm chí không hữu hạn sinh (@exr:weya-not-fg). Hai định nghĩa chỉ trùng nhau trong đặc số $0$.

::: check chk:weya-operators
1. Chỉ ra rằng $\frac{d}{dx}$ nằm trong $D_1(k[x])$ bằng cách tính $[\frac{d}{dx}, f]$.
2. Cho $\varphi \in D_1(k[x])$ với $\varphi(1) = 0$ và $\varphi(x) = x^3$, trên $\mathbb{Q}$. Tìm $P \in A_1(\mathbb{Q})$ với $\theta(P) = \varphi$.
3. Chứng minh của @prop:weya-dkx dùng đặc số $0$ ở đâu, và không dùng ở đâu?
:::

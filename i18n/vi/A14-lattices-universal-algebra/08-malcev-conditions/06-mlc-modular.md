---
title: "Các đa tạp có tương đẳng môđula"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/06-mlc-modular.md
source_hash: "d7d1acd4"
translator: agent
reviewed_by: ""
---

Các tương đẳng giao hoán với nhau cho các dàn tương đẳng môđula (@cor:mlc-cp-modular). Riêng tính môđula thì đúng trong nhiều đa tạp hơn, và nó cũng có một điều kiện Mal'cev.

::: definition def:mlc-modular-variety (Đa tạp có tương đẳng môđula) {lean="none: Mathlib has IsModularLattice at commit fc4f59e577f, but no congruence lattice of a general algebra in the sense of Chapter 6; the tie waits for Math3/A14/Ch08Malcev.lean"}
Một đa tạp $\mathcal{V}$ là một **đa tạp có tương đẳng môđula** khi $\operatorname{Con} A$ là một dàn môđula (@def:mdi-modular) với mỗi $A \in \mathcal{V}$.
:::

Mỗi đa tạp có tương đẳng giao hoán đều có tương đẳng môđula, theo @cor:mlc-cp-modular. Vậy các đa tạp nhóm, vành, môđun, tựa nhóm và đại số Boole có tương đẳng môđula. Đa tạp các dàn cũng có tương đẳng môđula. Thật vậy, Chương 9 chứng minh rằng dàn tương đẳng của mỗi dàn là phân phối. Nhưng đa tạp này không có tương đẳng giao hoán (@ex:mlc-chain-three).

Gumm đã tìm ra và đặt tên cho bổ đề tiếp theo, và bổ đề này là trung tâm trong cách tiếp cận hình học của ông [@freesemckenzie1987, Lemma 2.4, p. 16, and p. 18].

::: proposition prop:mlc-shifting (Bổ đề dịch chuyển) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $A$ là một đại số có $\operatorname{Con} A$ môđula, và cho $\theta, \varphi, \psi \in \operatorname{Con} A$ thỏa mãn $\theta \wedge \varphi \leq \psi$. Cho $a, b, c, d \in A$ thỏa mãn $a \mathrel{\theta} b$, $c \mathrel{\theta} d$, $a \mathrel{\varphi} c$, $b \mathrel{\varphi} d$ và $b \mathrel{\psi} d$. Khi đó $a \mathrel{\psi} c$.
:::

::: proof
Ta có $a \mathrel{\theta} b$, rồi $b \mathrel{(\varphi \wedge \psi)} d$, rồi $d \mathrel{\theta} c$. Vậy $(a, c) \in \theta \vee (\varphi \wedge \psi)$. Ngoài ra $(a, c) \in \varphi$. Vì $\varphi \wedge \psi \leq \varphi$, luật môđula cho
$$
\varphi \wedge \bigl( \theta \vee (\varphi \wedge \psi) \bigr) = (\theta \wedge \varphi) \vee (\varphi \wedge \psi).
$$
Cả hai số hạng ở vế phải đều nằm dưới $\psi$, nên $(a, c) \in \psi$.
:::

@fig:mlc-shifting vẽ bổ đề này. Liên kết $\psi$ chuyển từ cạnh phải của hình vuông sang cạnh trái.

::: figure fig:mlc-shifting {fig=a14-mlc-shifting width=0.5}
Bổ đề dịch chuyển. Các cạnh nằm ngang là các liên kết $\theta$, và các cạnh thẳng đứng là các liên kết $\varphi$. Cạnh phải cũng là một liên kết $\psi$, và tính môđula dịch liên kết đó sang cạnh trái vẽ nét đứt.
:::

Điều kiện Mal'cev cho tính môđula là của Day. Điều kiện này dùng các hạng thức theo bốn biến $x$, $y$, $z$ và $u$. Với $m \in T(\{x, y, z, u\})$ và các hạng thức $r_1, \dots, r_4$, ta định nghĩa $m(r_1, \dots, r_4)$ như trong @sec:mlc-malcev, với bốn biến thay cho ba.

::: definition def:mlc-day-terms (Các hạng thức Day) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{V}$ là một đa tạp và $n \geq 1$. Các hạng thức $m_0, \dots, m_n \in T(\{x, y, z, u\})$ là **các hạng thức Day** cho $\mathcal{V}$ khi $\mathcal{V}$ thỏa mãn các đồng nhất thức sau:

$$ \begin{aligned} m_0(x, y, z, u) &\approx x, \qquad m_n(x, y, z, u) \approx u, \qquad m_i(x, y, y, x) \approx x \quad (0 \leq i \leq n), \\ m_i(x, y, y, u) &\approx m_{i+1}(x, y, y, u) \quad (i < n \text{ lẻ}), \\ m_i(x, x, u, u) &\approx m_{i+1}(x, x, u, u) \quad (i < n \text{ chẵn}). \end{aligned} $$ {#eq:mlc-day}
:::

Các hạng thức Day với $n$ cho các hạng thức Day với $n + 1$ khi ta thêm $m_{n+1} = u$. Đồng nhất thức mới $m_{n+1}(x, y, y, x) \approx x$ đúng, vì $m_{n+1}$ lấy giá trị của biến thứ tư của nó. Cả hai vế của đồng nhất thức mới nối $m_n$ với $m_{n+1}$ đều rút gọn về $u$, theo $m_n \approx u$. Vậy các đồng nhất thức @eq:mlc-day lập thành một điều kiện Mal'cev theo nghĩa của @def:mlc-condition.

Các hạng thức Day cho bổ đề dịch chuyển dưới một dạng mạnh hơn. Trong dạng đó, một tập con đóng của $A^2$ thay cho $\theta$, và lúc đầu $\operatorname{Con} A$ không cần là môđula.

::: lemma lem:mlc-day-shift (Dịch chuyển với các hạng thức Day) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{V}$ là một đa tạp có các hạng thức Day $m_0, \dots, m_n$, và cho $A \in \mathcal{V}$. Cho $R$ là một tập con đóng của $A^2$ chứa $(a, a)$ với mỗi $a \in A$. Cho $\varphi, \psi \in \operatorname{Con} A$ thỏa mãn $R \cap \varphi \subseteq \psi$. Cho $a, b, c, d \in A$ thỏa mãn $a \mathrel{R} b$, $c \mathrel{R} d$, $a \mathrel{\varphi} c$, $b \mathrel{\varphi} d$ và $b \mathrel{\psi} d$. Khi đó $a \mathrel{\psi} c$.
:::

::: proof
Viết $m_i$ cho $m_i^A$. Với $0 \leq i \leq n$, đặt $a_i = m_i(a, a, c, c)$ và $b_i = m_i(a, b, d, c)$. Các cặp $(a, a)$, $(a, b)$, $(c, d)$ và $(c, c)$ nằm trong $R$. Theo @prop:hsp-term-preserved (3) và (4), $R$ đóng đối với các phép toán hạng thức của $A^2$, và các phép toán này tác động theo từng tọa độ. Vậy
$$ (a_i, b_i) = m_i^{A^2}\bigl( (a, a), (a, b), (c, d), (c, c) \bigr) \in R . $$
Đồng nhất thức $m_i(x, y, y, x) \approx x$ cho $m_i(a, a, a, a) = a$ và $m_i(a, b, b, a) = a$. Với $c \mathrel{\varphi} a$ và $d \mathrel{\varphi} b$, @prop:hsp-term-preserved (2) cho
$$ a_i = m_i(a, a, c, c) \mathrel{\varphi} m_i(a, a, a, a) = a = m_i(a, b, b, a) \mathrel{\varphi} m_i(a, b, d, c) = b_i . $$
Vậy $(a_i, b_i) \in R \cap \varphi \subseteq \psi$ với mỗi $i$.

Bây giờ cho $i < n$. Với $i$ chẵn, dòng cuối của @eq:mlc-day cho $a_i = m_i(a, a, c, c) = m_{i+1}(a, a, c, c) = a_{i+1}$. Với $i$ lẻ, ta dùng $d \mathrel{\psi} b$ và dòng thứ hai của @eq:mlc-day:
$$ b_i = m_i(a, b, d, c) \mathrel{\psi} m_i(a, b, b, c) = m_{i+1}(a, b, b, c) \mathrel{\psi} m_{i+1}(a, b, d, c) = b_{i+1} . $$
Cùng với $a_i \mathrel{\psi} b_i$ và $a_{i+1} \mathrel{\psi} b_{i+1}$, điều này cho $a_i \mathrel{\psi} a_{i+1}$. Vậy $a_i \mathrel{\psi} a_{i+1}$ với mỗi $i < n$. Vì $m_0 = x$ và $m_n = u$, ta được $a = a_0 \mathrel{\psi} a_n = c$.
:::

Khi $R$ là một tương đẳng, bổ đề cho kết luận của @prop:mlc-shifting, với $R$ thay cho $\theta$.

::: theorem thm:mlc-day (Định lý Day) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{V}$ là một đa tạp.

1. Nếu $\mathcal{V}$ có tương đẳng môđula, thì $\mathcal{V}$ có các hạng thức Day với ít nhất một $n \geq 1$.
2. Nếu $\mathcal{V}$ có các hạng thức Day với ít nhất một $n \geq 1$, thì $\mathcal{V}$ có tương đẳng môđula.
:::

::: proof
(1) Cho $W = \{x, y, z, u\}$ và $F = F_{\mathcal{V}}(W)$. Trong $\operatorname{Con} F$, cho $\alpha = \operatorname{Cg}^F(\bar{y}, \bar{z})$, $\beta = \operatorname{Cg}^F(\{ (\bar{x}, \bar{y}), (\bar{z}, \bar{u}) \})$ và $\gamma = \operatorname{Cg}^F(\{ (\bar{x}, \bar{u}), (\bar{y}, \bar{z}) \})$. Đặt $\psi = \alpha \vee (\beta \cap \gamma)$.

Bốn phần tử $\bar{x}, \bar{y}, \bar{u}, \bar{z}$ thỏa mãn $\bar{x} \mathrel{\beta} \bar{y}$, $\bar{u} \mathrel{\beta} \bar{z}$, $\bar{x} \mathrel{\gamma} \bar{u}$ và $\bar{y} \mathrel{\gamma} \bar{z}$. Ngoài ra $\beta \cap \gamma \leq \psi$, và $\bar{y} \mathrel{\psi} \bar{z}$ vì $\alpha \leq \psi$. Đại số $F$ nằm trong $\mathcal{V}$ theo @thm:hsp-free-universal (1), nên $\operatorname{Con} F$ là môđula. Vậy có thể áp dụng @prop:mlc-shifting, với $\beta$ và $\gamma$ thay cho $\theta$ và $\varphi$. Mệnh đề cho $\bar{x} \mathrel{\psi} \bar{u}$.

Hội trong $\operatorname{Con} F$ là hội trong $\operatorname{Eq}(F)$, theo @thm:alc-con-algebraic (1). Vậy theo @sec:mlc-n-permutable, $\psi = (\beta \cap \gamma) \vee \alpha$ là hợp của các quan hệ $(\beta \cap \gamma) \circ_k \alpha$ với $k \geq 1$. Mỗi phần tử của $F$ là lớp của một hạng thức. Vậy với ít nhất một $n \geq 1$, có các hạng thức $m_0 = x, m_1, \dots, m_{n-1}, m_n = u$ trong $T(W)$ thỏa mãn
$$ \bar{m}_i \mathrel{(\beta \cap \gamma)} \bar{m}_{i+1} \text{ với chỉ số chẵn } i , \qquad \bar{m}_i \mathrel{\alpha} \bar{m}_{i+1} \text{ với chỉ số lẻ } i , \qquad 0 \leq i < n . $$
Ta đọc ra các đồng nhất thức của @eq:mlc-day từ đường đi này bằng @lem:mlc-substitution. Một đồng cấu $\tau \colon T(W) \to T(X_\omega)$ biến $x, y, z, u$ thành $r_1, \dots, r_4$ thì biến $m_i$ thành $m_i(r_1, \dots, r_4)$.

Thứ nhất, $\alpha \subseteq \gamma$ và $\beta \cap \gamma \subseteq \gamma$. Vậy mỗi $\bar{m}_i$ nằm trong lớp $\gamma$ chứa $\bar{m}_0 = \bar{x}$. Cho $\tau_1$ biến $x, y, z, u$ thành $x, y, y, x$. Nó đồng nhất $x$ với $u$ và $y$ với $z$, nên nó đồng nhất hai cặp sinh của $\gamma$. Bổ đề cho $\mathcal{V} \models x \approx m_i(x, y, y, x)$ với mỗi $i$.

Thứ hai, cho $i < n$ chẵn. Khi đó $(\bar{m}_i, \bar{m}_{i+1}) \in \beta$. Cho $\tau_2$ biến $x, y, z, u$ thành $x, x, u, u$. Nó đồng nhất hai cặp sinh của $\beta$, nên $\mathcal{V} \models m_i(x, x, u, u) \approx m_{i+1}(x, x, u, u)$.

Thứ ba, cho $i < n$ lẻ. Khi đó $(\bar{m}_i, \bar{m}_{i+1}) \in \alpha$. Cho $\tau_3$ biến $x, y, z, u$ thành $x, y, y, u$. Nó đồng nhất $y$ và $z$, nên $\mathcal{V} \models m_i(x, y, y, u) \approx m_{i+1}(x, y, y, u)$. Với $m_0 = x$ và $m_n = u$, các hạng thức $m_0, \dots, m_n$ là các hạng thức Day cho $\mathcal{V}$.

(2) Cho $A \in \mathcal{V}$, và cho $\alpha, \beta, \gamma \in \operatorname{Con} A$ với $\alpha \leq \gamma$. Đặt $\psi = \alpha \vee (\beta \cap \gamma)$. Theo @eq:mdi-modular-inequality và @def:mdi-modular, ta phải chứng minh $\gamma \cap (\alpha \vee \beta) \subseteq \psi$.

Cho $R_0 = \beta$ và $R_{k+1} = R_k \circ \alpha \circ \beta$ với $k \geq 0$. Vậy $R_k = \beta \circ_{2k+1} \alpha$. Ngoài ra $\beta \circ_j \alpha \subseteq \beta \circ_{j+1} \alpha$ với mỗi $j$: lặp lại điểm cuối của một đường đi. Vậy theo @sec:mlc-n-permutable, $\alpha \vee \beta$ là hợp của các quan hệ $R_k$. Mỗi $R_k$ chứa $\beta$ và mọi cặp $(a, a)$, vì $\alpha$ và $\beta$ có tính phản xạ.

Mỗi $R_k$ là một tập con đóng của $A^2$. Thật vậy, cho $\rho$ và $\rho'$ là các tập con đóng của $A^2$, và cho $f$ là một phép toán cơ bản có số ngôi $l$. Nếu $a_j \mathrel{\rho} c_j \mathrel{\rho'} b_j$ với $1 \leq j \leq l$, thì $f(a_1, \dots, a_l) \mathrel{\rho} f(c_1, \dots, c_l) \mathrel{\rho'} f(b_1, \dots, b_l)$. Vậy $\rho \circ \rho'$ là một tập con đóng của $A^2$, và bằng quy nạp theo $k$, ta được khẳng định.

Ta chứng minh $\gamma \cap R_k \subseteq \psi$ bằng quy nạp theo $k$. Với $k = 0$, $\gamma \cap \beta \subseteq \psi$. Cho $\gamma \cap R_k \subseteq \psi$, và cho $(a, b) \in \gamma \cap R_{k+1}$. Khi đó $a \mathrel{R_k} a' \mathrel{\alpha} b' \mathrel{\beta} b$ với ít nhất một cặp $a', b' \in A$. Ta áp dụng @lem:mlc-day-shift với $R = R_k$, $\varphi = \gamma$, và bốn phần tử $a, a', b, b'$. Các giả thiết của bổ đề đều đúng:

- $a \mathrel{R_k} a'$, và $b \mathrel{R_k} b'$, vì $b \mathrel{\beta} b'$ và $\beta \subseteq R_k$;
- $a \mathrel{\gamma} b$, và $a' \mathrel{\gamma} b'$, vì $\alpha \leq \gamma$;
- $a' \mathrel{\psi} b'$, vì $\alpha \leq \psi$.

Bổ đề cho $a \mathrel{\psi} b$. Vậy $\gamma \cap R_{k+1} \subseteq \psi$. Do đó $\gamma \cap (\alpha \vee \beta) \subseteq \psi$, và $\operatorname{Con} A$ là môđula.
:::

Day chứng minh định lý này vào năm 1969 [@day1969, Theorem 1, p. 168]. Chứng minh của ta theo Freese và McKenzie [@freesemckenzie1987, Theorem 2.2, pp. 16-18]. Phần (1) chỉ dùng tính môđula qua bổ đề dịch chuyển trong $F$. Vậy ba tính chất sau của một đa tạp là tương đương: có tương đẳng môđula, bổ đề dịch chuyển đúng trong mỗi thành viên, và các hạng thức Day tồn tại. Freese và McKenzie cho biết rằng Gumm đã chứng minh sự tương đương của hai tính chất đầu [@freesemckenzie1987, p. 18].

::: example ex:mlc-day-malcev (Các hạng thức Day từ một hạng thức Mal'cev)
Cho $p$ là một hạng thức Mal'cev cho $\mathcal{V}$. Đặt $n = 2$, $m_0 = x$, $m_1 = p(u, z, y)$ và $m_2 = u$. Khi đó
$$ m_1(x, y, y, x) = p(x, y, y) \approx x , \qquad m_1(x, x, u, u) = p(u, u, x) \approx x , $$
và
$$ m_1(x, y, y, u) = p(u, y, y) \approx u . $$
Đồng nhất thức thứ hai là trường hợp $i = 0$ của @eq:mlc-day, và đồng nhất thức thứ ba là trường hợp $i = 1$. Các đồng nhất thức cho $m_0$ và $m_2$ là hiển nhiên. Vậy $m_0, m_1, m_2$ là các hạng thức Day. Cùng với @thm:mlc-day (2), điều này cho một chứng minh thứ hai rằng các đa tạp có tương đẳng giao hoán đều có tương đẳng môđula.
:::

Gumm tìm ra một điều kiện Mal'cev khác cho tính môđula. Các hạng thức của ông nối một xích các hạng thức giống hạng thức Mal'cev với một xích các hạng thức thuộc loại mà Chương 9 dùng cho tính phân phối [@lipparini2024, p. 8; @gumm1983].

::: check chk:mlc-modular

1. Những đa tạp nào có các hạng thức Day với $n = 1$?
2. Hãy chứng minh bổ đề dịch chuyển mà không dùng tính môđula trong trường hợp $b = d$.
:::

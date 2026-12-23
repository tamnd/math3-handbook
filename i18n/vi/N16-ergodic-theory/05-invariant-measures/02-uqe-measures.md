---
title: "Tập các độ đo bất biến"
source: content/N16-ergodic-theory/05-invariant-measures/02-uqe-measures.md
source_hash: "ce21312b"
translator: agent
reviewed_by: ""
---

Gọi $M(X, T)$ là tập các độ đo xác suất Borel $\mu$ trên $X$ mà $T$ bảo toàn, tức là $T_*\mu = \mu$. Chúng chính là các tích phân bất biến của N10.

::: proposition prop:uqe-integrals (Độ đo và tích phân)
Cho $X$ là một không gian mêtric compact và $T : X \to X$ liên tục. Với $\mu \in M(X, T)$ đặt $J_\mu(f) = \int f \, d\mu$ với $f \in C(X)$. Ánh xạ $\mu \mapsto J_\mu$ là một song ánh từ $M(X, T)$ tới tập các [[invariant-integral|tích phân bất biến]] của $T$. Vậy $T$ là ergodic duy nhất khi và chỉ khi $M(X, T)$ có đúng một phần tử.
:::

::: proof
Mỗi $J_\mu$ là một tích phân bất biến. Ngược lại, cho $J$ là một tích phân bất biến. Theo @thm:rmk-riesz có đúng một độ đo Radon $\mu$ với $J = J_\mu$, và $\mu(X) = J(1) = 1$. Mỗi độ đo xác suất Borel trên $X$ là một độ đo Radon (@thm:rmk-regular). Theo @prop:mps-integral ta chỉ cần thử các hàm liên tục, nên $T$ bảo toàn $\mu$.
:::

Một dãy độ đo xác suất [[weak-convergence-of-measures|hội tụ yếu]] tới $\mu$ nếu các tích phân của mỗi $f \in C(X)$ hội tụ tới $\int f \, d\mu$. Đây là tôpô yếu-sao trên các phiếm hàm $J_\mu$, và ở đó tôpô này được cho bởi một mêtric (@prop:wtop-sequential).

::: proposition prop:uqe-set (Hình dạng của tập này)
Cho $X$ là một không gian mêtric compact và $T : X \to X$ liên tục. Tập $M(X, T)$ khác rỗng và lồi, và nó compact đối với sự hội tụ yếu.
:::

::: proof
Tập này khác rỗng theo @prop:wtop-invariant-measure, và nó lồi vì $T_*$ tuyến tính. Cho $\mu_n \in M(X, T)$. Các phiếm hàm $J_{\mu_n}$ có chuẩn $1$, nên một dãy con hội tụ yếu-sao tới một phiếm hàm $J$ (@prop:wtop-sequential). Phiếm hàm này dương với $J(1) = 1$, và đẳng thức $J(f \circ T) = J(f)$ đúng ở giới hạn. Vậy $J$ là một tích phân bất biến, và độ đo của nó nằm trong $M(X, T)$ theo @prop:uqe-integrals.
:::

::: example ex:uqe-square (Một ánh xạ của một đoạn)
Cho $Tx = x^2$ trên $[0, 1]$. Ta khẳng định rằng $M(X, T) = \{ (1 - s) \delta_0 + s \delta_1 : 0 \le s \le 1 \}$. Ánh xạ $T$ bảo toàn các độ đo này, vì $0$ và $1$ là các điểm bất động. Cho $\mu \in M(X, T)$ và $f \in C[0, 1]$. Với $x < 1$ ta có $T^n x = x^{2^n} \to 0$. Theo [[dominated-convergence-theorem|định lý hội tụ bị trội]] $\int f \, d\mu = \int f \circ T^n \, d\mu$ dần tới $f(0) \, \mu([0, 1)) + f(1) \, \mu(\{1\})$. Vậy $\mu = (1 - s)\delta_0 + s\delta_1$ với $s = \mu(\{1\})$. Chỉ hai đầu mút của đoạn thẳng này là ergodic.
:::

@fig:uqe-simplex cho thấy một tam giác thay cho một đoạn thẳng.

::: figure fig:uqe-simplex {fig=n16-uqe-simplex width=0.95}
Một ánh xạ có hai điểm bất động $a, b$ và một chu trình $\{c, d\}$. Trái: ánh xạ này. Phải: các độ đo bất biến của nó tạo thành một tam giác với các đỉnh $\delta_a$, $\delta_b$ và $\frac12(\delta_c + \delta_d)$. Các cột tại một điểm cho thấy các trọng số của nó trên $a$, $b$ và chu trình.
:::

Một đỉnh của một tập lồi là một [[extreme-point-convex|điểm cực biên]]: nó không có dạng $s\nu_1 + (1 - s)\nu_2$ với $0 < s < 1$ và hai điểm khác nhau $\nu_1, \nu_2$ của tập. Còn $\nu \ll \mu$ nghĩa là mỗi tập không của $\mu$ cũng là một tập không của $\nu$.

::: lemma lem:uqe-continuous (Không có gì nằm dưới một độ đo ergodic)
Cho $\mu, \nu$ là các độ đo xác suất trên một không gian đo được, cả hai được một ánh xạ đo được $T$ bảo toàn. Nếu $\mu$ là ergodic và $\nu \ll \mu$, thì $\nu = \mu$.
:::

::: proof
Cho $B$ là một tập đo được. Theo @thm:bkh-birkhoff $A_N 1_B \to \mu(B)$ hầu khắp nơi đối với $\mu$, nên cũng hầu khắp nơi đối với $\nu$. Tích phân của $A_N 1_B$ đối với $\nu$ là $\nu(B)$, vì $T$ bảo toàn $\nu$. Theo định lý hội tụ bị trội $\nu(B) = \mu(B)$.
:::

::: theorem thm:uqe-extreme (Các điểm cực biên là các độ đo ergodic)
Cho $X$ là một không gian mêtric compact và $T : X \to X$ liên tục, khả nghịch hay không.

1. Một độ đo $\mu \in M(X, T)$ là ergodic khi và chỉ khi nó là một điểm cực biên của $M(X, T)$.
2. Hai độ đo ergodic khác nhau $\mu, \nu \in M(X, T)$ là [[mutually-singular-measures|kỳ dị lẫn nhau]].
:::

::: proof
1. Giả sử $\mu$ không ergodic. Khi đó có một tập Borel $A$ với $T^{-1}A = A$ và $0 < \mu(A) < 1$. Đặt $s = \mu(A)$. Đặt $\nu_1(B) = \frac1s \mu(A \cap B)$ và $\nu_2(B) = \frac{1}{1 - s} \mu(B \setminus A)$. Vì $A \cap T^{-1}B = T^{-1}(A \cap B)$, ánh xạ $T$ bảo toàn $\nu_1$, và theo cùng cách đó nó bảo toàn $\nu_2$. Hai độ đo này khác nhau trên $A$, và $\mu = s\nu_1 + (1 - s)\nu_2$, nên $\mu$ không phải là điểm cực biên.
Bây giờ cho $\mu$ là ergodic, và cho $\mu = s\nu_1 + (1 - s)\nu_2$ với $0 < s < 1$ và $\nu_1, \nu_2 \in M(X, T)$. Khi đó $\nu_1 \ll \mu$ và $\nu_2 \ll \mu$, và $\nu_1 = \mu = \nu_2$ theo @lem:uqe-continuous. Do đó $\mu$ là một điểm cực biên.
2. Có một tập Borel $B$ với $\mu(B) \ne \nu(B)$. Gọi $E$ là tập Borel gồm các điểm $x$ có $A_N 1_B(x) \to \mu(B)$. Theo @thm:bkh-birkhoff $\mu(E) = 1$. Với hầu mọi $x$ đối với $\nu$, giới hạn là $\nu(B)$, nên $\nu(E) = 0$.
:::

::: corollary cor:uqe-one-ergodic (Một độ đo ergodic là đủ)
Cho $X$ là một không gian mêtric compact và $T : X \to X$ liên tục. Khi đó $T$ có một độ đo ergodic trong $M(X, T)$. Nếu nó chỉ có một độ đo ergodic, thì $M(X, T)$ chỉ có một phần tử.
:::

::: proof
Theo @prop:uqe-set các phiếm hàm $J_\mu$ với $\mu \in M(X, T)$ tạo thành một tập lồi khác rỗng trong $C(X)^*$, compact đối với tôpô yếu-sao. Theo định lý Krein và Milman (@thm:wtop-krein-milman) tập này là bao đóng của bao lồi của các điểm cực biên của nó. Theo @thm:uqe-extreme các điểm cực biên là các độ đo ergodic. Nếu chỉ có một độ đo như vậy, thì bao lồi là một điểm.
:::

Vậy một ánh xạ ergodic duy nhất là ergodic đối với độ đo duy nhất của nó, và điều này giải thích tên gọi.

::: check chk:uqe-measures
1. Tìm $M(X, T)$ với $Tx = \frac x2$ trên $[0, 1]$, và với ánh xạ đồng nhất của một tập có ba điểm.
2. Cho $\mu, \nu$ là hai độ đo ergodic khác nhau của $T$. Độ đo $\frac12(\mu + \nu)$ có ergodic không? Nêu một tập bất biến quyết định điều này.
3. Ánh xạ nhân đôi bảo toàn $m$ và $\delta_0$. Hãy nêu một tập $E$ với $m(E) = 1$ và $\delta_0(E) = 0$, như trong phần 2 của @thm:uqe-extreme.
:::

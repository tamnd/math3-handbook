---
title: "Từ 2 đến 4"
source: content/D9-boolean-functions/06-hypercontractivity/03-hypc-two-four.md
source_hash: "9da15f19"
translator: agent
reviewed_by: ""
---

Bổ đề Bonami so sánh hai chuẩn của cùng một hàm. Toán tử nhiễu cho một dạng đúng với mọi hàm thực, có bậc bất kỳ. Trước hết, xét một bit. Cho $f = a + b x$ trên $\{-1, 1\}$. Khi đó $T_\rho f = a + \rho b x$ theo @prop:nstb-noise-operator, và các lũy thừa lẻ của $x$ có trung bình $0$, nên
$$ \mathbb{E}[(T_\rho f)^4] = a^4 + 6 \rho^2 a^2 b^2 + \rho^4 b^4 , \qquad \lVert f \rVert_2^4 = (a^2 + b^2)^2 = a^4 + 2 a^2 b^2 + b^4 . $$
Với $\rho^2 = \frac{1}{3}$, hiệu là $\lVert f \rVert_2^4 - \lVert T_\rho f \rVert_4^4 = \frac{8}{9} b^4 \ge 0$. Với $\rho^2 > \frac{1}{3}$ và $a \ne 0$, khi $b$ nhỏ, số hạng $6 \rho^2 a^2 b^2$ lớn hơn $2 a^2 b^2$ một lượng vượt quá $b^4$, và bất đẳng thức không còn đúng. Vậy $\rho = 1/\sqrt{3}$ là hệ số tương quan lớn nhất mà với nó $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_2$ đúng trên một bit.

::: theorem thm:hypc-two-four (Các bất đẳng thức (2, 4) và (4/3, 2)) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $f : \{-1, 1\}^n \to \mathbb{R}$, và cho $0 \le \rho \le 1/\sqrt{3}$. Khi đó

1. $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_2$;
2. $\lVert T_\rho f \rVert_2 \le \lVert f \rVert_{4/3}$.
:::

::: proof
1. Ta dùng quy nạp theo $n$. Với $n = 0$, $T_\rho f = f$ là một hằng số, và hai chuẩn bằng nhau. Cho $n \ge 1$, và tách $f = g + x_n h$ như trong chứng minh của @lem:hypc-bonami, với $g$ và $h$ là các hàm của $x' = (x_1, \dots, x_{n-1})$. Toán tử $T_\rho$ nhân $\hat{f}(S)$ với $\rho^{|S|}$, và các tập trong $h$ mất phần tử $n$. Vậy $T_\rho f = u + \rho x_n v$, với $u = T_\rho g$ và $v = T_\rho h$ trên $n - 1$ tọa độ. Như trong chứng minh đó, các số hạng chứa lũy thừa lẻ của $x_n$ có trung bình $0$:
$$ \mathbb{E}[(T_\rho f)^4] = \mathbb{E}[u^4] + 6 \rho^2 \, \mathbb{E}[u^2 v^2] + \rho^4 \, \mathbb{E}[v^4] \le \lVert u \rVert_4^4 + 6 \rho^2 \lVert u \rVert_4^2 \lVert v \rVert_4^2 + \rho^4 \lVert v \rVert_4^4 , $$
theo bất đẳng thức Cauchy-Schwarz. Theo khẳng định cho $n - 1$ tọa độ, $\lVert u \rVert_4^2 \le G$ và $\lVert v \rVert_4^2 \le H$, với $G = \mathbb{E}[g^2]$ và $H = \mathbb{E}[h^2]$. Vì $6 \rho^2 \le 2$ và $\rho^4 \le \frac{1}{9}$,
$$ \mathbb{E}[(T_\rho f)^4] \le G^2 + 2 G H + \frac{H^2}{9} \le (G + H)^2 = \lVert f \rVert_2^4 . $$
2. Đặt $F = T_\rho f$. Theo đẳng thức Plancherel (@thm:wcub-parseval), $\mathbb{E}[F \cdot F] = \sum_S \rho^{|S|} \hat{f}(S) \hat{F}(S) = \mathbb{E}[f \cdot T_\rho F]$. Theo bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ liên hợp $\frac{4}{3}$ và $4$, và theo phần 1 cho hàm $F$,
$$ \lVert F \rVert_2^2 = \mathbb{E}[f \cdot T_\rho F] \le \lVert f \rVert_{4/3} \, \lVert T_\rho F \rVert_4 \le \lVert f \rVert_{4/3} \, \lVert F \rVert_2 . $$
Nếu $F = 0$ thì phần 2 đúng. Trong trường hợp khác, chia cho $\lVert F \rVert_2$.
:::

Phần 2 suy ra từ phần 1 bằng đối ngẫu. Đẳng thức $\mathbb{E}[F \cdot T_\rho G] = \mathbb{E}[T_\rho F \cdot G]$ chuyển toán tử sang phía bên kia, và bất đẳng thức Hölder biến một cận cho ánh xạ vào $L^4$ thành một cận cho ánh xạ đi từ không gian liên hợp $L^{4/3}$. @sec:hypc-two-point dùng cùng bước này cho mọi số mũ.

Định lý này cho lại bổ đề Bonami, với cùng hằng số. Cho $f$ có bậc không quá $k$, đặt $\rho = 1/\sqrt{3}$, và cho $g = \sum_S \rho^{-|S|} \hat{f}(S) \chi_S$. Khi đó $T_\rho g = f$, và đẳng thức Parseval cho $\lVert g \rVert_2^2 \le \rho^{-2k} \lVert f \rVert_2^2 = 3^k \lVert f \rVert_2^2$. Theo phần 1, $\lVert f \rVert_4 \le \lVert g \rVert_2 \le \sqrt{3}^{\,k} \lVert f \rVert_2$, đó là @eq:hypc-bonami.

::: example ex:hypc-point (Một điểm dưới nhiễu)
Cho $f = 1_{\{a\}}$ là hàm chỉ thị của một điểm $a$ của $\{-1, 1\}^n$. Khi đó $f = \prod_i \frac{1 + a_i x_i}{2}$, và $T_\rho f = \prod_i \frac{1 + \rho a_i x_i}{2}$. Các thừa số phụ thuộc vào các tọa độ khác nhau, nên trung bình của một tích các thừa số này bằng tích các trung bình. Với $\rho^2 = \frac{1}{3}$,
$$ \begin{aligned} \lVert T_\rho f \rVert_2^2 &= \prod_{i=1}^n \frac{\mathbb{E}[(1 + \rho a_i x_i)^2]}{4} = \Big( \frac{1 + \rho^2}{4} \Big)^n = 3^{-n} , \\ \lVert f \rVert_{4/3}^2 &= (2^{-n})^{3/2} \approx 0.354^n . \end{aligned} $$
Vậy phần 2 đúng và còn dư nhiều: sau khi bình phương, vế phải gấp $(3 / 2^{3/2})^n \approx 1.061^n$ lần vế trái. Ở đây $\lVert T_\rho f \rVert_2^2 = \operatorname{Stab}_{1/3}[f]$, và phần 2 nói rằng $\operatorname{Stab}_{1/3}[1_A] \le \mu(A)^{3/2}$ với mọi tập $A$. @sec:hypc-consequences biến điều này thành tính nở của các tập nhỏ.
:::

::: check chk:hypc-two-four

1. Cho $\rho = 0.6$ và $f = 1 + b x$ trên một bit. Với những $b > 0$ nào thì $\lVert T_\rho f \rVert_4 > \lVert f \rVert_2$?
2. Trong chứng minh của phần 1, tại sao $T_\rho (x_n h) = \rho x_n T_\rho h$?
3. Kiểm tra phần 2 của @thm:hypc-two-four với $f = 1_{\{a\}}$ trên $n = 2$ bit và $\rho = 1/\sqrt{3}$, bằng các số của @ex:hypc-point.
:::

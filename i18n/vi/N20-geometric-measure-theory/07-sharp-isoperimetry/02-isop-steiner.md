---
title: "Phép đối xứng hóa"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/02-isop-steiner.md
source_hash: "6e1d4e9b"
translator: agent
reviewed_by: ""
---

Trong Chương 1, phép đối xứng hóa Steiner biến một tập thành một tập đối xứng có cùng thể tích. Ở đó ta cần đường kính. Bây giờ ta nghiên cứu chu vi.

Ta viết một điểm của $\mathbb{R}^n$ là $x = (z, t)$ với $z \in \mathbb{R}^{n-1}$ và $t \in \mathbb{R}$. Cho $E$ đo được với $|E| < \infty$. *Lát cắt* của nó trên $z$ là $E_z = \{ t : (z, t) \in E \}$, và $v(z) = |E_z|$ là độ dài của lát cắt. Theo định lý Tonelli, $v$ đo được với $\int v = |E|$. Tập đối xứng hóa theo hướng $e_n$ là
$$ E^s = \{ (z, t) : |t| < \tfrac12 v(z) \} . $$ {#eq:isop-symmetrization}
Sai khác một tập có độ đo không, đó là tập của @def:hcov-steiner. Với một hướng khác, trước hết ta quay không gian. @fig:isop-steiner cho thấy một đa giác sau một số phép đối xứng hóa theo các hướng khác nhau.

::: figure fig:isop-steiner {fig=n20-isop-steiner width=0.95}
Một đa giác, và các tập sau một, hai và sáu phép đối xứng hóa theo các hướng ngẫu nhiên. Đường đứt nét là trục của phép đối xứng hóa cuối cùng. Diện tích lần nào cũng như nhau, còn chu vi giảm.
:::

## Các lát cắt cho biết những gì

Với một tập trơn, chu vi là tích phân trên biên của độ dài của pháp tuyến đơn vị $\nu = (\nu', \nu_n)$. Phép chiếu biên xuống $\mathbb{R}^{n-1}$ biến $|\nu_n|$ thành số điểm biên nằm trên $z$. Phần $\nu'$ thuộc về sự thay đổi của $v$. Vậy ta gom cả hai số vào một độ đo vectơ. Cho $h \in L^1(\mathbb{R}^{n-1})$ và $v \in BV(\mathbb{R}^{n-1})$. Gọi $(h \, dz, Dv)$ là độ đo trên $\mathbb{R}^{n-1}$, có giá trị trong $\mathbb{R} \times \mathbb{R}^{n-1}$, với thành phần thứ nhất có mật độ $h$ và các thành phần còn lại là các thành phần của $Dv$.

::: lemma lem:isop-sections (Chu vi và các lát cắt)
Cho $|E| < \infty$ và $P(E) < \infty$, và gọi $N(z) \in [0, \infty]$ là chu vi của lát cắt $E_z$ trên đường thẳng. Khi đó $N$ đo được, $\int N \le P(E)$, và $v \in BV(\mathbb{R}^{n-1})$. Hơn nữa:

1. Với mọi tập mở $W \subset \mathbb{R}^{n-1}$, ta có $|(N \, dz, Dv)|(W) \le P(E; W \times \mathbb{R})$.
2. Tập $\{v > 0\}$ có độ đo hữu hạn, và $P(E^s) \le |(2 \cdot 1_{\{v > 0\}} \, dz, Dv)|(\mathbb{R}^{n-1})$.
:::

::: proof
Ta có thể lấy $E$ là một tập Borel, và $v < \infty$ khắp nơi, vì ta có thể bỏ đi một tập có độ đo không.

*Phần 1.* Các hàm $\varphi \in C_c^1(\mathbb{R})$ với $|\varphi| \le 1$ tạo thành một không gian khả li đối với chuẩn $\sup |\varphi| + \sup |\varphi'|$. Cho $\varphi_1 = 0, \varphi_2, \varphi_3, \dots$ trù mật trong đó, và đặt $a_j(z) = \int_{E_z} \varphi_j' \, dt$. Các hàm này đo được và không quá $C_j v$, nên chúng khả tích. Vì $|E_z| < \infty$, sự hội tụ đều của các đạo hàm là đủ để các tích phân này hội tụ. Vậy $N(z) = \sup_j a_j(z)$, và $N$ đo được. Đặt $N_k = \max_{j \le k} a_j \ge 0$. Có các tập đo được rời nhau $A_1, \dots, A_k$ có hợp là $\mathbb{R}^{n-1}$ sao cho $N_k = a_j$ trên $A_j$.

Lấy $\eta \in C_c^1(W)$ và $Y \in C_c^1(W; \mathbb{R}^{n-1})$ với $\eta \ge 0$ và $\eta^2 + |Y|^2 \le 1$. Đặt $g_j = 1_{A_j} * \rho_\varepsilon$. Vậy $g_j \ge 0$ và $\sum_j g_j = 1$. Cho $\chi \in C_c^1(\mathbb{R})$ với $0 \le \chi \le 1$ và $\chi = 1$ trên $[-1, 1]$. Trường
$$ X(z, t) = \Big( \chi \big( \tfrac tR \big) Y(z) , \ \eta(z) \sum_{j \le k} g_j(z) \varphi_j(t) \Big) $$ {#eq:isop-test-field}
thuộc $C_c^1(W \times \mathbb{R}; \mathbb{R}^n)$ với $|X| \le 1$. Vậy
$$ P(E; W \times \mathbb{R}) \ge \int_E \operatorname{div} X = \int_W \int_{E_z} \chi \big( \tfrac tR \big) \operatorname{div} Y \, dt \, dz + \int_W \eta \sum_{j \le k} g_j a_j \, dz . $$
Cho $R \to \infty$. Sau đó cho $\varepsilon \to 0$ dọc theo một dãy với $g_j \to 1_{A_j}$ hầu khắp nơi, và cuối cùng cho $k \to \infty$. Các định lý hội tụ cho
$$ P(E; W \times \mathbb{R}) \ge \int_W v \operatorname{div} Y \, dz + \int_W \eta N \, dz . $$ {#eq:isop-sections}
Với $\eta = 0$ ta thấy $v \in BV(\mathbb{R}^{n-1})$, và với $Y = 0$ ta thấy $\int N \le P(E)$. Vậy vế phải của @eq:isop-sections là tích phân của $(\eta, Y)$ đối với độ đo vectơ $\lambda = (N \, dz, -Dv)$. Theo @eq:hcov-variation-sup, số $|\lambda|(W)$ là cận trên đúng của $\int \psi \cdot d\lambda$ trên mọi $\psi \in C_c(W; \mathbb{R}^n)$ với $|\psi| \le 1$. Nếu ta thay thành phần thứ nhất của $\psi$ bằng giá trị tuyệt đối của nó thì tích phân không giảm. Một phép làm trơn làm cho $\psi$ trơn. Vậy các cặp $(\eta, Y)$ của chứng minh cho toàn bộ cận trên đúng. Do đó $|\lambda|(W) \le P(E; W \times \mathbb{R})$, và $|\lambda| = |(N \, dz, Dv)|$.

*Phần 2.* Nếu $0 < v(z) < \infty$ thì cả $E_z$ lẫn phần bù của nó đều không phải là tập có độ đo không. Vậy $N(z) \ge 2$ theo @prop:fper-line, và $|\{v > 0\}| \le \frac12 P(E)$. Viết $g = 1_{\{v > 0\}}$ và $\lambda_2 = (2g \, dz, Dv)$.

Trước hết cho $w \ge 0$ là một hàm Lipschitz trên $\mathbb{R}^{n-1}$ có giá compact, và đặt $E_w = \{ |t| < \frac12 w(z) \}$. Ta chứng tỏ rằng
$$ P(E_w) \le \int_{\{w > 0\}} \sqrt{4 + |\nabla w|^2} \, dz . $$ {#eq:isop-two-graphs}
Cho $X = (X', X_n) \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ với $|X| \le 1$. Trường $I(z) = \int_{-w/2}^{w/2} X'(z, t) \, dt$ là Lipschitz và có giá compact, nên $\int \operatorname{div} I = 0$. Ta viết $X^\pm$ cho các giá trị của $X$ tại $(z, \pm \frac12 w(z))$. Đạo hàm của một tích phân có hai cận di động cho
$$ \int_{E_w} \operatorname{div} X = \int_{\{w > 0\}} \Big( X_n^+ - X_n^- - \tfrac12 \nabla w \cdot (X'^+ + X'^-) \Big) \, dz . $$
Mỗi dấu trong hai dấu góp không quá $\sqrt{1 + \frac14 |\nabla w|^2}$. Điều này chứng minh @eq:isop-two-graphs.

Bây giờ đặt $v_\varepsilon = v * \rho_\varepsilon$ và $g_\varepsilon = g * \rho_\varepsilon$, và cố định $\delta > 0$. Hàm trơn $v_\varepsilon$ tiến tới $0$ ở vô cực vì $v$ khả tích. Vậy $w = (v_\varepsilon - \delta)^+$ là Lipschitz và có giá compact, và $\nabla w = \nabla v_\varepsilon$ trên $\{v_\varepsilon > \delta\}$. Hàm $(2 g_\varepsilon, \nabla v_\varepsilon)$ là $\lambda_2$ được làm trơn, nên tích phân độ dài của nó không quá $|\lambda_2|(\mathbb{R}^{n-1})$. Trên $\{v_\varepsilon > \delta\}$, việc đổi $g_\varepsilon$ thành $1$ tốn không quá $2(1 - g_\varepsilon) = 2(1 - g) + 2(g - g_\varepsilon)$. Do đó
$$ P(E_w) \le |\lambda_2|(\mathbb{R}^{n-1}) + 2 \, |\{v_\varepsilon > \delta, \, v = 0\}| + 2 \int |g - g_\varepsilon| \, dz . $$
Số hạng ở giữa không quá $\frac2\delta \int |v_\varepsilon - v|$. Vậy khi $\varepsilon \to 0$, hai số hạng cuối tiến tới $0$. Thể tích của $E_w \Delta E_{w'}$ là $\int |w - w'|$. Vậy theo @prop:fper-semicontinuous, tập $E_{(v - \delta)^+}$ có chu vi không quá $|\lambda_2|(\mathbb{R}^{n-1})$. Cho $\delta \to 0$ và dùng tính nửa liên tục một lần nữa.
:::

## Định lý

::: theorem thm:isop-steiner (Phép đối xứng hóa và chu vi)
Cho $E \subset \mathbb{R}^n$ đo được với $|E| < \infty$. Khi đó $|E^s| = |E|$ và $P(E^s) \le P(E)$. Nếu $P(E^s) = P(E) < \infty$ thì với hầu hết mọi $z$ thỏa mãn $v(z) > 0$, lát cắt $E_z$ là một khoảng, sai khác một tập có độ đo không.
:::

::: proof
Hai thể tích bằng nhau theo định lý Tonelli. Cho $P(E) < \infty$. Ta dùng phân tích Lebesgue (@thm:radn-lebesgue-decomposition) cho phần dương và phần âm của mỗi thành phần. Vậy $Dv = p \, dz + \mu$ với $p \in L^1(\mathbb{R}^{n-1}; \mathbb{R}^{n-1})$ và một độ đo $\mu$ tập trung trên một tập có độ đo không. Với $h \in L^1$, điều này cho
$$ |(h \, dz, Dv)|(\mathbb{R}^{n-1}) = \int \sqrt{h^2 + |p|^2} \, dz + |\mu|(\mathbb{R}^{n-1}) . $$ {#eq:isop-variation-pair}
Đặt $h_0 = 2 \cdot 1_{\{v > 0\}}$. Ta có $N \ge h_0$, vì $N(z) \ge 2$ khi $v(z) > 0$. Vậy @lem:isop-sections và @eq:isop-variation-pair cho
$$ P(E) - P(E^s) \ge \int \Big( \sqrt{N^2 + |p|^2} - \sqrt{h_0^2 + |p|^2} \Big) \, dz \ge 0 . $$ {#eq:isop-steiner-gap}
Nếu $P(E) = P(E^s)$ thì $N = 2$ hầu khắp nơi trên $\{v > 0\}$. Theo @prop:fper-line, một tập trên đường thẳng có chu vi $2$ và có độ dài dương hữu hạn là một khoảng, sai khác một tập có độ đo không.
:::

::: example ex:isop-kept-perimeter (Chu vi có thể không đổi)
Cho $E = ([0, 1] \times [0, 1]) \cup ([1, 2] \times [y, y + 2])$ trong mặt phẳng với $-1 \le y \le 0$, và đối xứng hóa theo hướng thẳng đứng. Mỗi đường thẳng đứng gặp $E$ theo một đoạn thẳng. Các cạnh nằm ngang có tổng độ dài $4$. Các cạnh thẳng đứng có độ dài $1$ và $2$, và bậc giữa hai hình chữ nhật cho $|y| + |y + 2 - 1| = 1$. Vậy $P(E) = 8$. Tập $E^s$ là hợp của $[0, 1] \times [-\frac12, \frac12]$ và $[1, 2] \times [-1, 1]$, sai khác biên của nó, và đó là trường hợp $y = -\frac12$ sau một phép tịnh tiến. Vậy ta cũng có $P(E^s) = 8$. Với $y = 0$, tập $E$ có dạng chữ L, và không đường thẳng nằm ngang nào là trục đối xứng.

Với $y = \frac12$, bậc này cho $\frac12 + \frac32 = 2$, nên $P(E) = 9$. Mọi lát cắt đều là đoạn thẳng, vậy mà chu vi vẫn giảm xuống $8$. Vậy điều kiện của @thm:isop-steiner là cần để có dấu bằng, và nó không đủ.
:::

Tam giác vuông có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$ có chu vi $2 + \sqrt2 = 3.414$. Phép đối xứng hóa theo hướng thẳng đứng cho tam giác có các đỉnh $(0, \pm\frac12)$ và $(1, 0)$. Chu vi của nó là $1 + \sqrt5 = 3.236$. Hình tròn có cùng diện tích có chu vi $\sqrt{2\pi} = 2.507$. Vậy một phép đối xứng hóa cho một tập tốt hơn, chứ không cho ngay tập tốt nhất.

::: check chk:isop-steiner
1. Hai hình tròn rời nhau có bán kính $1$ nằm chồng theo chiều thẳng đứng, hình này ở phía trên hình kia. Số $N(z)$ là số nào, và chu vi của $E^s$ là bao nhiêu?
2. Cũng hai hình tròn đó nằm cạnh nhau với các hình chiếu rời nhau. Tập $E^s$ là gì?
3. Chứng minh phần 2 của @lem:isop-sections dùng ở đâu việc $\{v > 0\}$ có độ đo hữu hạn?
:::

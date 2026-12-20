---
title: Ba bổ đề về độ cao
source: content/T4-elliptic-curves/04-mordell/04-mord-height-lemmas.md
source_hash: "4c0c9031"
translator: agent
reviewed_by: ""
---

Mục này chứng minh các tính chất (b) và (c) của định lý xuống thang cho độ cao ngây thơ, cùng với một chặn trên cho $h(2P)$ mà @sec:mord-canonical cần. Các chứng minh đọc các công thức cộng và nhân đôi như các ánh xạ giữa các phân số và đếm chữ số.

## Một mô hình nguyên

Mọi đường cong eliptic trên $\mathbb{Q}$ có một mô hình có dạng thuận tiện. Trước hết co giãn bằng $[1/N, 0, 0, 0]$ với một số nguyên $N$ thích hợp, phép này nhân mỗi $a_i$ với $N^i$ và làm mọi $a_i$ thành số nguyên. Sau đó đặt
$$ X = 4x , \qquad Y = 4(2y + a_1x + a_3) . $$
Nhân @eq:glaw-square với 16 cho
$$ Y^2 = X^3 + b_2X^2 + 8b_4X + 16b_6 . $$
Đây là phép đổi biến chấp nhận được $[\tfrac12, 0, -\tfrac{a_1}{2}, -\tfrac{a_3}{2}]$, nên nó cho một đẳng cấu nhóm (@def:glaw-change). Trên $y^2 + y = x^3 - x$ nó cho $Y^2 = X^3 - 16X + 16$, mô hình của @sec:mord-statement.

Vậy ta có thể giả sử $E$ là
$$ y^2 = f(x) = x^3 + ax^2 + bx + c , \qquad a, b, c \in \mathbb{Z} , $$ {#eq:mord-integral}
với $f$ không có nghiệm bội. Định lý xuống thang nói về nhóm, nên một mô hình với độ cao ngây thơ riêng của nó là đủ cho định lý Mordell.

Độ cao ngây thơ có thay đổi theo mô hình, nhưng chỉ một lượng bị chặn. Một phép đổi biến chấp nhận được có $x = u^2x' + r$ với $u \neq 0$ và $r$ hữu tỉ. Viết $u^2 = s/t$ và $r = s'/t$ với các số nguyên $s, s', t$. Với $x' = p/q$ ở dạng tối giản, $x = (sp + s'q)/(tq)$, nên $H(x) \leq (|s| + |s'| + |t|)H(x')$. Phép đổi biến ngược có cùng dạng. Vậy $|h(x) - h(x')|$ bị chặn bởi một hằng số chỉ phụ thuộc vào $u$ và $r$. Với phép đổi biến ở trên, $H(x)/4 \leq H(4x) \leq 4H(x)$.

## Dạng của một điểm hữu tỉ

::: lemma lem:mord-shape (Mẫu số của một điểm hữu tỉ)
Cho $P = (x, y)$ là một điểm của @eq:mord-integral có tọa độ hữu tỉ. Khi đó có các số nguyên $m$, $n$, $e$ với $e > 0$ và $\gcd(m, e) = 1$ sao cho
$$ x = \frac{m}{e^2} , \qquad y = \frac{n}{e^3} . $$
Hơn nữa $H(x) = \max(|m|, e^2)$, và $|n| \leq K H(x)^{3/2}$ với $K = \sqrt{1 + |a| + |b| + |c|}$.
:::

::: proof
Chứng minh của @lem:tors-denominators áp dụng được tại mỗi số nguyên tố $p$, với $v$ là số mũ của $p$: nếu $v(x) < 0$, thì $v(ax^2 + bx + c) \geq 2v(x) > 3v(x)$, nên $x^3$ vẫn chiếm ưu thế. Vậy $v(x) = -2\nu_p$ và $v(y) = -3\nu_p$, và $e = \prod_p p^{\nu_p}$ cho dạng cần tìm.

Phân số $m/e^2$ ở dạng tối giản, nên $H(x) = \max(|m|, e^2)$. Nhân phương trình với $e^6$ cho
$$ n^2 = m^3 + am^2e^2 + bme^4 + ce^6 , $$
và mỗi số hạng không quá $H(x)^3$ nhân một hệ số. Vậy $n^2 \leq K^2H(x)^3$.
:::

Vậy $x$ kiểm soát toàn bộ điểm, đó là lý do độ cao ngây thơ chỉ nhìn vào $x$.

## Các bổ đề

::: theorem thm:mord-height-lemmas (Các bổ đề về độ cao)
Cho $E$ là đường cong @eq:mord-integral, với độ cao ngây thơ $h$.

(a) Với mọi $Q \in E(\mathbb{Q})$ có một hằng số $\kappa_Q$ sao cho $h(P + Q) \leq 2h(P) + \kappa_Q$ với mọi $P \in E(\mathbb{Q})$.

(b) Có một hằng số $\kappa$ sao cho $h(2P) \geq 4h(P) - \kappa$ với mọi $P \in E(\mathbb{Q})$.

(c) Có một hằng số $\kappa''$ sao cho $h(2P) \leq 4h(P) + \kappa''$ với mọi $P \in E(\mathbb{Q})$.

Các hằng số phụ thuộc vào $a$, $b$, $c$, và $\kappa_Q$ còn phụ thuộc vào $Q$. Chứng minh cho các giá trị tường minh.
:::

Cùng với @prop:mord-finite-height, các phần (a) và (b) là các tính chất (a) đến (c) của định lý xuống thang.

::: proof
*Phần (a).* Với $Q = O$, lấy $\kappa_O = 0$. Cho $Q = (x_0, y_0)$, viết dưới dạng $x_0 = m_0/e_0^2$ và $y_0 = n_0/e_0^3$ theo @lem:mord-shape. Cho $P = (x, y) = (m/e^2, n/e^3)$ với $P \neq \pm Q$. Dây cung qua $P$ và $Q$ có hệ số góc $\lambda = (y - y_0)/(x - x_0)$, và $x(P + Q) = \lambda^2 - a - x - x_0$ theo @prop:glaw-formulas. Khử mẫu và dùng $y^2 = f(x)$ và $y_0^2 = f(x_0)$. Điều này cho
$$ x(P + Q) = \frac{-2y_0y + x_0x^2 + (b + 2ax_0 + x_0^2)x + bx_0 + 2c}{(x - x_0)^2} . $$ {#eq:mord-add-x}
Nhân tử và mẫu với $e^4e_0^4$. Mẫu trở thành $(e_0^2m - m_0e^2)^2$, và tử trở thành
$$ -2n_0e_0\,ne + m_0e_0^2\,m^2 + (be_0^4 + 2am_0e_0^2 + m_0^2)\,me^2 + (bm_0e_0^2 + 2ce_0^4)\,e^4 . $$
Cả hai đều là số nguyên. Viết $H = H(P)$, khi đó $|m| \leq H$, $e^2 \leq H$ và $|n| \leq KH^{3/2}$. Mỗi đơn thức theo $m$, $e^2$ và $ne$ khi đó không quá $H^2$ nhân hệ số của nó. Độ cao của một phân số không vượt quá số lớn hơn trong bất kỳ cặp tử số và mẫu số nào biểu diễn nó, nên $H(P + Q) \leq C_QH^2$ với
$$ C_Q = \max\bigl(2|n_0|e_0K + |m_0|e_0^2 + |be_0^4 + 2am_0e_0^2 + m_0^2| + |bm_0e_0^2 + 2ce_0^4| ,\ (e_0^2 + |m_0|)^2\bigr) . $$
Còn lại ba điểm: $P = O$, $P = Q$ và $P = -Q$, tại đó $h(P + Q)$ là $h(Q)$, $h(2Q)$ và 0. Vậy
$$ \kappa_Q = \max\bigl(\log C_Q,\ h(Q),\ h(2Q) - 2h(Q)\bigr) $$
dùng được cho mọi $P$.

*Phần (b).* Cho $P = (x, y)$ với $y \neq 0$, để $2P \neq O$. Tiếp tuyến có hệ số góc $\lambda = f'(x)/(2y)$, và $x(2P) = \lambda^2 - a - 2x$. Với $4y^2 = 4f(x)$ ở mẫu, ta có
$$ x(2P) = \frac{f'(x)^2 - (8x + 4a)f(x)}{4f(x)} = \frac{\Phi(x, 1)}{\Psi(x, 1)} , $$
trong đó $\Phi$ và $\Psi$ là các dạng bậc bốn hai biến
$$ \Phi(X, Z) = X^4 - 2bX^2Z^2 - 8cXZ^3 + (b^2 - 4ac)Z^4 , \qquad \Psi(X, Z) = 4Z(X^3 + aX^2Z + bXZ^2 + cZ^3) . $$ {#eq:mord-phi-psi}
Với $x = m/e^2$, các dạng này thuần nhất bậc 4, nên $x(2P) = \Phi(m, e^2)/\Psi(m, e^2)$, một phân số của các số nguyên.

Trước hết, $\Phi$ và $\Psi$ không có nhân tử chung. Trên trường sinh bởi các nghiệm $e_1, e_2, e_3$ của $f$, các nhân tử của $\Psi$ là $Z$ và các $X - e_iZ$. Nhưng $\Phi(1, 0) = 1$ và $\Phi(e_i, 1) = f'(e_i)^2 \neq 0$, vì $f$ không có nghiệm bội.

Tiếp theo, xét ánh xạ tuyến tính $L(u, v) = u\Phi + v\Psi$, từ các cặp dạng bậc ba hai biến tới các dạng hai biến bậc 7. Cả hai không gian đều có số chiều 8 trên $\mathbb{Q}$. Nếu $u\Phi = -v\Psi$, thì $\Phi$ chia hết $v\Psi$, nên $\Phi$ chia hết $v$, và $v = 0$ do bậc. Vậy $L$ đơn ánh, và ma trận nguyên $8 \times 8$ của nó là $S$ có định thức $R \neq 0$. Sai khác một phép chuyển vị, đây là ma trận Sylvester của A5 (@exr:splf-sylvester), và $R$ là kết thức của $\Phi$ và $\Psi$ xem như các dạng. Ma trận phụ hợp của $S$ có các phần tử nguyên và thỏa $\operatorname{adj}(S)S = R \cdot I$. Vậy có các dạng bậc ba hai biến $f_1, g_1, f_2, g_2$ với hệ số nguyên và
$$ f_1\Phi + g_1\Psi = R\,Z^7 , \qquad f_2\Phi + g_2\Psi = R\,X^7 . $$ {#eq:mord-sylvester}
Đặt $X = m$ và $Z = e^2$. Một ước chung $g$ của $\Phi(m, e^2)$ và $\Psi(m, e^2)$ chia hết $Re^{14}$ và $Rm^7$, do đó chia hết $R$, vì $\gcd(m, e) = 1$. Mặt khác, gọi $s(F)$ là tổng các giá trị tuyệt đối của các hệ số của một dạng $F$. Khi đó @eq:mord-sylvester cho
$$ |R|\,H^7 = |R|\max(|m|^7, e^{14}) \leq C\,H^3\max\bigl(|\Phi(m, e^2)|, |\Psi(m, e^2)|\bigr) , $$
với $C = \max(s(f_1) + s(g_1), s(f_2) + s(g_2))$. Chia cho $g \leq |R|$ cho $H(2P) \geq H^4/C$, tức là $h(2P) \geq 4h(P) - \log C$.

Các điểm có $y = 0$ là $O$ và các điểm $T$ cấp 2, tại đó $h(2T) = 0$. Vậy
$$ \kappa = \max\bigl(\log C,\ 4h(T) \text{ for the rational points } T \text{ of order } 2\bigr) $$
dùng được cho mọi $P$.

*Phần (c).* Với $y \neq 0$, cùng phân số đó chặn trên $H(2P)$: $|\Phi(m, e^2)| \leq (1 + 2|b| + 8|c| + |b^2 - 4ac|)H^4$ và $|\Psi(m, e^2)| \leq 4(1 + |a| + |b| + |c|)H^4$. Vậy $\kappa''$ có thể là logarit của hệ số lớn hơn. Với $y = 0$ ta có $h(2P) = 0$.
:::

Vậy phép nhân đôi không thể giản ước nhiều: một nhân tử chung của tử số và mẫu số của $x(2P)$ chia hết số nguyên cố định $R$.

::: example ex:mord-double-three-five (Nhân đôi trên đường cong y^2 = x^3 - 2)
Ở đây $a = b = 0$ và $c = -2$, nên $\Phi = X^4 + 16XZ^3$ và $\Psi = 4X^3Z - 8Z^4$. Với $P = (3, 5)$, $\Phi(3, 1) = 129$ và $\Psi(3, 1) = 100$, nên $2P$ có $x = \tfrac{129}{100}$, như trong @prop:cubc-fermat-tangent. Định thức là $R = 2985984 = 1728^2$, và $\Delta = -1728$ cho đường cong này. Chặn của (c) là $\kappa'' = \log 17$.
:::

Tổng quát, $R = \Delta^2$ cho mô hình @eq:mord-integral, với $\Delta = 16\operatorname{disc}(f)$, nhưng chứng minh chỉ dùng $R \neq 0$. Với $y^2 = x^3 - x$, ta tìm được $R = 4096 = 64^2$.

::: check chk:mord-height-lemmas
1. Dùng @eq:mord-add-x để tìm $x(P + Q)$ trên $y^2 = x^3 - 2$ với $Q = (3, 5)$, như một hàm của $x$ và $y$.
2. Vì sao cần $\Phi(1, 0) = 1$ trong chứng minh rằng $\Phi$ và $\Psi$ không có nhân tử chung?
3. Vì sao $\kappa$ chứa các giá trị $4h(T)$ của các điểm $T$ cấp 2?
:::

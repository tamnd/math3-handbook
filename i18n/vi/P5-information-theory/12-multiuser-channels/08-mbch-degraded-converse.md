---
title: "Các đám mây là kế hoạch tốt nhất"
source: content/P5-information-theory/12-multiuser-channels/08-mbch-degraded-converse.md
source_hash: "ce80b37f"
translator: agent
reviewed_by: ""
---

Để chỉ ra rằng không mã nào hơn được các đám mây, ta phải tìm một chữ cái $U$ trong một mã bất kỳ. Không ai đặt sẵn chữ cái này vào mã. Mẹo ở đây là đọc chữ cái đó từ những gì bên nhận mạnh đã thấy cho đến lúc này.

## Phần đảo

::: theorem thm:mbch-degraded-converse (Miền của một kênh quảng bá suy giảm) {lean="none: chưa có trong Mathlib"}
Miền dung lượng của một kênh quảng bá suy giảm là bao đóng của $\mathcal{D}$. Chính xác hơn, nếu một mã $(n, M_1, M_2)$ có sai số trung bình $e$ và $R_j = \frac1n \log M_j$, thì điểm có các tọa độ $r_j = \max\big( (1 - e) R_j - \frac1n, \, 0 \big)$ thuộc $\mathcal{D}$, đối với kênh suy giảm vật lý.
:::

::: proof
Giả sử kênh là suy giảm vật lý. Các thông điệp độc lập và có phân phối đều.

*Bên nhận mạnh.* Ta có $\log M_1 = H(m_1 \mid m_2)$. Như trong @eq:mbch-fano-one, bất đẳng thức Fano cho $(1 - e) \log M_1 - 1 \le I(m_1; Y^n \mid m_2)$. Đặt
$$ U_i = (m_2, Y^{i-1}) , \qquad i = 1, \ldots, n . $$ {#eq:mbch-auxiliary}
Khi biết $X_i$, cặp $(Y_i, Z_i)$ không phụ thuộc vào các thông điệp và vào các đầu ra trước đó. Vậy $U_i \to X_i \to Y_i \to Z_i$. Quy tắc dây chuyền của thông tin cho
$$ I(m_1; Y^n \mid m_2) = \sum_{i=1}^n I(m_1; Y_i \mid U_i) \le \sum_{i=1}^n I(X_i; Y_i \mid U_i) . $$ {#eq:mbch-strong-sum}
Bước cuối cùng đúng vì $H(Y_i \mid U_i, m_1) \ge H(Y_i \mid U_i, m_1, X_i) = H(Y_i \mid X_i) = H(Y_i \mid U_i, X_i)$.

*Bên nhận yếu.* Bất đẳng thức Fano cho $(1 - e) \log M_2 - 1 \le I(m_2; Z^n)$. Theo quy tắc dây chuyền,
$$ I(m_2; Z^n) = \sum_{i=1}^n I(m_2; Z_i \mid Z^{i-1}) \le \sum_{i=1}^n I(m_2, Z^{i-1}, Y^{i-1}; Z_i) . $$
Theo @eq:mbch-physically, mỗi $Z_l$ được tạo ra từ $Y_l$ với một nhiễu riêng. Vậy khi biết $(m_2, Y^{i-1})$, từ $Z^{i-1}$ không nói thêm gì về $Z_i$, và
$$ (1 - e) \log M_2 - 1 \le \sum_{i=1}^n I(U_i; Z_i) . $$ {#eq:mbch-weak-sum}

*Một chữ cái cho mọi vị trí.* Cho $J$ có phân phối đều trên $\{1, \ldots, n\}$ và độc lập với mọi biến khác. Đặt $U = (J, U_J)$, $X = X_J$, $Y = Y_J$ và $Z = Z_J$. Khi đó $U$ có hữu hạn giá trị, và $U \to X \to Y \to Z$ với kênh $W$. Hai tổng trở thành
$$ \frac1n \sum_{i=1}^n I(X_i; Y_i \mid U_i) = I(X; Y \mid U) , \qquad \frac1n \sum_{i=1}^n I(U_i; Z_i) = I(U_J; Z \mid J) \le I(U; Z) . $$ {#eq:mbch-one-letter}
Vậy $(r_1, r_2)$ thỏa mãn @eq:mbch-degraded-pairs với $U$ này, và thuộc $\mathcal{D}$.

*Miền.* Giả sử $(R_1, R_2)$ đạt được. Cùng với mỗi điểm, $\mathcal{D}$ chứa mọi điểm có các tọa độ nhỏ hơn và $\ge 0$. Vậy ta có thể hạ các tốc độ của các mã xuống $R_1$ và $R_2$, và các điểm của $\mathcal{D}$ mà ta được dần tới $(R_1, R_2)$. Do đó miền là tập con của bao đóng của $\mathcal{D}$. @thm:mbch-degraded-coding cho nửa còn lại, và @prop:mbch-marginals cho khẳng định đối với mọi kênh suy giảm.
:::

Số giá trị của $U$ trong chứng minh này tăng theo $n$. Người ta biết rằng $\min(|\mathcal{X}|, |\mathcal{Y}|, |\mathcal{Z}|) + 1$ giá trị là đủ [@elgamalkim2010]. Ta không chứng minh và không dùng kết quả này. Với các kênh nhị phân đối xứng, bây giờ ta tìm $U$ tốt nhất bằng một cách khác.

## Bổ đề bà Gerber

Bên nhận yếu thấy $Y$ với nhiều nhiễu hơn. Nhiễu làm tăng một entropy $H(Y \mid U)$ lên bao nhiêu? Nếu $U$ là hằng số và $Y$ là một bit có entropy $v$, thì câu trả lời là một công thức. Hàm $h$ tăng từ 0 đến 1 trên $[0, \frac12]$. Gọi $h^{-1}(v) \in [0, \frac12]$ là hàm ngược của hàm này trên đoạn đó. Với $0 \le q \le \frac12$, đặt
$$ f_q(v) = h\big( h^{-1}(v) * q \big) , \qquad 0 \le v \le 1 . $$ {#eq:mbch-gerber-function}
Đây là entropy sau nhiễu $q$. @fig:mbch-gerber cho thấy hàm này với ba giá trị của $q$. Với $U$ tổng quát, ta cần tính lồi của hàm này. Đó là phần chính của **bổ đề bà Gerber**.

::: figure fig:mbch-gerber {fig=p5-mbch-gerber width=0.75}
Entropy $f_q(v)$ của một bit sau khi có nhiễu, theo entropy $v$ của bit đó trước khi có nhiễu, với $q = 0.02$, $q = 0.11$ và $q = 0.25$. Mỗi đường cong bắt đầu tại $h(q)$, kết thúc tại $(1, 1)$ và là đường cong lồi. Đường nét đứt là trường hợp $q = 0$.
:::

::: lemma lem:mbch-gerber (Bổ đề bà Gerber) {lean="none: chưa có trong Mathlib"}
Cho $0 \le q \le \frac12$.

1. Hàm $f_q$ liên tục, lồi và không giảm trên $[0, 1]$.
2. Cho $U$ có hữu hạn giá trị, cho $Y$ là một bit, và cho $Z = Y \oplus B$, trong đó bit $B$ bằng 1 với xác suất $q$ và độc lập với $(U, Y)$. Khi đó
$$ H(Z \mid U) \ge f_q\big( H(Y \mid U) \big) . $$ {#eq:mbch-gerber}
:::

::: proof
*Phần 1.* Hàm $h$ liên tục và tăng ngặt trên $[0, \frac12]$, nên $h^{-1}$ liên tục, và $f_q$ cũng vậy. Với $q = 0$ ta có $f_q(v) = v$, và với $q = \frac12$ ta có $f_q(v) = 1$. Cho $0 < q < \frac12$, đặt $c = 1 - 2q$, và lấy $0 < v < 1$. Đặt $w = h^{-1}(v)$ và $x = 1 - 2w$, nên $0 < x < 1$. Theo @eq:mutu-star, $1 - 2 (w * q) = c x$. Đặt $L(x) = \ln \frac{1 + x}{1 - x}$. Khi đó $h'(w) = \log \frac{1 - w}w = L(x) / \ln 2$, và quy tắc đạo hàm của hàm hợp cho
$$ f_q'(v) = \frac{c \, h'(w * q)}{h'(w)} = \frac{c \, L(c x)}{L(x)} > 0 . $$ {#eq:mbch-gerber-slope}
Nếu $v$ tăng thì $w$ tăng và $x$ giảm. Vậy ta phải chỉ ra rằng $L(cx) / L(x)$ giảm khi $x$ tăng. Vì $L'(x) = \frac2{1 - x^2}$, đạo hàm của lôgarit của thương này là
$$ \frac{c L'(cx)}{L(cx)} - \frac{L'(x)}{L(x)} = \frac1x \Big( \frac1{g(cx)} - \frac1{g(x)} \Big) \qquad \text{với} \quad g(x) = \frac{(1 - x^2) \, L(x)}{2x} . $$ {#eq:mbch-gerber-log}
Chuỗi $\frac12 L(x) = x + \frac{x^3}3 + \frac{x^5}5 + \cdots$ cho
$$ g(x) = (1 - x^2) \Big( 1 + \frac{x^2}3 + \frac{x^4}5 + \cdots \Big) = 1 - \sum_{j=1}^\infty \Big( \frac1{2j - 1} - \frac1{2j + 1} \Big) x^{2j} . $$
Vậy $g$ giảm ngặt trên $(0, 1)$, và $g(cx) > g(x) > 0$. Hiệu trong @eq:mbch-gerber-log là âm. Do đó $f_q'$ tăng, và $f_q$ lồi trên $(0, 1)$ theo @prop:convex-second-derivative. Do tính liên tục, bất đẳng thức của tính lồi cũng đúng tại hai đầu 0 và 1.

*Phần 2.* Khi biết $U = u$, gọi $w_u$ là xác suất để $Y$ bằng 1. Khi đó $Z$ bằng 1 với xác suất $w_u * q$. Nếu $w_u \le \frac12$ thì $H(Z \mid U = u) = h(w_u * q) = f_q(h(w_u))$. Nếu $w_u > \frac12$ thì kết quả này cũng đúng, vì $(1 - w_u) * q = 1 - (w_u * q)$ và $h$ có cùng giá trị tại $s$ và $1 - s$. Trung bình theo $u$ và @prop:jensen-finite cho
$$ H(Z \mid U) = \sum_u p(u) f_q\big( H(Y \mid U = u) \big) \ge f_q\Big( \sum_u p(u) H(Y \mid U = u) \Big) = f_q\big( H(Y \mid U) \big) . $$
:::

Vậy với một entropy $H(Y \mid U)$ cho trước, mức tăng entropy do nhiễu là nhỏ nhất nếu $Y$ có cùng một mức nhiễu với mỗi $u$. Bất đẳng thức công suất entropy @eq:gchn-epi nói một điều tương tự cho nhiễu chuẩn. Ở đó các phân phối chuẩn là tốt nhất, còn ở đây là kênh nhị phân đối xứng.

## Miền của hai kênh nhị phân đối xứng

::: theorem thm:mbch-bsc-broadcast (Hai kênh nhị phân đối xứng) {lean="none: chưa có trong Mathlib"}
Cho các kênh đến $Y$ và $Z$ là các kênh nhị phân đối xứng với các nhiễu $0 \le p_1 < p_2 < \frac12$. Miền dung lượng là tập mọi cặp số $(R_1, R_2)$ với hai số $\ge 0$ sao cho có một $\beta \in [0, \frac12]$ thỏa mãn
$$ R_1 \le h(\beta * p_1) - h(p_1) , \qquad R_2 \le 1 - h(\beta * p_2) . $$ {#eq:mbch-bsc-region}
:::

Kế hoạch gồm bốn ý. Các đám mây của @ex:mbch-bsc-clouds đạt tới mọi cặp này. Với mỗi $U$ khác, ta đo kích thước của đám mây bằng $H(Y \mid U)$, và viết số này là $h(\beta * p_1)$. Sau đó bổ đề bà Gerber chặn dưới $H(Z \mid U)$. Tập các cặp trong định lý là tập đóng, nên việc lấy bao đóng không thêm điểm nào.

::: proof
Gọi $\mathcal{S}$ là tập trong định lý. Theo @ex:mbch-bsc-clouds và @thm:mbch-degraded-coding, tập này là tập con của miền dung lượng.

Bây giờ cho $(r_1, r_2) \in \mathcal{D}$, với một $U$ nào đó. Ta có thể lấy $Z = Y \oplus B$, trong đó $B$ độc lập với $(U, X, Y)$ và bằng 1 với xác suất $q$ của @eq:mbch-extra-noise. Khi đó $H(Y \mid U) \ge H(Y \mid U, X) = h(p_1)$ và $H(Y \mid U) \le 1$. Hàm $\beta \mapsto h(\beta * p_1)$ liên tục trên $[0, \frac12]$ và đi từ $h(p_1)$ đến 1. Theo @thm:intermediate-value, có một $\beta$ với $H(Y \mid U) = h(\beta * p_1)$. Vậy
$$ r_1 \le H(Y \mid U) - H(Y \mid X) = h(\beta * p_1) - h(p_1) . $$
Vì $\beta * p_1 \le \frac12$, số này là giá trị của $h^{-1}$ tại $H(Y \mid U)$. Theo @lem:mbch-gerber, $H(Z \mid U) \ge h\big( (\beta * p_1) * q \big) = h(\beta * p_2)$. Ngoài ra $H(Z) \le 1$, nên $r_2 \le H(Z) - H(Z \mid U) \le 1 - h(\beta * p_2)$. Do đó $\mathcal{D} \subseteq \mathcal{S}$.

Còn phải chỉ ra rằng $\mathcal{S}$ đóng. Giả sử các điểm của $\mathcal{S}$ ứng với các giá trị $\beta_k$ dần tới $(R_1, R_2)$. Một dãy con của các $\beta_k$ dần tới một $\beta \in [0, \frac12]$ nào đó. Mọi hàm trong @eq:mbch-bsc-region đều liên tục, nên $(R_1, R_2)$ thỏa mãn các điều kiện với $\beta$ này. Theo @thm:mbch-degraded-converse, miền là bao đóng của $\mathcal{D}$, và miền này là tập con của $\mathcal{S}$.
:::

@fig:mbch-region so sánh miền này với việc thay phiên nhau. Với $\beta = 0.05$, 0.1, 0.2 và 0.3, bên nhận mạnh được 0.167, 0.298, 0.492 và 0.618. Khi thay phiên nhau, với cùng tốc độ cho bên nhận yếu, bên nhận mạnh được 0.144, 0.269, 0.468 và 0.606.

::: figure fig:mbch-region {fig=p5-mbch-region width=0.8}
Miền dung lượng với các nhiễu 0.05 và 0.2. Đường cong ứng với các đám mây, với $\beta$ đi từ 0 ở đầu phía trên bên trái đến $\frac12$ ở đầu phía dưới bên phải. Đường nét đứt cho thấy việc thay phiên nhau. Các điểm đánh dấu $\beta = 0.05$, 0.1, 0.2 và 0.3.
:::

::: check chk:mbch-degraded-converse
1. Chứng minh của @thm:mbch-degraded-converse dùng tính độc lập của $m_1$ và $m_2$ ở đâu?
2. Vì sao $I(U_i; Z_i)$ không nhỏ hơn $I(m_2; Z_i \mid Z^{i-1})$?
3. Một bit $Y$ có $H(Y \mid U) = 0.469 = h(0.1)$ và đi qua một kênh nhị phân đối xứng với $q = 0.2$. Giá trị nhỏ nhất có thể của $H(Z \mid U)$ là bao nhiêu?
4. Hai cận trong @eq:mbch-bsc-region nói gì khi $p_1 = p_2$?
:::

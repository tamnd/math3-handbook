---
title: "Chứng minh bằng định giá p-adic"
source: content/T4-elliptic-curves/03-torsion/04-tors-proof.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mục này chứng minh @thm:tors-nagell-lutz. Công cụ là định giá $p$-adic, đại lượng đo số lần một số nguyên tố $p$ chia hết tử số hoặc mẫu số của một số hữu tỉ.

## Định giá của số hữu tỉ

T1 định nghĩa $v_p(n)$ cho một số nguyên khác không $n$ (@def:cheb-valuation). Với một số hữu tỉ khác không $r = m/n$, đặt $v_p(r) = v_p(m) - v_p(n)$, giá trị này không phụ thuộc vào cách viết $r$, và đặt $v_p(0) = \infty$. Viết $r = p^i u$, trong đó tử số và mẫu số của $u$ nguyên tố cùng nhau với $p$. Khi đó $i = v_p(r)$, và
$$ v_p(rs) = v_p(r) + v_p(s) , \qquad v_p(r + s) \geq \min(v_p(r), v_p(s)) , $$
với dấu bằng ở quy tắc thứ hai khi $v_p(r) \neq v_p(s)$. Ta viết $r \equiv s \pmod{p^m}$ khi $v_p(r - s) \geq m$. Trong mục này, $p$ cố định và $v = v_p$.

::: lemma lem:tors-denominators (Dạng của các mẫu số)
Cho $E : y^2 = x^3 + ax + b$ với $a, b \in \mathbb{Z}$, và cho $(x, y) \in E(\mathbb{Q})$. Nếu $v(x) < 0$ thì $v(x) = -2j$ và $v(y) = -3j$ với một số nguyên $j \geq 1$. Nếu $v(x) \geq 0$ thì $v(y) \geq 0$.
:::

::: proof
Cho $v(x) = -i < 0$. Khi đó $v(x^3) = -3i$, trong khi $v(ax) \geq -i$ và $v(b) \geq 0$. Vậy $v(x^3 + ax + b) = -3i$, và $2v(y) = -3i$. Do đó $i$ chẵn, $i = 2j$, và $v(y) = -3j$. Nếu $v(x) \geq 0$ thì $v(y^2) = v(x^3 + ax + b) \geq 0$, nên $v(y) \geq 0$.
:::

Vậy một điểm hữu tỉ có $x = m/e^2$ và $y = n/e^3$ ở dạng tối giản, với $e > 0$: bước 1 của kế hoạch. Với $k \geq 1$, đặt
$$ E(p^k) = \{ O \} \cup \{ (x, y) \in E(\mathbb{Q}) : v_p(x) \leq -2k \} . $$ {#eq:tors-filtration-def}
Một điểm của $E(p^j) \setminus E(p^{j+1})$ có $v(x) = -2j$ chính xác; ta gọi $j$ là mức của nó. Các điểm nằm ngoài $E(p)$ có mức 0.

## Định lý về phép lọc

Gần $O$, các tọa độ $x$ và $y$ lớn. Các tọa độ tốt hơn là
$$ t = \frac{x}{y} , \qquad s = \frac{1}{y} . $$
Chia $y^2 = x^3 + ax + b$ cho $y^3$ cho phương trình
$$ s = t^3 + ats^2 + bs^3 . $$ {#eq:tors-ts-curve}
Theo ngôn ngữ xạ ảnh, $t = X/Y$ và $s = Z/Y$, nên bản đồ này chứa mọi điểm có $Y \neq 0$, và $O = [0 : 1 : 0]$ là gốc $(0, 0)$. Điểm $-P$ có tọa độ $(-t, -s)$. Một điểm có mức $j \geq 1$ có $v(t) = j$ và $v(s) = 3j$, và một điểm có mức 0 có $v(s) \leq 0$ hoặc $y = 0$.

::: theorem thm:tors-filtration (Phép lọc theo mẫu số)
Cho $E : y^2 = x^3 + ax + b$ với $a, b \in \mathbb{Z}$ và $4a^3 + 27b^2 \neq 0$, cho $p$ là một số nguyên tố bất kỳ, và cho $k \geq 1$. Đặt $t(P) = x/y$ với $P \in E(p)$, $P \neq O$, và $t(O) = 0$.

1. $E(p^k)$ là một nhóm con của $E(\mathbb{Q})$, và $E(\mathbb{Q}) \supseteq E(p) \supseteq E(p^2) \supseteq \cdots$.
2. Với $P_1, P_2 \in E(p^k)$, $t(P_1 + P_2) \equiv t(P_1) + t(P_2) \pmod{p^{5k}}$.
3. Điểm có cấp hữu hạn duy nhất trong $E(p)$ là $O$.
:::

::: proof
Cho $P_1 = (t_1, s_1)$ và $P_2 = (t_2, s_2)$ nằm trong $E(p^k)$. Nếu một trong hai điểm là $O$, hoặc $P_2 = -P_1$, thì các phần 1 và 2 đúng, vì $t(-P) = -t(P)$. Vậy giả sử không điểm nào là $O$ và $P_2 \neq -P_1$.

Bước 1: đường thẳng. Trừ các phương trình @eq:tors-ts-curve của hai điểm và sắp xếp các số hạng:
$$ (s_1 - s_2)\, U = (t_1 - t_2)\, V , \quad U = 1 - at_1(s_1 + s_2) - b(s_1^2 + s_1s_2 + s_2^2) , \quad V = t_1^2 + t_1t_2 + t_2^2 + as_2^2 . $$
Vì $v(t_i) \geq k$ và $v(s_i) \geq 3k$, các số hạng của $U$ sau số 1 có định giá ít nhất $4k$. Vậy $v(U) = 0$ và $U \neq 0$. Nếu $t_1 = t_2$, điều này cho $s_1 = s_2$ và $P_1 = P_2$.

Đặt $\alpha = V/U$. Nếu $P_1 \neq P_2$ thì $t_1 \neq t_2$ và $\alpha$ là hệ số góc $(s_1 - s_2)/(t_1 - t_2)$ của đường thẳng qua chúng. Nếu $P_1 = P_2$, đạo hàm hàm ẩn của @eq:tors-ts-curve cho hệ số góc tiếp tuyến $(3t_1^2 + as_1^2)/(1 - 2at_1s_1 - 3bs_1^2)$, cũng bằng $V/U$. Trong cả hai trường hợp, $v(\alpha) \geq 2k$. Đường thẳng là $s = \alpha t + \beta$ với $\beta = s_1 - \alpha t_1$, và $v(\beta) \geq 3k$.

Bước 2: điểm thứ ba. Thay $s = \alpha t + \beta$ vào @eq:tors-ts-curve. Ta được một đa thức bậc ba theo $t$ có hai hệ số cao nhất là
$$ (1 + a\alpha^2 + b\alpha^3)\, t^3 + (2a\alpha\beta + 3b\alpha^2\beta)\, t^2 + \cdots = 0 . $$
Hệ số cao nhất có định giá 0, nên nó khác 0. Vậy đường thẳng không có điểm $[X : 0 : Z]$ nào trên $E$, vì một điểm như vậy cần $Z = \alpha X$ và $(1 + a\alpha^2 + b\alpha^3)X^3 = 0$. Cả ba giao điểm đều nằm trong bản đồ, và đa thức bậc ba có các nghiệm $t_1$, $t_2$ và một nghiệm thứ ba $t_3$, tính với bội như trong @def:cubc-multiplicity. Vậy đường thẳng cắt $E$ tại $P_1$, $P_2$ và $P_3 = (t_3, \alpha t_3 + \beta)$, và $P_1 + P_2 + P_3 = O$ theo @exr:glaw-collinear-sum. Tổng các nghiệm là
$$ t_1 + t_2 + t_3 = -\frac{2a\alpha\beta + 3b\alpha^2\beta}{1 + a\alpha^2 + b\alpha^3} , $$
và định giá của nó ít nhất là $v(\alpha\beta) \geq 5k$.

Bước 3: tổng. Vậy $t_3 = -(t_1 + t_2) + w$ với $v(w) \geq 5k$, do đó $v(t_3) \geq k$, và $s_3 = \alpha t_3 + \beta$ có $v(s_3) \geq 3k$. Nếu $s_3 = 0$ thì @eq:tors-ts-curve cho $t_3 = 0$, và $P_3 = O$. Nếu không, $P_3$ có $y = 1/s_3$ với $v(y) < 0$, nên $P_3$ nằm trong $E(p)$, với mức $v(t_3) \geq k$. Trong cả hai trường hợp, $P_3 \in E(p^k)$, và $P_1 + P_2 = -P_3 \in E(p^k)$ với
$$ t(P_1 + P_2) = -t_3 = t_1 + t_2 - w \equiv t_1 + t_2 \pmod{p^{5k}} . $$
Điều này chứng minh phần 2. Cùng với $-P \in E(p^k)$ với $P \in E(p^k)$, nó cũng chứng minh phần 1.

Bước 4: không có điểm xoắn. Cho $P \in E(p)$, $P \neq O$, có cấp hữu hạn $n$, và cho $k$ là mức của nó, nên $v(t(P)) = k$. Theo phần 2 và quy nạp, $t(mP) \equiv m\,t(P) \pmod{p^{5k}}$ với mọi $m \geq 1$.

Nếu $p \nmid n$ thì $0 = t(nP) \equiv n\,t(P)$, nên $v(n\,t(P)) \geq 5k$. Nhưng $v(n\,t(P)) = k < 5k$, mâu thuẫn.

Nếu $p \mid n$ thì $Q = (n/p)P$ có cấp $p$ và nằm trong $E(p)$ theo phần 1. Gọi $k'$ là mức của nó. Khi đó $0 = t(pQ) \equiv p\,t(Q) \pmod{p^{5k'}}$, nên $1 + k' \geq 5k'$. Điều đó không thể xảy ra với $k' \geq 1$.
:::

Chứng minh không bao giờ chia cho 2 hay cho 3, nên nó cũng đúng với $p = 2$ và $p = 3$. Số nguyên tố 2 cần sự cẩn thận này. Với $P$ trong $E(2)$ có mức $k$, phần 2 cho $t(2P) \equiv 2t(P) \pmod{2^{5k}}$, nên $2P$ có mức $k + 1$.

@fig:tors-filtration cho thấy các mức của các bội của $P = (3, 5)$ trên $y^2 = x^3 - 2$. Chẳng hạn, $2P = (129/100, -383/1000)$ có mức 1 tại $p = 2$ và tại $p = 5$.

::: figure fig:tors-filtration {fig=t4-tors-filtration width=0.75}
Mức $k$ của $nP$, với $P = (3, 5)$ trên $y^2 = x^3 - 2$ và $n \leq 12$. Trên: $p = 2$, nơi việc nhân đôi một bội chẵn làm mức tăng 1. Dưới: $p = 5$, nơi mức chỉ tăng tại $10P = 5 \cdot 2P$. Các bội lẻ có mức 0 tại cả hai số nguyên tố.
:::

Quy luật này suy ra từ phần 2. Tại $p = 2$, $t(2Q) \equiv 2t(Q)$ làm định giá của $t$ tăng một, nên $2P$, $4P$, $8P$ có mức 1, 2, 3. Tại $p = 5$, phép nhân đôi giữ nguyên mức, và $t(5Q) \equiv 5t(Q)$ làm mức tăng: $10P = 5(2P)$ có mức 2.

## Chứng minh định lý Nagell-Lutz

::: proof (Chứng minh @thm:tors-nagell-lutz)
Cho $P = (x, y)$ có cấp hữu hạn. Bước 1 là @lem:tors-denominators.

Các bước 2 và 3. Nếu $v_p(x) < 0$ với một số nguyên tố $p$, thì $P \in E(p)$ theo @lem:tors-denominators, và $P \neq O$. Điều này mâu thuẫn với phần 3 của @thm:tors-filtration. Vậy $v_p(x) \geq 0$ với mọi $p$, và $x$ là một số nguyên. Theo bổ đề, $v_p(y) \geq 0$ với mọi $p$, nên $y$ cũng là một số nguyên.

Bước 4. Cho $y \neq 0$. Khi đó $P \neq -P$, nên $2P \neq O$, và $2P$ có cấp hữu hạn. Theo các bước 2 và 3 áp dụng cho $2P$, số $X = x(2P)$ là một số nguyên. Theo @eq:tors-double-x, $x^4 - 2ax^2 - 8bx + a^2 = 4y^2X$. Thay điều này và $x^3 + ax + b = y^2$ vào @eq:tors-identity:
$$ D = y^2 \left( 4X(3x^2 + 4a) - (3x^3 - 5ax - 27b) \right) . $$
Biểu thức trong ngoặc là một số nguyên, nên $y^2 \mid D$.
:::

::: check chk:tors-proof
1. $v_2(3/40)$ và $v_5(3/40)$ bằng bao nhiêu?
2. Điểm $2P = (129/100, -383/1000)$ của $y^2 = x^3 - 2$ nằm trong $E(p)$ với những số nguyên tố $p$ nào?
3. Trong Bước 4 của chứng minh @thm:tors-filtration, vì sao một điểm cấp $p$ cho $1 + k' \geq 5k'$?
:::

---
title: "Định lý mở rộng Whitney"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/05-lipf-whitney.md
source_hash: "965c5bd0"
translator: agent
reviewed_by: ""
---

Bây giờ ta muốn mở rộng có đạo hàm liên tục. Bạn biết $f$ trên một tập đóng $F \subset \mathbb{R}^n$, và tại mỗi điểm của $F$ bạn biết đạo hàm phải là gì. Nếu dữ liệu đến từ một hàm lớp $C^1$, chúng thỏa mãn điều kiện nào? Điều kiện đó có đủ không?

Ta cắt tập mở $\mathbb{R}^n \setminus F$ thành các hình lập phương nhỏ dần khi tới gần $F$. Trên mỗi hình lập phương, ta dùng dữ liệu của một điểm của $F$ không ở quá xa, rồi ta dán chúng lại.

## Các hình lập phương nhỏ dần khi tới gần biên

Một hình lập phương nhị phân đóng là một tập $2^{-j}(m + [0, 1]^n)$ với $j \in \mathbb{Z}$ và $m \in \mathbb{Z}^n$. Cạnh của nó là $2^{-j}$, và đường kính của nó là $\sqrt n \, 2^{-j}$. Nếu hai hình lập phương như vậy có một điểm trong chung, thì hình này chứa hình kia. Với một hình lập phương $Q$, cho $Q^*$ là hình lập phương có cùng tâm và có cạnh gấp $\frac54$ lần.

::: lemma lem:lipf-whitney-cubes (Một phép phủ bằng các hình lập phương có kích thước thích hợp)
Cho $U \subset \mathbb{R}^n$ là một tập mở, $\varnothing \ne U \ne \mathbb{R}^n$, và $F = \mathbb{R}^n \setminus U$. Cho $d(Q, F)$ là khoảng cách nhỏ nhất từ một điểm của $Q$ đến $F$. Cho $\mathcal{W}$ là họ các hình lập phương tối đại trong số các hình lập phương nhị phân đóng $Q$ thỏa mãn
$$ \operatorname{diam} Q \le d(Q, F) . $$ {#eq:lipf-whitney-size}

1. Các hình lập phương của $\mathcal{W}$ có phần trong rời nhau, hợp của chúng là $U$, và $d(Q, F) < 4 \operatorname{diam} Q$.
2. Nếu hai hình lập phương của $\mathcal{W}$ có một điểm chung, thì tỉ số hai cạnh của chúng nằm giữa $\frac14$ và $4$.
3. Với $Q \in \mathcal{W}$ và $x \in Q^*$ ta có $\frac78 \operatorname{diam} Q \le d(x, F) \le \frac{41}{8} \operatorname{diam} Q$. Nói riêng, $Q^* \subset U$. Nếu $p_Q$ là một điểm của $F$ gần $Q$ nhất, thì $|x - p_Q| \le 6 \, d(x, F)$.
4. Mỗi điểm của $U$ nằm trong không quá $3 \cdot 2^n$ hình lập phương $Q^*$, $Q \in \mathcal{W}$.
:::

::: proof
*Phần 1.* Cho $x \in U$. Một hình lập phương nhị phân $Q$ chứa $x$ và có $\operatorname{diam} Q \le \frac12 d(x, F)$ thỏa mãn $d(Q, F) \ge d(x, F) - \operatorname{diam} Q \ge \operatorname{diam} Q$. Vậy $x$ nằm trong một hình lập phương thỏa mãn @eq:lipf-whitney-size. Các hình lập phương nhị phân chứa $Q$ tạo thành một xích, và những hình thỏa mãn @eq:lipf-whitney-size có đường kính không quá $d(x, F)$. Vậy một hình trong số đó là tối đại. Hợp của các hình lập phương tối đại là $U$, vì mọi hình lập phương thỏa mãn @eq:lipf-whitney-size đều nằm trong $U$. Hai hình lập phương tối đại không chứa nhau, nên phần trong của chúng rời nhau.

Cho $Q \in \mathcal{W}$, và cho $P$ là hình lập phương nhị phân có cạnh gấp đôi và chứa $Q$. Nó không thỏa mãn @eq:lipf-whitney-size, nên $d(P, F) < \operatorname{diam} P$. Do đó $d(Q, F) \le \operatorname{diam} P + d(P, F) < 2 \operatorname{diam} P = 4 \operatorname{diam} Q$.

*Phần 2.* Với $x \in Q$ ta có
$$ \operatorname{diam} Q \le d(Q, F) \le d(x, F) \le \operatorname{diam} Q + d(Q, F) < 5 \operatorname{diam} Q . $$ {#eq:lipf-whitney-distance}
Nếu $x$ cũng thuộc $Q'$, thì $\operatorname{diam} Q' \le d(x, F) < 5 \operatorname{diam} Q$. Tỉ số của các cạnh là một lũy thừa của $2$ và nhỏ hơn $5$, nên nó không quá $4$. Điều tương tự đúng khi đổi chỗ $Q$ và $Q'$.

*Phần 3.* Một điểm $x \in Q^*$ cách một điểm $y \in Q$ nào đó một khoảng không quá $\frac18 \operatorname{diam} Q$, vì theo mỗi tọa độ, $Q^*$ rộng hơn $Q$ một đoạn bằng $\frac18$ cạnh ở mỗi đầu. Bây giờ @eq:lipf-whitney-distance đối với $y$ cho các cận của $d(x, F)$, với $1 - \frac18 = \frac78$ và $5 + \frac18 = \frac{41}{8}$. Cuối cùng, ta có
$$ |x - p_Q| \le \tfrac18 \operatorname{diam} Q + \operatorname{diam} Q + d(Q, F) \le \tfrac{41}{8} \operatorname{diam} Q \le \tfrac{41}{7} \, d(x, F) . $$

*Phần 4.* Cho $x \in Q^*$. Theo phần 3, đường kính của $Q$ nằm giữa $\frac{8}{41} d(x, F)$ và $\frac87 d(x, F)$. Tỉ số của hai số này là $\frac{41}{7} < 8$, nên có không quá ba kích thước nhị phân. Với một kích thước $s$, mỗi tọa độ của $x$ chia cho $s$ nằm trong đoạn $[m - \frac18, \, m + \frac98]$ với một số nguyên $m$. Vậy có không quá hai cách chọn $m$ cho mỗi tọa độ, nên có không quá $2^n$ hình lập phương.
:::

Các hình lập phương của $\mathcal{W}$ là **các hình lập phương Whitney** của $U$. Có hai điều quan trọng. Kích thước của một hình lập phương so sánh được với khoảng cách từ nó đến $F$. Và tại mỗi điểm chỉ có không quá một số cố định các hình lập phương phóng to gặp nhau.

::: example ex:lipf-point-cubes (Phần bù của một điểm trong mặt phẳng)
Cho $F = \{0\} \subset \mathbb{R}^2$. Các hình vuông cạnh $1$ trong góc phần tư thứ nhất là $[m, m + 1] \times [l, l + 1]$ với các số nguyên $m, l \ge 0$. Khoảng cách từ $0$ là $\sqrt{m^2 + l^2}$, nên @eq:lipf-whitney-size nói rằng $m^2 + l^2 \ge 2$. Một hình vuông là tối đại nếu hình vuông cạnh $2$ bao quanh nó không thỏa mãn điều kiện này. Các hình vuông cạnh $2$ không thỏa mãn là ba hình vuông gần $0$ nhất, với các chỉ số $(0, 0)$, $(1, 0)$ và $(0, 1)$. Chúng gồm $12$ hình vuông cạnh $1$, và ba trong số đó cũng không thỏa mãn. Vậy còn lại $9$ hình vuông trong góc phần tư này và $36$ hình trong mặt phẳng.

Bức tranh không thay đổi nếu ta nhân tất cả với $2$. Vậy có $36$ hình vuông với mỗi cạnh $2^{-j}$, $j \in \mathbb{Z}$. @fig:lipf-whitney-cubes cho thấy chúng, và các hình vuông quanh một hình tròn.
:::

::: figure fig:lipf-whitney-cubes {fig=n20-lipf-whitney-cubes width=0.95}
Các hình lập phương Whitney trong mặt phẳng. (a) Với phần bù của một điểm: các hình vuông cạnh $1$, $\frac12$, $\frac14$, v.v.; $36$ hình vuông cạnh $\frac12$ được tô bóng. (b) Với phần bù của một hình tròn đóng (màu xám), cho đến cạnh $\frac{1}{32}$. Các hình vuông nhỏ dần khi tới gần hình tròn.
:::

Từ các hình lập phương, ta có các hàm trơn trong $U$ và có tổng bằng $1$. Cho $\psi \ge 0$ là một hàm trơn trên $\mathbb{R}^n$ với $\psi = 1$ trên $[-\frac12, \frac12]^n$ và $\psi = 0$ ở ngoài $[-\frac58, \frac58]^n$. Với $Q \in \mathcal{W}$ có tâm $c$ và cạnh $s$, đặt $\psi_Q(x) = \psi \big( \frac{x - c}{s} \big)$, và đặt
$$ \varphi_Q = \frac{\psi_Q}{\sum_{Q' \in \mathcal{W}} \psi_{Q'}} . $$ {#eq:lipf-whitney-partition}

::: lemma lem:lipf-partition (Một phân hoạch đơn vị)
Các hàm $\varphi_Q$ trơn trên $U$ và bằng không ở ngoài $Q^*$, với $0 \le \varphi_Q \le 1$ và $\sum_Q \varphi_Q = 1$ trên $U$. Với mỗi đa chỉ số $\alpha$ có một hằng số $C$ chỉ phụ thuộc vào $n$ và $\alpha$ sao cho
$$ |\partial^\alpha \varphi_Q(x)| \le C \, d(x, F)^{-|\alpha|} \qquad \text{với mọi } x \in U \text{ và } Q \in \mathcal{W} . $$ {#eq:lipf-partition-bound}
:::

::: proof
Cho $x_0 \in U$ và $\delta = d(x_0, F)$. Nếu $Q^*$ giao hình cầu $B(x_0, \frac\delta2)$, thì theo phần 3 của bổ đề trước, cạnh của $Q$ nằm giữa hai số dương phụ thuộc vào $\delta$ và $n$. Chỉ có hữu hạn hình lập phương nhị phân có các kích thước này nằm gần $x_0$. Vậy tổng trong @eq:lipf-whitney-partition là một tổng hữu hạn ở gần $x_0$, và nó trơn. Nó không nhỏ hơn $1$, vì $x_0$ nằm trong một hình $Q$ nào đó, và không vượt quá một hằng số phụ thuộc vào $n$.

Trên $Q^*$ ta có $|\partial^\alpha \psi_Q| \le C s^{-|\alpha|}$, và $\frac1s \le \frac{C}{d(x, F)}$ theo phần 3. Theo phần 4, tổng thỏa mãn cùng các cận đó với một hằng số khác. Quy tắc lấy đạo hàm của một thương cho @eq:lipf-partition-bound.
:::

## Định lý

Với $a \in F$, cho $L(a)$ là một vectơ trong $\mathbb{R}^n$, ứng viên cho gradient tại $a$. Đặt $P_a(x) = f(a) + L(a) \cdot (x - a)$ với $x \in \mathbb{R}^n$.

::: theorem thm:lipf-whitney (Định lý Whitney cho C^1)
Cho $F \subseteq \mathbb{R}^n$ là một tập đóng khác rỗng, và cho $f \colon F \to \mathbb{R}$ và $L \colon F \to \mathbb{R}^n$ liên tục. Với một tập compact $K \subseteq F$ và $t > 0$, đặt
$$ \rho_K(t) = \sup \Big\{ \frac{|f(b) - f(a) - L(a) \cdot (b - a)|}{|b - a|} : a, b \in K , \; 0 < |b - a| \le t \Big\} , $$ {#eq:lipf-whitney-condition}
với $\rho_K(t) = 0$ nếu không có cặp nào như vậy. Có một hàm $g \in C^1(\mathbb{R}^n)$ với $g = f$ và $\nabla g = L$ trên $F$ khi và chỉ khi $\rho_K(t) \to 0$ khi $t \to 0$, cho mọi tập compact $K \subseteq F$.
:::

Đây là **định lý mở rộng Whitney** cho đạo hàm cấp một. Với các ánh xạ vào $\mathbb{R}^N$, hãy áp dụng nó cho từng tọa độ.

::: proof
*Điều kiện là cần.* Cho $g$ như trong định lý, cho $K \subseteq F$ compact, và cho $H$ là một hình cầu đóng chứa $K$. Với $a, b \in K$ ta có $g(b) - g(a) - \nabla g(a) \cdot (b - a) = \int_0^1 \big( \nabla g(a + t(b - a)) - \nabla g(a) \big) \cdot (b - a) \, dt$. Vì $\nabla g$ liên tục đều trên $H$, tích phân không vượt quá $|b - a|$ nhân với một đại lượng tiến tới $0$ cùng với $|b - a|$.

*Cách dựng.* Nếu $F = \mathbb{R}^n$, điều kiện nói rằng $f$ khả vi với gradient liên tục $L$, và $g = f$. Trong trường hợp còn lại, cho $U = \mathbb{R}^n \setminus F$, với các hình lập phương $Q \in \mathcal{W}$, các điểm $p_Q \in F$ và các hàm $\varphi_Q$ ở trên. Đặt $g = f$ trên $F$ và
$$ g(x) = \sum_{Q \in \mathcal{W}} \varphi_Q(x) \, P_{p_Q}(x) , \qquad x \in U . $$ {#eq:lipf-whitney-extension}
Khi đó $g$ trơn trên $U$. Ta phải nghiên cứu $g$ ở gần một điểm $a \in F$. Đặt $K = F \cap \overline{B}(a, 7)$. Cho $\omega(t)$ là số lớn hơn trong hai số $\rho_K(t)$ và cận trên đúng của $|L(b) - L(c)|$ trên các $b, c \in K$ có $|b - c| \le t$. Hàm $\omega$ không giảm, và $\omega(t) \to 0$ khi $t \to 0$, vì $L$ liên tục đều trên $K$.

*Bước 1: hai đa thức gần nhau.* Với $b, c \in K$ và $x \in \mathbb{R}^n$ ta có $P_b(x) - P_c(x) = \big( f(b) - f(c) - L(c) \cdot (b - c) \big) + \big( L(b) - L(c) \big) \cdot (x - b)$, và do đó
$$ |P_b(x) - P_c(x)| \le \omega(|b - c|) \, \big( |b - c| + |x - b| \big) . $$ {#eq:lipf-whitney-polynomials}

*Bước 2: $g$ khả vi tại $a$ với gradient $L(a)$.* Cho $x \in U$ có $|x - a| \le 1$, và giả sử $\varphi_Q(x) \ne 0$. Khi đó $x \in Q^*$, và $|x - p_Q| \le 6 \, d(x, F) \le 6|x - a|$. Vậy $|p_Q - a| \le 7|x - a| \le 7$, và $p_Q \in K$. Theo @eq:lipf-whitney-polynomials với $b = p_Q$ và $c = a$, ta có
$$ |P_{p_Q}(x) - P_a(x)| \le 13 \, \omega(7|x - a|) \, |x - a| . $$
Vì $\sum_Q \varphi_Q(x) = 1$, lấy trung bình của các bất đẳng thức này ta được
$$ |g(x) - P_a(x)| \le 13 \, \omega(7|x - a|) \, |x - a| . $$ {#eq:lipf-whitney-value}
Với $x \in F$ có $|x - a| \le 1$, điều này cũng đúng, theo định nghĩa của $\rho_K$. Vậy $g$ khả vi tại $a$ với $\nabla g(a) = L(a)$.

*Bước 3: $\nabla g$ liên tục tại $a$.* Với $x \in F$ gần $a$ ta có $|\nabla g(x) - L(a)| = |L(x) - L(a)| \le \omega(|x - a|)$. Cho $x \in U$ có $|x - a| \le 1$, và cho $b \in F$ là một điểm gần $x$ nhất. Khi đó $|x - b| = d(x, F) \le |x - a|$ và $|b - a| \le 2|x - a|$, nên $b \in K$. Vì $\sum_Q \nabla \varphi_Q(x) = 0$, ta có thể trừ đi $P_b(x)$ trong tổng thứ hai:
$$ \nabla g(x) = \sum_Q \varphi_Q(x) \, L(p_Q) + \sum_Q \big( P_{p_Q}(x) - P_b(x) \big) \nabla \varphi_Q(x) . $$ {#eq:lipf-whitney-gradient}
Trong tổng thứ nhất, $|L(p_Q) - L(a)| \le \omega(7|x - a|)$. Trong tổng thứ hai, $|p_Q - b| \le 7 \, d(x, F)$, nên @eq:lipf-whitney-polynomials cho $|P_{p_Q}(x) - P_b(x)| \le 13 \, \omega(7|x - a|) \, d(x, F)$. Theo @eq:lipf-partition-bound, $|\nabla \varphi_Q(x)| \le \frac{C}{d(x, F)}$. Hai lũy thừa của khoảng cách triệt tiêu nhau, và không quá $3 \cdot 2^n$ hạng tử khác $0$. Vậy
$$ |\nabla g(x) - L(a)| \le C' \, \omega(7|x - a|) $$
với một hằng số $C'$ chỉ phụ thuộc vào $n$. Vế phải tiến tới $0$ khi $x \to a$.

Vậy $\nabla g$ tồn tại ở mọi nơi và liên tục trên $F$ và trên tập mở $U$.
:::

Trong Bước 3, kích thước của các hình lập phương là điều then chốt: đạo hàm của $\varphi_Q$ có độ lớn cỡ $\frac{1}{d(x, F)}$, và hiệu của các đa thức nhỏ hơn $d(x, F)$.

## Điều kiện này nói gì

::: example ex:lipf-cantor (Một hàm tăng ngặt có đạo hàm bằng không)
Cho $F \subset [0, 1]$ là [[cantor-set|tập Cantor]], tập các số $\sum_j a_j 3^{-j}$ với các chữ số $a_j \in \{0, 2\}$. Đặt
$$ f \Big( \sum_{j=1}^{\infty} a_j 3^{-j} \Big) = \sum_{j=1}^{\infty} a_j 9^{-j} , \qquad L = 0 . $$
Cho $x \ne y$ trong $F$, và cho $k$ là chỉ số đầu tiên mà tại đó các chữ số của chúng khác nhau. Khi đó $|x - y| \ge 2 \cdot 3^{-k} - \sum_{j > k} 2 \cdot 3^{-j} = 3^{-k}$, và
$$ |f(x) - f(y)| \le \sum_{j \ge k} 2 \cdot 9^{-j} = \tfrac94 \cdot 9^{-k} \le \tfrac94 |x - y|^2 . $$ {#eq:lipf-cantor}
Vậy $\rho_F(t) \le \frac94 t$, và điều kiện Whitney đúng với đạo hàm $0$. Có một hàm $g \in C^1(\mathbb{R})$ với $g = f$ và $g' = 0$ trên $F$.

Nhưng $f$ không là hằng trên bất kỳ phần nào của $F$ có ít nhất hai điểm. Nếu $x < y$, thì chữ số của $y$ tại chỉ số $k$ là $2$ và chữ số của $x$ là $0$, và $f(y) - f(x) \ge 2 \cdot 9^{-k} - \sum_{j > k} 2 \cdot 9^{-j} = \tfrac74 \cdot 9^{-k} > 0$. Vậy $g(0) = 0$ và $g(1) = \frac14$, mặc dù $g' = 0$ trên $F$.
:::

Phần dư phải nhỏ với mọi cặp điểm gần nhau. Chỉ có $\frac{f(b) - f(a) - L(a) \cdot (b - a)}{|b - a|} \to 0$ khi $b \to a$ tại mỗi điểm cố định $a \in F$ là không đủ. @exr:lipf-sequence cho thấy sự khác biệt trên một dãy điểm.

::: check chk:lipf-whitney
1. Các hình lập phương Whitney của nửa đường thẳng $(0, \infty) \subset \mathbb{R}$ là những hình nào?
2. Chứng minh của @thm:lipf-whitney dùng ở đâu điều kiện giá của các hàm $\varphi_Q$ nằm trong các hình lập phương $Q^*$?
3. Cho $F$ là một tập hữu hạn. Dữ liệu $f$ và $L$ nào thỏa mãn điều kiện?
:::

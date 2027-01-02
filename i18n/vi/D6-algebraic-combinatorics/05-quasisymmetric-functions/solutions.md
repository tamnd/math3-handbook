---
title: "Lời giải"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/solutions.md
source_hash: "7bb09d65"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qsym-opening
1. Các cách điền $(a, b, c)$ có tổng $3$ là $(0, 0, 3)$, $(0, 1, 2)$ và $(1, 1, 1)$ với $b \le c$, và $(0, 2, 1)$ và $(0, 3, 0)$ với $c < b$. Điều này khớp với các số đếm $3$ và $2$ cho $n = 3$.
2. Chuỗi $1/((1 - q)(1 - q^2)(1 - q^3))$ bắt đầu bằng $1, 1, 2, 3, 4$. Nhân với $1 + q$ để được $1, 2, 3, 5, 7$.
3. Các cách điền tạo thành xích $a \le b \le c$, nên hàm sinh là $1/((1 - q)(1 - q^2)(1 - q^3))$.
:::

::: answer chk:qsym-ring
1. $m_{31} = M_{31} + M_{13}$ và $m_{22} = M_{22}$.
2. Các hợp thành $\beta$ với $2 \in D(\beta)$ là $(2, 2)$, $(1, 1, 2)$, $(2, 1, 1)$ và $(1, 1, 1, 1)$. Vậy $F_{22} = M_{22} + M_{112} + M_{211} + M_{1111}$.
3. Với một chỗ, $\rho(1) = \tau(1) = 1$ cho $(2)$. Với hai chỗ, $\rho(1) = 1, \tau(1) = 2$ và $\rho(1) = 2, \tau(1) = 1$ cho $(1, 1)$ hai lần. Vậy $M_1 M_1 = M_2 + 2 M_{11}$.
:::

::: answer chk:qsym-p-partitions
1. Từ là $231$ với tập điểm giảm $\{2\}$, nên $K_{P, \theta} = F_{3, \{2\}}$.
2. Cả hai thứ tự đều là mở rộng tuyến tính, nên $\mathcal{L}(P, \theta) = \{12, 21\}$ và $h_1^2 = F_{2, \varnothing} + F_{2, \{1\}}$.
3. Sắp xếp theo giá trị: $a, c, b$. Điều này cho $w = 321$ và $i = (2, 3, 5)$. Các bước là ngặt tại $\operatorname{Des}(w) = \{1, 2\}$.
:::

::: answer chk:qsym-shuffle
1. Các cách trộn là $123$, $132$ và $312$, với các tập điểm giảm $\varnothing$, $\{2\}$ và $\{1\}$. Vậy $F_{2, \varnothing} F_{1, \varnothing} = F_{3, \varnothing} + F_{3, \{2\}} + F_{3, \{1\}}$.
2. $F_{11} = F_{2, \{1\}}$ và $F_1 = F_{1, \varnothing}$, nên $F_{11} F_1 = F_{12} + F_{21} + F_{111}$.
3. Các cách trộn là $2143$, $2413$, $2431$, $4213$, $4231$ và $4321$. Các tập điểm giảm của chúng là $\{1, 3\}$, $\{2\}$, $\{2, 3\}$, $\{1, 2\}$, $\{1, 3\}$ và $\{1, 2, 3\}$. Tập $\{1, 3\}$ xuất hiện hai lần.
:::

::: answer chk:qsym-schur
1. Các bảng Young $1\,2\,3 \mid 4$, $1\,2\,4 \mid 3$ và $1\,3\,4 \mid 2$ có các tập điểm giảm $\{3\}$, $\{2\}$ và $\{1\}$. Vậy $s_{31} = F_{31} + F_{22} + F_{13}$.
2. Hai số $1$ nhận $1, 2$. Các số $2$ trong các ô $(2, 1)$ và $(1, 3)$ nhận $3, 4$ theo thứ tự từ trái sang phải, và số $3$ nhận $5$. Kết quả $1\,2\,4 \mid 3\,5$ có tập điểm giảm $\{2, 4\}$.
3. $D((2, 2)) = \{2\}$, và chỉ có $1\,2\,4 \mid 3$ có tập điểm giảm nằm trong $\{2\}$. Vậy $K_{31, (2, 2)} = 1$.
:::

::: answer chk:qsym-major-index
1. $e_n = F_{n, \{1, \dots, n - 1\}}$ cho $q^{\binom{n}{2}}/(q)_n$, và $h_n = F_{n, \varnothing}$ cho $1/(q)_n$.
2. Các bảng Young $1\,2 \mid 3\,4$ và $1\,3 \mid 2\,4$ có $\operatorname{maj} = 2$ và $4$. Các độ dài móc là $3, 2, 2, 1$ và $n(\lambda) = 2$, nên @eq:qsym-major-hook cho $q^2 [4]/[2] = q^2 + q^4$.
3. Các từ $312$ và $321$ có $\operatorname{comaj} = 2$ và $3$. Vậy tổng là $(q^2 + q^3)/(q)_3$.
:::

::: answer chk:qsym-ribbons
1. Hàng trên có ba ô và hàng dưới có một ô, nằm dưới ô đầu tiên. Đây là hình dạng $(3, 1)$ với $\mu = \varnothing$.
2. Cả hai tổng đều chạy qua chính $\alpha$ và $(3)$. Vậy $r_{12} = r_{21} = h_{21} - h_3$.
3. Chỉ có $1\,2 \mid 3$ có tập điểm giảm $\{2\}$, nên $r_{21} = s_{21}$.
:::

::: answer chk:qsym-chromatic
1. $X_G = 2 m_{11} = 2 e_2$. Phần 1 cho $p_{11} - p_2$. Mỗi định hướng trong hai định hướng là một xích với một cách gán nhãn ngặt, nên $X_G = 2 F_{2, \{1\}}$.
2. Sáu trong tám định hướng là không chu trình, và mỗi định hướng đó là một xích. Mỗi định hướng cho $F_{3, \{1, 2\}} = e_3$, nên $X_G = 6 e_3$.
3. Có. Lấy $a <_P c$ và một phần tử thứ ba $b$ không so sánh được với cả hai. Khi đó $\operatorname{inc}(P)$ có các cạnh $ab$ và $bc$. Một tập sắp thứ tự có ba phần tử thì không chứa $(\mathbf{3} + \mathbf{1})$.
:::

## Bài tập

::: solution exr:qsym-f-in-m
Theo phần 2 của @prop:qsym-bases, $F_{21} = M_{21} + M_{111}$ và $F_{12} = M_{12} + M_{111}$. Theo phần 3, $M_{21} = F_{21} - F_{111}$.
:::

::: solution exr:qsym-m1-m11
Với hai chỗ, $\tau$ là ánh xạ đồng nhất và $\rho(1) \in \{1, 2\}$. Điều này cho $(2, 1)$ và $(1, 2)$. Với ba chỗ, $\rho(1)$ là một chỗ bất kỳ trong ba chỗ, và $\tau$ nhận hai chỗ còn lại. Điều này cho $(1, 1, 1)$ ba lần. Vậy

$$ M_1 M_{11} = M_{21} + M_{12} + 3 M_{111} = F_{21} + F_{12} + F_{111} , $$

theo phần 3 của @prop:qsym-bases. Để kiểm tra, lấy $u = 3$ và $v = 21$. Các cách trộn $321$, $231$ và $213$ có các tập điểm giảm $\{1, 2\}$, $\{2\}$ và $\{1\}$, và chúng cho cùng một tổng.
:::

::: solution exr:qsym-not-symmetric
$M_{12} = \sum_{i < j} x_i x_j^2$ chứa $x_1 x_2^2$ nhưng không chứa $x_1^2 x_2$. Phép đổi chỗ $x_1$ và $x_2$ biến đơn thức này thành đơn thức kia, nên $M_{12}$ không đối xứng. Tổng $M_{12} + M_{21}$ chứa mỗi $x_i x_j^2$ với $i \ne j$ đúng một lần, nên tổng này là $m_{21}$.
:::

::: solution exr:qsym-descents-221
Năm bảng Young và các tập điểm giảm của chúng là

$$ \begin{aligned} & 1\,2 \mid 3\,4 \mid 5 : \{2, 4\} , \quad 1\,2 \mid 3\,5 \mid 4 : \{2, 3\} , \quad 1\,3 \mid 2\,4 \mid 5 : \{1, 3, 4\} , \\ & 1\,3 \mid 2\,5 \mid 4 : \{1, 3\} , \quad 1\,4 \mid 2\,5 \mid 3 : \{1, 2, 4\} . \end{aligned} $$

Vậy $s_{221} = F_{212} + F_{221} + F_{1211} + F_{122} + F_{1121}$. Ở đây $D((2, 2, 1)) = \{2, 4\}$, và chỉ có bảng Young thứ nhất có tập điểm giảm nằm trong $\{2, 4\}$. Vậy $K_{221, 221} = 1$. Gói xác nhận khai triển này.
:::

::: solution exr:qsym-ribbon-121
$D(121) = \{1, 3\}$. Các hợp thành $\beta$ với $D(\beta) \subseteq \{1, 3\}$ là $(1, 2, 1)$, $(1, 3)$, $(3, 1)$ và $(4)$. Phần 2 của @prop:qsym-ribbon cho

$$ r_{121} = h_{121} - h_{13} - h_{31} + h_4 = h_{211} - 2 h_{31} + h_4 . $$

Hệ số của $x_1 x_2 x_3 x_4$ trong $h_\mu$ là $4!/(\mu_1! \mu_2! \cdots)$. Điều này cho $12 - 2 \cdot 4 + 1 = 5$. Theo phần 5, có năm hoán vị, đó là $2143$, $3142$, $3241$, $4132$ và $4231$.
:::

::: solution exr:qsym-chain-antichain
Một xích có một mở rộng tuyến tính. Từ của nó liệt kê các nhãn từ dưới lên, và $K_{P, \theta} = F_{n, \operatorname{Des}(w)}$, như trong @sec:qsym-p-partitions. Một phản xích không có quan hệ nào. Vậy mọi thứ tự đều là mở rộng tuyến tính, và $\mathcal{L}(P, \theta) = S_n$. Mọi ánh xạ $P \to \{1, 2, \dots\}$ đều là một P-phân hoạch, nên $K_{P, \theta} = (x_1 + x_2 + \cdots)^n = h_1^n$. Điều này lại cho @eq:qsym-h1n.
:::

::: solution exr:qsym-square
Gọi các đỉnh là $1, 2, 3, 4$ theo vòng quanh chu trình. Một màu chỉ có thể xuất hiện trên một cặp đối diện $\{1, 3\}$ hoặc $\{2, 4\}$. Đếm các cách tô màu có một trọng số cho trước. Với $m_{1111}$, có $24$ cách. Với $m_{211}$, chọn cặp cho màu $1$ theo $2$ cách và đặt $2, 3$ theo $2$ cách, nên có $4$ cách. Với $m_{22}$, có $2$ cách, và với $m_{31}$ và $m_4$ thì không có cách nào. Ta có $e_{22} = m_{22} + 2 m_{211} + 6 m_{1111}$ và $e_4 = m_{1111}$. Vậy

$$ X_G = 24 m_{1111} + 4 m_{211} + 2 m_{22} = 2 e_{22} + 12 e_4 . $$

Gói xác nhận kết quả này. Hệ số của $m_{1111}$ là $24 = 4!$, như phần 3 khẳng định.
:::

::: solution exr:qsym-chromatic-polynomial
Đơn thức $\prod_v x_{\kappa(v)}$ trở thành $1$ nếu mọi màu đều không quá $m$, và trở thành $0$ trong trường hợp còn lại. Chỉ có hữu hạn đơn thức theo $x_1, \dots, x_m$ có bậc $n$, nên tổng là hữu hạn. Do đó giá trị này đếm các cách tô màu đúng bằng các màu $1, \dots, m$. Cùng phép thay thế đó biến $p_k$ thành $m$, nên $p_\lambda$ đi đến $m^{\ell(\lambda)}$. Theo @eq:qsym-chromatic-p, số đếm là $\sum_{S \subseteq E} (-1)^{\lvert S \rvert} m^{\ell(\lambda(S))}$, một đa thức theo $m$. Đây là đa thức sắc độ của $G$. Với đường đi, $X_G = e_{21} + 3 e_3$, và $e_k$ đi đến $\binom{m}{k}$. Vậy số đếm là $m \binom{m}{2} + 3 \binom{m}{3} = m (m - 1)^2$.
:::

::: solution exr:qsym-disjoint-union
Một ánh xạ trên hợp là một cách tô màu đúng khi và chỉ khi hai thu hẹp của nó là các cách tô màu đúng. Ngược lại, hai cách tô màu đúng của $G$ và $H$ cho một cách tô màu đúng của $G \sqcup H$. Đơn thức của cặp là tích của hai đơn thức. Vậy $X_{G \sqcup H} = X_G X_H$. Chẳng hạn, hai cạnh rời nhau cho $(2 e_2)^2 = 4 e_{22}$.
:::

::: solution exr:qsym-hooks
Số $1$ nằm trong ô $(1, 1)$. Một bảng Young chuẩn có hình dạng móc được xác định bởi tập $S \subseteq \{2, \dots, n\}$ gồm $b$ số nằm dưới ô này. Mỗi tập như vậy đều có thể xảy ra, vì chỉ cần cột và hàng thứ nhất tăng. Nếu $j + 1 \in S$, thì $j$ nằm trong một hàng cao hơn, vì $j$ nằm trong hàng thứ nhất hoặc nằm cao hơn trong cột. Nếu $j + 1 \notin S$, thì $j + 1$ nằm trong hàng thứ nhất. Vậy $\operatorname{Des}(T) = \{s - 1 : s \in S\}$. Tập này chạy đúng một lần qua mọi tập con $B$ có $b$ phần tử của $\{1, \dots, n - 1\}$. Do đó tổng là $\sum_B q^{\sum B} = q^{b(b+1)/2} \binom{n-1}{b}_q$.

Trong @eq:qsym-major-hook, $n(\lambda) = 1 + \dots + b = b(b+1)/2$. Các độ dài móc là $n$ tại $(1, 1)$, là $a - 1, \dots, 1$ trong hàng và là $b, \dots, 1$ trong cột. Vậy vế phải là $q^{b(b+1)/2} [n]!/([n] [a-1]! [b]!)$, cùng giá trị đó. Gói cho $q^3 (1 + q + 2 q^2 + q^3 + q^4)$ với $(3, 1, 1)$.
:::

::: solution exr:qsym-trees-compute
Phép thử `TestTrees` trong `examples/D6/quasi/quasi_test.go` thực hiện việc kiểm tra. Nó lập các cây có $n \le 9$ đỉnh, một cây cho mỗi lớp đẳng cấu. Nó thêm một lá vào mỗi cây có $n - 1$ đỉnh theo mọi cách, và nó giữ một cây cho mỗi mã chính tắc. Mã này là danh sách lồng nhau của các cây con nhìn từ một tâm của cây. Phép thử cũng kiểm tra các số đếm $1, 1, 1, 2, 3, 6, 11, 23, 47$ với $n = 1, \dots, 9$. Với mỗi cây, nó tính vế phải của @eq:qsym-chromatic-p, và nó không tìm thấy hai khai triển nào bằng nhau.

Như vậy là đủ. Theo @prop:symf-power-expansions, các $p_\lambda$ với $\lambda \vdash n$ là một cơ sở của $\Lambda_{\mathbb{Q}}^n$. Vậy hai hàm đối xứng bằng nhau khi và chỉ khi các hệ số của chúng trong cơ sở này bằng nhau. Với một cây, $(V, S)$ là một rừng có $n - \lvert S \rvert$ thành phần. Vậy hệ số của $p_\lambda$ trong $X_T$ là $(-1)^{n - \ell(\lambda)}$ nhân với số các tập $S$ có $\lambda(S) = \lambda$.
:::

::: solution exr:qsym-lean-compositions
Mathlib có kiểu `Composition n` và định lý `composition_card`, định lý này cho số phần tử của kiểu đó. Ta phát biểu lại định lý với tên của chúng ta. Với $n = 0$, phép trừ trong $\mathbb{N}$ cho $2^0 = 1$, ứng với hợp thành rỗng. Với $n = 4$, ta nối định lý với `rfl`, và `rfl` tính $2^{4-1}$ ra $8$.

```lean
import Mathlib.Combinatorics.Enumerative.Composition

theorem d6_qsym_compositions (n : ℕ) : Fintype.card (Composition n) = 2 ^ (n - 1) :=
  composition_card n

example : Fintype.card (Composition 4) = 8 :=
  (d6_qsym_compositions 4).trans rfl
```
:::

::: solution exr:qsym-reverse-plane
Gọi $P$ là tập các ô của $\lambda$, với $(i, j) \le (i', j')$ nếu $i \le i'$ và $j \le j'$. Một ánh xạ $\pi \colon P \to \{0, 1, \dots\}$ bảo toàn thứ tự khi và chỉ khi nó không giảm dọc theo các hàng và các cột. Thật vậy, với $(i, j) \le (i', j')$, ô $(i, j')$ nằm trong $\lambda$, và ta đi dọc theo hàng $i$ rồi đi xuống theo cột $j'$. Vậy các phân hoạch phẳng ngược là các ánh xạ của @eq:qsym-p-partition-q với một cách gán nhãn tự nhiên.

Đánh số các ô theo từng hàng từ trên xuống, mỗi hàng từ trái sang phải. Cách gán nhãn $\theta$ này là tự nhiên, vì một ô nằm dưới hoặc nằm bên phải đến sau. Một mở rộng tuyến tính $t_1, \dots, t_n$ cho bảng Young chuẩn có số $j$ trong $t_j$, và mỗi bảng Young chuẩn xuất hiện đúng một lần theo cách này. Ta có $j \in \operatorname{Des}(w)$ khi và chỉ khi ô chứa $j + 1$ đến trước ô chứa $j$ theo thứ tự của ta. Ô đó không thể nằm bên trái trong cùng hàng, nên nó nằm trong một hàng cao hơn. Do đó $\operatorname{comaj}(w) = c(T)$, và @eq:qsym-p-partition-q cho công thức thứ nhất.

Theo @eq:ptab-hillman-grassl, $\sum_T q^{c(T)} = (q)_n / \prod_c (1 - q^{h(c)})$. Như trong bước 2 của chứng minh @thm:qsym-major-hook, các thừa số $(1 - q)^n$ triệt tiêu, và biểu thức này là $[n]!/\prod_c [h(c)]$. Với $(2, 2)$, bảng Young $1\,2 \mid 3\,4$ có $c = 0$. Trong $1\,3 \mid 2\,4$, số $3$ nằm cao hơn $2$, nên $c = 4 - 2 = 2$. Các độ dài móc là $3, 2, 2, 1$, và quả thật $1 + q^2 = [4]!/([3][2][2])$. Gói tìm thấy cùng hai tập điểm giảm $\varnothing$ và $\{2\}$.
:::

::: solution exr:qsym-reciprocity
Phép thay thế giữ lại các đơn thức theo $x_1, \dots, x_m$, nên $\Omega_\theta(m) = K_{P, \theta}(1^m)$. Cho $1 \le i_1 \le \dots \le i_n \le m$ có các bước ngặt tại $D$. Trừ khỏi $i_j$ số các phần tử của $D$ nhỏ hơn $j$. Đây là một song ánh lên tập các dãy không giảm có giá trị trong $\{1, \dots, m - \lvert D \rvert\}$. Có $\binom{m - \lvert D \rvert + n - 1}{n}$ dãy như vậy. Nếu $m \le \lvert D \rvert$, thì không có dãy nào. Hệ số nhị thức cũng bằng $0$, vì số ở trên của nó nằm trong $\{0, \dots, n - 1\}$.

Vậy $\Omega_\theta(m) = \sum_{w \in \mathcal{L}(P, \theta)} \binom{m + n - 1 - \lvert \operatorname{Des}(w) \rvert}{n}$, một đa thức theo $m$. Cách gán nhãn $\bar\theta$ có cùng các mở rộng tuyến tính. Các từ của nó là $\bar w_j = n + 1 - w_j$, nên $\operatorname{Des}(\bar w)$ là phần bù của $\operatorname{Des}(w)$. Do đó $\Omega_{\bar\theta}(m) = \sum_w \binom{m + \lvert \operatorname{Des}(w) \rvert}{n}$. Với đa thức $\binom{x}{n} = x(x - 1) \cdots (x - n + 1)/n!$, ta có

$$ \binom{n - 1 - x}{n} = \frac{(n - 1 - x)(n - 2 - x) \cdots (-x)}{n!} = (-1)^n \binom{x}{n} . $$

Đặt $x = m + \lvert \operatorname{Des}(w) \rvert$ và lấy tổng theo $w$. Điều này cho $\Omega_\theta(-m) = (-1)^n \Omega_{\bar\theta}(m)$.

Với $V$ và cách gán nhãn tự nhiên, $\Omega(m) = \sum_{a=1}^{m} (m - a + 1)^2 = m(m + 1)(2m + 1)/6$. Cách gán nhãn đảo ngược là ngặt, và $\Omega(m) = \sum_{a=1}^{m} (m - a)^2 = (m - 1) m (2m - 1)/6$. Đa thức này bằng $(-1)^3$ nhân với giá trị của đa thức thứ nhất tại $-m$. Gói xác nhận cả hai đa thức với $m \le 5$.
:::

::: solution exr:qsym-path
Với một tập $S$ gồm các cạnh của $P_n$, các thành phần của $(V, S)$ là các đoạn của đường đi. Độ dài của chúng từ trái sang phải tạo thành một hợp thành $\alpha \vDash n$, và $\lvert S \rvert = n - \ell(\alpha)$. Mỗi hợp thành xuất hiện đúng một lần. Vậy @eq:qsym-chromatic-p cho $X_{P_n} = \sum_{\alpha \vDash n} (-1)^{n - \ell(\alpha)} p_\alpha$. Đặt $Q(z) = \sum_{k \ge 1} (-1)^{k-1} p_k z^k$. Vì $(-1)^{n - \ell(\alpha)} = \prod_i (-1)^{\alpha_i - 1}$,

$$ \sum_{n \ge 0} X_{P_n} z^n = \sum_{r \ge 0} Q(z)^r = \frac{1}{1 - Q(z)} . $$

Đặt $E(z) = \sum_{i \ge 0} e_i z^i$. Theo @eq:symf-newton, $z E'(z) = \sum_n n e_n z^n = Q(z) E(z)$. Vậy $1/(1 - Q) = E/(E - z E')$. Cuối cùng, $E - z E' = 1 - \sum_{i \ge 1} (i - 1) e_i z^i$. Với $n = 3$, hệ số là $e_3 + e_1 e_2 + 2 e_3 = e_{21} + 3 e_3$, như trong @sec:qsym-chromatic.
:::

::: solution exr:qsym-omega
Với mỗi $D \subseteq \{1, \dots, k - 1\}$, có một hoán vị $u$ của $\{1, \dots, k\}$ với $\operatorname{Des}(u) = D$. Cắt các chỗ $1, \dots, k$ thành các khối tối đại gồm các chỗ liên tiếp được nối bởi các bước trong $D$. Điền vào khối thứ nhất các số nhỏ nhất theo thứ tự giảm dần, điền vào khối tiếp theo các số tiếp theo, và cứ tiếp tục như vậy.

Cho $F_{k, D}$ và $F_{l, E}$, với $k, l \ge 1$, và đặt $n = k + l$. Chọn $u$ như trên, và chọn $v$ với $\operatorname{Des}(v) = E$ trên các chữ $k + 1, \dots, n$. Đặt $\bar x = n + 1 - x$ trên các chữ, và áp dụng phép này cho mỗi chữ của một từ. Phép này đảo ngược mọi phép so sánh, nên $\operatorname{Des}(\bar u)$ là phần bù của $\operatorname{Des}(u)$. Nó cũng biến $\operatorname{Sh}(u, v)$ lên $\operatorname{Sh}(\bar u, \bar v)$. Áp dụng @eq:qsym-shuffle hai lần,

$$ \psi(F_{k, D}) \psi(F_{l, E}) = \sum_{w \in \operatorname{Sh}(u, v)} F_{n, \operatorname{Des}(\bar w)} = \psi \Bigl( \sum_{w \in \operatorname{Sh}(u, v)} F_{n, \operatorname{Des}(w)} \Bigr) = \psi(F_{k, D} F_{l, E}) . $$

Trường hợp bậc $0$ đúng vì $\psi(1) = 1$. Theo tính cộng tính, $\psi$ là một đồng cấu vành.

Cho $T \in \operatorname{SYT}(\lambda)$, và gọi $T'$ là bảng chuyển vị của nó, có hình dạng $\lambda'$. Các hàng của $T'$ là các cột của $T$. Vậy $j \in \operatorname{Des}(T')$ khi và chỉ khi $j + 1$ nằm trong một cột của $T$ ở bên phải cột của $j$. Theo @lem:qsym-descent-cells, điều này xảy ra khi và chỉ khi $j \notin \operatorname{Des}(T)$. Phép chuyển vị là một song ánh $\operatorname{SYT}(\lambda) \to \operatorname{SYT}(\lambda')$. Vậy @eq:qsym-schur cho $\psi(s_\lambda) = s_{\lambda'}$, và theo @thm:schf-omega, đây là $\omega(s_\lambda)$. Không gian $\Lambda$ là bao tuyến tính của các $s_\lambda$, nên $\psi = \omega$ trên $\Lambda$.
:::

::: solution exr:qsym-sinks
Bước 1. Cho $\theta$ là một cách gán nhãn ngặt của $P$, với $\lvert P \rvert = n$. Ta chỉ ra rằng $\varphi(K_{P, \theta}) = t^{\#\max P}$, trong đó $\max P$ là tập các phần tử tối đại. Theo @eq:qsym-fundamental-lemma, $\varphi(K_{P, \theta})$ là tổng các $(t - 1)^{n-k}$ theo các cặp $(w, k)$ với $0 \le k \le n$, trong đó $w \in \mathcal{L}(P, \theta)$ có $w_1 > \dots > w_k$ và $w_{k+1} < \dots < w_n$. Giả sử $w$ đến từ $t_1, \dots, t_n$, và đặt $S = \{t_{k+1}, \dots, t_n\}$.

Tập $S$ là một phản xích. Thật vậy, với $k < i < j$ ta có $\theta(t_i) < \theta(t_j)$, trong khi $t_i <_P t_j$ sẽ cho $\theta(t_i) > \theta(t_j)$. Một phần tử nằm trên một $s \in S$ nào đó sẽ đến sau $s$, nên nó sẽ nằm trong $S$ và so sánh được với $s$. Do đó $S \subseteq \max P$.

Ngược lại, cho $S \subseteq \max P$ và $k = n - \lvert S \rvert$. Liệt kê $P \setminus S$ theo nhãn giảm dần, rồi liệt kê $S$ theo nhãn tăng dần. Đây là một mở rộng tuyến tính. Nếu $s <_P t$, thì $s \notin S$ và $\theta(s) > \theta(t)$, nên $s$ đứng trước. Đây là cặp duy nhất có tập $S$ này, vì hai đoạn đơn điệu xác định thứ tự. Vậy các cặp tương ứng với các tập con của $\max P$, và $\varphi(K_{P, \theta}) = \sum_{S} (t - 1)^{\lvert S \rvert} = t^{\#\max P}$.

Bước 2. Gọi $C$ là hợp rời của các xích có $\lambda_1, \lambda_2, \dots$ phần tử, với một cách gán nhãn ngặt. Các P-phân hoạch của nó tăng ngặt dọc theo mỗi xích, nên $K_{C, \theta} = e_\lambda$. Nó có $\ell(\lambda)$ phần tử tối đại, nên $\varphi(e_\lambda) = t^{\ell(\lambda)}$.

Bước 3. Trong $P_o$, các phần tử tối đại là các đỉnh chìm của $o$. Theo @eq:qsym-chromatic-fund và bước 1, $\varphi(X_G) = \sum_o t^{\#\text{đỉnh chìm của } o}$. Theo bước 2, $\varphi(X_G) = \sum_\lambda c_\lambda t^{\ell(\lambda)}$. So sánh các hệ số của $t^j$.

Với vuốt, @eq:qsym-claw cho $4$, $3$ và $1$ với $j = 1, 2, 3$. Tâm gửi cung đến $r$ lá. Tâm là đỉnh chìm duy nhất khi $r = 0$, và trong trường hợp còn lại, $r$ lá đó là các đỉnh chìm. Điều này cho $1 + 3 = 4$, $3$ và $1$ định hướng. Phép thử `TestSinks` kiểm tra khẳng định cho mọi đồ thị trên nhiều nhất năm đỉnh.
:::

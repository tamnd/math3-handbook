---
title: "Các không gian con tối đại"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/05-shlt-maximal.md
source_hash: "ec133039"
translator: agent
reviewed_by: ""
---

Trong không gian cực của một dạng, mọi không gian con hoàn toàn kỳ dị tối đại có cùng số chiều. Đây là một dạng của định lý Witt trong đại số tuyến tính. Ở đây ta chứng minh điều này từ các tiên đề, và ta tìm xem hai không gian con kỳ dị tối đại có thể có vị trí tương đối với nhau như thế nào. Trong mục này, $\mathcal{S}$ là một không gian cực theo tiên đề có hạng hữu hạn $n$. Một không gian con kỳ dị là tối đại nếu không có không gian con kỳ dị nào khác chứa nó.

## Số chiều

Theo @thm:shlt-singular, mỗi không gian con kỳ dị $S$ là một không gian xạ ảnh, và các không gian con của $S$ là các không gian con kỳ dị nằm trong $S$. Nếu $S$ có $d + 1$ điểm độc lập $P_0, \dots, P_d$, thì
$$ \langle P_0 \rangle \subset \langle P_0, P_1 \rangle \subset \dots \subset \langle P_0, \dots, P_d \rangle $$
là một dãy gồm $d + 1$ không gian con kỳ dị khác rỗng đôi một khác nhau, nên $d + 1 \le n$. Vậy $S$ có một cơ sở hữu hạn (@thm:vebl-basis), và $\dim S \le n - 1$. Ngược lại, một dãy $S_1 \subset \dots \subset S_n$ gồm các không gian con kỳ dị khác rỗng có các số chiều $0 \le \dim S_1 < \dots < \dim S_n \le n - 1$, nên $\dim S_n = n - 1$. Vậy có các không gian con kỳ dị có số chiều $n - 1$, và các không gian con này là tối đại. Mỗi không gian con kỳ dị nằm trong một không gian con kỳ dị tối đại: trong số các không gian con kỳ dị chứa nó, lấy một không gian con có số chiều lớn nhất.

::: lemma lem:shlt-perp-hyperplane (Một điểm nhìn thấy một siêu phẳng) {lean="none: this library has not stated it yet"}
Giả sử $S$ là một không gian con kỳ dị và $p$ là một điểm. Khi đó $p^\perp \cap S$ là $S$ hoặc là một siêu phẳng của $S$.
:::

::: proof
Theo @lem:shlt-span, tập $H = p^\perp \cap S$ là một không gian con của $S$. Giả sử $H \ne S$, và giả sử $P \in S \setminus H$. Giả sử $Q \in S$ với $Q \ne P$. Đường thẳng $PQ$ nằm trong $S$, và theo P2, đường thẳng này cắt $p^\perp$, nên đường thẳng này có một điểm $X \in H$. Ở đây $X \ne P$, nên $Q$ nằm trên đường thẳng $PX$, và đường thẳng này nằm trong $\langle H, P \rangle$. Vậy $S = \langle H, P \rangle$, và $\dim S = \dim H + 1$. Theo @prop:vebl-hyperplane, không gian con $H$ là một siêu phẳng của $S$.
:::

## Định lý về các không gian con tối đại

@fig:shlt-exchange cho thấy tình huống của định lý tiếp theo. Một điểm $p$ nằm ngoài một không gian con kỳ dị tối đại $M$, và ta đổi phần của $M$ mà $p$ không nhìn thấy lấy điểm $p$. Kế hoạch, với các chữ cái của @fig:shlt-exchange:

1. Điểm $p$ nhìn thấy một siêu phẳng $H = p^\perp \cap M$ của $M$, và không nhìn thấy toàn bộ $M$.
2. Nếu $M$ nhỏ hơn một không gian con kỳ dị $M_0$ có số chiều $n - 1$, thì các phép đổi sẽ đưa $M_0$ ngày càng gần $M$ hơn. Vậy mọi không gian con kỳ dị tối đại có cùng số chiều.
3. Kết quả của phép đổi $W = \langle p, H \rangle$ cũng là tối đại, và đó là không gian con kỳ dị tối đại duy nhất đi qua $p$ và $H$.
4. Các phép đổi cũng đưa hai không gian con kỳ dị tối đại ra xa nhau, cho đến khi chúng rời nhau.

::: figure fig:shlt-exchange {fig=g25-shlt-exchange width=0.7}
Một không gian con kỳ dị tối đại $M$, ở đây là một mặt phẳng, và một điểm $p$ nằm ngoài $M$. Các điểm của $M$ cộng tuyến với $p$ tạo thành một đường thẳng $H$. Mặt phẳng $W$ sinh bởi $p$ và $H$ là một không gian con kỳ dị tối đại thứ hai, và $W \cap M = H$.
:::

::: theorem thm:shlt-maximal (Các không gian con kỳ dị tối đại) {lean="none: this library has not stated it yet"}
Giả sử $\mathcal{S}$ là một không gian cực theo tiên đề có hạng hữu hạn $n$, và giả sử $M$ là một không gian con kỳ dị tối đại.

1. Nếu $p$ là một điểm không nằm trong $M$, thì $p^\perp \cap M$ là một siêu phẳng của $M$.
2. Mọi không gian con kỳ dị tối đại có số chiều $n - 1$.
3. Nếu $p \notin M$ và $H = p^\perp \cap M$, thì $W = \langle p, H \rangle$ là một không gian con kỳ dị tối đại với $W \cap M = H$. Đó là không gian con kỳ dị tối đại duy nhất chứa $p$ và chứa một siêu phẳng của $M$.
4. Có hai không gian con kỳ dị tối đại rời nhau.
:::

::: proof
1. Nếu $p^\perp \cap M = M$, thì hai điểm bất kỳ của $M \cup \{p\}$ cộng tuyến, và theo @lem:shlt-span, không gian con $\langle p, M \rangle$ là kỳ dị. Không gian con này lớn hơn $M$, trái với tính tối đại. Vậy @lem:shlt-perp-hyperplane cho một siêu phẳng.
2. Giả sử $\dim M < n - 1$. Trong số các không gian con kỳ dị có số chiều $n - 1$, chọn $M_0$ sao cho $\dim (M_0 \cap M)$ lớn nhất có thể. Khi đó $M \not\subseteq M_0$, vì $M$ là tối đại và có số chiều nhỏ hơn. Giả sử $p \in M \setminus M_0$. Theo phần 1 cho không gian con tối đại $M_0$, tập $H_0 = p^\perp \cap M_0$ là một siêu phẳng của $M_0$. Mỗi điểm của $M$ cộng tuyến với $p$, nên $M_0 \cap M \subseteq H_0$. Theo @lem:shlt-span, không gian con $W_0 = \langle p, H_0 \rangle$ là kỳ dị, và $\dim W_0 = \dim H_0 + 1 = n - 1$. Bây giờ $W_0 \cap M$ chứa $M_0 \cap M$ và chứa điểm $p \notin M_0$. Vậy $\dim (W_0 \cap M) > \dim (M_0 \cap M)$, trái với cách chọn $M_0$.
3. Hai điểm bất kỳ của $\{p\} \cup H$ cộng tuyến, nên theo @lem:shlt-span, $W$ là kỳ dị. Theo các phần 1 và 2, $\dim W = \dim H + 1 = n - 1$, nên $W$ là tối đại. Giả sử $z \in W \cap M$. Khi đó $z \sim p$, vì $W$ là kỳ dị, nên $z \in H$. Vậy $W \cap M = H$. Giả sử $W'$ là một không gian con kỳ dị tối đại với $p \in W'$ và với một siêu phẳng $H'$ của $M$ nằm trong $W'$. Mỗi điểm của $H'$ cộng tuyến với $p$, nên $H' \subseteq H$. Cả hai đều là siêu phẳng của $M$, nên $H' = H$. Vậy $W \subseteq W'$, và $W = W'$, vì $W$ là tối đại.
4. Trong số mọi cặp không gian con kỳ dị tối đại, chọn $M, M'$ sao cho $D = M \cap M'$ có số chiều nhỏ nhất. Giả sử $D$ có một điểm $x$. Theo P3, có một điểm $p$ với $p \not\sim x$. Khi đó $p \notin M$ và $p \notin M'$. Đặt $H' = p^\perp \cap M'$ và $W = \langle p, H' \rangle$. Theo phần 3, không gian con $W$ là tối đại, và $x \notin W$, vì $x \not\sim p$. Giả sử $z \in W \cap M$. Khi đó $z$ cộng tuyến với mỗi điểm của $H'$ và với $x$. Vậy $z^\perp \cap M'$ là một không gian con của $M'$ chứa siêu phẳng $H'$ và chứa điểm $x \notin H'$, và do đó không gian con này là $M'$. Theo phần 1, $z \in M'$. Vậy $W \cap M \subseteq D$, và $x \notin W \cap M$. Vậy giao của $W$ và $M$ có số chiều nhỏ hơn số chiều của giao của $M$ và $M'$, trái với cách chọn.
:::

Với lưới, các không gian con kỳ dị tối đại là các đường thẳng, có số chiều $1 = n - 1$. Một điểm $p$ không nằm trên một hàng $M$ nhìn thấy một điểm $H$ của $M$, và $W = \langle p, H \rangle$ là cột của $p$. Hai hàng khác nhau thì rời nhau.

Trong không gian cực của một dạng, phần 2 nói rằng mọi không gian con hoàn toàn kỳ dị tối đại của $V$ có số chiều $r$. Ta không dùng đại số tuyến tính cho điều này.

## Phần dư của một điểm

Giả sử $p$ là một điểm. Các đường thẳng đi qua $p$ và các mặt phẳng kỳ dị đi qua $p$ tạo thành một hình học điểm-đường, trong đó một đường thẳng đi qua $p$ nằm trên một mặt phẳng nếu đường thẳng đó nằm trong mặt phẳng đó. Ta gọi hình học này là **phần dư của một điểm**, ở đây là của điểm $p$. Trong không gian cực của một dạng với $p = \langle x \rangle$, các đường thẳng đi qua $p$ là các điểm của $\mathbf{P}(x^\perp / \langle x \rangle)$ đến từ các vectơ kỳ dị. @sec:shlt-counts dùng điều này.

::: proposition prop:shlt-residue (Phần dư của một điểm) {lean="none: this library has not stated it yet"}
Giả sử $\mathcal{S}$ là một không gian cực theo tiên đề có hạng hữu hạn $n \ge 3$, và giả sử $p$ là một điểm. Khi đó phần dư của $p$ là một không gian cực theo tiên đề có hạng $n - 1$. Các không gian con kỳ dị của phần dư này là các tập gồm các đường thẳng đi qua $p$ nằm trong $T$, với các không gian con kỳ dị $T$ của $\mathcal{S}$ có $p \in T$.
:::

::: proof
Hai đường thẳng khác nhau $K, K'$ đi qua $p$ cùng nằm trong một mặt phẳng kỳ dị khi và chỉ khi hai điểm bất kỳ của $K \cup K'$ cộng tuyến. Khi đó mặt phẳng là $\langle K, K' \rangle$, theo @lem:shlt-span và @eq:vebl-dimension. Vậy hai điểm của phần dư nằm trên nhiều nhất một đường thẳng của phần dư, và hai điểm đó cộng tuyến trong phần dư khi và chỉ khi $\langle K, K' \rangle$ là kỳ dị. Với $q \in K$ và $q' \in K'$, trong đó $q, q' \ne p$, điều này đúng khi và chỉ khi $q \sim q'$, vì khi đó theo @lem:shlt-span, $\langle p, q, q' \rangle$ là kỳ dị. Các đường thẳng đi qua $p$ trong một mặt phẳng kỳ dị $E$ tương ứng với các điểm của một đường thẳng của $E$ không chứa $p$. Vậy mỗi đường thẳng của phần dư có ít nhất ba điểm, và đây là P1.

Với P2, giả sử $K$ là một đường thẳng đi qua $p$ và $E$ là một mặt phẳng kỳ dị đi qua $p$ với $K \not\subseteq E$. Giả sử $q \in K$ với $q \ne p$. Khi đó $q \notin E$, và theo @lem:shlt-perp-hyperplane, tập $q^\perp \cap E$ là $E$ hoặc là một đường thẳng. Tập này chứa $p$. Một đường thẳng $K'$ đi qua $p$ trong $E$ cộng tuyến với $K$ trong phần dư khi và chỉ khi $K' \subseteq q^\perp$. Nếu $q^\perp \cap E = E$, điều này đúng với mọi $K'$. Nếu không, điều này chỉ đúng với đường thẳng $K' = q^\perp \cap E$.

Với P3, giả sử $K$ là một đường thẳng đi qua $p$ và $q \in K$ với $q \ne p$. Theo @lem:shlt-separate, có một điểm $w$ với $w \sim p$ và $w \not\sim q$. Khi đó $pw$ là một đường thẳng đi qua $p$ không cộng tuyến với $K$ trong phần dư.

Phần dư có một đường thẳng. Thật vậy, giả sử $M$ là một không gian con kỳ dị tối đại. Nếu $p \notin M$, thì theo @thm:shlt-maximal, $\langle p, p^\perp \cap M \rangle$ là một không gian con kỳ dị tối đại. Vậy $p$ nằm trong một không gian con kỳ dị tối đại, có số chiều $n - 1 \ge 2$, và không gian con này chứa một mặt phẳng kỳ dị đi qua $p$. Vậy phần dư là một không gian cực theo tiên đề.

Với một không gian con kỳ dị $T$ có $p \in T$, gọi $\rho(T)$ là tập các đường thẳng đi qua $p$ nằm trong $T$. Theo đoạn thứ nhất, $\rho(T)$ là một không gian con kỳ dị của phần dư, và $T$ là hợp của $\{p\}$ và các đường thẳng thuộc $\rho(T)$. Ngược lại, giả sử $R$ là một không gian con kỳ dị của phần dư, và gọi $T$ là hợp của $\{p\}$ và các đường thẳng thuộc $R$. Theo đoạn thứ nhất, hai điểm bất kỳ của $T$ cộng tuyến. Giả sử $q \ne q'$ là các điểm của $T$ với $q \sim q'$. Nếu $p$ nằm trên đường thẳng $qq'$, thì đường thẳng này thuộc $R$. Nếu không, mặt phẳng $E = \langle p, q, q' \rangle$ là kỳ dị, và các đường thẳng $pq$ và $pq'$ của $R$ sinh ra mặt phẳng này. Vì $R$ là một không gian con của phần dư, $R$ chứa mọi đường thẳng đi qua $p$ trong $E$, và các đường thẳng này phủ đường thẳng $qq'$. Vậy $T$ là một không gian con kỳ dị với $\rho(T) = R$.

Vậy $\rho$ là một song ánh từ tập các không gian con kỳ dị chứa $p$ lên tập các không gian con kỳ dị của phần dư, và $\rho$ bảo toàn quan hệ bao hàm theo cả hai chiều. Một dãy gồm $k$ không gian con kỳ dị khác rỗng đôi một khác nhau của phần dư cho một dãy gồm $k + 1$ không gian con kỳ dị của $\mathcal{S}$ bắt đầu bằng $\{p\}$. Vậy $k \le n - 1$. Một không gian con kỳ dị tối đại đi qua $p$ chứa một dãy các không gian con có số chiều $0, 1, \dots, n - 1$ bắt đầu bằng $\{p\}$, và dãy này cho $n - 1$ phần tử trong phần dư. Vậy hạng của phần dư là $n - 1$.
:::

::: example ex:shlt-residue-grid (Một phần dư trong mặt bậc hai của $\mathbf{P}^5(\mathbb{F}_2)$)
Lấy $Q = x_1 y_1 + x_2 y_2 + x_3 y_3$ trên $\mathbb{F}_2^6$. Chương trình tìm được $35$ điểm kỳ dị, $105$ đường thẳng và $30$ mặt phẳng kỳ dị, nên hạng là $3$. Đặt $p = \langle e_1 \rangle$. Phần dư của $p$ có $9$ điểm và $6$ đường thẳng, và mỗi điểm nằm trên hai đường thẳng. Mỗi điểm của phần dư cộng tuyến với đúng một điểm của một đường thẳng không chứa điểm đó. Theo nhận xét trước @prop:shlt-residue, phần dư là không gian cực của $x_2 y_2 + x_3 y_3$ trên $\langle e_2, f_2, e_3, f_3 \rangle$, tức là lưới trên $\mathbb{F}_2$. Với $Q = x_0^2 + x_1 y_1 + x_2 y_2 + x_3 y_3$ trên $\mathbb{F}_2^7$, phần dư của một điểm có $15$ điểm và $15$ đường thẳng, và chương trình kiểm tra P1, P2 và P3 cho phần dư đó.
:::

::: check chk:shlt-maximal
1. Trong dạng thay phiên trên $\mathbb{F}_2^4$ của @ex:shlt-doily, giả sử $M$ là đường thẳng $\{12, 34, 56\}$ và $p = 13$. Tìm $H = p^\perp \cap M$ và đường thẳng $W$ của phần 3 của @thm:shlt-maximal.
2. Tìm một đường thẳng của @ex:shlt-doily rời với $\{12, 34, 56\}$.
3. Trong một không gian cực có hạng $3$, mỗi đường thẳng có ba điểm và nằm trong đúng ba mặt phẳng kỳ dị. Có bao nhiêu đường thẳng đi qua một điểm? Dùng @ex:shlt-small.
:::

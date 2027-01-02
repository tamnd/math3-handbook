---
title: "Lời giải"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/solutions.md
source_hash: "fb115046"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vebl-opening
1. Không có số nhớ, $0110 + 1100 = 1010$, nên đó là nữ sinh $10$. Hàng $6, 10, 12$ ở ngày 7.
2. Một nữ sinh có hai bạn đi cùng vào mỗi ngày trong bốn ngày, nên tổng cộng có tám bạn đi cùng, và có tám nữ sinh khác. Một lời giải đến từ mặt phẳng afin $\mathbb{F}_3^2$. Mặt phẳng này có chín điểm, và mười hai đường thẳng của mặt phẳng này chia thành bốn lớp, mỗi lớp gồm ba đường thẳng song song. Mỗi lớp là một ngày.
3. Mỗi nữ sinh có hai bạn đi cùng vào mỗi ngày. Vậy số bạn đi cùng của nữ sinh đó là số chẵn, nhưng có $11$ nữ sinh khác.
:::

::: answer chk:vebl-axioms
1. Có $(3^4 - 1) / 2 = 40$ điểm. Mỗi đường thẳng có $4$ điểm, nên có $40 \cdot 39 / (4 \cdot 3) = 130$ đường thẳng.
2. Các đường thẳng là $AB = \{1, 2, 3\}$ và $CE = \{3, 4, 7\}$, và chúng cắt nhau tại $3$. Vậy $AC = \{1, 4, 5\}$ và $BE = \{2, 5, 7\}$ phải cắt nhau, và điểm chung là $5$.
3. V1 đúng, vì hai đỉnh nằm trên một cạnh. V2 cũng đúng. Bốn điểm khác nhau $A, B, C, E$ là tất cả các đỉnh, nên các cạnh $AB$ và $CE$ không bao giờ cắt nhau, và V2 không đòi hỏi gì. V3 sai.
:::

::: answer chk:vebl-dimension
1. Có. Công thức cho phép điều này, vì $2 + 2 = 5 + (-1)$. Nếu $e_1, \dots, e_6$ là cơ sở chính tắc của $\mathbb{R}^6$, thì mặt phẳng sinh bởi $e_1, e_2, e_3$ và mặt phẳng sinh bởi $e_4, e_5, e_6$ không có điểm chung.
2. Tổng của hai số chiều là $3$. Nếu $U$ nằm trong $W$, thì hai số chiều là $1$ và $2$. Nếu $U$ và $W$ có một điểm chung, thì hai số chiều là $0$ và $3$. Nếu $U$ và $W$ không có điểm chung, thì hai số chiều là $-1$ và $4$.
3. Điều này cho thấy $P$ không nằm trên đường thẳng $XY$. Vậy $P, X, Y$ là một tam giác, và có thể dùng @lem:vebl-triangle.
:::

::: answer chk:vebl-desargues
1. Ta cần một điểm của $OP$ khác $P$ và khác $O$. Với $P_1 = O$, các đường thẳng $CP_1$ và $OP'$ cắt nhau tại $O$, nên $P_2 = O = P_1$. Khi đó các tam giác mới có một đỉnh chung, và chúng không phối cảnh từ $C$.
2. Không. Nếu ba đường thẳng nằm trong một mặt phẳng, thì cả sáu đỉnh nằm trong mặt phẳng đó, và cả hai tam giác nằm trong mặt phẳng này.
3. Không. Theo @cor:vebl-embedding, một mặt phẳng trong một không gian xạ ảnh có số chiều ít nhất là $3$ đẳng cấu với một $\mathbf{P}^2(D)$ nào đó, và đây là một mặt phẳng Desargues.
:::

::: answer chk:vebl-central
1. Điểm $C$ là gốc của bản đồ, và $H$ là mặt phẳng ở vô cực. Nhóm gồm các ánh xạ $v \mapsto \lambda v$ với $\lambda \ne 0$.
2. Đường thẳng $CQ$ nằm trong $E$, và $CR$ nằm trong $F$. Nếu hai đường thẳng này bằng nhau, thì đường thẳng đó nằm trong $E \cap F = m$, nên $Q$ nằm trên $m$. Nhưng $Q$ đã được chọn không nằm trên $m$.
3. Không phải trong mỗi mặt phẳng. Theo @cor:dsrg-all, điều này đúng trong một mặt phẳng xạ ảnh khi và chỉ khi mặt phẳng đó là mặt phẳng Desargues.
:::

::: answer chk:vebl-veblen-young
1. Nhóm $T$ có một phần tử cho mỗi điểm không nằm trên $H$, nên có $40 - 13 = 27$ phần tử. $T_C$ có $3$ phần tử, $T_k$ có $9$ phần tử, và $K$ có $3$ phần tử.
2. Một phép vị tự xạ ảnh với trục $H$ cũng cố định mỗi điểm của $H$. Ta phải chỉ ra rằng $\rho$ là một phép elation, nghĩa là tâm của $\rho$ nằm trong $H$.
3. Với $11$ điểm, $q = 10$, và $10$ không phải là lũy thừa của một số nguyên tố. Vậy theo @cor:vebl-finite, không có không gian như vậy. Với $10$ điểm, $q = 9$, và $\mathbf{P}^3(\mathbb{F}_9)$ là một không gian như vậy.
:::

::: answer chk:vebl-spreads
1. Có $(3^4 - 1) / (3^2 - 1) = 10$ đường thẳng và $(2^6 - 1) / (2^3 - 1) = 9$ mặt phẳng.
2. Không. Không gian có $31$ điểm, và mỗi đường thẳng có ba điểm. Nhưng $31$ không chia hết cho $3$.
3. Hai đường thẳng của một mặt phẳng cắt nhau, nên mặt phẳng chứa nhiều nhất một đường thẳng của khung trải. Mỗi đường thẳng không nằm trong mặt phẳng có một điểm trong mặt phẳng đó. Nếu không có đường thẳng nào của khung trải nằm trong mặt phẳng, thì $q^2 + 1$ đường thẳng chỉ phủ $q^2 + 1$ điểm trong số $q^2 + q + 1$ điểm của mặt phẳng. Nhưng mọi điểm đều được phủ.
:::

## Bài tập

::: solution exr:vebl-four-space
$\mathbf{P}^4(\mathbb{F}_2)$ có $2^5 - 1 = 31$ điểm và $31 \cdot 30 / (3 \cdot 2) = 155$ đường thẳng. Qua một điểm có $30 / 2 = 15$ đường thẳng, vì mỗi đường thẳng đó có hai điểm trong số $30$ điểm còn lại. $\mathbf{P}^4(\mathbb{F}_3)$ có $(3^5 - 1) / 2 = 121$ điểm và $121 \cdot 120 / (4 \cdot 3) = 1210$ đường thẳng, và $120 / 3 = 40$ đường thẳng đi qua một điểm.
:::

::: solution exr:vebl-skew
1. Có. Cả hai đường thẳng chứa $[1 : 1 : 1 : 1]$, vì $(1, 0, 1, 0) + (0, 1, 0, 1) = (1, 1, 0, 0) + (0, 0, 1, 1)$.
2. Một điểm chung có một vectơ $(a, b, a, b) = (c, c, d, 2d)$. Vậy $a = c = b$ và $a = d$, $b = 2d$. Điều này cho $d = 2d$, nên $d = 0$ và mọi số đều là $0$.
3. Đường thẳng gồm $O$, một điểm $[a : b : a : b]$ của $k$ và một điểm $[c : c : d : 2d]$ của $m$. Sai khác một thừa số, hai điểm này khác nhau một bội của $(0, 0, 0, 1)$. Vậy ta có thể lấy $a = c = d = b = 1$. Các điểm là $[1 : 1 : 1 : 1]$ và $[1 : 1 : 1 : 2]$. Điểm thứ tư của đường thẳng là $[1 : 1 : 1 : 0]$.
:::

::: solution exr:vebl-affine-three
1. V1 đúng. V3 sai, vì mỗi đường thẳng chỉ có hai điểm. V2 đúng, vì $AB = \{A, B\}$ và $CE = \{C, E\}$ không có điểm chung nếu bốn điểm khác nhau. Vậy V2 không đòi hỏi gì.
2. Có $8$ điểm và $28$ đường thẳng, và có $7$ phương. Các phương là các vectơ khác không của $\mathbb{F}_2^3$, và các phương tạo thành một mặt phẳng Fano với $7$ đường thẳng mới. Vậy có $15$ điểm và $35$ đường thẳng. Đây là $\mathbf{P}^3(\mathbb{F}_2)$ với mặt phẳng ở vô cực.
:::

::: solution exr:vebl-join-dimension
1. Theo @eq:vebl-dimension, số chiều đó là $1 + 2 - 0 = 3$.
2. Không gian nối có số chiều nhiều nhất là $5$, nên giao có số chiều ít nhất là $3 + 3 - 5 = 1$. Các số chiều $1$, $2$ và $3$ đều có thể có. Với $1$, lấy các không gian con sinh bởi $e_1, \dots, e_4$ và sinh bởi $e_3, \dots, e_6$. Với $2$, lấy các không gian con sinh bởi $e_1, \dots, e_4$ và sinh bởi $e_2, \dots, e_5$. Với $3$, lấy hai không gian con bằng nhau.
3. Hai mặt phẳng sinh ra một không gian con có số chiều $2 + 2 + 1 = 5$. Vậy không gian có số chiều ít nhất là $5$.
:::

::: solution exr:vebl-even-girls
1. Mỗi ngày có một hàng như vậy. Đó là $\{4, 8, 12\}$, $\{2, 8, 10\}$, $\{4, 10, 14\}$, $\{2, 12, 14\}$, $\{6, 8, 14\}$, $\{2, 4, 6\}$ và $\{6, 10, 12\}$, từ ngày 1 đến ngày 7.
2. Một số là số chẵn nếu chữ số nhị phân cuối cùng của số đó là $0$. Nếu các chữ số là $x, y, z, w$, thì đây là phương trình $w = 0$. Vậy các nữ sinh này là các điểm của một mặt phẳng của $\mathbf{P}^3(\mathbb{F}_2)$. Mặt phẳng này có $7$ đường thẳng, và mỗi đường thẳng đó là một trong các hàng.
3. Đây là các số có chữ số đầu tiên là $0$, nên đây là mặt phẳng $x = 0$. Các hàng là $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{1, 6, 7\}$, $\{3, 5, 6\}$, $\{3, 4, 7\}$, $\{2, 4, 6\}$ và $\{2, 5, 7\}$, và lại có một hàng vào mỗi ngày. Theo câu hỏi 3 ở cuối @sec:vebl-spreads, điều này đúng với mỗi mặt phẳng.
:::

::: solution exr:vebl-count-central
Có $q^3 + q^2 + q + 1$ mặt phẳng $H$, bằng số điểm. Một mặt phẳng có $q^2 + q + 1$ điểm $C$, và theo @ex:vebl-central-three, nhóm $\Gamma(C, H)$ có $q$ phần tử, nên có $q - 1$ phép elation. Có $q^3$ điểm $C$ không nằm trên $H$, và khi đó nhóm có $q - 1$ phần tử, nên có $q - 2$ phép vị tự xạ ảnh. Theo @cor:vebl-one-axis, một phép elation hoặc một phép vị tự xạ ảnh chỉ có một trục và một tâm. Vậy không có gì được đếm hai lần.

Với $q = 2$, có $15 \cdot 7 = 105$ phép elation và không có phép vị tự xạ ảnh nào. Với $q = 3$, có $40 \cdot 13 \cdot 2 = 1040$ phép elation và $40 \cdot 27 = 1080$ phép vị tự xạ ảnh. Với $q = 4$, có $85 \cdot 21 \cdot 3 = 5355$ phép elation và $85 \cdot 64 \cdot 2 = 10880$ phép vị tự xạ ảnh.
:::

::: solution exr:vebl-pasch
Cho $A, B, C, E$ là bốn điểm khác nhau, và cho $O$ nằm trên $AB$ và trên $CE$. Nếu $AB = CE$, thì cả bốn điểm cùng nằm trên một đường thẳng, và $AC$ và $BE$ là đường thẳng này. Giả sử $AB \ne CE$. Nếu $O = A$, thì $A$ nằm trên $CE$, nên $AC = CE$ chứa $E$, và $E$ cũng nằm trên $BE$. Các trường hợp mà $O$ là $B$, $C$ hoặc $E$ cũng tương tự.

Bây giờ giả sử $O$ khác bốn điểm này. Khi đó $O, B, E$ không cùng nằm trên một đường thẳng, vì nếu không thì $AB = OB = OE = CE$. Điểm $A$ nằm trên cạnh $OB$ và $C$ nằm trên cạnh $OE$, và cả hai điểm đều khác $O$. Vậy đường thẳng $AC$ cắt cạnh $BE$.
:::

::: solution exr:vebl-meet-of-hyperplanes
Lấy một cơ sở $C$ của $U$. Cơ sở này có $k + 1$ điểm. Mở rộng cơ sở này bằng các điểm $A_1, \dots, A_r$ thành một cơ sở $B$ của $\mathcal{P}$. Khi đó $r = (d + 1) - (k + 1) = d - k$. Cho $H_i$ là không gian con được sinh ra bởi $B \setminus \{A_i\}$. Không gian con này có số chiều $d - 1$, nên là một siêu phẳng. Cho $W_j$ là không gian con được sinh ra bởi $B \setminus \{A_1, \dots, A_j\}$. Ta chứng minh bằng quy nạp rằng $H_1 \cap \dots \cap H_j = W_j$. Điều này đúng với $j = 1$. Giả sử điều này đúng với $j < r$. Điểm $A_{j + 1}$ thuộc $W_j$ và không thuộc $H_{j + 1}$. Vậy $\langle W_j, H_{j + 1} \rangle = \mathcal{P}$, và theo @eq:vebl-dimension, $W_j \cap H_{j + 1}$ có số chiều $\dim W_j - 1 = \dim W_{j + 1}$. Giao này chứa $W_{j + 1}$, nên bằng $W_{j + 1}$. Với $j = r$, ta được $W_r = \langle C \rangle = U$.

Nếu $W$ là một không gian con bất kỳ và $H$ là một siêu phẳng, thì $\dim (W \cap H) \ge \dim W + (d - 1) - d = \dim W - 1$. Vậy giao của $s$ siêu phẳng có số chiều ít nhất là $d - s$, và $s \ge d - k$ nếu giao này là $U$.
:::

::: solution exr:vebl-two-point-lines
1. Chỉ một tính chất cần chứng minh. Cho $A \sim B$ và $B \sim C$ với ba điểm khác nhau. Nếu ba điểm này cùng nằm trên một đường thẳng, thì $AC = AB$ có ít nhất ba điểm. Nếu không, lấy một điểm thứ ba $X$ của $AB$ và một điểm thứ ba $Y$ của $BC$. Chứng minh của @lem:vebl-triangle chỉ dùng V1 và V2. Chứng minh đó cho một điểm chung $Z$ của $XY$ và $AC$. Nếu $Z = A$, thì đường thẳng $XY$ chứa $A$ và $X$, nên đường thẳng này là $AB$, và $Y$ nằm trên $AB$ và trên $BC$. Khi đó $Y = B$, và điều này sai. Tương tự, $Z \ne C$. Vậy $AC$ có một điểm thứ ba.
2. Cho $A \sim B$ với $A \ne B$, và cho $G$ là một điểm thứ ba của $AB$. Khi đó $AG = AB$ có ít nhất ba điểm, nên $G \sim A$. Vậy lớp chứa toàn bộ đường thẳng $AB$, và đường thẳng này có ít nhất ba điểm. V1 và V3 đúng trong lớp, và V2 đúng vì các đường thẳng $AC$ và $BE$ trong lớp nằm trong lớp. Nếu $A$ và $B$ thuộc hai lớp khác nhau, thì $AB$ không có ba điểm.
3. V1 đúng theo cách dựng. Với V2, cho $A, B, C, E$ là bốn điểm khác nhau, và cho $O$ nằm trên $AB$ và trên $CE$. Nếu cả hai đường thẳng là các đường thẳng của các không gian, thì chúng có chung điểm $O$. Vậy chúng nằm trong cùng một không gian, và V2 đúng ở đó. Nếu $AB = \{A, B\}$ là một đường thẳng mới, thì $O$ là $A$ hoặc $B$. Với $O = A$, điểm $A$ nằm trên $CE$. Khi đó $AC = CE$ chứa $E$, và $E$ nằm trên $BE$. Với $O = B$, đường thẳng $BE = CE$ chứa $C$, và $C$ nằm trên $AC$. Trường hợp $CE$ là một đường thẳng mới cũng tương tự, chỉ cần đổi tên các điểm.
:::

::: solution exr:vebl-dual-space
Một siêu phẳng của $\mathbf{P}^n(D)$ tương ứng với một không gian con tuyến tính có số chiều $n$ của $V = D^{n + 1}$. Đây là tập các cột $v$ với $av = 0$, với một hàng $a \ne 0$ có các phần tử trong $D$. Hai hàng $a$ và $b$ cho cùng một siêu phẳng khi và chỉ khi $b = \lambda a$ với $\lambda \ne 0$. Vậy các siêu phẳng tương ứng với các không gian con có số chiều $1$ của không gian vectơ trái $V^*$ gồm mọi hàng.

Một không gian con $W$ có số chiều $n - 2$ tương ứng với một không gian con tuyến tính $W'$ của $V$ có số chiều $n - 1$. Các hàng $a$ thỏa $av = 0$ với mọi $v \in W'$ tạo thành một không gian con của $V^*$ có số chiều $(n + 1) - (n - 1) = 2$. Ngược lại, một không gian con có số chiều $2$ của $V^*$ được sinh ra bởi hai hàng. Các nghiệm chung của hai hàng này tạo thành một không gian con tuyến tính có số chiều $n - 1$ của $V$, và các hàng bằng $0$ trên không gian con đó lại là không gian con đã cho, vì các số chiều bằng nhau. Vậy các đường thẳng mới tương ứng với các không gian con có số chiều $2$ của $V^*$.

Một không gian vectơ trái trên $D$ là một không gian vectơ phải trên $D^{\mathrm{op}}$. Vậy các điểm mới và các đường thẳng mới là các điểm và các đường thẳng của $\mathbf{P}(V^*)$, và không gian này đẳng cấu với $\mathbf{P}^n(D^{\mathrm{op}})$. Theo @prop:vebl-linear, đây là một không gian xạ ảnh tổng hợp.
:::

::: solution exr:vebl-four-planes
1. Cho $k$ có $q + 1$ điểm, và cho $m$ là một đường thẳng khác. Nếu $k$ và $m$ nằm trong một mặt phẳng, thì mặt phẳng này là một mặt phẳng xạ ảnh, và theo @thm:rpp-counts, mọi đường thẳng của mặt phẳng đó có cùng số điểm. Nếu không, lấy các điểm $A$ trên $k$ và $B$ trên $m$. Đường thẳng $AB$ nằm trong một mặt phẳng với $k$ và nằm trong một mặt phẳng với $m$. Vậy $m$ có số điểm bằng số điểm của $AB$, và $AB$ có số điểm bằng số điểm của $k$.
2. Với $d = 0$, có một điểm. Cho $d \ge 1$, cho $H$ là một siêu phẳng và $O$ là một điểm không nằm trên $H$. Mỗi điểm $P \ne O$ nằm trên đúng một đường thẳng qua $O$, và theo @prop:vebl-hyperplane, đường thẳng này có đúng một điểm trong $H$. Vậy số đường thẳng qua $O$ bằng số điểm trong $H$, và mỗi đường thẳng đó có $q$ điểm ngoài $O$. Số điểm là $1 + q |H|$, và phát biểu suy ra bằng quy nạp.
3. Các mặt phẳng $H_i$ và $H_j$ cắt nhau theo đường thẳng qua hai điểm còn lại của cơ sở. Ba mặt phẳng bất kỳ trong bốn mặt phẳng cắt nhau tại một điểm của cơ sở, và cả bốn mặt phẳng không có điểm chung. Vậy các điểm nằm trong đúng ba mặt phẳng là $A_1, \dots, A_4$. Trên mỗi đường thẳng trong $6$ đường thẳng $A_i A_j$ có $q - 1$ điểm khác, và các điểm này nằm trong đúng hai mặt phẳng. Mặt phẳng $H_i$ có $q^2 + q + 1$ điểm, và $3 + 3(q - 1) = 3q$ điểm trong số đó nằm trên các cạnh của tam giác của $H_i$. Vậy $(q - 1)^2$ điểm chỉ nằm trong $H_i$. Số điểm không nằm trong mặt phẳng nào là
$$ q^3 + q^2 + q + 1 - 4 - 6(q - 1) - 4(q - 1)^2 = (q - 1)^3 . $$
Với $q = 2$, các số là $1$, $4$, $6$ và $4$ cho không mặt phẳng nào, một, hai và ba mặt phẳng. Trong hình, đây là điểm ở giữa, các điểm trong các mặt, các điểm trên các cạnh, và các đỉnh.
:::

::: solution exr:vebl-converse
1. Cho $G$ là điểm chung của $k$ và $l$, và cho $E$ là mặt phẳng mà $k$ và $l$ sinh ra. Nếu $m$ không chứa $G$, thì $m$ cắt $k$ và $l$ tại hai điểm khác nhau của $E$. Vậy $m$ nằm trong $E$, và cả ba đường thẳng nằm trong một mặt phẳng. Nếu $m$ chứa $G$, thì $G$ là một điểm chung.
2. Các đường thẳng $PQ$ và $P'Q'$ cắt nhau, nên có một mặt phẳng chứa cả hai đường thẳng. Mặt phẳng này chứa các đường thẳng $PP'$ và $QQ'$, nên các đường thẳng này cắt nhau. Tương tự, hai đường thẳng bất kỳ trong ba đường thẳng $PP'$, $QQ'$, $RR'$ cắt nhau. Giả sử rằng ba đường thẳng này nằm trong một mặt phẳng $F$. Khi đó $F$ chứa cả sáu điểm, nên $F$ là mặt phẳng của $PQR$ và cũng là mặt phẳng của $P'Q'R'$. Nhưng hai mặt phẳng này khác nhau. Vậy theo phần 1, ba đường thẳng có một điểm chung.
:::

::: solution exr:vebl-complex-spread
1. Các đường thẳng của khung trải là các không gian con có số chiều $1$ của $\mathbb{F}_9^2$. Một trong các không gian con đó là $x_1 = x_2 = 0$, các bội của $(0, 1)$. Mỗi không gian con khác được sinh ra bởi đúng một vectơ $(1, c + di)$. Đây là vectơ $(1, 0, c, d)$ trên $\mathbb{F}_3$. Tích của vectơ này với $i$ là $(i, -d + ci)$, và đây là $(0, 1, -d, c)$. Hai vectơ này sinh ra không gian con trên $\mathbb{F}_3$.
2. Điểm này tương ứng với vectơ $(1 + i, 1)$. Ta cần $(1 + i)(c + di) = 1$. Vì $(1 + i)(1 - i) = 2$, nghịch đảo của $1 + i$ là $(1 - i) / 2 = 2(1 - i) = 2 + i$. Vậy $c = 2$ và $d = 1$. Kiểm tra: $(1, 0, 2, 1) + (0, 1, -1, 2) = (1, 1, 1, 0)$.
3. Thay $\mathbb{F}_9$ bằng $\mathbb{C} = \{a + bi : a, b \in \mathbb{R}\}$. Cùng phép tính đó cho thấy các đường thẳng là các không gian con có số chiều $1$ của $\mathbb{C}^2$. Mỗi vectơ khác không của $\mathbb{C}^2$ thuộc đúng một không gian con trong số đó. Vậy các đường thẳng này là một khung trải gồm các đường thẳng. Hai đường thẳng của khung trải này không có điểm chung, và hai đường thẳng trong một mặt phẳng cắt nhau. Vậy hai đường thẳng của khung trải này không bao giờ nằm trong một mặt phẳng.
:::

::: solution exr:vebl-spread-count
1. Các số là $8$, $2$ và $1$, với mỗi cách chọn các đường thẳng.
2. Mỗi khung trải nằm trong $30$ bộ đóng gói.
3. Một khung trải có $5$ đường thẳng, nên có $56 \cdot 5 = 280$ cặp gồm một đường thẳng và một khung trải chứa đường thẳng đó. Số này là $35 \cdot 8$. Một đường thẳng cắt $3 \cdot 6 = 18$ đường thẳng khác, nên đường thẳng đó rời nhau với $35 - 1 - 18 = 16$ đường thẳng. Số cặp gồm một khung trải và hai đường thẳng có thứ tự của khung trải đó là $56 \cdot 5 \cdot 4 = 1120 = 35 \cdot 16 \cdot 2$. Chương trình cũng tìm thấy rằng có $6$ đường thẳng rời nhau với hai đường thẳng rời nhau cho trước. Với ba đường thẳng theo một thứ tự, ta được $56 \cdot 5 \cdot 4 \cdot 3 = 3360 = 35 \cdot 16 \cdot 6 \cdot 1$. Một bộ đóng gói có $7$ khung trải, và $240 \cdot 7 = 1680 = 56 \cdot 30$.
:::

::: solution exr:vebl-not-a-space
1. Năm hàng của ngày 1 chứa mỗi nữ sinh một lần, và các hàng của mỗi ngày khác cũng vậy. Ta chỉ ra rằng mỗi cặp đi cùng nhau. Với một cặp nữ sinh từ $1$ đến $7$, xét hiệu của hai số theo môđun $7$. Hiệu này là $\pm 1$, $\pm 2$ hoặc $\pm 3$, và hiệu này không thay đổi từ ngày này sang ngày khác. Các cặp của hàng $\{2, 3, 5\}$ có các hiệu $1$, $2$ và $3$, mỗi loại một cặp. Trong bảy ngày, mỗi cặp đó lần lượt trở thành từng cặp trong bảy cặp cùng loại. Với các nữ sinh từ $8$ đến $14$, các cặp $\{10, 11\}$, $\{12, 14\}$ và $\{9, 13\}$ của ngày 1 có các hiệu $1$, $2$ và $4 = -3$. Với một cặp $\{a, 7 + b\}$ với $a, b$ từ $1$ đến $7$, lấy $b - a$ theo môđun $7$. Bảy cặp $\{1, 8\}$, $\{6, 14\}$, $\{4, 13\}$, $\{7, 10\}$, $\{7, 11\}$, $\{4, 9\}$ và $\{6, 12\}$ của ngày 1 có các giá trị $0, 1, 2, 3, 4, 5, 6$. Nữ sinh $15$ đi cùng $1$ và $8$ vào ngày 1, và vì vậy đi cùng mỗi nữ sinh khác một lần. Vậy mỗi cặp xuất hiện ít nhất một lần. Có $105$ cặp và $35 \cdot 3 = 105$ chỗ cho các cặp, nên mỗi cặp xuất hiện đúng một lần.
2. Các hàng chứa $1, 2$ và chứa $8, 14$ là $\{1, 2, 4\}$ ở ngày 7 và $\{4, 8, 14\}$ ở ngày 5. Hai hàng này cắt nhau tại $4$. Các hàng chứa $1, 8$ và chứa $2, 14$ là $\{1, 8, 15\}$ ở ngày 1 và $\{2, 11, 14\}$ ở ngày 6. Hai hàng này không có nữ sinh chung. Vậy V2 sai với $A = 1$, $B = 2$, $C = 8$, $E = 14$.
3. Không. Trong $\mathbf{P}^3(\mathbb{F}_2)$, tiên đề V2 đúng theo @prop:vebl-linear, và điều này không phụ thuộc vào tên của các điểm.
:::

::: solution exr:vebl-lean-line
```lean
import Mathlib

open Projectivization

theorem mem_line_iff {K V : Type*} [DivisionRing K] [AddCommGroup V] [Module K V]
    (u v w : V) (hu : u ≠ 0) (hv : v ≠ 0) (hw : w ≠ 0) :
    mk K w hw ∈ Subspace.span {mk K u hu, mk K v hv} ↔
      ∃ a b : K, a • u + b • v = w := by
  have hs : Subspace.span {mk K u hu, mk K v hv} =
      (Submodule.span K {u, v}).projectivization := by
    apply le_antisymm
    · rw [Subspace.span_le_subspace_iff]
      rintro _ (rfl | rfl)
      · exact (Submodule.mk_mem_projectivization_iff _ hu).2
          (Submodule.subset_span (by simp))
      · exact (Submodule.mk_mem_projectivization_iff _ hv).2
          (Submodule.subset_span (by simp))
    · rw [← Subspace.submodule.le_iff_le, Submodule.projectivization,
        OrderIso.apply_symm_apply, Submodule.span_le]
      rintro _ (rfl | rfl)
      · exact (Subspace.mem_submodule_iff _ hu).2
          (Subspace.subset_span _ (by simp))
      · exact (Subspace.mem_submodule_iff _ hv).2
          (Subspace.subset_span _ (by simp))
  rw [hs, Submodule.mk_mem_projectivization_iff, Submodule.mem_span_pair]
```

Phần thứ nhất chỉ ra hai bao hàm thức giữa các không gian con. Trong mỗi bao hàm thức, chỉ cần xét hai điểm, hoặc hai vectơ.
:::

::: solution exr:vebl-partial-spread
1. Hai đường thẳng của một mặt phẳng có một điểm chung, nên hai đường thẳng đó không rời nhau.
2. Giả sử có mười đường thẳng rời nhau. Các đường thẳng này phủ $30$ điểm, nên bỏ sót một điểm $P$. Cho $H$ là một siêu phẳng không chứa $P$. Ví dụ, cho $H$ là không gian con được sinh ra bởi bốn điểm còn lại của một cơ sở chứa $P$. Siêu phẳng này có $15$ điểm, và mọi điểm đó đều được phủ. Nếu $a$ đường thẳng trong số các đường thẳng đó nằm trong $H$, thì $10 - a$ đường thẳng còn lại có một điểm trong $H$. Vậy $15 = 3a + (10 - a) = 10 + 2a$. Nhưng $15$ là số lẻ, và đây là một mâu thuẫn.
3. Cho $U$ là một không gian con có số chiều $2$ của $\mathbb{F}_8$ trên $\mathbb{F}_2$. Không gian $U \oplus \mathbb{F}_8$ có số chiều $5$. Với $s \in \mathbb{F}_8$, cho $L_s = \{(x, sx) : x \in U\}$, và cho $L = \{(0, y) : y \in U\}$. Đây là chín không gian con có số chiều $2$. Nếu một vectơ $(x, y)$ với $x \ne 0$ thuộc $L_s$, thì $s = y / x$. Vậy vectơ đó chỉ thuộc một trong các $L_s$, và không thuộc $L$. Một vectơ khác không $(0, y)$ không thuộc $L_s$ nào. Vậy chín đường thẳng này rời nhau.
:::

::: solution exr:vebl-three-points
1. Nếu một trong các phần tử $A, B, C$ là $0$, thì phát biểu rõ ràng theo định nghĩa. Nếu $A = B$, thì vế trái là $C$. Vế phải là $A + (A + C)$. Với $C = A$, vế phải là $A = C$. Với $C \ne A$, điểm thứ ba của đường thẳng qua $A$ và $A + C$ là $C$. Trường hợp $B = C$ cũng như vậy do tính đối xứng, vì $A + B = B + A$. Nếu $A = C$, thì cả hai vế là $A + (A + B)$ theo một thứ tự nào đó. Bây giờ giả sử ba điểm khác nhau. Nếu ba điểm này cùng nằm trên một đường thẳng, thì $A + B = C$ và $B + C = A$, và cả hai vế là $0$.

Còn lại trường hợp $A, B, C$ không cùng nằm trên một đường thẳng. Bốn điểm $A$, $A + B$, $B + C$, $C$ khác nhau. Đường thẳng qua $A$ và $A + B$ và đường thẳng qua $B + C$ và $C$ cắt nhau tại $B$. Vậy theo V2, đường thẳng $k$ qua $A$ và $B + C$ cắt đường thẳng $m$ qua $A + B$ và $C$. Đây là bước cần V2. Các điểm của $k$ là $A$, $B + C$ và $A + (B + C)$. Các điểm của $m$ là $A + B$, $C$ và $(A + B) + C$. Điểm $A$ không nằm trên $m$, vì nếu không thì $m = AB$ chứa $C$. Điểm $C$ không nằm trên $k$, vì nếu không thì $k = BC$ chứa $A$. Điểm $B + C$ không nằm trên $m$, vì nếu không thì $m = BC$ chứa $A + B$, và khi đó $BC$ và $AB$ cắt nhau tại $A + B \ne B$. Tương tự, $A + B$ không nằm trên $k$. Vậy điểm chung là điểm thứ ba của cả hai đường thẳng, và hai tổng bằng nhau.

2. Theo phần 1, tập $V$ là một nhóm. Nhóm này giao hoán, và $A + A = 0$ với mọi $A$. Vậy $V$ là một không gian vectơ trên $\mathbb{F}_2$ với $0 \cdot A = 0$ và $1 \cdot A = A$. Một không gian con có số chiều $1$ là $\{0, A\}$, và ta lấy không gian con này làm điểm $A$. Không gian con được sinh ra bởi hai điểm khác nhau $A$ và $B$ là $\{0, A, B, A + B\}$, và các điểm của không gian con này là các điểm của đường thẳng $AB$. Vậy $\mathcal{P} = \mathbf{P}(V)$.
:::

::: solution exr:vebl-infinite
1. Theo @thm:vebl-basis, $U$ có một cơ sở $B$. Điểm $P$ không thuộc $\langle B \rangle$, nên theo bước đầu tiên trong chứng minh của định lý đó, $B \cup \{P\}$ là một tập độc lập. Mở rộng tập này thành một cơ sở $B'$ của $\mathcal{P}$, và cho $H$ là không gian con được sinh ra bởi $B' \setminus \{P\}$. Khi đó $U \subseteq H$. Vì $B'$ là độc lập, $P \notin H$. Ngoài ra $\langle H, P \rangle = \mathcal{P}$. Nếu $H$ là tập rỗng, thì $\mathcal{P} = \{P\}$, và $H$ là một siêu phẳng. Giả sử $H$ có ít nhất một điểm. Một không gian con lớn hơn $H$ chứa một điểm $Q \notin H$. Theo phần 2 của @lem:vebl-join, không gian con đó chứa $\langle H, Q \rangle = \langle H, P \rangle = \mathcal{P}$. Vậy $H$ là một siêu phẳng.
2. Lấy mọi siêu phẳng chứa $U$. Giao của các siêu phẳng này chứa $U$. Nếu $P$ là một điểm không thuộc $U$, thì theo phần 1, một trong các siêu phẳng đó không chứa $P$. Vậy giao là $U$.
3. Các đa thức với $p(t) = 0$ tạo thành một không gian con tuyến tính $V_t$ của $V$. Hằng số $1$ không thuộc $V_t$, và mỗi $p$ là $p(t)$ cộng với một phần tử của $V_t$. Vậy $V_t$ và các hằng số sinh ra $V$, và $H_t$ là một siêu phẳng, như trong phần 1. Một đa thức $p \ne 0$ chỉ có hữu hạn nghiệm, nên $[p]$ không nằm trong mọi $H_t$. Các điểm nằm trong $H_{t_1}, \dots, H_{t_r}$ là các bội của $(x - t_1) \cdots (x - t_r)$, và các bội này tạo thành một không gian có số chiều vô hạn.
:::

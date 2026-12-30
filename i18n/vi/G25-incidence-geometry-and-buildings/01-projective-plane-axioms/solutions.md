---
title: "Lời giải"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/solutions.md
source_hash: "dea018b6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plax-opening
1. Nhiều nhất $6^2 - 6 + 1 = 31$. Có một bộ bài như vậy, vì $\mathbf{P}^2(\mathbb{F}_5)$ có cấp $5$ và có $31$ đường thẳng.
2. Mỗi lá có mặt trời và hai hình của riêng nó, nên có $1 + 7 \cdot 2 = 15$ hình. Quy tắc “không hình nào có trên mọi lá” không được thỏa.
3. Khẳng định rằng hai hình bất kỳ cùng có mặt trên đúng một lá. Khẳng định này sai với $\frac{8 \cdot 7}{2} = 28$ cặp hình trên lá bị mất.
:::

::: answer chk:plax-graph
1. Điểm $2$ nằm trên $L_1 = \{1, 2, 4\}$, $L_2 = \{2, 3, 5\}$ và $L_6 = \{6, 0, 2\}$. Các đường thẳng này cắt $L_0$ tại các điểm $1$, $3$ và $0$. Vậy có ba đường đi: $2, L_1, 1, L_0$, rồi $2, L_2, 3, L_0$, và $2, L_6, 0, L_0$.
2. Các điểm $(1, 1)$ và $(2, 2)$ có khoảng cách $4$, và không khoảng cách nào lớn hơn, nên đường kính là $4$. Không có tam giác, vì hai trong ba cạnh sẽ là hai hàng hoặc sẽ là hai cột, và chúng không cắt nhau. Hai hàng và hai cột cho một chu trình có độ dài $8$. Vậy chu vi vòng là $8$.
3. Với hai điểm, đó là P1, và với hai đường thẳng, đó là P2.
:::

::: answer chk:plax-linear
1. Nó là một gần chùm với đường thẳng dài và $12$ đường thẳng ngắn, nên nó có $13$ đường thẳng.
2. Theo định lý, nó là một mặt phẳng xạ ảnh hoặc một gần chùm. Một gần chùm với bảy điểm có một đường thẳng với sáu điểm. Vậy nó là một mặt phẳng với bảy điểm. Theo @thm:rpp-counts, cấp của nó là $2$, và theo @prop:rpp-fano, nó là mặt phẳng Fano.
3. Ở bước đầu tiên, bước chỉ ra rằng không đường thẳng nào chứa mọi điểm và không điểm nào nằm trên mọi đường thẳng. Với $b = 1$, không gian này là một đường thẳng với cả $v$ điểm, và $b < v$.
:::

::: answer chk:plax-moulton
1. Công thức @eq:plax-bend với $x_1 = -1$, $y_1 = 1$, $x_2 = 1$, $y_2 = -1$ cho $a = \frac{1 - 2}{1 + 2} = -\frac13$. Khi đó $1 = m(-1 + \frac13)$ cho $m = -\frac32$. Đường thẳng là $y = -\frac32 (x + \frac13)$ ở phía trên trục và $y = -\frac34 (x + \frac13)$ ở phía dưới.
2. Đường thẳng này có hệ số góc $m = -\frac43$ và điểm gãy ứng với $a = 0$. Nó là $y = -\frac43 x$ với $y \ge 0$ và $y = -\frac23 x$ với $y \le 0$.
3. Phép nối không còn đúng. Nửa dưới của mỗi đường thẳng sẽ nằm trên trục, nên không đường thẳng nào có hệ số góc âm có một điểm ở phía dưới trục. Các điểm $(0, 2)$ và $(3, -1)$ không có đường thẳng chung.
:::

::: answer chk:plax-free
1. Trong mặt phẳng Fano, hai điểm bất kỳ đã có một đường thẳng chung và hai đường thẳng bất kỳ đã có một điểm chung, nên không có gì được thêm: $F(X) = X$. Với ba điểm không có đường thẳng nào, giai đoạn $1$ thêm ba đường thẳng, và hai đường bất kỳ trong số đó đã cắt nhau. Vậy bổ sung tự do là tam giác, với ba điểm và ba đường thẳng.
2. Trong mặt phẳng Fano, ba điểm chéo nằm trên một đường thẳng thứ bảy. Trong giai đoạn $2$ chỉ có sáu đường thẳng, và không đường thẳng nào chứa hai trong các điểm chéo.
3. Một tập hữu hạn có một phần tử có độ cao lớn nhất. Một tập vô hạn không nhất thiết có. Chẳng hạn toàn bộ mặt phẳng $F(X)$ thỏa các điều kiện khác của một cấu hình khép.
:::

::: answer chk:plax-subplanes
1. Với $m = 2$, định lý đòi hỏi $n = 4$ hoặc $n \ge 6$, nên $n = 9$ được phép. Với $m = 4$, định lý đòi hỏi $n = 16$ hoặc $n \ge 20$, nên $n = 9$ bị loại trừ.
2. Mặt phẳng có $m^4 + m^2 + 1$ điểm. Mỗi điểm không thuộc mặt phẳng con nằm trên đúng một đường thẳng của nó, và một điểm của mặt phẳng con nằm trên $m + 1$ đường thẳng của nó. Vậy số cần tìm là $m^4 + m^2 + 1 - (m^2 + m + 1) = m^4 - m$.
3. Với $x, y, z$ thực, hai phương trình là $x + z = 0$ và $y + z = 0$. Vậy điểm đó là $[1 : 1 : -1]$.
:::

::: answer chk:plax-central
1. Các điểm có $x = 0$ bất động, nên đường thẳng này là trục. Tâm là $[1 : 0 : 0]$, vì các đường thẳng $by + cz = 0$ được cố định. Tâm không nằm trên trục, nên ánh xạ là một phép vị tự xạ ảnh.
2. Nó là phép đồng nhất. Một phép cộng tuyến $\ne 1$ với trục $l$ có nhiều nhất một điểm bất động ngoài $l$, theo @thm:plax-axis-centre.
3. Ba, mỗi phép ứng với một điểm của trục. Cho $C$ nằm trên trục $l$. Một đường thẳng $\ne l$ qua $C$ có thêm hai điểm, và một phép elation phải đổi chỗ chúng. Vậy có nhiều nhất một phép elation cho mỗi tâm. Trong tọa độ, các ánh xạ $[x : y : z] \mapsto [x + sz : y + tz : z]$ cho ba phép.
:::

::: answer chk:plax-involutions
1. Nó biến $L_i$ thành $\{2i, 2i + 2, 2i + 6\} = L_{2i - 1}$ modulo $7$. Cấp của nó là $3$, vì $2^3 = 8 \equiv 1$. Điểm bất động duy nhất là $0$, vì $2i \equiv i$ cho $i = 0$. Đường thẳng duy nhất được cố định là $L_1 = \{1, 2, 4\}$. Phần 1 sai: điểm $0$ không nằm trên đường thẳng được cố định nào, và đường thẳng $L_1$ không chứa điểm bất động nào.
2. Không, vì $10$ không phải là một số chính phương. Theo @cor:plax-involution-order, mỗi phép đối hợp sẽ là một phép elation, vì $10$ là số chẵn.
3. Điểm $[1 : -1 : 0]$ được biến thành $[-1 : 1 : 0]$, tức là chính điểm đó. Một đường thẳng $ax + by + cz = 0$ qua nó có $a = b$. Phương trình của nó là $a(x + y) + cz = 0$, và phương trình này không đổi khi $x$ và $y$ đổi chỗ.
:::

::: answer chk:plax-map
1. Trong các Chương 7, 8 và 9, về các không gian cực và các đa giác suy rộng.
2. Số $n = 3$. Đồ thị liên thuộc của một mặt phẳng có đường kính $3$ và chu vi vòng $6$.
:::

## Bài tập

::: solution exr:plax-thirteen
Các hiệu của hai phần tử khác nhau của $\{0, 1, 3, 9\}$ là $1, 3, 9, 2, 8, 6$ và các số đối $12, 10, 4, 11, 5, 7$ của chúng modulo $13$. Vậy mỗi lớp dư trừ $0$ xuất hiện đúng một lần. Như trong @ex:plax-small-decks, hai lá bất kỳ có chung đúng một hình. Mỗi hình có trên bốn lá, nên không hình nào có trên mọi lá. Với $k = 4$, cận là $16 - 4 + 1 = 13$, nên bộ bài đầy đủ. Theo @prop:plax-deck, nó là một mặt phẳng xạ ảnh cấp $3$.
:::

::: solution exr:plax-pencil-five
Các đường thẳng là $\{1, 2, 3, 4\}$, $\{1, 5\}$, $\{2, 5\}$, $\{3, 5\}$, $\{4, 5\}$. Đường thẳng duy nhất không chứa $5$ là đường thẳng dài, và $r_5 = 4 = k_L$. Điểm $1$ nằm trên hai đường thẳng, và các đường thẳng không chứa nó là $\{2, 5\}$, $\{3, 5\}$, $\{4, 5\}$, mỗi đường có hai điểm. Với các điểm $2, 3, 4$, mọi thứ cũng như với $1$.
:::

::: solution exr:plax-ngon
Đồ thị liên thuộc là một chu trình với $2n$ đỉnh: điểm $0$, đường thẳng $\{0, 1\}$, điểm $1$, và cứ thế. Vậy chu vi vòng là $2n$ và đường kính là $n$. Với $n = 3$, đường kính là $3$ và chu vi vòng là $6$. Mệnh đề đòi hỏi ít nhất ba điểm trên mỗi đường thẳng, còn ở đây mỗi đường thẳng có hai điểm. Tam giác không thỏa P3.
:::

::: solution exr:plax-fano-elations
Một phép elation có một tâm $C$ trên $L_0$. Mỗi đường thẳng trong hai đường thẳng khác qua $C$ được cố định, và hai điểm khác $C$ của nó không bất động. Vậy chúng đổi chỗ cho nhau. Các đường thẳng qua $0$ là $L_0$, $L_4 = \{4, 5, 0\}$ và $L_6 = \{6, 0, 2\}$, các đường thẳng qua $1$ là $L_0$, $L_1 = \{1, 2, 4\}$ và $L_5 = \{5, 6, 1\}$, và các đường thẳng qua $3$ là $L_0$, $L_2 = \{2, 3, 5\}$ và $L_3 = \{3, 4, 6\}$. Vậy có nhiều nhất ba phép elation:
$$ C = 0 \colon \ (2 \ 6)(4 \ 5), \qquad C = 1 \colon \ (2 \ 4)(5 \ 6), \qquad C = 3 \colon \ (2 \ 5)(4 \ 6) . $$
Cả ba là phép cộng tuyến. Phép thứ nhất đổi chỗ $L_1 = \{1, 2, 4\}$ với $L_5 = \{1, 6, 5\}$ và $L_2 = \{2, 3, 5\}$ với $L_3 = \{6, 3, 4\}$, và nó cố định $L_0$, $L_4$ và $L_6$. Phép thứ hai đổi chỗ $L_4$ với $L_6$ và $L_2$ với $L_3$. Phép thứ ba đổi chỗ $L_4$ với $L_6$ và $L_1$ với $L_5$. Cùng với $1$, chúng tạo thành một nhóm bốn phần tử, và mỗi phần tử trừ $1$ có cấp $2$.
:::

::: solution exr:plax-moulton-join
Với đường thẳng thứ nhất, @eq:plax-bend cho $a = \frac{3 \cdot 4 + 2 \cdot 0}{3 + 2} = \frac{12}{5}$, và $3 = m(0 - \frac{12}{5})$ cho $m = -\frac54$. Kiểm tra: phía dưới trục, hệ số góc là $-\frac58$, và $-\frac58 (4 - \frac{12}{5}) = -1$. Với đường thẳng thứ hai, $a = \frac{1 \cdot 2 + 2 \cdot 0}{1 + 2} = \frac23$ và $m = -\frac32$. Kiểm tra: $-\frac34 (2 - \frac23) = -1$.

Phía trên trục, hai đường thẳng là $y = 3 - \frac54 x$ và $y = 1 - \frac32 x$. Chúng bằng nhau khi $\frac14 x = -2$, tức là khi $x = -8$, và khi đó $y = 13$. Điểm này ở phía trên trục, nên điểm chung là $(-8, 13)$. Không có điểm chung nào khác, vì hai đường thẳng có hệ số góc khác nhau.
:::

::: solution exr:plax-six-seven
Không đường thẳng nào có sáu điểm, vì $b = 7$. Nếu một đường thẳng có năm điểm, thì không gian này là một gần chùm với sáu đường thẳng. Giả sử một đường thẳng $L$ có bốn điểm, và cho $p$ và $q$ là hai điểm còn lại. Đường thẳng $pq$ chứa nhiều nhất một điểm của $L$. Nếu nó chứa một điểm, thì ba điểm khác của $L$ được nối với $p$ và với $q$ bằng sáu đường thẳng khác nhau có hai điểm, và $b = 1 + 1 + 6 = 8$. Nếu nó không chứa điểm nào, thì $b = 1 + 1 + 8 = 10$. Vậy mỗi đường thẳng có hai hoặc ba điểm. Cho $s$ là số đường thẳng có ba điểm. Đếm $15$ cặp điểm, ta được $3s + (7 - s) = 15$, nên $s = 4$.

Một điểm $p$ nằm trên nhiều nhất hai đường thẳng có ba điểm, vì mỗi đường này chứa hai điểm khác, và có năm điểm khác. Bốn đường thẳng có $12$ quan hệ liên thuộc với sáu điểm, nên mỗi điểm nằm trên đúng hai đường trong số đó. Có $6$ cặp trong bốn đường thẳng này, và mỗi điểm cho một cặp. Hai đường thẳng có nhiều nhất một điểm chung. Vậy mỗi cặp trong bốn đường thẳng cắt nhau tại đúng một trong sáu điểm.

Vậy có thể đặt tên sáu điểm bằng các cặp $\{i, j\}$ với $1 \le i < j \le 4$, và đường thẳng $i$ chứa ba cặp có $i$. Ba đường thẳng còn lại nối các cặp rời nhau: $\{1, 2\}$ với $\{3, 4\}$, $\{1, 3\}$ với $\{2, 4\}$, và $\{1, 4\}$ với $\{2, 3\}$. Đây là một không gian tuyến tính với bảy đường thẳng, và mọi không gian như vậy có dạng này. Bạn thấy nó như bốn đường thẳng ở vị trí tổng quát với sáu điểm chung của chúng, cùng với ba đường chéo.
:::

::: solution exr:plax-moulton-factor
1. Thay $\psi$ trong chứng minh của @thm:plax-moulton bằng $\psi(y) = y$ với $y \ge 0$ và $\psi(y) = \frac{y}{c}$ với $y \le 0$. Đây là một song ánh tăng nghiêm ngặt. Một điểm nằm trên đường gãy với $m$ và $a$ khi và chỉ khi $\psi(y) = m(x - a)$. Không có gì khác thay đổi.
2. Cho $\rho(x, y) = (-x, -y)$. Nó biến các đường thẳng đứng thành các đường thẳng đứng và các đường thẳng có hệ số góc $m \ge 0$ thành các đường thẳng có hệ số góc $m$. Cho $(x, y)$ nằm trên đường gãy của $M_c$ với $m$ và $a$, và cho $(x', y') = (-x, -y)$. Nếu $y \ge 0$, thì $y' \le 0$ và $y' = -m(-x' - a) = m(x' + a)$. Nếu $y \le 0$, thì $y' \ge 0$ và $y' = cm(x' + a)$. Vậy $(x', y')$ nằm trên đường thẳng có hệ số góc trên $m' = cm$, điểm gãy ứng với $-a$ và hệ số góc dưới $m = \frac1c m'$. Đây là một đường thẳng của $M_{1/c}$. Mỗi đường gãy của $M_{1/c}$ đều đạt được, với $m = \frac{m'}{c}$. Vậy $\rho$ là một đẳng cấu.
:::

::: solution exr:plax-moulton-desargues
1. Các đường thẳng $AA'$, $BB'$ và $CC'$ là $y = 1 + \frac{x}{3}$, $y = 2 + \frac{2x}{3}$ và $y = \frac92 + \frac{3x}{2}$, và tất cả đều chứa $(-3, 0)$. Đường thẳng $BC$ là $y = 2$ và $B'C'$ là $y = \frac72 + \frac{x}{2}$, nên $P = BC \cap B'C' = (-3, 2)$. Đường thẳng $CA$ là $y = 1 - \frac{3x}{5}$ và $C'A'$ là $y = \frac{11}{4} - \frac{x}{4}$, nên $Q = CA \cap C'A' = (-5, 4)$. Đường thẳng $AB$ là $x = 0$ và $A'B'$ là $y = x - 1$, nên $R = AB \cap A'B' = (0, -1)$. Các điểm $P, Q, R$ nằm trên $y = -x - 1$.
2. Các đường thẳng $AA'$, $BB'$, $CC'$, $BC$, $B'C'$, $AB$ và $A'B'$ thẳng đứng hoặc có hệ số góc $\ge 0$. Vậy chúng cũng là các đường thẳng của mặt phẳng Moulton. Các đường thẳng $CA$ và $C'A'$ có hệ số góc âm. Trong mặt phẳng Moulton chúng bị gãy, nhưng chỉ ở phía dưới trục. Các điểm $C, A, C', A'$ và $Q$ ở phía trên trục, nên $Q$ vẫn là điểm chung. Đường thẳng của mặt phẳng Moulton qua $P$ và $Q$ có hệ số góc $-1$ và điểm gãy $(-1, 0)$. Phía dưới trục, nó là $y = -\frac12 (x + 1)$, và tại $x = 0$ nó có $y = -\frac12$. Vậy $R = (0, -1)$ không nằm trên nó.
:::

::: solution exr:plax-free-diagonal
Cho $E_1, E_2, E_3$ là các điểm chéo, và giả sử chúng nằm trên một đường thẳng $h$ của $F$. Sáu đường thẳng, mỗi đường nối hai trong bốn điểm $A, B, C, D$, là khác nhau, vì không có ba điểm nào trong bốn điểm này nằm trên một đường thẳng. Bảy điểm $A, B, C, D, E_1, E_2, E_3$ cũng khác nhau. Chẳng hạn, nếu $E_1 = A$ thì $A$ nằm trên $CD$. Và $E_1 = E_2$ sẽ nằm trên $AB$ và trên $AC$, nên nó sẽ là $A$. Đường thẳng $h$ không phải là đường nào trong sáu đường đó: đường thẳng $AB$ chứa $E_1 = AB \cap CD$. Nếu nó cũng chứa $E_2 = AC \cap BD$, thì $E_2$ sẽ là $AB \cap AC = A$, nhưng $A$ không nằm trên $BD$. Do đối xứng, điều đó cũng đúng với các đường thẳng khác. Vậy ta có bảy điểm và bảy đường thẳng. Mỗi đường thẳng chứa ba trong bảy điểm này. Mỗi điểm nằm trên ba trong bảy đường thẳng này: $A$ trên $AB, AC, AD$, và $E_1$ trên $AB, CD, h$. Đây là một cấu hình khép của $F$. Theo @thm:plax-free, nó nằm trong cấu hình ban đầu, nhưng cấu hình này không có đường thẳng nào. Đây là một mâu thuẫn.
:::

::: solution exr:plax-stages
Phép kiểm thử `TestFreeStages` tính các số:

| Giai đoạn | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $v$ | 4 | 4 | 7 | 7 | 13 | 13 | 295 |
| $b$ | 0 | 6 | 6 | 9 | 9 | 33 | 33 |

Trong mỗi giai đoạn, $2(v + b) - f = 8$. Với giai đoạn $0$, đây là $2 \cdot 4 - 0$. Mỗi đường thẳng mới chứa đúng hai điểm của giai đoạn trước, và mỗi điểm mới nằm trên đúng hai đường thẳng. Vậy một phần tử mới thêm $2$ vào $2(v + b)$ và thêm $2$ vào $f$, và số này không đổi. Với mặt phẳng Fano, nó là $2 \cdot 14 - 21 = 7$.
:::

::: solution exr:plax-ninety-one
Phép kiểm thử `TestCyclicPlanes` xác nhận các tiên đề. Mỗi đường thẳng có mười điểm, nên cấp là $9$, và quả thật $81 + 9 + 1 = 91$. Vì $7$ là ước của $91$, ta có thể xét các lớp dư modulo $7$. Mười số $0, 1, 3, 9, 27, 49, 56, 61, 77, 81$ là $0, 1, 3, 2, 6, 0, 0, 5, 0, 4$ modulo $7$. Vậy lớp dư $0$ xuất hiện bốn lần và mỗi lớp dư khác xuất hiện một lần. Vậy mỗi đường thẳng chứa bốn điểm của một lớp modulo $7$ và một điểm của mỗi lớp khác.

Cho $S$ là một trong bảy lớp. Nó có $13$ điểm. Một đường thẳng chứa hai điểm trong số đó thì chứa bốn điểm, và có $13$ đường thẳng như vậy, mỗi đường ứng với một $i$ trong một lớp modulo $7$. Vậy $S$ cùng với các đường thẳng này là một không gian tuyến tính với $v = b = 13$, và không đường thẳng nào chứa $12$ điểm của nó. Theo @thm:plax-de-bruijn-erdos, nó là một mặt phẳng xạ ảnh, và cấp của nó là $3$. Nó là một mặt phẳng con, và $9 = 3^2$, nên nó là một mặt phẳng con Baer theo @thm:plax-bruck. Bảy lớp rời nhau, và hợp của chúng là tập mọi điểm.
:::

::: solution exr:plax-dual-elations
1. Đối ngẫu của một phép elation với trục $l$ là một phép elation của mặt phẳng đối ngẫu với tâm $l$. Vậy đây là đối ngẫu của phần 1 của @thm:plax-elation-group.
2. Sau một phép đổi tọa độ, ta có thể giả sử $C = [0 : 0 : 1]$. Các phép vị tự xạ ảnh $[x : y : z] \mapsto [x : y : 2z]$, với trục $z = 0$, và $[x : y : z] \mapsto [2x : 2y : z + x]$ có tâm $C$. Phép thứ hai cố định một điểm $[x : y : z]$ có $2z = z + x$, nên trục của nó là $z = x$, và $C$ không nằm trên trục này. Ánh xạ thứ nhất sau ánh xạ thứ hai là $[x : y : z] \mapsto [2x : 2y : 2z + 2x] = [x : y : z + x]$. Nó cố định các điểm có $x = 0$, nên trục của nó là $x = 0$. Đường thẳng này chứa $C$, nên tích là một phép elation.
:::

::: solution exr:plax-normal
1. Cho $\alpha \in E_C$ và $\alpha \ne 1$. Ánh xạ $\beta \alpha \beta^{-1}$ cố định mỗi điểm $\beta(P)$ với $P$ trên $l$. Đây là mọi điểm của $\beta(l) = l$. Nó cố định mỗi đường thẳng $\beta(m)$ với $m$ qua $C$, và đây là mọi đường thẳng qua $\beta(C)$. Điểm $\beta(C)$ nằm trên $l$. Vậy $\beta \alpha \beta^{-1}$ thuộc $E_{\beta(C)}$. Điều này cho thấy $\beta E_C \beta^{-1} \subseteq E_{\beta(C)}$. Áp dụng điều này cho $\beta^{-1}$ và điểm $\beta(C)$, ta được bao hàm thức còn lại. Nhóm $E$ là hợp của các nhóm $E_C$, nên $\beta E \beta^{-1} = E$.
2. Các ánh xạ $\tau_{s,t} \colon [x : y : z] \mapsto [x + sz : y + tz : z]$ với $s, t \in F$ cố định mỗi điểm có $z = 0$, và $\tau_{s,t}$ với $(s, t) \ne (0, 0)$ có tâm $[s : t : 0]$, như trong @ex:plax-elation-three. Cho $\alpha \in E$ và cho $\alpha([0 : 0 : 1]) = [s : t : 1]$. Khi đó $\tau_{s,t}^{-1} \alpha$ thuộc $E$ và cố định $[0 : 0 : 1]$, điểm này không nằm trên $l$. Vậy nó là $1$, và $\alpha = \tau_{s,t}$. Vậy $E = \{ \tau_{s,t} : s, t \in F \}$, và $E_C = \{ \tau_{s,0} : s \in F \}$.
:::

::: solution exr:plax-chain
Cho $n_i$ là cấp của $\Pi_i$. Khi đó $n_0 \ge 2$, và $n_{i+1} \ge n_i^2$ theo @thm:plax-bruck. Vậy $n_i \ge 2^{2^i}$ bằng quy nạp, và $n = n_k \ge 2^{2^k}$. Để có dấu bằng, lấy $\mathbf{P}^2(\mathbb{F}_q)$ với $q = 2^{2^k}$. Trường có $2^{2^{i+1}}$ phần tử chứa trường có $2^{2^i}$ phần tử, vì $2^i$ là ước của $2^{i+1}$. Vậy các mặt phẳng trên các trường có $2, 4, 16, \dots, 2^{2^k}$ phần tử là một dãy như vậy, như trong @ex:plax-baer-field.
:::

::: solution exr:plax-fisher
Phần tử của $N N^T$ tại hai điểm $p$ và $q$ là số đường thẳng chứa cả hai. Nó là $r_p$ khi $p = q$ và là $1$ khi $p \ne q$. Vậy
$$ x^T N N^T x = \sum_p r_p x_p^2 + \sum_{p \ne q} x_p x_q = \sum_p (r_p - 1) x_p^2 + \Bigl( \sum_p x_p \Bigr)^2 . $$
Vì $b \ge 2$, không đường thẳng nào chứa mọi điểm, như trong chứng minh của @thm:plax-de-bruijn-erdos. Giả sử chỉ có một đường thẳng $L$ đi qua $p$. Có một điểm $q$ không nằm trên $L$, và đường thẳng $pq$ là một đường thẳng thứ hai qua $p$. Vậy $r_p \ge 2$ với mỗi $p$, và tổng dương với $x \ne 0$. Vậy $N^T x \ne 0$ với $x \ne 0$. Vậy $v$ hàng của $N$ là các vectơ độc lập tuyến tính trong $\mathbb{R}^b$, nên $v \le b$.
:::

::: solution exr:plax-two-baer
Cho $s$ là số điểm chung và $t$ là số đường thẳng chung. Đếm các cặp $(P, L)$ gồm một điểm $P$ của $\Pi_2$ và một đường thẳng $L$ của $\Pi_1$ với $P$ trên $L$.

Cho $L$ là một đường thẳng của $\Pi_1$. Nếu nó thuộc $\Pi_2$, nó chứa $m + 1$ điểm của $\Pi_2$, và nếu không thì nó chứa đúng một điểm, vì $\Pi_2$ là một mặt phẳng con Baer. Có $m^2 + m + 1$ đường thẳng trong $\Pi_1$, nên số cặp là $(m^2 + m + 1) + tm$. Bây giờ cho $P$ là một điểm của $\Pi_2$. Nếu nó thuộc $\Pi_1$, nó nằm trên $m + 1$ đường thẳng của $\Pi_1$, và nếu không thì nó nằm trên đúng một đường thẳng. Vậy số cặp là $(m^2 + m + 1) + sm$. Vậy $s = t$.
:::

::: solution exr:plax-homology-order
1. Tích của hai ánh xạ như vậy, và nghịch đảo của một ánh xạ như vậy, cố định mỗi điểm của $l$ và mỗi đường thẳng qua $C$. Vậy nó là $1$ hoặc là một phép vị tự xạ ảnh với trục này và tâm này. Cho $H$ là nhóm đó. Lấy một đường thẳng $m$ qua $C$. Nhóm $H$ tác động lên $n - 1$ điểm của $m$ không phải là $C$ và không nằm trên $l$. Theo @thm:plax-axis-centre, một phần tử cố định một trong các điểm này là $1$. Vậy mỗi quỹ đạo có $\lvert H \rvert$ điểm, và $\lvert H \rvert$ là ước của $n - 1$.
2. Lấy một đường thẳng $m \ne l$ qua $C$. Nhóm $E_C$ tác động lên $n$ điểm của $m$ không phải là $C$, và một phần tử $\ne 1$ không cố định điểm nào trong số đó. Vậy $\lvert E_C \rvert$ là ước của $n$.
3. Nhóm $E$ tác động lên $n^2$ điểm không nằm trên $l$, và một phần tử $\ne 1$ không cố định điểm nào trong số đó. Vậy $\lvert E \rvert$ là ước của $n^2$. Theo @exr:plax-normal, nó bằng $n^2$ với mỗi mặt phẳng $\mathbf{P}^2(\mathbb{F}_q)$ và đường thẳng $z = 0$. Một ánh xạ tuyến tính khả nghịch có thể đưa đường thẳng này tới một đường thẳng bất kỳ khác, nên điều đó cũng đúng với mỗi đường thẳng.
:::

::: solution exr:plax-lean-seven
Hai phép đếm của Mathlib cho $2^2 + 2 + 1$ và $2 + 1$.

```lean
import Mathlib

open Configuration

theorem seven_points {P L : Type*} [Membership P L] [ProjectivePlane P L]
    [Fintype P] [Finite L] (h : ProjectivePlane.order P L = 2) :
    Fintype.card P = 7 ∧ ∀ l : L, pointCount P l = 3 := by
  have : Finite P := Finite.of_fintype P
  refine ⟨?_, fun l => ?_⟩
  · rw [ProjectivePlane.card_points P L, h]; norm_num
  · rw [ProjectivePlane.pointCount_eq P l, h]
```
:::

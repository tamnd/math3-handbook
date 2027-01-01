---
title: "Ba tiên đề"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/02-vebl-axioms.md
source_hash: "debf8c5c"
translator: agent
reviewed_by: ""
---

Các tiên đề của một không gian là gì? Hai điểm bất kỳ phải có một đường thẳng nối chúng. Hai đường thẳng không nhất thiết cắt nhau, vì không gian có các đường thẳng chéo nhau. Nhưng hai đường thẳng trong một mặt phẳng phải cắt nhau, và đây là chỗ khó. Các tiên đề chỉ nói về điểm và đường thẳng, và từ "mặt phẳng" không có ở đó. Cách giải quyết là diễn đạt việc hai đường thẳng nằm trong một mặt phẳng bằng các đường thẳng khác. Hãy xem @fig:vebl-axiom. Nếu các đường thẳng $AB$ và $CE$ có một điểm chung, thì cả bốn điểm nằm trong một mặt phẳng, nên $AC$ và $BE$ cũng phải cắt nhau.

::: figure fig:vebl-axiom {fig=g25-vebl-axiom width=0.85}
Trái: tiên đề V2. Nếu $AB$ và $CE$ cắt nhau, thì $AC$ và $BE$ cắt nhau. Phải: dạng mà ta dùng nhiều nhất. Một đường thẳng cắt hai cạnh của một tam giác $PQR$ tại các điểm khác nhau không phải là $P$ thì cũng cắt cạnh thứ ba $QR$.
:::

::: definition def:vebl-space (Không gian xạ ảnh tổng hợp) {lean="none: Mathlib has only the projective space of a vector space; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
Một **không gian xạ ảnh tổng hợp** là một tập các điểm cùng với một số tập con được gọi là các đường thẳng, sao cho:

- V1: hai điểm khác nhau $A$ và $B$ nằm trên đúng một đường thẳng, và ta viết đường thẳng này là $AB$;
- V2: nếu $A, B, C, E$ là bốn điểm khác nhau và các đường thẳng $AB$ và $CE$ có một điểm chung, thì $AC$ và $BE$ có một điểm chung;
- V3: mỗi đường thẳng có ít nhất ba điểm.

Tiên đề V2 là **tiên đề Veblen-Young**.
:::

Theo V1, hai đường thẳng khác nhau có nhiều nhất một điểm chung. Ta nói rằng hai đường thẳng cắt nhau nếu chúng có một điểm chung. Vậy một đường thẳng cắt chính nó.

Nếu bốn điểm của V2 nằm trên một đường thẳng, thì V2 không nói gì mới. Nếu đúng ba điểm trong số đó cùng nằm trên một đường thẳng, thì một trong hai đường thẳng $AC$ và $BE$ là đường thẳng này, và đường thẳng kia có một trong ba điểm đó. Vậy hai đường thẳng $AC$ và $BE$ cắt nhau, và V2 nói về bốn điểm mà không có ba điểm nào nằm trên một đường thẳng.

::: proposition prop:vebl-linear (Không gian của một không gian vectơ) {lean="none: this library has not stated it yet"}
Cho $V$ là một không gian vectơ phải trên một vành chia $D$. Cho các điểm của $\mathbf{P}(V)$ là các không gian con có số chiều $1$ của $V$, và cho các đường thẳng của nó là các không gian con có số chiều $2$, mỗi không gian con được xem là tập các điểm của nó. Khi đó $\mathbf{P}(V)$ là một không gian xạ ảnh tổng hợp.
:::

::: proof
Ta viết $[v]$ cho điểm $\{ v \lambda : \lambda \in D \}$ với $v \ne 0$. Hai điểm $[u] \ne [v]$ sinh ra một không gian con có số chiều $2$, và mỗi không gian con có số chiều $2$ chứa cả hai điểm là không gian con này. Đây là V1. Đường thẳng qua $[u]$ và $[v]$ cũng chứa $[u + v]$, và điểm này khác cả hai điểm kia. Đây là V3.

Với V2, cho $A = [a]$, $B = [b]$, $C = [c]$, $E = [e]$ là bốn điểm khác nhau, và cho $[v]$ nằm trên $AB$ và trên $CE$. Khi đó
$$ v = a \alpha + b \beta = c \gamma + e \varepsilon $$ {#eq:vebl-common}
với các vô hướng $\alpha, \beta, \gamma, \varepsilon$. Cho $w = a \alpha - c \gamma = e \varepsilon - b \beta$. Nếu $w \ne 0$, thì $[w]$ nằm trên $AC$ và trên $BE$. Nếu $w = 0$, thì $a \alpha = c \gamma$, và $[a] \ne [c]$ cho $\alpha = \gamma = 0$. Theo cùng cách, $\beta = \varepsilon = 0$. Khi đó $v = 0$, và đây là một mâu thuẫn.
:::

Số điểm suy ra từ số vectơ. Nếu $D = \mathbb{F}_q$ và $V = \mathbb{F}_q^{n + 1}$, ta viết $\mathbf{P}^n(\mathbb{F}_q)$. Không gian này có $(q^{n + 1} - 1) / (q - 1)$ điểm, và mỗi đường thẳng có $q + 1$ điểm.

::: example ex:vebl-fifteen (Mười lăm điểm)
$\mathbf{P}^3(\mathbb{F}_2)$ có $15$ điểm và $35$ đường thẳng. @fig:vebl-fifteen đặt các điểm trên một tứ diện. Bốn đỉnh là các vectơ đơn vị $1, 2, 4, 8$. Tổng của hai vectơ đơn vị nằm trên cạnh giữa hai đỉnh đó, tổng của ba vectơ đơn vị nằm trong một mặt, và $15$ nằm ở chính giữa. Các loại đường thẳng là:

- $6$ cạnh, như $\{1, 2, 3\}$;
- $12$ đường thẳng đi từ một đỉnh qua một mặt tới cạnh đối diện, như $\{1, 6, 7\}$;
- $4$ đường thẳng đi từ một đỉnh qua chính giữa tới mặt đối diện, như $\{1, 14, 15\}$;
- $3$ đường thẳng qua chính giữa nối hai cạnh đối diện, như $\{3, 12, 15\}$;
- $4$ đường thẳng qua ba điểm cạnh của một mặt, như $\{3, 5, 6\}$;
- $6$ đường thẳng qua hai mặt và một cạnh, như $\{7, 11, 12\}$.

Tổng là $6 + 12 + 4 + 3 + 4 + 6 = 35$. Hai loại cuối không thẳng trong hình vẽ. Mỗi mặt mang bảy điểm và bảy đường thẳng, và đây là một mặt phẳng Fano. Không gian có $15$ mặt phẳng, và mỗi mặt phẳng là một mặt phẳng Fano. Mỗi phương trình $ax + by + cz + dw = 0$ với các hệ số không đồng thời bằng $0$ cho đúng một mặt phẳng.
:::

::: figure fig:vebl-fifteen {fig=g25-vebl-fifteen width=0.8}
Mười lăm điểm của $\mathbf{P}^3(\mathbb{F}_2)$ trên một tứ diện, với một đường thẳng của mỗi loại trong sáu loại. Số tại một điểm là vectơ của điểm đó, đọc như một số nhị phân. Các đường thẳng $\{3, 5, 6\}$ và $\{7, 11, 12\}$ được vẽ với các chỗ gấp khúc.
:::

::: example ex:vebl-affine (Không gian afin không thỏa tiên đề)
Lấy các điểm và các đường thẳng của $\mathbb{R}^3$. V1 và V3 đúng. Cho $A = (0, 0, 0)$, $B = (2, 2, 0)$, $C = (2, 0, 0)$ và $E = (0, 2, 0)$. Các đường thẳng $AB$ và $CE$ cắt nhau tại $(1, 1, 0)$. Nhưng $AC$ và $BE$ là các đường thẳng $y = 0$ và $y = 2$ của mặt phẳng $z = 0$, và hai đường thẳng này song song. Vậy V2 sai. Chương trình cũng tìm thấy điều này trong $\mathbb{F}_3^3$, với $27$ điểm và $117$ đường thẳng của nó.
:::

## Dạng mà ta dùng

::: lemma lem:vebl-triangle (Một đường thẳng qua hai cạnh) {lean="none: this library has not stated it yet"}
Cho $P, Q, R$ là ba điểm của một không gian xạ ảnh tổng hợp không cùng nằm trên một đường thẳng. Cho $Q_1$ là một điểm của $PQ$ và $R_1$ là một điểm của $PR$, cả hai đều khác $P$. Khi đó đường thẳng $Q_1 R_1$ cắt $QR$.
:::

::: proof
Các đường thẳng $PQ$ và $PR$ chỉ cắt nhau tại $P$. Vậy $Q_1 \ne R_1$, và đường thẳng $Q_1 R_1$ tồn tại. Nếu $Q_1 = Q$ hoặc $R_1 = R$, thì đường thẳng này có một điểm trên $QR$. Cho $Q_1 \ne Q$ và $R_1 \ne R$. Ngoài ra $Q_1 \ne R$ và $R_1 \ne Q$. Vậy $Q_1, Q, R_1, R$ là bốn điểm khác nhau. Các đường thẳng $Q_1 Q = PQ$ và $R_1 R = PR$ cắt nhau tại $P$. Theo V2, các đường thẳng $Q_1 R_1$ và $QR$ cắt nhau.
:::

Các mặt phẳng của Chương 1 là trường hợp đáng quan tâm nhỏ nhất.

::: proposition prop:vebl-plane (Các mặt phẳng là các không gian) {lean="none: this library has not stated it yet"}
Một mặt phẳng xạ ảnh là một không gian xạ ảnh tổng hợp. Ngược lại, một không gian xạ ảnh tổng hợp có nhiều hơn một đường thẳng và trong đó hai đường thẳng bất kỳ cắt nhau là một mặt phẳng xạ ảnh.
:::

::: proof
Trong một mặt phẳng xạ ảnh, hai đường thẳng bất kỳ cắt nhau, nên V2 đúng. V1 là P1, và theo @thm:rpp-counts, mỗi đường thẳng có ít nhất ba điểm. Ngược lại, cho hai đường thẳng bất kỳ cắt nhau, và cho $k \ne m$ là hai đường thẳng có điểm chung $O$. V1 cho P1, và hai đường thẳng khác nhau có đúng một điểm chung, và đây là P2. Theo V3, có hai điểm $A, B \ne O$ trên $k$ và hai điểm $A', B' \ne O$ trên $m$. Một đường thẳng chứa ba trong bốn điểm này thì chứa hai điểm của $k$ hoặc hai điểm của $m$, nên đường thẳng đó là $k$ hoặc $m$. Nhưng $k$ không chứa $A'$ và không chứa $B'$, và $m$ không chứa $A$ và không chứa $B$. Vậy không có ba điểm nào trong bốn điểm này cùng nằm trên một đường thẳng, và đây là P3.
:::

Một tập có một điểm và không có đường thẳng nào cũng là một không gian xạ ảnh tổng hợp. Tập rỗng cũng vậy, và một đường thẳng có ít nhất ba điểm cũng vậy. Các trường hợp nhỏ này trông lạ, nhưng chúng giúp ta nói ngắn hơn về sau: khi đó mỗi không gian con của một không gian là một không gian.

::: check chk:vebl-axioms
1. $\mathbf{P}^3(\mathbb{F}_3)$ có bao nhiêu điểm và bao nhiêu đường thẳng?
2. Trong @ex:vebl-fifteen, lấy $A = 1$, $B = 2$, $C = 4$, $E = 7$. $AB$ và $CE$ có cắt nhau không? Tìm điểm mà V2 hứa hẹn.
3. Tiên đề nào đúng với các đỉnh và các cạnh của một tứ diện, trong đó mỗi cạnh là một đường thẳng có hai điểm?
:::

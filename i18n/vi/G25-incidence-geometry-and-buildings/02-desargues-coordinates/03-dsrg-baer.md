---
title: "Một tâm và một trục"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/03-dsrg-baer.md
source_hash: "7214b7d2"
translator: agent
reviewed_by: ""
---

Theo @prop:plax-determined, một phép cộng tuyến có tâm được xác định bởi tâm, trục và ảnh của một điểm. Phép dựng trong chứng minh cho một ảnh với mỗi điểm khác. Kết quả có luôn là một phép cộng tuyến không? Trong mặt phẳng Moulton thì không. Bây giờ ta chỉ ra rằng kết quả là một phép cộng tuyến khi và chỉ khi một số hình Desargues khép kín. Đó là các hình có cùng tâm đó và có hai trong các điểm $X$, $Y$, $Z$ nằm trên trục.

Với một điểm $C$ và một đường thẳng $l$, cho $\Gamma(C, l)$ là tập mọi phép cộng tuyến cố định mỗi điểm của $l$ và mỗi đường thẳng qua $C$. Tập này là một nhóm. Các phần tử $\ne 1$ của nó là các phép cộng tuyến có tâm với tâm $C$ và trục $l$ (@def:plax-central). Chúng là các phép elation nếu $C$ nằm trên $l$, và là các phép vị tự xạ ảnh nếu không.

::: definition def:dsrg-transitive (Bắc cầu và Desargues với một tâm và một trục) {lean="none: Mathlib has no central collineations of a plane; the tie waits for Math3/G25/Ch02DesarguesCoordinates.lean"}
Cho $C$ là một điểm và $l$ là một đường thẳng của một mặt phẳng $\Pi$.

1. $\Pi$ là **$(C, l)$-bắc cầu** nếu với mỗi đường thẳng $m \ne l$ qua $C$, và với hai điểm bất kỳ $P$ và $P'$ của $m$ không phải là $C$ và không nằm trên $l$, có một $\alpha \in \Gamma(C, l)$ với $\alpha(P) = P'$.
2. $\Pi$ là $(C, l)$-Desargues nếu điều sau đúng với mọi cặp tam giác $PQR$ và $P'Q'R'$ phối cảnh từ $C$. Nếu hai trong các điểm $X$, $Y$, $Z$ của @eq:dsrg-meets nằm trên $l$, thì cả ba điểm nằm trên $l$.
:::

Theo @prop:plax-determined, phần tử $\alpha$ trong phần 1 là duy nhất. Vậy trong một mặt phẳng $(C, l)$-bắc cầu, số phần tử của $\Gamma(C, l)$ là số điểm của $m$ không phải là $C$ và không nằm trên $l$. Trong một mặt phẳng cấp $n$, số này là $n$ nếu $C$ nằm trên $l$, và là $n - 1$ nếu không.

::: example ex:dsrg-gamma-three (Các nhóm trên $\mathbb{F}_3$)
Cho $l$ là đường thẳng $z = 0$ của $\mathbf{P}^2(\mathbb{F}_3)$. Với $C = [1 : 0 : 0]$, các ánh xạ $[x : y : z] \mapsto [x + sz : y : z]$ với $s \in \mathbb{F}_3$ thuộc $\Gamma(C, l)$. Đây là ba ánh xạ, và không thể có nhiều hơn. Vậy $\Gamma(C, l)$ là một nhóm có ba phần tử. Với $C = [0 : 0 : 1]$, nhóm gồm $1$ và $[x : y : z] \mapsto [x : y : 2z]$. Nhóm này có hai phần tử. Trong cả hai trường hợp, các số này cho thấy mặt phẳng là $(C, l)$-bắc cầu.
:::

::: theorem thm:dsrg-baer (Định lý Baer về tâm và trục) {lean="none: this library has not stated it yet"}
Cho $C$ là một điểm và $l$ là một đường thẳng của một mặt phẳng xạ ảnh $\Pi$. Khi đó $\Pi$ là $(C, l)$-bắc cầu khi và chỉ khi nó là $(C, l)$-Desargues.
:::

Đây là **định lý Baer về tâm và trục** [@baer1942]. Kế hoạch, với các chữ cái của @fig:dsrg-baer:

1. Một phép cộng tuyến trong $\Gamma(C, l)$ biến $P$ thành $P'$ thì biến $Q$ thành $Q'$ và $R$ thành $R'$. Điều này cho một chiều.
2. Với chiều kia, ta định nghĩa ánh xạ bằng phép dựng của @prop:plax-determined, trước hết với các điểm không nằm trên $CP$.
3. Hình Desargues cho thấy mỗi cặp $Q, Q'$ của ánh xạ cho cùng một ánh xạ như cặp $P, P'$.
4. Điều này cho ánh xạ trên $CP$, và cho thấy các đường thẳng được biến thành các đường thẳng.

::: proof
*Bắc cầu kéo theo Desargues.* Cho hai tam giác phối cảnh từ $C$, với hai trong các điểm $X$, $Y$, $Z$ nằm trên $l$. Ta có thể đặt tên các đỉnh sao cho $X$ và $Y$ nằm trên $l$. Theo @lem:dsrg-position, không đỉnh nào nằm trên $l$. Vậy có một $\alpha \in \Gamma(C, l)$ với $\alpha(P) = P'$. Điểm $Q$ không nằm trên $CP$. Vậy @eq:plax-image cho $\alpha(Q) = CQ \cap P'X$, và điểm này là $Q'$. Tương tự, $\alpha(R) = R'$. Vậy $\alpha$ biến đường thẳng $QR$ thành $Q'R'$. Điểm tại đó $QR$ cắt $l$ được $\alpha$ cố định, nên nó nằm trên cả hai đường thẳng, và nó là $Z$. Vậy $Z$ nằm trên $l$.

*Ánh xạ ngoài một đường thẳng.* Bây giờ cho $\Pi$ là $(C, l)$-Desargues. Cho $m \ne l$ là một đường thẳng qua $C$, và cho $P \ne P'$ là các điểm của $m$ không phải là $C$ và không nằm trên $l$. Cho $\mathcal{E}$ là tập các điểm không nằm trên $m$ và không nằm trên $l$. Với $Q \in \mathcal{E}$, cho
$$ \alpha(Q) = CQ \cap P'X \qquad \text{với } X = PQ \cap l . $$ {#eq:dsrg-alpha}
Điểm $X$ không nằm trên $m$. Nếu không, đường thẳng $PX$ là $m$, và $Q$ nằm trên đường thẳng này. Vậy $P'X$ là một đường thẳng chỉ cắt $m$ tại $P'$. Đặc biệt $P'X \ne CQ$, và $\alpha(Q)$ là một điểm không phải là $C$. Điểm này nằm trên $CQ$, nên nó không nằm trên $m$. Nếu nó nằm trên $l$, thì nó là $P'X \cap l = X$. Khi đó $CQ$ và $PQ$ đều chứa $X$ và $Q$, và đây là hai điểm khác nhau, nên $CQ = PQ$. Điều này sai. Vậy $\alpha(Q) \in \mathcal{E}$. Ngoài ra $\alpha(Q) \ne Q$. Nếu không, $Q$ nằm trên $PX$ và trên $P'X$, nên $Q = X$, nhưng $Q$ không nằm trên $l$.

Cho $Q' = \alpha(Q)$. Khi đó $P'Q'$ là đường thẳng $P'X$. Vậy phép dựng với $P'$ và $P$ đổi chỗ cho nhau biến $Q'$ thành $CQ \cap PX = Q$. Điều này cho thấy $\alpha$ là một song ánh từ $\mathcal{E}$ tới $\mathcal{E}$, và nghịch đảo của nó là cùng phép dựng đó với cặp $P', P$.

*Mỗi cặp cho cùng một ánh xạ.* Cho $Q, R \in \mathcal{E}$ là hai điểm với $CQ \ne CR$, và cho $Q' = \alpha(Q)$ và $R' = \alpha(R)$. Ta khẳng định rằng $QR$ và $Q'R'$ cắt $l$ tại cùng một điểm. Cho $X = PQ \cap l$ và $Y = PR \cap l$. Nếu $X = Y$, thì $QR = PX$ và $Q'R' = P'X$, và cả hai đường thẳng cắt $l$ tại $X$. Cho $X \ne Y$. Khi đó $P$, $Q$, $R$ không cùng nằm trên một đường thẳng, và $P'$, $Q'$, $R'$ không cùng nằm trên một đường thẳng. Hai tam giác phối cảnh từ $C$, và $PQ \cap P'Q' = X$ và $PR \cap P'R' = Y$ nằm trên $l$. Theo giả thiết, $QR \cap Q'R'$ nằm trên $l$. Đây là điều ta khẳng định.

Viết $\alpha_{Q}$ cho phép dựng @eq:dsrg-alpha với cặp $Q, Q'$ thay cho $P, P'$. Khẳng định trên nói rằng $\alpha_Q(R) = R'$. Vậy $\alpha_Q$ và $\alpha$ trùng nhau tại mỗi điểm mà cả hai ánh xạ đều được định nghĩa.

*Ánh xạ trên $m$.* Cho $S$ là một điểm của $m$ không phải là $C$ và không nằm trên $l$. Ta muốn đặt $\alpha(S) = \alpha_Q(S)$ với một $Q \in \mathcal{E}$ nào đó, và ta phải chỉ ra rằng cách chọn $Q$ không quan trọng. Cho $Q_1, Q_2 \in \mathcal{E}$. Nếu $CQ_1 \ne CQ_2$, thì $\alpha_{Q_1}$ biến $Q_2$ thành $\alpha(Q_2)$. Vậy ta có thể áp dụng bước trước cho $\alpha_{Q_1}$ thay cho $\alpha$. Bước đó nói rằng ánh xạ của cặp $Q_2, \alpha(Q_2)$ trùng với $\alpha_{Q_1}$ ngoài các đường thẳng $CQ_1$ và $CQ_2$. Đặc biệt $\alpha_{Q_1}(S) = \alpha_{Q_2}(S)$. Nếu $CQ_1 = CQ_2$, ta so sánh cả hai ánh xạ $\alpha_{Q_1}$ và $\alpha_{Q_2}$ với $\alpha_{Q_3}$, trong đó $Q_3 \in \mathcal{E}$ nằm trên một đường thẳng khác qua $C$. Nếu không có đường thẳng như vậy, thì mỗi đường thẳng qua $C$ là một trong các đường thẳng $m$, $CQ_1$ và $l$, vì mọi đường thẳng khác qua $C$ chứa các điểm của $\mathcal{E}$. Có ít nhất ba đường thẳng chứa $C$, nên $C$ nằm trên $l$ và nằm trên đúng ba đường thẳng, và cấp là $2$. Khi đó $m$ chỉ có hai điểm không nằm trên $l$, và cả hai cách chọn đều cho điểm không phải là $S$.

Vậy $\alpha$ được định nghĩa trên $m$, và $\alpha(P) = P'$, vì $PQ$ và $P'Q'$ cắt $l$ tại cùng một điểm. Ta đặt $\alpha(C) = C$ và $\alpha(X) = X$ với mỗi điểm $X$ của $l$. Khi đó $\alpha$ là một song ánh trên các điểm, và nghịch đảo của nó là cùng phép dựng đó với cặp $P', P$. Trên $m$, ta thấy điều này như sau. Cho $Q' = \alpha(Q)$ và $W = QS \cap l$. Khi đó $\alpha(S) = m \cap Q'W$, và phép dựng với cặp $Q', Q$ biến điểm này thành $m \cap QW = S$.

*Các đường thẳng được biến thành các đường thẳng.* Theo cách dựng, $\alpha$ biến mỗi đường thẳng qua $C$ lên chính nó, và biến $l$ lên chính nó. Cho $k \ne l$ là một đường thẳng không chứa $C$, và cho $W = k \cap l$. Đường thẳng $k$ có một điểm $R \in \mathcal{E}$, vì nó có ít nhất ba điểm, một điểm nằm trên $l$ và nhiều nhất một điểm nữa nằm trên $m$. Cho $S$ là một điểm của $k$ không phải là $R$ và không phải là $W$. Nếu $S$ thuộc $\mathcal{E}$, thì khẳng định trên nói rằng $\alpha(R) \alpha(S)$ chứa $W$. Nếu $S$ nằm trên $m$, thì theo định nghĩa, $\alpha(S) = \alpha_R(S)$ nằm trên đường thẳng $\alpha(R) W$. Vậy $\alpha$ biến các điểm của $k$ vào đường thẳng $\alpha(R) W$. Ánh xạ ngược có cùng tính chất. Vậy $\alpha$ biến các đường thẳng lên các đường thẳng. Nó là một phép cộng tuyến, nó thuộc $\Gamma(C, l)$, và nó biến $P$ thành $P'$.
:::

::: figure fig:dsrg-baer {fig=g25-dsrg-baer width=0.8}
Một phép cộng tuyến có tâm với tâm $C$ và trục $l$ biến $P, Q, R$ thành $P', Q', R'$. Mỗi cạnh cắt ảnh của nó trên trục, tại $X$, $Y$ và $Z$. Vậy một phép cộng tuyến có tâm làm hình Desargues khép kín, và một hình luôn khép kín thì tạo ra phép cộng tuyến.
:::

::: corollary cor:dsrg-all (Mọi tâm và mọi trục) {lean="none: this library has not stated it yet"}
Một mặt phẳng xạ ảnh là mặt phẳng Desargues khi và chỉ khi nó là $(C, l)$-bắc cầu với mỗi điểm $C$ và mỗi đường thẳng $l$.
:::

::: proof
Cho mặt phẳng là mặt phẳng Desargues, và cho hai trong các điểm $X$, $Y$, $Z$ của một hình có tâm $C$ nằm trên $l$. Theo @lem:dsrg-position, hai điểm này khác nhau, nên $l$ là đường thẳng qua chúng. Hình khép kín, nên điểm thứ ba nằm trên $l$. Vậy mặt phẳng là $(C, l)$-Desargues với mọi $C$ và $l$. Vậy theo @thm:dsrg-baer, nó là $(C, l)$-bắc cầu với mọi $C$ và $l$.

Ngược lại, cho mặt phẳng là $(C, l)$-bắc cầu với mọi $C$ và $l$. Theo @thm:dsrg-baer, nó là $(C, l)$-Desargues với mọi $C$ và $l$. Lấy hai tam giác phối cảnh từ $C$, và cho $l = XY$. Khi đó $Z$ nằm trên $l$, và hình khép kín.
:::

Trong mặt phẳng Moulton, mỗi hình có mọi điểm nằm phía trên trục $x$ đều khép kín. Định lý nói rằng ta phải xét một tâm và một trục, và đòi hỏi mọi hình ứng với tâm và trục đó đều khép kín. Với trục $l$ ở vô cực và tâm $C$ của các đường thẳng nằm ngang, mọi hình đó đều khép kín, vì các phép dịch $(x, y) \mapsto (x + s, y)$ bắc cầu trên mỗi đường thẳng nằm ngang. Với tâm của các đường thẳng đứng, chúng không khép kín. Nếu chúng khép kín, thì mặt phẳng sẽ có một phép tịnh tiến dọc theo trục $y$ với $O \mapsto A$, và tổng trong @ex:dsrg-moulton-sum sẽ không phụ thuộc vào điểm phụ.

::: check chk:dsrg-baer
1. Trong $\mathbf{P}^2(\mathbb{F}_4)$, $\Gamma(C, l)$ có bao nhiêu phần tử nếu $C$ nằm trên $l$? Và nếu $C$ không nằm trên $l$?
2. Trong phần đầu của chứng minh, ở đâu ta dùng điều kiện $P$ không nằm trên $l$?
3. Một mặt phẳng cấp $3$ là $(C, l)$-bắc cầu với một điểm $C$ không nằm trên $l$. Phần tử không tầm thường của $\Gamma(C, l)$ có cấp nào?
:::

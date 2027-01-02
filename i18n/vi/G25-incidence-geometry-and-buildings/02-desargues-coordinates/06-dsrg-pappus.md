---
title: "Từ Pappus suy ra Desargues"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/06-dsrg-pappus.md
source_hash: "d0a8b7a2"
translator: agent
reviewed_by: ""
---

Định lý Pappus dùng hai đường thẳng, với ba điểm trên mỗi đường thẳng. Cho $\ell_1 \ne \ell_2$ là hai đường thẳng đó. Cho $A_1, A_2, A_3$ là các điểm khác nhau của $\ell_1$, và $B_1, B_2, B_3$ là các điểm khác nhau của $\ell_2$, và giả sử không điểm nào trong số đó nằm trên cả hai đường thẳng. Ta viết điều này thành một bảng có hai hàng:
$$ \begin{pmatrix} A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \end{pmatrix} , \qquad C_{ij} = A_i B_j \cap A_j B_i . $$ {#eq:dsrg-pappus-table}
Định lý nói rằng ba điểm giao chéo $C_{12}$, $C_{13}$ và $C_{23}$ cùng nằm trên một đường thẳng. Một mặt phẳng là một **mặt phẳng Pappus** nếu điều này đúng trong nó với mọi bảng như vậy (@def:rpp-pappian). Theo @thm:rpp-pappus-commutative, mặt phẳng $\mathbf{P}^2(D)$ là mặt phẳng Pappus khi và chỉ khi $D$ là một trường.

Điều này không nói gì về một mặt phẳng mà ta không biết tọa độ cho nó. Với các mặt phẳng như vậy, có một định lý từ năm 1905. G2 đã phát biểu định lý này là @thm:rpp-hessenberg mà không có chứng minh. Chứng minh không cần ánh xạ nào và không cần đại số, mà chỉ cần dùng bảng Pappus ba lần.

::: theorem thm:dsrg-hessenberg (Định lý Hessenberg) {lean="none: this library has not stated it yet"}
Mỗi mặt phẳng Pappus là một mặt phẳng Desargues.
:::

Ta gọi kết quả này là **định lý Hessenberg** [@hessenberg1905].

Cho $PQR$ và $P'Q'R'$ là hai tam giác phối cảnh từ $O$, và cho $X$, $Y$, $Z$ là các điểm của @eq:dsrg-meets. Ta nói rằng $P'Q'R'$ nội tiếp trong $PQR$ nếu $P'$ nằm trên $QR$, $Q'$ nằm trên $PR$ và $R'$ nằm trên $PQ$. Kế hoạch:

1. Nếu không tam giác nào nội tiếp trong tam giác kia, thì ta có thể đặt tên các đỉnh sao cho $P$ không nằm trên $Q'R'$ và $Q'$ không nằm trên $PR$.
2. Với các tên như vậy, hai bảng cho hai đường thẳng qua một điểm phụ $S_1$, một đường thẳng chứa $Z$ và một đường thẳng chứa $Y$. Một bảng thứ ba nối hai đường thẳng này với $X$.
3. Nếu một tam giác nội tiếp trong tam giác kia, thì ta dùng hai điểm phụ khác, và lại có ba bảng.
4. Trong mỗi bước, ta kiểm tra rằng các điểm của một bảng khác nhau và không điểm nào nằm trên cả hai đường thẳng.

::: proof
Ta luôn dùng các sự kiện sau. Các đường thẳng $OP$, $OQ$, $OR$ khác nhau. Như trong chứng minh của @lem:dsrg-position, không đỉnh nào nằm trên một cạnh của tam giác kia chứa đỉnh tương ứng với đỉnh đó. Ví dụ, $P$ không nằm trên $P'Q'$. Và $O$ không nằm trên cạnh nào trong sáu cạnh.

*Đặt tên.* Cạnh đối diện của $P$ là $Q'R'$, cạnh đối diện của $P'$ là $QR$, và tương tự cho các đỉnh khác. Giả sử rằng không có cách đặt tên như trong bước 1. Khi đó với hai chữ cái khác nhau bất kỳ, chẳng hạn $P$ và $Q$, điểm $P$ nằm trên cạnh đối diện $Q'R'$ của nó, hoặc $Q'$ nằm trên cạnh đối diện $PR$ của nó. Nếu mọi điểm $P, Q, R$ đều nằm trên các cạnh đối diện của chúng, thì $PQR$ nội tiếp trong $P'Q'R'$. Nếu không, có một đỉnh không nằm trên cạnh đối diện của nó, chẳng hạn $P$ không nằm trên $Q'R'$. Khi đó $Q'$ nằm trên $PR$, và $R'$ nằm trên $PQ$. Nếu $P'$ nằm trên $QR$, thì $P'Q'R'$ nội tiếp trong $PQR$. Nếu không, thì ta dùng $P'$ thay cho $P$ và được rằng $Q$ nằm trên $P'R'$ và $R$ nằm trên $P'Q'$. Khi đó cả $PQ$ và $P'R'$ đều chứa $Q$ và $R'$. Hai điểm này khác nhau, vì chúng nằm trên các đường thẳng khác nhau qua $O$. Vậy $PQ = P'R'$, và đường thẳng này chứa $P$ và $P'$. Vậy nó là $OP$, nhưng $O$ không nằm trên cạnh nào. Đây là một mâu thuẫn.

Vậy có hai trường hợp. Trong trường hợp thứ nhất, sau khi đổi tên, $P$ không nằm trên $Q'R'$ và $Q'$ không nằm trên $PR$. Trong trường hợp thứ hai, một tam giác nội tiếp trong tam giác kia.

*Trường hợp thứ nhất.* Đặt
$$ S = PR \cap Q'R', \quad S_1 = PQ' \cap OR, \quad U = PQ \cap OS, \quad V = P'Q' \cap OS . $$ {#eq:dsrg-hessenberg-points}
Điểm $S$ không phải là $P$ và không phải là $Q'$, theo cách chọn các tên. Nó không phải là $R$ và không phải là $R'$, vì $R$ không nằm trên $Q'R'$ và $R'$ không nằm trên $PR$. Vậy nó không nằm trên $OP$, $OQ$ hay $OR$, vì mỗi đường thẳng này cắt $PR$ hoặc $Q'R'$ chỉ tại một trong bốn điểm đó. Điểm $S_1$ không phải là $P$ và không phải là $Q'$. Vậy nó không nằm trên $OP$ và không nằm trên $OQ$. Nó không phải là $O$, vì $O$ không nằm trên $PQ'$. @fig:dsrg-hessenberg cho thấy mọi điểm này. Ta dùng các bảng
$$ \begin{pmatrix} O & Q & Q' \\ P & S & R \end{pmatrix}, \qquad \begin{pmatrix} O & P' & P \\ Q' & S & R' \end{pmatrix}, \qquad \begin{pmatrix} P & Q' & S_1 \\ V & U & S \end{pmatrix} . $$ {#eq:dsrg-three-tables}

Bảng thứ nhất có các đường thẳng $OQ$ và $PR$. Các điểm $O$ và $Q$ không nằm trên $PR$, và $Q'$ không nằm trên đường thẳng này theo cách chọn các tên. Các điểm $P$, $S$ và $R$ khác nhau, và không điểm nào nằm trên $OQ$. Các điểm giao chéo là $OS \cap PQ = U$, $OR \cap PQ' = S_1$ và $QR \cap Q'S = QR \cap Q'R' = Z$. Vậy $U$, $S_1$ và $Z$ cùng nằm trên một đường thẳng.

Bảng thứ hai có các đường thẳng $OP$ và $Q'R'$. Các điểm $O$ và $P'$ không nằm trên $Q'R'$, và $P$ không nằm trên đường thẳng này theo cách chọn các tên. Các điểm $Q'$, $S$ và $R'$ khác nhau, và không điểm nào nằm trên $OP$. Các điểm giao chéo là $OS \cap P'Q' = V$, $OR' \cap PQ' = S_1$ và $P'R' \cap PS = P'R' \cap PR = Y$. Vậy $V$, $S_1$ và $Y$ cùng nằm trên một đường thẳng.

Nếu $U = V$, thì điểm này nằm trên $PQ$ và trên $P'Q'$, nên nó là $X$. Nó không phải là $S_1$. Nếu không, $S_1$ nằm trên $PQ$ và trên $PQ'$, nên điểm này là $P$, và điều này sai. Vậy cả hai đường thẳng đều là $X S_1$, và chúng chứa $Y$ và $Z$. Hình khép kín.

Nếu $U \ne V$, thì ta dùng bảng thứ ba, với các đường thẳng $PQ'$ và $OS$. Các điểm $P$, $Q'$ và $S_1$ khác nhau. Không điểm nào trong ba điểm này nằm trên $OS$, vì $S$ không nằm trên đường thẳng nào trong các đường thẳng $OP$, $OQ$, $OR$, và ba điểm đó nằm trên các đường thẳng này và không phải là $O$. Điểm $S$ không nằm trên $PQ'$, vì nếu không, $S$ và $P$ cho $PQ' = PR$, nhưng $Q'$ không nằm trên $PR$. Nếu $U$ nằm trên $PQ'$, thì $U = P$, và nếu $V$ nằm trên $PQ'$, thì $V = Q'$. Nhưng $P$ và $Q'$ không nằm trên $OS$. Nếu $U = S$, thì $S$ nằm trên $PQ$ và $PR$, nên $S = P$. Nếu $V = S$, thì $S$ nằm trên $P'Q'$ và $Q'R'$, nên $S = Q'$. Cả hai điều này đều sai. Vậy bảng này được phép dùng. Các điểm giao chéo của nó là $PU \cap Q'V = PQ \cap P'Q' = X$, rồi $PS \cap S_1 V = Y$, vì $Y$ nằm trên $PR$ và trên $S_1 V$, và $Q'S \cap S_1 U = Z$ với cùng lý do. Vậy $X$, $Y$, $Z$ cùng nằm trên một đường thẳng.

*Trường hợp thứ hai.* Ta có thể giả sử rằng $P'Q'R'$ nội tiếp trong $PQR$. Điểm $X$ không phải là $R$, vì $R$ không nằm trên $PQ$. Đường thẳng $RX$ không phải là $OP$ hay $OQ$, vì $R$ không nằm trên đường thẳng nào trong hai đường thẳng này. Đặt
$$ G = RX \cap OP, \qquad H = RX \cap OQ . $$ {#eq:dsrg-inscribed-points}
@fig:dsrg-inscribed cho thấy các điểm này. Ta dùng các bảng
$$ \begin{pmatrix} O & R' & R \\ X & Q' & P' \end{pmatrix}, \qquad \begin{pmatrix} O & R' & R \\ X & P' & Q' \end{pmatrix}, \qquad \begin{pmatrix} G & P' & P \\ Q' & H & Q \end{pmatrix} . $$ {#eq:dsrg-inscribed-tables}

Hai bảng đầu có các đường thẳng $OR$ và $P'Q'$. Các điểm $O$ và $R'$ không nằm trên $P'Q'$. Nếu $R$ nằm trên $P'Q'$, thì đường thẳng này chứa $R$ và $P'$, nên nó là $QR$. Khi đó $Q'$ nằm trên $QR$, và điều này sai. Các điểm $P'$ và $Q'$ không nằm trên $OR$. Nếu $X$ nằm trên $OR$, thì nó là điểm $R'$ của $PQ$, nhưng $R'$ không nằm trên $P'Q'$. Và $X$ không phải là $P'$ hay $Q'$. Vậy các bảng này được phép dùng.

Trong bảng thứ nhất, $R'X = PQ$, $RP' = QR$ và $RQ' = PR$. Các điểm giao chéo là $OQ' \cap R'X = Q$, rồi $OP' \cap RX = G$, và $R'P' \cap RQ' = P'R' \cap PR = Y$. Vậy $Q$, $G$ và $Y$ cùng nằm trên một đường thẳng. Bảng thứ hai có các tên $P$ và $Q$ được đổi chỗ cho nhau. Các điểm giao chéo của nó là $OP' \cap R'X = P$, rồi $OQ' \cap RX = H$, và $R'Q' \cap RP' = Q'R' \cap QR = Z$. Vậy $P$, $H$ và $Z$ cùng nằm trên một đường thẳng.

Bảng thứ ba có các đường thẳng $OP$ và $OQ$. Các điểm $P$ và $P'$ không phải là $O$. Nếu $G = O$, thì $X$ nằm trên $OR$, và điều này sai. Nếu $G = P'$, thì đường thẳng $RX$ chứa $R$ và $P'$, nên nó là $QR$. Khi đó $X$ nằm trên $QR$ và trên $PQ$, nên điểm này là $Q$, nhưng $Q$ không nằm trên $P'Q'$. Nếu $G = P$, thì $RX = PR$, và $X = P$, và điều này sai theo cùng cách. Vậy $G$, $P'$ và $P$ khác nhau, và không điểm nào là $O$. Điều tương tự đúng với $Q'$, $H$ và $Q$. Các điểm giao chéo là $GH \cap P'Q' = RX \cap P'Q' = X$, rồi $GQ \cap PQ' = GQ \cap PR = Y$, và $P'Q \cap PH = QR \cap PH = Z$. Vậy $X$, $Y$, $Z$ cùng nằm trên một đường thẳng, và hình khép kín.
:::

::: figure fig:dsrg-hessenberg {fig=g25-dsrg-hessenberg width=0.85}
Trường hợp thứ nhất của chứng minh. Các điểm phụ là $S$ trên $PR$ và $Q'R'$, $S_1$ trên $PQ'$ và $OR$, và $U$ và $V$ trên $OS$. Bảng thứ nhất đặt $U, S_1, Z$ trên một đường thẳng, bảng thứ hai đặt $V, S_1, Y$, và bảng thứ ba đặt $X, Y, Z$.
:::

::: figure fig:dsrg-inscribed {fig=g25-dsrg-inscribed width=0.85}
Trường hợp thứ hai của chứng minh, với $P'Q'R'$ nội tiếp trong $PQR$. Các điểm phụ là $G$ trên $OP$ và $H$ trên $OQ$, cả hai đều nằm trên đường thẳng $RX$. Bảng thứ nhất đặt $Q, G, Y$ trên một đường thẳng, bảng thứ hai đặt $P, H, Z$, và bảng thứ ba đặt $X, Y, Z$.
:::

::: example ex:dsrg-inscribed (Một tam giác nội tiếp trên $\mathbb{F}_7$)
Trong $\mathbf{P}^2(\mathbb{F}_7)$, cho $P = [1:0:0]$, $Q = [0:1:0]$, $R = [0:0:1]$ và $O = [1:1:1]$. Đường thẳng $OP$ là $y = z$, và nó cắt $QR$ tại $P' = [0:1:1]$. Theo cùng cách, $Q' = [1:0:1]$ và $R' = [1:1:0]$. Vậy $P'Q'R'$ nội tiếp trong $PQR$. Đường thẳng $P'Q'$ là $x + y - z = 0$, và nó cắt $PQ$ tại $X = [1:-1:0]$. Theo cùng cách, $Y = [1:0:-1]$ và $Z = [0:1:-1]$. Ba điểm này nằm trên đường thẳng $x + y + z = 0$.

Chứng minh đi theo con đường sau. Đường thẳng $RX$ là $x + y = 0$. Nó cắt $OP$ tại $G = [-1:1:1]$ và cắt $OQ$ tại $H = [1:-1:1]$. Các điểm $Q$, $G$ và $Y$ nằm trên đường thẳng $x + z = 0$, và $P$, $H$ và $Z$ nằm trên $y + z = 0$.
:::

::: corollary cor:dsrg-pappian (Các mặt phẳng Pappus là các mặt phẳng trên các trường) {lean="none: this library has not stated it yet"}
Một mặt phẳng xạ ảnh là mặt phẳng Pappus khi và chỉ khi nó đẳng cấu với $\mathbf{P}^2(F)$ với một trường $F$ nào đó. Trường này là duy nhất sai khác một đẳng cấu.
:::

::: proof
Với một trường $F$, mặt phẳng $\mathbf{P}^2(F)$ là mặt phẳng Pappus theo @thm:rpp-pappus. Ngược lại, một mặt phẳng Pappus là mặt phẳng Desargues theo @thm:dsrg-hessenberg. Vậy theo @thm:dsrg-coordinates, nó đẳng cấu với $\mathbf{P}^2(D)$ với một vành chia $D$ nào đó, và $D$ là duy nhất sai khác một đẳng cấu. Theo @thm:rpp-pappus-commutative, $D$ giao hoán.
:::

::: check chk:dsrg-pappus
1. Trong bảng thứ nhất của @eq:dsrg-three-tables, các cạnh nào của các tam giác chứa ba điểm của hàng thứ hai?
2. Tam giác nào của @ex:dsrg-inscribed nội tiếp trong tam giác nào? Có thể có hai tam giác phối cảnh mà tam giác nào cũng nội tiếp trong tam giác kia không?
3. Trong mặt phẳng cấp $2$, có bao nhiêu bảng @eq:dsrg-pappus-table? Vì sao mặt phẳng này là mặt phẳng Pappus?
:::

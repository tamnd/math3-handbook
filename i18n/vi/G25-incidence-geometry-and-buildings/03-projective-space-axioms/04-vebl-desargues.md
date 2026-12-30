---
title: "Desargues không cần tiên đề"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/04-vebl-desargues.md
source_hash: "51a6dcc8"
translator: agent
reviewed_by: ""
---

Cái lều ở đầu chương chứng minh định lý Desargues cho hai tam giác trong hai mặt phẳng khác nhau. Nhưng nếu cả hai tam giác được vẽ trong một mặt phẳng thì sao? Khi đó hai mặt phẳng của cái lều là một, và lập luận không nói được gì. Câu trả lời có ba bước. Nâng một đỉnh của mỗi tam giác ra khỏi mặt phẳng, dùng cái lều, và nhìn cái bóng của nó.

Ta dùng các từ của @sec:dsrg-plane trong một không gian. Cho $PQR$ và $P'Q'R'$ là hai tam giác, và cho $C$ là một điểm không phải là đỉnh nào trong sáu đỉnh. Hai tam giác phối cảnh từ $C$ nếu $P \ne P'$, $Q \ne Q'$, $R \ne R'$, và nếu $PP'$, $QQ'$, $RR'$ là ba đường thẳng khác nhau qua $C$. Ba đường thẳng này không nhất thiết nằm trong một mặt phẳng. Các đường thẳng $PQ$ và $P'Q'$ khác nhau, vì nếu không thì $PP' = QQ'$. Hai đường thẳng này nằm trong mặt phẳng $\langle C, P, Q \rangle$, nên chúng có đúng một điểm chung. Vậy các điểm
$$ X = PQ \cap P'Q', \qquad Y = PR \cap P'R', \qquad Z = QR \cap Q'R' $$ {#eq:vebl-meets}
tồn tại, như trong @eq:dsrg-meets. Hình khép kín nếu $X$, $Y$ và $Z$ nằm trên một đường thẳng.

::: theorem thm:vebl-desargues (Desargues trong không gian) {lean="none: this library has not stated it yet"}
Cho $\mathcal{P}$ là một không gian xạ ảnh tổng hợp có số chiều ít nhất là $3$. Khi đó hình Desargues khép kín với hai tam giác bất kỳ của $\mathcal{P}$ phối cảnh từ một điểm.
:::

::: proof
*Ba đường thẳng không nằm trong một mặt phẳng.* Giả sử rằng $CP$, $CQ$, $CR$ không nằm trong một mặt phẳng. Cho $S = \langle C, P, Q, R \rangle$. Số chiều của $S$ là $3$. Các mặt phẳng $E = \langle P, Q, R \rangle$ và $E' = \langle P', Q', R' \rangle$ được chứa trong $S$. Hai mặt phẳng này khác nhau. Nếu không, $E$ chứa $P$ và $P'$, nên nó chứa $C$ và ba đường thẳng. Vậy $\langle E, E' \rangle = S$, và @eq:vebl-dimension cho $\dim (E \cap E') = 2 + 2 - 3 = 1$. Các điểm $X$, $Y$ và $Z$ thuộc $E$ và thuộc $E'$. Vậy chúng nằm trên đường thẳng $E \cap E'$.

*Nâng lên.* Bây giờ giả sử rằng ba đường thẳng nằm trong một mặt phẳng $E$. Khi đó mọi đỉnh đều thuộc $E$. Vì $\dim \mathcal{P} \ge 3$, có một điểm $O$ không thuộc $E$. Cho $P_1$ là một điểm thứ ba của đường thẳng $OP$. Điểm này không thuộc $E$, vì $OP$ chỉ cắt $E$ tại $P$. Các đường thẳng $CP_1$ và $OP'$ nằm trong mặt phẳng $\langle O, C, P \rangle$. Hai đường thẳng này khác nhau: nếu $OP'$ chứa $P_1$, thì nó là đường thẳng $OP$, và nó cắt $E$ tại $P$ và tại $P'$. Vậy hai đường thẳng này có đúng một điểm chung $P_2$.

Ta kiểm tra rằng các tam giác $P_1 Q R$ và $P_2 Q' R'$ phối cảnh từ $C$. Đường thẳng $OP'$ chỉ cắt $E$ tại $P'$. Vậy $P_2 \ne C$. Ngoài ra $P_2 \ne P'$, vì nếu không thì đường thẳng $CP_1$ là đường thẳng $CP'$ của $E$. Vậy $P_2$ không thuộc $E$. Ta đã thấy rằng $P_1$ không nằm trên $OP'$, nên $P_2 \ne P_1$. Các điểm $P_1$ và $P_2$ không thuộc $E$, nên $P_1 Q R$ và $P_2 Q' R'$ là các tam giác. Các đường thẳng $CP_1$, $CQ$ và $CR$ là ba đường thẳng khác nhau, và chúng không nằm trong một mặt phẳng, vì $CQ$ và $CR$ sinh ra $E$.

*Cái bóng.* Theo trường hợp thứ nhất, các điểm $X_1 = P_1 Q \cap P_2 Q'$, $Y_1 = P_1 R \cap P_2 R'$ và $Z = QR \cap Q'R'$ nằm trên một đường thẳng $k$. Ta chỉ ra rằng $X$ nằm trên đường thẳng $O X_1$. Các mặt phẳng $\langle O, P, Q \rangle$ và $\langle O, P', Q' \rangle$ cắt $E$ theo các đường thẳng $PQ$ và $P'Q'$. Vậy hai mặt phẳng này khác nhau, và các điểm chung của chúng tạo thành nhiều nhất một đường thẳng. Điểm $O$ thuộc cả hai mặt phẳng, và $X$ cũng vậy. Điểm $X_1$ nằm trên $P_1 Q$ và trên $P_2 Q'$, nên nó cũng thuộc cả hai mặt phẳng. Và $X_1 \ne O$, vì nếu không thì $P_1 Q$ là đường thẳng $OP$, và đường thẳng này chỉ cắt $E$ tại $P$. Vậy $X$ nằm trên đường thẳng $O X_1$. Theo cùng cách, $Y$ nằm trên $O Y_1$.

Vậy $X$, $Y$ và $Z$ thuộc $\langle O, k \rangle$. Không gian con này có số chiều nhiều nhất là $2$, và nó chứa điểm $O$, điểm này không thuộc $E$. Vậy giao của nó với $E$ có số chiều nhiều nhất là $1$. Các điểm $X$, $Y$ và $Z$ thuộc giao này, nên chúng nằm trên một đường thẳng.
:::

Chứng minh chỉ dùng số chiều. Chứng minh không có tọa độ, không có độ dài và không có luật giao hoán. Và chứng minh cần điểm $O$. Không có chiều thứ ba thì không có chỗ để đặt điểm này.

::: example ex:vebl-lift (Một phép nâng trên $\mathbb{F}_3$)
Trong $\mathbf{P}^3(\mathbb{F}_3)$, cho $E$ là mặt phẳng $w = 0$. Lấy $C = [1 : 1 : 1 : 0]$, $P = [1 : 0 : 0 : 0]$, $Q = [0 : 1 : 0 : 0]$, $R = [0 : 0 : 1 : 0]$ và
$$ P' = [2 : 1 : 1 : 0], \qquad Q' = [1 : 2 : 1 : 0], \qquad R' = [1 : 1 : 2 : 0] . $$
Các vectơ là $p' = p + c$, $q' = q + c$ và $r' = r + c$, nên $X = [1 : 2 : 0 : 0]$, $Y = [1 : 0 : 2 : 0]$ và $Z = [0 : 1 : 2 : 0]$. Cho $O = [0 : 0 : 0 : 1]$ và $P_1 = [1 : 0 : 0 : 1]$. Điểm $P_2$ nằm trên $C P_1$ và trên $O P'$. Điểm này là $[2 : 1 : 1 : 1]$, với vectơ $p_1 + c$. Vậy $X_1 = [1 : 2 : 0 : 1]$, từ $p_1 - q$, và $Y_1 = [1 : 0 : 2 : 1]$. Đường thẳng $k$ qua $X_1$ và $Y_1$ chứa $Z$, vì $x_1 - y_1 = (0, 2, 1, 0)$ là $2z$. Nếu ta đặt tọa độ cuối bằng $0$, thì $X_1$ và $Y_1$ trở thành $X$ và $Y$. Đây là cái bóng từ điểm $O$.
:::

## Những mặt phẳng nào nằm trong một không gian?

::: corollary cor:vebl-embedding (Các mặt phẳng trong một không gian) {lean="none: this library has not stated it yet"}
Một mặt phẳng xạ ảnh đẳng cấu với một mặt phẳng của một không gian xạ ảnh tổng hợp có số chiều ít nhất là $3$ khi và chỉ khi nó đẳng cấu với $\mathbf{P}^2(D)$ với một vành chia $D$.
:::

::: proof
Cho $E$ là một mặt phẳng của một không gian như vậy. Theo @thm:vebl-desargues, mọi hình Desargues trong $E$ đều khép kín, nên $E$ là một [[desarguesian-plane|mặt phẳng Desargues]]. Theo phần 2 của @thm:dsrg-coordinates, $E$ đẳng cấu với $\mathbf{P}^2(D)$. Ngược lại, $\mathbf{P}^2(D)$ đẳng cấu với mặt phẳng của $\mathbf{P}^3(D)$ ứng với không gian con tuyến tính $D^3 \oplus 0$ của $D^4$.
:::

Vậy mặt phẳng Moulton không phải là một mặt phẳng của không gian nào có số chiều ít nhất là $3$, và mặt phẳng tự do trên bốn điểm cũng không phải (@cor:plax-free-desargues). Không có tập điểm và đường thẳng nào thỏa V1, V2 và V3 có thể chứa các mặt phẳng này và thêm một điểm nữa.

Phát biểu này cũng giải thích vì sao Desargues là tiên đề đúng cho một mặt phẳng. Phát biểu này nói điều mà một mặt phẳng phải thỏa, nếu mặt phẳng đó có một không gian bao quanh. Pappus nói nhiều hơn: các số giao hoán. Không gian $\mathbf{P}^3(\mathbb{H})$ có một mặt phẳng trong đó Pappus sai.

::: check chk:vebl-desargues
1. Trong chứng minh, vì sao đường thẳng $OP$ phải có một điểm thứ ba $P_1$? Điều gì sẽ sai nếu $P_1 = O$?
2. Không gian có số chiều $3$, và hai tam giác phối cảnh từ $C$ nằm trong hai mặt phẳng khác nhau. Có thể nào $CP$, $CQ$ và $CR$ nằm trong một mặt phẳng không?
3. Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $9$ không phải là mặt phẳng Desargues. $\Pi$ có thể là một mặt phẳng của một không gian xạ ảnh có số chiều ít nhất là $3$ không?
:::

---
title: "Nghịch ảnh có biên"
source: content/G9-differential-topology/02-transversality/02-trnv-preimages.md
source_hash: "be69e7b5"
translator: agent
reviewed_by: ""
---

Một đường cong cắt một mặt có mép có thể dừng lại ở mép. Nếu đường cong chạm vào mép, những điều kỳ lạ có thể xảy ra ở đó. Vì vậy với một đa tạp có biên, ta cần một điều kiện thứ hai, đặt lên ánh xạ biên. @fig:trnv-boundary cho thấy một trường hợp điều kiện này đúng và một trường hợp nó sai.

::: figure fig:trnv-boundary {fig=g9-trnv-boundary width=0.95}
Nửa mặt cầu $X$ với $z \geq 0$, bị cắt bởi hai mặt phẳng. (a) Mặt phẳng $x = 1/2$ hoành với $X$ và với mép của $X$. Nó cắt $X$ theo một nửa đường tròn có hai đầu nằm trên mép. (b) Mặt phẳng $x + z = 1$ hoành với $X$ nhưng không hoành với mép của $X$. Nó cắt $X$ theo cả một đường tròn, và đường tròn này chạm vào mép tại $(1, 0, 0)$.
:::

## Hai điều kiện

::: example ex:trnv-half-sphere (Một nửa mặt cầu và các mặt phẳng)
Gọi $X$ là tập các điểm của $S^2$ với $z \geq 0$, và gọi $f \colon X \to \mathbb{R}^3$ là phép bao hàm. Trong @fig:trnv-boundary (a), mặt phẳng $x = 1/2$ cho nửa đường tròn $y^2 + z^2 = 3/4$, $z \geq 0$. Đây là một đa tạp có biên, và biên của nó là tập gồm hai điểm của nó trên mép.

Bây giờ gọi $Z_m$ là mặt phẳng $z = m(1 - x)$ với $m \neq 0$. Mặt phẳng này gặp mép $\partial X$, tức là đường tròn $x^2 + y^2 = 1$, $z = 0$, chỉ tại $p = (1, 0, 0)$. Vectơ pháp tuyến $(m, 0, 1)$ của $Z_m$ không phải là bội của $p$, nên $f$ hoành với $Z_m$ tại $p$. Tiếp tuyến của $\partial X$ tại $p$ sinh bởi $(0, 1, 0)$, và vectơ này nằm trong mặt phẳng, nên $\partial f$ không hoành với $Z_m$. Với $m = 1$, nghịch ảnh $f^{-1}(Z_1)$ là cả một đường tròn. Nó có một điểm trên $\partial X$, nhưng không có biên. Với $m = -1$, mặt phẳng nằm dưới đĩa $z = 0$ khi $x < 1$, và $f^{-1}(Z_{-1})$ là một điểm duy nhất $p$. Tập này thậm chí không có số chiều $1$ mà đối chiều của $Z_{-1}$ hứa hẹn.
:::

::: theorem thm:trnv-preimage-boundary (Nghịch ảnh qua ánh xạ hoành, trường hợp có biên) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$ là một đa tạp có biên và cho $Z \subseteq N$ là một đa tạp con nhúng có đối chiều $k$, không có biên, đóng hoặc không đóng trong $N$. Cho $f \colon X \to N$ là một ánh xạ trơn với $f \pitchfork Z$ và $\partial f \pitchfork Z$. Khi đó $W = f^{-1}(Z)$ là tập rỗng hoặc là một đa tạp con có biên của $X$, có đối chiều $k$. Biên của nó là $W \cap \partial X$, và các không gian tiếp xúc của nó là
$$ T_xW = (df_x)^{-1}(T_{f(x)}Z) . $$ {#eq:trnv-preimage-tangent}
Nếu $Z$ đóng trong $N$ thì $W$ đóng trong $X$, và $W$ compact nếu $X$ compact.
:::

::: proof
Cho $x \in W$. Theo bản đồ lát cắt (@thm:sie-slice-chart), có một tập mở $V \ni f(x)$ trong $N$ và một phép ngập $\Phi \colon V \to \mathbb{R}^k$ với $Z \cap V = \Phi^{-1}(\mathbf{0})$. Với $q \in Z \cap V$, hạt nhân của $d\Phi_q$ là $T_qZ$. Tập $X' = f^{-1}(V)$ mở trong $X$, và $W \cap X' = (\Phi \circ f)^{-1}(\mathbf{0})$.

Ta kiểm tra rằng $\mathbf{0}$ là một giá trị chính quy của $\Phi \circ f$ trên $X'$. Cho $x' \in W \cap X'$ và $q = f(x')$. Ánh xạ $d\Phi_q$ là toàn ánh và triệt tiêu trên $T_qZ$, nên từ @eq:trnv-transverse-at ta được $d\Phi_q(df_{x'}(T_{x'}X)) = d\Phi_q(T_qN) = \mathbb{R}^k$. Tại một điểm của $W \cap \partial X'$, cùng phép tính đó với $\partial f$ cho thấy $\mathbf{0}$ là một giá trị chính quy của ánh xạ biên. Theo @thm:msrd-preimage-boundary, tập $W \cap X'$ là một đa tạp có biên $W \cap \partial X'$, có đối chiều $k$. Không gian tiếp xúc của nó tại $x$ nằm trong $\ker d(\Phi \circ f)_x$, và hạt nhân này là $(df_x)^{-1}(T_{f(x)}Z)$. Cả hai có số chiều $\dim X - k$, nên chúng bằng nhau.

Các tập $X'$ phủ $W$. Trên phần chung của hai tập như vậy, hai cấu trúc trơn trùng nhau. Thật vậy, trong cả hai cấu trúc, một hàm là trơn khi và chỉ khi ở gần mỗi điểm, nó là hạn chế của một hàm trơn trên $X$. Vậy $W$ là một đa tạp con có biên. Câu cuối của định lý đúng vì $f$ liên tục và một tập con đóng của một không gian compact là compact.
:::

Hai trường hợp ở hai đầu cũng được phép. Nếu $k = 0$ thì $Z$ mở trong $N$ và $W$ mở trong $X$. Nếu $k = \dim X$ thì số chiều của $\partial X$ quá nhỏ để $\partial f$ vừa hoành với $Z$ vừa gặp $Z$. Vậy $W$ là một tập các điểm cô lập ở phần trong của $X$. Nếu $X$ compact và $Z$ đóng thì tập này hữu hạn.

Một đa tạp con $P \subseteq N$ là hoành với $Z$ nếu phép bao hàm của nó hoành với $Z$. Khi đó định lý nói rằng $P \cap Z$ là tập rỗng hoặc là một đa tạp con có số chiều $\dim P + \dim Z - \dim N$.

::: example ex:trnv-sphere-cylinder (Một mặt cầu và một mặt trụ)
Cho $S^2$ là mặt cầu đơn vị và cho $C$ là mặt trụ $(x - a)^2 + y^2 = b^2$ với $b \neq 0$. Ta có thể giả sử $a \geq 0$, vì phép đối xứng $x \mapsto -x$ đổi dấu của $a$. Các vectơ pháp tuyến tại một điểm chung là $(x, y, z)$ và $(x - a, y, 0)$, và cả hai đều khác $\mathbf{0}$. Hai mặt không hoành với nhau tại đó khi và chỉ khi một vectơ là bội của vectơ kia. Điều này đòi hỏi $z = 0$ và $xy - (x - a)y = ay = 0$.

- Nếu $a \neq 0$ thì $y = 0$, nên $x = \pm 1$, và điểm này nằm trên $C$ khi và chỉ khi $b^2 = (\pm 1 - a)^2$.
- Nếu $a = 0$ thì từ $z = 0$ ta được $x^2 + y^2 = 1$, nên $b^2 = 1$.

Trong cả hai trường hợp, $|b| = |1 - a|$ hoặc $|b| = |1 + a|$. Ngược lại, nếu một trong hai đẳng thức này đúng thì $(1, 0, 0)$ hoặc $(-1, 0, 0)$ là một điểm chung có các vectơ pháp tuyến song song. Vậy $S^2$ và $C$ hoành với nhau khi và chỉ khi $|b| \neq |1 - a|$ và $|b| \neq |1 + a|$.

Với $a = 1/2$, hai bán kính xấu là $1/2$ và $3/2$. Với $|b| < 1/2$, trục của mặt trụ đi xuyên qua mặt cầu và giao là hai đường cong đóng. Với $1/2 < |b| < 3/2$, giao là một đường cong đóng, và với $|b| > 3/2$, giao là tập rỗng. Với $|b| = 1/2$, giao là một hình số tám có điểm kép tại $(1, 0, 0)$, và đường cong này không phải là một đa tạp con. Với $|b| = 3/2$, giao là điểm $(-1, 0, 0)$.
:::

## Các họ ánh xạ

G4 đã chứng minh rằng trong một họ hoành, hầu hết mọi thành viên đều hoành (@prop:pou-parametric). Ta cần điều này cho các ánh xạ trên một đa tạp có biên, và cho ánh xạ biên ứng với cùng tham số đó.

::: theorem thm:trnv-parametric (Tính hoành trong một họ ánh xạ, trường hợp có biên) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$ là một đa tạp có biên, cho $S$ và $N$ là các đa tạp không có biên, và cho $Z_1, Z_2, \dots$ là hữu hạn hoặc đếm được đa tạp con nhúng của $N$, không có biên. Cho $F \colon X \times S \to N$ là một ánh xạ trơn. Giả sử $F$ và hạn chế $\partial F$ của nó trên $\partial X \times S$ đều hoành với mỗi $Z_i$. Khi đó, với mọi $s \in S$ nằm ngoài một tập có độ đo không, cả $f_s = F(\cdot, s)$ và $\partial f_s$ đều hoành với mỗi $Z_i$.
:::

::: proof
Trước hết cố định $i$. Phần trong $\operatorname{Int} X$ là một đa tạp không có biên, và $F$ hoành với $Z_i$ trên $\operatorname{Int} X \times S$. Vậy theo @prop:pou-parametric, có một tập $E_i \subseteq S$ có độ đo không sao cho khi $s \notin E_i$, ánh xạ $f_s$ hoành với $Z_i$ tại mọi điểm trong. Chứng minh của mệnh đề đó áp dụng định lý Sard (@thm:pou-sard) cho phép chiếu của $F^{-1}(Z_i)$ lên $S$. Biên $\partial X$ cũng là một đa tạp không có biên. Áp dụng cùng mệnh đề đó cho $\partial F$, ta được một tập $E_i'$ có độ đo không sao cho $\partial f_s \pitchfork Z_i$ khi $s \notin E_i'$.

Cho $s \notin E_i \cup E_i'$ và cho $x \in \partial X$ với $f_s(x) \in Z_i$. Khi đó $d(\partial f_s)_x(T_x(\partial X))$ và $T_{f_s(x)}Z_i$ sinh ra $T_{f_s(x)}N$. Vì $T_x(\partial X) \subseteq T_xX$, ánh xạ $f_s$ cũng hoành với $Z_i$ tại $x$. Hợp đếm được của tất cả các tập $E_i$ và $E_i'$ có độ đo không.
:::

Không thể bỏ cụm từ "ngoài một tập có độ đo không". Với họ $F(x, s) = x + s$ trên nửa đường thẳng $X = [0, \infty)$ và $Z = \{0\}$, ánh xạ $\partial f_s$ đưa điểm $0$ tới $s$. Với $s = 0$, ảnh này nằm trong $Z$ và ánh xạ không hoành. Giả thiết về $F$ cũng cần thiết: nếu $F(x, s) = x^2$ không phụ thuộc vào $s$ thì không có $f_s$ nào hoành với $\{0\}$.

::: check chk:trnv-preimages
1. Cho $X = [0, 1]$, cho $f(x) = x(1 - x)$, và cho $Z = \{0\} \subset \mathbb{R}$. Có $f \pitchfork Z$ không? Có $\partial f \pitchfork Z$ không? Điều này nói gì về $f^{-1}(Z)$?
2. Hãy tìm giao của mặt cầu đơn vị với mặt trụ $(x - 3)^2 + y^2 = b^2$ với mỗi $b > 0$. Với những $b$ nào thì hai mặt hoành với nhau?
3. Trong @thm:trnv-parametric, vì sao $X \times S$ là một đa tạp có biên, và vì sao sẽ có rắc rối nếu $S$ có biên?
:::

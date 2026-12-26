---
title: "Thủ thuật Whitney"
source: content/G9-differential-topology/09-h-cobordism-theorem/04-hcob-whitney.md
source_hash: "411e61b7"
translator: agent
reviewed_by: ""
---

Hai đường cong trên một tờ giấy cắt nhau tại hai điểm, và giữa hai điểm này chúng bao một miền nhỏ giống như hai mặt của một thấu kính. Bạn kéo một đường cong qua miền này, và cả hai chỗ cắt đều mất đi. @fig:hcob-disc cho thấy tình huống tương tự với hai tờ có số chiều cao hơn. Bây giờ miền đó là một đĩa có số chiều $2$ trong một không gian lớn, và hai tờ có nhiều hướng không nằm trong đĩa. Khi nào ta vẫn có thể kéo một tờ qua đĩa?

::: figure fig:hcob-disc {fig=g9-hcob-disc width=1.0}
Hai tờ gặp nhau tại $p$ và $q$. Trong hình vẽ này, $M$ là một mặt và $N$ là một đường cong. (a) Cung $C$ trong $M$ và cung $C'$ trong $N$ tạo thành biên của đĩa $D$. Phần còn lại của đĩa không gặp tờ nào. (b) Một hình vẽ trong số chiều $3$ che giấu một khó khăn. Đĩa có thể chạy xuyên qua một tờ tại các điểm khác. Nếu cả hai tờ có đối chiều ít nhất là $3$ thì một phép đẩy nhẹ đĩa làm mất các điểm này.
:::

## Đĩa

Cho $P$ là một đa tạp không có biên, và cho $M$ và $N$ là hai đa tạp con hoành với nhau, có số chiều $r$ và $s$ với $r + s = \dim P$. Cả hai là các tập con đóng của $P$. Chúng gặp nhau tại các điểm cô lập.

::: definition def:hcob-whitney-disc (Đĩa Whitney) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $p$ và $q$ là hai điểm của $M \cap N$. Cho $C$ là một cung nhúng trong $M$ và $C'$ là một cung nhúng trong $N$, cả hai đi từ $p$ đến $q$ và không chứa điểm nào khác của $M \cap N$. Một **đĩa Whitney** của $p$ và $q$ là một phép nhúng trơn $g$ từ một lân cận mở $O$ của hình thấu kính
$$ L = \{ (a, b) \in \mathbb{R}^2 : a^2 - 1 \leq b \leq 0 \} $$ {#eq:hcob-lens}
vào $P$ với các tính chất sau. Nó biến cạnh dưới $b = a^2 - 1$ của $L$ thành $C$ và biến cạnh trên $b = 0$ thành $C'$. Trong $O$, gọi $\gamma$ là parabol $b = a^2 - 1$ và $\gamma'$ là đường thẳng $b = 0$. Khi đó $g^{-1}(M) = \gamma$ và $g^{-1}(N) = \gamma'$, và $g$ hoành với $M$ và với $N$ dọc theo các đường cong này.
:::

Hai góc của $L$ là $(-1, 0)$ và $(1, 0)$. Chúng được đưa đến $p$ và $q$. Ở đây, *hoành dọc theo $\gamma$* có nghĩa là $g$ không tiếp xúc với $M$ theo hướng cắt ngang $\gamma$.

::: lemma lem:hcob-disc-exists (Khi nào có một đĩa Whitney) {lean="none: Mathlib không có tính hoành của các ánh xạ với một đa tạp con"}
Cho $r \geq 2$, $s \geq 3$, và cho $p$, $q$, $C$ và $C'$ như trong @def:hcob-whitney-disc. Giả sử một trong các điều kiện sau được thỏa mãn.

1. $r \geq 3$, và vòng chạy dọc theo $C$ rồi trở về dọc theo $C'$ co rút được trong $P$.
2. Phần bù $P \setminus N$ đơn liên.

Khi đó có một đĩa Whitney của $p$ và $q$ với hai cạnh $C$ và $C'$.
:::

::: proof
*Kế hoạch.* Ta dựng một dải hẹp dọc theo hai cung. Mép trong của dải là một vòng nằm ngoài cả hai tờ. Giả thiết cho phép lấp vòng này bằng một đĩa, và vị trí tổng quát làm cho đĩa trở thành đĩa nhúng.

*Các góc.* Ở gần $p$, các đa tạp $M$ và $N$ là các tập không điểm của các ánh xạ trơn vào $\mathbb{R}^s$ và $\mathbb{R}^r$, và các ánh xạ này cùng nhau tạo thành một bản đồ, vì $M \pitchfork N$. Vậy có các tọa độ $(x, y) \in \mathbb{R}^r \times \mathbb{R}^s$ với $M = \{ y = 0 \}$ và $N = \{ x = 0 \}$. Sau một phép đổi các tọa độ $x$ và một phép đổi các tọa độ $y$, cung $C$ là nửa đường thẳng của trục thứ nhất của $\mathbb{R}^r$, và $C'$ là nửa đường thẳng của trục thứ nhất của $\mathbb{R}^s$. Mặt phẳng của hai trục này, với các tọa độ $x_1$ và $y_1$, chứa dải ở gần $p$. Điều tương tự đúng tại $q$. Ở cả hai góc, ta cố định ánh xạ $(a, b) \mapsto (x_1, y_1) = (-b, \, b - a^2 + 1)$, với mọi tọa độ khác bằng $0$. Định thức của nó là $-2a$, nên tại $(-1, 0)$ và tại $(1, 0)$ nó là một vi phôi địa phương lên mặt phẳng. Nó biến $\gamma$ thành đường thẳng $y_1 = 0$, biến $\gamma'$ thành đường thẳng $x_1 = 0$, và biến $L$ vào góc phần tư $x_1, y_1 \geq 0$. Ta tham số hóa $C$ bằng $\gamma$ và $C'$ bằng $\gamma'$ sao cho điều này đúng ở gần các góc.

*Dải.* Dọc theo $C$, ta chọn một trường vectơ trơn $X$ không tiếp xúc với $M$ tại điểm nào. Ở gần hai đầu, nó là ảnh của $\partial/\partial b$ qua ánh xạ góc, với thành phần theo $y_1$ bằng $1$. Một trường như thế tồn tại, vì phân thớ pháp của $M$ trên cung là tầm thường và $\mathbb{R}^s \setminus 0$ liên thông khi $s \geq 2$. Theo cùng cách, ta chọn một trường dọc theo $C'$ không tiếp xúc với $N$. Việc này cần $r \geq 2$. Có một ánh xạ trơn $g_0$ từ một lân cận của $\partial L$ vào $P$ có các giá trị đã cho trên $\gamma$ và $\gamma'$, có các đạo hàm đã cho theo hướng cắt ngang các đường cong này, và là ánh xạ góc ở gần hai góc. Để có nó, hãy ghép các ánh xạ trên các mảnh nhỏ bằng một phân hoạch đơn vị và phép co rút của @lem:trnv-retraction. Trên $\partial L$, ánh xạ $g_0$ đơn ánh và có đạo hàm đơn ánh, nên nó là một phép nhúng ở gần $\partial L$. Tại một điểm của $\gamma$, một trong các hàm xác định $M$, sau khi hợp với $g_0$, có đạo hàm khác $0$ theo hướng cắt ngang $\gamma$. Tập không điểm của hàm đó ở gần điểm này là một đường cong. Đường cong này chứa $\gamma$ và tập $g_0^{-1}(M)$, nên $g_0^{-1}(M) = \gamma$ tại đó. Các điểm của $C'$ ở xa $p$ và $q$ có một khoảng cách dương đến $M$. Vậy $g_0^{-1}(M) = \gamma$ trên một lân cận nhỏ $O_1$ của $\partial L$, và $g_0^{-1}(N) = \gamma'$ trên lân cận đó.

*Đĩa.* Lấy $L_1 \subset \operatorname{int} L$ là một đĩa trơn nhỏ hơn một chút với $L \setminus \operatorname{int} L_1 \subset O_1$, và lấy $L_0 \subset \operatorname{int} L_1$ là một đĩa còn nhỏ hơn một chút nữa, cũng với $L \setminus \operatorname{int} L_0 \subset O_1$. Vòng $g_0(\partial L_0)$ đồng luân trong $P$ với vòng $C \cup C'$, và nó không gặp $M \cup N$. Với điều kiện 1, nó co rút được trong $P$, và với điều kiện 2, nó co rút được trong $P \setminus N$. Vậy có một ánh xạ liên tục $f$ trên $O_1 \cup L_1$ bằng $g_0$ ở ngoài $L_0$, và trong trường hợp thứ hai thì $f(L_1) \cap N = \emptyset$. Lấy $L_2$ là một đĩa trơn trong $O_1 \cup L_1$ chứa $L$ trong phần trong của nó. Ta áp dụng @prop:trnv-discs cho $f$ trên $L_2$, trong số chiều $r + s \geq 5$. Chứng minh của mệnh đề đó chỉ thay đổi ánh xạ ở nơi mà một hàm cắt nào đó khác $0$. Hàm này có thể bằng $0$ trên một tập compact bất kỳ chứa một lân cận của biên và trên đó $f$ là một phép dìm trơn đơn ánh. Ta cho nó bằng $0$ trên $L_2 \setminus \operatorname{int} L_1$. Vậy ta được một phép nhúng $g$ bằng $g_0$ trên $L_2 \setminus L_1$. Trên phần bị thay đổi, nó tránh được các đa tạp con cho trước có đối chiều ít nhất là $3$. Với điều kiện 1, ta lấy $M$ và $N$, có các đối chiều $s$ và $r$. Với điều kiện 2, ta chỉ lấy $M$. Khi đó $N$ có thể có đối chiều $2$, nhưng $g$ gần $f$ tùy ý, nên $g(L_1)$ không gặp $N$. Do đó $g^{-1}(M) = \gamma$ và $g^{-1}(N) = \gamma'$.
:::

## Các dấu

Riêng đĩa thì chưa đủ. Ta còn phải biết hai tờ rời khỏi đĩa theo những hướng nào. Đây là phần khó, và các dấu xuất hiện ở đây. Gọi $E = g^* TP / TO$ là phân thớ pháp của $g$ trên $O$, có hạng $r + s - 2$. Dọc theo $\gamma$, không gian tiếp xúc của $M$ có ảnh $\xi$ trong $E$, có hạng $r - 1$. Dọc theo $\gamma'$, không gian tiếp xúc của $N$ có ảnh $\zeta$ trong $E$, có hạng $s - 1$. Tại các góc, $E = \xi \oplus \zeta$.

::: lemma lem:hcob-bundle (Phân thớ trên một tập hình sao) {lean="none: Mathlib không có phát biểu rằng một phân thớ vectơ trên một đáy co rút được là tầm thường"}
Cho $L \subset \mathbb{R}^i$ là một tập compact và có hình sao đối với $\mathbf{0}$, và cho $E$ là một phân thớ vectơ con trơn của $O \times \mathbb{R}^K$ trên một tập mở $O \supset L$. Khi đó $E$ có một khung trơn trên một lân cận của $L$.
:::

::: proof
Gọi $\pi_o$ là phép chiếu trực giao từ $\mathbb{R}^K$ lên thớ $E_o$. Nó phụ thuộc trơn vào $o$. Vì $L$ compact, có một số $m$ sao cho $\| \pi_{o'} - \pi_{o''} \| < 1$ với mọi $o$ ở gần $L$ và mọi $l < m$, trong đó $o' = \frac{l}{m} o$ và $o'' = \frac{l+1}{m} o$. Nếu $\mathbf{e} \in E_{o'}$ và $\pi_{o''}\mathbf{e} = \mathbf{0}$ thì $|\mathbf{e}| = |(\pi_{o'} - \pi_{o''}) \mathbf{e}| < |\mathbf{e}|$, trừ khi $\mathbf{e} = \mathbf{0}$. Vậy $\pi_{o''} \colon E_{o'} \to E_{o''}$ là một đẳng cấu. Ánh xạ hợp $\pi_o \circ \pi_{(m-1)o/m} \circ \dots \circ \pi_{o/m}$ biến một cơ sở của $E_{\mathbf{0}}$ thành một cơ sở của $E_o$, một cách trơn theo $o$.
:::

Các phân thớ dưới đây là các phân thớ con của một phân thớ tầm thường: hãy nhúng $P$ vào $\mathbb{R}^K$, và lấy các phần bù trực giao thay cho các thương. Hình thấu kính có hình sao đối với $(0, -\frac12)$, vì nó lồi.

::: lemma lem:hcob-frame (Khung trên đĩa) {lean="none: Mathlib không có phân thớ pháp của một đa tạp con"}
Cho $g$ là một đĩa Whitney với $r \geq 2$ và $s \geq 3$. Giả sử $M$, $N$ và $P$ có định hướng, và giả sử các số giao tại $p$ và $q$ ngược dấu nhau. Khi đó, sau khi thu nhỏ $O$, phân thớ $E$ có một khung trơn $(\mathbf{v}_1, \dots, \mathbf{v}_{r-1}, \mathbf{w}_1, \dots, \mathbf{w}_{s-1})$ sao cho

- các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_{r-1}$ sinh ra $\xi$ dọc theo $\gamma$, và
- các vectơ $\mathbf{w}_1, \dots, \mathbf{w}_{s-1}$ sinh ra $\zeta$ dọc theo $\gamma'$.
:::

::: proof
*Kế hoạch.* Ta định nghĩa các $\mathbf{v}_i$ trên hai cạnh của hình thấu kính. Các dấu quyết định xem hai định nghĩa có khớp nhau tại góc $q$ hay không. Sau đó ta mở rộng các $\mathbf{v}_i$ lên hình thấu kính, và ở bước này chỉ có số chiều là quan trọng. Các $\mathbf{w}_j$ đến sau cùng và không gây khó khăn gì.

*Dọc theo các cạnh.* Chọn một khung $\mathbf{v}$ của $\xi$ dọc theo $\gamma$ và một khung $\mathbf{w}$ của $\zeta$ dọc theo $\gamma'$, là hằng trong các bản đồ góc. Dọc theo $\gamma'$, ta còn cần một phần bù $\xi'$ của $\zeta$ trong $E$ bằng $\xi$ ở gần các góc. Phần bù này tồn tại: tại mỗi điểm, các phép chiếu từ $E$ lên $\zeta$ tạo thành một tập lồi, nên các phép chiếu ở gần các góc mở rộng được bằng một phân hoạch đơn vị, và $\xi'$ là hạt nhân. Hãy nối dài khung $\mathbf{v}$ từ $p$ dọc theo $\gamma'$ thành một khung $\mathbf{v}'$ của $\xi'$. Bây giờ tại $q$ có hai khung của $\xi$, đó là $\mathbf{v}$ đến từ $\gamma$ và $\mathbf{v}'$ đến từ $\gamma'$.

*Các dấu.* Gọi $\dot{C}$ và $\dot{C}'$ là các vận tốc của hai cung đi từ $p$ đến $q$. Các cơ sở $(\dot{C}, \mathbf{v})$ của $TM$ dọc theo $C$ và $(\dot{C}', \mathbf{w})$ của $TN$ dọc theo $C'$ có định hướng không đổi. Vậy với một dấu không đổi $\varepsilon$,
$$ I_p = \varepsilon \cdot \operatorname{or}( \dot{C}, \mathbf{v}, \dot{C}', \mathbf{w} )_p , \qquad I_q = \varepsilon \cdot \operatorname{or}( \dot{C}, \mathbf{v}, \dot{C}', \mathbf{w} )_q , $$ {#eq:hcob-corner-signs}
trong đó $\operatorname{or}$ là dấu của một cơ sở của $TP$. Ta chuyển $\dot{C}'$ đến vị trí thứ hai, và việc này cho cùng một nhân tử ở cả hai góc. Định hướng của mặt phẳng và định hướng của $P$ cho một định hướng trên $E$. Trong mặt phẳng, $(\dot{C}, \dot{C}')$ là một cơ sở dương tại $(-1, 0)$, với $\dot{C} = (1, -2)$ và $\dot{C}' = (1, 0)$. Tại $(1, 0)$ nó là một cơ sở âm, với $\dot{C} = (1, 2)$ và $\dot{C}' = (1, 0)$. Vậy
$$ I_p = - I_q \quad \Longleftrightarrow \quad \operatorname{or}(\mathbf{v}, \mathbf{w})_p = \operatorname{or}(\mathbf{v}, \mathbf{w})_q . $$ {#eq:hcob-sign-frame}
Khung $(\mathbf{v}', \mathbf{w})$ của $E$ được xác định trên toàn bộ $\gamma'$, nên nó có cùng định hướng ở hai đầu. Tại $p$, nó là $(\mathbf{v}, \mathbf{w})$. Do đó khi các dấu ngược nhau, $\mathbf{v}$ và $\mathbf{v}'$ có cùng định hướng trong $\xi$ tại $q$. Nhóm các ma trận $(r-1) \times (r-1)$ có định thức dương là liên thông đường (@lem:tubn-gl). Vậy ta có thể đổi $\mathbf{v}'$ ở gần $q$ cho đến khi nó bằng $\mathbf{v}$ tại đó. Bây giờ $\mathbf{v}$ được xác định trên $\partial L$. Nó mở rộng trơn được lên một lân cận của $\partial L$, vì nó là hằng trong các bản đồ góc.

*Mở rộng $\mathbf{v}$.* Theo @lem:hcob-bundle, $E$ tầm thường trên hình thấu kính. Trong một tầm thường hóa, $\mathbf{v}$ là một vòng gồm các bộ $r - 1$ vectơ độc lập tuyến tính trong $\mathbb{R}^m$, $m = r + s - 2$. Ta khẳng định rằng một vòng gồm các bộ $i$ vectơ độc lập trong $\mathbb{R}^m$ mở rộng được lên đĩa $L$ nếu $m - i \geq 2$. Ở đây $m - (r - 1) = s - 1 \geq 2$. Ta chứng minh bằng quy nạp theo $i$. Vectơ thứ nhất là một vòng trong $\mathbb{R}^m \setminus 0$. Vì $m \geq 3$, không gian này đơn liên (@prop:fgrp-sphere), nên $\mathbf{v}_1$ mở rộng được lên $L$ mà không có không điểm. Phần bù trực giao của $\mathbf{v}_1$ là một phân thớ tầm thường có hạng $m - 1$ trên $L$. Trên $\partial L$, các hình chiếu của $\mathbf{v}_2, \dots, \mathbf{v}_i$ lên phần bù này độc lập, và theo giả thiết quy nạp, chúng mở rộng được vì $m - 1 - (i - 1) \geq 2$. Trên $\partial L$, hiệu giữa $\mathbf{v}_j$ và hình chiếu của nó là một hàm nhân với $\mathbf{v}_1$, và ta mở rộng hàm này lên $L$ theo cách bất kỳ. Tất cả cùng nhau cho một mở rộng của $\mathbf{v}_1, \dots, \mathbf{v}_i$. Ta làm việc này cho một đĩa nhỏ hơn một chút, để ở gần $\partial L$ mở rộng này là khung trơn $\mathbf{v}$ mà ta đã có. Sau đó một phép xấp xỉ không thay đổi gì ở gần $\partial L$ làm cho nó trơn ở mọi nơi (@thm:trnv-whitney-approximation).

*Khung $\mathbf{w}$.* Dọc theo $\gamma'$, không gian $\zeta$ là một phần bù của không gian sinh bởi $\mathbf{v}$. Như trước, tại mỗi điểm, các phép chiếu lên không gian sinh bởi $\mathbf{v}$ tạo thành một tập lồi. Vậy có một phần bù $\zeta^+$ của không gian sinh này trên toàn bộ $L$, và trên một $O$ nhỏ hơn, bằng $\zeta$ dọc theo $\gamma'$. Đó là một phân thớ tầm thường, và ta lấy một khung của nó.
:::

Nếu hai dấu bằng nhau thì hai khung tại $q$ có định hướng ngược nhau, và không cách chọn đĩa nào sửa được điều này. Điều đó là tất yếu, vì tổng của các dấu không thay đổi dưới một phép đẳng luân.

## Phép đẳng luân

::: theorem thm:hcob-whitney-trick (Thủ thuật Whitney) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $P$ là một đa tạp có định hướng không có biên, và cho $M$ và $N$ là hai đa tạp con có định hướng hoành với nhau, có số chiều $r \geq 2$ và $s \geq 3$, là các tập con đóng, với $r + s = \dim P$. Cho $p$ và $q$ là hai điểm của $M \cap N$ có các số giao ngược dấu nhau. Cho $C \subset M$ và $C' \subset N$ là hai cung nhúng từ $p$ đến $q$ không chứa điểm nào khác của $M \cap N$. Giả sử

1. Số chiều $r \geq 3$ và vòng $C \cup C'$ co rút được trong $P$, hoặc
2. Phần bù $P \setminus N$ đơn liên.

Khi đó có một phép đẳng luân $\Phi$ của không gian bao quanh $P$ có giá compact sao cho $\Phi_1(M)$ hoành với $N$ và
$$ \Phi_1(M) \cap N = (M \cap N) \setminus \{ p, q \} . $$ {#eq:hcob-whitney}
Nó giữ cố định các điểm ở gần các điểm khác của $M \cap N$.
:::

Việc di chuyển $M$ bằng phép đẳng luân này là **thủ thuật Whitney**.

::: proof
*Kế hoạch.* Ta gắn vào đĩa các tọa độ mà trong đó cả hai tờ đều thẳng. Trong các tọa độ này, phép đẳng luân là chuyển động của một đường cong trong mặt phẳng, và chuyển động này giảm dần theo các hướng khác.

*Các tọa độ quanh đĩa.* Lấy một đĩa Whitney $g \colon O \to P$ từ @lem:hcob-disc-exists và khung của @lem:hcob-frame. Ta muốn có một phép nhúng trơn $\Phi^{\circ}$ từ $O \times \{ |x| < \theta \} \times \{ |y| < \theta \}$ vào $P$, với $x \in \mathbb{R}^{r-1}$ và $y \in \mathbb{R}^{s-1}$. Phép nhúng này phải thỏa mãn $\Phi^\circ(o, 0, 0) = g(o)$ và
$$ (\Phi^\circ)^{-1}(M) = \{ (o, x, 0) : o \in \gamma \} , \qquad (\Phi^\circ)^{-1}(N) = \{ (o, 0, y) : o \in \gamma' \} . $$ {#eq:hcob-straight-sheets}
Cho $P \subseteq \mathbb{R}^K$, và cho $\rho$, $\rho_M$ và $\rho_N$ là các phép co rút trơn lên $P$, $M$ và $N$ (@lem:trnv-retraction). Hãy nâng khung lên thành các vectơ trong $TP$ dọc theo $g$, với $\mathbf{v}_i \in TM$ dọc theo $\gamma$ và $\mathbf{w}_j \in TN$ dọc theo $\gamma'$. Với $o \in \gamma$, đặt
$$ \mathbf{c}(o, x) = \rho_M\Bigl( g(o) + \sum x_i \mathbf{v}_i \Bigr) - \Bigl( g(o) + \sum x_i \mathbf{v}_i \Bigr) . $$ {#eq:hcob-correction}
Hiệu này bằng $\mathbf{0}$ khi $x = 0$, và đạo hàm của nó tại đó bằng $0$, vì các $\mathbf{v}_i$ tiếp xúc với $M$. Hãy mở rộng $\mathbf{c}$ một cách trơn ra mọi $o \in O$, là hằng trên các đoạn thẳng ngắn cắt ngang $\gamma$, với một hàm cắt. Theo cùng cách, $\rho_N$ cho một số hạng hiệu chỉnh $\mathbf{c}'(o, y)$, bắt đầu với $o \in \gamma'$. Đặt
$$ \Phi^\circ(o, x, y) = \rho\Bigl( g(o) + \sum x_i \mathbf{v}_i(o) + \sum y_j \mathbf{w}_j(o) + \mathbf{c}(o, x) + \mathbf{c}'(o, y) \Bigr) . $$ {#eq:hcob-tube-map}
Với $o \in \gamma$ và $y = 0$, điểm trong ngoặc nằm trong $M$, vì $\mathbf{c}'(o, 0) = \mathbf{0}$. Với $o \in \gamma'$ và $x = 0$, nó nằm trong $N$. Tại $(o, 0, 0)$, đạo hàm của $\Phi^\circ$ là một đẳng cấu. Vậy sau khi thu nhỏ $O$ và khi $\theta$ nhỏ, ánh xạ này là một phép nhúng. Tập $(\Phi^\circ)^{-1}(M)$ có số chiều $r$ và chứa tập $\{ (o, x, 0) : o \in \gamma \}$ có cùng số chiều. Vậy ở gần $\gamma$ hai tập bằng nhau. Ở xa $\gamma$, đĩa có một khoảng cách dương đến $M$. Vậy đẳng thức thứ nhất của @eq:hcob-straight-sheets đúng với $\theta$ nhỏ và $O$ nhỏ hơn, và đẳng thức thứ hai suy ra theo cùng cách.

*Chuyển động trong mặt phẳng.* Lấy $\kappa$ là một hàm trơn có giá compact trong $O$, với $\kappa \geq 0$ và $\kappa > 0$ trên $L$. Gọi $G_t$ là dòng của trường $\kappa \, \partial/\partial b$, xem @fig:hcob-model. Nó di chuyển mỗi điểm của $\gamma$ lên trên hoặc không di chuyển điểm đó. Một điểm có $|a| \leq 1$ xuất phát trong $L$. Vì $\kappa$ có một giá trị nhỏ nhất dương trên $L$, điểm này vượt qua đường thẳng $b = 0$ trước một thời điểm $T$ chung cho mọi điểm như thế. Một điểm của $\gamma$ có $|a| > 1$ thì có $b > 0$ ngay từ đầu. Vậy $G_T(\gamma) \cap \gamma' = \emptyset$.

*Chuyển động trong $P$.* Lấy $\chi \colon [0, \infty) \to [0, 1]$ là một hàm trơn với $\chi(0) = 1$ và $\chi(a) = 0$ khi $a \geq \theta^2/2$. Định nghĩa
$$ \Phi_t\bigl( \Phi^\circ(o, x, y) \bigr) = \Phi^\circ\bigl( G_{t T \chi(|x|^2 + |y|^2)}(o) , x, y \bigr) , $$ {#eq:hcob-whitney-isotopy}
và cho $\Phi_t$ là ánh xạ đồng nhất ở ngoài ảnh của $\Phi^\circ$. Đây là một phép đẳng luân của không gian bao quanh có giá compact. Ở ngoài ảnh này, cả $M$ và $N$ đều không thay đổi. Ở bên trong, các điểm của $\Phi_1(M)$ là các điểm $\Phi^\circ(G_{T\chi(|x|^2)}(o), x, 0)$ với $o \in \gamma$. Một điểm như thế chỉ nằm trong $N$ nếu $x = 0$ và $G_T(o) \in \gamma'$, và điều này không xảy ra. Trước khi di chuyển, các điểm của $M \cap N$ nằm trong ảnh của $\Phi^\circ$ là các điểm có $x = 0$, $y = 0$ và $o \in \gamma \cap \gamma'$, tức là $p$ và $q$. Vậy @eq:hcob-whitney đúng. Ảnh của $\Phi^\circ$ là một lân cận nhỏ của $D$, nên các điểm khác của $M \cap N$ có các lân cận không bị di chuyển.
:::

::: figure fig:hcob-model {fig=g9-hcob-model width=1.0}
Mô hình trong mặt phẳng của đĩa. (a) Các đường cong $\gamma$ và $\gamma'$ với hình thấu kính $L$ ở giữa, và trường $\kappa \, \partial/\partial b$, bằng $0$ ở ngoài đường cong nét đứt. (b) Dòng đã đưa $\gamma$ qua bên kia đường thẳng $\gamma'$. Trong một mặt phẳng song song với $x \neq 0$, đường cong của $M$ vẫn có thể cắt đường thẳng $b = 0$. Nhưng $N$ không có điểm nào ở đó.
:::

## Đếm các điểm

::: corollary cor:hcob-whitney-count (Ít điểm nhất có thể) {lean="none: Mathlib không có số giao của các đa tạp con"}
Trong tình huống của @thm:hcob-whitney-trick, giả sử $M$ và $N$ compact và liên thông. Giả sử $P$ đơn liên và $r \geq 3$, hoặc $P \setminus N$ đơn liên. Khi đó có một phép đẳng luân của không gian bao quanh $P$ có giá compact di chuyển $M$ đến một đa tạp con hoành với $N$ và gặp $N$ tại đúng $|I(M, N)|$ điểm.
:::

::: proof
Nếu số điểm lớn hơn $|I(M, N)|$ thì có hai điểm có dấu ngược nhau. Vì $r, s \geq 2$, các đa tạp $M$ và $N$ vẫn liên thông khi ta bỏ đi các điểm khác của tập hữu hạn $M \cap N$. Vậy có các cung $C$ và $C'$ như trong định lý, và ta chọn chúng trơn và nhúng. Định lý làm mất hai điểm này. Các điều kiện không thay đổi, vì $N$ đứng yên tại chỗ. Sau hữu hạn bước, mọi điểm đều có cùng dấu.
:::

::: example ex:hcob-s2-s3 (Ba điểm trong một tích của các mặt cầu)
Cho $P = S^2 \times S^3$, một đa tạp có số chiều $5$. Viết một điểm của $S^2$ bằng kinh độ $\vartheta$ và góc $\tau \in [0, \pi]$ tính từ cực bắc. Với $a \geq 0$, đặt
$$ f_a(\vartheta, \tau) = (\vartheta, m_a(\tau)) , \qquad m_a(\tau) = \tau + a \sin 2\tau , $$ {#eq:hcob-latitude}
đó là một ánh xạ trơn $S^2 \to S^2$ khi $a \leq 1$. Gọi $x_0$ là điểm có $\vartheta = 0$ và $\tau = \frac{\pi}{2}$, và đặt $N = \{ x_0 \} \times S^3$. Mặt cầu
$$ M_a = \{ (f_a(x), x) : x \in S^2 \} \subset S^2 \times S^3 , $$
trong đó $S^2$ là xích đạo của $S^3$ ở nhân tử thứ hai, là một mặt cầu nhúng với mỗi $a$, vì tọa độ thứ hai đơn ánh.

*Các điểm.* Một điểm của $M_a \cap N$ ứng với $\vartheta = 0$ và $m_a(\tau) = \frac{\pi}{2}$. Khi $a = 1$, phương trình này có các nghiệm $\tau = \frac{\pi}{2}$ và $\tau = \frac{\pi}{2} \pm u$ với $\sin 2u = u$, $u \approx 0.948$. Đạo hàm $m_1'(\tau) = 1 + 2\cos 2\tau$ bằng $-1$ tại điểm giữa và dương tại hai điểm kia. Vậy các dấu là $+$, $-$, $+$, với các định hướng thích hợp.

*Đĩa.* Gọi $C$ là phần của $M_1$ có $\vartheta = 0$ và $\frac{\pi}{2} \leq \tau \leq \frac{\pi}{2} + u$. Nó nối điểm có dấu $-$ với một điểm có dấu $+$. Gọi $C' \subset N$ là cung có cùng các tọa độ thứ hai. Các điểm $((0, b), (0, \tau))$ với $\frac{\pi}{2} \leq \tau \leq \frac{\pi}{2} + u$ và $m_1(\tau) \leq b \leq \frac{\pi}{2}$ tạo thành một đĩa $D$ giữa $C$ và $C'$. Tọa độ thứ hai cho thấy $D$ chỉ gặp $M_1$ tại các điểm của $C$, và tọa độ thứ nhất cho thấy $D$ chỉ gặp $N$ tại các điểm của $C'$. Vậy $D$ là một đĩa Whitney. Phần bù của $N$ là $\mathbb{R}^2 \times S^3$, sai khác một vi phôi, và nó đơn liên. Đây là điều kiện 2 của @thm:hcob-whitney-trick với $r = 2$ và $s = 3$.

*Phép đẳng luân.* Ở đây ta cũng thấy ngay một phép đẳng luân: hãy cho $a$ đi từ $1$ đến $0$. Khi $a < \frac12$, hàm $m_a$ tăng, và $M_a$ gặp $N$ tại một điểm. Tại $a = \frac12$, ba điểm nhập vào nhau.
:::

## Thủ thuật dừng lại ở đâu

Trong số chiều $r + s = 4$ với $r = s = 2$, ba bước không còn dùng được. Một đĩa trong một đa tạp có số chiều $4$ nói chung có các điểm kép, và một chuyển động nhỏ không làm mất chúng. Đĩa cũng gặp các mặt $M$ và $N$ tại các điểm khác. Khung $\mathbf{v}$ là một vòng gồm các vectơ đơn lẻ trong $\mathbb{R}^2$, và nó chỉ mở rộng được lên đĩa nếu nó có số vòng quấn bằng $0$. Trong số chiều từ $5$ trở lên có đủ chỗ cho cả ba bước.

::: pitfall pit:hcob-isotopy-of-one (Tờ nào di chuyển?)
Phép đẳng luân di chuyển $M$ và giữ nguyên $N$. Nếu có các đa tạp con khác mà $M$ không được cắt qua thì định lý không nói gì về chúng. Trong mục tiếp theo, mặt cầu dán của một quai di chuyển qua mặt cầu đai, và nó có thể va vào các mặt cầu dán khác. Cách khắc phục là di chuyển tất cả các mặt cầu dán bằng cùng một phép đẳng luân của không gian bao quanh.
:::

::: check chk:hcob-whitney
1. Bước nào trong chứng minh của @lem:hcob-disc-exists dùng số chiều $5$, và bước nào dùng đối chiều $3$ của $M$?
2. Cho $r = 2$ và $s = 3$. Các hạng của $\xi$ và $\zeta$ là bao nhiêu? Có bao nhiêu vectơ phải được mở rộng lên đĩa?
3. Trong @fig:hcob-model (b), một đường cong của một mặt phẳng song song vẫn cắt đường thẳng. Tại sao đó không phải là một giao điểm của $\Phi_1(M)$ với $N$?
4. Tại sao định lý cần các dấu ngược nhau, mặc dù đĩa tồn tại mà không cần điều kiện này?
:::

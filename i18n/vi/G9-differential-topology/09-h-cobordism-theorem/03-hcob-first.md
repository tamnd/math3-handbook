---
title: "Một cặp khử lẫn nhau"
source: content/G9-differential-topology/09-h-cobordism-theorem/03-hcob-first.md
source_hash: "79b03362"
translator: agent
reviewed_by: ""
---

Một thung lũng và một cái đèo ở bên cạnh có thể cùng nhau biến mất. Hãy đổ cát vào thung lũng cho đến ngang đèo, và mặt đất lại là một sườn dốc bình thường. Với các quai, đây là cách duy nhất mà ta dùng để bỏ đi bất cứ thứ gì trong chương này.

::: example ex:hcob-birth (Hai điểm tới hạn gặp nhau)
Với một số thực $t$, đặt $u_t(x) = x^3 - 3tx$. Khi đó $u_t'(x) = 3(x^2 - t)$.

- Khi $t = 1$, có một cực đại địa phương tại $x = -1$ với giá trị $2$ và một cực tiểu địa phương tại $x = 1$ với giá trị $-2$.
- Khi $t = 0$, cả hai đã nhập vào nhau tại $x = 0$. Điểm tới hạn này suy biến.
- Khi $t = -1$, ta có $u_t' \geq 3$, và không có điểm tới hạn nào.

Bây giờ hãy cộng thêm một bình phương: $f_t(x, y) = x^3 - 3tx + y^2$ trên $\mathbb{R}^2$. Khi $t = 1$, điểm $(1, 0)$ có chỉ số $0$ và điểm $(-1, 0)$ có chỉ số $1$. Hàng dưới của @fig:hcob-birth cho thấy các tập $\{ f_1 \leq c \}$. Với $c = -3$, ta thấy một miền có một đường biên ở bên trái. Tại $c = -2$, một đĩa xuất hiện, đó là một 0-quai. Tại $c = 2$, một dải nối đĩa với miền ở bên trái, đó là một 1-quai. Kết quả trông giống như tập ứng với $c = -3$. Vậy hai quai cùng nhau không thay đổi gì, và với $t = -1$ thì chúng không có mặt.
:::

::: figure fig:hcob-birth {fig=g9-hcob-birth width=1.0}
Hàng trên: đồ thị của $x^3 - 3tx$ với $t = 1$, $t = 0$ và $t = -1$. Hai điểm tới hạn gặp nhau và biến mất. Hàng dưới: các tập $x^3 - 3x + y^2 \leq c$ với $c = -3$, $c = 0$ và $c = 3$. Đầu tiên có một miền, sau đó một đĩa xuất hiện, rồi một dải nối cả hai.
:::

Giữa hai điểm tới hạn của $f_1$ có đúng một đường của gradient. Đây là điều kiện cho trường hợp tổng quát. Trong ngôn ngữ của các quai, đường này là một điểm mà tại đó mặt cầu dán của quai trên gặp mặt cầu đai của quai dưới.

## Định lý

::: theorem thm:hcob-first-cancellation (Định lý khử thứ nhất) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên và không có quai"}
Cho $Y$ là một $n$-đa tạp có biên compact, và cho $N$ là một hợp của các thành phần của $\partial Y$. Gắn một $\lambda$-quai $h$ vào $Y$ dọc theo $N$, rồi gắn một $(\lambda+1)$-quai $h'$ vào $Y \cup h$ dọc theo biên mới, $0 \leq \lambda \leq n - 1$. Giả sử mặt cầu dán $S$ của $h'$ gặp mặt cầu đai $B$ của $h$ tại đúng một điểm, và hai mặt cầu này hoành với nhau tại đó. Khi đó
$$ Y \cup h \cup h' \cong Y $$ {#eq:hcob-first}
bằng một vi phôi là ánh xạ đồng nhất ở ngoài một lân cận cho trước của $N$ trong $Y$.
:::

Ta gọi việc này là một **phép khử quai**. @fig:hcob-field cho thấy điều đó với một trường kiểu gradient $\xi$. Có một đường dòng đi từ điểm tới hạn thấp $p$ lên điểm tới hạn cao $p'$. Ở gần đường này, ta đổi trường sao cho dòng chảy xuyên qua mà không dừng lại. Không có đường thứ hai nào từ $p$ đến $p'$ để có thể tạo thành một vòng cùng với phần đã đổi. Vậy mọi đường đều chạy từ dưới lên trên, và đa tạp ở giữa là một tích. Chứng minh dưới đây làm cùng việc đó với các ánh xạ dán. Ưu điểm của cách này là mọi công cụ đều có trong Chương 5 và Chương 7.

::: figure fig:hcob-field {fig=g9-hcob-field width=1.0}
Một trường kiểu gradient ở gần đường dòng duy nhất giữa hai điểm tới hạn có chỉ số $0$ và $1$. (a) Trước khi đổi. Các điểm $p'$ và $p$ là các không điểm của trường, và có một đường dẫn từ $p$ đến $p'$. (b) Sau khi đổi trường ở bên trong đường cong nét đứt. Trường không có không điểm nào, và mỗi đường đều đi ra khỏi hình vẽ.
:::

::: proof
*Kế hoạch.* Khi $\lambda = 0$, đây là @ex:hndl-ball-pair, vì một 1-quai có mặt cầu dán gồm một điểm trên mặt cầu $\partial h$ thì có điểm kia trên $N$. Giả sử $\lambda \geq 1$, khi đó $n \geq 2$, và đặt $k = n - 1 - \lambda$. Ta chứng tỏ rằng các phép đẳng luân đưa mỗi cặp như thế về một dạng chuẩn chỉ phụ thuộc vào một quả cầu được nhúng trong $N$. Định lý đĩa cho phép di chuyển bất kỳ quả cầu nào như thế đến bất kỳ quả cầu nào khác như thế. Cặp chuẩn của @prop:hndl-standard-pair là một trong số đó, và nó không thay đổi gì. Khi đọc lần đầu, hãy đọc các Bước 1, 3 và 6, và hãy tin rằng các tham số hóa và các khung khớp với nhau.

*Tọa độ.* Viết các điểm của $D^{n-\lambda}$ dưới dạng $(a, v)$ với $a \in \mathbb{R}$ và $v \in \mathbb{R}^k$. Gọi $\varphi$ là ánh xạ dán của $h$, được mở rộng thành một phép nhúng của $S^{\lambda-1} \times \{ |y| < 1 + 2\beta \}$ như trong @eq:hndl-edge-tube, và gọi $N'$ là biên mới. Sau một phép quay của $D^{n-\lambda}$, điểm chung của $S$ và $B$ là $(0, w_0)$ với $w_0 = (1, 0)$. Đặt
$$ c \colon \{ |x| < 1 + 2\beta \} \times S^k \to N' , \qquad c(x, w) = \begin{cases} (x, w) \in h & \text{khi } |x| \leq 1 , \\ \varphi( x/|x| , |x| w ) & \text{khi } |x| \geq 1 . \end{cases} $$ {#eq:hcob-new-boundary}
Đây là một phép nhúng trơn. Thật vậy, trong bản đồ của $N'$ tại mép $|x| = 1$, cả hai công thức đều có tọa độ $|x|^2 - 1$.

*Bước 1. Mặt cầu $S$ chạy thẳng qua $h$.* Vì $S$ hoành với $B = \{ x = 0 \}$ tại $(0, w_0)$, phép chiếu lên $x$ là một vi phôi địa phương của $S$ tại đó. Mặt khác, $S$ compact và không gặp $B$ ở nơi nào khác. Vậy với một số $\delta > 0$ nhỏ, phần của $S$ có $|x| < \delta$ là một đồ thị $\{ c(x, g(x)) \}$ với $g(0) = w_0$. Trong một bản đồ của $S^k$ đưa $w_0$ đến $0$, ta nhân $g(x)$ với $1 - r\chi(|x|)$, trong đó $\chi$ bằng $1$ khi $|x| \leq \delta/3$ và bằng $0$ khi $|x| \geq \delta/2$. Khi $0 \leq r \leq 1$, đây là một phép đẳng luân của $S$, vì một đồ thị vẫn là một đồ thị. Ở cuối phép đẳng luân, $S$ là $\{ w = w_0 \}$ khi $|x| \leq \delta/3$. Sau đó ta đi theo dòng của một trường $\chi_1(|x|) \, x \, \partial/\partial x$ trên $N'$, như trong chứng minh của @thm:hndl-rearrangement. Dòng này giữ nguyên $w$, và đưa các điểm có $|x| = \delta/3$ đến các điểm có $|x| = 1 + \beta$. Theo @thm:tubn-isotopy-extension, cả hai phép đẳng luân di chuyển ánh xạ dán $\psi$ của $h'$, và theo @prop:hndl-isotopy, kết quả vẫn như cũ. Bây giờ
$$ S \cap c\bigl( \{ |x| \leq 1 + \beta \} \times S^k \bigr) = c\bigl( \{ |x| \leq 1 + \beta \} \times w_0 \bigr) . $$ {#eq:hcob-straight}

*Bước 2. Tham số hóa.* Gọi $\sigma \colon \mathbb{R}^\lambda \to S^\lambda$, $\sigma(x) = \frac{1}{1 + |x|^2} (2x, |x|^2 - 1)$, là ánh xạ ngược của phép chiếu nổi. Nó ánh xạ $D^\lambda$ lên nửa dưới của mặt cầu. Theo @eq:hcob-straight, có một phép nhúng $j$ từ $\{ |x| \leq 1 + \beta \}$ vào $S^\lambda$ với $\psi(j(x), 0) = c(x, w_0)$. Theo @thm:tubn-disc trong $S^\lambda$, có một vi phôi $\Theta$ của $S^\lambda$ với $\Theta \circ \sigma = j$ trên đĩa này, và $\Theta$ đẳng luân với ánh xạ đồng nhất hoặc với một phép phản xạ. Hãy thay $\psi$ bằng $\psi \circ (\Theta \times \mathrm{id})$. Một phép đẳng luân của $S^\lambda$ cho một phép đẳng luân của các ánh xạ dán, và một phép phản xạ mở rộng được lên viên gạch $h'$. Vậy kết quả vẫn như cũ, và bây giờ
$$ \psi(\sigma(x), 0) = c(x, w_0) \qquad \text{với } |x| \leq 1 + \beta . $$ {#eq:hcob-core-parameter}

*Bước 3. Một đĩa trong $N$.* Phần còn lại của $S$ nằm trong $N$ và là một đĩa có biên là $\varphi(S^{\lambda-1} \times w_0)$. Mảnh xuyên tâm giữa mặt cầu này và mặt cầu dán $\varphi(S^{\lambda-1} \times 0)$ làm cho đĩa lớn thêm. Lấy $r(s)$ là một hàm trơn có $r' < 0$, với $r(s) = 1/s$ khi $\frac{1}{1+\beta} \leq s \leq 1$ và $r(s) = 2 - s$ khi $\frac32 \leq s < 3$. Đặt
$$ d(z) = \psi\bigl( \sigma( z/|z|^2 ), 0 \bigr) \ \text{ khi } |z| \leq 1 , \qquad d(z) = \varphi\bigl( z/|z| , \, r(|z|) \, w_0 \bigr) \ \text{ khi } \tfrac{1}{1 + \beta} \leq |z| < 3 . $$ {#eq:hcob-disc-map}
Với $z = 0$, công thức thứ nhất có nghĩa là cực bắc. Công thức này trơn tại đó, vì $\sigma(z/|z|^2) = \frac{1}{1 + |z|^2} (2z, 1 - |z|^2)$. Theo @eq:hcob-core-parameter, hai công thức trùng nhau ở nơi cả hai được xác định. Vậy $d$ là một phép nhúng của đĩa mở $|z| < 3$ vào $N$, và $d(2u) = \varphi(u, 0)$ với $u \in S^{\lambda-1}$. Mặt cầu dán của $h$ là biên của đĩa $d(\{ |z| \leq 2 \})$, như trong @fig:hcob-normal-form.

*Bước 4. Các khung.* Cho $k \geq 1$. Dọc theo mặt cầu $w = w_0$ trong $c$, các đạo hàm của $c$ theo các hướng $v_1, \dots, v_k$ của $T_{w_0}S^k$ tạo thành một khung $e$ của phân thớ pháp của $S$. Ánh xạ dán $\psi$ cho một khung khác $f$ của phân thớ này trên toàn bộ $S$. Với $|x| \leq 1 + \beta$, ta có $f = e M(x)$ với $M(x) \in \mathrm{GL}_k(\mathbb{R})$. Một phép phản xạ của nhân tử thứ hai của $h'$ làm cho $\det M(0) > 0$. Đường đi $M(rx)$, $0 \leq r \leq 1$, và một đường đi từ $M(0)$ đến $I$ trong $\mathrm{GL}_k(\mathbb{R})$ biến dạng $M$ thành ánh xạ hằng $I$. Với một hàm cắt theo $|x|$, ta được một đồng luân của khung $f$ không thay đổi gì khi $|x| \geq 1 + \beta$. Nó kết thúc bằng một khung bằng $e$ khi $|x| \leq 1 + \beta/2$. Theo phần 2 của @prop:hndl-isotopy, ta có thể giả sử rằng $\psi$ xác định khung này. Trên đĩa $d$, bây giờ ta có một khung $F_1, \dots, F_k$ của phân thớ pháp: khi $|z| \leq 1$, đó là khung của $\psi$, và khi $|z| \geq 1$, đó là $\partial\varphi/\partial v_i$ nhân với một hàm dương của $|z|$. Hai phần này khớp với nhau một cách trơn.

*Bước 5. Quả cầu.* Đặt $K = \{ (z, v) \in \mathbb{R}^\lambda \times \mathbb{R}^k : \frac{4}{25}|z|^2 + |v|^2 \leq 1 \}$, một ellipsoid có số chiều $n - 1$. Ta tìm một số $\theta > 0$ và một phép nhúng $e \colon K \to N$ với
$$ e(z, 0) = d(z) , \qquad e(su, v) = \varphi\bigl( u, (2 - s, \theta v) \bigr) \ \text{ với } u \in S^{\lambda-1} , \ s \geq \tfrac32 , $$ {#eq:hcob-ball}
sao cho $\partial e/\partial v_i$ tại $(z, 0)$ là một bội dương của $F_i(z)$ modulo không gian tiếp xúc của $d$. Cho $N \subseteq \mathbb{R}^m$, với một phép co rút trơn $\rho$ từ một lân cận lên $N$ (@lem:trnv-retraction). Đặt $E_1(z, v) = \varphi(z/|z|, (r(|z|), v))$ khi $|z| \geq 1$ và $E_2(z, v) = \rho( d(z) + \sum v_i F_i(z) )$. Lấy $\chi_2(|z|)$ có giá trị $0$ khi $|z| \leq 1$ và giá trị $1$ khi $|z| \geq \frac32$. Ánh xạ $E = \rho( \chi_2 E_1 + (1 - \chi_2) E_2 )$ thỏa mãn $E(z, 0) = d(z)$, và các đạo hàm của $E$ theo các hướng $v_i$ là như mong muốn. Vậy $E$ là một phép nhúng trên $\{ |z| \leq \frac52, |v| \leq \theta \}$ với một $\theta$ nhỏ, và $e(z, v) = E(z, \theta v)$ là ánh xạ cần tìm.

*Dạng chuẩn.* Ánh xạ tuyến tính $\Lambda(a, v) = (\frac14 a, \frac\theta4 v)$ làm cho $\varphi$ mảnh đi:
$$ \varphi\bigl( u, \Lambda(a, v) \bigr) = e\bigl( (2 - \tfrac14 a) u , \tfrac14 v \bigr) =: \varphi_e(u, (a, v)) . $$ {#eq:hcob-thin}
Có một vi phôi $\alpha$ của $N$ có dạng $\alpha(\varphi(u, y)) = \varphi(u, m(y))$, với $m = \Lambda$ ở gần $|y| \leq 1$ và $m = \mathrm{id}$ khi $|y| \geq 1 + \beta$. Ta lấy $m$ là dòng, sau thời gian $1$, của trường $-\chi_3(|y|)( a \log 4, \, v \log \frac{4}{\theta} )$ với một hàm cắt $\chi_3$. Nó biến trục $v = 0$ thành chính trục đó, theo một hàm chỉ phụ thuộc vào $\chi_3$. Hãy mở rộng $\alpha$ lên $Y$ bằng một vành cổ của $N$, và lên $h$ bằng ánh xạ đồng nhất. Khi đó $Y \cup_\varphi h$ trở thành $Y \cup_{\varphi_e} h$. Mặt cầu dán mới của $h'$ gồm $D^\lambda \times w_0$ và các điểm của đĩa $e(\{ v = 0 \})$. Nó có tham số hóa
$$ \sigma(x) \mapsto (x, w_0) , \qquad \sigma\bigl( z/|z|^2 \bigr) \mapsto e\bigl( \mu(|z|) \, z/|z| , 0 \bigr) \qquad (|x| \leq 1 , \ |z| \leq 1) , $$ {#eq:hcob-normal-core}
với một hàm $\mu$ từ $[0, 1]$ lên $[0, \frac74]$ chỉ phụ thuộc vào $\beta$, $r$ và $\chi_3$. Sai khác các nhân tử dương, khung của nó là $\partial/\partial v_i$ trên quai và $\partial e/\partial v_i$ trên đĩa. Ta có thể chọn $\beta$ nhỏ tùy ý, nên ta lấy cùng một bộ $\beta$, $r$ và $\chi_3$ cho hai cặp bất kỳ mà ta so sánh. Khi đó theo @prop:hndl-isotopy, kết quả chỉ phụ thuộc vào $e$, sai khác một vi phôi. Ta gọi kết quả này là $Y_e$.

*Bước 6. Mọi quả cầu cho cùng một kết quả.* Ta có hai quy tắc.

1. Cho $\Psi$ là một vi phôi của $N$ đẳng luân với ánh xạ đồng nhất, và đặt $e' = \Psi \circ e$. Hãy mở rộng $\Psi$ lên $Y$ bằng một vành cổ và lên $h$ bằng ánh xạ đồng nhất. Phép mở rộng này đưa @eq:hcob-thin và @eq:hcob-normal-core của $e$ đến cùng các công thức đó của $e'$. Vậy $Y_e \cong Y_{e'}$.
2. Gọi $R$ là phép phản xạ $z_1 \mapsto -z_1$ của $K$. Ánh xạ đồng nhất của $Y$ và ánh xạ $x \mapsto Rx$ trên $h$ đưa các công thức của $e \circ R$ đến các công thức của $e$, cùng với một phép phản xạ của $S^\lambda$. Phép phản xạ này mở rộng được lên $h'$. Vậy $Y_{e \circ R} \cong Y_e$.

Gọi $N_1$ là thành phần của $N$ chứa $e(K)$. Hãy chọn một lân cận nhỏ $U$ trong $Y$ của một điểm của $N_1$. Theo @prop:hndl-standard-pair, có một cặp $h_0$, $h_0'$ có cùng các chỉ số, được gắn ở bên trong $U$, với $Y \cup h_0 \cup h_0' \cong Y$. Cặp này thỏa mãn các giả thiết của định lý. Vậy các Bước từ 1 đến 5 cho một phép nhúng $e_0 \colon K \to N$ với $Y \cup h_0 \cup h_0' \cong Y_{e_0}$. Tập $e_0(K)$ liên thông và chứa mặt cầu dán của $h_0$, nên nó nằm trong $N_1$. Ellipsoid $K$ là ảnh tuyến tính của quả cầu $D^{n-1}$. Theo @thm:tubn-disc, có một vi phôi $\Psi$ của $N_1$, đẳng luân với ánh xạ đồng nhất, với $\Psi \circ e = e_0$ hoặc $\Psi \circ e \circ R = e_0$. Do đó
$$ Y \cup h \cup h' \cong Y_e \cong Y_{e_0} \cong Y \cup h_0 \cup h_0' \cong Y . $$ {#eq:hcob-first-chain}
Theo phần 4 của @lem:hndl-side, mỗi ánh xạ này là ánh xạ đồng nhất trên $Y$ ở ngoài một lân cận của $N$ mà ta có thể chọn nhỏ tùy ý.
:::

::: figure fig:hcob-normal-form {fig=g9-hcob-normal-form width=1.0}
Dạng chuẩn với $\lambda = 1$ trong số chiều $3$, nhìn trong mặt $N$. (a) Hai chân của 1-quai $h$ và cung mà theo đó đường tròn dán của $h'$ chạy qua $N$. (b) Các mảnh xuyên tâm nối dài cung này đến hai điểm dán $d(\pm 2)$. Quả cầu $K$ bao quanh cung này chứa mọi thứ cần thiết.
:::

Trong bước cuối, ta so sánh với một cặp mà ta đã biết. Vậy định lý nói rằng trong mỗi thành phần của $N$ chỉ có một cặp như thế, sai khác một vi phôi. Điểm của $S \cap B$ quyết định mọi thứ, và khung pháp của $h'$ không có ảnh hưởng gì.

::: example ex:hcob-solid-torus (Một đường cong trên xuyến đặc)
Gắn một 1-quai vào $D^3$. Kết quả là xuyến đặc $D^2 \times S^1$, và mặt cầu đai của quai là đường tròn $B = \partial D^2 \times 1$. Với một số nguyên $m$, gọi $S_m$ là đường cong $z \mapsto (z^m, z)$ trên mặt xuyến. Nó gặp $B$ khi và chỉ khi $z = 1$, và tại đó tọa độ cuối của nó có tốc độ $1$, nên chỗ cắt là hoành. Theo @thm:hcob-first-cancellation, một 2-quai dọc theo $S_m$ cho quả cầu $D^3$, với mỗi $m$. Đường cong $z \mapsto (z^m, z^p)$ với $p \geq 2$ và $m$ nguyên tố cùng nhau với $p$ gặp $B$ tại $p$ điểm, tất cả đều có cùng dấu. Khi đó 2-quai cho một không gian thấu kính bỏ đi một quả cầu, với $H_1 = \mathbb{Z}/p$, và không có gì bị khử.
:::

## Các quai đứng sau

Trong một phân tích của $W$ còn có các quai khác. Điều gì xảy ra với chúng?

::: corollary cor:hcob-remove-pair (Bớt đi một cặp) {lean="none: Mathlib không có phân tích quai"}
Giả sử $W$ có một phân tích xếp thứ tự tương đối với $V$ có $c_\mu$ quai chỉ số $\mu$. Giả sử mặt cầu dán của một $(\lambda+1)$-quai $h_\beta$ gặp mặt cầu đai của một $\lambda$-quai $h_\alpha$ tại đúng một điểm, một cách hoành. Khi đó $W$ có một phân tích xếp thứ tự tương đối với $V$ có $c_\lambda - 1$ quai chỉ số $\lambda$, có $c_{\lambda+1} - 1$ quai chỉ số $\lambda + 1$, và có $c_\mu$ quai với mỗi chỉ số khác.
:::

::: proof
Gọi $Y$ là $W_{(\lambda-1)}$ cùng với mọi $\lambda$-quai trừ $h_\alpha$. Mọi $\lambda$-quai được gắn cùng một lúc, nên $W_{(\lambda)} = Y \cup h_\alpha$. Mọi $(\lambda+1)$-quai được gắn cùng một lúc, nên ta có thể gắn $h_\beta$ trước. Theo @thm:hcob-first-cancellation, có một vi phôi $\Omega \colon Y \cup h_\alpha \cup h_\beta \to Y$ là ánh xạ đồng nhất ở gần $V$. Nếu $\psi$ là ánh xạ dán của quai tiếp theo thì ta gắn một quai vào $Y$ bằng $\Omega \circ \psi$, và cứ như thế. Phần 3 của @lem:hndl-side mở rộng $\Omega$ lên mọi quai đứng sau. Vậy $W$ là $Y$ cùng với các quai còn lại có chỉ số từ $\lambda + 1$ trở lên.
:::

Mặt cầu $S_\beta$ có thể gặp các mặt cầu đai của các $\lambda$-quai khác theo cách bất kỳ. Các quai này thuộc về $Y$, và định lý không đòi hỏi gì về chúng. Nhưng các quai khác có chỉ số $\lambda + 1$ có thể chạy qua $h_\alpha$. Sau phép khử, chúng nằm ở một chỗ khác, và các số giao của chúng có thể thay đổi.

::: pitfall pit:hcob-number-and-point (Có đúng một giao điểm mạnh hơn số giao bằng 1)
Định lý cần một giao điểm. Ma trận $D_{\lambda+1}$ chỉ cho tổng của các dấu. Ba điểm có các dấu $+$, $+$, $-$ cũng có tổng $1$, và định lý không áp dụng được. Trong số chiều $3$, sự khác biệt này là đáng kể. Hãy lấy một 3-đa tạp đóng có đồng điều của $S^3$ và không đơn liên, rồi bỏ đi một quả cầu. Ma trận $D_2$ của các 1-quai và các 2-quai của nó có định thức $\pm 1$. Nhưng không thể khử hết các quai, vì khi đó kết quả sẽ là một quả cầu. Mục tiếp theo bỏ đi các điểm thừa, và nó cần có chỗ để làm việc đó.
:::

::: check chk:hcob-first
1. Trong @fig:hcob-birth, mặt cầu đai của 0-quai ở đâu, và mặt cầu dán của 1-quai gặp nó tại điểm nào?
2. Một 0-quai và một 1-quai có ma trận $D_1 = (1)$ hoặc $D_1 = (-1)$. Tại sao định lý khử thứ nhất luôn áp dụng được khi đầu kia của 1-quai nằm trên $V$?
3. Bước 1 của chứng minh dùng giả thiết $S$ và $B$ hoành với nhau ở đâu?
4. Trong @cor:hcob-remove-pair, tại sao ta gắn $h_\beta$ trước các $(\lambda+1)$-quai khác?
:::

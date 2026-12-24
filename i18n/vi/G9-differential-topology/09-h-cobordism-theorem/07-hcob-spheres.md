---
title: "Đĩa và mặt cầu"
source: content/G9-differential-topology/09-h-cobordism-theorem/07-hcob-spheres.md
source_hash: "ebb9cd6e"
translator: agent
reviewed_by: ""
---

Làm thế nào để nhận ra một đĩa? Mỗi đa tạp compact có một 0-quai và không có quai nào khác là một đĩa. Nhưng ai cho ta một phân tích như thế? Định lý h-cobordism tìm được nó từ đồng điều.

## Đĩa

::: theorem thm:hcob-disc (Nhận ra một đĩa) {lean="none: Mathlib không có phân tích quai"}
Cho $M$ là một đa tạp compact có biên có số chiều $n \geq 6$. Giả sử $M$ và $\partial M$ đơn liên, và $M$ có đồng điều của một điểm. Khi đó $M$ vi phôi với $D^n$.
:::

::: proof
Cho $B$ là một đĩa đóng trong phần trong của $M$, và đặt $W = M \setminus \operatorname{int} B$. Đây là một cobordism từ $V = \partial B \cong S^{n-1}$ đến $V' = \partial M$. Cả hai đầu đều đơn liên. Đa tạp $W$ là một co rút biến dạng của $M$ bỏ đi tâm của $B$. Một điểm có đối chiều $n \geq 3$, nên $\pi_1(W) \cong \pi_1(M) = 1$ theo @prop:trnv-complement trong phần trong của $M$. Theo phép cắt bỏ (@thm:exc-excision, với một đĩa lớn hơn một chút), $H_*(W, V) \cong H_*(M, B)$, và nhóm này bằng $0$, vì $M$ và $B$ có đồng điều của một điểm. Vậy @thm:hcob-h-cobordism cho một vi phôi từ $W$ đến $S^{n-1} \times [0, 1]$ là ánh xạ đồng nhất trên $V$. Do đó $M$ là $B$ với một vành cổ ở phía ngoài, và đó là một đĩa.
:::

Điều kiện về $\partial M$ là cần thiết, và nó không phải là hệ quả của các điều kiện khác. Khi $n \geq 3$, biên của một đĩa là đơn liên. Trong số chiều $4$, có các đa tạp compact co rút được mà biên không đơn liên (@exr:hcob-mazur), nên chúng không phải là đĩa. Ví dụ tiếp theo cho thấy một nhân tử $[0, 1]$ làm gì với một đa tạp như thế.

::: example ex:hcob-contractible-product (Một đa tạp co rút được nhân với một đoạn)
Cho $M$ là một đa tạp compact co rút được có số chiều $m \geq 5$. Hãy làm trơn các góc của $M \times [0, 1]$ (@prop:tubn-corners). Kết quả là co rút được. Biên của nó gồm $M \times 0$, $M \times 1$ và vành cổ $\partial M \times [0, 1]$ nằm giữa chúng, nên biên này là hai bản sao của $M$ dán dọc theo $\partial M$. Theo @exr:hcob-contractible, biên $\partial M$ có đồng điều của $S^{m-1}$, nên nó liên thông. Theo định lý van Kampen (@thm:svk-van-kampen), nhóm của hợp được sinh bởi các nhóm của hai bản sao của $M$, và các nhóm này tầm thường. Vậy biên đơn liên, dù nhóm của $\partial M$ là gì. Số chiều $m + 1$ ít nhất là $6$, và theo @thm:hcob-disc,
$$ M \times [0, 1] \cong D^{m+1} . $$ {#eq:hcob-times-interval}
Vậy $M$ nằm trong $S^m = \partial D^{m+1}$. Nếu $\partial M$ không đơn liên thì $M$ không phải là đĩa, nhưng $M \times [0, 1]$ là một đĩa.
:::

## Mặt cầu

::: definition def:hcob-homotopy-sphere (Mặt cầu đồng luân) {lean="none: Mathlib phát biểu giả thuyết cho các đa tạp tương đương đồng luân với một mặt cầu và không có tên cho chúng"}
Cho $n \geq 2$. Một **mặt cầu đồng luân** có số chiều $n$ là một $n$-đa tạp đóng đơn liên có các nhóm đồng điều của $S^n$.
:::

Tên gọi này có một lý do mà ta phát biểu không kèm chứng minh. Theo các định lý của Hurewicz và Whitehead, một đa tạp như thế tương đương đồng luân với $S^n$ [@hatcher2002, Mục 4.2]. Câu hỏi liệu nó có đồng phôi với $S^n$ hay không là **giả thuyết Poincaré tổng quát**. Với $n = 3$, câu hỏi này có từ Poincaré [@poincare1904].

Định lý tiếp theo có được bằng cách cắt hai đĩa ra, như trong @fig:hcob-two-discs.

::: theorem thm:hcob-poincare (Smale) {lean="none: Mathlib có phát biểu của giả thuyết như một kết quả đang được mong đợi, không có chứng minh"}
Cho $\Sigma$ là một mặt cầu đồng luân có số chiều $n \geq 6$.

1. Với mỗi phép nhúng trơn $f \colon D^n \to \Sigma$, phần bù $\Sigma \setminus f(\operatorname{int} D^n)$ vi phôi với $D^n$.
2. Có một vi phôi $\varphi$ của $S^{n-1}$ sao cho $\Sigma \cong D^n \cup_\varphi D^n$.
3. Đa tạp $\Sigma$ đồng phôi với $S^n$.
:::

::: proof
*Phần 1.* Phần bù $M$ là một đa tạp compact có biên $S^{n-1}$, và biên này đơn liên. Theo @exr:hcob-minus-disc, $M$ đơn liên và có đồng điều của một điểm. Vậy @thm:hcob-disc áp dụng được.

*Phần 2.* Theo @cor:tubn-cut, $\Sigma$ được dán từ $f(D^n)$ và $M$ dọc theo biên của chúng. Cả hai đều là đĩa. Theo phần 2 của @prop:tubn-isotopic-gluing, các vi phôi đến $D^n$ biến ánh xạ dán thành một vi phôi $\varphi$ của $S^{n-1}$.

*Phần 3.* Mặt cầu $S^n$ là $D^n \cup_{\mathrm{id}} D^n$, tức là hai nửa mặt cầu. Đặt
$$ D^n \cup_\varphi D^n \to D^n \cup_{\mathrm{id}} D^n , \qquad x \mapsto x \ \text{ trên đĩa thứ nhất,} \qquad \rho u \mapsto \rho \, \varphi^{-1}(u) \ \text{ trên đĩa thứ hai,} $$ {#eq:hcob-cone}
trong đó $0 \leq \rho \leq 1$ và $u \in S^{n-1}$. Một điểm $u$ của đĩa thứ nhất được dán với $\varphi(u)$ của đĩa thứ hai, và cả hai đều đi đến $u$. Vậy ánh xạ được định nghĩa tốt. Nó liên tục và là song ánh, và các không gian là compact Hausdorff. Do đó nó là một đồng phôi.
:::

::: figure fig:hcob-two-discs {fig=g9-hcob-two-discs width=1.0}
Một mặt cầu đồng luân. (a) Hai đĩa nhỏ $B_1$ và $B_2$ và cobordism $W$ giữa các biên của chúng. (b) $W$ là một hình trụ, nên mặt cầu là một đĩa ở phía dưới, một hình trụ và một đĩa ở phía trên. (c) Hình trụ được thêm vào một đĩa. Hai đĩa được dán bằng một vi phôi $\varphi$ của mặt cầu $S^{n-1}$.
:::

Đồng phôi @eq:hcob-cone biến các tia thành các tia. Tại tâm của đĩa thứ hai, nó chỉ khả vi nếu $\varphi^{-1}$ là hạn chế của một ánh xạ tuyến tính. Thật vậy, đạo hàm tại $\mathbf{0}$ sẽ là một ánh xạ tuyến tính bằng $\varphi^{-1}$ trên mặt cầu đơn vị. Ta có thể tìm một ánh xạ khác là ánh xạ trơn. Nhưng vi phôi $\varphi$ có thể thuộc loại hoàn toàn không mở rộng được thành một vi phôi của đĩa. Chương 10 chứng tỏ rằng điều này xảy ra với $n = 7$. Vậy “đồng phôi” là từ đúng trong phần 3.

*Số chiều 5.* Chứng minh không dùng được cho $n = 5$, vì khi đó $W$ có số chiều $5$. Kết quả vẫn đúng, và còn hơn thế nữa: mỗi mặt cầu đồng luân có số chiều $5$ vi phôi với $S^5$. Ta phát biểu điều này không kèm chứng minh đầy đủ. Kervaire và Milnor chứng tỏ rằng một $\Sigma$ như thế là biên của một 6-đa tạp compact co rút được [@kervairemilnor1963]. Theo @thm:hcob-disc, đa tạp đó là $D^6$, nên $\Sigma \cong S^5$. Bước còn thiếu là định lý về biên, và bước này cần đến phẫu thuật cùng với các kết quả về các nhóm đồng luân của các mặt cầu.

## h-cobordant và vi phôi

::: corollary cor:hcob-diffeomorphic (Các lớp đa tạp) {lean="none: Mathlib không có quan hệ cobordism"}
Cho $V$ và $V'$ là các đa tạp đóng đơn liên có cùng số chiều, ít nhất là $5$.

1. Hai đa tạp $V$ và $V'$ h-cobordant với nhau khi và chỉ khi chúng vi phôi với nhau.
2. Giả sử cả hai có định hướng. Có một h-cobordism có định hướng $W$ với $\partial W = V' - V$ khi và chỉ khi có một vi phôi $V \to V'$ bảo toàn định hướng.
:::

::: proof
*Phần 1.* Nếu $W$ là một h-cobordism thì $\pi_1(W) \cong \pi_1(V) = 1$ và $H_*(W, V) = 0$. Số chiều của $W$ ít nhất là $6$. Vậy $V \cong V'$ theo @thm:hcob-h-cobordism. Bây giờ cho $g \colon V \to V'$ là một vi phôi. Hình trụ $[0, 1] \times V$ là một h-cobordism với hai đầu $0 \times V$ và $1 \times V$, và $(1, x) \mapsto g(x)$ đồng nhất đầu thứ hai với $V'$.

*Phần 2.* Trang bị cho $[0, 1] \times V$ định hướng tích. Tại $1 \times V$, hướng ra ngoài là vectơ cơ sở thứ nhất, nên đầu này có định hướng của $V$. Đầu kia có định hướng ngược lại. Vậy với một vi phôi $g$ bảo toàn định hướng, hình trụ là một h-cobordism có định hướng. Ngược lại, cho $W$ là một h-cobordism như thế. Vi phôi $\Psi \colon W \to [0, 1] \times V$ là $x \mapsto (0, x)$ trên $V$. Cả hai định hướng đều cho $-V$ tại đó, và $W$ liên thông, nên $\Psi$ bảo toàn định hướng. Khi đó nó cũng bảo toàn định hướng trên đầu kia, và nó biến $V'$ thành $1 \times V$.
:::

Đây là ích lợi của một h-cobordism. Một vi phôi thì khó xây dựng, nhưng một h-cobordism có thể được tạo ra bằng phẫu thuật và được kiểm tra bằng đồng điều. Trong Chương 10, các mặt cầu đồng luân có cùng một số chiều tạo thành một nhóm, với quan hệ tương đương là h-cobordism. Theo hệ quả này, từ số chiều $5$ trở lên, nhóm đó phân loại chúng sai khác một vi phôi.

## Tại sao cần nhóm cơ bản

::: example ex:hcob-homology-sphere (Một mặt cầu đồng điều không ghép được từ hai đĩa)
*Một 3-đa tạp.* Các phép quay của hình hai mươi mặt đều tạo thành nhóm $A_5$ có $60$ phần tử. Các quaternion đơn vị $S^3$ được ánh xạ lên nhóm các phép quay của $\mathbb{R}^3$, cứ hai phần tử cho cùng một phép quay, và nghịch ảnh của nhóm này là một nhóm $\Gamma$ có $120$ phần tử. Ta khẳng định rằng $\Gamma$ bằng nhóm con hoán tử $[\Gamma, \Gamma]$ của nó. Nhóm $A_5$ là nhóm đơn và không giao hoán, nên $[\Gamma, \Gamma]$ được ánh xạ lên $A_5$. Ba phép quay nửa vòng quanh các trục vuông góc với nhau thuộc $A_5$, và các nghịch ảnh $\pm\mathbf{i}$, $\pm\mathbf{j}$, $\pm\mathbf{k}$ của chúng thuộc $\Gamma$. Hoán tử của $\mathbf{i}$ và $\mathbf{j}$ là $-1$. Vậy $[\Gamma, \Gamma]$ chứa cả hai nghịch ảnh của mỗi phần tử, và nó là $\Gamma$. (Ta xoay hình hai mươi mặt sao cho các trục này là các trục tọa độ.)

Các phép nhân bên trái với các phần tử của $\Gamma$ trên $S^3$ không có điểm bất động và bảo toàn định hướng. Vậy $P = S^3/\Gamma$ là một 3-đa tạp đóng có định hướng với $\pi_1(P) \cong \Gamma$ (@thm:covr-orbit). Khi đó $H_1(P) = \Gamma/[\Gamma, \Gamma] = 0$, và $H_2(P) \cong H^1(P) = 0$. Vậy $P$ có đồng điều của $S^3$ và không phải là mặt cầu. Đây là đa tạp của Poincaré.

*Các số chiều cao hơn.* Gọi $P^\circ$ là $P$ bỏ đi một quả cầu mở, và cho $k \geq 3$. Hãy làm trơn các góc của $P^\circ \times D^k$ và lấy biên
$$ \Sigma = P^\circ \times S^{k-1} \ \cup \ S^2 \times D^k , \qquad \dim \Sigma = k + 2 . $$ {#eq:hcob-thick-poincare}
Đa tạp $P^\circ$ có đồng điều của một điểm, theo dãy khớp của cặp $(P, P^\circ)$. Vậy $P^\circ \times D^k$ cũng có đồng điều đó, và theo @exr:hcob-contractible, $\Sigma$ có đồng điều của một mặt cầu. Nhóm cơ bản của nó có được từ định lý van Kampen. Các mảnh $S^2 \times D^k$ và $S^2 \times S^{k-1}$ đơn liên, và $\pi_1(P^\circ \times S^{k-1}) \cong \pi_1(P^\circ) \cong \pi_1(P) = \Gamma$. Vậy $\pi_1(\Sigma) \cong \Gamma$.

*Cobordism.* Hãy bỏ hai đĩa mở rời nhau ra khỏi $\Sigma$. Phần còn lại $W$ là một cobordism từ $S^{k+1}$ đến $S^{k+1}$. Khi $k \geq 4$, số chiều ít nhất là $6$, hai đầu đơn liên, và $H_*(W, V) = 0$, như trong chứng minh của @thm:hcob-disc. Chỉ có một giả thiết của @thm:hcob-h-cobordism là sai: $\pi_1(W) \cong \Gamma$. Và $W$ không phải là hình trụ, vì một hình trụ trên một mặt cầu là đơn liên. Vậy $\Sigma$ là một mặt cầu đồng điều không được tạo thành từ hai đĩa.
:::

::: check chk:hcob-spheres
1. Cho $M$ là một 6-đa tạp compact đơn liên với $\partial M = S^5$ và $H_3(M) = \mathbb{Z}^2$. Bước nào trong chứng minh của @thm:hcob-disc không còn đúng?
2. Cho $\varphi$ là hạn chế của một ánh xạ tuyến tính. Tại sao @eq:hcob-cone trơn trên đĩa thứ hai?
3. @cor:hcob-diffeomorphic dùng số chiều $5$ ở đâu?
4. Trong @ex:hcob-homology-sphere, tại sao ta lấy $k \geq 3$ khi tính $\pi_1(\Sigma)$?
:::

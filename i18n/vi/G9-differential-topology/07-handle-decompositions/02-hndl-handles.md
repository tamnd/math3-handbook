---
title: "Các quai"
source: content/G9-differential-topology/07-handle-decompositions/02-hndl-handles.md
source_hash: "46d1d005"
translator: agent
reviewed_by: ""
---

Trong mục này, $W$ là một $n$-đa tạp có biên compact, và $0 \leq \lambda \leq n$. Ta viết $x$ cho một điểm của $D^\lambda$ và $y$ cho một điểm của $D^{n-\lambda}$. Viên gạch được dán dọc theo một phép nhúng trơn
$$ \varphi \colon S^{\lambda-1} \times D^{n-\lambda} \to \partial W , \qquad A = \varphi(S^{\lambda-1} \times D^{n-\lambda}) , \qquad C = \varphi(S^{\lambda-1} \times S^{n-\lambda-1}) . $$ {#eq:hndl-attaching-map}
Xem như một không gian, $W \cup_\varphi (D^\lambda \times D^{n-\lambda})$ là hợp rời của $W$ và viên gạch, trong đó mỗi điểm $(x, y)$ với $|x| = 1$ được đồng nhất với $\varphi(x, y)$.

## Dán dọc theo một mặt bên

@prop:tubn-gluing dán dọc theo các thành phần trọn vẹn của biên. Ở đây $A$ chỉ là một phần của $\partial W$, với mép $C$. Tại một điểm của $C$, biên trơn của $W$ gặp góc của viên gạch, như trong @fig:hndl-corner. Trong một thiết diện phẳng, tại đó $W$ có góc $\pi$ và viên gạch có góc $\pi/2$. Vậy tổng có góc $3\pi/2$. Ta ép góc này về $\pi$, theo cùng cách mà @prop:tubn-corners mở góc $\pi/2$ thành $\pi$.

::: figure fig:hndl-corner {fig=g9-hndl-corner width=0.95}
Một thiết diện phẳng ở gần một điểm của $C$. (a) Đa tạp $W$ là tập $s \leq 0$, và viên gạch là tập $s \geq 0$, $t \leq 0$. Chúng gặp nhau dọc theo mặt bên $A$, nơi $s = 0$ và $t \leq 0$. Biên của hợp có một góc bằng $3\pi/2$. (b) Ảnh qua ánh xạ $e$, là ánh xạ nhân góc $\psi$ với $2/3$. Các đường mảnh là các đường mức của độ cao $h_0$ trong @eq:hndl-height.
:::

*Tọa độ.* Trên viên gạch ta dùng $s = 1 - |x|^2$ và $t = |y|^2 - 1$. Với $u \in S^{\lambda-1}$ và $w \in S^{n-\lambda-1}$, điểm
$$ \bigl( \sqrt{1 - s} \, u, \ \sqrt{1 + t} \, w \bigr) , \qquad 0 \leq s < 1 , \quad -1 < t \leq 0 , $$ {#eq:hndl-brick-coordinates}
có các *tọa độ góc* $(u, w, s, t)$. Mặt bên $S^{\lambda-1} \times D^{n-\lambda}$ là tập $s = 0$, và $s \mapsto (\sqrt{1-s}\, u, y)$ là một vành cổ của mặt bên này trong viên gạch, kể cả ở gần mép của nó.

Trên $W$, chọn một vành cổ $\kappa \colon \partial W \times [0, 1) \to W$ (@thm:tubn-collar) và một ống $\tau \colon C \times (-\beta, \beta) \to \partial W$ của mép nối dài tọa độ $t$ của $A$:
$$ \tau\bigl( \varphi(u, w), t \bigr) = \varphi\bigl( u, \sqrt{1 + t} \, w \bigr) \qquad \text{khi } t \leq 0 . $$ {#eq:hndl-edge-tube}
Một ánh xạ $\tau$ như thế tồn tại. Thật vậy, hãy nhúng đa tạp compact $\partial W$ vào một không gian $\mathbb{R}^N$ (@prop:pou-compact-embedding). Phép nhúng $\varphi$ trơn đến tận mép, nên nó mở rộng được thành một ánh xạ trơn từ $S^{\lambda-1} \times \{ |y| < 1 + \beta' \}$ vào $\mathbb{R}^N$. Khi $\beta'$ nhỏ, phép co rút trơn của @lem:trnv-retraction đưa các giá trị của ánh xạ này trở lại $\partial W$. Ánh xạ mới là một phép nhúng khi $\beta'$ nhỏ, vì nó là một phép nhúng trên một tập compact và có đạo hàm khả nghịch tại đó.

*Các bản đồ.* Hợp $Z = W \cup_\varphi (D^\lambda \times D^{n-\lambda})$ có ba loại bản đồ.

1. Các bản đồ của $W \setminus A$, và các bản đồ của viên gạch ở xa tập $s = 0$ và xa các góc.
2. Dọc theo mặt bên mở $A \setminus C$, ta lấy vành cổ hai phía như trong @eq:tubn-bicollar: $(\varphi(u, y), s) \mapsto \kappa(\varphi(u, y), -s)$ khi $s \leq 0$, và điểm $(\sqrt{1 - s}\, u, y)$ của viên gạch khi $s \geq 0$.
3. Dọc theo mép $C$, đặt $L = \{ (s, t) : s \leq 0 \text{ hoặc } t \leq 0 \}$. Ánh xạ
$$ G(c, s, t) = \kappa(\tau(c, t), -s) \ \text{ khi } s \leq 0 , \qquad G(c, s, t) = \bigl( \sqrt{1-s} \, u, \sqrt{1+t} \, w \bigr) \ \text{ khi } s \geq 0 , t \leq 0 , $$ {#eq:hndl-edge-chart}
với $c = \varphi(u, w)$, là một phép đồng phôi từ một lân cận của $C \times \{(0, 0)\}$ trong $C \times L$ lên một lân cận của $C$ trong $Z$. Theo @eq:hndl-edge-tube, hai công thức trùng nhau khi $s = 0$. Viết $(s, t) = (-\rho \sin \psi, \rho \cos \psi)$ với $0 \leq \psi \leq 3\pi/2$. Bản đồ cần lấy là ánh xạ ngược của $G$, rồi đến
$$ e(s, t) = \bigl( \rho \cos \tfrac{2\psi}{3} , \ \rho \sin \tfrac{2\psi}{3} \bigr) , $$ {#eq:hndl-press}
một phép đồng phôi từ $L$ lên nửa mặt phẳng trên đóng.

::: lemma lem:hndl-side (Dán dọc theo một mặt bên) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
1. Các bản đồ này tạo thành một cấu trúc trơn trên $Z$, và $Z$ là một $n$-đa tạp với biên
$$ \partial Z = \bigl( \partial W \setminus \varphi(S^{\lambda-1} \times \operatorname{int} D^{n-\lambda}) \bigr) \cup \bigl( D^\lambda \times S^{n-\lambda-1} \bigr) . $$ {#eq:hndl-new-boundary}
Hai mảnh này được dán dọc theo $C$ như trong @prop:tubn-gluing. Ở ngoài $C$, cả $W$ và viên gạch đều là các đa tạp con trơn có biên của $Z$.
2. Với hai cách chọn $(\kappa, \tau)$ và một lân cận $U$ của $A$, có một phép đồng phôi $\Theta \colon Z \to Z$ là một vi phôi từ cấu trúc thứ nhất đến cấu trúc thứ hai. Nó là ánh xạ đồng nhất trên viên gạch và ở ngoài $U$, và nó biến $W$ thành $W$.
3. Nếu $\alpha \colon W \to W'$ là một vi phôi thì $W \cup_\varphi (D^\lambda \times D^{n-\lambda}) \cong W' \cup_{\alpha\varphi} (D^\lambda \times D^{n-\lambda})$, bằng $\alpha$ trên $W$ và ánh xạ đồng nhất trên viên gạch, với một cách chọn $(\kappa, \tau)$ thích hợp trên $W'$.
4. Nếu $\varphi_0$ và $\varphi_1$ là hai phép nhúng đẳng luân với nhau thì hai kết quả vi phôi với nhau, bằng một ánh xạ là ánh xạ đồng nhất trên viên gạch và ở ngoài một lân cận cho trước của $\partial W$, và biến $W$ thành $W$.
5. Giả sử $W$ và viên gạch có định hướng. Khi đó $Z$ có một định hướng mà hạn chế trên cả hai là các định hướng đã cho khi và chỉ khi $\varphi$ đảo ngược định hướng, trong đó $S^{\lambda-1} \times D^{n-\lambda}$ được định hướng như một phần của biên của viên gạch.
:::

::: proof
*Phần 1.* Hãy bỏ $C$ đi. Khi đó $A \setminus C$ là một hợp của các thành phần của biên của $W \setminus C$, và điều tương tự đúng với mặt bên mở của viên gạch. Vậy @prop:tubn-gluing áp dụng được cho $W \setminus C$ và viên gạch bỏ đi các góc: $Z \setminus C$ là không gian Hausdorff và đếm được thứ hai, và các bản đồ loại 1 và loại 2 tạo thành một cấu trúc trơn. Tại một điểm mà $G$ gặp một bản đồ loại 2, ta có $s$ gần $0$ và $t < 0$. Ở đó $G$ là vành cổ hai phía, viết theo các tọa độ $(u, w, t)$ của $A$. Ở nơi $G$ gặp $W \setminus A$ hoặc viên gạch, nó là một vi phôi lên ảnh của nó, và $e$ cũng là một vi phôi như thế ở ngoài $\rho = 0$. Vậy các bản đồ loại 3 khớp với các bản đồ khác. Bây giờ cho $p \in C$ và $q \neq p$. Nếu $q \in C$, bản đồ $G$ cho hai lân cận rời nhau. Nếu $q \notin C$, hãy lấy một lân cận compact nhỏ $L_0$ của $(0, 0)$ trong $L$ với $q \notin G(C \times L_0)$. Tập $G(C \times L_0)$ là một lân cận của $p$. Nó compact, và các phần của nó trong $W$ và trong viên gạch đều đóng ở đó. Vậy nó đóng trong $Z$, và phần bù của nó là một lân cận của $q$.

Các điểm biên là các điểm với $\psi = 0$ và với $\psi = 3\pi/2$, cùng với các điểm của hai biên ở xa $A$. Trong bản đồ tại $C$, biên là đường thẳng có tọa độ $\rho = t$ ở phía của $\partial W$, và $-\rho = -s$ ở phía của $D^\lambda \times S^{n-\lambda-1}$. Đây chính là vành cổ hai phía @eq:tubn-bicollar ứng với vành cổ $\tau$ của $C$ và vành cổ $s \mapsto (\sqrt{1-s}\, u, w)$.

*Phần 2, các vành cổ khác nhau.* Giữ nguyên $\tau$, và cho $\kappa$, $\kappa'$ là hai vành cổ. Phần 2 của @thm:tubn-collar cho các vi phôi $\Phi_r$ của $W$ giữ cố định các điểm của $\partial W$, bắt đầu từ ánh xạ đồng nhất, và thỏa mãn $\Phi_1 \circ \kappa = \kappa'$ ở gần $\partial W$. Chúng là dòng của một trường phụ thuộc thời gian. Hãy nhân trường này với một hàm có giá compact nằm trong $U$ và bằng $1$ ở gần $A$. Các điểm của $A$ vẫn được giữ cố định, nên ở gần $A$ dòng mới vẫn thỏa mãn $\Phi_1 \circ \kappa = \kappa'$. Đặt $\Theta = \Phi_1$ trên $W$, và cho $\Theta$ là ánh xạ đồng nhất trên viên gạch. Trong các bản đồ loại 2 và loại 3 của cả hai cấu trúc, $\Theta$ là ánh xạ đồng nhất ở gần $A$, nên nó là một vi phôi.

*Phần 2, các ống khác nhau.* Giữ nguyên $\kappa$, và cho $\tau$, $\tau'$ là hai ống. Ở gần $C \times \{0\}$, ta viết được $\tau'^{-1} \circ \tau = (p, q)$. Khi $t \leq 0$, đây là ánh xạ đồng nhất. Vậy $p(c, 0) = c$ và $\frac{\partial q}{\partial t}(c, 0) = 1$, vì có thể tính đạo hàm này từ phía $t \leq 0$. Theo @lem:tubn-microscope, các ánh xạ
$$ f_r(c, t) = \bigl( p(c, rt), \tfrac1r q(c, rt) \bigr) \quad (0 < r \leq 1) , \qquad f_0 = \mathrm{id} $$ {#eq:hndl-edge-microscope}
trơn theo $(c, t, r)$ và là các phép nhúng khi $t$ nhỏ, và mỗi ánh xạ này là ánh xạ đồng nhất khi $t \leq 0$. Vận tốc của $\tau' \circ f_r$ là một trường ở gần $C$ trong $\partial W$ và bằng không trên $A$. Hãy mở rộng nó bằng $0$ trên $A$, và nhân nó với một hàm bằng $1$ ở gần $C$ và có giá nằm ở gần $C$. Dòng $\Psi_r$ của trường nhận được là ánh xạ đồng nhất trên $A$, và $\Psi_1 \circ \tau' = \tau$ ở gần $C$. Hãy mở rộng $\Psi_1$ vào trong $W$: đặt $\Theta(\kappa(p, s)) = \kappa(\Psi_{\chi(s)}(p), s)$ với một hàm trơn $\chi$ bằng $1$ ở gần $s = 0$ và bằng $0$ khi $s \geq \delta$, và cho $\Theta$ là ánh xạ đồng nhất ở những nơi khác. Ở gần $\partial W$, ánh xạ $\Theta$ này giao hoán với $\kappa$, và trên viên gạch nó là ánh xạ đồng nhất. Vậy nó là một vi phôi từ cấu trúc của $(\kappa, \tau')$ đến cấu trúc của $(\kappa, \tau)$.

*Phần 3.* Lấy $\kappa' = \alpha \circ \kappa \circ (\alpha^{-1} \times \mathrm{id})$ và $\tau' = \alpha \circ \tau \circ (\alpha^{-1} \times \mathrm{id})$. Khi đó ánh xạ cần tìm là ánh xạ đồng nhất trong mọi bản đồ.

*Phần 4.* Theo @thm:tubn-isotopy-extension trong đa tạp $\partial W$, có một phép đẳng luân $\Phi$ của không gian bao quanh $\partial W$ với $\Phi_1 \circ \varphi_0 = \varphi_1$. Ánh xạ $\alpha(\kappa(p, s)) = \kappa(\Phi_{\chi(s)}(p), s)$, mở rộng bằng ánh xạ đồng nhất, là một vi phôi của $W$ với $\alpha \circ \varphi_0 = \varphi_1$. Hãy dùng phần 3 với $W' = W$, rồi dùng phần 2.

*Phần 5.* Với $Z \setminus C$, khẳng định này là phần 4 của @prop:tubn-gluing. Một định hướng của $Z \setminus C$ mở rộng được qua $C$: trong một bản đồ tại một điểm của $C$, mép có đối chiều $2$, nên một nửa quả cầu nhỏ bỏ đi mép là liên thông. Định hướng trên đó là định hướng của bản đồ hoặc định hướng ngược lại, và cả hai đều mở rộng được.
:::

Bổ đề này cũng đúng theo cùng cách đó với hữu hạn viên gạch có các mặt bên $A_1, \dots, A_k$ rời nhau, với các giá trị $\lambda$ khác nhau. Vì phần 2 chỉ cần các điểm ở gần $A_i$, ta dán chúng lần lượt hay cùng một lúc thì kết quả vẫn như nhau. Nếu $C$ rỗng, tức là khi $\lambda = n$, ta chỉ cần các bản đồ loại 1 và loại 2.

Từ đây có ngay hai điều về các phép phản xạ và các phép quay. Với $P \in \mathrm{O}(\lambda)$ và $Q \in \mathrm{O}(n - \lambda)$, hai ánh xạ $\varphi$ và $\varphi \circ (P \times Q)$ cho các kết quả vi phôi với nhau: hãy dùng ánh xạ đồng nhất trên $W$ và $P \times Q$ trên viên gạch. Các hàm $s$ và $t$ không đổi dưới $P \times Q$.

## Định nghĩa

::: definition def:hndl-handle (Quai, lõi, đối lõi) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $W$ là một $n$-đa tạp có biên compact, và cho $\varphi$ là một *ánh xạ dán* như trong @eq:hndl-attaching-map. Ta nói rằng $W \cup_\varphi (D^\lambda \times D^{n-\lambda})$, với cấu trúc trơn của @lem:hndl-side, nhận được từ $W$ bằng cách gắn một **quai chỉ số $\lambda$**, hay một $\lambda$-quai. Trong quai $h = D^\lambda \times D^{n-\lambda}$:

- *lõi* là $D^\lambda \times 0$ và *đối lõi* là $0 \times D^{n-\lambda}$;
- **mặt cầu dán** là $\varphi(S^{\lambda-1} \times 0)$, tức là biên của lõi, nằm trong $\partial W$;
- **mặt cầu đai** là $0 \times S^{n-\lambda-1}$, tức là biên của đối lõi, nằm trong biên mới.
:::

@fig:hndl-parts cho thấy các phần này. Có hai trường hợp cần được xét riêng. Khi $\lambda = 0$, mặt cầu dán rỗng, và $W \cup h$ là hợp rời của $W$ và một quả cầu. Mặt cầu đai của nó là toàn bộ mặt cầu $S^{n-1}$. Khi $\lambda = n$, lõi là cả quai, mặt cầu đai rỗng, và một mặt cầu $S^{n-1}$, là hợp của một số thành phần của $\partial W$, được lấp kín bằng một quả cầu.

::: figure fig:hndl-parts {fig=g9-hndl-parts width=0.9}
Một 1-quai trong số chiều $3$ và một 2-quai trong số chiều $3$, với lõi, đối lõi, mặt cầu dán và mặt cầu đai. Trong (a), mặt cầu dán gồm hai điểm và mặt cầu đai là một đường tròn. Trong (b) thì ngược lại.
:::

Kiểu đồng luân chỉ phụ thuộc vào lõi.

::: lemma lem:hndl-core (Một quai co về lõi của nó) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $D = D^\lambda \times 0$ là lõi. Khi đó $W \cup D$ là một co rút biến dạng của $W \cup_\varphi h$. Vậy sai khác một đồng luân, một $\lambda$-quai dán thêm một ô có số chiều $\lambda$, dọc theo ánh xạ $\varphi|_{S^{\lambda-1} \times 0}$.
:::

::: proof
Tập $D^\lambda \times \{0\} \cup S^{\lambda-1} \times [0, 1]$ là một co rút biến dạng của $D^\lambda \times [0, 1]$: hãy di chuyển mỗi điểm trên tia đi từ $(0, 2)$ qua điểm đó. Gọi $r_a(x, b) = (\xi_a(x, b), \eta_a(x, b))$ là phép biến dạng này. Với $w \in S^{n-\lambda-1}$ và $b \in [0, 1]$, đặt $R_a(x, bw) = (\xi_a(x, b), \eta_a(x, b) w)$. Các điểm $(x, 0)$ không di chuyển, nên $R_a$ được xác định tốt và liên tục tại $b = 0$. Nó biến dạng quai về hợp của lõi và mặt bên $S^{\lambda-1} \times D^{n-\lambda}$, và nó giữ cố định hợp này. Hãy mở rộng nó bằng ánh xạ đồng nhất của $W$.
:::

## Các quai nằm trong một đa tạp

Thường thì một quai đã nằm sẵn trong một đa tạp, và ta muốn thấy rằng đa tạp đó là một đa tạp nhỏ hơn có gắn quai này. Bổ đề sau làm điều đó. Nó thay góc bằng một trường vectơ hướng ra ngoài khỏi tất cả các mảnh.

::: lemma lem:hndl-recognition (Nhận ra một quai) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $X$ là một $n$-đa tạp không có biên, và cho $W \subseteq Y$ là hai tập con đóng của $X$, là các đa tạp con $n$ chiều có biên compact. Cho $h$ là một phép nhúng vào $X$ từ một lân cận mở $O$ của $D^\lambda \times D^{n-\lambda}$ trong $\mathbb{R}^n$, với
$$ h^{-1}(W) = \{ (x, y) \in O : |x| \geq 1 \} , \qquad Z = W \cup h(D^\lambda \times D^{n-\lambda}) \subseteq Y \setminus \partial Y . $$ {#eq:hndl-inside}
Giả sử $K = \overline{Y \setminus Z}$ compact. Giả sử có một trường trơn $\eta$ và một hàm trơn $g$ trên một lân cận của $K$ thỏa mãn $\eta g > 0$. Giả sử thêm rằng $\eta$ hướng ra ngoài $W$ dọc theo $\partial W \cap K$ và hướng ra ngoài $Y$ dọc theo $\partial Y$. Dọc theo $h(D^\lambda \times S^{n-\lambda-1})$, giả sử $\eta$ hướng ra ngoài quai, tức là $|y|$ tăng dọc theo $\eta$. Khi đó
$$ Y \cong W \cup_\varphi (D^\lambda \times D^{n-\lambda}) , \qquad \varphi = h|_{S^{\lambda-1} \times D^{n-\lambda}} , $$
bằng một vi phôi là ánh xạ đồng nhất ở ngoài một lân cận cho trước của $K$. Điều tương tự đúng với hữu hạn quai có các ảnh rời nhau, kể cả khi các chỉ số khác nhau. Nó cũng đúng nếu $W$ và $Y$ có các thành phần biên chung không gặp $K$ và không gặp các quai.
:::

::: proof
Chứng minh có ba bước. Ở xa mép, cấu trúc trừu tượng trên $Z$ là cấu trúc của $X$. Một mức của một hàm độ cao ở gần $\partial Z$ là biên của một bản sao trơn của $Z$ nằm trong $X$. Dòng của $\eta$ lấp kín khoảng trống cho đến $\partial Y$. Ta viết các điểm của $h(O)$ như các điểm của $O$.

*Bước 1.* Trên một lân cận của mặt bên $A$, các hàm $s = 1 - |x|^2$ và $t = |y|^2 - 1$ được xác định trong $X$, và ở đó $W$ là tập $s \leq 0$. Chọn vành cổ $\kappa$ của $\partial W$ sao cho $\kappa(h(u, y), s) = h(\sqrt{1 + s}\, u, y)$ với $u \in S^{\lambda-1}$, $|y| < 1 + \beta$ và $s$ nhỏ. Nó có được từ dòng của một trường trên $W$ hướng vào trong dọc theo $\partial W$ và được cho trước ở gần $A$. Chọn $\tau(h(u, w), t) = h(u, \sqrt{1 + t}\, w)$. Khi đó vành cổ hai phía và ánh xạ $G$ của @eq:hndl-edge-chart chính là $h$ viết theo tọa độ cực. Vậy trên $Z \setminus C$, cấu trúc của @lem:hndl-side là cấu trúc của $X$. Ta viết $Z_e$ cho $Z$ với cấu trúc của bổ đề.

*Bước 2.* Trong nửa mặt phẳng của @eq:hndl-press, tọa độ thứ hai là một độ cao. Xem như một hàm trên $L$, nó là
$$ h_0(s, t) = \rho \sin \tfrac{2\psi}{3} , \qquad (s, t) = (-\rho \sin\psi, \rho\cos\psi) . $$ {#eq:hndl-height}
Hàm này trơn trên $Z_e$ ở gần $C$, bằng $0$ trên $\partial Z$ và dương ở bên trong, và vi phân của nó khác $0$ trên $Z_e$. Khi $\rho > 0$, nó cũng trơn đối với cấu trúc của $X$, và với $\theta = \psi/3$, một phép tính trong tọa độ cực cho
$$ \frac{\partial h_0}{\partial s} = -\sin 2\theta \sin 3\theta - \tfrac23 \cos 2\theta \cos 3\theta = - \tfrac16 \bigl( 5 \cos \theta - \cos 5\theta \bigr) . $$ {#eq:hndl-height-derivative}
Ở đây $0 \leq \theta \leq \pi/2$. Đặt $\theta' = \pi/2 - \theta$. Khi đó $\cos\theta = \sin\theta'$ và $\cos 5\theta = \sin 5\theta'$. Vì $|\sin 5\theta'| \leq 5 \sin\theta'$, với dấu bằng chỉ khi $\theta' = 0$, đạo hàm này âm khi $\psi < 3\pi/2$ và bằng $0$ khi $\psi = 3\pi/2$. Phép phản xạ $\psi \mapsto 3\pi/2 - \psi$ đổi chỗ $s$ và $t$ và giữ nguyên $h_0$. Vậy $\partial h_0/\partial t$ âm khi $\psi > 0$ và bằng $0$ khi $\psi = 0$. Trường $\eta$ hướng ra ngoài $W$ và ra ngoài quai, nên $\eta s > 0$ và $\eta t > 0$ ở gần $C$. Do đó $\eta h_0 < 0$ tại các điểm ở gần $C$ nhưng không thuộc $C$.

Tại các điểm khác của $\partial Z$, một hàm bằng $0$ trên $\partial Z$, dương ở bên trong $Z$ và không có điểm tới hạn thì có đạo hàm âm dọc theo $\eta$. Bằng một phân hoạch đơn vị, từ các hàm này và $h_0$ ta được một hàm trơn $H$ trên $Z_e$ ở gần $\partial Z$, bằng $h_0$ ở gần $C$. Nó bằng $0$ trên $\partial Z$ và dương ở bên trong, với $dH \neq 0$ dọc theo $\partial Z$, và $\eta H < 0$ dọc theo $\partial Z \setminus C$. Vì $\partial Z$ compact, có một số $\delta > 0$ sao cho trên $\{ 0 \leq H \leq \delta \}$ ta có $dH \neq 0$ đối với cấu trúc của $Z_e$, và $\eta H < 0$ ở ngoài $C$. Gọi $Z_\delta$ là $Z$ bỏ đi $\{ H < \delta \}$. Nó không gặp $C$, nên nó là một đa tạp con có biên của $X$, và $\eta$ hướng ra ngoài nó. Tập $\{ H \leq \delta \}$ trong $Z_e$ là một tích $\partial Z \times [0, \delta]$, theo @thm:mrse-regular-interval cho hàm $-H$. Hãy ép một vành cổ lớn hơn một chút $\partial Z \times [0, 2\delta']$ lên phần $\partial Z \times [\delta, 2\delta']$ của nó. Đây là một vi phôi $Z_e \cong Z_\delta$, và nó là ánh xạ đồng nhất ở xa $\partial Z$.

*Bước 3.* Đặt $K_\delta = \overline{Y \setminus Z_\delta}$, với $\delta$ đủ nhỏ để $\eta$ và $g$ được xác định ở gần tập này với $\eta g > 0$. Tập này compact. Từ một điểm của $K_\delta$, hãy đi theo một đường dòng của $\eta$ theo chiều ngược lại. Dọc theo đường đó, $g$ giảm với một tốc độ có một cận dưới dương trên $K_\delta$, nên đường này rời khỏi $K_\delta$ sau một thời gian hữu hạn. Nó không thể rời khỏi đó qua $\partial Y$, nơi $\eta$ hướng ra ngoài. Vậy nó đi vào $Z_\delta$ qua $\partial Z_\delta$. Tương tự, theo chiều thuận, mỗi đường xuất phát từ $\partial Z_\delta$ đến $\partial Y$ sau một thời gian $T > 0$, và thời gian này trơn, vì đường dòng hoành với $\partial Y$. Một đường đã đi vào $K_\delta$ không trở lại $Z_\delta$, vì $\eta$ hướng ra ngoài $Z_\delta$. Vậy $(q, r) \mapsto \theta_{rT(q)}(q)$, với $\theta$ là dòng của $\eta$, là một vi phôi từ $\partial Z_\delta \times [0, 1]$ lên $K_\delta$, và nó mở rộng được ra các giá trị $r$ âm nhỏ. Ép $(-\varepsilon, 1]$ lên $(-\varepsilon, 0]$, ta được $Y \cong Z_\delta$.
:::

Trong Bước 2 của chứng minh này, ta có thể ép dọc theo các đường dòng của $\eta$ ở ngoài một lân cận nhỏ của $C$. Khi đó vi phôi di chuyển các điểm dọc theo các đường dòng của $\eta$, trừ ở gần $C$. Nói riêng, mặt cầu đai trong $\partial Z$ đi dọc theo các đường dòng đến một mặt cầu trong $\partial Y$.

::: example ex:hndl-ball-pair (Một quả cầu và một cái ống không thay đổi gì)
Cho $W$ là một $n$-đa tạp có biên compact, $n \geq 1$. Gắn một 0-quai $B$ vào $W$, rồi gắn một 1-quai nối $\partial W$ với $\partial B$. Kết quả vi phôi với $W$.

*Dạng chuẩn.* Giả sử 1-quai được gắn dọc theo $\varphi$, với $\varphi(-1, \cdot) \colon D^{n-1} \to \partial W$ và $\varphi(1, \cdot) \colon D^{n-1} \to \partial B = S^{n-1}$. Ánh xạ thứ nhất mở rộng được thành một phép nhúng của một đĩa lớn hơn, nên ta chọn được các tọa độ $v \in \mathbb{R}^{n-1}$, $|v| < 5$, trên một phần mở của $\partial W$ với $\varphi(-1, y) = \tfrac12 y$. Theo @thm:tubn-disc, sai khác một phép đẳng luân của $S^{n-1}$ và một phép phản xạ của $B$, ánh xạ thứ hai là ánh xạ $y \mapsto (\tfrac12 y, -\sqrt{1 - |y|^2/4})$ vào phần phía nam của mặt cầu đơn vị. Khi $n = 1$, mặt cầu $S^0$ có hai điểm, và một phép phản xạ là đủ. Theo @lem:hndl-side, các thay đổi này không ảnh hưởng đến kết quả.

*Hình ảnh.* Dán một vành cổ ngoài $\partial W \times [0, 5]$ vào $W$ và gọi kết quả là $Y$. Khi đó $Y \cong W$. Trong các tọa độ $(v, a)$ với $|v| < 5$ và $0 \leq a \leq 5$, cho $B$ là quả cầu bán kính $1$ quanh $(0, 3)$, và cho 1-quai $h$ là ống thẳng đứng $|v| \leq \tfrac12$ từ $a = 0$ lên đến quả cầu. Quai này nằm như trong @eq:hndl-inside, với $W \sqcup B$ thay cho $W$. Ta cần trường $\eta$ trên phần còn lại của $Y$. Lấy $m(a) \geq 0$ là một hàm trơn với $m = 0$ trên $[1, 3]$ và $m > 0$ ở những nơi khác, và lấy $0 \leq \chi(|v|) \leq 1$ là một hàm trơn, bằng $1$ khi $|v| \leq 2$ và bằng $0$ khi $|v| \geq 4$. Đặt
$$ \eta = \chi \cdot v \, \frac{\partial}{\partial v} + (\chi m + 1 - \chi) \frac{\partial}{\partial a} , $$
và $\eta = \partial/\partial a$ ở ngoài bản đồ này. Trường này hướng lên trên tại $a = 0$ và tại $a = 5$, và hướng ra ngoài ống. Trên mặt cầu đơn vị quanh $(0, 3)$, tích của trường này với vectơ pháp tuyến ngoài là $|v|^2 + m(a)(a - 3)$. Khi $a > 3$, tích này dương. Khi $a \leq 3$, các điểm của mặt cầu có $a \geq 2$, nên $m = 0$, và ở ngoài ống thì $|v| > 0$. Lấy $g = \gamma(|v|) + a$ với $\gamma' > 0$ khi $0 < |v| < 4$ và $\gamma$ là hằng khi $|v| \geq 4$, và lấy $g = \gamma(4) + a$ ở ngoài bản đồ. Khi đó $\eta g > 0$ ở ngoài ống và ngoài quả cầu. Vậy @lem:hndl-recognition cho $Y \cong (W \sqcup B) \cup h$.
:::

## Những dữ liệu nào là quan trọng

Phép nhúng $\varphi$ có hai phần: mặt cầu dán, và cách mà đĩa $D^{n-\lambda}$ đứng trên mặt cầu đó.

::: definition def:hndl-framing (Khung pháp) {lean="none: Mathlib không có phân thớ pháp của một đa tạp con"}
Cho $S$ là một đa tạp con của một đa tạp $N$, với phân thớ pháp $\nu_S$ tầm thường có hạng $k$. Một tầm thường hóa $S \times \mathbb{R}^k \cong \nu_S$ được gọi là một *khung* của $\nu_S$, và một *khung pháp* của $S$ là một lớp đồng luân của các tầm thường hóa. Một **khung pháp của mặt cầu dán** là một khung pháp của $\varphi(S^{\lambda-1} \times 0)$ trong $\partial W$. Ánh xạ dán $\varphi$ xác định một khung pháp như thế: tại điểm $\varphi(u, 0)$, khung là đạo hàm của $y \mapsto \varphi(u, y)$ tại $0$.
:::

::: proposition prop:hndl-isotopy (Mặt cầu và khung pháp quyết định kết quả) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $\varphi_0, \varphi_1 \colon S^{\lambda-1} \times D^{n-\lambda} \to \partial W$ là hai ánh xạ dán.

1. Nếu chúng đẳng luân với nhau thì $W \cup_{\varphi_0} h \cong W \cup_{\varphi_1} h$.
2. Nếu $\varphi_0(u, 0) = \varphi_1(u, 0)$ với mọi $u$ và cả hai xác định cùng một khung pháp thì chúng đẳng luân với nhau.
3. Cố định một khung pháp của $S = \varphi_0(S^{\lambda-1} \times 0)$ và một tầm thường hóa trong khung pháp đó. Khi đó các khung pháp của $S$ tương ứng một-một với các lớp đồng luân của các ánh xạ $S^{\lambda-1} \to \mathrm{O}(n - \lambda)$.
:::

::: proof
*Phần 1* là phần 4 của @lem:hndl-side.

*Phần 2.* Đặt $k = n - \lambda$. Khi $k = 0$, không có gì phải chứng minh. Các ánh xạ $\varphi_i$ mở rộng được ra một đĩa mở lớn hơn một chút, và bằng một phép thay đổi theo bán kính của thớ, chúng cho các ống $e_0, e_1 \colon S^{\lambda-1} \times \mathbb{R}^k \to \partial W$ của $S$ với $e_i(u, y) = \varphi_i(u, y)$ khi $|y|$ nhỏ. Các đạo hàm theo hướng pháp tuyến của các $e_i$ trên $S$ là hai khung. Vậy $A_{e_1}^{-1} \circ A_{e_0}$ là ánh xạ $(u, y) \mapsto (u, M(u)y)$ với một ánh xạ trơn $M \colon S^{\lambda-1} \to \mathrm{GL}_k(\mathbb{R})$, và giả thiết cho một đồng luân trơn $M_r$ trong $\mathrm{GL}_k(\mathbb{R})$ từ $M_0 = M$ đến $M_1 = I$.

Bằng cách thay đổi kích cỡ, $\varphi_i$ đẳng luân với $(u, y) \mapsto e_i(u, \varepsilon y)$ với một số $\varepsilon > 0$ nhỏ, với $i = 0, 1$. Theo @thm:tubn-uniqueness, $e_0(u, \varepsilon y)$ đẳng luân với $e_1(u, \varepsilon M(u) y)$. Các ánh xạ $e_1(u, \varepsilon M_r(u) y)$ dẫn từ đó đến $e_1(u, \varepsilon y)$.

*Phần 3.* Hai tầm thường hóa sai khác một ánh xạ $S^{\lambda-1} \to \mathrm{GL}_k(\mathbb{R})$, và các tầm thường hóa đồng luân sai khác các ánh xạ đồng luân. Phân tích cực $M = OP$ và đường đi từ $P$ đến $I$ qua các ma trận xác định dương biến dạng $\mathrm{GL}_k(\mathbb{R})$ về $\mathrm{O}(k)$.
:::

Vậy sai khác một phép đẳng luân, một quai là một mặt cầu có khung pháp trong biên. Khi $\lambda = 1$ và $n \geq 2$, mặt cầu là một cặp điểm, và tại mỗi điểm có đúng hai lớp đồng luân của các khung. Thay đổi cả hai khung bằng một phép phản xạ của $D^{n-1}$ không làm thay đổi kết quả. Vậy có hai cách nối hai chỗ cho trước bằng một 1-quai. Nếu $W$ có định hướng thì đúng một trong hai cách cho $W \cup h$ có một định hướng mở rộng định hướng của $W$ (phần 5 của @lem:hndl-side).

::: pitfall pit:hndl-framing (Khung pháp là một phần của dữ liệu)
Hình vẽ của mặt cầu dán không xác định đa tạp. Đường tròn không thắt nút trong $S^3 = \partial D^4$ là mặt cầu dán của vô số 2-quai, và theo @ex:hndl-framed-unknot các kết quả có biên khác nhau. Hình vẽ của một vòng móc cần có một số ở mỗi thành phần.
:::

## Khung pháp của một nút là các số nguyên

Khi $\lambda = 2$ và $n = 4$, mặt cầu dán là một nút $K$ trong 3-đa tạp $\partial W$. Giả sử $\partial W$ có định hướng, và hãy định hướng $K$. Ta chỉ dùng các khung $(e_1, e_2)$ của $\nu_K$ sao cho $(e_1, e_2, \dot K)$ là cơ sở dương, vì một phép phản xạ biến các khung khác thành các khung như thế. Theo phần 3, khi đó các khung pháp tương ứng với các phần tử của $\pi_1(\mathrm{SO}(2)) = \mathbb{Z}$: ta đếm số vòng mà khung quay quanh $K$. Nhưng khung pháp nào là lớp $0$? Nói chung không có câu trả lời. Trong $S^3$ thì có.

*Số móc nối trong mặt cầu.* Cho $K$ và $K'$ là hai nút có định hướng rời nhau trong $S^3$. Hãy bỏ đi một điểm $q$ không nằm trên nút nào trong hai nút. Một vi phôi bảo toàn định hướng từ phần còn lại đến $\mathbb{R}^3$ xác định $\operatorname{lk}(K, K')$ theo @def:oint-linking-number.

Số này không phụ thuộc vào các lựa chọn. Theo @prop:oint-linking-bound, nó đếm, có tính dấu, các điểm mà tại đó $K'$ cắt một đĩa được ánh xạ vào $\mathbb{R}^3$ với biên $K$. Vậy một vi phôi bảo toàn định hướng của $\mathbb{R}^3$ không làm thay đổi nó. Phần bù của $K \cup K'$ trong $S^3$ là liên thông (@prop:trnv-complement). Vậy theo @lem:oint-move-points, một vi phôi của $S^3$ là ánh xạ đồng nhất ở gần $K \cup K'$ đưa $q$ đến một điểm khác tùy ý của phần bù.

*Số nguyên của một khung pháp.* Vectơ thứ nhất $e_1$ của một khung cho một *nút song song* $K' = \varphi(S^1 \times w_0)$ với $w_0 \in S^1$. Ta gán cho khung pháp này số
$$ m = \operatorname{lk}(K, K') . $$ {#eq:hndl-framing-number}
Nếu đổi định hướng của $K$ thì định hướng của $K'$ cũng đổi, và $m$ giữ nguyên.

::: example ex:hndl-unknot-framings (Các khung pháp của nút tầm thường)
Cho $S^3 = \{ (z_1, z_2) \in \mathbb{C}^2 : |z_1|^2 + |z_2|^2 = 1 \}$, được định hướng như biên của quả cầu, và cho $K = \{ (z, 0) \}$. Với $m \in \mathbb{Z}$ và $r > 0$ nhỏ, đặt
$$ \varphi_m(z, y) = \bigl( \sqrt{1 - r^2|y|^2} \, z , \ r y z^m \bigr) , \qquad |z| = 1 , \ y \in \mathbb{C} , |y| \leq 1 . $$ {#eq:hndl-unknot-framing}
Khung của $\varphi_m$ khác với khung của $\varphi_0$ đúng $m$ vòng quay trọn vẹn. Ta chứng tỏ rằng số @eq:hndl-framing-number của nó là $m$.

*Quanh một đường tròn.* Nút song song $K' = \varphi_m(S^1 \times 1)$ là $z \mapsto (\sqrt{1 - r^2} \, z, r z^m)$. Cho $r$ tăng đến $1$. Tọa độ thứ hai không bao giờ bằng $0$, nên trên đường đi đường cong này không gặp $K$. Nó kết thúc ở $z \mapsto (0, z^m)$, là đường chạy $m$ lần quanh đường tròn $C$ cho bởi $z \mapsto (0, z)$. Số móc nối là một bậc, nên $\operatorname{lk}(K, K') = m \operatorname{lk}(K, C)$.

*Dấu.* Nút $K$ là biên của đĩa $F = \{ (z_1, b) : b \geq 0 \}$, với $b = \sqrt{1 - |z_1|^2}$, có tọa độ $z_1$ và định hướng thông thường của tọa độ này. Đường tròn $C$ chỉ gặp $F$ tại $(0, 1)$, với vận tốc $\partial/\partial y_2$. Tại đó, $(\partial/\partial x_1, \partial/\partial y_1)$ là một cơ sở dương của $F$, và $\partial/\partial x_2$ là vectơ pháp tuyến ngoài của quả cầu. Cơ sở $(\partial/\partial x_2, \partial/\partial x_1, \partial/\partial y_1, \partial/\partial y_2)$ của $\mathbb{C}^2$ là cơ sở dương. Vậy giao điểm này có dấu $+1$, và $\operatorname{lk}(K, C) = 1$ theo @prop:oint-linking-bound. Đây là vòng móc Hopf của @ex:oint-hopf-link, với các chiều cho số $1$.
:::

Do đó với nút tầm thường, các khung pháp là các số nguyên, và khung pháp $0$ là khung pháp được xác định bởi một đĩa có biên là $K$. Điều tương tự đúng với mỗi nút trong $S^3$: khi khung quay thêm một vòng trọn vẹn, nút song song $K'$ chạy thêm một lần quanh $K$, và điều này làm $\operatorname{lk}(K, K')$ thay đổi $1$ đơn vị. @fig:hndl-framing cho thấy ba khung pháp.

::: figure fig:hndl-framing {fig=g9-hndl-framing width=1.0}
Một nút tầm thường $K$ với một nút song song $K'$ và dải nằm giữa chúng, ứng với các khung pháp $0$, $1$ và $2$. Dải này lần lượt xoay $0$, $1$ và $2$ vòng trọn vẹn.
:::

::: check chk:hndl-handles
1. Trong số chiều $4$, mặt cầu dán và mặt cầu đai của một 1-quai, một 2-quai và một 3-quai là gì?
2. Tại sao @prop:tubn-gluing không đủ cho một quai chỉ số $1$ trong số chiều $2$?
3. Trước khi làm trơn, biên của $W \cup h$ có góc bằng bao nhiêu tại một điểm của mép $C$, nhìn từ bên trong?
4. Trong bước nào của chứng minh @lem:hndl-recognition ta dùng việc $\eta$ hướng ra ngoài quai?
5. Một quai chỉ số $2$ trong số chiều $3$ được gắn dọc theo một đường tròn trên một mặt. Đường tròn này có bao nhiêu khung pháp, và chúng có cho các kết quả khác nhau không?
:::

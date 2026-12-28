---
title: "Mở rộng tâm và nhân tử Schur"
source: content/A15-finite-group-theory/04-transfer/08-tnsf-multiplier.md
source_hash: "2138495f"
translator: agent
reviewed_by: ""
---

Nhóm $\mathrm{SL}_2(5)$ có cấp 120 và có tâm $\{1, -1\}$. Thương có cấp 60, và ta sẽ thấy rằng nó là $A_5$. Vậy $\mathrm{SL}_2(5)$ là một nhóm "nằm trên" $A_5$ và lớn gấp đôi $A_5$, nhưng nó không phải là tích trực tiếp $A_5 \times \mathbb{Z}/2$. Tích trực tiếp của $A_5$ với một nhóm abel có thể lớn tùy ý. Nhưng giả sử một nhóm nằm trên $A_5$ có hạt nhân nằm trong tâm và không có thương abel nào khác 1. Nó có thể lớn gấp ba lần $A_5$, hay gấp một trăm lần không? Phép chuyển giới hạn những nhóm như thế.

## Các nhóm con của tâm nằm trong nhóm con hoán tử

::: definition def:tnsf-central-extension (Mở rộng tâm) {lean="none: Mathlib có các mở rộng nhóm là GroupExtension, không có tên cho các mở rộng tâm"}
Một **mở rộng tâm** của một nhóm $G$ là một đồng cấu toàn ánh $\pi : E \to G$ có hạt nhân nằm trong tâm của $E$.
:::

Với mỗi nhóm abel $Z$, phép chiếu $G \times Z \to G$ là một mở rộng tâm. Nó không cho ta biết điều gì mới về $G$. Trong một tích trực tiếp, giao của $Z$ với nhóm con hoán tử $(G \times Z)' = G' \times 1$ chỉ gồm 1. Trường hợp thú vị là trường hợp ngược lại, khi hạt nhân nằm trong $E'$.

::: theorem thm:tnsf-stem (Các nhóm con của tâm nằm trong nhóm con hoán tử) {lean="none: không có trong Mathlib"}
Cho $E$ là một nhóm hữu hạn, cho $Z \le Z(E) \cap E'$, và cho $P$ là một $p$-nhóm con Sylow của $E$. Khi đó $Z \cap P \le P'$. Nói riêng, $p$ không là ước của $|Z|$ nếu $P$ là abel.
:::

::: proof
Cho $V : E \to P/P'$ là phép chuyển và cho $z \in Z \cap P$. Vì $z \in E'$, ta có $V(z) = P'$. Mặt khác, $z$ nằm trong tâm của $E$. Vậy mỗi nhân tử $s_j^{-1}z^{r_j}s_j$ trong @lem:tnsf-evaluation là $z^{r_j}$, và $V(z) = z^{|E : P|}P'$. Do đó $z^{|E : P|} \in P'$. Số $|E : P|$ nguyên tố cùng nhau với $p$, nên $z$ là một lũy thừa của $z^{|E:P|}$ và nằm trong $P'$.

Nhóm $Z \cap P$ là $p$-nhóm con Sylow của $Z$, vì $Z$ chuẩn tắc trong $E$. Nếu $P' = 1$, nhóm này tầm thường.
:::

Với $E = \mathrm{SL}_2(5)$, 2-nhóm con Sylow là $Q_8$, và $Q_8' = \{1, -1\}$ chứa tâm, đúng như định lý đòi hỏi.

## Các nhóm hoàn hảo

::: definition def:tnsf-perfect (Nhóm hoàn hảo) {lean="none: Mathlib có khái niệm này là Group.IsPerfect"}
Một nhóm $G$ là một **nhóm hoàn hảo** nếu $G = G'$.
:::

Mọi nhóm đơn không abel đều hoàn hảo. Một nhóm giải được chỉ hoàn hảo khi nó tầm thường. Một đồng cấu từ một nhóm hoàn hảo đến một nhóm abel là tầm thường, và điều này làm cho các đồng cấu từ các nhóm hoàn hảo trở nên cứng: hai đồng cấu chỉ khác nhau bởi các phần tử nằm trong tâm thì bằng nhau. Ta dùng lập luận này nhiều lần, nên ta phát biểu nó thành một bổ đề.

::: lemma lem:tnsf-perfect (Hai sự kiện về các nhóm hoàn hảo) {lean="none: hai sự kiện ngắn, không có trong Mathlib dưới dạng này"}
Cho $\pi : E \to G$ là một mở rộng tâm.

1. Cho $D$ là một nhóm hoàn hảo, và cho $\varphi, \psi : D \to E$ là các đồng cấu với $\pi\varphi = \pi\psi$. Khi đó $\varphi = \psi$.
2. Cho $G$ là hoàn hảo, và cho $D \le E$ là một nhóm con với $\pi(D) = G$. Khi đó $E' = D'$, và nhóm này là hoàn hảo với $\pi(E') = G$. Nếu $E$ là hoàn hảo, thì $D = E$.
:::

::: proof
*Phần 1.* Phần tử $\chi(x) = \varphi(x)\psi(x)^{-1}$ nằm trong nhóm con $\ker \pi$ của tâm với mỗi $x \in D$. Vậy $\chi(xy) = \varphi(x)\,\chi(y)\,\psi(x)^{-1} = \chi(x)\chi(y)$, và $\chi$ là một đồng cấu từ $D$ đến một nhóm abel. Vì $D$ là hoàn hảo, $\chi$ tầm thường.

*Phần 2.* Ta có $E = DA$, trong đó $A = \ker \pi$ nằm trong tâm. Một hoán tử không thay đổi nếu nhân hai thành phần của nó với các phần tử nằm trong tâm, nên $E' = D'$. Điều này đúng với mỗi nhóm con $D$ thỏa mãn $\pi(D) = G$. Bây giờ $\pi(E') = G' = G$, nên ta có thể lấy $D = E'$, và được $E' = E''$. Vậy $E'$ là hoàn hảo. Nếu $E = E'$, thì $E = D' \le D$.
:::

## Mở rộng phổ dụng

::: definition def:tnsf-universal (Mở rộng tâm phổ dụng và nhân tử Schur) {lean="none: không có trong Mathlib"}
Một **mở rộng tâm phổ dụng** của $G$ là một mở rộng tâm $\pi : \hat G \to G$ sao cho với mỗi mở rộng tâm $\varepsilon : E \to G$ có đúng một đồng cấu $\varphi : \hat G \to E$ thỏa mãn $\varepsilon\varphi = \pi$. Với một nhóm hoàn hảo $G$, **nhân tử Schur** $M(G)$ là hạt nhân của mở rộng tâm phổ dụng của nó.
:::

Như mọi khi với một định nghĩa kiểu này, hai mở rộng tâm phổ dụng của $G$ đẳng cấu với nhau bởi đúng một đẳng cấu trên $G$, tức là một đẳng cấu tương thích với hai ánh xạ đến $G$. Vậy $M(G)$ được xác định sai khác một đẳng cấu. Sự tồn tại của nó là một định lý.

::: theorem thm:tnsf-universal (Mở rộng tâm phổ dụng của một nhóm hoàn hảo) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hoàn hảo, và cho $G \cong F/R$ với một nhóm tự do $F$ và một nhóm con chuẩn tắc $R$ của $F$. Khi đó:

1. $F'/[F, R] \to G$ là một mở rộng tâm phổ dụng của $G$, và nhóm $F'/[F, R]$ là hoàn hảo. Vậy $M(G) \cong (R \cap F')/[F, R]$.
2. Nếu $\varepsilon : E \to G$ là một mở rộng tâm với $E$ hoàn hảo, thì đồng cấu $\hat G \to E$ là toàn ánh, và $\ker \varepsilon$ là một thương của $M(G)$.
3. Nếu $G$ hữu hạn, thì $\hat G$ và $M(G)$ hữu hạn. Một số nguyên tố $p$ chỉ có thể là ước của $|M(G)|$ khi các $p$-nhóm con Sylow của $G$ không cyclic.
:::

::: proof
*Phần 1.* Cho $\rho : F \to G$ là đồng cấu đã cho với hạt nhân $R$. Nhóm $E_0 = F/[F, R]$ có một ánh xạ lên $G$, với hạt nhân $R/[F, R]$. Hạt nhân này nằm trong tâm của $E_0$, vì mọi hoán tử của $F$ với $R$ đã trở thành tầm thường. Vậy $E_0 \to G$ là một mở rộng tâm. Theo @lem:tnsf-perfect, nhóm $\hat G = E_0' = F'/[F, R]$ là hoàn hảo, và ảnh của nó là cả $G$. Hạt nhân là $(R \cap F')/[F, R]$.

Cho $\varepsilon : E \to G$ là một mở rộng tâm. Vì $F$ là tự do, với mỗi phần tử sinh tự do $x$, ta có thể chọn một ảnh trong $E$ nằm trên $\rho(x)$. Theo @thm:pres-universal, điều này cho một đồng cấu $\theta : F \to E$ với $\varepsilon\theta = \rho$. Nó đưa $R$ vào nhóm con $\ker \varepsilon$ của tâm, nên $\theta([F, R]) = 1$. Do đó $\theta$ xác định một đồng cấu $E_0 \to E$ trên $G$. Hạn chế của nó trên $\hat G$ là đồng cấu $\varphi$ mà ta cần. Chỉ có một đồng cấu như thế, theo phần 1 của @lem:tnsf-perfect.

*Phần 2.* Ảnh $D = \varphi(\hat G)$ thỏa mãn $\varepsilon(D) = G$. Theo phần 2 của bổ đề, $D = E$. Một phần tử của $\hat G$ nằm trên $1 \in G$ đúng khi ảnh của nó trong $E$ nằm trên 1. Vậy $\varphi$ ánh xạ $M(G)$ lên $\ker \varepsilon$.

*Phần 3.* Hạt nhân $M(G)$ nằm trong tâm, và nó có chỉ số hữu hạn $|G|$ trong $\hat G$. Theo @thm:tnsf-schur, nhóm con hoán tử của $\hat G$ hữu hạn. Nhưng $\hat G$ là hoàn hảo, nên $\hat G$ hữu hạn. Cho $\hat P$ là một $p$-nhóm con Sylow của $\hat G$, và giả sử $p$-nhóm con Sylow của $G$ là cyclic. Nhóm này là ảnh $\hat P/(\hat P \cap M(G))$. Thương theo một nhóm con nằm trong tâm là cyclic, nên $\hat P$ là abel. Bây giờ $M(G) \le \hat G'$, và @thm:tnsf-stem nói rằng $p$ không là ước của $|M(G)|$.
:::

Phía bên phải của @fig:tnsf-cover biểu diễn tính chất phổ dụng bằng một sơ đồ. Công thức $(R \cap F')/[F, R]$ có nghĩa với mọi nhóm $G$. Đó là công thức Hopf cho nhóm đồng điều $H_2(G, \mathbb{Z})$, @eq:grss-hopf, và người ta lấy nhóm này làm nhân tử Schur của $G$ nếu $G$ không hoàn hảo. Nói riêng, nhóm này không phụ thuộc vào cách chọn $F$ và $R$.

::: figure fig:tnsf-cover {fig=a15-tnsf-cover width=0.95}
Bên trái: mở rộng $\mathrm{SL}_2(5) \to A_5$. Trên mỗi phần tử của $A_5$ có hai ma trận $M$ và $-M$. Với mỗi cấp 1, 2, 3 và 5, ta lấy một phần tử. Các số là cấp của phần tử ấy và cấp của hai ma trận của nó. Bên phải: tính chất phổ dụng. Với mỗi mở rộng tâm $E$, có đúng một mũi tên nét đứt sao cho tam giác giao hoán.
:::

## Nhân tử của $A_5$

::: proposition prop:tnsf-a5-cover (Mở rộng tâm phổ dụng của nhóm thay phiên trên năm điểm) {lean="none: không có trong Mathlib"}
Nhóm $\mathrm{SL}_2(5)$ là hoàn hảo, $\mathrm{SL}_2(5)/\{1, -1\} \cong A_5$, và $\mathrm{SL}_2(5) \to A_5$ là mở rộng tâm phổ dụng của $A_5$. Vậy $M(A_5)$ có cấp 2.
:::

::: proof
*$\mathrm{SL}_2(5)$ là hoàn hảo.* Với $x \in \mathbb{F}_5$, cho $u(x) = \begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$, và cho $u^-(x)$ là ma trận chuyển vị của nó. Các ma trận này sinh ra $\mathrm{SL}_2(5)$. Thật vậy, phép nhân bên trái với chúng cộng một bội của một hàng vào hàng kia. Lấy một ma trận có cột thứ nhất là $(a, c)$. Nếu $c = 0$, thì $a \ne 0$, và ta cộng hàng thứ nhất vào hàng thứ hai. Vậy cho $c \ne 0$. Một bội của hàng thứ hai làm cho $a = 1$, rồi một bội của hàng thứ nhất làm cho $c = 0$. Định thức bằng 1, nên bây giờ ma trận là một $u(x)$ nào đó.

Cho $h$ là ma trận đường chéo với các phần tử $2$ và $2^{-1} = 3$. Khi đó $hu(x)h^{-1} = u(4x)$, và hoán tử $[h, u(x)] = u(4x)\,u(x)^{-1} = u(3x)$. Vậy mọi $u(x)$ là hoán tử. Tương tự, $hu^-(x)h^{-1} = u^-(4x)$, vì $3 \cdot 3 = 4$ trong $\mathbb{F}_5$, và $[h, u^-(x)] = u^-(3x)$. Vậy mọi phần tử sinh là hoán tử, và nhóm là hoàn hảo.

*Thương.* Nhóm $\mathrm{SL}_2(5)$ có cấp $480/4 = 120$ theo @prop:syl-gl-order. Nó tác động lên sáu đường thẳng qua 0 trong $\mathbb{F}_5^2$. Một ma trận ánh xạ mỗi đường thẳng lên chính nó là một ma trận vô hướng, và trong $\mathrm{SL}_2(5)$ các ma trận ấy là $1$ và $-1$. Vậy $\bar G = \mathrm{SL}_2(5)/\{1, -1\}$ đẳng cấu với một nhóm con cấp 60 của $S_6$. Nó là hoàn hảo vì là thương của một nhóm hoàn hảo, nên dấu tầm thường trên nó, và nó nằm trong $A_6$. Chỉ số của nó ở đó là 6. Cho $A_6$ tác động lên sáu lớp kề của $\bar G$. Theo @thm:alt-an-simple, nhóm $A_6$ là nhóm đơn, nên đồng cấu $A_6 \to S_6$ này là đơn ánh. Ảnh của nó có chỉ số 2 trong $S_6$, nên ảnh ấy chuẩn tắc, và theo @cor:alt-normal-sn ảnh ấy là $A_6$. Nhóm con $\bar G$ là nhóm con ổn định của lớp kề $\bar G$, nên $\bar G \cong A_5$.

*Nhân tử có cấp nhiều nhất là 2.* Cho $\hat G$ là mở rộng tâm phổ dụng của $A_5$, và cho $M$ là hạt nhân của nó. Các nhóm con Sylow của $A_5$ ứng với 3 và 5 là cyclic, nên $M$ là một 2-nhóm theo @thm:tnsf-universal. Do đó $M$ nằm trong một 2-nhóm con Sylow $\hat P$ của $\hat G$, và $\hat P/M \cong V_4$. Theo @thm:tnsf-stem, $M \le \hat P'$, và vì $V_4$ là abel, $M = \hat P'$. Vậy mọi hoán tử trong $\hat P$ nằm trong tâm. Khi đó $[xx', y] = [x, y][x', y]$, và tương tự ở vị trí thứ hai. Cho $x$ và $y$ sinh ra $\hat P$ modulo $M$. Suy ra $\hat P'$ được sinh bởi $c = [x, y]$. Hơn nữa, $c^2 = [x^2, y] = 1$, vì $x^2 \in M$ nằm trong tâm. Vậy $|M| \le 2$.

*Kết luận.* Theo phần 2 của @thm:tnsf-universal, có một đồng cấu toàn ánh $\hat G \to \mathrm{SL}_2(5)$ trên $A_5$. Vì $|\hat G| = 60\,|M| \le 120$, nó là một đẳng cấu.
:::

Vậy câu trả lời cho câu hỏi ở đầu mục là không: lớn gấp đôi là giới hạn. Nếu $E \to A_5$ là một mở rộng tâm với $E$ hoàn hảo, thì $E$ là $A_5$ hoặc $\mathrm{SL}_2(5)$. Một mở rộng tâm với $E$ không hoàn hảo có $E'$ là một trong hai nhóm này, theo @lem:tnsf-perfect, và $E$ là tích của $E'$ với một nhóm con của tâm.

::: check chk:tnsf-multiplier
1. $\mathrm{SL}_2(5) \times \mathbb{Z}/3$ có hoàn hảo không? Mô tả đồng cấu từ $\hat G = \mathrm{SL}_2(5)$ đến nhóm này tương thích với hai ánh xạ đến $A_5$.
2. Cho $G$ là một nhóm hoàn hảo hữu hạn có cấp không chia hết cho $p^2$. Số $p$ có thể là ước của $|M(G)|$ không?
3. Phần tử nào của $\mathrm{SL}_2(5)$ có cấp 2? Các phần tử nằm trên một tích của hai chuyển vị rời nhau trong $A_5$ có những cấp nào?
:::

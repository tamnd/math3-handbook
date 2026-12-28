---
title: "Nhóm con Frattini"
source: content/A15-finite-group-theory/02-p-groups/03-pgrp-frattini.md
source_hash: "019b0969"
translator: agent
reviewed_by: ""
---

Những tập phần tử nào sinh ra một nhóm? Trong $\mathbb{Z}/12$, tập $\{2, 3\}$ sinh ra cả nhóm, và không thể bỏ đi phần tử nào trong hai phần tử ấy. Tập $\{1\}$ cũng sinh ra cả nhóm. Vậy các tập sinh không có phần tử thừa có thể có cỡ khác nhau. Trong một $p$-nhóm, điều này không thể xảy ra. Lý do nằm ở một nhóm con gom lại mọi thứ vô dụng.

## Những phần tử mà không tập sinh nào cần

::: definition def:pgrp-frattini (Nhóm con Frattini) {lean="none: Mathlib có nó dưới tên frattini, và liên kết chưa được tạo"}
**Nhóm con Frattini** $\Phi(G)$ của một nhóm hữu hạn $G$ là giao của tất cả các nhóm con tối đại của $G$. Nếu $G = 1$, thì không có nhóm con tối đại nào, và $\Phi(G) = 1$.
:::

Một tự đẳng cấu của $G$ hoán vị các nhóm con tối đại. Vậy $\Phi(G)$ là một [[characteristic-subgroup|nhóm con đặc trưng]] của $G$.

::: theorem thm:pgrp-nongenerators (Các phần tử vô dụng) {lean="none: Mathlib có phần thứ hai dưới tên frattini_nongenerating, và liên kết chưa được tạo"}
Cho $G$ là một nhóm hữu hạn.

1. Một phần tử $x$ nằm trong $\Phi(G)$ khi và chỉ khi có thể bỏ nó khỏi mọi tập sinh: với mỗi $S \subseteq G$ có $\langle S, x \rangle = G$, ta có $\langle S \rangle = G$.
2. Nếu $H \le G$ và $H\,\Phi(G) = G$, thì $H = G$.
:::

::: proof
Cho $H \le G$ với $H \ne G$. Vì $G$ hữu hạn, $H$ nằm trong một nhóm con tối đại $M$. Vì $\Phi(G) \le M$, ta được $H\,\Phi(G) \subseteq M \ne G$. Điều này chứng minh phần 2.

Cho $x \in \Phi(G)$ và $\langle S, x \rangle = G$. Nếu $\langle S \rangle \ne G$, thì có một nhóm con tối đại $M$ chứa $S$, và nó chứa $x$. Vậy $\langle S, x \rangle \le M$, và điều này sai. Ngược lại, cho $x \notin \Phi(G)$. Khi đó có một nhóm con tối đại $M$ không chứa $x$. Vậy $\langle M, x \rangle = G$, nhưng $\langle M \rangle = M \ne G$. Do đó không thể bỏ $x$ khỏi tập sinh $M \cup \{x\}$.
:::

::: theorem thm:pgrp-frattini-nilpotent (Nhóm con Frattini là lũy linh) {lean="none: Mathlib có khẳng định thứ nhất dưới tên frattini_nilpotent, và liên kết chưa được tạo"}
Nhóm con Frattini của một nhóm hữu hạn $G$ là lũy linh. Tổng quát hơn, nếu $N \trianglelefteq G$ chứa $\Phi(G)$ và $N/\Phi(G)$ là lũy linh, thì $N$ là lũy linh.
:::

::: proof
Khẳng định thứ nhất là trường hợp $N = \Phi(G)$ của khẳng định thứ hai. Theo @thm:solv-finite-nilpotent, ta phải chứng minh rằng mỗi nhóm con Sylow $P$ của $N$ chuẩn tắc trong $N$. Viết $\Phi = \Phi(G)$.

Nhóm $P\Phi/\Phi$ là một nhóm con Sylow của nhóm lũy linh $N/\Phi$. Vậy nó chuẩn tắc trong nhóm này, và nó là nhóm con Sylow duy nhất có cấp ấy. Do đó nó đặc trưng trong $N/\Phi$, và theo @lem:prim-characteristic nó chuẩn tắc trong $G/\Phi$. Vậy $P\Phi \trianglelefteq G$. Nhóm $P$ là một nhóm con Sylow của $P\Phi$. Lập luận Frattini, @prop:syl-frattini, cho
$$
G = P\Phi\,N_G(P) = \Phi\,N_G(P) ,
$$
trong đó bước cuối dùng $P \le N_G(P)$ và việc $\Phi$ chuẩn tắc. Theo @thm:pgrp-nongenerators, ta được $N_G(P) = G$.
:::

Lập luận Frattini có tên từ chính chứng minh này. Frattini dùng nó vào năm 1885 để chứng minh rằng $\Phi(G)$ là lũy linh [@frattini1885].

## Cái bóng của một p-nhóm

Với một $p$-nhóm, nhóm con Frattini dễ tính. Ký hiệu $P^p$ là nhóm con được sinh bởi mọi lũy thừa bậc $p$ của các phần tử của $P$. Nhắc lại từ Chương 1: một [[elementary-abelian-group|nhóm abel sơ cấp]] có số mũ $p$ cũng chính là một không gian vectơ trên $\mathbb{F}_p$.

::: theorem thm:pgrp-burnside-basis (Định lý cơ sở Burnside) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm, và gọi $p^d$ là cấp của $P/\Phi(P)$.

1. $\Phi(P) = P'P^p$. Vậy $P/\Phi(P)$ là một không gian vectơ trên $\mathbb{F}_p$ có số chiều $d$, và nó là thương abel sơ cấp lớn nhất của $P$.
2. Các phần tử $x_1, \dots, x_k$ sinh ra $P$ khi và chỉ khi các lớp của chúng sinh ra không gian vectơ $P/\Phi(P)$.
3. Mỗi tập sinh của $P$ không có phần tử thừa có đúng $d$ phần tử.
:::

Đây là **định lý cơ sở Burnside**.

::: proof
1. Theo @lem:pgrp-basic, một nhóm con tối đại $M$ là chuẩn tắc và có chỉ số $p$. Thương $P/M$ là nhóm abel cấp $p$, nên $M$ chứa $P'$ và $P^p$. Điều này đúng với mọi $M$, nên $P'P^p \le \Phi(P)$. Ngược lại, $V = P/P'P^p$ là nhóm abel, và $v^p = 1$ với mọi phần tử của nó. Vậy nó là một không gian vectơ trên $\mathbb{F}_p$. Trong một không gian vectơ, giao của tất cả các không gian con có đối chiều 1 là 0. Các nghịch ảnh của những không gian con này là các nhóm con tối đại của $P$, và giao của chúng là $P'P^p$. Vậy $\Phi(P) \le P'P^p$. Nếu $P/N$ là abel sơ cấp, thì $N$ chứa $P'$ và $P^p$, nên $P/N$ là một thương của $V$.

2. Nếu các $x_i$ sinh ra $P$, thì các lớp của chúng sinh ra thương. Ngược lại, nếu các lớp sinh ra thương, thì $\langle x_1, \dots, x_k \rangle\,\Phi(P) = P$. Vậy các $x_i$ sinh ra $P$ theo @thm:pgrp-nongenerators.

3. Theo phần 2, một tập sinh không có phần tử thừa cho một hệ sinh của $P/\Phi(P)$ không có vectơ thừa. Hai phần tử của tập sinh ấy có lớp khác nhau, vì nếu không thì một trong hai là thừa. Vậy các lớp tạo thành một cơ sở, và có $d$ lớp.
:::

Ta viết $d(P)$ cho số $d$. Đó là số phần tử sinh nhỏ nhất của $P$. Với $p = 2$, chỉ cần các bình phương là đủ, vì mỗi hoán tử là một tích của ba bình phương:
$$
[x, y] = x^2\,(x^{-1}y)^2\,y^{-2} .
$$
Vậy với một 2-nhóm, $\Phi(P)$ là nhóm con được sinh bởi các bình phương.

::: example ex:pgrp-frattini-small (Ba nhóm con Frattini)
Các bình phương của các phần tử của $D_4$ là 1 và phép quay $\rho^2$ góc 180 độ. Vậy $\Phi(D_4) = \langle \rho^2 \rangle$. @fig:pgrp-frattini vẽ nó như giao của ba nhóm con tối đại. Các bình phương trong $Q_8$ là $1$ và $-1$, nên $\Phi(Q_8) = \{1, -1\}$. Trong cả hai trường hợp, $P/\Phi(P)$ có cấp 4, và hai phần tử sinh là đủ.

Cho $U = U_3(\mathbb{F}_p)$ là nhóm các ma trận tam giác đơn vị trên cỡ 3, và gọi $(a, b, c)$ là ma trận có $a, b$ ngay trên đường chéo và $c$ ở góc. Khi đó
$$
(a, b, c)(a', b', c') = (a + a',\ b + b',\ c + c' + ab') .
$$
Ánh xạ $(a, b, c) \mapsto (a, b)$ là một đồng cấu lên $\mathbb{F}_p^2$, và hạt nhân $Z$ của nó là tập tất cả các $(0, 0, c)$. Hoán tử của $(1, 0, 0)$ và $(0, 1, 0)$ là $(0, 0, 1)$. Vậy $Z \le U' \le \Phi(U) \le Z$, và $\Phi(U) = Z$ có cấp $p$.
:::

::: figure fig:pgrp-frattini {fig=a15-pgrp-frattini width=0.9}
Các nhóm con của $D_4$, nhóm đối xứng của một hình vuông, với $\rho$ là phép quay góc 90 độ và $\sigma$ là một phép phản xạ. Mỗi đường đi lên từ một nhóm con đến một nhóm con lớn hơn. Ba nhóm con tối đại có khung đậm. Giao của chúng là nhóm con được tô màu $\Phi(D_4) = \langle \rho^2 \rangle$. Không nhóm con nào trong bốn nhóm con cấp 2 còn lại nằm đồng thời trong cả ba nhóm con tối đại.
:::

Theo phần 1, các nhóm con tối đại của $P$ tương ứng với các không gian con có đối chiều 1 của $P/\Phi(P)$. Một không gian vectơ có số chiều $d$ trên $\mathbb{F}_p$ có $(p^d - 1)/(p - 1)$ không gian con như thế, vì mỗi không gian con ấy là hạt nhân của một dạng tuyến tính khác 0, và dạng này là duy nhất sai khác một nhân tử. Vậy một $p$-nhóm không cyclic có ít nhất $p + 1$ nhóm con tối đại. Với $p = 2$ và $d = 3$, có bảy nhóm con tối đại. @fig:pgrp-basis cho thấy chúng nằm với nhau thế nào.

::: figure fig:pgrp-basis {fig=a15-pgrp-basis width=0.75}
Một 2-nhóm $P$ với ba phần tử sinh $x$, $y$, $z$. Bảy điểm là các vectơ khác 0 của $P/\Phi(P)$, mỗi điểm được gọi tên bằng một phần tử của $P$ thuộc lớp ấy. Bảy đường thẳng là bảy nhóm con tối đại: một nhóm con tối đại gồm $\Phi(P)$ và các lớp trên đường thẳng của nó. Đường thẳng chứa $x$, $y$ và $xy$ được vẽ đậm. Ba điểm sinh ra $P$ đúng khi chúng không cùng nằm trên một đường thẳng.
:::

## Tự đẳng cấu

Một tự đẳng cấu của $P$ biến $\Phi(P)$ thành chính nó, nên nó tác động lên không gian vectơ $P/\Phi(P)$. Ta được một đồng cấu $\operatorname{Aut}(P) \to \mathrm{GL}_d(p)$. Đồng cấu này có thể có hạt nhân không tầm thường: một tự đẳng cấu trong tác động như phép đồng nhất, vì $P' \le \Phi(P)$. Nhưng hạt nhân chỉ chứa các tự đẳng cấu có cấp là lũy thừa của $p$.

::: theorem thm:pgrp-coprime-automorphism (Tự đẳng cấu có cấp nguyên tố cùng nhau với p) {lean="none: không có trong Mathlib"}
Cho $\alpha$ là một tự đẳng cấu của một $p$-nhóm $P$, và cấp của $\alpha$ nguyên tố cùng nhau với $p$. Nếu $\alpha$ tác động như phép đồng nhất trên $P/\Phi(P)$, thì $\alpha$ là phép đồng nhất.
:::

::: proof
Kế hoạch là cho $\alpha$ tác động lên các bộ phần tử sinh của $P$ rồi đếm. Gọi $m$ là cấp của $\alpha$. Chọn các phần tử sinh $x_1, \dots, x_d$ của $P$ với $d = d(P)$, và đặt
$$
X = x_1\Phi(P) \times x_2\Phi(P) \times \dots \times x_d\Phi(P) .
$$
Theo giả thiết, $\alpha$ biến mỗi lớp kề $x_i\Phi(P)$ thành chính nó. Vậy nhóm $\langle \alpha \rangle$ tác động lên $X$ theo từng tọa độ. Theo @thm:pgrp-burnside-basis, mọi bộ trong $X$ đều sinh ra $P$. Vậy một lũy thừa của $\alpha$ giữ cố định một bộ thì là phép đồng nhất. Do đó mỗi quỹ đạo của $\langle \alpha \rangle$ trên $X$ có đúng $m$ phần tử, và $m$ chia hết $|X| = |\Phi(P)|^d$. Số này là một lũy thừa của $p$, còn $m$ nguyên tố cùng nhau với $p$. Vậy $m = 1$.
:::

Định lý hạn chế các tự đẳng cấu có cấp khác. Nếu $\alpha$ có cấp $q \ne p$ với $q$ là số nguyên tố, thì $q$ chia hết $|\mathrm{GL}_d(p)|$. Chẳng hạn, một 2-nhóm có hai phần tử sinh có $|\mathrm{GL}_2(2)| = 6$. Vậy mỗi tự đẳng cấu cấp lẻ có cấp 1 hoặc 3. Với $Q_8$, cấp 3 có xuất hiện: $i \mapsto j \mapsto k \mapsto i$. Với $D_4$, nó không xuất hiện, vì chỉ một trong ba nhóm con tối đại là cyclic, còn một tự đẳng cấu cấp 3 sẽ hoán vị ba nhóm con ấy theo một chu trình.

Chương 3 nghiên cứu các tác động nguyên tố cùng nhau trong trường hợp tổng quát.

::: check chk:pgrp-frattini
1. Tìm $\Phi(P)$ và $d(P)$ với $P = \mathbb{Z}/4 \times \mathbb{Z}/2$. Có bao nhiêu nhóm con tối đại?
2. Cho $P$ là một $p$-nhóm sao cho $P/P'$ là cyclic. Chứng minh rằng $P$ là cyclic.
3. $\Phi(S_3)$ là gì? Mọi tập sinh của $S_3$ không có phần tử thừa có cùng cỡ không?
:::

---
title: "Nhóm con chuẩn tắc tối tiểu"
source: content/A15-finite-group-theory/01-permutation-groups/06-prim-minimal-normal.md
source_hash: "01b5a90a"
translator: agent
reviewed_by: ""
---

Theo @thm:prim-normal-transitive, mọi nhóm con chuẩn tắc $N \ne 1$ của một nhóm nguyên thủy đều bắc cầu. Vậy $N$ lớn, và ngay cả nhóm $N$ nhỏ nhất như thế cũng nói nhiều điều về cả nhóm. Mục này mô tả các nhóm con chuẩn tắc nhỏ nhất của một nhóm hữu hạn bất kỳ, và chứng minh rằng một nhóm nguyên thủy có nhiều nhất hai nhóm con như vậy.

## Nhóm con đặc trưng

Một nhóm con chuẩn tắc của một nhóm con chuẩn tắc không nhất thiết chuẩn tắc. Trong $D_4$, một phép phản xạ $\sigma$ nằm trong nhóm bốn Klein $\langle \sigma, \rho^2 \rangle$. Nhóm này chuẩn tắc, và $\langle \sigma \rangle$ chuẩn tắc trong nó. Nhưng $\langle \sigma \rangle$ không chuẩn tắc trong $D_4$. Khái niệm sau đây khắc phục điều đó.

::: definition def:prim-characteristic (Nhóm con đặc trưng) {lean="none: Mathlib có khái niệm này, và liên kết chưa được tạo"}
Một nhóm con $H$ của $G$ là một **nhóm con đặc trưng** nếu $\alpha(H) = H$ với mọi tự đẳng cấu $\alpha$ của $G$.
:::

Một nhóm con được mô tả mà không cần lựa chọn nào thì là đặc trưng. Các ví dụ là tâm $Z(G)$, nhóm con hoán tử $G'$, và một nhóm con Sylow chuẩn tắc, vì nó là nhóm con duy nhất có cấp của nó. Một nhóm con đặc trưng là chuẩn tắc, vì các phép liên hợp là các tự đẳng cấu.

::: lemma lem:prim-characteristic (Đặc trưng trong một nhóm con chuẩn tắc thì chuẩn tắc) {lean="none: Mathlib có nó dưới dạng một instance, và liên kết chưa được tạo"}
Cho $H \le N \trianglelefteq G$. Nếu $H$ đặc trưng trong $N$, thì $H \trianglelefteq G$. Nếu $H$ đặc trưng trong $N$ và $N$ đặc trưng trong $G$, thì $H$ đặc trưng trong $G$.
:::

::: proof
Với $g \in G$, phép liên hợp $c_g$ gửi $N$ tới $N$. Vậy hạn chế của nó trên $N$ là một tự đẳng cấu của $N$, có thể không phải là tự đẳng cấu trong, và nó gửi $H$ tới $H$. Khẳng định thứ hai có cùng chứng minh, với một $\alpha \in \operatorname{Aut}(G)$ bất kỳ thay cho $c_g$.
:::

## Cấu trúc của một nhóm con chuẩn tắc tối tiểu

::: definition def:prim-minimal-normal (Nhóm con chuẩn tắc tối tiểu) {lean="none: một khái niệm không có tên trong Mathlib"}
Một **nhóm con chuẩn tắc tối tiểu** của $G$ là một nhóm con chuẩn tắc $N \ne 1$ của $G$ sao cho $1$ và $N$ là các nhóm con chuẩn tắc duy nhất của $G$ nằm trong $N$.
:::

Mỗi nhóm $G \ne 1$ có một nhóm con như thế, chẳng hạn một nhóm con chuẩn tắc khác $1$ có cấp nhỏ nhất. Trong $S_4$, nhóm con duy nhất như vậy là nhóm bốn Klein $V_4$. Trong $\mathbb{Z}/6$ có hai nhóm con như vậy, với các cấp 2 và 3.

Nhóm bốn Klein là tích của hai bản sao của $\mathbb{Z}/2$. Các nhóm thuộc loại này có một tên riêng.

::: definition def:prim-elementary-abelian (Nhóm abel sơ cấp) {lean="none: Mathlib dùng các môđun trên trường có p phần tử"}
Cho $p$ là một số nguyên tố. Một **nhóm abel sơ cấp**, hay *$p$-nhóm abel sơ cấp*, là một nhóm abel trong đó $x^p = 1$ với mọi phần tử $x$.
:::

Khi viết theo phép cộng, một nhóm $V$ như vậy thỏa mãn $pv = 0$. Vậy các số nguyên modulo $p$ tác động lên nó, và $V$ là một không gian vectơ trên $\mathbb{F}_p$. Nếu $V$ có số chiều $n$, thì $V \cong (\mathbb{Z}/p)^n$. Các tự đẳng cấu của nhóm $V$ là các ánh xạ tuyến tính khả nghịch, vì một ánh xạ bảo toàn tổng thì bảo toàn các bội. Vậy $\operatorname{Aut}(V) = \mathrm{GL}(V) \cong \mathrm{GL}_n(p)$. Ở đây và về sau, $\mathrm{GL}_n(p)$ là viết tắt của $\mathrm{GL}_n(\mathbb{F}_p)$.

::: theorem thm:prim-minimal-normal (Nhóm con chuẩn tắc tối tiểu là tích các nhóm đơn) {lean="none: không có trong Mathlib"}
Cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$. Khi đó $N = T_1 \times \dots \times T_k$ là tích trực tiếp trong của các nhóm đơn đẳng cấu với nhau. Chính xác hơn:

1. Nếu $N$ abel, thì $N$ là một $p$-nhóm abel sơ cấp với một số nguyên tố $p$.
2. Nếu $N$ không abel, thì $T_1, \dots, T_k$ là các nhóm con chuẩn tắc tối tiểu duy nhất của $N$. Mỗi nhóm con chuẩn tắc của $N$ là tích của một số nhóm $T_i$, và $G$ hoán vị bắc cầu $T_1, \dots, T_k$ bằng phép liên hợp.
:::

::: proof
Kế hoạch là lấy một nhóm con chuẩn tắc tối tiểu $T$ của $N$, không phải của $G$, rồi gom các liên hợp của nó dưới $G$ cho đến khi tích của chúng là cả $N$.

*Tích.* Với $g \in G$, phép liên hợp $c_g$ hạn chế thành một tự đẳng cấu của $N$. Vậy mỗi liên hợp $gTg^{-1}$ lại là một nhóm con chuẩn tắc tối tiểu của $N$. Chọn nhiều nhất có thể các liên hợp $T_1 = T, T_2, \dots, T_k$ như thế sao cho tích $M = T_1 T_2 \cdots T_k$ của chúng là tích trực tiếp. Cho $S$ là một liên hợp bất kỳ của $T$. Khi đó $S \cap M$ chuẩn tắc trong $N$ và nằm trong $S$, nên nó là $S$ hoặc $1$. Nếu nó là $1$, thì $S$ và $M$ giao hoán với nhau theo @lem:sdp-commute, và $SM$ là một tích trực tiếp có thêm một nhân tử. Điều này mâu thuẫn với cách chọn. Vậy $S \le M$. Do đó $M$ là nhóm con sinh bởi mọi liên hợp của $T$. Vì thế $M$ chuẩn tắc trong $G$, và $M = N$ vì $N$ tối tiểu.

*Các nhân tử là nhóm đơn.* Cho $R$ là một nhóm con chuẩn tắc của $T_1$. Các nhân tử $T_2, \dots, T_k$ giao hoán với $T_1$, nên chúng chuẩn hóa $R$, và $T_1$ cũng chuẩn hóa $R$. Vậy $R$ chuẩn tắc trong $N$. Vì $T_1$ là một nhóm con chuẩn tắc tối tiểu của $N$, ta được $R = 1$ hoặc $R = T_1$. Các nhân tử khác liên hợp với $T_1$, nên chúng đẳng cấu với nó và cũng là nhóm đơn.

*Trường hợp abel.* Nếu $N$ abel, thì nhóm đơn $T_1$ abel, nên nó có cấp nguyên tố $p$. Khi đó $N \cong (\mathbb{Z}/p)^k$.

*Trường hợp không abel.* Nếu $N$ không abel, thì không $T_i$ nào abel. Tâm của $T_i$ là một nhóm con chuẩn tắc và khác $T_i$, nên nó là $1$. Tâm của tích trực tiếp $N$ là tích của các tâm, nên $Z(N) = 1$. Cho $R$ là một nhóm con chuẩn tắc của $N$, và gọi $I$ là tập các $i$ với $T_i \le R$. Với $i \notin I$ ta có $R \cap T_i = 1$, vì $T_i$ là nhóm đơn. Vậy $R$ giao hoán với $T_i$ theo @lem:sdp-commute. Một phần tử của $R$ là một tích $t_1 \cdots t_k$ với $t_i \in T_i$. Nó giao hoán với $T_i$ khi $i \notin I$, nên $t_i \in Z(T_i) = 1$ với các $i$ này. Do đó $R$ là tích của các $T_i$ với $i \in I$. Nói riêng, các nhóm con chuẩn tắc tối tiểu của $N$ là $T_1, \dots, T_k$. Phép liên hợp bởi $g \in G$ hoán vị các nhóm con chuẩn tắc tối tiểu của $N$. Mọi $T_i$ là liên hợp của $T$, nên tác động này bắc cầu.
:::

Phần 2 không đúng khi $N$ abel. Nhóm $V_4 = \mathbb{Z}/2 \times \mathbb{Z}/2$ có ba nhóm con cấp 2, và hai nhóm bất kỳ trong số đó cho một phân tích. Với các nhân tử đơn không abel, phân tích là duy nhất nếu xem nó là một tập các nhóm con.

## Đế

::: definition def:prim-socle (Đế) {lean="none: Mathlib chỉ có đế của một môđun"}
**Đế của nhóm** $G$ là nhóm con $\operatorname{Soc}(G)$ sinh bởi tất cả các nhóm con chuẩn tắc tối tiểu của $G$.
:::

Đế là một nhóm con chuẩn tắc, hơn nữa là một nhóm con đặc trưng. Nếu $G \ne 1$, thì đế khác $1$. A6 định nghĩa [[socle|đế]] của một môđun theo cùng ý tưởng, là tổng của các môđun con đơn của nó. Hai nhóm con chuẩn tắc tối tiểu khác nhau có giao bằng $1$, nên chúng giao hoán với nhau. Như trong chứng minh vừa rồi, đế là tích trực tiếp của một số nhóm con chuẩn tắc tối tiểu. Chẳng hạn $\operatorname{Soc}(S_4) = V_4$, và $\operatorname{Soc}(S_n) = A_n$ với $n \ge 5$ theo @cor:alt-normal-sn.

## Nhóm nguyên thủy có nhiều nhất hai

Cho $G$ là một nhóm hoán vị nguyên thủy trên $X$, và cho $M$ và $N$ là hai nhóm con chuẩn tắc tối tiểu khác nhau. Cả hai đều bắc cầu, và chúng giao hoán với nhau. Vậy @thm:prim-centralizer áp dụng được cho chúng.

::: theorem thm:prim-two-minimal (Các nhóm con chuẩn tắc tối tiểu của một nhóm nguyên thủy) {lean="none: không có trong Mathlib"}
Cho $G \le \operatorname{Sym}(X)$ nguyên thủy, cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$, và đặt $C = C_G(N)$. Có đúng một trong các trường hợp sau xảy ra.

1. $C = 1$. Khi đó $N$ không abel, và nó là nhóm con chuẩn tắc tối tiểu duy nhất của $G$.
2. $C = N$. Khi đó $N$ là một nhóm abel sơ cấp chính quy, và nó là nhóm con chuẩn tắc tối tiểu duy nhất của $G$.
3. $C \cap N = 1$ và $C \ne 1$. Khi đó $N$ và $C$ là hai nhóm con chuẩn tắc tối tiểu duy nhất của $G$. Chúng chính quy, không abel và đẳng cấu với nhau, và $C_G(C) = N$.
:::

::: proof
Cho $M \ne N$ là một nhóm con chuẩn tắc tối tiểu khác. Khi đó $M \cap N = 1$, và $M \le C$ theo @lem:sdp-commute. Vậy mọi nhóm con chuẩn tắc tối tiểu khác $N$ nằm trong $C$. Nhóm $C$ chuẩn tắc trong $G$, vì $N$ chuẩn tắc.

Nếu $C = 1$, thì không có nhóm nào khác, và $N$ không abel vì một nhóm $N$ abel nằm trong $C$. Đây là trường hợp 1.

Cho $C \ne 1$. Theo @thm:prim-normal-transitive, cả $N$ và $C$ bắc cầu trên $X$. Theo @thm:prim-centralizer, tâm hóa tử trong $\operatorname{Sym}(X)$ của nhóm bắc cầu $C$ là nửa chính quy, và nó chứa $N$. Vậy $N$ nửa chính quy và bắc cầu, do đó chính quy. Đổi vai trò của $N$ và $C$, ta thấy $C$ chính quy. Vậy $|N| = |C| = |X|$.

Nếu $N$ abel, thì $N \le C$, và so sánh các cấp cho $N = C$. Theo @thm:prim-minimal-normal, nó là abel sơ cấp. Mọi nhóm con chuẩn tắc tối tiểu khác sẽ nằm trong $C = N$ và do đó bằng $N$. Đây là trường hợp 2.

Nếu $N$ không abel, thì $N \cap C = Z(N)$ là một nhóm con đặc trưng của $N$, nên chuẩn tắc trong $G$. Nó khác $N$, và do đó nó là $1$. Các nhóm con ổn định của các điểm trong nhóm chính quy $N$ là tầm thường, nên theo @thm:prim-centralizer, tâm hóa tử của $N$ trong $\operatorname{Sym}(X)$ đẳng cấu với $N$. Nó chứa $C$, và $C$ có cùng cấp $|X| = |N|$. Vậy $C \cong N$. Một nhóm con chuẩn tắc tối tiểu $M$ của $G$ với $M \le C$ là bắc cầu, nên $|M| \ge |X| = |C|$ và $M = C$. Do đó $C$ là một nhóm con chuẩn tắc tối tiểu, và $N$ và $C$ là các nhóm duy nhất như thế. Cuối cùng, $C_G(C)$ chính quy theo cùng lập luận như trên, với $C$ thay cho $N$, và nó chứa $N$. Vậy nó là $N$. Đây là trường hợp 3.
:::

::: example ex:prim-two-minimal (Trường hợp 3: hai nhóm con chuẩn tắc chính quy)
Cho $G = A_5 \times A_5$ tác động lên 60 phần tử của $A_5$ theo $(a, b) \cdot x = axb^{-1}$. Đây là tất cả các phép tịnh tiến của @eq:prim-translations, gộp lại với nhau. Nhóm con ổn định của điểm 1 là nhóm con chéo $D = \{(a, a) : a \in A_5\}$. Tác động là trung thành: nếu $axb^{-1} = x$ với mọi $x$, thì $a = b$ khi lấy $x = 1$, và khi đó $a$ giao hoán với mọi $x$, nên $a = 1$.

$D$ có tối đại không? Cho $D \le H \le G$. Tập $K = \{a : (a, 1) \in H\}$ là một nhóm con của $A_5$. Nó chuẩn tắc, vì $H$ chứa $(c, c)$ và $(c, c)(a, 1)(c, c)^{-1} = (cac^{-1}, 1)$. Theo @thm:alt-a5-simple, $K$ là $1$ hoặc $A_5$. Mỗi $(a, b) \in H$ là $(ab^{-1}, 1)(b, b)$ với $ab^{-1} \in K$. Vậy $H = D$ hoặc $H = G$, và tác động là nguyên thủy.

Hai nhân tử $A_5 \times 1$ và $1 \times A_5$ là các nhóm con chuẩn tắc tối tiểu. Cả hai đều chính quy trên 60 điểm, và mỗi nhóm là tâm hóa tử của nhóm kia, xem @fig:prim-two-minimal.
:::

::: figure fig:prim-two-minimal {fig=a15-prim-two-minimal width=0.95}
60 phần tử của $A_5$ dưới dạng các điểm trong một bảng có 12 hàng và 5 cột, cho một nhóm con cyclic $P$ cấp 5. Trái: mỗi hàng là một lớp kề $xP$, và các phép tịnh tiến phải theo $P$ chuyển các điểm dọc theo các hàng. Phải: trong cùng bảng đó, các tập $Px$ với năm phần tử $x$, mỗi tập có một ký hiệu riêng. Các phép tịnh tiến trái theo $P$ chuyển các điểm của mỗi tập như vậy. Một trong năm tập là cả một hàng.
:::

## Một nhóm con chuẩn tắc tối tiểu abel

Trường hợp 2 có thể mô tả đầy đủ. Các điểm trở thành các vectơ của một không gian trên $\mathbb{F}_p$.

Cho $V$ là một không gian vectơ trên $\mathbb{F}_p$ có số chiều $n \ge 1$. Một *ánh xạ afin* của $V$ là một ánh xạ $v \mapsto Av + b$ với $A \in \mathrm{GL}(V)$ và $b \in V$. Các ánh xạ này tạo thành *nhóm afin* $\mathrm{AGL}(V)$. Đó là nhóm toàn hình của nhóm $V$, vì $\operatorname{Aut}(V) = \mathrm{GL}(V)$. Với $H \le \mathrm{GL}(V)$, ký hiệu $V \rtimes H$ là nhóm các ánh xạ afin có $A \in H$. Nhóm $H$ tác động *bất khả quy* lên $V$ nếu $0$ và $V$ là các không gian con duy nhất $W$ sao cho $AW = W$ với mọi $A \in H$.

::: theorem thm:prim-affine (Nhóm nguyên thủy có một nhóm con chuẩn tắc tối tiểu abel) {lean="none: không có trong Mathlib"}
Cho $G \le \operatorname{Sym}(X)$ nguyên thủy với một nhóm con chuẩn tắc tối tiểu abel $V$, và cho $x_0 \in X$. Khi đó $|X| = |V| = p^n$ với một số nguyên tố $p$. Song ánh $V \to X$, $v \mapsto vx_0$ biến $G$ thành $V \rtimes G_0$, trong đó $V$ tác động bằng các phép tịnh tiến và $G_0$, nhóm con ổn định của $x_0$, là một nhóm con bất khả quy của $\mathrm{GL}(V)$. Ngược lại, với mỗi nhóm con bất khả quy $H$ của $\mathrm{GL}(V)$, nhóm $V \rtimes H$ nguyên thủy trên $V$.
:::

::: proof
Theo @thm:prim-two-minimal, nhóm $V$ là abel sơ cấp và chính quy. Vậy nó là một không gian vectơ trên một $\mathbb{F}_p$ nào đó, và $v \mapsto vx_0$ là một song ánh. Ta viết $V$ theo phép cộng và đặt tên $v$ cho điểm $vx_0$. Phần tử $w \in V$ gửi $vx_0$ tới $(w + v)x_0$, nên nó tác động như phép tịnh tiến theo $w$. Một phần tử $g \in G_0$ gửi $vx_0$ tới $gvx_0 = (gvg^{-1})gx_0 = (gvg^{-1})x_0$. Vậy $g$ tác động lên các tên như phép liên hợp $v \mapsto gvg^{-1}$, là một tự đẳng cấu của $V$ và do đó tuyến tính. Các phần tử khác nhau của $G_0$ là các hoán vị khác nhau, nên $G_0$ trở thành một nhóm con của $\mathrm{GL}(V)$. Vì $V$ bắc cầu, $G = VG_0$ theo @lem:prim-transitive, và $V \cap G_0 = 1$ vì $V$ chính quy. Vậy $G$ gồm các ánh xạ $v \mapsto Av + b$ với $A \in G_0$ và $b \in V$.

Cho $W$ là một không gian con của $V$ sao cho $AW = W$ với mọi $A \in G_0$. Khi đó $G_0$ chuẩn hóa nhóm con $W$, và nhóm abel $V$ cũng vậy. Vậy $W$ chuẩn tắc trong $G = VG_0$. Vì $V$ là một nhóm con chuẩn tắc tối tiểu, $W = 0$ hoặc $W = V$.

Ngược lại, cho $H \le \mathrm{GL}(V)$ bất khả quy và $G = V \rtimes H$. Các phép tịnh tiến làm cho $G$ bắc cầu, và $H$ là nhóm con ổn định của $0$. Cho $H \le M \le G$. Nhóm $W = M \cap V$ là một không gian con, và $H$ chuẩn hóa nó, nên $W = 0$ hoặc $W = V$. Mỗi phần tử của $M$ là một tích $vh$ với $v \in V$ và $h \in H \le M$, nên $v \in W$. Do đó $M = WH$ là $H$ hoặc $G$. Vậy $H$ tối đại, và $G$ nguyên thủy theo @cor:prim-maximal.
:::

::: example ex:prim-affine-plane (Mặt phẳng trên hai phần tử)
Với $V = \mathbb{F}_2^2$, nhóm $\mathrm{GL}_2(2)$ có 6 phần tử, vì nó hoán vị ba vectơ khác không theo mọi cách có thể. Vậy $\mathrm{AGL}(V)$ có $4 \cdot 6 = 24$ phần tử, và nó là nhóm $S_4$ trên bốn vectơ. Các phép tịnh tiến của nó tạo thành $V_4$. Các nhóm con bất khả quy của $\mathrm{GL}_2(2)$ là các nhóm con có cấp 3 và 6. Chúng cho $A_4$ và $S_4$, hai nhóm nguyên thủy bậc 4. Một nhóm con cấp 2 giữ cố định một vectơ khác không, và khi đó $V \rtimes H$ là nhóm $D_4$ của hình vuông, có các khối không tầm thường.
:::

::: corollary cor:prim-solvable (Nhóm nguyên thủy giải được) {lean="none: không có trong Mathlib"}
Bậc của một nhóm hoán vị nguyên thủy giải được là một lũy thừa của một số nguyên tố.
:::

::: proof
Cho $N$ là một nhóm con chuẩn tắc tối tiểu của nhóm nguyên thủy giải được $G$. Theo @thm:prim-minimal-normal, nó là một tích các nhóm đơn đẳng cấu với nhau. Chúng là các nhóm con của $G$, nên chúng giải được (@thm:solv-closure), và một nhóm đơn giải được có cấp nguyên tố (@lem:solv-simple). Vậy $N$ abel, và @thm:prim-affine cho $|X| = p^n$.
:::

Galois đã tìm ra sự kiện này. Theo ngôn ngữ của ông: nếu một phương trình giải được bằng căn thức và nhóm của nó nguyên thủy, thì bậc của phương trình là lũy thừa của một số nguyên tố. Chẳng hạn, $S_4$ tác động bắc cầu lên 6 cặp điểm của $\{1, 2, 3, 4\}$. Nhóm này giải được, và 6 không phải là lũy thừa của một số nguyên tố. Vậy tác động phải không nguyên thủy.

::: check chk:prim-minimal-normal
1. Tìm các nhóm con chuẩn tắc tối tiểu và đế của $D_6$. Có tác động nguyên thủy trung thành nào của $D_6$ không?
2. Cho $T$ là một nhóm đơn không abel. $T \times T \times T$ có bao nhiêu nhóm con chuẩn tắc?
3. Trường hợp nào trong ba trường hợp của @thm:prim-two-minimal áp dụng cho $S_5$ trên năm điểm, cho $S_3$ trên ba điểm, và cho $S_5$ trên mười cặp (tác động này cũng nguyên thủy)?
:::

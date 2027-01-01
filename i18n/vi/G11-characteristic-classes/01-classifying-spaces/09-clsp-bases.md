---
title: "Đa tạp là đáy tốt"
source: content/G11-characteristic-classes/01-classifying-spaces/09-clsp-bases.md
source_hash: "22394a22"
translator: agent
reviewed_by: ""
---

Các Chương 2 đến 5 chứng minh các định lý của chúng cho các đáy tốt, tức là các không gian của @def:clsp-base. Mục này chứng minh rằng mỗi đa tạp trơn là một đáy tốt. Bước chính là một cấu trúc ô trên mỗi tập mở của $\mathbb{R}^N$, được dựng từ các hình lập phương. Cuối mục, ta so sánh các phân thớ liên tục và các phân thớ trơn trên một đa tạp.

## Hình lập phương nhị phân

Với một số nguyên $j$, đặt $s = 2^{-j}$. Một *khoảng nhị phân* cạnh $s$ là một đoạn $[m s, (m + 1) s]$ với $m \in \mathbb{Z}$. Một *hình lập phương nhị phân* cạnh $s$ là một tích $Q = I_1 \times \dots \times I_N$ của các khoảng nhị phân cạnh $s$. Đường kính của nó là $s \sqrt{N}$. Một *mặt mở* của $Q = \prod_i [a_i, a_i + s]$ là một tích $F = F_1 \times \dots \times F_N$ trong đó mỗi thừa số $F_i$ là $\{ a_i \}$, $\{ a_i + s \}$ hoặc khoảng mở $(a_i, a_i + s)$. Số chiều của nó là số khoảng mở trong các thừa số, và bao đóng $\overline{F}$ của nó là một mặt đóng của $Q$. Mỗi điểm của $Q$ nằm trong đúng một mặt mở của $Q$, và mặt mở có số chiều $N$ là phần trong của $Q$. Ta nói rằng $F$, xem như một mặt của một hình lập phương cạnh $s$, có *mức* $s$. Mỗi thừa số của một mặt mức $s$ là một điểm của $s \mathbb{Z}$ hoặc một khoảng mở $(m s, (m + 1) s)$.

::: lemma lem:clsp-dyadic (Các hình lập phương nhị phân và các mặt lồng nhau) {lean="none: Mathlib có Int.floor, nhưng không có phát biểu này"}

1. Cho $Q$ và $Q'$ là các hình lập phương nhị phân cạnh $s \leq t$ có phần trong giao nhau. Khi đó $Q \subseteq Q'$.
2. Cho $F$ và $G$ là các mặt mở mức $s$ và mức $t$ giao nhau. Khi đó $F \subseteq G$ hoặc $G \subseteq F$. Nếu $F \subsetneq G$, thì $s < t$.
:::

::: proof
*Phần 1.* Cho $s \leq t$ là hai lũy thừa của $2$. Mỗi bội của $t$ là một bội của $s$, nên không có bội nào của $t$ nằm hẳn giữa $m s$ và $(m + 1) s$. Vậy $[m s, (m + 1) s]$ nằm trong một khoảng nhị phân cạnh $t$, và nó gặp mỗi khoảng nhị phân cạnh $t$ khác tại nhiều nhất một điểm. Áp dụng điều này cho mỗi tọa độ.

*Phần 2.* Trước hết cho $X$ và $Y$ là các thừa số mức $s$ và mức $t$ với $X \subsetneq Y$. Khi đó $Y$ là một khoảng mở có độ dài $t$. Giả sử $s \geq t$. Nếu $X$ là một điểm, thì nó nằm trong $s \mathbb{Z} \subseteq t \mathbb{Z}$, nên nó không nằm hẳn bên trong $Y$. Nếu $X$ là một khoảng mở, thì độ dài $s \geq t$ của nó buộc $X = Y$. Cả hai trường hợp đều không thể xảy ra, nên $s < t$.

Hai thừa số giao nhau thì lồng nhau. Hai điểm giao nhau thì bằng nhau, một điểm gặp một khoảng mở thì nằm trong khoảng đó, và hai khoảng mở giao nhau thì lồng nhau theo phần 1. Vậy $F_i$ và $G_i$ lồng nhau với mỗi $i$. Nếu $F_i \subsetneq G_i$ tại một chỉ số $i$ và $G_j \subsetneq F_j$ tại một chỉ số $j$, thì $s < t$ và $t < s$. Vậy $F \subseteq G$ hoặc $G \subseteq F$, và $F \subsetneq G$ cho $s < t$.
:::

Bây giờ cố định một tập mở $U \subseteq \mathbb{R}^N$, và gọi $d(Y, Z)$ là khoảng cách giữa hai tập, với $d(Y, \varnothing) = \infty$. Một hình lập phương nhị phân $Q$ cạnh $s$ là *nhỏ* nếu $s \leq 1$ và $s \sqrt{N} \leq d(Q, \mathbb{R}^N \setminus U)$. Một hình lập phương nhỏ nằm trong $U$, vì khoảng cách từ nó đến phần bù là dương. Một hình lập phương nhị phân nằm trong một hình lập phương nhỏ thì cũng nhỏ. Gọi $\mathcal{Q}$ là tập các hình lập phương nhỏ không nằm trong hình lập phương nhỏ nào lớn hơn.

::: lemma lem:clsp-cube-cover (Một phủ bằng các hình lập phương) {lean="none: Mathlib có Metric.infDist, nhưng không có phát biểu này"}

1. Mỗi hình lập phương nhỏ nằm trong một hình lập phương của $\mathcal{Q}$.
2. Các hình lập phương của $\mathcal{Q}$ phủ $U$, và hai hình lập phương khác nhau của $\mathcal{Q}$ có phần trong rời nhau.
3. Mỗi điểm của $U$ có một lân cận chỉ gặp hữu hạn hình lập phương của $\mathcal{Q}$.
:::

::: proof
*Phần 1.* Cho $D$ là một hình lập phương nhỏ. Theo phần 1 của @lem:clsp-dyadic, các hình lập phương nhị phân cạnh nhiều nhất $1$ chứa $D$ tạo thành một xích hữu hạn $D = C_0 \subseteq C_1 \subseteq \dots \subseteq C_m$, với cạnh tăng gấp đôi ở mỗi bước. Nếu $C_l$ nhỏ, thì mỗi $C_i$ với $i \leq l$ cũng nhỏ. Gọi $C_l$ là hình lập phương nhỏ cuối cùng của xích. Một hình lập phương nhỏ chứa $C_l$ thì chứa $D$, nên nó nằm trong xích. Vậy $C_l \in \mathcal{Q}$.

*Phần 2.* Cho $x \in U$ và $\delta = d(x, \mathbb{R}^N \setminus U)$. Chọn $s \leq 1$ với $2 s \sqrt{N} \leq \delta$, và một hình lập phương nhị phân $D$ cạnh $s$ chứa $x$. Mỗi điểm của $D$ cách $x$ nhiều nhất $s \sqrt{N}$, nên $d(D, \mathbb{R}^N \setminus U) \geq \delta - s \sqrt{N} \geq s \sqrt{N}$. Vậy $D$ nhỏ, và phần 1 cho một hình lập phương của $\mathcal{Q}$ chứa $x$. Nếu phần trong của hai hình lập phương của $\mathcal{Q}$ giao nhau, thì theo @lem:clsp-dyadic hình lập phương này nằm trong hình lập phương kia, và chúng bằng nhau theo cách chọn $\mathcal{Q}$.

*Phần 3.* Nếu $U = \mathbb{R}^N$, thì mỗi hình lập phương nhị phân cạnh $1$ là nhỏ, và $\mathcal{Q}$ là tập các hình lập phương đơn vị này. Trong trường hợp còn lại, cho $x \in U$, $\delta = d(x, \mathbb{R}^N \setminus U)$ và $r = \delta / 4$. Cho $Q \in \mathcal{Q}$ gặp hình cầu $B(x, r)$, và gọi $s$ là cạnh của nó. Ta chứng minh rằng $s \geq s_0 = \min(1, 3 r / (4 \sqrt{N}))$. Điều này đúng nếu $s = 1$. Nếu $s < 1$, thì hình lập phương nhị phân $P$ cạnh $2 s$ chứa $Q$ là không nhỏ. Nó chứa một điểm $y$ với $|y - x| < r$, nên $d(P, \mathbb{R}^N \setminus U) \geq \delta - r - 2 s \sqrt{N}$. Vì $P$ không nhỏ, ta có $2 s \sqrt{N} > 3 r - 2 s \sqrt{N}$, tức là $s > 3 r / (4 \sqrt{N})$. Vậy mỗi hình lập phương của $\mathcal{Q}$ gặp $B(x, r)$ có cạnh ít nhất bằng $s_0$, và nó nằm trong hình cầu $B(x, r + \sqrt{N})$. Các hình lập phương này có phần trong rời nhau và mỗi hình có thể tích ít nhất $s_0^N$, nên chỉ có hữu hạn hình lập phương như vậy.
:::

Gọi $\mathcal{F}$ là tập các mặt mở của các hình lập phương của $\mathcal{Q}$. Một *ô* của $U$ là một mặt $F \in \mathcal{F}$ sao cho không có $G \in \mathcal{F}$ nào thỏa mãn $G \subsetneq F$. Nói cách khác, một ô không chứa mặt nào nhỏ hơn của họ này.

::: example ex:clsp-unit-interval (Khoảng mở và nửa mặt phẳng)
Cho $N = 1$ và $U = (0, 1)$. Đoạn $[a, a + s]$ là nhỏ khi $s \leq a$ và $s \leq 1 - a - s$. Các đoạn nhỏ cực đại là $[2^{-j-1}, 2^{-j}]$ và $[1 - 2^{-j}, 1 - 2^{-j-1}]$ với $j \geq 1$. Chẳng hạn $[1/4, 1/2]$ là nhỏ, và đoạn lớn hơn $[0, 1/2]$ chứa $0$. Phủ này tích tụ ở cả hai đầu của $U$. Hai đoạn kề nhau có chung một đầu mút, nên không có mặt nào nằm hẳn bên trong một mặt khác. Các ô là các điểm $2^{-j}$ và $1 - 2^{-j}$ với $j \geq 1$, và các khoảng mở nằm giữa chúng.

Bây giờ cho $N = 2$ và cho $U$ là nửa mặt phẳng trên $y > 0$. Hãy hình dung mặt phẳng với các hình vuông của nó. Các hình vuông đơn vị nằm phía trên đường thẳng $y = 2$ là nhỏ. Giữa các đường thẳng $y = 1$ và $y = 2$, phủ có các hình vuông cạnh $1/2$, giữa $y = 1/2$ và $y = 1$ có các hình vuông cạnh $1/4$, và cứ thế tiến về phía trục. Dọc theo đường thẳng $y = 1$, cạnh đáy $(0, 1/2) \times \{ 1 \}$ của một hình vuông lớn chứa đỉnh $(1/4, 1)$ của hai hình vuông nhỏ. Vậy cạnh này không phải là một ô. Nó tách thành hai ô $(0, 1/4) \times \{ 1 \}$ và $(1/4, 1/2) \times \{ 1 \}$ và ô $\{ (1/4, 1) \}$. Phần trong của các hình vuông là các ô có số chiều $2$.
:::

## Cấu trúc ô

::: proposition prop:clsp-bases (Đa tạp là đáy tốt) {lean="none: Mathlib có các đa tạp trơn và Topology.CWComplex, nhưng không có phát biểu này"}

1. Mỗi tập mở $U \subseteq \mathbb{R}^N$ là một phức CW. Các ô của nó là các ô ở trên, và các ô đóng là các hình lập phương có số chiều nhiều nhất $N$.
2. Mỗi đa tạp trơn không có biên là một đáy tốt.
:::

::: proof
*Bước 1.* Cho $F$ là một mặt mở của $Q \in \mathcal{Q}$, với cạnh $s$. Giả sử một điểm $p \in F$ nằm trong một hình lập phương $Q' \in \mathcal{Q}$ có cạnh $s' < s$. Ta chứng minh rằng mỗi điểm của $F$ nằm trong một hình lập phương của $\mathcal{Q}$ có cạnh nhỏ hơn $s$. Theo phần 1 của @lem:clsp-dyadic, $Q'$ nằm trong một hình lập phương nhị phân $C$ cạnh $s$. Cả $C$ và $Q$ đều chứa $p$. Ở mỗi tọa độ mà $F_i$ là một khoảng mở, $p_i$ nằm bên trong khoảng đó, nên $C_i = \overline{F_i}$. Ở tọa độ mà $F_i$ là một điểm, điểm này là $p_i$, và $p_i \in C_i$. Vậy $\overline{F} \subseteq C$.

Hình lập phương $C$ không nhỏ. Nếu nó nhỏ, thì phần 1 của @lem:clsp-cube-cover cho $M \in \mathcal{Q}$ với $Q' \subseteq C \subseteq M$ và $Q' \neq M$, và điều này mâu thuẫn với phần 2 của bổ đề đó. Bây giờ cho $y \in C \cap U$. Hình lập phương $C$ là hợp của các hình lập phương nhị phân con của nó với mỗi cạnh nhỏ hơn. Vậy chứng minh của phần 2 của bổ đề cho một hình lập phương nhị phân nhỏ $D$ với $y \in D \subseteq C$. Cho $M \in \mathcal{Q}$ chứa $D$. Phần trong của $M$ và của $C$ giao nhau, nên chúng lồng nhau. Nếu $C \subseteq M$, thì $C$ nhỏ, điều này sai. Vậy $M \subsetneq C$, và cạnh của $M$ nhỏ hơn $s$. Vì $F \subseteq Q \subseteq U$ và $F \subseteq C$, điều này đúng với mỗi $y \in F$.

*Bước 2: các ô phủ $U$, và hai ô khác nhau thì rời nhau.* Cho $x \in U$. Theo @lem:clsp-cube-cover, có hữu hạn hình lập phương của $\mathcal{Q}$ chứa $x$, và có ít nhất một hình lập phương như vậy. Chọn một hình lập phương $Q$ trong số đó có cạnh $s$ nhỏ nhất, và gọi $F$ là mặt mở của $Q$ chứa $x$. Giả sử một $G \in \mathcal{F}$ nào đó, là một mặt của $Q' \in \mathcal{Q}$, thỏa mãn $G \subsetneq F$. Theo phần 2 của @lem:clsp-dyadic, cạnh của $Q'$ nhỏ hơn $s$, và $Q'$ chứa các điểm của $G \subseteq F$. Khi đó Bước 1 cho một hình lập phương của $\mathcal{Q}$ có cạnh nhỏ hơn $s$ và chứa $x$, điều này sai. Vậy $F$ là một ô. Nếu hai ô giao nhau, thì chúng lồng nhau theo @lem:clsp-dyadic. Một ô không chứa mặt nào nhỏ hơn, nên hai ô đó bằng nhau.

*Bước 3: bao đóng của một ô là hợp của hữu hạn ô.* Cho $F$ là một ô, một mặt mở của $Q \in \mathcal{Q}$. Mặt đóng $\overline{F}$ là hợp của các mặt mở $G$ của $Q$ nằm trong nó. Cho $y \in G$, và gọi $H$ là ô chứa $y$. Hai mặt $G$ và $H$ giao nhau, nên chúng lồng nhau. Nếu $G \subsetneq H$, thì $H$ chứa một mặt nhỏ hơn của họ, và $H$ không phải là một ô. Vậy $H \subseteq G$, và $G$ là một hợp của các ô. Theo phần 3 của @lem:clsp-cube-cover, tập compact $\overline{F}$ chỉ gặp hữu hạn hình lập phương của $\mathcal{Q}$, và do đó chỉ gặp hữu hạn ô. Một ô $H$ trong $\overline{F} \setminus F$ nằm trong một mặt $G \neq F$ của $\overline{F}$, và $\dim H \leq \dim G < \dim F$.

*Bước 4: cấu trúc CW.* Gọi $X^n$ là hợp của các ô có số chiều nhiều nhất $n$. Mỗi bao đóng $\overline{F}$ của một ô có số chiều $n$ là một hình lập phương đóng có số chiều $n$. Vậy có một phép đồng phôi $\Phi_F \colon D^n \to \overline{F}$ biến $S^{n-1}$ lên $\overline{F} \setminus F$, và tập này nằm trong $X^{n-1}$ theo Bước 3. Mỗi ô đóng nằm trong một hình lập phương của $\mathcal{Q}$, và mỗi hình lập phương có hữu hạn mặt. Vậy các ô đóng tạo thành một họ hữu hạn địa phương gồm các tập đóng. Khi đó một tập $A \subseteq U$ cắt mỗi ô đóng theo một tập đóng là một hợp hữu hạn địa phương của các tập đóng, nên nó đóng. Nói riêng, mỗi $X^n$ là tập đóng, và $X^0$ là rời rạc.

Gọi $\Pi \colon X^{n-1} \sqcup \coprod_F D^n \to X^n$ là ánh xạ bằng phép bao hàm trên $X^{n-1}$ và bằng $\Phi_F$ trên đĩa của $F$. Ánh xạ này liên tục và toàn ánh. Theo Bước 2, nó đơn ánh trên các đĩa mở, và nó biến một điểm $z \in S^{n-1}$ của đĩa của $F$ thành $\Phi_F(z) \in X^{n-1}$. Cho $A \subseteq X^n$ có nghịch ảnh đóng. Khi đó $A \cap \overline{F} = \Phi_F(\Phi_F^{-1}(A))$ là compact với mỗi ô có số chiều $n$, và $A \cap \overline{F}$ là đóng với các ô trong $X^{n-1}$. Vậy $A$ là tập đóng, và $\Pi$ là một ánh xạ thương. Do đó $X^n$ nhận được từ $X^{n-1}$ bằng cách dán các ô $n$ chiều dọc theo các ánh xạ $\Phi_F|_{S^{n-1}}$. Với $U = X^N$ và các tập đóng ở trên, cả ba điều kiện của @def:cw-complex đều thỏa mãn.

*Phần 2.* Cho $M$ là một đa tạp trơn không có biên, có số chiều $n$. Nó là Hausdorff. Cho $(U_\alpha)$ là một phủ mở. @thm:pou-partition-exists cho một phân hoạch đơn vị trơn $(\psi_\alpha)$ phụ thuộc phủ đó. Các tập $\{ \psi_\alpha > 0 \}$ phủ $M$, mỗi tập nằm trong $U_\alpha$, và chúng tạo thành một họ hữu hạn địa phương. Vậy $M$ là paracompact.

Theo @thm:msrd-whitney, $M$ vi phôi với một đa tạp con $S \subseteq \mathbb{R}^N$, $N = 2n + 1$, là một tập con đóng. Theo @thm:tubn-tubular, với $S$ trong đa tạp $\mathbb{R}^N$ và với $W = \mathbb{R}^N$, có một ống $e \colon \nu_S \to \mathbb{R}^N$, một phép vi phôi lên một tập mở $U$ với $e(z, \mathbf{0}) = z$. Đặt $r_t(e(z, v)) = e(z, (1 - t) v)$ với $t \in I$. Các ánh xạ này tạo thành một phép đồng luân giữa các ánh xạ $U \to U$, từ ánh xạ đồng nhất đến một ánh xạ $r_1$ lên $S$, và $r_1$ là ánh xạ đồng nhất trên $S$. Vậy phép bao hàm $S \to U$ là một tương đương đồng luân, với nghịch đảo $r_1$. Theo phần 1, $U$ là một phức CW, nên $M$ tương đương đồng luân với một phức CW. Nếu $M$ rỗng, thì $U$ rỗng. Nếu $n = 0$, thì $U$ là hợp của các khoảng mở rời nhau. Cả hai trường hợp đều không cần thay đổi gì.
:::

Với mỗi $M$ khác rỗng, chứng minh này cho một phức vô hạn, kể cả khi $M$ compact, vì các hình lập phương trở nên nhỏ khi tiến gần đến biên của $U$. Điều này không gây trở ngại: một đáy tốt chỉ cần kiểu đồng luân của một phức CW.

::: example ex:clsp-punctured-plane (Đường tròn và mặt phẳng thủng)
Cho $S = S^1 \subseteq \mathbb{R}^2$. Phân thớ pháp của nó là tập các cặp $(z, t z)$ với $t \in \mathbb{R}$. Ánh xạ $e(z, t z) = e^t z$ là một ống lên $U = \mathbb{R}^2 \setminus \{ \mathbf{0} \}$. Vậy $S^1$ và mặt phẳng thủng tương đương đồng luân, như chứng minh đã nói. Các hình lập phương của $U$ co lại khi tiến về gốc tọa độ, nên $U$ có vô hạn ô. Bản thân đường tròn có cấu trúc nhỏ gồm một điểm và một cung mở. Theo phần 3 của @cor:clsp-homotopy-equivalence và Mục 1.6, mỗi không gian $S^1$ và $U$ có đúng hai phân thớ thực hạng $k$ với mỗi $k \geq 1$, sai khác đẳng cấu. Vậy $[S^1, BO(k)]$ có hai phần tử, theo @thm:clsp-classification.
:::

## Phân thớ trơn

G4 làm việc với các phân thớ trơn trên các đa tạp, còn chương này làm việc với các phân thớ liên tục. Mệnh đề sau so sánh hai loại này. Khi $\mathbb{F} = \mathbb{C}$, một phân thớ phức trơn là một phân thớ trơn có các tầm thường hóa địa phương tuyến tính phức trên các thớ. Gọi $H$ là không gian vectơ thực gồm các ma trận tự liên hợp cỡ $N \times N$ trên $\mathbb{F}$. Phần 1 của @prop:clsp-tautological đồng nhất $\operatorname{Gr}_k(\mathbb{F}^N)$ với tập đóng $\mathcal{P} = \{ P \in H : P^2 = P, \ \operatorname{tr} P = k \}$ gồm các phép chiếu hạng $k$.

::: proposition prop:clsp-smooth (Phân thớ trơn và phân thớ liên tục) {lean="none: Mathlib có các phân thớ vectơ trơn, nhưng không có đa tạp Grassmann cùng với phân thớ tự nhiên của nó"}
Cho $M$ là một đa tạp trơn không có biên.

1. Tập $\mathcal{P}$ là một đa tạp con của $H$, và $\gamma_k(\mathbb{F}^N)$ là một phân thớ trơn trên nó.
2. Nếu $M$ compact, thì mỗi phân thớ trên $M$ đẳng cấu với một phân thớ trơn.
3. Nếu hai phân thớ trơn trên $M$ đẳng cấu, thì có một đẳng cấu trơn giữa chúng.
:::

::: proof
*Phần 1.* Cố định $P_0 \in \mathcal{P}$ với phẳng $Q_0$, và gọi $V$ là không gian các ánh xạ tuyến tính $L \colon Q_0 \to Q_0^\perp$. Với $L \in V$, đặt $A = \iota + L \colon Q_0 \to \mathbb{F}^N$, trong đó $\iota$ là phép bao hàm. Ảnh của $A$ là đồ thị của $L$, một phẳng có số chiều $k$. Vì $L$ lấy giá trị trong $Q_0^\perp$, ta được $A^* A = I + L^* L$, một ánh xạ khả nghịch của $Q_0$. Vậy
$$ j(L) = A (A^* A)^{-1} A^* $$
là phép chiếu lên đồ thị của $L$, và $j \colon V \to H$ là trơn. Gọi $O$ là tập mở gồm các $P \in H$ mà $B(P) = P_0 P \iota \colon Q_0 \to Q_0$ khả nghịch, và đặt $\varphi(P) = (I - P_0) P \iota B(P)^{-1}$ trên $O$. Ánh xạ $O \to V$ này là trơn, theo quy tắc Cramer.

Với $u \in Q_0$ ta có $A^* u = u$, vì $\langle u, v + L v \rangle = \langle u, v \rangle$ với $v \in Q_0$. Ngoài ra $P_0 A = I$ trên $Q_0$. Vậy $B(j(L)) = (I + L^* L)^{-1}$, và $j(L) \in O$. Khi đó $\varphi(j(L)) = (I - P_0) A = L$. Ngược lại, cho $P \in \mathcal{P} \cap O$. Với $u \in Q_0$, đặt $w = B(P) u$. Khi đó $P u = w + \varphi(P) w$. Khi $u$ chạy khắp $Q_0$, vectơ $w$ cũng chạy khắp $Q_0$. Vậy đồ thị của $\varphi(P)$ nằm trong ảnh của $P$, và cả hai có số chiều $k$. Do đó $P = j(\varphi(P))$.

Vậy $\varphi$ biến tập mở $\mathcal{P} \cap O$ của $\mathcal{P}$ đồng phôi lên $V$, với nghịch đảo $j$. Các ánh xạ $\varphi$ với mọi $P_0$ là các bản đồ của $\mathcal{P}$, và các ánh xạ chuyển $\varphi' \circ j$ của chúng là trơn. Trong mỗi bản đồ, phép bao hàm $\mathcal{P} \to H$ là $j$, và $j$ là một phép dìm, vì $\varphi \circ j = \mathrm{id}$. Vậy $\mathcal{P}$ là một đa tạp con nhúng của $H$ (@def:sie-embedded-submanifold), có số chiều $d k (N - k)$ với $d = \dim_{\mathbb{R}} \mathbb{F}$, và nó là một tập con đóng.

Đối với phân thớ, các ánh xạ $(P, v) \mapsto (\varphi(P), B(P)^{-1} P_0 v)$ biến phần của $\gamma_k(\mathbb{F}^N)$ nằm trên $\mathcal{P} \cap O$ song ánh lên $V \times Q_0$. Nghịch đảo là $(L, u) \mapsto (j(L), j(L) u)$, vì $P_0 P u = B(P) u$ với $u \in Q_0$. Các ánh xạ chuyển lại là trơn. Vậy các ánh xạ này là các bản đồ của không gian toàn phần, và các ánh xạ $(P, v) \mapsto (P, B(P)^{-1} P_0 v)$ là các tầm thường hóa địa phương, tuyến tính trên các thớ. Chúng là các phép vi phôi lên $(\mathcal{P} \cap O) \times Q_0$, và $Q_0 \cong \mathbb{F}^k$ qua một cơ sở.

*Phần 2.* Cho $E$ là một phân thớ trên đa tạp compact $M$. Theo @cor:clsp-compact, có một ánh xạ $f \colon M \to \mathcal{P}$ với $E \cong f^* \gamma_k(\mathbb{F}^N)$. Không gian $H$ là một không gian vectơ thực, nên ta có thể xem nó là một $\mathbb{R}^K$ nào đó. Theo phần 1 và @thm:trnv-whitney-approximation, với $A$ rỗng và $\delta = 1$, ánh xạ $f$ đồng luân với một ánh xạ trơn $g \colon M \to \mathcal{P}$. Phân thớ $g^* \gamma_k(\mathbb{F}^N)$ là trơn theo @def:vbd-pullback, và $E \cong g^* \gamma_k(\mathbb{F}^N)$ theo phần 1 của @cor:clsp-homotopy-equivalence.

*Phần 3.* Cho $E$ và $E'$ là các phân thớ trơn trên $M$, và cho $\phi \colon E \to E'$ là một đẳng cấu. Đa tạp $M$ là paracompact và Hausdorff theo @prop:clsp-bases. Vậy $E$ và $E'$ có các mêtric liên tục theo @prop:clsp-metric. Gọi $\lVert T \rVert$ là chuẩn toán tử của $T \colon E_y \to E'_y$. Trong các khung trực chuẩn địa phương, một lát cắt liên tục của $\operatorname{Hom}(E, E')$ là một ma trận liên tục, nên chuẩn của nó là một hàm liên tục. Đặt $\varepsilon(y) = 1 / \lVert \phi(y)^{-1} \rVert$. Nếu $\lVert T - \phi(y) \rVert < \varepsilon(y)$, thì $T = \phi(y)(I + X)$ với $\lVert X \rVert < 1$. Vậy $(I + X) u = 0$ kéo theo $\lvert u \rvert = \lvert X u \rvert < \lvert u \rvert$ khi $u \neq 0$, và $T$ khả nghịch.

Với mỗi $x \in M$, chọn các tầm thường hóa địa phương trơn của $E$ và $E'$ trên cùng một lân cận của $x$. Gọi $\sigma_x$ là ánh xạ phân thớ có ma trận hằng bằng ma trận của $\phi(x)$ trong các tầm thường hóa đó. Gọi $V_x$ là tập các điểm $y$ của lân cận này với $\lVert \sigma_x(y) - \phi(y) \rVert < \varepsilon(y)$, một tập mở chứa $x$. @thm:pou-partition-exists cho một phân hoạch đơn vị trơn $(\rho_x)$ phụ thuộc phủ $(V_x)$. Mỗi $\rho_x \sigma_x$ bằng $0$ bên ngoài giá của $\rho_x$, nên nó mở rộng bằng $0$ thành một ánh xạ phân thớ trơn trên $M$. Tổng $\psi = \sum_x \rho_x \sigma_x$ là hữu hạn địa phương, nên nó là một ánh xạ phân thớ trơn $E \to E'$. Tại mỗi điểm $y$,
$$ \lVert \psi(y) - \phi(y) \rVert \leq \sum_x \rho_x(y) \, \lVert \sigma_x(y) - \phi(y) \rVert < \varepsilon(y) , $$
vì chỉ các điểm $x$ với $y \in V_x$ được tính. Vậy $\psi$ khả nghịch trên mỗi thớ, và nó là một đẳng cấu trơn theo @lem:vbd-fibrewise-iso.
:::

Ta chỉ chứng minh phần 2 cho các đa tạp compact, và chương này không dùng gì hơn. Theo phần 2 và phần 3, với một đa tạp compact, các phân thớ trơn sai khác đẳng cấu trơn là các phân thớ liên tục sai khác đẳng cấu. Vậy @thm:clsp-classification cũng phân loại các phân thớ trơn của G4 trên một đa tạp compact.

::: check chk:clsp-bases

1. Trong @ex:clsp-unit-interval với $U = (0, 1)$, hình lập phương nào của $\mathcal{Q}$ chứa điểm $3/8$? Những ô nào nằm trong hình lập phương này?
2. Với $U = \mathbb{R}^N$, vì sao định nghĩa của hình lập phương nhỏ cần điều kiện $s \leq 1$?
3. Trong nửa mặt phẳng của @ex:clsp-unit-interval, hãy liệt kê các ô nằm trong bao đóng của hình vuông mở $(0, 1/2) \times (1, 3/2)$.
:::

---
title: "Các đường cong không có lỗ hổng"
source: content/G13-schemes/06-separated-and-proper/08-vlc-curves.md
source_hash: "47c349dc"
translator: agent
reviewed_by: ""
---

## Từ một vành địa phương đến một lân cận

Cho $C$ là một đường cong chuẩn tắc bỏ đi một điểm, và cho $X$ là riêng. Một cấu xạ từ đường cong đến $X$ là một điểm chuyển động. Điểm bị thiếu có vành địa phương là một vành định giá rời rạc. Vậy tiêu chuẩn cho một giới hạn ở đó (@fig:vlc-extend).

::: figure fig:vlc-extend {fig=g13-vlc-extend width=0.95}
Một cấu xạ $u$ từ một đường cong $C$ bỏ đi điểm $c$ đến một lược đồ riêng $X$. Tiêu chuẩn định giá cho ảnh của $c$ dưới dạng một phép nâng trên $\operatorname{Spec}\mathcal{O}_{C,c}$. Theo @lem:vlc-spread, phép nâng xác định trên một lân cận $V$ của $c$. Hình vẽ cho thấy các đường cong thực. Nó không cho thấy điểm tổng quát, nơi $u$ và phép nâng trùng nhau.
:::

Tiêu chuẩn chỉ cho một cấu xạ từ $\operatorname{Spec}\mathcal{O}_{C,c}$. Lược đồ này nhỏ hơn mỗi lân cận của $c$. Kiểu hữu hạn là điều kiện cho phép ta đi ra khỏi nó.

::: lemma lem:vlc-spread (Trải rộng từ một vành địa phương) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $C$ và $X$ là các lược đồ trên $S$, trong đó $C$ là nguyên và $X$ có kiểu hữu hạn địa phương trên $S$. Cho $c \in C$, và cho $h : \operatorname{Spec}\mathcal{O}_{C,c} \to X$ là một $S$-cấu xạ. Khi đó có một lân cận mở $V$ của $c$ và một $S$-cấu xạ $v : V \to X$ cho $h$ sau khi lấy hợp thành với $\operatorname{Spec}\mathcal{O}_{C,c} \to V$.
:::

::: proof
Cho $x$ là ảnh của điểm đóng qua $h$, và cho $s$ là ảnh chung của $c$ và $x$ trong $S$. Chọn các lân cận mở afin $\operatorname{Spec} D$ của $s$, $\operatorname{Spec} B$ của $x$ và $\operatorname{Spec} A$ của $c$, hai lân cận sau nằm trên $\operatorname{Spec} D$. Một tập con mở của $\operatorname{Spec}\mathcal{O}_{C,c}$ chứa điểm đóng là cả không gian. Vậy $h$ được cho bởi một đồng cấu $\varphi : B \to \mathcal{O}_{C,c}$ giữa các $D$-đại số. Theo @def:mph-finite-type, ta có thể viết $B = D[b_1, \dots, b_m]$. Vành $A$ là một miền nguyên, và $\mathcal{O}_{C,c}$ là địa phương hóa của nó tại một iđêan nguyên tố $\mathfrak{p}$. Vậy có $a_1, \dots, a_m \in A$ và $g \in A \setminus \mathfrak{p}$ với $\varphi(b_i) = a_i/g$. Khi đó
$$ \varphi(B) \subseteq A_g \subseteq \mathcal{O}_{C,c} . $$ {#eq:vlc-spread}
Đặt $V = \operatorname{Spec} A_g$, và cho $v$ là cấu xạ của $\varphi : B \to A_g$.
:::

## Thác triển qua một điểm bị thiếu

Ở đây một *đường cong chuẩn tắc* trên một trường $k$ là một lược đồ nguyên, chuẩn tắc và tách, có kiểu hữu hạn và có số chiều $1$ trên $k$.

::: theorem thm:vlc-extend (Các cấu xạ từ đường cong chuẩn tắc thác triển được) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $C$ là một đường cong chuẩn tắc trên một trường $k$, cho $U$ là một lược đồ con mở khác rỗng của $C$, và cho $X$ là riêng trên $k$. Khi đó mỗi $k$-cấu xạ $u : U \to X$ thác triển thành đúng một $k$-cấu xạ $C \to X$.
:::

::: proof
*Tính duy nhất.* Tập mở $U$ là trù mật trong $C$, lược đồ $C$ là rút gọn, và $X$ là tách. Vậy phần 1 của @prop:vlc-agree áp dụng được.

*Một phép nâng tại mỗi điểm bị thiếu.* Cho $K$ là trường hàm của $C$, và cho $c \in C \setminus U$. Khi đó $c$ không phải là điểm tổng quát. Vành $O = \mathcal{O}_{C,c}$ là một miền đóng nguyên Noether với trường các thương $K$, và nó không phải là một trường. Theo @prop:mph-dimension, số chiều của nó nhiều nhất là $1$, nên nó là $1$. Theo @thm:dede-dvr, $O$ là một vành định giá rời rạc. Thu hẹp của $u$ trên điểm tổng quát là một cấu xạ $a : \operatorname{Spec} K \to X$. Cùng với $\operatorname{Spec} O \to C \to \operatorname{Spec} k$, nó là một biểu đồ định giá cho $X \to \operatorname{Spec} k$. Cho $h_c : \operatorname{Spec} O \to X$ là phép nâng của biểu đồ này, có được từ @thm:vlc-proper. Theo @lem:vlc-spread, nó thác triển thành một $k$-cấu xạ $v_c : V_c \to X$ trên một lân cận $V_c$ của $c$.

*Phép dán.* Các cấu xạ $u$ và $v_c$ đều cho $a$ tại điểm tổng quát. Mỗi giao $U \cap V_c$ hoặc $V_c \cap V_{c'}$ là một lược đồ nguyên với cùng điểm tổng quát ấy. Theo phần 2 của @prop:vlc-agree, các cấu xạ trùng nhau ở đó. Vậy chúng dán thành một cấu xạ $C \to X$.
:::

Chứng minh không dùng giả thiết $C$ là tách. Với đường thẳng afin có hai gốc, cả hai gốc là các điểm bị thiếu của đường thẳng không có chúng, và cả hai đều nhận một ảnh. Đó là cùng một ảnh. Theo tính duy nhất trong tiêu chuẩn, một cấu xạ đến một lược đồ tách không thể phân biệt hai gốc.

Định lý mở rộng @prop:cdiv-extend. Ở đó $k$ là đóng đại số, đường cong là trơn và tựa xạ ảnh, và đích là xạ ảnh. Chứng minh ở đó chia cho lũy thừa nhỏ nhất của một phần tử đơn trị hóa. Ta đã làm như vậy trong @ex:vlc-projective-space, và bây giờ tiêu chuẩn thay cho các tọa độ.

::: example ex:vlc-extend-fails (Mỗi giả thiết đều cần)
1. *Đích không phải là riêng.* Cấu xạ $1/t$ từ $\mathbb{A}^1_k \setminus \{0\}$ đến $\mathbb{A}^1_k$ không thác triển được lên $\mathbb{A}^1_k$. Khi xem là một cấu xạ đến $\mathbb{P}^1_k$, nó thác triển được, với giá trị $\infty$ tại $0$.
2. *Đường cong không chuẩn tắc.* Cho $2 \ne 0$ trong $k$, và cho $C$ là đường cong $y^2 = x^2(x + 1)$ với điểm nút $o = (0, 0)$. Trên $U = C \setminus \{o\}$, lấy $u = y/x$ như một cấu xạ đến $\mathbb{P}^1_k$. Cấu xạ $n : \mathbb{A}^1_k \to C$, $s \mapsto (s^2 - 1, s(s^2 - 1))$, thỏa mãn $u(n(s)) = s$ với $s \ne \pm 1$. Nếu $u$ thác triển thành $w : C \to \mathbb{P}^1_k$ thì $w \circ n$ là phép bao hàm của $\mathbb{A}^1_k$, theo @prop:vlc-agree. Nhưng $n(1) = n(-1) = o$, mâu thuẫn. Hai nhánh tại điểm nút có hai giới hạn.
3. *Số chiều là $2$.* Cấu xạ $(x : y)$ từ mặt phẳng bỏ đi gốc tọa độ đến $\mathbb{P}^1_k$ không thác triển được (@exr:vlc-plane). Vành địa phương tại gốc tọa độ là chuẩn tắc, nhưng nó không phải là một vành định giá.
:::

## Điểm nguyên và điểm hữu tỉ

Trong chứng minh của định lý, ta chỉ dùng trường $k$ để tìm các vành định giá rời rạc. Các iđêan nguyên tố của một miền Dedekind cũng cho các vành như vậy.

::: proposition prop:vlc-dedekind (Các điểm hữu tỉ là các điểm nguyên) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một [[dedekind-domain|miền Dedekind]] với trường các thương $K$, và cho $X$ là riêng trên $\operatorname{Spec} A$. Khi đó mỗi điểm của $X$ trên $\operatorname{Spec} A$ với giá trị trong $K$ thác triển thành đúng một điểm với giá trị trong $A$:
$$ X(A) = X(K) . $$ {#eq:vlc-dedekind}
:::

::: proof
Nếu $A = K$ thì không có gì phải chứng minh. Cho $A \ne K$ và $C = \operatorname{Spec} A$. Lược đồ $C$ là nguyên. Các vành địa phương của nó tại các iđêan nguyên tố khác không là các vành định giá rời rạc theo @prop:dede-local. Vậy với mỗi điểm đóng, tiêu chuẩn cho một phép nâng, và @lem:vlc-spread với $S = \operatorname{Spec} A$ thác triển phép nâng lên một lân cận. Các lân cận này phủ $C$. Các cấu xạ trùng nhau tại điểm tổng quát, nên chúng dán lại với nhau, và kết quả là duy nhất, tất cả đều theo @prop:vlc-agree.
:::

Với $A = \mathbb{Z}$, điều này nói rằng $X(\mathbb{Z}) = X(\mathbb{Q})$. Vậy mỗi điểm hữu tỉ của một lược đồ riêng trên $\mathbb{Z}$ có một phép rút gọn modulo mọi số nguyên tố $p$, qua $X(\mathbb{Q}) = X(\mathbb{Z}) \to X(\mathbb{F}_p)$. Trong @fig:vlc-reduction ta thấy một điểm hữu tỉ của $\mathbb{P}^1$ như một đường đi qua các thớ. Với $\mathbb{A}^1_{\mathbb{Z}}$, hai tập là $\mathbb{Z}$ và $\mathbb{Q}$. Một số nguyên tố trong mẫu số là một lỗ hổng, nơi đường đi rời khỏi đường thẳng afin.

::: figure fig:vlc-reduction {fig=g13-vlc-reduction width=0.95}
Điểm $(2/3 : 4/5) = (5 : 6)$ của $\mathbb{P}^1(\mathbb{Q})$ trên các số nguyên tố đến $13$. Mỗi cột cho thấy $p + 1$ điểm của $\mathbb{P}^1(\mathbb{F}_p)$, với tọa độ $u = b/a$ của $(a : b)$ và với $\infty$ ở trên cùng. Các điểm được đánh dấu là các phép rút gọn. Đường đi chỉ ở $\infty$ trên $p = 5$. Đường nối giữa các cột chỉ để giúp mắt nhìn, vì $\operatorname{Spec}\mathbb{Z}$ không có điểm nào giữa các số nguyên tố.
:::

## Thêm các điểm bị thiếu

Một lược đồ không riêng có thể là một lược đồ riêng bị thiếu một số điểm. Đường thẳng afin là $\mathbb{P}^1_k$ bỏ đi $\infty$. Một lược đồ con mở của một lược đồ riêng trên $k$ là tách và có kiểu hữu hạn trên $k$. Nagata đã chứng minh rằng không cần gì hơn nữa.

::: theorem thm:vlc-nagata (Phép compact hóa) {lean="none: chứng minh cần định lý compact hóa của Nagata, mà Mathlib không có"}
Cho $S$ là một lược đồ tựa compact và tựa tách, và cho $X \to S$ là tách và có kiểu hữu hạn. Khi đó có một lược đồ $\overline{X}$ riêng trên $S$ và một phép nhúng mở $X \to \overline{X}$ trên $S$.
:::

Đây là **định lý compact hóa Nagata**. Ta không chứng minh nó. Phát biểu là [@stacksproject2026, Tag 0F41]. Trước hết Nagata chứng minh nó cho các đa tạp [@nagata1962b]. Lược đồ $\overline{X}$ không duy nhất: mặt phẳng là một lược đồ con mở của $\mathbb{P}^2_k$ và của $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$. Với các đường cong chuẩn tắc trên $k$, có nhiều nhất một lựa chọn chuẩn tắc, sai khác một đẳng cấu (@exr:vlc-curves-isomorphic).

::: check chk:vlc-curves
1. Thác triển cấu xạ $t \mapsto (t^2 : t^3 : t)$ từ $\mathbb{A}^1_k \setminus \{0\}$ đến $\mathbb{P}^2_k$ qua điểm $0$, và qua điểm $\infty$ trong $\mathbb{P}^1_k$.
2. Cho $C$ là một đường cong chuẩn tắc trên $k$. Chứng tỏ rằng mỗi phần tử của trường hàm của $C$ cho một cấu xạ $C \to \mathbb{P}^1_k$. Cấu xạ nào không đến từ một hàm?
3. Vì sao @lem:vlc-spread cần kiểu hữu hạn? Hãy xét $h = \mathrm{id}$ với $C = \mathbb{A}^1_k$ và $X = \operatorname{Spec} k[t]_{(t)}$.
4. Có đúng là $X(\mathbb{Z}) = X(\mathbb{Q})$ với $X = \operatorname{Spec}\mathbb{Z}[x]/(2x - 1)$ không? Giả thiết nào không đúng?
:::

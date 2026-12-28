---
title: "Các nhóm con á chuẩn tắc"
source: content/A15-finite-group-theory/07-fitting-subgroups/03-gfit-subnormal.md
source_hash: "485cebc9"
translator: agent
reviewed_by: ""
---

Một nhóm con chuẩn tắc của một nhóm con chuẩn tắc không nhất thiết là chuẩn tắc. Trong $D_4$, một phép phản xạ $s$ sinh ra một nhóm $\langle s \rangle$ chuẩn tắc trong $\langle r^2, s \rangle$. Nhóm cấp 4 này chuẩn tắc trong $D_4$, nhưng $\langle s \rangle$ thì không. Dù vậy, những nhóm con như thế tốt hơn nhiều so với các nhóm con bất kỳ. Trong mục này, ta gom lại những gì còn đúng khi điều kiện "chuẩn tắc" được làm yếu đi thành "chuẩn tắc sau vài bước".

## Chuỗi các bước chuẩn tắc

::: definition def:gfit-subnormal (Nhóm con á chuẩn tắc) {lean="none: Mathlib có khái niệm này là Subgroup.IsSubnormal, và liên kết chưa được tạo"}
Một nhóm con $S$ của một nhóm $G$ là một **nhóm con á chuẩn tắc** nếu có một chuỗi hữu hạn
$$
S = S_0 \trianglelefteq S_1 \trianglelefteq \dots \trianglelefteq S_m = G ,
$$ {#eq:gfit-chain}
trong đó mỗi nhóm con chuẩn tắc trong nhóm con tiếp theo.
:::

::: example ex:gfit-d8 (Một phép phản xạ trong $D_8$)
Cho $r$ là phép quay cấp 8 trong $D_8$ và $s$ là một phép phản xạ. Nhóm này có cấp 16. Khi đó
$$
\langle s \rangle \trianglelefteq \langle r^4, s \rangle \trianglelefteq \langle r^2, s \rangle \trianglelefteq D_8
$$ {#eq:gfit-d8}
với các cấp lần lượt là 2, 4, 8 và 16. Mỗi nhóm có chỉ số 2 trong nhóm tiếp theo, nên mỗi bước đều chuẩn tắc. Nhóm đầu tiên không chuẩn tắc trong $D_8$, vì $rsr^{-1} = r^2s$. Nó cần cả ba bước. Chương trình của chương này đi qua 19 nhóm con của $D_8$. Bảy nhóm con trong số đó chuẩn tắc, bốn nhóm con cấp 4 cần hai bước, và tám nhóm con sinh bởi các phép phản xạ cần ba bước, xem @fig:gfit-subnormal.
:::

::: figure fig:gfit-subnormal {fig=a15-gfit-subnormal width=0.85}
Hai hàng dưới cho thấy mười hai nhóm con không chuẩn tắc của $D_8$. Các chuỗi của chúng đi lên tới $D_8$ qua hai bản sao của $D_4$. Mỗi đường nối có nghĩa là nhóm ở dưới chuẩn tắc trong nhóm ở trên.
:::

Điều này đúng với mọi nhóm lũy linh hữu hạn. Nếu $S < G$, thì $S < N_G(S)$ theo @prop:solv-normalizers-grow, và ta có thể đi lên cho đến khi tới $G$. Vậy mỗi nhóm con của một nhóm lũy linh hữu hạn đều á chuẩn tắc. Mệnh đề đảo là @exr:gfit-all-subnormal. Trong $S_3$, nhóm con $\langle (1\ 2) \rangle$ không á chuẩn tắc, vì các nhóm con chuẩn tắc thực sự của $S_3$ chỉ có cấp 1 và 3.

Lập luận cuối này là tổng quát: nếu $S \ne G$ á chuẩn tắc, thì ta có thể bỏ đi các nhóm lặp lại trong @eq:gfit-chain. Vậy $S$ nằm trong nhóm con chuẩn tắc thực sự $S_{m-1}$ của $G$. Ta thường dùng điều này để quy nạp theo $|G|$. Bốn quy tắc nữa suy ra trực tiếp từ định nghĩa. Cho $S$ á chuẩn tắc trong $G$.

- Nếu $S \le H \le G$, thì $S$ á chuẩn tắc trong $H$. Tổng quát hơn, $S \cap H$ á chuẩn tắc trong $H$ với mỗi nhóm con $H$. Lấy giao của chuỗi với $H$.
- Nếu $U$ á chuẩn tắc trong $S$, thì $U$ á chuẩn tắc trong $G$. Nối hai chuỗi lại.
- Nếu $T$ cũng á chuẩn tắc trong $G$, thì $S \cap T$ cũng thế. Nó á chuẩn tắc trong $T$ theo quy tắc thứ nhất, rồi trong $G$ theo quy tắc thứ hai.
- Nếu $N$ chuẩn tắc trong $G$, thì $SN/N$ á chuẩn tắc trong $G/N$. Nghịch ảnh trong $G$ của một nhóm con á chuẩn tắc của $G/N$ là á chuẩn tắc trong $G$.

## Các nhóm con chuẩn tắc tối tiểu

Giao của hai nhóm con á chuẩn tắc thì dễ. Nhóm con mà chúng sinh ra thì khó hơn, vì tích $ST$ của hai nhóm con á chuẩn tắc không nhất thiết là một nhóm con. Chìa khóa là một sự kiện bất ngờ về các nhóm con chuẩn tắc tối tiểu.

::: lemma lem:gfit-minimal-normalizes (Nhóm con chuẩn tắc tối tiểu) {lean="none: không có trong Mathlib"}
Cho $M$ là một nhóm con chuẩn tắc tối tiểu của một nhóm hữu hạn $G$, và cho $S$ là một nhóm con á chuẩn tắc của $G$. Khi đó $M \le N_G(S)$.
:::

::: proof
Ta quy nạp theo $|G|$. Với $S = G$ thì không có gì phải chứng minh. Trong trường hợp còn lại, $S$ nằm trong một nhóm con chuẩn tắc thực sự $N$ của $G$, và $S$ á chuẩn tắc trong $N$. Vì $M \cap N$ chuẩn tắc trong $G$, nó là $1$ hoặc $M$.

*Trường hợp $M \cap N = 1$.* Hai nhóm con chuẩn tắc có giao tầm thường thì giao hoán với nhau (@lem:sdp-commute). Vậy $M$ giao hoán với $N$ và do đó cũng giao hoán với $S$.

*Trường hợp $M \le N$.* Bây giờ $M$ là một nhóm con chuẩn tắc của $N$, nhưng có thể không tối tiểu. Nó chứa một nhóm con chuẩn tắc tối tiểu của $N$, nên giao của nó với đế $\operatorname{Soc}(N)$ khác $1$. [[socle-of-group|Đế]] đặc trưng trong $N$ (@def:prim-socle), nên nó chuẩn tắc trong $G$. Khi đó $M \cap \operatorname{Soc}(N) \ne 1$ chuẩn tắc trong $G$, và nó là $M$ vì $M$ tối tiểu. Vậy $M \le \operatorname{Soc}(N)$. Giả thiết quy nạp đúng với $N$: mỗi nhóm con chuẩn tắc tối tiểu của $N$ chuẩn hóa $S$. Đế là tích của các nhóm con này, nên nó cũng chuẩn hóa $S$, và $M \le N_G(S)$.
:::

Trong $D_8$, nhóm con chuẩn tắc tối tiểu duy nhất là tâm $\langle r^4 \rangle$, và mỗi nhóm con nằm trong tâm đều chuẩn hóa mọi nhóm con. Trong $S_4$, bổ đề nói một điều về $V_4$: nó chuẩn hóa mỗi nhóm con của chính nó. Một nhóm con chuẩn tắc không tối tiểu có thể không có tính chất này. Trong $D_4$, nhóm con $\langle r \rangle$ chuẩn tắc, nhưng $r$ không chuẩn hóa $\langle s \rangle$.

::: theorem thm:gfit-join (Nhóm con sinh bởi các nhóm con á chuẩn tắc) {lean="none: Mathlib có giao của các nhóm con á chuẩn tắc, không có nhóm con mà chúng sinh ra"}
Cho $S$ và $T$ là các nhóm con á chuẩn tắc của một nhóm hữu hạn $G$. Khi đó nhóm con $\langle S, T \rangle$ á chuẩn tắc trong $G$.
:::

::: proof
Ta quy nạp theo $|G|$. Trường hợp $G = 1$ là hiển nhiên. Cho $G \ne 1$, cho $M$ là một nhóm con chuẩn tắc tối tiểu của $G$, và cho $J = \langle S, T \rangle$.

Trong $G/M$, các ảnh của $S$ và $T$ á chuẩn tắc, và chúng sinh ra $JM/M$. Theo giả thiết quy nạp, $JM/M$ á chuẩn tắc trong $G/M$. Vậy $JM$ á chuẩn tắc trong $G$.

Theo @lem:gfit-minimal-normalizes, nhóm $M$ chuẩn hóa $S$ và $T$. Vậy nó chuẩn hóa $J$. Vì $J$ chuẩn hóa chính nó, $J$ chuẩn tắc trong $JM$. Ta thêm bước này vào đầu dưới của chuỗi cho $JM$.
:::

Bằng quy nạp, định lý đúng với một số hữu hạn bất kỳ các nhóm con á chuẩn tắc. Nói chung $\langle S, T \rangle$ lớn hơn tập $ST$. Các phép phản xạ $s$ và $rs$ của $D_8$ sinh ra các nhóm con á chuẩn tắc cấp 2, và chúng cùng nhau sinh ra cả 16 phần tử của $D_8$.

## Định lý Baer

Những phần tử $x$ nào của $G$ nằm trong nhóm con Fitting? Định nghĩa đòi hỏi ta xét bao đóng chuẩn tắc của $x$, một nhóm con có nhiều phần tử sinh. Định lý Baer nói rằng mỗi lần chỉ cần xét hai phần tử sinh.

Nếu $x \in F(G)$, thì mỗi liên hợp $gxg^{-1}$ cũng nằm trong $F(G)$, nên $\langle x, gxg^{-1} \rangle$ lũy linh. Trong $S_3$, các phần tử $(1\ 2)$ và $(2\ 3)$ liên hợp với nhau và sinh ra $S_3$. Vậy $(1\ 2) \notin F(S_3)$, và chỉ một cặp này đã chứng minh điều đó.

::: theorem thm:gfit-baer (Baer) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn và $x \in G$. Khi đó $x \in F(G)$ khi và chỉ khi nhóm $\langle x, gxg^{-1} \rangle$ lũy linh với mỗi $g \in G$.
:::

Chứng minh trước hết chuyển về một số nguyên tố. Sau đó nó xét xem các liên hợp của một phần tử có cấp là lũy thừa của $p$ nằm như thế nào trong các $p$-nhóm con Sylow khác nhau. Nếu chúng không nằm theo cùng một cách trong mọi nhóm con ấy, ta lấy hai nhóm con Sylow gần nhau nhất có thể. Khi đó điều kiện về các cặp cho một nhóm con Sylow thứ ba gần với cả hai nhóm con này hơn.

::: proof
Ta đã thấy rằng điều kiện này là cần. Bây giờ giả sử nó đúng với $x$.

*Bước 1: đưa về một số nguyên tố.* Viết $x = \prod_p x_p$, trong đó $x_p$ là $p$-phần của $x$. Nó là một lũy thừa của $x$ và có cấp là lũy thừa của $p$. Cố định $p$ và cho $K$ là lớp liên hợp của $x_p$. Với $g \in G$, các phần tử $x_p$ và $gx_pg^{-1}$ của nhóm lũy linh $\langle x, gxg^{-1} \rangle$ có cấp là lũy thừa của $p$. Vậy chúng nằm trong $p$-nhóm con Sylow duy nhất của nhóm này và sinh ra một $p$-nhóm. Nếu $a, b \in K$ và $a = hx_ph^{-1}$, thì $h^{-1}\langle a, b \rangle h$ được sinh bởi $x_p$ và một liên hợp của $x_p$. Vậy
$$
\langle a, b \rangle \text{ là một } p\text{-nhóm với mọi } a, b \in K .
$$ {#eq:gfit-pairs}
Ta sẽ chứng minh $K \subseteq O_p(G)$. Nếu điều này đúng với mọi $p$, thì $x$ là tích của các phần tử của các nhóm $O_p(G)$, và $x \in F(G)$ theo @eq:gfit-product. Nếu $x_p = 1$ thì không có gì phải chứng minh, nên cho $x_p \ne 1$.

*Bước 2: hai nhóm con Sylow gần nhau.* Giả sử tập $P \cap K$ là như nhau với mọi $p$-nhóm con Sylow $P$ của $G$. Mỗi phần tử của $K$ nằm trong một $p$-nhóm con Sylow nào đó, và khi đó nó nằm trong tất cả các $p$-nhóm con Sylow. Vậy $K \subseteq O_p(G)$ theo @eq:gfit-core, và chứng minh kết thúc.

Giả sử điều này sai. Trong mọi cặp $p$-nhóm con Sylow $P$, $Q$ với $P \cap K \ne Q \cap K$, ta chọn một cặp sao cho tập $D = P \cap Q \cap K$ lớn nhất có thể. Các nhóm $P$ và $Q$ liên hợp với nhau và $K$ là một lớp liên hợp, nên $P \cap K$ và $Q \cap K$ có cùng cỡ. Vì chúng khác nhau, $D$ là một tập con thực sự của cả hai. Cho $A = \langle D \rangle$. Nếu $D$ rỗng, thì $A = 1$. Vì $A \le P \cap Q$, ta có $A \cap K = D$.

*Bước 3: một phần tử $u \in (P \cap K) \setminus D$ chuẩn hóa $A$.* Nhóm con $A$ của $p$-nhóm $P$ á chuẩn tắc, nên có một chuỗi $A = A_0 \trianglelefteq A_1 \trianglelefteq \dots \trianglelefteq A_m = P$. Ta có $A_0 \cap K = D$ và $A_m \cap K \ne D$. Cho $i \ge 1$ là số nhỏ nhất với $A_i \cap K \ne D$, và lấy $u \in A_i \cap K$ nằm ngoài $D$. Phần tử $u$ chuẩn hóa $A_{i-1}$. Phép liên hợp bởi $u$ biến $K$ thành chính nó, nên $u$ chuẩn hóa tập $A_{i-1} \cap K = D$. Vậy nó chuẩn hóa $A = \langle D \rangle$.

Tương tự, có $v \in (Q \cap K) \setminus D$ chuẩn hóa $A$.

*Bước 4: một nhóm con Sylow thứ ba.* Theo @eq:gfit-pairs, nhóm $\langle u, v \rangle$ là một $p$-nhóm. Nó chuẩn hóa $p$-nhóm $A$, nên $A\langle u, v \rangle$ là một $p$-nhóm. Nhóm này nằm trong một $p$-nhóm con Sylow $R$ của $G$. Tập $R \cap P \cap K$ chứa $D$ và $u$, nên nó lớn hơn $D$. Theo cách chọn $P$ và $Q$, điều này buộc $R \cap K = P \cap K$. Tập $R \cap Q \cap K$ chứa $D$ và $v$, nên ta cũng có $R \cap K = Q \cap K$. Vậy $P \cap K = Q \cap K$, mâu thuẫn.
:::

::: example ex:gfit-baer (Các phần tử cấp 2 trong $S_4$)
Cho $x = (1\ 2)(3\ 4)$. Các liên hợp của nó là ba phần tử khác $1$ của $V_4$, và hai phần tử bất kỳ trong số đó giao hoán với nhau. Vậy $x \in F(S_4)$. Với $x = (1\ 2)$, cặp $(1\ 2)$, $(2\ 3)$ cho thấy $x \notin F(S_4)$. Với $x$ có cấp 2, nhóm $\langle x, gxg^{-1} \rangle$ là nhóm nhị diện, và nó lũy linh khi và chỉ khi cấp của $x \cdot gxg^{-1}$ là một lũy thừa của 2. Vậy với các phép đối hợp, định lý là một phép kiểm tra trên cấp của các tích.
:::

::: check chk:gfit-subnormal
1. Tìm một chuỗi như trong @eq:gfit-chain từ $\langle (1\ 2)(3\ 4) \rangle$ tới $S_4$. Nó cần bao nhiêu bước?
2. Vì sao không có nhóm con cấp 2 nào á chuẩn tắc trong $A_5$?
3. Cho $x = (1\ 2)$ và $y = (2\ 3)$ trong $S_5$. Tìm cấp của $xy$, và dùng @thm:gfit-baer để quyết định $x$ có nằm trong $F(S_5)$ hay không.
:::

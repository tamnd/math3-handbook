---
title: "Mayer-Vietoris và các giới hạn"
source: content/A10-homological-algebra/02-long-exact-sequences/07-lexh-mayer-vietoris.md
source_hash: "ec473c4c"
translator: agent
reviewed_by: ""
---

## Dãy của một hình vuông tích thớ

Cho $f\colon B \to D$ và $g\colon C \to D$ là hai cấu xạ phức, và xét tích thớ $P$ với $p\colon P \to B$ và $q\colon P \to C$ (@def:lim-pullback). Nó được tính ở từng bậc, là hạt nhân của
$$ (f, -g)\colon B \oplus C \to D, \qquad (b, c) \mapsto fb - gc . $$ {#eq:lexh-difference}

::: proposition prop:lexh-mayer-vietoris (Dãy Mayer-Vietoris) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho hình vuông với $p\colon P \to B$, $q\colon P \to C$, $f\colon B \to D$ và $g\colon C \to D$ là một hình vuông tích thớ các phức trong một phạm trù abel, và cho @eq:lexh-difference là toàn cấu.

1. Có một dãy khớp dài
$$ \cdots \to H^i(P) \xrightarrow{(p,\, q)} H^i(B) \oplus H^i(C) \xrightarrow{(f,\, -g)} H^i(D) \xrightarrow{\ \delta\ } H^{i+1}(P) \to \cdots . $$ {#eq:lexh-mayer-vietoris}
Nếu $fb - gc$ là một đối chu trình của $D$, thì $\delta$ gửi lớp của nó đến lớp của $w$ với $pw = db$ và $qw = dc$.
2. Nếu $f$ là toàn cấu và là một tựa đẳng cấu, thì $q\colon P \to C$ cũng vậy.
:::

::: proof
Với phần 1, $0 \to P \to B \oplus C \to D \to 0$ là một dãy khớp ngắn các phức, và $H^i$ là cộng tính. Công thức là @prop:lexh-delta-formula với cấu xạ nâng $(b, c)$.

Với phần 2, cho $c\colon X \to C^i$. Vì $f$ là toàn cấu, $gc = fb$ sau một phủ, và $(b, c)$ phân tích qua $P$. Vậy $q$ là toàn cấu. Một cấu xạ $w$ đến $P$ với $qw = 0$ cũng là một cấu xạ $b$ đến $B$ với $fb = 0$, nên $\ker q \cong \ker f$. Theo dãy khớp dài của $f$, phức $\ker f$ là acyclic. Theo dãy của $q$, $q$ là một tựa đẳng cấu.
:::

Giả thiết đúng khi $f$ hoặc $g$ là toàn cấu. Nó cũng đúng cho hai phức con $A'$ và $A''$ của một phức $K$, với $D = A' + A''$ và $P = A' \cap A''$. Đây là trường hợp đã cho dãy này cái tên của nó. @fig:lexh-square cho thấy hình vuông và dãy dài của nó.

::: figure fig:lexh-square {fig=a10-lexh-square width=0.95}
Trái: một hình vuông tích thớ các phức. Phải: dãy khớp dài của nó. Cấu xạ đến $H^i(D)$ là hiệu của hai cấu xạ của hình vuông, và $\delta$ có màu dẫn đến bậc tiếp theo của $P$.
:::

::: example ex:lexh-circle (Đường tròn từ hai cung)
Cho $K$ là phức xích của tam giác không có mặt. Nó có các đỉnh $v_0, v_1, v_2$, các cạnh $e_{01}, e_{12}, e_{02}$, và $d(e_{jk}) = v_k - v_j$. Cho $A'$ là phức con gồm $e_{01}$, $e_{12}$ và mọi đỉnh, và cho $A''$ là phức con gồm $e_{02}$, $v_0$ và $v_2$. Mỗi phức con là một đường, với đồng điều $\mathbb{Z}$ ở bậc $0$. Ta có $A' + A'' = K$, và $A' \cap A''$ gồm $v_0$ và $v_2$. Vậy dãy là
$$ 0 \to H_1(K) \xrightarrow{\ \delta\ } \mathbb{Z}^2 \to \mathbb{Z} \oplus \mathbb{Z} \to H_0(K) \to 0, \qquad (x, y) \mapsto (x + y,\ x + y) . $$
Hạt nhân của ánh xạ ở giữa được sinh bởi $v_2 - v_0$, nên $H_1(K) \cong \mathbb{Z}$, và $H_0(K) \cong \mathbb{Z}$. Chu trình $z = e_{01} + e_{12} - e_{02}$ là $b - c$ với $b = e_{01} + e_{12}$ trong $A'$ và $c = e_{02}$ trong $A''$. Khi đó $db = dc = v_2 - v_0$, nên $\delta[z] = [v_2 - v_0]$.
:::

## Bện của một hợp thành

Hai đơn cấu phức $A \to B \to C$ có ba thương. Vậy ta có bốn dãy khớp ngắn và bốn dãy khớp dài. Mỗi họ trong sáu họ nhóm xuất hiện trong hai dãy.

::: proposition prop:lexh-triple (Dãy của một bộ ba) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A \to B \to C$ là các đơn cấu phức trong một phạm trù abel.

1. Dãy $0 \to B/A \to C/A \to C/B \to 0$ là khớp. Cấu xạ nối $H^i(C/B) \to H^{i+1}(B/A)$ của nó là hợp thành của cấu xạ nối $H^i(C/B) \to H^{i+1}(B)$ và cấu xạ $H^{i+1}(B) \to H^{i+1}(B/A)$.
2. Các dãy khớp dài của $A \to B$, của $A \to C$, của $B \to C$ và của $B/A \to C/A$ lập thành bện của @fig:lexh-braid, và mọi tam giác và mọi hình vuông trong đó giao hoán.
:::

Chứng minh là @exr:lexh-triple. Mỗi mảnh giao hoán là một lần dùng @prop:lexh-natural, nên không có dấu nào.

::: figure fig:lexh-braid {fig=a10-lexh-braid width=0.95}
Bện của hai đơn cấu $A \to B \to C$. Mỗi kiểu trong bốn kiểu đường là một dãy khớp dài. Mọi nhóm nằm trên hai dãy.
:::

Bện trở lại trong Chương 11 dưới dạng tiên đề bát diện, trong đó các thương trở thành các nón.

## Đối giới hạn lọc

Cho $J$ là một [[filtered-category|phạm trù lọc]] nhỏ (@def:lim-filtered) và cho $j \mapsto C_j$ là một hàm tử từ $J$ đến các phức các môđun trên một vành $R$. Đối giới hạn được lấy ở từng bậc.

::: proposition prop:lexh-filtered (Đối đồng điều và đối giới hạn lọc) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $J$ là một phạm trù lọc nhỏ và $R$ là một vành.

1. Nếu $A_j \to B_j \to C_j$ là một dãy khớp các $R$-môđun với mọi $j$, tự nhiên theo $j$, thì $\operatorname{colim} A_j \to \operatorname{colim} B_j \to \operatorname{colim} C_j$ là khớp.
2. Với một hàm tử $j \mapsto C_j$ đến $\mathsf{Ch}(\mathsf{Mod}_R)$, đồng cấu chính tắc $\operatorname{colim} H^i(C_j) \to H^i(\operatorname{colim} C_j)$ là một đẳng cấu.
3. Với một hàm tử từ $J$ đến các dãy khớp ngắn các phức, đối giới hạn của các dãy khớp dài là dãy khớp dài của đối giới hạn.
:::

Chứng minh là @exr:lexh-filtered.

::: example ex:lexh-telescope (Một đối giới hạn các nhóm cyclic)
Cho $C_j$ là $\mathbb{Z} \xrightarrow{2^j} \mathbb{Z}$ ở các bậc $0$ và $1$ với $j \geq 0$, với cấu xạ $C_j \to C_{j+1}$ là $1$ ở bậc $0$ và $2$ ở bậc $1$. Nhóm $H^1(C_j) = \mathbb{Z}/2^j$ đi vào $\mathbb{Z}/2^{j+1}$ bằng $2$. Ở bậc $1$, đối giới hạn của $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{2} \cdots$ là $\mathbb{Z}[1/2]$, trong đó $x$ trong nhóm thứ $j$ trở thành $x/2^j$. Vậy $\operatorname{colim} C_j$ là phép nhúng $\mathbb{Z} \to \mathbb{Z}[1/2]$. Đối đồng điều của nó ở bậc $1$ là $\mathbb{Z}[1/2]/\mathbb{Z}$, và đây là đối giới hạn của các $\mathbb{Z}/2^j$.
:::

Các giới hạn cư xử khác: đối đồng điều của một giới hạn có thêm một số hạng, mà Chương 4 tính.

::: check chk:lexh-mayer-vietoris
1. Trong @prop:lexh-mayer-vietoris, cho $C = 0$. Ta được dãy khớp dài nào?
2. Trong @ex:lexh-circle, cho $A'$ và $A''$ đổi chỗ cho nhau. Bây giờ $\delta[z]$ là gì?
3. Trong @prop:lexh-triple, cho $H^i(B/A) = 0$ với mọi $i$. Các nhóm nào trong bện đẳng cấu với nhau?
:::

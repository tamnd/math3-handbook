---
title: Các nhóm hình nền và nhóm điểm của chúng
source: content/G2-classical-geometry/04-wallpaper-groups/04-wpg-wallpaper.md
source_hash: "eb42cb8f"
translator: agent
reviewed_by: ""
---

Hoa văn của @fig:wpg-opening lặp lại theo hai hướng độc lập. Nhóm của nó là rời rạc, và các phép tịnh tiến của nó có các vectơ của một lưới vuông. Theo @prop:wpg-point-group-acts, mỗi ma trận của nhóm điểm của nó biến lưới này thành chính nó. Trong mục này ta dùng sự kiện đó để tìm mọi nhóm điểm có thể có.

::: definition def:wpg-wallpaper-group (Nhóm hình nền)
Một **nhóm hình nền** là một nhóm con rời rạc $G$ của $E(2)$ có nhóm con tịnh tiến chứa hai phép tịnh tiến với các vectơ độc lập tuyến tính.
:::

::: lean def:wpg-wallpaper-group
:::

Cho $G$ là một nhóm hình nền. Quỹ đạo của $O$ dưới tác động của $T$ là tập $\Lambda$, nên mỗi hình tròn chỉ chứa hữu hạn vectơ của $\Lambda$. Theo @lem:wpg-discrete-translations, $\Lambda$ là một lưới phẳng, gọi là lưới của $G$. Nhóm của bàn cờ trong @ex:wpg-chessboard là một nhóm hình nền. Một nhóm diềm thì không, vì các vectơ của nó nằm trên một đường thẳng. Các nhóm hữu hạn của @thm:ipl-leonardo cũng không phải là nhóm hình nền.

::: theorem thm:wpg-ten-point-groups (Mười nhóm điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G$ là một nhóm hình nền với lưới $\Lambda$.

1. Nhóm điểm $G_0$ là hữu hạn. Nó là nhóm cyclic $C_n$ hoặc một nhóm nhị diện $D_n$ cấp $2n$, với $n \in \{1, 2, 3, 4, 6\}$.
2. Nếu $G_0$ có một phép quay cấp $3$ hoặc $6$ thì $\Lambda$ là lưới lục giác. Nếu $G_0$ có một phép quay cấp $4$ thì $\Lambda$ là lưới vuông. Nếu $G_0$ có một phép phản xạ thì $\Lambda$ không phải là lưới xiên.
:::

::: proof
Theo @prop:wpg-point-group-acts, $G_0 \subseteq H(\Lambda)$, và theo @thm:wpg-five-lattices, $H(\Lambda)$ là một trong $C_2$, $D_2$, $D_4$ và $D_6$. Vậy $G_0$ là một nhóm con hữu hạn của $O(2)$. Các phần tử của nó là các phép đẳng cự giữ cố định $O$, nên theo @thm:ipl-leonardo nó là nhóm cyclic, sinh bởi một phép quay cấp $n$ nào đó, hoặc là nhóm nhị diện với $n$ phép quay. Một phép quay thuộc $G_0$ giữ nguyên $\Lambda$, nên theo @thm:wpg-crystallographic, $n$ là $1$, $2$, $3$, $4$ hoặc $6$. Điều này chứng minh (1). Với (2), hãy nhìn bảng của @thm:wpg-five-lattices. Chỉ $D_6$ có các phép quay cấp $3$ và $6$, chỉ $D_4$ có một phép quay cấp $4$, và $C_2$ không có phép phản xạ nào.
:::

Mười nhóm $C_1$, $C_2$, $C_3$, $C_4$, $C_6$, $D_1$, $D_2$, $D_3$, $D_4$ và $D_6$ là các [nhóm điểm tinh thể học]{.idx} của mặt phẳng. @fig:wpg-point-groups cho thấy mỗi nhóm như là nhóm đối xứng của một hình hoa thị. Cả mười nhóm đều xuất hiện. Các nhóm sinh bởi $T = \{\tau_{\mathbf{v}} : \mathbf{v} \in \Lambda\}$ và $G_0$, với một lưới $\Lambda$ có kiểu thích hợp, có nhóm điểm $G_0$. Nhưng các nhóm hình nền khác nhau có thể có cùng một nhóm điểm. Các nhóm pm và pg của @sec:wpg-seventeen đều có nhóm điểm $D_1$ và một lưới chữ nhật.

::: figure fig:wpg-point-groups {fig=g2-wpg-point-groups width=1}
Mười nhóm điểm, mỗi nhóm là nhóm của một hình hoa thị gồm các bản sao của một lá cờ. Hàng trên có các nhóm cyclic $C_1$, $C_2$, $C_3$, $C_4$ và $C_6$. Hàng dưới có các nhóm nhị diện $D_1$, $D_2$, $D_3$, $D_4$ và $D_6$.
:::

Các nhóm tạo từ $T$ và $G_0$ theo cách này là các nhóm đơn giản nhất. Với chúng, có một điểm được giữ cố định bởi một phần tử ứng với mỗi ma trận của $G_0$.

::: definition def:wpg-symmorphic (Nhóm symmorphic)
Một nhóm hình nền $G$ là một **nhóm symmorphic** nếu có một điểm $P$ sao cho với mỗi $A$ thuộc $G_0$, có một phần tử của $G$ với phần tuyến tính $A$ giữ cố định $P$.
:::

::: lean def:wpg-symmorphic
:::

::: proposition prop:wpg-symmorphic-split (Các nhóm symmorphic tách được)
Cho $G$ là symmorphic, với điểm $P$ như trong định nghĩa, và cho $G_P$ là nhóm con ổn định của $P$. Khi đó $p$ biến $G_P$ đẳng cấu lên $G_0$, và $G$ là tích nửa trực tiếp $T \rtimes G_P$.
:::

::: proof
Một phép đẳng cự giữ cố định $P$ và có phần tuyến tính $I$ là phép đồng nhất, nên $p$ là đơn ánh trên $G_P$. Theo định nghĩa, nó là toàn ánh lên $G_0$. Cho $g \in G$, và cho $h \in G_P$ có cùng phần tuyến tính. Khi đó $p(gh^{-1}) = I$, nên $gh^{-1} \in T$ và $g \in T G_P$. Ngoài ra $T \cap G_P = \{1\}$, vì một phép tịnh tiến có điểm bất động là phép đồng nhất, và $T$ chuẩn tắc theo @prop:wpg-exact-sequence. Vậy $G = T \rtimes G_P$ theo @def:sdp-semidirect.
:::

::: lean prop:wpg-symmorphic-split
:::

::: example ex:wpg-symmorphic (Symmorphic và không symmorphic)
Nhóm của bàn cờ là symmorphic. Tâm $P$ của một hình vuông được giữ cố định bởi tám phép đối xứng của hình vuông đó, mỗi phép ứng với một ma trận của $D_4$. Bây giờ cho $G$ được sinh bởi $\tau_{(1, 0)}$, $\tau_{(0, 1)}$ và phép đối xứng trượt $g(x, y) = (-x, y + 1/2)$. Nhóm điểm của nó là $D_1 = \{I, S_{\pi/2}\}$, và lưới của nó là $\mathbb{Z}^2$, vì $g^2 = \tau_{(0, 1)}$. Mỗi phần tử có ma trận $S_{\pi/2}$ có dạng $(x, y) \mapsto (-x + m, y + n + 1/2)$ với các số nguyên $m$ và $n$. Nó dời mỗi điểm theo phương thẳng đứng một đoạn $n + 1/2 \ne 0$, nên nó không có điểm bất động. Do đó $G$ không symmorphic.
:::

Nhóm của ví dụ này là pg. Trong @sec:wpg-seventeen ta thấy rằng có đúng bốn trong mười bảy nhóm hình nền không symmorphic: pg, pmg, pgg và p4g.

::: pitfall pit:wpg-symmorphic-mirror
Một nhóm có gương không nhất thiết là symmorphic. Nhóm p4g của @fig:wpg-opening có gương và các phép quay một phần tư vòng, nhưng không gương nào đi qua một tâm của phép quay một phần tư vòng. Vậy không điểm nào được giữ cố định đồng thời bởi một phần tử có ma trận $R_{\pi/2}$ và bởi một phần tử có ma trận phản xạ. Để chứng minh một nhóm là symmorphic, hãy tìm một điểm dùng được cho toàn bộ $G_0$ cùng một lúc.
:::

::: check chk:wpg-wallpaper
1. Nhóm điểm của một nhóm hình nền có thể có $10$ phần tử không?
2. Nhóm điểm của một nhóm hình nền là $C_4$. Lưới của nó thuộc kiểu nào?
3. Cho $G$ được sinh bởi $\tau_{(1, 0)}$, $\tau_{(0, 1)}$ và phép quay nửa vòng $x \mapsto -x$. $G$ có symmorphic không?
:::

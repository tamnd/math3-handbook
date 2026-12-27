---
title: "Đối ngẫu Poincaré"
source: content/G5-algebraic-topology/11-poincare-duality/05-pdual-duality.md
source_hash: "e9afa79a"
translator: agent
reviewed_by: ""
---

Mục này chứng minh định lý đối ngẫu. Với một đa tạp đóng đã định hướng, ánh xạ là $a \mapsto a \frown [M]$. Chứng minh đi qua các tập con mở, vốn không compact, nên nó cần đối đồng điều với giá compact, và điều đó lại cần các giới hạn thuận.

## Giới hạn thuận

Cho $I$ là một [[directed-set|tập định hướng]].

::: definition def:pdual-direct-limit (Giới hạn thuận)
Một **hệ thuận** các nhóm abel trên $I$ là một họ các nhóm $G_i$ và các đồng cấu $f_{ij} \colon G_i \to G_j$ với $i \le j$, sao cho $f_{ii} = \mathrm{id}$ và $f_{jk} f_{ij} = f_{ik}$. Ta gọi $\varinjlim G_i$ là **giới hạn thuận** của hệ đó; nó là thương của $\bigoplus_i G_i$ theo nhóm con sinh bởi các phần tử $a - f_{ij}(a)$. Ta viết $g_i \colon G_i \to \varinjlim G_i$ cho các ánh xạ cảm sinh.
:::

::: lean def:pdual-direct-limit
:::

::: lemma lem:pdual-direct-limit (Giới hạn thuận) {lean="none: thư viện này chưa phát biểu kết quả này"}
1. Mỗi phần tử của $\varinjlim G_i$ có dạng $g_i(a)$ với một $i$ nào đó và $a \in G_i$, và $g_i(a) = 0$ đúng khi $f_{ij}(a) = 0$ với một $j \ge i$ nào đó.
2. Giới hạn thuận của các dãy khớp $A_i \to B_i \to C_i$, với các ánh xạ giao hoán với các $f_{ij}$, là khớp. Giới hạn thuận của các đẳng cấu là một đẳng cấu.
3. Cho $u \colon J \to I$ là một ánh xạ bảo toàn thứ tự giữa các tập định hướng có ảnh đồng cuối: mỗi $i$ nằm dưới một $u(j)$ nào đó. Khi đó ánh xạ cảm sinh $\varinjlim_J G_{u(j)} \to \varinjlim_I G_i$ là một đẳng cấu.
4. Cho $X$ là hợp của các tập mở $U_1 \subseteq U_2 \subseteq \cdots$. Khi đó $\varinjlim H_k(U_m; R) \to H_k(X; R)$ là một đẳng cấu.
:::

::: proof
1. Một phần tử của tổng chỉ dính đến hữu hạn chỉ số. Hãy lấy $j$ ở trên tất cả các chỉ số đó. Mỗi $a \in G_i$ có cùng lớp với $f_{ij}(a)$, nên phần tử đó có lớp của một phần tử của $G_j$. Bây giờ cho $g_i(a) = 0$. Khi đó $a$ là một tổng hữu hạn các phần tử $b - f_{kl}(b)$. Hãy lấy $j$ ở trên $i$ và trên mọi chỉ số trong tổng này, và áp dụng ánh xạ $\sum_m f_{mj}$ cho cả hai vế. Mỗi $b - f_{kl}(b)$ đi tới $f_{kj}(b) - f_{lj} f_{kl}(b) = 0$, nên $f_{ij}(a) = 0$.
2. Cho $g_i(b)$ đi tới $0$. Theo phần 1, ảnh của $b$ trong $C_i$ đi tới $0$ trong một $C_j$ nào đó. Vậy $f_{ij}(b)$ đi tới $0$ trong $C_j$, và nó đến từ $A_j$. Khẳng định thứ hai suy ra từ phần 1 theo cùng cách.
3. Mỗi $a \in G_i$ có lớp của $f_{i, u(j)}(a)$, nên ánh xạ là toàn ánh. Nếu $a \in G_{u(j)}$ đi tới $0$, thì $f_{u(j), i}(a) = 0$ với một $i$ nào đó. Hãy lấy $j' \ge j$ với $u(j') \ge i$. Khi đó $a$ đi tới $0$ trong $G_{u(j')}$.
4. Một xích của $X$ và một xích có biên cho trước, mỗi xích chỉ dùng hữu hạn đơn hình. Ảnh của chúng là compact, nên chúng nằm trong một $U_m$ nào đó, vì các $U_m$ tăng dần. Vậy ánh xạ là toàn ánh, và là đơn ánh theo phần 1.
:::

## Đối đồng điều với giá compact

Cho $M$ là một đa tạp $n$ chiều. Các tập con compact của nó, sắp thứ tự theo bao hàm, lập thành một tập định hướng, vì hợp của hai tập compact là compact. Với $K \subseteq L$, phép nhúng $(M, M \setminus L) \to (M, M \setminus K)$ cho các ánh xạ hạn chế $H^k(M \mid K; R) \to H^k(M \mid L; R)$.

::: definition def:pdual-compact-supports (Đối đồng điều với giá compact) {lean="none: định nghĩa dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Ta gọi **đối đồng điều với giá compact** của $M$ là
$$ H^k_c(M; R) = \varinjlim_K H^k(M \mid K; R) , $$
giới hạn thuận trên các tập compact $K \subseteq M$.
:::

Nếu $M$ compact, thì $M$ là tập compact lớn nhất, và $H^k_c(M; R) = H^k(M; R)$ theo phần 3 của @lem:pdual-direct-limit. Với $M = \mathbb{R}^n$, các hình cầu đóng $\bar{D}_r$ tâm $0$ là đồng cuối. Theo @lem:pdual-convex, $H_\bullet(\mathbb{R}^n \mid \bar{D}_r)$ bằng $\mathbb{Z}$ ở bậc $n$ và bằng $0$ ở các bậc khác, và theo @thm:coh-uct điều tương tự đúng với $H^\bullet(\mathbb{R}^n \mid \bar{D}_r; R)$, với $R$ thay cho $\mathbb{Z}$. Các ánh xạ hạn chế là các đẳng cấu, nên
$$ H^n_c(\mathbb{R}^n; R) \cong R , \qquad H^k_c(\mathbb{R}^n; R) = 0 \quad (k \ne n) . $$ {#eq:pdual-hc-rn}
Vậy $H^\bullet_c$ không phải là một bất biến đồng luân: $\mathbb{R}^n$ và một điểm khác nhau.

Với các tập mở $U \subseteq V$ và một tập compact $K \subseteq U$, phép cắt bỏ cho $H^k(V \mid K; R) \cong H^k(U \mid K; R)$. Nghịch đảo của đẳng cấu này, tiếp theo bởi $g_K$, cảm sinh một ánh xạ mở rộng $H^k_c(U; R) \to H^k_c(V; R)$. Nếu $V$ là hợp của các tập mở $U_1 \subseteq U_2 \subseteq \cdots$, các ánh xạ này cho một đẳng cấu $\varinjlim H^k_c(U_m; R) \cong H^k_c(V; R)$. Thật vậy, mỗi tập compact $K \subseteq V$ nằm trong một $U_m$ nào đó, và phần 1 của @lem:pdual-direct-limit áp dụng được như trong phần 4.

## Ánh xạ đối ngẫu

Cho $M$ được $R$-định hướng, với các lớp $\mu_K \in H_n(M \mid K; R)$ của Mục 11.3. Theo @eq:pdual-cap-relative, $a \mapsto a \frown \mu_K$ ánh xạ $H^k(M \mid K; R)$ vào $H_{n-k}(M; R)$. Với $K \subseteq L$, cho $a'$ là hạn chế của $a$ lên $L$. Lớp $\mu_L$ hạn chế thành $\mu_K$, nên $a' \frown \mu_L = a \frown \mu_K$ theo tính tự nhiên (@prop:pdual-cap-cup) cho ánh xạ đồng nhất $(M, M \setminus L) \to (M, M \setminus K)$.

::: definition def:pdual-duality-map (Ánh xạ đối ngẫu) {lean="none: định nghĩa dùng đối đồng điều với giá compact, mà Mathlib không có"}
Ta gọi **ánh xạ đối ngẫu Poincaré** của một đa tạp được $R$-định hướng $n$ chiều $M$ là đồng cấu
$$ D_M \colon H^k_c(M; R) \to H_{n-k}(M; R) , \qquad D_M(g_K(a)) = a \frown \mu_K . $$ {#eq:pdual-duality-map}
:::

Với một tập mở $U \subseteq M$ với định hướng hạn chế, lớp $\mu_K$ của $U$ đi tới lớp $\mu_K$ của $M$ qua phép cắt bỏ. Vậy tính tự nhiên chứng tỏ rằng $D_M$ hợp với ánh xạ mở rộng bằng $D_U$ tiếp theo bởi phép nhúng.

::: theorem thm:pdual-duality (Đối ngẫu Poincaré) {lean="none: phát biểu dùng đối đồng điều với giá compact, mà Mathlib không có"}
Cho $M$ là một đa tạp được $R$-định hướng $n$ chiều. Khi đó $D_M \colon H^k_c(M; R) \to H_{n-k}(M; R)$ là một đẳng cấu với mỗi $k$.
:::

Chứng minh dựng $M$ từ các mảnh lồi. Nó có bốn bước.

1. *Các tập mở lồi* của $\mathbb{R}^n$, bằng một phép tính trực tiếp.
2. *Các hợp hữu hạn* của các tập mở lồi, bằng quy nạp với @lem:pdual-mv.
3. *Các tập mở của $\mathbb{R}^n$*, như các giới hạn thuận của các hợp hữu hạn.
4. *Mọi đa tạp*, như các hợp của các miền bản đồ, lại với @lem:pdual-mv và các giới hạn thuận.

Phần tiếp theo chứng minh @lem:pdual-mv, và phần sau đó thực hiện bốn bước.

## Bước Mayer-Vietoris

::: lemma lem:pdual-mv (Đối ngẫu và Mayer-Vietoris) {lean="none: phát biểu dùng đối đồng điều với giá compact, mà Mathlib không có"}
Cho $M = U \cup V$ với $U$ và $V$ mở. Có một dãy khớp
$$ \cdots \to H^k_c(U \cap V) \to H^k_c(U) \oplus H^k_c(V) \to H^k_c(M) \to H^{k+1}_c(U \cap V) \to \cdots , $$ {#eq:pdual-hc-mv}
với hệ số trong $R$. Các ánh xạ $D_{U \cap V}$, $(D_U, - D_V)$ và $D_M$ ánh xạ nó vào dãy Mayer-Vietoris của @thm:exc-mayer-vietoris ở các bậc $n - k$, và các hình vuông giao hoán sai khác một dấu. Vậy nếu $D_U$, $D_V$ và $D_{U \cap V}$ là các đẳng cấu ở mọi bậc, thì $D_M$ cũng vậy.
:::

::: proof
1. *Tách các tập compact.* Mỗi điểm của một tập compact $C \subseteq M$ có một lân cận compact nằm trong $U$ hoặc nằm trong $V$, và hữu hạn lân cận như vậy phủ $C$. Cho $K$ là giao của $C$ với hợp của các lân cận nằm trong $U$, và $L$ là tập tương tự cho $V$. Khi đó $C = K \cup L$ với $K \subseteq U$ và $L \subseteq V$ compact. Vậy trên các cặp $(K, L)$ gồm các tập compact $K \subseteq U$ và $L \subseteq V$, các tập $K \cup L$ là đồng cuối trong $M$, và các tập $K \cap L$ là đồng cuối trong $U \cap V$.
2. *Một cặp.* Hãy lấy dãy đối đồng điều của @lem:pdual-relative-mv cho $K$ và $L$ trong $M$, và dùng phép cắt bỏ để thay $H^k(M \mid K \cap L)$, $H^k(M \mid K)$ và $H^k(M \mid L)$ bởi $H^k(U \cap V \mid K \cap L)$, $H^k(U \mid K)$ và $H^k(V \mid L)$. Hãy ánh xạ nó vào dãy đồng điều bằng các tích cap với $\mu_{K \cap L}$, với $(\mu_K, - \mu_L)$ và với $\mu_{K \cup L}$ (@fig:pdual-mv-induction). Hai hình vuông đầu giao hoán theo tính tự nhiên, vì mỗi lớp $\mu$ hạn chế thành các lớp nhỏ hơn. Bước 3 chứng tỏ rằng hình vuông thứ ba giao hoán sai khác dấu $(-1)^{k+1}$.
3. *Các ánh xạ nối.* Cho $\varphi$ là một đối chu trình bậc $k$ triệt tiêu trên các xích trong $M \setminus (K \cup L)$. Cho $\varphi_K$ trùng với $\varphi$ trên các đơn hình cắt $K$ và triệt tiêu trên các đơn hình khác, và cho $\varphi_L = \varphi_K - \varphi$. Khi đó $\varphi_L$ triệt tiêu trên các xích trong $M \setminus L$, và $\delta \varphi_K = \delta \varphi_L$ triệt tiêu trên các xích trong $M \setminus K$ và trong $M \setminus L$. Vậy $\delta [\varphi] = [\delta \varphi_K]$. Hãy chia nhỏ (@prop:exc-small-chains) để biểu diễn $\mu_{K \cup L}$ bởi $z = z_1 + z_2 + z_3$, với $z_1$ trong $U \setminus L$, $z_2$ trong $U \cap V$ và $z_3$ trong $V \setminus K$. Ba tập mở này phủ $M$. Khi đó
$$ \varphi \frown z = x - y , \qquad x = \varphi_K \frown (z_1 + z_2) , \quad y = \varphi_L \frown (z_2 + z_3) , $$
vì $\varphi_K \frown z_3 = 0$ và $\varphi_L \frown z_1 = 0$. Ở đây $x$ là một xích trong $U$ và $y$ là một xích trong $V$, nên $\partial [\varphi \frown z] = [\partial x]$. Xích $\partial(z_1 + z_2) = \partial z - \partial z_3$ nằm trong $M \setminus K$, và $\delta \varphi_K \frown z_1 = 0$, nên @eq:pdual-cap-boundary cho
$$ \partial x = (-1)^{k+1} \, \delta \varphi_K \frown z_2 . $$
Xích $z_2$ nằm trong $U \cap V$, biên của nó nằm ngoài $K \cap L$, và $z - z_2$ nằm trong $M \setminus (K \cap L)$. Vậy $z_2$ biểu diễn $\mu_{K \cap L}$ trong $H_n(U \cap V \mid K \cap L)$, và $\partial D [\varphi] = (-1)^{k+1} D \delta [\varphi]$.
4. *Các giới hạn.* Khi $(K, L)$ lớn dần, các dãy của bước 2 và các tích cap tương thích với nhau. Theo các phần 2 và 3 của @lem:pdual-direct-limit và bước 1, giới hạn của chúng là dãy khớp @eq:pdual-hc-mv, được ánh xạ vào dãy đồng điều. Hãy đổi dấu của $D$ ở các bậc thích hợp để các hình vuông giao hoán, và áp dụng bổ đề năm (@prop:exc-five-lemma).
:::

::: figure fig:pdual-mv-induction {fig=g5-pdual-mv-induction width=0.85}
Bước Mayer-Vietoris. Đa tạp là hợp của các tập mở $U$ và $V$, với các tập compact $K \subseteq U$ và $L \subseteq V$. Lớp cơ bản trên $K \cup L$ tách thành các mảnh trong $U \setminus L$, trong $U \cap V$ và trong $V \setminus K$. Mảnh ở giữa là lớp trên $K \cap L$.
:::

## Chứng minh

::: proof (Chứng minh @thm:pdual-duality)
Hãy cố định định hướng của $M$, và cho mỗi tập con mở định hướng hạn chế.

1. *Các tập mở lồi.* Cho $U \subseteq \mathbb{R}^n$ mở và lồi. Bao lồi của một tập compact $K \subseteq U$ là compact và nằm trong $U$, nên các tập lồi compact $C$ là đồng cuối. Như với @eq:pdual-hc-rn, $H^k(U \mid C; R)$ bằng $0$ với $k \ne n$, và $H^n(U \mid C; R) \cong R$ qua phép đánh giá trên phần tử sinh nguyên $g$. Vì $U$ co rút được, $H_{n-k}(U; R)$ bằng $0$ với $k \ne n$ và bằng $R$ với $k = n$, qua phép tăng. Lớp $\mu_C$ bằng $u \, g$ với một phần tử khả nghịch $u$ của $R$. Nếu $\varphi(g) = 1$, thì $\varepsilon(\varphi \frown \mu_C) = u$ theo @eq:pdual-cap-top. Vậy $D_U$ ánh xạ một phần tử sinh thành một phần tử sinh.
2. *Các hợp hữu hạn.* Cho $U = U_1 \cup \cdots \cup U_m$ với mỗi $U_i$ mở và lồi trong $\mathbb{R}^n$. Hãy dùng quy nạp theo $m$ và @lem:pdual-mv với $U_1 \cup \cdots \cup U_{m-1}$ và $U_m$. Giao của chúng là hợp của $m - 1$ tập mở lồi $U_i \cap U_m$ (@fig:pdual-convex-union).
3. *Các tập mở của $\mathbb{R}^n$.* Một tập mở $U \subseteq \mathbb{R}^n$ là hợp của đếm được các hình cầu mở $B_1, B_2, \ldots$ trong $U$ có tâm và bán kính hữu tỉ. Đặt $W_m = B_1 \cup \cdots \cup B_m$. Khi đó $D_{W_m}$ là một đẳng cấu theo bước 2. Cả $H^k_c$ và $H_{n-k}$ của $U$ đều là các giới hạn thuận trên các $W_m$, và các ánh xạ $D$ giao hoán với các ánh xạ giới hạn. Vậy $D_U$ là một đẳng cấu theo phần 2 của @lem:pdual-direct-limit.
4. *Mọi đa tạp.* Theo @def:ury-manifold, $M$ có một cơ sở đếm được. Các tập cơ sở nằm trong các miền bản đồ phủ $M$, nên $M$ là hợp của đếm được các miền bản đồ $U_1, U_2, \ldots$. Mỗi tập con mở của $U_i$ đồng phôi với một tập mở của $\mathbb{R}^n$, nên bước 3 áp dụng được cho nó. Đặt $W_m = U_1 \cup \cdots \cup U_m$. Theo quy nạp và @lem:pdual-mv với $W_{m-1}$, $U_m$ và $W_{m-1} \cap U_m$, mỗi $D_{W_m}$ là một đẳng cấu. Giới hạn theo $m$, như trong bước 3, hoàn tất chứng minh.
:::

::: figure fig:pdual-convex-union {fig=g5-pdual-convex-union width=0.75}
Bước 2 của chứng minh. Ba tập mở lồi $U_1$, $U_2$, $U_3$ trong mặt phẳng. Giao của $U_1 \cup U_2$ với $U_3$ là hợp của hai tập lồi $U_1 \cap U_3$ và $U_2 \cap U_3$, nên quy nạp áp dụng được cho nó.
:::

## Đa tạp đóng

::: theorem thm:pdual-closed (Đối ngẫu Poincaré cho các đa tạp đóng) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $M$ là một đa tạp đóng được $R$-định hướng $n$ chiều với lớp cơ bản $[M]$. Khi đó
$$ D \colon H^k(M; R) \to H_{n-k}(M; R) , \qquad D(a) = a \frown [M] , $$ {#eq:pdual-closed}
là một đẳng cấu với mỗi $k$. Với $R = \mathbb{Z}/2$, điều này đúng với mọi đa tạp đóng.
:::

::: proof
$M$ là tập compact lớn nhất, nên $H^k_c(M; R) = H^k(M; R)$ và $\mu_M = [M]$. Hãy áp dụng @thm:pdual-duality. Khẳng định cuối suy ra từ @prop:pdual-z2-orientable.
:::

Đây là định lý mà Poincaré đã phát biểu năm 1895. Trên mặt xuyến, $D$ gửi $\alpha$ tới $[b]$, $\beta$ tới $- [a]$ và lớp bậc $2$ tới một điểm, như Mục 11.4 đã tính. Trường hợp không compact cho nhiều hơn. Nếu $M$ liên thông, đã định hướng và không compact, mỗi tập compact $K$ bỏ sót một điểm của $M$, nên $H^0(M \mid K) = 0$. Khi đó $H_n(M) \cong H^0_c(M) = 0$ theo @thm:pdual-duality. @exr:pdual-noncompact chứng minh $H_n(M) = 0$ mà không cần định hướng.

::: check chk:pdual-duality
1. Hãy tìm $H^k_c(\mathbb{R}; \mathbb{Z})$ với mọi $k$, và kiểm tra @thm:pdual-duality cho $M = \mathbb{R}$.
2. Cho $M$ là một đa tạp đóng $3$ chiều định hướng được với $H_1(M) \cong \mathbb{Z}$. Hãy tìm $H^2(M)$ và $H_2(M)$.
3. Vì sao $H^k_c(M) = H^k(M)$ không đúng với $M = \mathbb{R}^n$ và $k = n$?
:::

---
title: "Các đa tạp là những lược đồ"
source: content/G13-schemes/03-schemes-and-gluing/08-schm-varieties.md
source_hash: "0ffe9702"
translator: agent
reviewed_by: ""
---

## Lược đồ trên một trường

Trong mục này $k$ là một trường đóng đại số, như trong G7. Cho cấu trúc của một $k$-lược đồ $Y \to \operatorname{Spec} k$ cũng là cho một đồng cấu $k \to \Gamma(Y, \mathcal{O}_Y)$ (@thm:aff-adjunction). Khi đó mọi vành $\mathcal{O}_Y(U)$ đều là các $k$-đại số. Một cấu xạ là một $k$-cấu xạ khi và chỉ khi phép kéo lùi các hàm là $k$-tuyến tính. Ta nói rằng $Y$ có *kiểu hữu hạn trên* $k$ nếu nó là một hợp hữu hạn của các tập mở afin mà vành của chúng là các $k$-đại số hữu hạn sinh. Khi đó mọi tập mở afin đều có một vành như vậy, theo @lem:schm-communication và phần 3 của @lem:schm-examples. Chương 4 xét các cơ sở khác $k$, và Chương 5 xét kiểu hữu hạn một cách tổng quát.

Một tiền đa tạp của G7 là một không gian với các hàm, và là hợp của hữu hạn tập con mở afin (@def:vspc-prevariety). Nó có thể khả quy, và nó không nhất thiết là tách: đường thẳng có hai gốc là một ví dụ. Một đa tạp afin của G7 là tập các điểm của nó trong $k^n$, và nó cũng có thể khả quy. Lược đồ của nó có một điểm với mỗi tập con đóng bất khả quy (@fig:schm-variety).

::: figure fig:schm-variety {fig=g13-schm-variety width=0.95}
Đường cong $y^2 = x^3 + x^2$ của G7 và lược đồ của nó. Trái: các điểm có tọa độ trong $k$. Phải: lược đồ có cùng các điểm đó làm các điểm đóng, và thêm một điểm $\eta$, có bao đóng là cả đường cong.
:::

Với một $k$-lược đồ $Y$, gọi $Y_0 \subseteq Y$ là tập các điểm đóng, với tôpô của một tập con. Với một tập mở $U \subseteq Y$, đặt $U_0 = U \cap Y_0$.

::: lemma lem:schm-closed-points (Các điểm đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $Y$ là một $k$-lược đồ có kiểu hữu hạn trên $k$.

1. Với $y \in Y$ và một tập mở afin $U$ với $y \in U$, các điều sau tương đương: điểm $y$ đóng trong $Y$; điểm $y$ đóng trong $U$; đồng cấu $k \to \kappa(y)$ là một đẳng cấu. Vậy $Y_0$ là tập $Y(k)$ các $k$-cấu xạ $\operatorname{Spec} k \to Y$.
2. Mỗi giao khác rỗng của một tập con mở và một tập con đóng của $Y$ có một điểm trong $Y_0$. Vậy $U \mapsto U_0$ là một song ánh từ các tập mở của $Y$ đến các tập mở của $Y_0$. Nó bảo toàn hợp, giao và bao hàm.
:::

::: proof
1. Nếu $y$ đóng trong $Y$ thì nó đóng trong $U$. Nếu $y$ đóng trong $U = \operatorname{Spec} A$ thì nó là một iđêan tối đại của $A$, và $\kappa(y) = k$ theo @prop:nlst-residue-fields. Bây giờ cho $k \to \kappa(y)$ là một đẳng cấu, và cho $V = \operatorname{Spec} C$ là một tập mở afin bất kỳ chứa $y$. Với iđêan nguyên tố $\mathfrak{p}$ của $y$ ta có $k \subseteq C/\mathfrak{p} \subseteq \kappa(y) = k$. Vậy $C/\mathfrak{p}$ là một trường, và $y$ đóng trong $V$. Các tập mở afin phủ $Y$, nên $y$ đóng trong $Y$. Theo @prop:schm-points một $k$-cấu xạ $\operatorname{Spec} k \to Y$ là một điểm $y$ cùng với một đồng cấu $k$-tuyến tính $\kappa(y) \to k$. Một đồng cấu như vậy là song ánh, nên nó là nghịch đảo của $k \to \kappa(y)$.
2. Cho $U$ là mở và $Z$ là đóng với $U \cap Z \ne \varnothing$. Chọn một tập mở afin $V \subseteq U$ có giao khác rỗng với $Z$. Tập đóng khác rỗng $Z \cap V$ của $V$ chứa một điểm đóng của $V$, và theo phần 1 điểm này đóng trong $Y$. Nếu $U$ và $U'$ là mở và $U \not\subseteq U'$ thì $U \cap (Y \setminus U')$ có một điểm trong $Y_0$, nên $U_0 \not\subseteq U'_0$. Vậy ánh xạ là đơn ánh. Nó là toàn ánh theo định nghĩa tôpô của $Y_0$.
:::

## Sự tương đương

Một hàm $f \in \mathcal{O}_Y(U)$ có một giá trị $f(y) \in \kappa(y) = k$ tại mỗi $y \in U_0$. Vậy nó cho một hàm $f_0 : U_0 \to k$. Gọi $\mathcal{O}_{Y_0}(U_0)$ là tập tất cả các hàm này.

::: theorem thm:schm-varieties (Các tiền đa tạp là những lược đồ rút gọn) {lean="none: phát biểu so sánh với các tiền đa tạp của G7, một liên hệ được để lại cho một lượt sau"}
Cho $k$ là một trường đóng đại số.

1. Với mọi $k$-lược đồ rút gọn $Y$ có kiểu hữu hạn trên $k$, không gian $Y_0$ với các hàm $f_0$ là một tiền đa tạp. Ánh xạ $\mathcal{O}_Y(U) \to \mathcal{O}_{Y_0}(U_0)$ là một đẳng cấu với mỗi tập mở $U$. Nếu $Y = \operatorname{Spec} A$ thì $Y_0$ là đa tạp afin với vành $A$.
2. Hàm tử $Y \mapsto Y_0$ là một [[equivalence-of-categories|tương đương]] từ phạm trù các $k$-lược đồ rút gọn có kiểu hữu hạn trên $k$, với các $k$-cấu xạ, đến phạm trù các tiền đa tạp trên $k$.
3. Với $Y$ như trong phần 1, $Y$ là nguyên khi và chỉ khi $Y_0$ là bất khả quy.
:::

::: proof
*Các hàm được xác định bởi các giá trị của chúng.* Cho $f \in \mathcal{O}_Y(U)$ với $f_0 = 0$. Tập mở $U_f$ không có điểm nào trong $Y_0$, nên nó là rỗng theo @lem:schm-closed-points. Như trong chứng minh của @prop:schm-integral, $f$ lũy linh trên mỗi tập mở afin, nên $f = 0$, vì $Y$ là rút gọn.

*Phần 1.* Ta kiểm tra các điều kiện của @def:vspc-space. Các phép thu hẹp là rõ ràng, và các hằng số đến từ $k$. Cho $U = \bigcup_i U_i$, và cho $h : U_0 \to k$ là một hàm được cho trên $(U_i)_0$ bởi $f_i \in \mathcal{O}_Y(U_i)$. Khi đó $f_i$ và $f_j$ có cùng các giá trị trên $U_i \cap U_j$, nên chúng bằng nhau ở đó, và chúng dán thành $f \in \mathcal{O}_Y(U)$ với $f_0 = h$. Với $f \in \mathcal{O}_Y(U)$, tập mà trên đó $f_0 \ne 0$ là $(U_f)_0$. Nó là mở, và $1/f \in \mathcal{O}_Y(U_f)$.

Cho $U = \operatorname{Spec} A$ là afin và mở trong $Y$. Khi đó $A$ là một đại số afin rút gọn. Theo phần 3 của @thm:vspc-affine, đa tạp afin của nó có các iđêan tối đại của $A$ làm điểm, với tôpô của $\operatorname{Spec} A$ và cùng các giá trị $f(y)$. Một hàm là chính quy khi và chỉ khi gần mỗi điểm nó là một thương $a/h$ với $h$ khác không ở đó, và điều này đúng với các hàm $f_0$ (@thm:aff-structure-sheaf). Vậy $U_0$ là đa tạp afin này. Hữu hạn tập như vậy phủ $Y_0$, nên nó là một tiền đa tạp.

*Hàm tử.* Cho $g : Y \to Z$ là một $k$-cấu xạ và $y \in Y_0$. Đồng cấu $k$-tuyến tính $\kappa(g(y)) \to \kappa(y) = k$ là đơn ánh, nên $\kappa(g(y)) = k$ và $g(y) \in Z_0$. Với một hàm $f$ gần $g(y)$, giá trị của $g^\flat(f)$ tại $y$ là $f(g(y))$ (@prop:lrs-vanish). Vậy thu hẹp $g_0 : Y_0 \to Z_0$ là một cấu xạ giữa các không gian với các hàm.

*Đầy đủ và trung thành, đích là afin.* Cho $Z = \operatorname{Spec} C$. Theo @thm:aff-adjunction các $k$-cấu xạ $Y \to Z$ là các đồng cấu $k$-đại số $C \to \Gamma(Y, \mathcal{O}_Y)$. Theo @prop:vspc-to-affine các cấu xạ $Y_0 \to Z_0$ là các đồng cấu $k$-đại số $C \to \mathcal{O}_{Y_0}(Y_0)$. Hai vành ở bên phải bằng nhau, và cả hai song ánh đều được cho bởi phép kéo lùi các hàm. Vậy $g \mapsto g_0$ là một song ánh.

*Đầy đủ và trung thành, đích tổng quát.* Cho $Z$ được phủ bởi các tập mở afin $W_j$, và cho $\gamma : Y_0 \to Z_0$ là một cấu xạ. Gọi $V_j \subseteq Y$ là tập mở với $(V_j)_0 = \gamma^{-1}((W_j)_0)$. Các tập $V_j$ phủ $Y$ theo @lem:schm-closed-points. Lược đồ $Y$ là Noether, nên các lược đồ con mở của nó cũng rút gọn và có kiểu hữu hạn. Nếu $g_0 = \gamma$ thì $g^{-1}(W_j) = V_j$, vì cả hai có cùng các điểm đóng. Theo trường hợp afin có đúng một $k$-cấu xạ $g_j : V_j \to W_j$ với $(g_j)_0 = \gamma$ trên $(V_j)_0$. Vậy $g$ là duy nhất, và nó tồn tại nếu các $g_j$ trùng nhau trên các phần giao. Cho $W \subseteq W_i \cap W_j$ là afin và mở. Các nghịch ảnh của $W$ qua $g_i$ và $g_j$ có cùng các điểm đóng trong $V_i \cap V_j$. Vậy chúng bằng nhau ở đó, và $g_i = g_j$ trên chúng theo trường hợp afin. Các tập như vậy phủ $V_i \cap V_j$. Theo @prop:lrs-glue-morphisms các $g_j$ dán thành $g$ với $g_0 = \gamma$.

*Mỗi tiền đa tạp đều xuất hiện.* Cho $P = P_1 \cup \dots \cup P_r$ là một tiền đa tạp với các tập mở afin $P_i$, và đặt $Y_i = \operatorname{Spec} k[P_i]$. Theo phần 1, $(Y_i)_0 = P_i$. Gọi $U_{ij} \subseteq Y_i$ là tập mở với $(U_{ij})_0 = P_i \cap P_j$. Cấu xạ đồng nhất của $P_i \cap P_j$ đến từ đúng một đẳng cấu $\varphi_{ij} : U_{ij} \to U_{ji}$. Điều kiện đối chu trình đúng trên các điểm đóng, nên nó đúng theo @lem:schm-closed-points và tính duy nhất của các cấu xạ. Theo @thm:schm-glue ta được một $k$-lược đồ $Y$. Nó là rút gọn và có kiểu hữu hạn. Các phép bao hàm $P_i \to P$ dán thành một đẳng cấu $Y_0 \to P$. Vậy hàm tử là một tương đương theo @thm:eqv-criterion.

*Phần 3.* Một không gian là bất khả quy nếu nó khác rỗng và hai tập con mở khác rỗng luôn giao nhau. Theo @lem:schm-closed-points điều này đúng với $Y$ khi và chỉ khi nó đúng với $Y_0$. Bây giờ dùng @prop:schm-integral.
:::

Vậy ta không mất gì khi thay một tiền đa tạp bằng lược đồ của nó. Lược đồ có chỗ cho hai điều mà G7 loại trừ: các hàm lũy linh, và các trường không đóng đại số. Các giao cho thấy điều thứ nhất. Trong G7, parabol $y = x^2$ và đường thẳng $y = 0$ gặp nhau tại một điểm. Với tư cách các lược đồ, chúng gặp nhau theo $\operatorname{Spec} k[x]/(x^2)$, và lược đồ này nhớ rằng chúng tiếp xúc nhau. Chương 4 dựng những giao như vậy dưới dạng các tích thớ.

::: pitfall pit:schm-k-structure (Trường phải tác động)
Định lý nói về các $k$-cấu xạ. Phép liên hợp phức cho một đẳng cấu giữa các lược đồ $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{C}$ không phải là một $\mathbb{C}$-cấu xạ, và nó không phải là cấu xạ giữa các đa tạp (@rem:lrs-linear). Hai đa tạp có thể có các lược đồ đẳng cấu mà vẫn không đẳng cấu trên $k$; ta không chứng minh điều này.
:::

::: check chk:schm-varieties
1. Những điểm nào của $\operatorname{Spec} k[x, y]$ không có trong $\mathbb{A}^2$?
2. Cho $Y$ là lược đồ của $\mathbb{P}^1$ trên $k$. Các điểm của nó là gì?
3. Vì sao ta cần $Y$ là rút gọn để $\mathcal{O}_Y(U) \to \mathcal{O}_{Y_0}(U_0)$ là đơn ánh? Hãy cho một ví dụ.
4. Tiền đa tạp nào ứng với $\operatorname{Spec} k[x, y]/(xy)$? Lược đồ của nó có phải là lược đồ nguyên không?
:::

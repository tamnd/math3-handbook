---
title: "Lược đồ chuẩn tắc và phép chuẩn hóa"
source: content/G13-schemes/05-properties-of-morphisms/08-mph-normal.md
source_hash: "c38ff18c"
translator: agent
reviewed_by: ""
---

## Một hàm còn thiếu

Trên đường cong có điểm lùi $y^2 = x^3$ trên một trường $k$, thương $t = y/x$ là một hàm hữu tỉ với $t^2 = x$. Vậy $t$ là nguyên trên vành $k[x, y]/(y^2 - x^3)$. Nhưng $t$ không nằm trong vành này, tức là $k[t^2, t^3]$. Điều tương tự xảy ra trong lý thuyết số: số $\varphi = (1 + \sqrt{5})/2$ thỏa mãn $\varphi^2 = \varphi + 1$, và nó là một thương của các phần tử của $\mathbb{Z}[\sqrt{5}]$, nhưng không phải là một phần tử của vành đó. Một miền nguyên $A$ là [[integrally-closed-domain|đóng nguyên]] nếu mỗi phần tử của trường các thương của nó mà nguyên trên $A$ thì nằm trong $A$ (@def:intx-normal).

::: definition def:mph-normal (Lược đồ chuẩn tắc)
Một lược đồ $X$ là một **lược đồ chuẩn tắc** nếu vành địa phương $\mathcal{O}_{X,x}$ là một miền đóng nguyên với mỗi $x \in X$.
:::

::: lean def:mph-normal
:::

::: proposition prop:mph-normal-affine (Lược đồ chuẩn tắc trên các mảnh afin) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. Lược đồ $\operatorname{Spec} A$ của một miền nguyên $A$ là chuẩn tắc khi và chỉ khi $A$ là đóng nguyên.
2. Một lược đồ nguyên $X$ là chuẩn tắc khi và chỉ khi $\mathcal{O}_X(U)$ là đóng nguyên với mọi phần tử $U$ của một phủ gồm các tập mở afin khác rỗng. Khi đó $\mathcal{O}_X(U)$ là đóng nguyên với mỗi tập mở khác rỗng $U$.
:::

::: proof
Phần 1 là phần 2 của @prop:intx-normal-local, vì các vành địa phương là các $A_{\mathfrak{p}}$. Câu thứ nhất của phần 2 được suy ra, vì các vành $\mathcal{O}_X(U)$ là các miền nguyên. Với câu cuối, cho $U$ là một tập mở khác rỗng, và cho $c \in K(X)$ là nguyên trên $\mathcal{O}_X(U)$. Với mỗi tập mở afin $U' \subseteq U$ mà $U' \ne \varnothing$, phần tử $c$ là nguyên trên $\mathcal{O}_X(U')$, nên nó nằm trong $\mathcal{O}_X(U')$. Các hàm này khớp nhau trong $K(X)$, nên chúng dán thành một hàm trên $U$.
:::

Một miền phân tích duy nhất là đóng nguyên (@prop:intx-ufd-normal). Vậy $\operatorname{Spec}\mathbb{Z}$, $\mathbb{A}^n_k$, $\mathbb{A}^n_{\mathbb{Z}}$, $\mathbb{P}^n_k$ và $\mathbb{P}^n_{\mathbb{Z}}$ là chuẩn tắc. Một hợp rời của các lược đồ chuẩn tắc là chuẩn tắc, nên một lược đồ chuẩn tắc không nhất thiết bất khả quy. Với $k[x, y]/(y^2 - g(x))$ có một tiêu chuẩn dựa vào các nhân tử bình phương của $g$ (@exr:mph-normal-double-cover).

## Phép chuẩn hóa

Ta muốn thêm vào các hàm còn thiếu. Trên một tập mở afin ta lấy bao đóng nguyên. Các mảnh có khớp với nhau không, và vành mới lớn đến đâu?

Ta bắt đầu với câu hỏi thứ hai. Định lý về các bao đóng nguyên hữu hạn, @thm:intx-finite-closure, đòi hỏi một mở rộng tách được, và trên một trường không hoàn chỉnh điều này có thể không đúng. Với các vành đa thức, có một cách để tránh khó khăn này.

::: lemma lem:mph-finite-closure (Bao đóng hữu hạn của một vành đa thức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ là một trường, $P = k[y_1, \dots, y_d]$ là một vành đa thức với trường các thương $F$, và $L$ là một mở rộng hữu hạn của $F$. Bao đóng nguyên của $P$ trong $L$ là một $P$-môđun hữu hạn.
:::

::: proof
Nếu $k$ có đặc số $0$ thì $L$ là tách được trên $F$. Vành $P$ là Noether và đóng nguyên, nên @thm:intx-finite-closure cho khẳng định. Cho $k$ có đặc số $p > 0$, và cho $\Omega$ là một bao đóng đại số của $L$. Viết $L = F(a_1, \dots, a_r)$.

*Một cơ sở lớn hơn.* Dùng @prop:sepn-inseparable-form nhiều lần, ta thấy đa thức tối tiểu của $a_i$ trên $F$ có dạng $g_i(z^q)$. Ở đây $g_i \in F[z]$ là tách được và $q$ là một lũy thừa của $p$. Ta có thể lấy cùng một $q$ cho mọi $i$, nếu ta chỉ đòi hỏi $a_i$ là một nghiệm của $g_i(z^q)$. Để chuyển từ $q'$ sang một lũy thừa lớn hơn $q$, hãy thay các hệ số của $g_i$ bằng các lũy thừa của chúng với số mũ $q/q'$. Đa thức mới có các nghiệm là các lũy thừa của các nghiệm cũ, và chúng vẫn khác nhau. Các hệ số của các $g_i$ là các thương của các đa thức trong $P$. Gọi $k' \subseteq \Omega$ là mở rộng của $k$ sinh bởi các căn bậc $q$ của hữu hạn phần tử của $k$ xuất hiện trong các đa thức này. Nó hữu hạn trên $k$. Cho
$$ P' = k'[y_1^{1/q}, \dots, y_d^{1/q}] \subseteq \Omega , $$ {#eq:mph-purely-inseparable}
và cho $E$ là trường các thương của nó. Các phần tử $y_i^{1/q}$ độc lập đại số, nên $P'$ là một vành đa thức trên $k'$. Nó là một $P$-môđun hữu hạn: nó được sinh bởi các tích của một cơ sở của $k'$ trên $k$ với các đơn thức theo các $y_i^{1/q}$ có số mũ nhỏ hơn $q$.

*Tách được trên cơ sở lớn hơn.* Mỗi hệ số của $g_i$ là một lũy thừa bậc $q$ trong $E$. Vậy $g_i(z^q) = h_i(z)^q$ với $h_i \in E[z]$ có cùng bậc với $g_i$. Các lũy thừa bậc $q$ của các nghiệm của $h_i$ là các nghiệm của $g_i$, và các nghiệm này khác nhau. Vậy số nghiệm khác nhau của $h_i$ bằng bậc của nó, và nó là tách được. Vì $h_i(a_i) = 0$ nên trường $L' = E(a_1, \dots, a_r)$ là một mở rộng tách được hữu hạn của $E$.

*Kết luận.* Vành $P'$ là Noether và đóng nguyên. Theo @thm:intx-finite-closure, bao đóng nguyên $C'$ của $P'$ trong $L'$ là một $P'$-môđun hữu hạn, nên nó là một $P$-môđun hữu hạn. Bao đóng nguyên của $P$ trong $L$ là một $P$-môđun con của $C'$. Vành $P$ là Noether, nên môđun con này là hữu hạn sinh.
:::

::: theorem thm:mph-normalization (Phép chuẩn hóa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ nguyên với trường hàm $K$, và cho $L$ là một trường mở rộng đại số của $K$.

1. Có một lược đồ nguyên $X'$ với trường hàm $L$ và một cấu xạ nguyên $\nu : X' \to X$ với tính chất sau. Với mỗi tập mở afin khác rỗng $U$ của $X$, lược đồ $\nu^{-1}(U)$ là phổ của bao đóng nguyên của $\mathcal{O}_X(U)$ trong $L$. Lược đồ $X'$ là chuẩn tắc, và $\nu$ là toàn ánh.
2. Cho $T$ là một lược đồ nguyên chuẩn tắc, $g : T \to X$ là một cấu xạ với ảnh trù mật, và $\sigma : L \to K(T)$ là một đồng cấu trên $K$. Có đúng một cấu xạ $h : T \to X'$ với $\nu \circ h = g$ cho $\sigma$ trên các trường hàm.
3. Cho $X$ có kiểu hữu hạn trên một trường $k$, và cho $L$ hữu hạn trên $K$. Khi đó $\nu$ là một cấu xạ hữu hạn.
4. Cho $X = \operatorname{Spec} R$ với một thứ tự $R$ trong một trường số $K$. Đây là một vành con của $K$ mà là một $\mathbb{Z}$-môđun hữu hạn và có $K$ là trường các thương. Cho $L$ hữu hạn trên $K$. Khi đó $X' = \operatorname{Spec}\mathcal{O}_L$ với vành các số nguyên $\mathcal{O}_L$ của $L$, và $\nu$ là hữu hạn.
:::

::: proof
1. Với một tập mở afin khác rỗng $U = \operatorname{Spec} A$, gọi $A'$ là bao đóng nguyên của $A$ trong $L$, và cho $X'_U = \operatorname{Spec} A'$, với cấu xạ $\nu_U$ đến $U$. Theo @lem:intx-denominators trường các thương của $A'$ là $L$. Một phần tử của $L$ nguyên trên $A'$ thì nguyên trên $A$, nên $A'$ là đóng nguyên. Với một phần tử khác không $a \in A$, bao đóng nguyên của $A_a$ trong $L$ là $A'_a$, theo phần 1 của @prop:intx-normal-local. Vậy $\nu_U^{-1}(U_a) = X'_{U_a}$.

   Cho $U$ và $V$ là các tập mở afin khác rỗng. Theo phần 3 của @prop:schm-basis, $U \cap V$ được phủ bởi các tập mở khác rỗng $W$ là tập mở cơ bản của cả hai. Trên $W$, cả $X'_U$ và $X'_V$ là phổ của cùng một vành con của $L$, bao đóng nguyên của $\mathcal{O}_X(W)$. Ánh xạ đồng nhất của vành này cho một đẳng cấu trên $W$. Các đẳng cấu này khớp nhau trên các tập nhỏ hơn, nên chúng dán thành một đẳng cấu trên $U \cap V$. Điều kiện đối chu trình đúng, vì mọi ánh xạ đều là ánh xạ đồng nhất của các vành con của $L$. Theo @thm:schm-glue ta được một lược đồ $X'$ và một cấu xạ $\nu$ với $\nu^{-1}(U) = X'_U$.

   Cấu xạ $\nu$ là nguyên. Nó là toàn ánh theo @thm:intx-lying-over, vì $A \subseteq A'$. Lược đồ $X'$ có một phủ gồm các lược đồ nguyên với cùng một điểm tổng quát $\operatorname{Spec} L$. Vậy nó là bất khả quy và rút gọn, và nó là nguyên theo @prop:schm-integral. Nó là chuẩn tắc theo @prop:mph-normal-affine.
2. *Các lược đồ afin.* Cho $T = \operatorname{Spec} C$ và $X = \operatorname{Spec} A$. Ảnh của $g$ là trù mật, nên $A \to C$ là đơn ánh, và điểm tổng quát đi đến điểm tổng quát. Với $b \in A'$, phần tử $\sigma(b) \in K(T)$ là nguyên trên $A$, do đó nguyên trên $C$. Miền nguyên $C$ là đóng nguyên, nên $\sigma(b) \in C$. Vậy $\sigma$ thu hẹp thành một đồng cấu $A' \to C$ trên $A$, và điều này cho $h$. Đó là cấu xạ duy nhất, vì $C \to K(T)$ là đơn ánh.

   *Trường hợp tổng quát.* Phủ $T$ bằng các tập mở afin khác rỗng có ảnh nằm trong các tập mở afin của $X$. Theo tính duy nhất, các cấu xạ $h$ trên các mảnh này khớp nhau trên các phần chung, và chúng dán lại.
3. Cho $U = \operatorname{Spec} A$ là một tập mở afin khác rỗng. Theo @prop:nlst-finite-field-normalization, $A$ là hữu hạn trên một vành đa thức $P = k[y_1, \dots, y_d]$. Vậy $K$ và $L$ là các mở rộng hữu hạn của trường các thương của $P$. Bao đóng nguyên $A'$ của $A$ trong $L$ là bao đóng nguyên của $P$ trong $L$ (@prop:intx-tower). Nó là một $P$-môđun hữu hạn theo @lem:mph-finite-closure, nên nó là một $A$-môđun hữu hạn.
4. Thứ tự $R$ là một $\mathbb{Z}$-môđun hữu hạn với trường các thương $K$. Vậy bao đóng nguyên của nó trong $L$ là bao đóng nguyên của $\mathbb{Z}$, tức là $\mathcal{O}_L$. Mở rộng $L/\mathbb{Q}$ là tách được, nên $\mathcal{O}_L$ là một $\mathbb{Z}$-môđun hữu hạn theo @thm:intx-finite-closure, và do đó là một $R$-môđun hữu hạn.
:::

Lược đồ $X'$, cùng với $\nu$, là *phép chuẩn hóa của $X$ trong $L$*. Với $L = K$, nó là **phép chuẩn hóa của một lược đồ nguyên** $X$. Trong trường hợp này phần 2 nói rằng: mỗi cấu xạ với ảnh trù mật từ một lược đồ nguyên chuẩn tắc đến $X$ phân tích qua phép chuẩn hóa theo đúng một cách. Trong G7, đây là @thm:vspc-normalization cho các đa tạp.

Phép chuẩn hóa là hữu hạn trong nhiều trường hợp hơn. Với mỗi lược đồ nguyên $X$ kiểu hữu hạn trên $\mathbb{Z}$, phép chuẩn hóa là một cấu xạ hữu hạn, theo lý thuyết các vành Nagata [@stacksproject2026, Tags 0335 and 035S]. Ta không chứng minh điều này. Với một lược đồ nguyên Noether tùy ý, $\nu$ là nguyên, nhưng nó không nhất thiết hữu hạn. Một ví dụ là vành $R$ trong [@stacksproject2026, Tag 09E1].

## Ba phép chuẩn hóa

Hai ví dụ tiếp theo tính các phép chuẩn hóa của @fig:mph-normalization.

::: figure fig:mph-normalization {fig=g13-mph-normalization width=0.95}
Ba phép chuẩn hóa. Trái: đường thẳng đi đến đường cong có điểm lùi, một điểm trên điểm kỳ dị. Giữa: đường thẳng đi đến đường cong có điểm nút, hai điểm trên điểm kỳ dị. Phải: $\operatorname{Spec}\mathbb{Z}[\varphi]$ đi đến $\operatorname{Spec}\mathbb{Z}[\sqrt{5}]$, với các trường thặng dư trên $2$, $3$, $5$ và $7$. Trên điểm kép tại $2$ có một điểm, và trường thặng dư của nó có $4$ phần tử.
:::

::: example ex:mph-cusp-node (Điểm lùi và điểm nút)
1. *Điểm lùi.* Vành $A = k[x, y]/(y^2 - x^3) \cong k[t^2, t^3]$ có trường các thương $k(t)$, với $t = y/x$. Bao đóng nguyên chứa $t$, và $k[t]$ là đóng nguyên. Vậy $A' = k[t]$, và phép chuẩn hóa là $\mathbb{A}^1_k \to \operatorname{Spec} A$, $t \mapsto (t^2, t^3)$. Thớ trên gốc tọa độ là $\operatorname{Spec} k[t]/(t^2, t^3)$, một điểm kép. Cấu xạ này là song ánh, hữu hạn, và không phải là một đẳng cấu (@exr:mph-bijective).
2. *Điểm nút.* Cho $2 \ne 0$ trong $k$ và $A = k[x, y]/(y^2 - x^2(x + 1))$. Với $t = y/x$ ta có $t^2 = x + 1$. Vậy $x = t^2 - 1$ và $y = t^3 - t$ nằm trong $k[t]$, và $A' = k[t]$. Thớ trên gốc tọa độ được cho bởi $t^2 - 1 = 0$. Nó gồm hai điểm $t = 1$ và $t = -1$, là các hệ số góc của hai nhánh.
:::

::: example ex:mph-normal-root-five (Hai điểm kép trên các số nguyên)
Cho $R = \mathbb{Z}[\sqrt{5}]$. Theo @prop:intx-quadratic bao đóng nguyên là $\mathcal{O} = \mathbb{Z}[\varphi]$ với $\varphi = (1 + \sqrt{5})/2$. Vì $2\varphi = 1 + \sqrt{5}$ nên ta có $2\mathcal{O} \subseteq R$. Vậy $R[1/2] = \mathcal{O}[1/2]$, và $\nu$ là một đẳng cấu ở ngoài số nguyên tố $2$. Nói riêng, điểm kép của $\operatorname{Spec} R$ trên $5$ trong @ex:mph-root-five là một điểm chuẩn tắc.

Trên $2$, lược đồ $\operatorname{Spec} R$ có một điểm, $\mathfrak{p} = (2, 1 + \sqrt{5})$, với trường thặng dư $\mathbb{F}_2$. Trong $\mathcal{O}$, iđêan này sinh ra $2\mathcal{O}$. Vậy thớ của $\nu$ là phổ của $\mathcal{O}/2\mathcal{O} = \mathbb{F}_2[z]/(z^2 - z - 1) = \mathbb{F}_4$. Nó là một điểm bậc $2$. Trong cả ba ví dụ, thớ của $\nu$ trên điểm xấu là phổ của một đại số có số chiều $2$ trên trường thặng dư của điểm ấy.
:::

::: pitfall pit:mph-normal-base-change (Tính chuẩn tắc không được bảo toàn khi trường lớn lên)
Cho $k$ là một trường đặc số $p$ không hoàn chỉnh. Có những lược đồ chuẩn tắc trên $k$ mà phép đổi cơ sở sang một mở rộng hữu hạn của $k$ không chuẩn tắc. Ta còn có thể chọn chúng sao cho phép đổi cơ sở vẫn là nguyên (@exr:mph-normal-not-geometric). Vậy “chuẩn tắc” là một tính chất của một lược đồ chứ không phải của một họ. Trên một trường hoàn chỉnh điều này không xảy ra, nhưng ta không chứng minh ở đây.
:::

::: check chk:mph-normal
1. Lược đồ $\operatorname{Spec}\mathbb{Z}[\sqrt{-3}]$ có chuẩn tắc không? Còn $\operatorname{Spec}\mathbb{Z}[\sqrt{-5}]$ thì sao?
2. Tìm phép chuẩn hóa của $\operatorname{Spec} k[x, y]/(y^2 - x^5)$ và thớ của nó trên gốc tọa độ.
3. Vì sao $\operatorname{Spec} k[x, y]/(xy)$ không chuẩn tắc? Vì sao nó không có phép chuẩn hóa theo nghĩa của mục này, và một ứng viên tự nhiên là gì?
4. Cho $X = \operatorname{Spec}\mathbb{Z}$ và $L = \mathbb{Q}(i)$. Phép chuẩn hóa của $X$ trong $L$ là gì? Có bao nhiêu điểm nằm trên $2$, $3$ và $5$?
:::

---
title: "Lời giải"
source: content/G13-schemes/05-properties-of-morphisms/solutions.md
source_hash: "b52b87f0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mph-opening
1. Trong trường hợp thứ nhất, thớ trên $(a, b)$ là một điểm với $a \ne 0$, là rỗng với $a = 0$ và $b \ne 0$, và là một đường thẳng trên gốc tọa độ. Vậy ảnh lại là $D(u) \cup V(u, v)$. Trong trường hợp thứ hai, cho $xy = a$ và $xy^2 = b$, nên $b = ay$. Với $a \ne 0$ ta được $y = b/a$, và $xy = a$ cần $y \ne 0$, nên $b \ne 0$. Với $a = 0$ ta được $b = 0$. Ảnh là $D(uv) \cup V(u, v)$.
2. Có $p$ giá trị cho $x$ và $(p + 1)/2$ bình phương, nên có $p(p + 1)/2$ cặp. Cấu xạ giữa các lược đồ là toàn ánh: trên mỗi điểm $P$, thớ là $\operatorname{Spec}\kappa(P)[y]/(y^2 - b)$, và vành này khác $0$.
3. Ta có $6x^2 - 2x = 2x(3x - 1)$. Thớ luôn chứa điểm $x = 0$. Vậy cấu xạ là toàn ánh. Trên $2$ thớ là cả một đường thẳng, trên $3$ nó là một điểm, và trên mọi điểm khác nó là hai điểm.
4. Không. Ảnh là $\{(0), (2)\}$. Như trong phần chính, một tập đóng địa phương chứa $(0)$ là vô hạn.
:::

::: answer chk:mph-permanence
1. Nếu $f$ và $g$ là đơn ánh thì $g \circ f$ cũng vậy. Với một phủ mở của $S$, hai điểm của $X$ có cùng ảnh $s$ đều nằm trong $f^{-1}(V_i)$ với mỗi $V_i$ chứa $s$. Vậy có thể kiểm tra tính đơn ánh trên các $V_i$. Thớ của $g \circ f$ trên $s$ là hợp của các thớ của $f$ trên các điểm của $g^{-1}(s)$. Vậy tính chất có các thớ hữu hạn được bảo toàn.
2. Nó không phải là afin. Nghịch ảnh của $\operatorname{Spec}\mathbb{Z}$ là $\mathbb{P}^1_{\mathbb{Z}}$, và theo @prop:schm-projective-functions lược đồ này không phải là afin. Nó là tựa compact, vì nghịch ảnh có một phủ gồm hai tập mở afin.
3. Lược đồ $Y$ là một hợp hữu hạn của các tập mở afin $V_i$. Vậy $X$ là hợp hữu hạn của các tập afin $f^{-1}(V_i)$, và các tập này là tựa compact.
4. Không. Bản thân đường thẳng là một tập mở afin. Nghịch ảnh của nó là đường thẳng có hai gốc tọa độ, và lược đồ này không phải là afin theo @ex:schm-two-origins.
:::

::: answer chk:mph-finite-type
1. Vành $\mathbb{Z}[1/10]$ được sinh bởi $1/10$, và $\mathbb{Z}[\sqrt{2}]$ bởi $\sqrt{2}$. Vành $\mathbb{Z}_{(5)}$ không có kiểu hữu hạn, vì hữu hạn phần tử chỉ có hữu hạn số nguyên tố trong các mẫu số của chúng. Vành $\mathbb{F}_2(t)$ là một trường vô hạn, và một trường hữu hạn sinh như một vành thì hữu hạn (@prop:nlst-z-residue). Vậy nó không có kiểu hữu hạn.
2. Nó là một phép nhúng mở, nên nó có trình bày hữu hạn địa phương. Nó không tựa compact, nên nó không có kiểu hữu hạn.
3. Cho $B = \mathbb{Z}[x]/(6x - 3)$. Với $Z = \operatorname{Spec}\mathbb{Z}$ ta có $B \otimes \mathbb{Q} = \mathbb{Q}$. Sau khi làm cho $6$ khả nghịch, đại số là chính $\mathbb{Z}[1/6]$, với $e = 0$. Vậy $W = D(6)$ nằm trong ảnh. Còn lại các điểm $(2)$ và $(3)$. Với $Z = \{(2)\}$, vành là $\mathbb{F}_2[x]/(1) = 0$, nên điểm này không nằm trong ảnh. Với $Z = \{(3)\}$, vành là $\mathbb{F}_3[x]$ với $e = 1$, nên điểm này nằm trong ảnh. Ảnh là $D(2)$.
4. Không có tập nào. Cho $C$ là xây dựng được. Nếu nó chứa điểm tổng quát thì nó chứa một tập mở khác rỗng $U$. Khi đó phần bù của nó là một tập hữu hạn các điểm đóng, và $C$ là mở. Nếu nó không chứa điểm tổng quát thì phần bù của nó chứa điểm ấy, và $C$ là đóng theo cùng lập luận.
:::

::: answer chk:mph-finite
1. Cấu xạ thứ nhất là tựa hữu hạn, với nhiều nhất một điểm trong mỗi thớ. Nó không hữu hạn, vì ảnh của nó không đóng. Cấu xạ thứ hai là một phép nhúng đóng. Vậy nó là hữu hạn, và cũng là tựa hữu hạn.
2. Vành $k[\varepsilon]$ có cơ sở $1, \varepsilon$ trên $k$, và nó có một iđêan nguyên tố. Vậy cấu xạ là hữu hạn và song ánh. Nó không phải là một đẳng cấu, vì $k \to k[\varepsilon]$ không là toàn ánh.
3. Với $n \ge 1$ nó là hữu hạn: $1, t, \dots, t^{n - 1}$ là một cơ sở của $k[t]$ trên $k[t^n]$. Vậy mỗi thớ có nhiều nhất $n$ điểm. Với $n = 0$ cấu xạ là hằng và có một thớ vô hạn, nên nó không hữu hạn.
4. Có. Một cấu xạ hữu hạn có kiểu hữu hạn, và phần 4 của @prop:mph-finite-type-permanence áp dụng được.
:::

::: answer chk:mph-closed-points
1. Từ $3 = N_1$, $9 = N_1 + 2N_2$ và $27 = N_1 + 3N_3$ ta được $N_1 = 3$, $N_2 = 3$ và $N_3 = 8$.
2. Lược đồ này là một đường cong bất khả quy, nên mọi điểm trừ điểm tổng quát là đóng. Trường thặng dư của một điểm đóng là một mở rộng hữu hạn của $\mathbb{R}$, nên nó là $\mathbb{R}$ hoặc đẳng cấu với $\mathbb{C}$. Một điểm với trường thặng dư $\mathbb{R}$ sẽ là một nghiệm thực của $x^2 + y^2 = -1$. Vậy mọi điểm đóng có trường thặng dư đẳng cấu với $\mathbb{C}$.
3. Bao đóng là $V(2x - 1)$. Nó chứa điểm $(3, x - 2)$, vì $2x - 1 = 2(x - 2) + 3$.
4. Iđêan $(px - 1)$ có vành thương $\mathbb{Z}_{(p)}[1/p] = \mathbb{Q}$, nên nó là tối đại. Nghịch ảnh của nó trong $\mathbb{Z}_{(p)}$ là $(0)$. Mệnh đề xét các lược đồ có kiểu hữu hạn địa phương trên một trường hoặc trên $\mathbb{Z}$, còn $\mathbb{Z}_{(p)}$ không phải là một trường và cũng không có kiểu hữu hạn trên $\mathbb{Z}$.
:::

::: answer chk:mph-dimension
1. Số chiều là $2$. Ta có $\dim\mathbb{Z}[x, y] = 3$ theo @thm:kpit-polynomial, và $(xy - 5)$ là một iđêan nguyên tố khác không. Vậy một xích trong vành thương có nhiều nhất $2$ bước. Xích $(0) \subset (x - 1) \subset (x - 1, 2)$ có $2$ bước, vì vành thương theo $x - 1$ là $\mathbb{Z}$. Với $p \ne 5$ và với điểm tổng quát, thớ là $\operatorname{Spec}\kappa[x, x^{-1}]$. Với $p = 5$ nó là hợp của hai đường thẳng. Mọi thớ đều có số chiều $1$.
2. Với đường thẳng $x = y = 0$, xích gồm đường thẳng này, mặt phẳng $x = 0$ và cả không gian. Theo phần 3 của @prop:mph-dimension, đối chiều là $3 - 1 = 2$.
3. Cho $P$ là một điểm với các tọa độ $(a, b)$. Nếu $P$ không phải là gốc tọa độ thì trên thớ ta có $z \ne 0$, $x = a/z$ và $y = b/z$. Vậy thớ là một đường thẳng bỏ đi một điểm, có số chiều $1$. Trên gốc tọa độ, thớ là hợp của mặt phẳng $z = 0$ và đường thẳng $x = y = 0$, có số chiều $2$. Số chiều của thớ tại một điểm ít nhất là $2$ đúng trên mặt phẳng $z = 0$.
4. Cho $y$ là điểm tổng quát của một thành phần của $Y$ có số chiều $\dim Y$, và cho $x \in X$ là một điểm với $f(x) = y$. Khi đó $\kappa(y) \subseteq \kappa(x)$. Vậy $\dim Y = \operatorname{trdeg}_k\kappa(y) \le \operatorname{trdeg}_k\kappa(x) = \dim\overline{\{x\}} \le \dim X$.
:::

::: answer chk:mph-spreading
1. Đạo hàm $2x$ và $x^2 - 5$ có một không điểm chung modulo $p$ khi và chỉ khi $p = 2$ hoặc $p = 5$. Đây là hai số nguyên tố với một điểm kép trong bảng.
2. Lược đồ là $\operatorname{Spec}\mathbb{Z}[1/3]$, và thớ tổng quát của nó là $\operatorname{Spec}\mathbb{Q}$. Trên $D(3)$ cấu xạ là một đẳng cấu. Điểm $(3)$ không nằm trong ảnh, nên $D(3)$ là tập $V$ lớn nhất như vậy.
3. Trên mọi số nguyên tố trừ $2$ và $3$. Ở đó $6$ là một phần tử khả nghịch, và cấu xạ trên $\mathbb{F}_p$ là phép bao hàm của $D(x)$ vào đường thẳng. Trên $2$ và $3$ phương trình là $xy = 0$, và thớ trên $x = 0$ là một đường thẳng.
4. Điều này đúng. Lược đồ $X$ là một hợp hữu hạn của các tập mở afin $\operatorname{Spec} B_i$ với $B_i \otimes \mathbb{Q} = 0$. Vậy một số nguyên $m_i \ge 1$ nào đó bằng $0$ trong $B_i$. Với tích $m$ của các $m_i$, mỗi $B_i$ là một $\mathbb{Z}/m$-đại số, nên $X \to \operatorname{Spec}\mathbb{Z}$ phân tích qua $\operatorname{Spec}\mathbb{Z}/m$. Theo phần 3 của @prop:mph-finite-type-permanence, cấu xạ đến $\operatorname{Spec}\mathbb{Z}/m$ có kiểu hữu hạn.
:::

::: answer chk:mph-normal
1. Ta dùng @prop:intx-quadratic. Vì $-3 \equiv 1$ modulo $4$ nên bao đóng nguyên của $\mathbb{Z}[\sqrt{-3}]$ chứa $(1 + \sqrt{-3})/2$. Vậy lược đồ thứ nhất không chuẩn tắc. Vì $-5 \equiv 3$ modulo $4$ nên lược đồ thứ hai là chuẩn tắc.
2. Cho $t = y/x^2$. Khi đó $t^2 = x$ và $y = t^5$. Vành là $k[t^2, t^5]$, bao đóng nguyên của nó là $k[t]$, và phép chuẩn hóa là $t \mapsto (t^2, t^5)$. Thớ trên gốc tọa độ là $\operatorname{Spec} k[t]/(t^2)$, một điểm kép.
3. Vành địa phương tại gốc tọa độ có $xy = 0$ với $x \ne 0$ và $y \ne 0$, nên nó không phải là một miền nguyên. Lược đồ không bất khả quy, nên nó không có trường hàm. Một ứng viên tự nhiên là hợp rời của hai đường thẳng $x = 0$ và $y = 0$.
4. Nó là $\operatorname{Spec}\mathbb{Z}[i]$. Trên $2$ có một điểm $(1 + i)$, trên $3$ có một điểm với $9$ phần tử trong trường thặng dư của nó, và trên $5$ có hai điểm $(2 + i)$ và $(2 - i)$.
:::

::: answer chk:mph-computing
1. Cơ sở Gröbner là $\{xu - 1\}$, với $G' = \varnothing$ và hệ số cao nhất $u$. Tập thứ nhất là $D(u)$. Lần gọi thứ hai có iđêan $(xu - 1, u) = (1)$, và nó không trả về gì. Ảnh là $D(u)$.
2. Cơ sở là $\{x - u,\ yu^2 - v\}$, với các hệ số cao nhất $1$ và $u^2$. Vậy tập thứ nhất là $D(u^2) = D(u)$.
3. Cấu xạ là $t \mapsto (t^2 - 1, t^3 - t)$ trên $D(t - 1)$. Ở ngoài điểm kỳ dị, phép chuẩn hóa là một đẳng cấu. Trên điểm kỳ dị nó có hai điểm $t = 1$ và $t = -1$, và chỉ còn lại $-1$. Vậy cấu xạ là song ánh. Ta có thể lấy $\overline{X} = \mathbb{A}^1_k$ với $g = \nu$.
4. Ta có $256 = N_1 + 2N_2 + 4N_4 = 4 + 12 + 4N_4$, nên $N_4 = 60$.
:::

## Bài tập

::: solution exr:mph-three-algebras
Vành $\mathbb{Q}$ không hữu hạn sinh trên $\mathbb{Z}$. Vậy cấu xạ thứ nhất không có kiểu hữu hạn, do đó không hữu hạn và không tựa hữu hạn.

Vành $\mathbb{Z}[1/2]$ được sinh bởi $1/2$. Cấu xạ có kiểu hữu hạn và có nhiều nhất một điểm trong mỗi thớ, nên nó là tựa hữu hạn. Ảnh $D(2)$ của nó không đóng, nên nó không hữu hạn.

Vành $\mathbb{Z}[x]/(2x)$ được sinh bởi $x$, nên cấu xạ thứ ba có kiểu hữu hạn. Thớ trên $2$ là một đường thẳng. Vậy cấu xạ không tựa hữu hạn, và không hữu hạn.
:::

::: solution exr:mph-degree-two
Chúng là các đa thức monic bất khả quy bậc $2$. Một đa thức $x^2 + bx + c$ là bất khả quy khi biệt thức $b^2 - 4c = b^2 - c$ của nó không phải là một bình phương trong $\mathbb{F}_3$, tức là khi nó bằng $2$. Điều này cho $x^2 + 1$, $x^2 + x + 2$ và $x^2 + 2x + 2$. Các nghiệm là $(-b \pm i)/2 = b \pm i$, vì $1/2 = -1$ và $2 = -1$ trong $\mathbb{F}_3$. Vậy các cặp là $\pm i$, $1 \pm i$ và $2 \pm i$. Đây là $6$ phần tử của $\mathbb{F}_9$ nằm ngoài $\mathbb{F}_3$.
:::

::: solution exr:mph-image-localization
Theo @thm:lclz-prime-correspondence ảnh là tập các iđêan nguyên tố $\mathfrak{p}$ với $\mathfrak{p} \cap T = \varnothing$. Trong ví dụ, đó là $(0)$, $(2)$ và $(5)$. Một tập con đóng địa phương của $\operatorname{Spec}\mathbb{Z}$ chứa $(0)$ là một tập mở khác rỗng, nên nó là vô hạn. Vậy ảnh không xây dựng được.
:::

::: solution exr:mph-affine-source
1. Lấy $V = Y$ trong @def:mph-affine. Khi đó $X = f^{-1}(Y)$ là afin.
2. Nếu phép bao hàm là afin thì $U$ là afin theo phần 1. Nếu $U$ là afin thì phép bao hàm là một cấu xạ giữa các lược đồ afin, và một cấu xạ như vậy là afin.
3. Phép bao hàm $U \to X$ là afin theo phần 2. Nghịch ảnh của tập mở afin $V$ là $U \cap V$, nên nó là afin.
:::

::: solution exr:mph-generic-open
Cho $U$ là mở và khác rỗng. Nếu $\eta \notin U$ thì tập đóng $X \setminus U$ chứa bao đóng của $\eta$, tức là $X$. Vậy $U = \varnothing$, mâu thuẫn. Nếu $\eta \in f(X')$ thì $f(X')$ giao với mỗi tập mở khác rỗng, nên nó trù mật.

Điều ngược lại sai. Cho $k$ là một trường và $X'$ là hợp rời của các lược đồ $\operatorname{Spec}\kappa(x)$ với mọi điểm đóng $x$ của $\mathbb{A}^1_k$. Ảnh của $X' \to \mathbb{A}^1_k$ là tập mọi điểm đóng. Nó là vô hạn, nên nó trù mật, nhưng nó không chứa điểm tổng quát.
:::

::: solution exr:mph-closed-immersion-finite
1. Cho $f : X \to Y$ là một phép nhúng đóng và $V = \operatorname{Spec} A$ là một tập mở afin của $Y$. Theo @cor:fpr-closed-pieces, $f^{-1}(V) = \operatorname{Spec} A/I$ với một iđêan $I$. Môđun $A/I$ trên $A$ được sinh bởi $1$.
2. Nó là hợp thành của một phép nhúng đóng và một cấu xạ hữu hạn, và các cấu xạ hữu hạn được bảo toàn khi lấy hợp thành.
3. Nếu phép bao hàm là hữu hạn thì ảnh $U$ của nó sẽ là đóng theo @prop:mph-finite-closed. Khi đó $Y$ sẽ là hợp rời của các tập mở khác rỗng $U$ và $Y \setminus U$.
:::

::: solution exr:mph-bijective
1. Vành $k[t]$ được sinh bởi $1$ và $t$ trên $k[t^2, t^3]$, nên cấu xạ là hữu hạn. Nó là phép chuẩn hóa của đường cong có điểm lùi. Vì $t = y/x$ nên nó là một đẳng cấu trên $D(x)$. Một điểm nằm ngoài $D(x)$ có $x = 0$, và khi đó $y^2 = 0$, nên nó là gốc tọa độ. Thớ trên gốc tọa độ là $\operatorname{Spec} k[t]/(t^2, t^3)$, một điểm. Vậy cấu xạ là song ánh. Nó không phải là một đẳng cấu, vì $t \notin k[t^2, t^3]$.
2. Vành $k[t]$ có cơ sở $1, t, \dots, t^{p - 1}$ trên $k[t^p]$. Cho $P$ là một điểm của đích với trường thặng dư $\kappa$ và tọa độ $a \in \kappa$. Thớ là $\operatorname{Spec}\kappa[t]/(t^p - a)$. Trong một trường mở rộng chứa một phần tử $b$ với $b^p = a$, ta có $t^p - a = (t - b)^p$. Vậy mọi nhân tử bất khả quy của $t^p - a$ trên $\kappa$ có nghiệm $b$. Tất cả chúng đều bằng đa thức tối tiểu của $b$, và thớ là một điểm. Cấu xạ không phải là một đẳng cấu, vì $t \notin k[t^p]$.
:::

::: solution exr:mph-quasi-compact-base-change
1. Phủ $S'$ bằng các tập mở afin $T_i$ sao cho ảnh của $T_i$ nằm trong một tập mở afin $V_i$ của $S$. Theo phần 1 của @thm:mph-affine-local, chỉ cần nghịch ảnh của mỗi $T_i$ trong $X_{S'}$ là tựa compact. Nghịch ảnh này là $f^{-1}(V_i) \times_{V_i} T_i$ (@lem:fpr-open). Tập $f^{-1}(V_i)$ là tựa compact, nên nó là một hợp hữu hạn của các tập mở afin $U_1, \dots, U_n$. Khi đó nghịch ảnh là hợp của các tập mở $U_j \times_{V_i} T_i$. Các tập này là afin theo @lem:fpr-affine, nên hợp hữu hạn của chúng là tựa compact.
2. *Phép đổi cơ sở.* Như trong phần 1, và theo @thm:mph-affine-local, ta có thể giả sử rằng $S = \operatorname{Spec} A$ và $S' = \operatorname{Spec} A'$. Cho $X$ là tựa tách, với một phủ mở afin gồm các tập $U_i$. Các tập $U_i' = U_i \times_S S'$ là một phủ mở afin của $X_{S'}$. Giao $U_i' \cap U_j' = (U_i \cap U_j) \times_S S'$ là tựa compact, vì $U_i \cap U_j$ là một hợp hữu hạn của các tập afin. Hai tập mở tựa compact bất kỳ của $X_{S'}$ nằm trong một hợp hữu hạn của các $U_i'$. Hợp hữu hạn này là tựa tách theo @lem:schm-qs-test. Vậy giao của hai tập ấy là tựa compact.

   *Hợp thành.* Cho $f : X \to Y$ và $g : Y \to S$ là tựa tách, và cho $V$ là một tập mở afin của $S$. Cho $U$ và $U'$ là các tập mở afin của $X$ với ảnh nằm trong $V$. Ta có thể viết $U$ và $U'$ thành các hợp hữu hạn của các tập mở afin nhỏ hơn. Vậy ta có thể giả sử rằng $f(U) \subseteq W$ và $f(U') \subseteq W'$ với các tập mở afin $W$ và $W'$ của $g^{-1}(V)$. Vì $g^{-1}(V)$ là tựa tách nên $W \cap W'$ là một hợp hữu hạn của các tập mở afin $N_c$. Cấu xạ $U \to W$ là afin, nên $U \cap f^{-1}(N_c)$ là afin, và $U' \cap f^{-1}(N_c)$ cũng vậy. Cả hai nằm trong lược đồ tựa tách $f^{-1}(N_c)$, nên giao của chúng là tựa compact. Tập $U \cap U'$ là hợp hữu hạn của các giao này.
:::

::: solution exr:mph-pairwise-products
Cho $P$ là một điểm của đích với các tọa độ $a, b, c$ trong $\kappa = \kappa(P)$. Ta tìm các nghiệm của $xy = a$, $xz = b$, $yz = c$ trong một trường mở rộng của $\kappa$.

- Nếu $abc \ne 0$, cho $x$ là một nghiệm của $x^2 = ab/c$ trong một trường mở rộng, $y = a/x$ và $z = b/x$. Khi đó $yz = ab/x^2 = c$. Vậy $P$ nằm trong ảnh.
- Nếu đúng một tọa độ bằng $0$, chẳng hạn $c = 0$, thì $xy \ne 0$ và $xz \ne 0$. Vậy $yz \ne 0$, mâu thuẫn. Điểm $P$ không nằm trong ảnh.
- Nếu ít nhất hai tọa độ bằng $0$, chẳng hạn $b = c = 0$, lấy $(x, y, z) = (a, 1, 0)$. Vậy $P$ nằm trong ảnh, và các trường hợp khác cũng tương tự.

Ảnh là $D(uvw) \cup V(u, v) \cup V(u, w) \cup V(v, w)$ với các tọa độ $u, v, w$ của đích: phần nằm ngoài ba mặt phẳng tọa độ, và ba trục tọa độ.

Nó không đóng địa phương. Nó trù mật, nên một tập đóng địa phương có dạng này là mở, như trong @ex:mph-opening. Nhưng điểm tổng quát của mặt phẳng $V(w)$ không nằm trong ảnh, và bao đóng của nó chứa gốc tọa độ, là một điểm của ảnh. Vậy phần bù không đóng.
:::

::: solution exr:mph-integral-not-finite-type
1. Mở rộng $L/\mathbb{Q}$ là đại số, nên $L$ là nguyên trên $\mathbb{Q}$. Nếu $L$ là một $\mathbb{Q}$-đại số hữu hạn sinh thì $[L : \mathbb{Q}]$ sẽ hữu hạn theo @thm:nlst-zariski. Nhưng $L$ chứa vô hạn trường bậc hai khác nhau $\mathbb{Q}(\sqrt{p})$, và một mở rộng tách được hữu hạn chỉ có hữu hạn trường trung gian.
2. Viết $t_n = x^{1/2^n}$. Mỗi phần tử của $R$ nằm trong một $k[t_n]$ nào đó, và $t_n$ là một nghiệm của đa thức monic $T^{2^n} - x$. Vậy $R$ là nguyên trên $k[x]$. Thớ là phổ của $F = R/xR$. Iđêan $\mathfrak{m}$ sinh bởi mọi lớp của các $t_n$ có vành thương $k$, và mỗi $t_n$ là lũy linh trong $F$. Vậy $\mathfrak{m}$ là iđêan nguyên tố duy nhất, và thớ là một điểm.

   Giả sử rằng $\mathfrak{m}$ là hữu hạn sinh. Vì $t_n = t_{n + 1}^2$ nên có một $n$ với $\mathfrak{m} = (t_n)$. Khi đó $t_{n + 1} = t_nr + xs$ trong $R$, và mọi hạng tử nằm trong $k[t_N]$ với một $N$ lớn. Ở đó $t_n$ và $x$ là các lũy thừa của $t_N$ với số mũ lớn hơn số mũ của $t_{n + 1}$. Vậy đơn thức $t_{n + 1}$ không xuất hiện ở vế phải, mâu thuẫn.
:::

::: solution exr:mph-normal-double-cover
1. Nếu $g$ là một bình phương trong $k(x)$ thì căn của nó là nguyên trên $k[x]$. Vậy căn này nằm trong $k[x]$, điều mà ta đã loại trừ. Do đó $y^2 - g$ là bất khả quy trên $k(x)$, và $F = k(x)[y]/(y^2 - g)$ là một trường với cơ sở $1, y$. Vành $A$ có cơ sở $1, y$ trên $k[x]$, nên nó là một vành con của $F$. Trường các thương của nó là $F$.
2. Cho $g$ chia hết cho $q^2$ với $q$ khác hằng. Phần tử $y/q$ thỏa mãn $(y/q)^2 = g/q^2 \in k[x]$, nên nó là nguyên trên $A$. Nó không nằm trong $A$, vì tọa độ $1/q$ của nó không nằm trong $k[x]$.

   Bây giờ giả sử rằng không có $q$ nào như vậy. Cho $w = u + vy$ với $u, v \in k(x)$ là nguyên trên $A$, nên nguyên trên $k[x]$. Khi đó $w' = u - vy$ cũng là nguyên trên $k[x]$, theo tự đẳng cấu $y \mapsto -y$. Vậy $w + w' = 2u$ và $ww' = u^2 - v^2g$ là các phần tử của $k(x)$ nguyên trên $k[x]$. Chúng nằm trong $k[x]$. Vì $2 \ne 0$ nên ta có $u \in k[x]$ và $v^2g \in k[x]$. Nếu mẫu số của $v$ chia hết cho một đa thức bất khả quy $q$ thì $g$ chia hết cho $q^2$. Vậy $v \in k[x]$ và $w \in A$.
3. Với $g = x^3$, bình phương $x^2$ là ước của $g$, nên đường cong có điểm lùi không chuẩn tắc theo @prop:mph-normal-affine. Một miền phân tích duy nhất là đóng nguyên (@prop:intx-ufd-normal), nên vành này không phải là một miền như vậy. Với đường tròn, $g = 1 - x^2 = (1 - x)(1 + x)$ có hai nhân tử không liên kết với nhau, vì $2 \ne 0$. Vậy đường tròn là chuẩn tắc.
:::

::: solution exr:mph-count-images
1. Số các cặp với $p = 2, 3, 5, 7, 11, 13$ là $3, 6, 18, 38, 102, 146$.
2. Ta có $v = x(u + 1)$. Thuật toán, áp dụng cho $(u - xy, v - x^2y - x)$, cho trên $\mathbb{Q}$ các tập với hợp là
   $$ D(v(u + 1)) \cup V(u, v) \cup V(u + 1, v) . $$
   Bằng tay: với $u + 1 \ne 0$ ta có $x = v/(u + 1)$. Nếu $v \ne 0$ thì $y = u/x$, và có một nghiệm. Nếu $v = 0$ thì $x = 0$, nên $u = 0$, và $y$ là tùy ý. Với $u = -1$ ta được $v = 0$, và các nghiệm là các cặp với $xy = -1$. Trong mỗi trường hợp có nghiệm, có một nghiệm với các tọa độ trong $\mathbb{F}_p$. Điều này đúng trên mỗi $\mathbb{F}_p$, nên phép rút gọn các mảnh modulo $p$ là đúng với mọi $p$, và các cặp là các $\mathbb{F}_p$-điểm của ảnh. Số các cặp là $(p - 1)^2 + 2 = p^2 - 2p + 3$.
3. Ảnh lại là $D(u) \cup V(u, v)$, với $p^2 - p + 1$ điểm trên $\mathbb{F}_p$. Với $p$ lẻ, chương trình của bạn tìm được $p(p - 1)/2 + 1$ cặp, tức là $4, 11, 22, 56, 79$ với $p = 3, 5, 7, 11, 13$. Nếu $u$ không phải là một bình phương trong $\mathbb{F}_p$ thì thớ trên $(u, v)$ là một điểm với trường thặng dư $\mathbb{F}_{p^2}$. Nó không có điểm nào với giá trị trong $\mathbb{F}_p$. Đây là @pit:mph-rational-image.
:::

::: solution exr:mph-lean
Trong Mathlib, một cấu xạ hữu hạn là afin theo định nghĩa. Với chiều kia, đồng cấu vành trên một tập mở afin $U$ là nguyên và có kiểu hữu hạn, nên nó là hữu hạn. Mathlib có cùng phát biểu này với tên `IsFinite.iff_isIntegralHom_and_locallyOfFiniteType`.

```lean
import Mathlib.AlgebraicGeometry.Morphisms.Finite

open AlgebraicGeometry CategoryTheory

theorem isFinite_iff_isIntegralHom {X Y : Scheme} (f : X ⟶ Y) :
    IsFinite f ↔ IsIntegralHom f ∧ LocallyOfFiniteType f := by
  constructor
  · exact fun _ ↦ ⟨inferInstance, inferInstance⟩
  · intro ⟨_, _⟩
    refine ⟨fun U hU ↦ RingHom.finite_iff_isIntegral_and_finiteType.mpr
      ⟨f.isIntegral_app U hU, ?_⟩⟩
    simpa [Scheme.Hom.app_eq_appLE] using f.finiteType_appLE hU (hU.preimage f) le_rfl
```
:::

::: hint exr:mph-normal-not-geometric
Với phần 2, cho $u + vx$ là nguyên trên $k[y]$ với $u, v \in k(y)$. Hãy xét chuẩn $u^2 - v^2(y^3 + a)$. Nếu $v$ có một mẫu số thì $y^3 + a$ là một bình phương modulo $q^2$ với một đa thức bất khả quy $q$. Lấy đạo hàm.
:::

::: solution exr:mph-normal-not-geometric
1. *Trên $k$.* Cho $g = x^p - a$. Trên $K$ nó là $(x - \alpha)^p$. Một nhân tử monic của $g$ trên $k$ có bậc $i$ với $0 < i < p$ sẽ là $(x - \alpha)^i$. Hệ số của $x^{i - 1}$ trong nó là $-i\alpha$, nên $\alpha \in k$, mâu thuẫn. Vậy $g$ là bất khả quy. Theo @exr:mph-normal-double-cover lược đồ $X$ là chuẩn tắc.

   *Trên $K$.* Vành là $K[x, y]/(y^2 - (x - \alpha)^p)$. Vì $p$ lẻ nên $(x - \alpha)^p$ không phải là một bình phương. Vậy vành là một miền nguyên, và $X_K$ là nguyên. Vì $p \ge 3$ nên bình phương $(x - \alpha)^2$ là ước của $(x - \alpha)^p$, và $X_K$ không chuẩn tắc.
2. *Trên $k$.* Đa thức $h = y^3 + a$ có bậc lẻ, nên nó không phải là một bình phương trong $k(y)$. Như trong lời giải của @exr:mph-normal-double-cover, $A = k[x, y]/(x^2 - h)$ là một miền nguyên với cơ sở $1, x$ trên $k[y]$, và đây là một cơ sở của trường các thương của nó trên $k(y)$. Cho $w = u + vx$ với $u, v \in k(y)$ là nguyên trên $k[y]$. Vì $2 = 0$ nên $w^2 = u^2 + v^2h$ là một phần tử của $k(y)$ nguyên trên $k[y]$, và do đó nó nằm trong $k[y]$. Viết $u = u_1/d$ và $v = v_1/d$ với $u_1, v_1, d \in k[y]$ không có nhân tử chung. Giả sử rằng $d$ chia hết cho một đa thức bất khả quy $q$. Khi đó $u_1^2 + v_1^2h$ chia hết cho $q^2$. Nếu $v_1$ chia hết cho $q$ thì $u_1$ cũng vậy, mâu thuẫn. Vậy $v_1$ có một nghịch đảo modulo $q^2$, và $h = s^2 + q^2r$ với $r, s \in k[y]$. Trong đặc số $2$, đạo hàm của một bình phương là $0$. Vậy đạo hàm của phương trình này là $3y^2 = y^2 = q^2r'$, và ta có thể lấy $q = y$. Với $y = 0$, phương trình $h = s^2 + y^2r$ cho $a = s(0)^2$. Đây là một mâu thuẫn, vì $a$ không phải là một bình phương trong $k$. Vậy $d$ là hằng số và $w \in A$.

   *Trên $K$.* Phương trình là $(x + \alpha)^2 = y^3$, một đường cong có điểm lùi. Theo @ex:mph-cusp-node nó là nguyên và không chuẩn tắc.
:::

::: solution exr:mph-specialization
1. Tập $C$ là một hợp hữu hạn của các tập khác rỗng $U_i \cap Z_i$ với $U_i$ mở và $Z_i$ đóng. Không gian $Z_i$ có hữu hạn thành phần bất khả quy, nên ta có thể giả sử rằng mỗi $Z_i$ là bất khả quy. Cho $z_i$ là điểm tổng quát của nó. Tập con mở khác rỗng $U_i \cap Z_i$ của $Z_i$ chứa $z_i$. Vậy $z_i \in C$ và $Z_i = \overline{\{z_i\}} \subseteq C$. Do đó $C$ là hợp hữu hạn của các tập đóng $Z_i$.
2. Một tập đóng chứa bao đóng của mỗi điểm của nó. Với chiều kia, $f(X)$ là xây dựng được theo @thm:mph-chevalley. Dùng phần 1.
3. Lấy tập mọi điểm đóng. Nó chứa bao đóng $\{x\}$ của mỗi điểm $x$ của nó. Vành đa thức $k[t]$ có vô hạn đa thức monic bất khả quy, theo lập luận của Euclid. Vậy tập này là vô hạn, và bao đóng của nó là cả đường thẳng. Điểm còn thiếu là điểm tổng quát.
:::

::: solution exr:mph-dimension-closed-point
1. Theo @thm:kpit-polynomial, $\dim\mathbb{Z}_{(p)}[x] = \dim\mathbb{Z}_{(p)} + 1 = 2$. Vành thương theo $(px - 1)$ là $\mathbb{Z}_{(p)}[1/p] = \mathbb{Q}$, một trường. Vậy $x_0$ là đóng. Theo @prop:kpit-principal-prime, iđêan nguyên tố $(px - 1)$ có độ cao $1$, và đây là số chiều của vành địa phương.
2. Lấy $x_1 = (p, x)$, với vành thương $\mathbb{F}_p$. Xích $(0) \subset (p) \subset (p, x)$ có hai bước.
3. Ta có $\dim Z = 0$ trong cả hai trường hợp, và $\operatorname{codim}(Z, X)$ là $1$ và $2$ theo @prop:mph-dimension-local. Lược đồ $X$ là bất khả quy, nhưng nó không có kiểu hữu hạn trên một trường.
:::

::: solution exr:mph-finitely-many-points
1. Cho $q = p^n$, và cho $x$ là một điểm đóng với $q$ phần tử trong $\kappa(x)$. Khi đó $p = 0$ trong $\kappa(x)$. Vậy $x$ nằm trong thớ $X_p$, một lược đồ kiểu hữu hạn trên $\mathbb{F}_p$, và nó là một điểm đóng bậc $n$ ở đó. Theo @prop:mph-count có hữu hạn điểm như vậy.
2. Theo chứng minh của @prop:mph-count, mỗi điểm như vậy ứng với $n$ phần tử của $X_p(\mathbb{F}_q)$, và các điểm khác nhau có các phần tử khác nhau. Một phần tử của $X_p(\mathbb{F}_q)$ là một vectơ trong $\mathbb{F}_q^m$. Vậy $n$ lần số các điểm nhiều nhất là $q^m$.
3. Với $q = p$, số này là $p$. Vậy nó là $2, 3, 5, 7$ với $q = 2, 3, 5, 7$. Với $q = 4, 8$, nó là $N_2 = 1$ và $N_3 = 2$ của đường thẳng trên $\mathbb{F}_2$. Với $q = 9$, nó là $N_2 = 3$ của đường thẳng trên $\mathbb{F}_3$.
:::

::: solution exr:mph-ax
1. *Trường hợp afin.* Cho $X = \operatorname{Spec} k[x_1, \dots, x_n]/(g_1, \dots, g_r)$, và cho $f$ được cho bởi $x_i \mapsto P_i$. Có các đa thức $c_{lm}$ với $g_l(P_1, \dots, P_n) = \sum_m c_{lm}g_m$. Cho $A$ là vành sinh bởi mọi hệ số của các $g_l$, $P_i$ và $c_{lm}$. Khi đó $X_0 = \operatorname{Spec} A[x_1, \dots, x_n]/(g_1, \dots, g_r)$ và $x_i \mapsto P_i$ có tính chất cần tìm.

   *Trường hợp tổng quát.* Lược đồ $X$ được dán từ hữu hạn lược đồ afin. Mỗi giao là một hợp hữu hạn của các tập mở cơ bản chung của cả hai mảnh. Cấu xạ $f$ được cho trên hữu hạn tập mở cơ bản có ảnh nằm trong các mảnh afin. Vậy $X$ và $f$ được mô tả bằng hữu hạn đa thức trên $k$ và hữu hạn đồng nhất thức giữa chúng. Các đồng nhất thức nói rằng các ánh xạ dán là ngược của nhau và thỏa mãn điều kiện đối chu trình. Chúng cũng nói rằng một số hàm sinh ra iđêan đơn vị, và các mảnh của $f$ khớp nhau. Lấy vành $A$ sinh bởi mọi hệ số của các đa thức và của các đồng nhất thức. Trên $A$, cùng dữ liệu đó cho $X_0$ và $f_0$. Grothendieck làm điều này ở dạng tổng quát trong Mục 8 của [@grothendieck1966].
2. Cho $k$ là một bao đóng đại số của $\mathbb{F}_p$. Vành $A$ được sinh bởi hữu hạn phần tử đại số trên $\mathbb{F}_p$, nên nó là một trường hữu hạn $\mathbb{F}_q$. Một điểm có giá trị trong $k$ của $X_0$ nằm trong một tập mở afin và có hữu hạn tọa độ. Vậy $X(k)$ là hợp của các tập hữu hạn $E_n = X_0(\mathbb{F}_{q^{n!}})$, và $E_n \subseteq E_{n + 1}$. Ánh xạ $f$ gửi $E_n$ đến $E_n$, và nó là đơn ánh trên $X(k)$, tập các điểm đóng. Một ánh xạ đơn ánh từ một tập hữu hạn đến chính nó là toàn ánh. Vậy mọi điểm đóng của $X$ nằm trong $f(X)$.

   Phần bù của $f(X)$ là xây dựng được (@thm:mph-chevalley). Nếu nó không rỗng thì nó chứa một tập đóng địa phương khác rỗng, và theo @prop:mph-closed-points nó chứa một điểm đóng. Đây là một mâu thuẫn.
3. Mọi lược đồ ở đây có kiểu hữu hạn trên $A$, một vành Noether theo định lý cơ sở Hilbert. Ảnh của đường chéo là xây dựng được trong $E$ theo @thm:mph-chevalley, và phần bù $C$ của nó cũng vậy. Cho $\eta$ là điểm tổng quát của $\operatorname{Spec} A$. Giả sử rằng $C$ có một điểm $c$ trên $\eta$. Phép đổi cơ sở $E_k$ của $E$ sang $k$ là $X \times_{f, X, f} X$, và $E_k \to E_\eta$ là toàn ánh theo @prop:fpr-points. Vậy nghịch ảnh $C_k$ của $C$ trong $E_k$ là xây dựng được và không rỗng. Như trong phần 2, nó chứa một điểm đóng của $E_k$. Đây là một cặp $(x, x')$ các điểm đóng của $X$ với $f(x) = f(x')$. Vì $f$ là đơn ánh nên $x = x'$. Vậy cặp này nằm trong ảnh của đường chéo của $X$, và ảnh của nó trong $E$ nằm trong ảnh của đường chéo của $X_0$. Điều này mâu thuẫn với cách chọn $C$.
4. Cho $D = X_0 \setminus f_0(X_0)$, một tập xây dựng được. Vì $f$ là phép đổi cơ sở của $f_0$ và không là toàn ánh nên cấu xạ $f_0$ không là toàn ánh trên $\eta$ (@exr:fpr-surjective). Vậy $D$ có một điểm trên $\eta$. Các ảnh của $C$ và $D$ trong $\operatorname{Spec} A$ là xây dựng được. Ảnh thứ nhất không chứa $\eta$, còn ảnh thứ hai chứa điểm này. Như trong chứng minh của @cor:mph-generic-image, có một tập mở khác rỗng $V$ của $\operatorname{Spec} A$ mà trên đó $C$ là rỗng và $D$ có một điểm trong mỗi thớ. Theo @prop:mph-closed-points, $V$ chứa một điểm đóng $s$ của $\operatorname{Spec} A$, và $\kappa(s)$ là một trường hữu hạn. Cho $\overline{\kappa}$ là một bao đóng đại số của nó, và cho $\bar f : \overline{X} \to \overline{X}$ là phép đổi cơ sở của $f_0$ sang $\overline{\kappa}$.

   Cấu xạ $\bar f$ là đơn ánh trên các điểm đóng. Thật vậy, cho $\bar f(x) = \bar f(x')$. Cặp $(x, x')$ là một cấu xạ $\operatorname{Spec}\overline{\kappa} \to E$, và điểm của nó nằm trên $s$. Vậy điểm này là ảnh $e$ của một điểm $z \in X_0$ qua đường chéo. Mỗi phép chiếu $E \to X_0$ hợp thành với đường chéo là ánh xạ đồng nhất. Vậy cả hai đồng cấu $\kappa(z) \to \kappa(e)$ đều là ngược của cùng một đồng cấu $\kappa(e) \to \kappa(z)$, và chúng bằng nhau. Điều này có nghĩa là $x = x'$. Phần 2 chỉ dùng việc ánh xạ là đơn ánh trên các điểm đóng, nên $\bar f$ là toàn ánh. Nhưng $D$ có một điểm trên $s$, tức là một điểm của thớ của $X_0$ không nằm trong ảnh của $f_0$. Một điểm của $\overline{X}$ trên điểm ấy không nằm trong ảnh của $\bar f$. Đây là một mâu thuẫn.

Điều ngược lại sai. Cấu xạ $t \mapsto t^2 - t$ của đường thẳng là toàn ánh, và nó gửi $0$ và $1$ đến $0$.
:::

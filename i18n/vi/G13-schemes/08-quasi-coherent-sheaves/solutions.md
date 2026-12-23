---
title: "Lời giải"
source: content/G13-schemes/08-quasi-coherent-sheaves/solutions.md
source_hash: "152624a0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qcoh-opening
1. Các phần tử $x$ và $y^2$ nguyên tố cùng nhau. Như trong bài, các hệ thức là các bội của $(y^2, -x)$. Vectơ này chỉ bằng $0$ tại gốc tọa độ. Vậy số chiều là $2$ tại gốc tọa độ và $1$ ở những chỗ khác.
2. Iđêan là $(x)$, và nó là một môđun tự do với một phần tử sinh. Vậy số chiều là $1$ tại mọi điểm.
3. Môđun $\mathbb{Z} \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/2$.
4. Số này là $1$. Gọi $K$ là trường các thương. Địa phương hóa của $\mathfrak{a}$ tại iđêan nguyên tố $(0)$ là một iđêan khác không của $K$, nên nó là $K$.
:::

::: answer chk:qcoh-modules
1. Cho $U$ là mở và khác rỗng, và $a \in \mathcal{O}_X(U)$ với $a\,s|_U = 0$. Trên một lược đồ nguyên, vành $\mathcal{O}_X(U)$ là một miền nguyên, và các ánh xạ thu hẹp lên các tập mở khác rỗng là đơn ánh. Vậy $s|_U \ne 0$, và $a = 0$.
2. Nó là một $A$-môđun $M$, gồm các lát cắt trên cả không gian. Các lát cắt trên $\varnothing$ là $0$. Tích tensor là $M \otimes_A N$, và $\mathcal{H}om$ là $\operatorname{Hom}_A(M, N)$.
3. Cả hai đều có hạng $rs$. Trên một tập mở mà ở đó cả hai đều tự do, ta có $\mathcal{O}^r \otimes \mathcal{O}^s \cong \mathcal{O}^{rs}$, vì tích tensor giao hoán với các tổng trực tiếp. Một cấu xạ $\mathcal{O}^r \to \mathcal{O}^s$ là một ma trận gồm $rs$ hàm.
4. Kéo lùi của $\mathcal{O}$ là bó cấu trúc của điểm, với các lát cắt $\mathbb{F}_5$. Ánh xạ trở thành phép nhân với $5$, tức là $0$. Trên $\operatorname{Spec}\mathbb{Z}$ nó là đơn ánh. Vậy $i^\ast$ không khớp.
:::

::: answer chk:qcoh-tilde
1. Trên $D(t)$ ta được $M_t = 0$. Trên $M$, phần tử $t - 1$ tác động như một song ánh, vì $t$ lũy linh trên $M$. Vậy các lát cắt trên $D(t - 1)$ là $M$. Thớ của bó là $M$ tại $t = 0$, và là $0$ tại mọi điểm khác.
2. Ta có $K_f = K$ với $f \ne 0$, và mọi thớ của bó là $K$. Có: mọi ánh xạ thu hẹp giữa các tập mở khác rỗng là ánh xạ đồng nhất của $K$. Trên một không gian bất khả quy, mỗi tập mở là liên thông, nên đây là bó hằng.
3. Đó là $k[x, y]$, vì $\widetilde{M} = \mathcal{O}_X$ và mỗi hàm trên $U$ mở rộng được lên mặt phẳng (@prop:aff-punctured). Định lý nói về các tập $D(f)$. Tập $U$ không phải là một tập nào trong số đó, vì một đa thức không hằng triệt tiêu trên một đường cong.
4. Bó $f_\ast\mathcal{O}$ liên kết với $\mathbb{Z}$-môđun $\mathbb{Z}[1/2]$. Kéo lùi liên kết với $\mathbb{Z}[1/2] \otimes \mathbb{Z}/6 = \mathbb{Z}/3$.
:::

::: answer chk:qcoh-quasi-coherent
1. Hạt nhân là $0$. Đối hạt nhân là $(A, 0)$, vì tiền bó các thương đã là một bó. Ở đây $0$ và $(A, K)$ là tựa mạch lạc, còn $(0, K)$ và $(A, 0)$ thì không.
2. Đó là một cặp gồm một $A$-môđun $M$ và một $B$-môđun $N$. Vì $X = \operatorname{Spec}(A \times B)$, đó cũng là một $(A \times B)$-môđun. Môđun này có dạng $M \times N$, nhờ các phần tử lũy đẳng $(1, 0)$ và $(0, 1)$.
3. Không. Trên $D(2)$, số $2$ khả nghịch trong $\mathcal{O}$, nhưng phép nhân với $2$ trên $\mathbb{Z}$ không phải là song ánh. Bó $\underline{\mathbb{Q}}$ là tựa mạch lạc: nó là bó của môđun $\mathbb{Q}$, theo câu hỏi 2 của mục trước.
4. Nó lấy số lớn nhất trong các số $n_i$, trong các số $n$ ứng với các $m_i$, và trong các $r_{ij}$. Vô hạn số không nhất thiết có một số lớn nhất.
:::

::: answer chk:qcoh-operations
1. Đặt $R = \Gamma(X, \mathcal{O}_X)$ và gọi $g : X \to \operatorname{Spec} R$ là cấu xạ chính tắc. Nó là tựa compact và tựa tách, vì đích là afin. Vậy $g_\ast\mathcal{F}$ là tựa mạch lạc, với $\Gamma(X, \mathcal{F})$ là các lát cắt toàn cục và $\Gamma(X_f, \mathcal{F})$ trên $D(f)$. Chứng minh thứ hai: trong @lem:qcoh-extend lấy $\mathcal{L} = \mathcal{O}_X$. Phần 1 nói rằng ánh xạ là đơn ánh, và phần 2 nói rằng nó là toàn ánh.
2. Trên $\operatorname{Spec}\mathbb{Z}$ thì không, vì $\mathbb{Q}$ không phải là một nhóm abel hữu hạn sinh. Trên $\operatorname{Spec}\mathbb{Q}$ thì có.
3. Bó $f_\ast\mathcal{O}$ là bó chọc trời $k$ tại gốc tọa độ, tức là bó của $k[t]/(t)$. Bó iđêan là tự do với phần tử sinh $t$. Vậy kéo lùi của nó là một không gian vectơ số chiều $1$.
4. Chúng là các bó của các nhóm con hữu hạn sinh của $\mathbb{Q}$, và các nhóm con này là các nhóm $\mathbb{Z}q$ với $q \in \mathbb{Q}$. Các nhóm $\frac{1}{n!}\mathbb{Z}$ có hợp là $\mathbb{Q}$.
:::

::: answer chk:qcoh-ideals
1. Điểm này được cho bởi $x_0 = 0$. Nó không nằm trong $U_0$, nên $\mathcal{I}_x|_{U_0} = \mathcal{O}$. Trên $U_1$ đó là iđêan $(x_0/x_1)$ của $k[x_0/x_1]$. Cả hai đều tự do hạng $1$.
2. Nó là $0$ chỉ với $Z = X$, và là $\mathcal{O}_X$ chỉ với $Z = \varnothing$. Điều này suy ra từ song ánh của @thm:qcoh-closed.
3. Đó là $X \sqcup X$, vì $\operatorname{Spec}(B \times B)$ là $\operatorname{Spec} B \sqcup \operatorname{Spec} B$ trên mỗi tập afin $\operatorname{Spec} B$. Với $\mathcal{A} = 0$ thì nó rỗng.
4. Mỗi hàm trên mặt phẳng bỏ đi gốc tọa độ mở rộng được (@prop:aff-punctured), và điều tương tự đúng trên mỗi $D(f)$, như trong lời giải của @exr:qcoh-many-extensions. Vậy $j_\ast\mathcal{O}_U = \mathcal{O}_X$, và phổ tương đối của nó là $X$. Định lý chỉ cho lại $U$ nếu $j$ là afin. Điều này không đúng, vì $U$ không afin.
:::

::: answer chk:qcoh-fibres
1. Hạng là $3$ tại $(2)$, $2$ tại $(3)$, và $1$ tại mọi điểm khác, kể cả tại điểm tổng quát. Tập mở là $D(6)$.
2. Hạng là $1$ tại các điểm với $x = 0$ và $0$ tại các điểm khác. Vậy nó không hằng, và định lý không nói gì.
3. Có. Các tập với $\operatorname{rk}_x\mathcal{F} = r$ là mở và đôi một rời nhau, và chúng phủ $X$. Vì $X$ liên thông, chỉ một trong các tập này khác rỗng. Bây giờ ta dùng định lý.
4. Bó của $k[x, y]/(x^2, y)$. Linh hóa tử của nó là $(x^2, y)$, và giá của nó là gốc tọa độ.
:::

::: answer chk:qcoh-proj
1. Các lát cắt là các dạng bậc hai của $x_0, \dots, x_3$ trên $\mathbb{Z}$. Chúng tạo thành một môđun tự do hạng $\binom{5}{2} = 10$. Trên $U_0$ ta có $x_0x_1 = (x_1/x_0)\,x_0^2$.
2. Trên $U_0$, phần tử $x_0$ khả nghịch và triệt tiêu $M$, nên $M_{(x_0)} = 0$. Trên $U_1$ ta được phần bậc $0$ của $k[x_1, 1/x_1]$, tức là $k$. Vậy $\widetilde{M}$ là bó cấu trúc của điểm $(0 : 1)$.
3. Bó $\mathcal{O}(-1)$ là tự do địa phương, nên dãy mới là khớp: $0 \to \mathcal{O}(-2) \to \mathcal{O}(-1) \to i_\ast\mathcal{O}_Z \to 0$. Với số hạng cuối, ta đã dùng việc $\mathcal{O}(-1)$ là tự do ở gần điểm $Z$. Các lát cắt của $\mathcal{O}(-1)$ là $0$, và các lát cắt của $i_\ast\mathcal{O}_Z$ là $k$.
4. Môđun là $S/(x_1) = k[x_0]$. Mọi phép xoắn của bó của một điểm đều đẳng cấu với chính nó, nên $\Gamma_\ast$ có số chiều $1$ trong mỗi bậc, kể cả trong các bậc âm. Đó là $k[x_0, 1/x_0]$.
:::

::: answer chk:qcoh-serre
1. Bó iđêan đẳng cấu với $\mathcal{O}(-2)$, qua phép nhân với dạng $x_0x_2 - x_1^2$. Vậy sau phép xoắn bậc $m$ ta được $\mathcal{O}(m - 2)$. Bó này sinh bởi các lát cắt toàn cục đúng khi $m \ge 2$.
2. Tất cả. Ở gần $x$, bó $\mathcal{O}(m)$ là tự do hạng $1$. Vậy $\kappa(x)(m) \cong \kappa(x)$, và lát cắt $1$ sinh ra nó.
3. Cho các $s_i$ sinh ra $\mathcal{F}$ và các $t_j$ sinh ra $\mathcal{G}$. Các mầm của $s_i \otimes t_j$ sinh ra $\mathcal{F}_x \otimes \mathcal{G}_x$, và đây là thớ của bó tích tensor theo @eq:qcoh-tensor-stalk.
4. Phép xoắn bậc $m$ của bó này có thương $\mathcal{O}(m - d)$ với mỗi $d \ge 1$. Với $d > m$, bó thương này khác $0$ và chỉ có lát cắt $0$. Một thương của một bó sinh bởi các lát cắt toàn cục cũng sinh bởi các lát cắt toàn cục, nên phép xoắn bậc $m$ không có tính chất này. Các tổng trên $d \le D$ là mạch lạc, và phép xoắn bậc $D$ của chúng sinh bởi các lát cắt toàn cục. Hợp của chúng là cả bó.
:::

::: answer chk:qcoh-computing
1. Môđun là $k[x, y]/(x) \oplus k[x, y]/(y)$. Hạng là $2$ tại gốc tọa độ, $1$ trên hai trục trừ gốc tọa độ, và $0$ ở những chỗ khác. Trên $\mathbb{F}_p$, các tầng này có $1$, $2(p - 1)$ và $(p - 1)^2$ điểm.
2. Hạng của $\Phi(x)$ nhiều nhất là $m$. Vậy hạng của đối hạt nhân ít nhất là $n - m$. Nó bằng $n - m$ khi $m$ hàng đầu tiên là ma trận đơn vị.
3. Môđun có cơ sở $1, x_0$. Vậy số chiều là $1$ với $d = 0$ và $d = 1$, và là $0$ trong các trường hợp khác. Bó là $0$, vì một lũy thừa của mỗi $x_i$ triệt tiêu $M$.
4. Không. Lấy ma trận với một phần tử duy nhất $x^p - x$. Nó triệt tiêu tại mọi điểm của $\mathbb{F}_p^2$, nên đối hạt nhân có hạng $1$ tại đó. Tại điểm tổng quát, hạng là $0$. Một bó tự do địa phương trên mặt phẳng có hạng hằng, vì mặt phẳng liên thông.
:::

## Bài tập

::: solution exr:qcoh-z60
Ta có $\mathbb{Z}/60 = \mathbb{Z}/4 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}/5$. Hạng là $1$ tại $(2)$, $(3)$ và $(5)$, và là $0$ tại mọi điểm khác. Một nhóm có $60$ phần tử là tổng của một nhóm có $4$ phần tử và $\mathbb{Z}/15$. Nhóm có $4$ phần tử là $\mathbb{Z}/4$ với hạng $1$ tại $(2)$, hoặc $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ với hạng $2$. Vậy đáp số duy nhất là $\mathbb{Z}/2 \oplus \mathbb{Z}/30$. Nói chung nhóm không được xác định bởi các dữ liệu này: $\mathbb{Z}/8 \oplus \mathbb{Z}/2$ và $\mathbb{Z}/4 \oplus \mathbb{Z}/4$ đều có $16$ phần tử và hạng $2$ tại $(2)$.
:::

::: solution exr:qcoh-cubics
Theo @thm:qcoh-sections, các đơn thức bậc $3$ là một cơ sở: $x_0^3$, $x_0^2x_1$, $x_0^2x_2$, $x_0x_1^2$, $x_0x_1x_2$, $x_0x_2^2$, $x_1^3$, $x_1^2x_2$, $x_1x_2^2$, $x_2^3$. Có $\binom{5}{2} = 10$ đơn thức như vậy. Một dạng bậc ba triệt tiêu tại $(1 : 0 : 0)$ đúng khi hệ số của $x_0^3$ trong dạng đó là $0$. Vậy số chiều là $9$.
:::

::: solution exr:qcoh-cross-support
Cả hai giá đều là hợp của hai trục. Linh hóa tử của $M$ là $(xy)$. Linh hóa tử của $N$ là $(x) \cap (y) = (xy)$. Hạng của $\widetilde{M}$ là $1$ trên các trục và $0$ ở những chỗ khác. Hạng của $\widetilde{N}$ là $2$ tại gốc tọa độ, $1$ tại các điểm khác của các trục và $0$ ở những chỗ còn lại. Vậy hai bó không đẳng cấu, mặc dù các giá và các linh hóa tử trùng nhau.
:::

::: solution exr:qcoh-pullback-z12
Theo phần 3 của @prop:qcoh-tilde-rules, ta tính $B \otimes_{\mathbb{Z}} \mathbb{Z}/12 = B/12B$. Các kết quả là $\mathbb{F}_2$, $\mathbb{Z}/4$, $\mathbb{Z}[1/2]/12 = \mathbb{Z}/3$ và $0$.
:::

::: solution exr:qcoh-zero-fibres
1. Nếu $\widetilde{M} = 0$ thì mọi thớ thặng dư là $0$. Ngược lại, các thớ $M_{\mathfrak{p}}$ của bó là hữu hạn sinh, và $M_{\mathfrak{p}}/\mathfrak{p}M_{\mathfrak{p}} = 0$. Theo bổ đề Nakayama, $M_{\mathfrak{p}} = 0$ với mọi $\mathfrak{p}$. Vậy $\widetilde{M} = 0$.
2. Mỗi phần tử của $\mathbb{Q}/\mathbb{Z}$ bị một số nguyên dương triệt tiêu, nên $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{Q} = 0$. Phép nhân với một số nguyên tố $p$ trên $\mathbb{Q}/\mathbb{Z}$ là toàn ánh. Vậy $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{F}_p = (\mathbb{Q}/\mathbb{Z})/p(\mathbb{Q}/\mathbb{Z}) = 0$. Môđun này khác $0$, nên phần 1 sai với các môđun không hữu hạn sinh.
:::

::: solution exr:qcoh-twists
1. Phép nhân cho một cấu xạ $\mathcal{O}(e - d) \otimes \mathcal{O}(d) \to \mathcal{O}(e)$ (@prop:qcoh-twist). Vậy một lát cắt $s$ của $\mathcal{O}(e - d)$ trên một tập mở cho cấu xạ $u \mapsto su$. Trên $U_i$, một cấu xạ $\mathcal{O}(d) \to \mathcal{O}(e)$ biến phần tử cơ sở $x_i^d$ thành $ax_i^e$ với một hàm $a$. Đây là phép nhân với $ax_i^{e - d}$. Vậy ánh xạ $\mathcal{O}(e - d) \to \mathcal{H}om(\mathcal{O}(d), \mathcal{O}(e))$ là một đẳng cấu trên mỗi $U_i$.
2. Cho $\mathcal{O}(d) \cong \mathcal{O}(e)$ với $d > e$. Lấy tích tensor với $\mathcal{O}(-d)$, ta được $\mathcal{O} \cong \mathcal{O}(e - d)$. Vế trái có các lát cắt $A \ne 0$. Vế phải chỉ có lát cắt $0$, vì $e - d < 0$ và $n \ge 1$. Đây là một mâu thuẫn.
3. Với $d, e \ge 0$, nó là toàn ánh: mỗi đơn thức bậc $d + e$ là tích của một đơn thức bậc $d$ và một đơn thức bậc $e$. Nếu $d < 0$ hoặc $e < 0$ thì vế trái là $0$. Khi đó ánh xạ là toàn ánh đúng khi $\Gamma(\mathcal{O}(d + e)) = 0$, tức là khi $d + e < 0$. Tóm lại, nó là toàn ánh khi $d, e \ge 0$ hoặc $d + e < 0$.
:::

::: solution exr:qcoh-square-map
1. Cấu xạ ứng với $k[t] \to k[x]$, $t \mapsto x^2$. Theo phần 3 của @prop:qcoh-tilde-rules, $f_\ast\mathcal{O}$ là bó của $k[t]$-môđun $k[x]$. Mỗi đa thức là $a(x^2) + b(x^2)x$ với đúng một cặp $a, b$. Vậy $1, x$ là một cơ sở. Vì $x \cdot 1 = x$ và $x \cdot x = t$, ma trận là
   $$ \begin{pmatrix} 0 & t \\ 1 & 0 \end{pmatrix} . $$
2. Bó chọc trời tại $x = 0$ là bó của $k[x]/(x)$. Xem như một $k[t]$-môđun, nó là $k[t]/(t)$, tức là bó chọc trời tại $t = 0$. Với $x = 1$ ta được $k[t]/(t - 1)$, tức là bó chọc trời tại $t = 1$.
3. Bó $\mathcal{F}$ ứng với một môđun hữu hạn sinh $N$ trên $k[x]$ (@prop:qcoh-finite-type). Các địa phương hóa của nó là tự do, nên $N$ không có xoắn. Theo @cor:snf-torsion-free, $N \cong k[x]^r$. Vậy $f_\ast\mathcal{F} \cong (f_\ast\mathcal{O})^r$ là tự do hạng $2r$.
:::

::: solution exr:qcoh-extension-by-zero
1. Các ánh xạ thu hẹp của $\mathcal{O}_X$ tôn trọng các iđêan $\mathcal{J}(V)$, vì $V' \subseteq V \subseteq U$ cho $V' \subseteq U$. Vậy $\mathcal{J}$ là một tiền bó iđêan. Cho $V = \bigcup V_i$ với các $V_i$ khác rỗng, và cho $s \in \mathcal{O}_X(V)$ có các thu hẹp $s_i \in \mathcal{J}(V_i)$. Ta phải chứng tỏ $s \in \mathcal{J}(V)$. Nếu $V \subseteq U$ thì điều này đúng theo định nghĩa. Nếu không, một $V_i$ nào đó không nằm trong $U$, nên $s_i = 0$. Đường thẳng là nguyên, nên $s = 0$. Do đó $\mathcal{J}$ là một bó con. Thớ của bó tại $x \in U$ là $\mathcal{O}_{X, x}$. Một điểm $x \notin U$ không có lân cận nào nằm trong $U$, nên thớ của bó tại đó là $0$.
2. Không gian $X$ là afin, và $\mathcal{J}(X) = 0$ vì $X \not\subseteq U$. Nếu $\mathcal{J}$ là tựa mạch lạc thì nó là $0$ theo @thm:qcoh-affine. Nhưng các thớ của bó này trên $U$ khác $0$.
3. Với $V \subseteq U$ ta có $V \cap Z = \varnothing$, nên $\mathcal{I}_Z(V) = \mathcal{O}_X(V) = \mathcal{J}(V)$. Với các $V$ khác ta có $\mathcal{J}(V) = 0$.
:::

::: solution exr:qcoh-onto-iso
1. Điều này có thể được kiểm tra trên các tập mở afin $V = \operatorname{Spec} A$ mà ở đó cả hai bó đều tự do. Ở đó $\varphi$ là một ma trận vuông $P$ trên $A$ với $r$ hàng. Ánh xạ $A^r \to A^r$ là toàn ánh (@cor:qcoh-sections-exact). Chọn các nghịch ảnh của các vectơ cơ sở. Chúng là các cột của một ma trận $Q$ với $PQ = 1$. Vậy $\det P \cdot \det Q = 1$, định thức của $P$ khả nghịch, và $P$ khả nghịch.
2. Trên $\operatorname{Spec}\mathbb{Z}$, phép nhân với $2$ trên $\mathcal{O}$ là đơn ánh và không phải là toàn ánh. Với hạng vô hạn, lấy phép dịch $(a_0, a_1, a_2, \dots) \mapsto (a_1, a_2, \dots)$ của $\mathcal{O}^{(\mathbb{N})}$ trên một lược đồ khác rỗng. Nó là toàn ánh, và hạt nhân của nó là $\mathcal{O}$.
:::

::: solution exr:qcoh-lean
Mathlib có hàm tử `tilde.functor R` từ các $R$-môđun đến các bó môđun trên $\operatorname{Spec} R$, và nó là cộng tính. Một hàm tử cộng tính bảo toàn các tổng trực tiếp hữu hạn, và dòng có `have` cho điều này với hai đối tượng. Khi đó `Functor.mapBiprod` là đẳng cấu cho tổng trực tiếp `M ⊞ N`.

```lean
import Mathlib.AlgebraicGeometry.Modules.Tilde

open CategoryTheory AlgebraicGeometry Limits

universe u

noncomputable example (R : CommRingCat.{u}) (M N : ModuleCat.{u} R) :
    (tilde.functor R).obj (M ⊞ N) ≅
      (tilde.functor R).obj M ⊞ (tilde.functor R).obj N :=
  have := preservesBinaryBiproducts_of_preservesBiproducts (tilde.functor R)
  (tilde.functor R).mapBiprod M N
```

Trên giấy: trên $D(f)$ các lát cắt là $(M \oplus N)_f = M_f \oplus N_f$, và đẳng cấu này tôn trọng các ánh xạ thu hẹp.
:::

::: solution exr:qcoh-random-strata
1. Cố định một điểm $v = (x, y)$. Ánh xạ $(a, b, c) \mapsto a + bx + cy$ từ $\mathbb{F}_p^3$ đến $\mathbb{F}_p$ là tuyến tính và toàn ánh. Vậy mỗi giá trị được nhận $p^2$ lần. Nếu $\Phi$ chạy qua mọi ma trận thì $\Phi(v)$ chạy qua tất cả $p^{mn}$ ma trận trên $\mathbb{F}_p$, mỗi ma trận với cùng một số lần. Vậy tỉ lệ các $\Phi$ có hạng $n - r$ tại $v$ là $N_{n - r}/p^{mn}$. Lấy tổng trên $p^2$ điểm, ta được khẳng định. Các điểm không độc lập, nhưng trung bình của một tổng là tổng của các trung bình.
2. Có một ma trận hạng $0$. Một ma trận khả nghịch có cột thứ nhất khác $0$, và cột thứ hai không phải là bội của cột thứ nhất. Vậy $N_2 = (p^2 - 1)(p^2 - p)$, và $N_1 = p^4 - 1 - N_2 = (p^2 - 1)(p + 1)$. Các trung bình với các hạng $0, 1, 2$ là $N_2/p^2$, $N_1/p^2$ và $1/p^2$:

   | $p$ | hạng $0$ | hạng $1$ | hạng $2$ |
   | --- | --- | --- | --- |
   | $3$ | $5.333$ | $3.556$ | $0.111$ |
   | $5$ | $19.200$ | $5.760$ | $0.040$ |
   | $7$ | $41.143$ | $7.837$ | $0.020$ |

3. Hàm `TestRandom` trong `examples/G13/modules` làm việc này với hàm `Strata`. Một lần chạy với một hạt giống cố định cho các trung bình sau:

   | $p$ | hạng $0$ | hạng $1$ | hạng $2$ |
   | --- | --- | --- | --- |
   | $3$ | $5.346$ | $3.534$ | $0.121$ |
   | $5$ | $19.241$ | $5.715$ | $0.044$ |
   | $7$ | $41.167$ | $7.811$ | $0.022$ |

   Tất cả chúng đều gần với các trung bình của phần 2.
:::

::: solution exr:qcoh-hom
1. Khẳng định là địa phương. Vậy ta có thể giả sử có một dãy khớp $\mathcal{O}_X^m \to \mathcal{O}_X^n \to \mathcal{F} \to 0$. Một cấu xạ từ $\mathcal{F}$ đến $\mathcal{G}$ trên một tập mở là một cấu xạ từ $\mathcal{O}^n$ mà hợp thành với $\mathcal{O}^m \to \mathcal{O}^n$ là $0$. Một cấu xạ $\mathcal{O}^n \to \mathcal{G}$ là một họ gồm $n$ lát cắt. Vậy dãy
   $$ 0 \to \mathcal{H}om(\mathcal{F}, \mathcal{G}) \to \mathcal{G}^n \to \mathcal{G}^m $$
   là khớp. Hạt nhân của một cấu xạ của các bó tựa mạch lạc là tựa mạch lạc (@prop:qcoh-operations).
2. Trên một lược đồ Noether địa phương, một bó mạch lạc là trình bày hữu hạn. Theo phần 1, một cách địa phương, bó này là một môđun con tựa mạch lạc của bó mạch lạc $\mathcal{G}^n$. Vậy nó là mạch lạc.
3. Một cấu xạ $\mathcal{O}^{(\mathbb{N})} \to \mathcal{O}$ trên $D(f)$ là một dãy các phần tử của $\mathbb{Z}[1/f]$. Vậy các lát cắt trên $X$ là $P = \prod_{\mathbb{N}}\mathbb{Z}$, và các lát cắt trên $D(2)$ là $\prod_{\mathbb{N}}\mathbb{Z}[1/2]$. Dãy $(1/2^n)_n$ không nằm trong $P[1/2]$, vì không có lũy thừa nào của $2$ khử được mọi mẫu số. Theo phần 3 của @thm:qcoh-affine, bó này không tựa mạch lạc.
:::

::: solution exr:qcoh-projection-formula
1. Cấu xạ đồng nhất của $f_\ast\mathcal{F}$ ứng với một cấu xạ $f^\ast f_\ast\mathcal{F} \to \mathcal{F}$ (@prop:qcoh-adjunction). Vậy ta có
   $$ f^\ast(f_\ast\mathcal{F} \otimes \mathcal{E}) \cong f^\ast f_\ast\mathcal{F} \otimes f^\ast\mathcal{E} \to \mathcal{F} \otimes f^\ast\mathcal{E} , $$
   và sự liên hợp cho cấu xạ cần tìm. Nó biến $s \otimes e$ thành $s \otimes f^\ast e$. Để thấy rằng nó là một đẳng cấu, ta có thể thay $Y$ bằng một tập mở mà ở đó $\mathcal{E}$ là tự do, và thay $X$ bằng nghịch ảnh của tập này. Cả hai vế giao hoán với các tổng trực tiếp hữu hạn theo $\mathcal{E}$. Vậy ta có thể lấy $\mathcal{E} = \mathcal{O}_Y$, và khi đó cấu xạ là đồng nhất của $f_\ast\mathcal{F}$.
2. Cho $\mathcal{F} = \mathcal{O}$. Ta có $f_\ast\mathcal{O} = \mathcal{O}$, vì các hàm trên $\mathbb{P}^n_{A_g}$ là $A_g$ với mỗi $g \in A$ (@prop:schm-projective-functions). Vậy $f_\ast f^\ast\widetilde{P} \cong \widetilde{P}$, và các lát cắt là $P$.
3. Ở đây $j_\ast\mathcal{O}_U = \mathcal{O}$ (câu hỏi 4 của @sec:qcoh-ideals). Vậy vế trái là $\kappa(0) \ne 0$. Thu hẹp của $\kappa(0)$ lên $U$ là $0$. Vậy vế phải là $0$. Bó $\kappa(0)$ không tự do địa phương.
:::

::: solution exr:qcoh-infinite-union
1. Trên $D(f)$, các lát cắt của $f_\ast\mathcal{O}_X$ là $\prod_n \mathbb{Z}[1/f]$. Như trong lời giải của @exr:qcoh-hom, dãy $(1/2^n)_n$ trên $D(2)$ không nằm trong $\left(\prod_n \mathbb{Z}\right)[1/2]$. Vậy bó không tựa mạch lạc.
2. Cấu xạ không tựa compact, vì nghịch ảnh $X$ của lược đồ afin $\operatorname{Spec}\mathbb{Z}$ là một hợp rời vô hạn của các tập mở khác rỗng. Cấu xạ là tựa tách. Thật vậy, với các tập mở afin $V, W \subseteq X$, mỗi $V \cap X_n$ và $W \cap X_n$ là afin, và chỉ hữu hạn tập trong số đó khác rỗng. Ngoài ra, giao của các tập mở afin của $\operatorname{Spec}\mathbb{Z}$ là afin.
3. Có. Các lát cắt trên $\operatorname{Spec}\mathbb{Z}$ là $M = \prod_n \mathbb{Z}/2$. Với $f \neq 0$ chẵn, các lát cắt trên $D(f)$ là $0$, và ta cũng có $M_f = 0$. Với $f$ lẻ, cả hai đều là $M$, vì $f$ tác động như đồng nhất trên $\mathbb{Z}/2$. Với $f = 0$, cả hai đều là $0$. Vậy điều kiện của @thm:qcoh-affine đúng với các tập $D(f)$, và bó này là $\widetilde{M}$. Do đó giả thiết của @thm:qcoh-direct-image không cần thiết với mỗi bó riêng lẻ.
:::

::: solution exr:qcoh-large-degrees
1. Mọi bậc trong $S$ ít nhất là $0$. Vậy $S_cM_d \subseteq M_{c + d} \subseteq M_{\ge e}$ với $d \ge e$. Hàm tử đến các bó là khớp, nên bó của $M_{\ge e}$ là một môđun con của $\widetilde{M}$. Trên $U_i$, một lát cắt $m/x_i^d$ với $m \in M_d$ cũng là $x_i^rm/x_i^{d + r}$, và $x_i^rm \in M_{\ge e}$ với $d + r \ge e$. Vậy cả hai có cùng các lát cắt trên $U_i$.
2. Nếu $M_d = 0$ với $d \ge e$ thì $M_{\ge e} = 0$, và $\widetilde{M} = 0$ theo phần 1. Ngược lại, cho $\widetilde{M} = 0$, tức là $M_{(x_i)} = 0$ với mọi $i$. Phần bậc $d$ của $M_{x_i}$ là $x_i^dM_{(x_i)}$, nên $M_{x_i} = 0$. Cho $m_1, \dots, m_q$ là các phần tử sinh thuần nhất của $M$ có các bậc $d_1, \dots, d_q$. Có một $r \ge 1$ sao cho $x_i^rm_l = 0$ với mọi $i$ và $l$. Mỗi phần tử của $M_d$ là một tổ hợp trên $A$ của các tích $x^am_l$ với $|a| = d - d_l$. Nếu $d - d_l > (n + 1)(r - 1)$ thì một số mũ nào đó trong $a$ ít nhất là $r$, và tích là $0$. Vậy $M_d = 0$ với mọi $d$ đủ lớn.
3. Các iđêan $(x_0)$ và $(x_0^2, x_0x_1)$ trùng nhau trong mọi bậc $d \ge 2$, và chúng khác nhau trong bậc $1$. Cả hai cho điểm $(0 : 1)$. Với khẳng định thứ hai, cho $M = \bigoplus_{e \ge 0} S/(x_0, \dots, x_n)$, trong đó hạng tử thứ $e$ được đặt vào bậc $e$. Mỗi $x_i$ triệt tiêu $M$, nên $\widetilde{M} = 0$. Nhưng $M_d = A$ với mọi $d \ge 0$, và môđun này khác $0$ khi $A \ne 0$.
:::

::: solution exr:qcoh-many-extensions
1. Đặt $\mathfrak{m} = (x, y)$. Với mỗi $n \ge 0$, bó của iđêan $\mathfrak{m}^n$ là mạch lạc. Trên $D(x)$ và trên $D(y)$, iđêan này chứa một phần tử khả nghịch, nên thu hẹp lên $U$ là $\mathcal{O}_U$. Thớ thặng dư tại gốc tọa độ là $\mathfrak{m}^n/\mathfrak{m}^{n + 1}$, với cơ sở gồm $n + 1$ đơn thức bậc $n$. Vậy các hạng tại gốc tọa độ khác nhau, và không có hai bó nào trong các bó này đẳng cấu với nhau.
2. Sự liên hợp cho một cấu xạ $\mathcal{E} \to j_\ast(\mathcal{E}|_U)$. Tính đẳng cấu có thể được kiểm tra một cách địa phương trên $X$, nên ta có thể thu hẹp lên một tập $D(f)$ mà ở đó $\mathcal{E}$ là tự do. Nhờ các tổng trực tiếp hữu hạn, trường hợp $\mathcal{E} = \mathcal{O}$ là đủ. Khi đó khẳng định là $\mathcal{O}(D(f) \cap U) = A_f$ với $A = k[x, y]$. Tập $D(f) \cap U$ là $D(fx) \cup D(fy)$. Vậy các lát cắt là $A_{fx} \cap A_{fy}$ trong trường $k(x, y)$. Cho $a/x^n = b/y^m$ với $a, b \in A_f$. Khi đó $y^ma = x^nb$ trong miền phân tích duy nhất $A_f$. Trong miền này, $x$ là một phần tử nguyên tố hoặc khả nghịch, và nó không chia hết $y$ nếu nó là nguyên tố. Vậy $x^n$ chia hết $a$, và phần tử đang xét nằm trong $A_f$.

   Nếu $\mathcal{E}$ và $\mathcal{E}'$ là hai cách mở rộng của một bó $\mathcal{G}$ trên $U$, cả hai đều tự do địa phương có hạng hữu hạn, thì cả hai đẳng cấu với $j_\ast\mathcal{G}$.
:::

::: hint exr:qcoh-curve-splitting
Với phần 3, hãy dựng một cấu xạ $\mathcal{F} \to i_{z\ast}T_z$ từ một ánh xạ tuyến tính trên các thớ của bó tại $z$. Các vành địa phương tại các điểm đóng là các vành định giá rời rạc, và ở đó phần xoắn tách ra thành một hạng tử trực tiếp.
:::

::: solution exr:qcoh-curve-splitting
Một điểm đóng $z$ không phải là điểm tổng quát $\eta$. Vậy $\mathcal{O}_{X, z}$ là một miền nguyên Noether đóng nguyên, và số chiều của nó là $1$. Theo @thm:dede-dvr nó là một vành định giá rời rạc, và do đó nó là một miền iđêan chính.

1. Cho $U = \operatorname{Spec} A$ và $M = \Gamma(U, \mathcal{F})$. Một phần tử $m \in M$ là xoắn nếu $am = 0$ với một $a \ne 0$ nào đó trong $A$. Các phần tử xoắn tạo thành một môđun con $M'$. Với $f \ne 0$ ta có $(M_f)' = (M')_f$: nếu $a/f^i$ triệt tiêu $m/f^j$ và $a \ne 0$ thì $f^lam = 0$ với một $l$ nào đó, nên $m \in M'$. Với $V$ mở và khác rỗng, gọi $\mathcal{T}(V)$ là tập các lát cắt của $\mathcal{F}$ trên $V$ có mầm $0$ tại $\eta$. Đây là một bó con, và trên một $U$ afin nó là môđun con xoắn. Vậy $\mathcal{T}$ là tựa mạch lạc theo phần 3 của @thm:qcoh-affine. Nó là mạch lạc, vì $X$ là Noether. Tương tự, $\mathcal{T}_x$ là phần xoắn của $\mathcal{F}_x$ với mỗi điểm $x$. Vậy các thớ của bó $\mathcal{F}/\mathcal{T}$ là hữu hạn sinh và không có xoắn. Tại $\eta$, thớ của bó là một không gian vectơ. Tại $z$, nó là một môđun trên một miền iđêan chính, nên nó là tự do theo @cor:snf-torsion-free. Theo @prop:qcoh-free-modules, $\mathcal{F}/\mathcal{T}$ là tự do địa phương.
2. Ta có $\mathcal{T}_\eta = 0$. Vậy giá của $\mathcal{T}$ là một tập đóng không chứa $\eta$ (@thm:qcoh-semicontinuous). Nó có hữu hạn thành phần bất khả quy, và vì $\dim X = 1$ nên mỗi thành phần là một điểm đóng. Gọi $z_1, \dots, z_q$ là các điểm này. Các ánh xạ đến các mầm cho một cấu xạ từ $\mathcal{T}$ đến tổng trực tiếp của các $i_{z_l\ast}T_{z_l}$. Thớ của bó chọc trời tại $z_l$ là $T_{z_l}$ tại $z_l$ và $0$ ở những chỗ khác, vì $z_l$ là đóng. Vậy cấu xạ này là một đẳng cấu trên mọi thớ của bó.
3. Theo @cor:snf-torsion-split có một ánh xạ tuyến tính $r_z : \mathcal{F}_z \to T_z$ là đồng nhất trên $T_z$. Với mỗi tập mở $V$ chứa $z$, ánh xạ $s \mapsto r_z(s_z)$ cho một cấu xạ $\mathcal{F} \to i_{z\ast}T_z$. Tổng trên $z_1, \dots, z_q$ là một cấu xạ $r : \mathcal{F} \to \mathcal{T}$ theo phần 2. Nó là đồng nhất trên $\mathcal{T}$, vì trên các thớ của bó nó là như vậy. Do đó $\mathcal{F} = \mathcal{T} \oplus \ker r$, và $\ker r \cong \mathcal{F}/\mathcal{T}$.
4. Cho $A = k[t^2, t^3]$ và $\mathfrak{m} = (t^2, t^3)$. Bó của $\mathfrak{m}$ không có xoắn. Tại điểm tổng quát, nó có hạng $1$. Thớ thặng dư tại điểm ứng với $\mathfrak{m}$ là $\mathfrak{m}/\mathfrak{m}^2$, với $\mathfrak{m}^2 = (t^4, t^5, t^6)$. Vậy hạng là $2$ tại đó, và bó không tự do địa phương.
:::

::: hint exr:qcoh-line-bundles-sum
Trong phần 4, giả sử có một hệ thức $\sum c_i s^{d_i}e_i \in sM_1$. Chọn $l$ với $c_l \ne 0$ và $d_l$ lớn nhất có thể, rồi thay $e_l$ bằng $\sum c_i t^{d_l - d_i}e_i$.
:::

::: solution exr:qcoh-line-bundles-sum
1. Vành $\Gamma(U_0, \mathcal{O}) = k[t]$ là một miền iđêan chính. Môđun $M_0$ là hữu hạn sinh (@prop:qcoh-finite-type), và các địa phương hóa của nó là tự do hạng $r$. Vậy nó không có xoắn, và theo @cor:snf-torsion-free nó là tự do. Điều tương tự đúng với $M_1$ trên $k[s]$. Ngoài ra $L = M_0[1/t] = M_1[1/s]$ là tự do hạng $r$ trên $R = k[t, 1/t]$.
2. Vì $e \in M_1[1/s]$, ta có $s^de \in M_1$ với mọi $d$ đủ lớn. Nếu $s^de \in M_1$ thì cũng có $s^{d + 1}e \in M_1$. Cho $e$ có các tọa độ $u_1, \dots, u_r \in R$ theo một cơ sở của $M_1$. Có một $u_i$ khác $0$. Nếu $d$ âm và $|d|$ lớn thì $s^du_i$ không nằm trong $k[s]$. Vậy có một $d$ nhỏ nhất.
3. Cho $g_1, \dots, g_r$ là một cơ sở của $M_1$. Gọi $C$ là ma trận trên $R$ viết $e_1, \dots, e_r$ theo cơ sở này. Cả hai họ đều là cơ sở của $L$ trên $R$. Vậy $\det C$ là một phần tử khả nghịch của $R$, tức là $\det C = cs^{N}$ với $c \in k^\times$ và $N \in \mathbb{Z}$. Với một cơ sở khác của $M_0$, định thức được nhân với một phần tử khả nghịch của $k[t]$, tức là một phần tử của $k^\times$. Vậy $N$ không phụ thuộc vào cơ sở. Các phần tử $h_i = s^{d_i}e_i$ nằm trong $M_1$. Ma trận của chúng có các phần tử trong $k[s]$ và có định thức $cs^{N + \sum d_i}$. Vậy $\sum d_i \ge -N$ với mỗi cơ sở. Một tập khác rỗng các số nguyên có một cận dưới thì có một phần tử nhỏ nhất.
4. Giả sử $\sum c_ih_i \in sM_1$ với $c_i \in k$, không đồng thời bằng $0$. Chọn $l$ với $c_l \ne 0$ sao cho $d_l$ là lớn nhất có thể trong các $d_i$ với $c_i \ne 0$. Đặt
   $$ e_l' = \sum_{c_i \neq 0} c_i\,t^{d_l - d_i}\,e_i . $$
   Các số mũ ít nhất là $0$, nên $e_l' \in M_0$. Hệ số của $e_l$ là $c_l \ne 0$. Vậy $e_l'$ và các $e_i$ khác là một cơ sở của $M_0$. Nhưng $s^{d_l}e_l' = \sum c_is^{d_i}e_i \in sM_1$, nên $s^{d_l - 1}e_l' \in M_1$ và $\delta(e_l') < d_l$. Cơ sở mới có tổng nhỏ hơn, và đây là một mâu thuẫn. Vậy các $h_i$ độc lập trong $M_1/sM_1$, một không gian vectơ số chiều $r$ trên $k$. Do đó ma trận của các $h_i$ khả nghịch tại $s = 0$. Định thức $cs^{N + \sum d_i}$ của nó khác $0$ tại $s = 0$, nên $N + \sum d_i = 0$, và định thức là hằng số $c \ne 0$. Vậy $h_1, \dots, h_r$ là một cơ sở của $M_1$.
5. *Sự tồn tại.* Trên $U_0$ bó $\mathcal{E}$ có cơ sở $e_i$, và trên $U_1$ nó có cơ sở $s^{d_i}e_i = t^{-d_i}e_i$. Vậy nó là tổng trực tiếp của các môđun con $\mathcal{L}_i$ mà các phần tử này sinh ra. Bó $\mathcal{O}(m)$ có cơ sở $x_0^m$ trên $U_0$ và $x_1^m = t^mx_0^m$ trên $U_1$. Vậy $\mathcal{L}_i \cong \mathcal{O}(-d_i)$, và $m_i = -d_i$.

   *Tính duy nhất.* Theo @thm:qcoh-sections, số chiều của $\Gamma(\mathbb{P}^1_k, \mathcal{E}(j))$ là $h(j) = \sum_i \max(m_i + j + 1, 0)$. Với $g(u) = \max(u + 1, 0)$, số $g(u) - 2g(u - 1) + g(u - 2)$ là $1$ với $u = 0$, và là $0$ với mọi số nguyên $u$ khác. Vậy $h(j) - 2h(j - 1) + h(j - 2)$ là số các $i$ với $m_i = -j$. Bó xác định $h$, và $h$ xác định các $m_i$ sai khác thứ tự của chúng.
:::

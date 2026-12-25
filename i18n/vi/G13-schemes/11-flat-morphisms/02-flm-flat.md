---
title: "Các cấu xạ phẳng"
source: content/G13-schemes/11-flat-morphisms/02-flm-flat.md
source_hash: "33efadad"
translator: agent
reviewed_by: ""
---

## Định nghĩa trên các thớ của bó

Cho $f : X \to S$ là một cấu xạ của các lược đồ và $x \in X$ với $s = f(x)$. Đồng cấu $f^\flat_x : \mathcal{O}_{S,s} \to \mathcal{O}_{X,x}$ làm cho thớ tại $x$ của mỗi $\mathcal{O}_X$-môđun trở thành một môđun trên $\mathcal{O}_{S,s}$.

::: definition def:flm-flat (Cấu xạ phẳng)
Một bó $\mathcal{F}$ các $\mathcal{O}_X$-môđun là *phẳng trên $S$ tại $x$* nếu $\mathcal{F}_x$ là một môđun phẳng trên $\mathcal{O}_{S,f(x)}$. Nó là *phẳng trên $S$* nếu điều này đúng tại mỗi $x \in X$. Cấu xạ $f$ là một **cấu xạ phẳng** nếu $\mathcal{O}_X$ phẳng trên $S$. Trong trường hợp này ta cũng gọi các thớ $X_s$, với $s \in S$, là một **họ phẳng** trên $S$.
:::

::: lean def:flm-flat
:::

Để tính toán, ta cần các vành của các tập mở afin.

::: proposition prop:flm-affine (Phép thử afin) {lean="none: Mathlib chỉ có phát biểu cho bó cấu trúc, không có cho một bó tựa nhất quán"}
Cho $f : X \to S$ là một cấu xạ và $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Các điều sau tương đương.

1. Bó $\mathcal{F}$ phẳng trên $S$.
2. Với mọi tập mở afin $U \subseteq X$ và $V \subseteq S$ có $f(U) \subseteq V$, môđun $\mathcal{F}(U)$ phẳng trên $\mathcal{O}_S(V)$.
3. Có các tập mở afin $U_i$ phủ $X$, và các tập mở afin $V_i \supseteq f(U_i)$ của $S$, sao cho mỗi $\mathcal{F}(U_i)$ phẳng trên $\mathcal{O}_S(V_i)$.
:::

::: proof
Cho $U = \operatorname{Spec} B$ và $V = \operatorname{Spec} A$ với $f(U) \subseteq V$, và $M = \mathcal{F}(U)$. Một điểm $x \in U$ là một iđêan nguyên tố $\mathfrak{q}$ của $B$. Nó nằm trên một iđêan nguyên tố $\mathfrak{p}$ của $A$, và $\mathcal{F}_x = M_{\mathfrak{q}}$. Ta chứng minh rằng $M$ phẳng trên $A$ khi và chỉ khi $M_{\mathfrak{q}}$ phẳng trên $A_{\mathfrak{p}}$ với mọi $\mathfrak{q}$. Điều này chứng minh mệnh đề, vì điều kiện 1 chỉ liên quan đến các điểm.

Cho $N' \to N$ là một đồng cấu đơn ánh của các $A$-môđun, và gọi $K$ là hạt nhân của $N' \otimes_A M \to N \otimes_A M$. Đây là một đồng cấu của các $B$-môđun, nên $K$ là một $B$-môđun. Phép địa phương hóa là khớp, nên $K_{\mathfrak{q}}$ là hạt nhân của
$$ N' \otimes_A M_{\mathfrak{q}} \to N \otimes_A M_{\mathfrak{q}} . $$ {#eq:flm-stalk-kernel}
Các phần tử của $A \setminus \mathfrak{p}$ tác động lên $M_{\mathfrak{q}}$ như các phần tử khả nghịch. Vậy @eq:flm-stalk-kernel cũng là ánh xạ $N'_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{q}} \to N_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{q}}$.

Nếu mọi $M_{\mathfrak{q}}$ đều phẳng trên $A_{\mathfrak{p}}$ thì mọi $K_{\mathfrak{q}}$ đều là $0$, vì $N'_{\mathfrak{p}} \to N_{\mathfrak{p}}$ là đơn ánh. Vậy $K = 0$ (@prop:lclz-exact-local), và $M$ phẳng. Ngược lại, cho $M$ phẳng trên $A$, và cho $N' \to N$ là một đồng cấu đơn ánh của các $A_{\mathfrak{p}}$-môđun. Khi đó $N'_{\mathfrak{p}} = N'$ và $N_{\mathfrak{p}} = N$. Với $N' \to N$ xem như một đồng cấu của các $A$-môđun, ta có $K = 0$, nên $K_{\mathfrak{q}} = 0$. Do đó $M_{\mathfrak{q}}$ phẳng trên $A_{\mathfrak{p}}$.
:::

Với $X = \operatorname{Spec} B$ và $S = \operatorname{Spec} A$, cấu xạ là phẳng khi và chỉ khi $A \to B$ là một đồng cấu vành phẳng (@def:flt-flat-hom). Vậy mọi ví dụ của A7 đều là ví dụ ở đây. Các không gian afin $\mathbb{A}^n_S$ và các không gian xạ ảnh $\mathbb{P}^n_S$ là phẳng trên $S$, vì các vành đa thức là tự do. Mỗi cấu xạ đến phổ của một trường đều phẳng.

## Hợp thành và phép đổi cơ sở

::: proposition prop:flm-permanence (Hợp thành và phép đổi cơ sở)
1. Các phép nhúng mở là phẳng. Nếu $f : X \to Y$ phẳng tại $x$ và $g : Y \to S$ phẳng tại $f(x)$ thì $g \circ f$ phẳng tại $x$.
2. Cho $X \to S$ là một cấu xạ và $\mathcal{F}$ là một bó tựa mạch lạc trên $X$ phẳng trên $S$. Với mỗi cấu xạ $T \to S$, kéo lùi của $\mathcal{F}$ lên $X_T = X \times_S T$ là phẳng trên $T$. Nói riêng, nếu $X \to S$ phẳng thì $X_T \to T$ phẳng.
:::

::: proof
1. Một phép nhúng mở cho các đẳng cấu trên các thớ của bó. Khẳng định thứ hai là phần 2 của @prop:flt-base-change cho các thớ $\mathcal{O}_{S,g(f(x))} \to \mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x}$.
2. Lược đồ $X_T$ được phủ bởi các tập afin $\operatorname{Spec} B \otimes_A A'$, trong đó $\operatorname{Spec} B \subseteq X$ và $\operatorname{Spec} A' \subseteq T$ được ánh xạ vào $\operatorname{Spec} A \subseteq S$. Trên một tập như vậy, kéo lùi ứng với môđun $M \otimes_B (B \otimes_A A') = M \otimes_A A'$ với $M = \mathcal{F}(\operatorname{Spec} B)$. Môđun này phẳng trên $A'$ theo phần 1 của @prop:flt-base-change.
:::

::: lean prop:flm-permanence
:::

Một cấu xạ phẳng không nhất thiết đi qua mọi điểm của đáy.

::: definition def:flm-faithfully-flat (Cấu xạ phẳng trung thành)
Một cấu xạ của các lược đồ là một **cấu xạ phẳng trung thành** nếu nó phẳng và toàn ánh.
:::

::: lean def:flm-faithfully-flat
:::

Theo @thm:flt-faithful, $\operatorname{Spec} B \to \operatorname{Spec} A$ là phẳng trung thành khi và chỉ khi $B$ là một $A$-môđun phẳng trung thành. Các cấu xạ toàn ánh vẫn là toàn ánh qua phép đổi cơ sở (@exr:fpr-surjective), nên các cấu xạ phẳng trung thành cũng vậy.

::: example ex:flm-half (Phẳng và không phẳng trung thành)
Cấu xạ $\operatorname{Spec}\mathbb{Z}[1/2] \to \operatorname{Spec}\mathbb{Z}$ là phẳng, và nó bỏ sót điểm $(2)$. Vậy nó không phẳng trung thành. Môđun $N = \mathbb{Z}/2$ trở thành $N \otimes \mathbb{Z}[1/2] = 0$, và ta không thể thấy nó ở phía trên. Bây giờ lấy $B = \mathbb{Z}[1/2] \times \mathbb{Z}[1/3]$. Phổ của nó là hợp rời của các tập mở $D(2)$ và $D(3)$, hai tập này phủ $\operatorname{Spec}\mathbb{Z}$. Vậy $\mathbb{Z} \to B$ là phẳng trung thành. Theo cùng cách đó, mỗi phủ mở của một lược đồ cho một cấu xạ phẳng trung thành từ hợp rời của các thành viên của phủ.
:::

## Các họ trên một đường cong

Trên một đường cong, ta có thể nhìn thấy tính phẳng. Cho $C$ là một lược đồ Noether nguyên, chính quy với số chiều $1$ (@def:smo-regular), với điểm tổng quát $\eta$. Các ví dụ là $\mathbb{A}^1_k$, $\mathbb{P}^1_k$, $\operatorname{Spec}\mathbb{Z}$ và phổ của một vành định giá rời rạc. Mỗi tập mở afin khác rỗng của $C$ là $\operatorname{Spec} A$ với một miền Dedekind $A$. Thật vậy, các vành địa phương của $A$ là các trường hoặc các vành định giá rời rạc (@prop:rlr-dimension-one), nên $A$ đóng nguyên (@prop:intx-normal-local).

::: proposition prop:flm-curve (Phẳng trên một đường cong chính quy) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to C$ là một cấu xạ đến một lược đồ $C$ như trên.

1. Cho $X$ nguyên. Khi đó $f$ phẳng khi và chỉ khi $f(X)$ trù mật trong $C$.
2. Cho $X$ là Noether địa phương. Khi đó $f$ phẳng khi và chỉ khi với mỗi tập mở afin $\operatorname{Spec} B$ của $X$, mọi iđêan nguyên tố liên kết của $B$ được ánh xạ đến $\eta$.
3. Cho $X$ là Noether địa phương và rút gọn. Khi đó $f$ phẳng khi và chỉ khi mỗi thành phần bất khả quy của $X$ có ảnh trù mật trong $C$.
:::

::: proof
Theo @prop:flm-affine, ta có thể làm việc trên các tập mở afin $\operatorname{Spec} B \ne \varnothing$ của $X$ được ánh xạ vào $\operatorname{Spec} A \subseteq C$. Theo @prop:flt-dedekind, $B$ phẳng trên $A$ khi và chỉ khi không có phần tử khác không $a \in A$ nào là ước của không trên $B$. Ở đây một iđêan nguyên tố của $B$ được ánh xạ đến $\eta$ nếu nó không chứa ảnh của phần tử khác không $a \in A$ nào.

1. Lúc này $B$ là một miền nguyên, nên điều kiện nói rằng $A \to B$ là đơn ánh. Điều này có nghĩa là iđêan nguyên tố $(0)$ của $B$, tức là điểm tổng quát $\xi$ của $X$, được ánh xạ đến $\eta$. Vì $f(X) \subseteq \overline{\{f(\xi)\}}$, điều này đúng khi và chỉ khi $f(X)$ trù mật.
2. Các ước của không trên $B$ là các phần tử của các iđêan nguyên tố liên kết (@thm:pdec-zero-divisors). Vậy điều kiện nói rằng không có iđêan nguyên tố liên kết nào chứa ảnh của một phần tử khác không $a$. Các iđêan nguyên tố liên kết tương thích với phép địa phương hóa (@prop:pdec-ass-exact), nên chỉ cần thử các thành viên của một phủ afin.
3. Trong một vành Noether rút gọn $B$, giao của các iđêan nguyên tố tối tiểu $\mathfrak{q}_1, \dots, \mathfrak{q}_r$ là $0$. Vậy $B$ là một môđun con của $\prod_i B/\mathfrak{q}_i$, và các iđêan nguyên tố liên kết là các iđêan tối tiểu (@prop:pdec-ass-exact). Đó là các điểm tổng quát của các thành phần gặp $\operatorname{Spec} B$. Như trong phần 1, một thành phần có ảnh trù mật khi và chỉ khi điểm tổng quát của nó được ánh xạ đến $\eta$.
:::

@fig:flm-curve cho thấy phần 3 thất bại như thế nào: một thành phần nằm trong một thớ thì không nằm trong giới hạn của các thớ khác.

::: figure fig:flm-curve {fig=g13-flm-curve width=0.95}
Hai mặt trên đường thẳng $t$. Bên trái: mặt $xy = t$ là bất khả quy, và nó phẳng trên đường thẳng. Bên phải: mặt $ty = 0$ có hai thành phần. Mặt phẳng $t = 0$ nằm trong một thớ, nên mặt này không phẳng trên đường thẳng. Các đường đậm là các thớ.
:::

::: example ex:flm-embedded (Một thành phần mà bạn không nhìn thấy)
Cho $B = k[t, y]/(ty, y^2)$. Phổ của $B$ có các điểm của đường thẳng $t$, và $B_{\mathrm{red}} = k[t]$ phẳng trên $k[t]$. Nhưng $y \neq 0$ và $ty = 0$, nên $B$ không phẳng. Các iđêan nguyên tố liên kết của $B$ là $(y)$ và $(t, y)$, và iđêan thứ hai là một điểm nhúng trên $t = 0$.
:::

Mệnh đề này cần một đường cong chính quy. Phép chuẩn hóa của một đường cong có điểm nút là một cấu xạ của các đường cong nguyên, và nó hữu hạn và toàn ánh, nhưng nó không phẳng (@exr:flm-node). Mệnh đề cũng cần số chiều $1$, như phép nổ cho thấy.

::: check chk:flm-flat
1. Một phép nhúng đóng $\operatorname{Spec} A/I \to \operatorname{Spec} A$ có phẳng không, với $A = \mathbb{Z}$ và $I = (6)$? Còn với $A = \mathbb{Z} \times \mathbb{Z}$ và $I = 0 \times \mathbb{Z}$ thì sao?
2. Với những $n \ge 0$ nào thì $\operatorname{Spec}\mathbb{Z}[x]/(nx - 1) \to \operatorname{Spec}\mathbb{Z}$ là phẳng, và với những $n$ nào thì nó là phẳng trung thành?
3. Lược đồ $\operatorname{Spec} k[t, x, y]/(txy)$ có những thành phần nào? Nó có phẳng trên đường thẳng $t$ không?
4. Cho $X \to S$ phẳng và $T \to S$ là một phép nhúng đóng. Cấu xạ $X_T \to X$ có phẳng không?
:::

---
title: Tính duy nhất, phép hợp thành và giới hạn
source: content/F6-category-theory/06-adjunctions/05-adj-preserves.md
source_hash: "a4352ddb"
translator: agent
reviewed_by: ""
---

Mục này chứng minh ba sự kiện tổng quát. Một hàm tử có nhiều nhất một liên hợp trái, sai khác đẳng cấu. Các phép liên hợp hợp thành được. Một liên hợp phải bảo toàn giới hạn, và một liên hợp trái bảo toàn đối giới hạn. Sự kiện thứ ba là phép thử chính cho sự tồn tại của một liên hợp.

## Liên hợp là duy nhất

::: theorem thm:adj-unique (Liên hợp là duy nhất)
Cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử có hai liên hợp trái $F$ và $F'$, với các đơn vị $\eta$ và $\eta'$. Khi đó có đúng một đẳng cấu tự nhiên $\theta \colon F \Rightarrow F'$ với $G(\theta_X) \circ \eta_X = \eta'_X$ với mỗi vật $X$. Tương tự, hai liên hợp phải của một hàm tử đẳng cấu tự nhiên với nhau.
:::

::: proof
Theo @thm:adj-universal-arrows, $(F(X), \eta_X)$ và $(F'(X), \eta'_X)$ đều là các mũi tên phổ dụng từ $X$ tới $G$. Vậy có đúng một $\theta_X \colon F(X) \to F'(X)$ với $G(\theta_X) \circ \eta_X = \eta'_X$, và đúng một $\theta'_X \colon F'(X) \to F(X)$ với $G(\theta'_X) \circ \eta'_X = \eta_X$. Khi đó $G(\theta'_X \circ \theta_X) \circ \eta_X = \eta_X$, và $1_{F(X)}$ có cùng tính chất đó, nên $\theta'_X \circ \theta_X = 1_{F(X)}$ theo tính duy nhất. Tương tự $\theta_X \circ \theta'_X = 1_{F'(X)}$, và $\theta_X$ là một đẳng cấu.

Về tính tự nhiên, cho $u \colon X \to X'$. Theo tính tự nhiên của $\eta$ và $\eta'$,
$$ G(F'(u) \circ \theta_X) \circ \eta_X = G(F'(u)) \circ \eta'_X = \eta'_{X'} \circ u , $$
$$ G(\theta_{X'} \circ F(u)) \circ \eta_X = G(\theta_{X'}) \circ \eta_{X'} \circ u = \eta'_{X'} \circ u . $$
Cả $F'(u) \circ \theta_X$ và $\theta_{X'} \circ F(u)$ đều là các cấu xạ $h \colon F(X) \to F'(X')$ với $G(h) \circ \eta_X = \eta'_{X'} \circ u$, nên chúng bằng nhau. Phát biểu cho liên hợp phải là phát biểu đối ngẫu, với các mũi tên phổ dụng từ $F$ tới các vật $Y$.
:::

::: lean thm:adj-unique
:::

Vậy ta có thể nói về liên hợp trái của một hàm tử. Mỗi cách mô tả một liên hợp trái cho cùng một vật, sai khác một đẳng cấu duy nhất tương thích với các đơn vị. Chẳng hạn, nhóm abel tự do trên $S$ có thể dựng thành $\mathbb{Z}^{(S)}$, thành nhóm tự do modulo nhóm con hoán tử của nó, hoặc thành $\mathbb{Z}$-môđun tự do trên $S$. @thm:adj-unique nói rằng ba cách dựng này trùng nhau, không cần tính toán gì, một khi đã biết mỗi cách là một liên hợp trái của cùng một hàm tử quên.

## Các phép liên hợp hợp thành được

::: proposition prop:adj-compose (Hợp thành của các phép liên hợp)
Cho $F \colon \mathcal{C} \to \mathcal{D}$ và $F' \colon \mathcal{D} \to \mathcal{E}$ là các hàm tử có các phép liên hợp $F \dashv G$ và $F' \dashv G'$. Khi đó $F' \circ F \dashv G \circ G'$, qua song ánh
$$ \mathcal{E}(F'(F(X)), Z) \xrightarrow{\ \varphi'\ } \mathcal{D}(F(X), G'(Z)) \xrightarrow{\ \varphi\ } \mathcal{C}(X, G(G'(Z))) . $$
:::

::: proof
Hợp thành của hai song ánh là một song ánh. Với $u \colon X_1 \to X$, $h \colon F'(F(X)) \to Z$ và $k \colon Z \to Z_1$, @eq:adj-natural cho $\varphi'$, với $F(u)$ ở vị trí của $u$, cho $\varphi'(k \circ h \circ F'(F(u))) = G'(k) \circ \varphi'(h) \circ F(u)$. Khi đó @eq:adj-natural cho $\varphi$, với $G'(k)$ ở vị trí của $k$, cho
$$ \varphi(\varphi'(k \circ h \circ F'(F(u)))) = G(G'(k)) \circ \varphi(\varphi'(h)) \circ u , $$
chính là @eq:adj-natural cho hợp thành.
:::

::: lean prop:adj-compose
:::

Ba ví dụ cho thấy @prop:adj-compose và @thm:adj-unique phối hợp với nhau thế nào.

1. Hàm tử nhóm tự do $F \colon \mathsf{Set} \to \mathsf{Grp}$ là liên hợp trái của hàm tử quên $U$, và abel hóa là liên hợp trái của phép bao hàm $I \colon \mathsf{Ab} \to \mathsf{Grp}$ (@prop:adj-abelianization). Vậy $S \mapsto F(S)^{\mathrm{ab}}$ là liên hợp trái của $U \circ I$, hàm tử quên của các nhóm abel. Nhóm abel tự do $\mathbb{Z}^{(S)}$ là liên hợp trái của cùng hàm tử đó (@ex:adj-free-three). Theo @thm:adj-unique, $F(S)^{\mathrm{ab}} \cong \mathbb{Z}^{(S)}$, qua đẳng cấu gửi lớp của mỗi chữ cái $s$ tới $e_s$.
2. Vành nhóm là liên hợp trái của nhóm các phần tử khả nghịch (@sec:adj-gallery), nên $S \mapsto \mathbb{Z}[F(S)]$ là liên hợp trái của $R \mapsto R^{\times}$, xem như một tập. Một đồng cấu vành $\mathbb{Z}[F(S)] \to R$ là một ánh xạ từ $S$ tới các phần tử khả nghịch của $R$. Với $S = \{x\}$, $F(S) \cong \mathbb{Z}$, và vành $\mathbb{Z}[\mathbb{Z}]$ là vành các đa thức Laurent $\mathbb{Z}[x, x^{-1}]$, mà các đồng cấu của nó tới một vành giao hoán $R$ là các phần tử khả nghịch của $R$.
3. Với các tập $Y$ và $Y'$, hàm tử $(- \times Y) \times Y'$ là liên hợp trái của $((-)^{Y'})^Y$, theo @prop:adj-exponential dùng hai lần. Nó đẳng cấu với $- \times (Y \times Y')$, là liên hợp trái của $(-)^{Y \times Y'}$. Theo @thm:adj-unique cho liên hợp phải, $(Z^{Y'})^Y \cong Z^{Y \times Y'}$, tự nhiên theo $Z$.

## Liên hợp phải bảo toàn giới hạn

::: theorem thm:adj-preserves-limits (Liên hợp phải bảo toàn giới hạn)
Cho $F \dashv G$ là một phép liên hợp, với $G \colon \mathcal{D} \to \mathcal{C}$. Khi đó $G$ bảo toàn mọi giới hạn tồn tại trong $\mathcal{D}$, và $F$ bảo toàn mọi đối giới hạn tồn tại trong $\mathcal{C}$.
:::

::: proof
Cho $D \colon J \to \mathcal{D}$ là một biểu đồ có một giới hạn $(L, p)$. Khi đó $(G(L), G p)$ là một nón trên $G \circ D$, vì $G$ là một hàm tử. Cho $(T, t)$ là một nón trên $G \circ D$, với $t_i \colon T \to G(D(i))$. Với $u \colon i \to j$ trong $J$, @eq:adj-natural-inverse cho
$$ D(u) \circ \varphi^{-1}(t_i) = \varphi^{-1}(G(D(u)) \circ t_i) = \varphi^{-1}(t_j) , $$
nên các chuyển vị $\varphi^{-1}(t_i) \colon F(T) \to D(i)$ tạo thành một nón trên $D$. Với $v \colon T \to G(L)$, @eq:adj-natural-inverse cho $\varphi^{-1}(G(p_i) \circ v) = p_i \circ \varphi^{-1}(v)$. Vì $\varphi^{-1}$ là đơn ánh, $G(p_i) \circ v = t_i$ đúng khi và chỉ khi $p_i \circ \varphi^{-1}(v) = \varphi^{-1}(t_i)$. Theo @def:lim-limit có đúng một $m \colon F(T) \to L$ với $p_i \circ m = \varphi^{-1}(t_i)$ với mọi $i$. Vậy $v = \varphi(m)$ là cấu xạ duy nhất với $G(p_i) \circ v = t_i$ với mọi $i$, và $(G(L), G p)$ là một giới hạn của $G \circ D$. Phát biểu cho $F$ là phát biểu đối ngẫu.
:::

::: lean thm:adj-preserves-limits
:::

@fig:adj-preserves viết chứng minh thành một chuỗi song ánh, tự nhiên theo $X$. Song ánh thứ nhất và thứ ba đến từ phép liên hợp, và song ánh thứ hai đến từ giới hạn, như trong @prop:lim-representation.

::: figure fig:adj-preserves {fig=f6-adj-preserves width=0.9}
Chứng minh rằng một liên hợp phải bảo toàn giới hạn, dưới dạng một chuỗi song ánh. Cho $F \dashv G$, và cho $D$ là một biểu đồ có giới hạn trong phạm trù đích của $F$. Các cấu xạ $X \to G(\lim D)$ tương ứng với các cấu xạ $F(X) \to \lim D$ qua phép liên hợp, và các cấu xạ này tương ứng với các nón từ $F(X)$ trên $D$ qua giới hạn. Qua phép liên hợp tại từng cạnh, chúng tương ứng với các nón từ $X$ trên $G \circ D$. Vậy $G(\lim D)$, với các cạnh $G(p_i)$, là một giới hạn của $G \circ D$. Chương trình lấy phép liên hợp $- \times Y \dashv (-)^Y$ trên các tập hữu hạn với $Y = \{0, 1\}$, và cặp song song $f(b) = b \bmod 3$ và $g(b) = 2b \bmod 3$ từ $B = \{0, \dots, 5\}$ tới $C = \{0, 1, 2\}$. Với mỗi tập $X$ có nhiều nhất $2$ phần tử, nó dựng bốn tập của chuỗi và kiểm tra rằng chúng có cùng số phần tử. Với mỗi $h \colon X \to E^Y$, trong đó $E$ là bộ cân bằng, nó cũng kiểm tra rằng cạnh $x \mapsto (y \mapsto h(x)(y))$ vào $B^Y$ là một nón từ $X$ trên $G \circ D$.
:::

Điều này giải thích một hiện tượng của Chương 5. Hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ có một liên hợp trái, nên nó bảo toàn giới hạn, như @prop:lim-grp-creates đã chỉ ra bằng tay. Điều tương tự đúng với các hàm tử quên của vành, môđun và nhóm abel. Hàm tử $(-)^Y$ của @fig:adj-preserves bảo toàn bộ cân bằng $E = \{0, 3\}$ của $f$ và $g$: một ánh xạ $Y \to B$ có hai hợp thành bằng nhau khi và chỉ khi các giá trị của nó nằm trong $E$. Theo chiều ngược lại, abel hóa là một liên hợp trái, nên abel hóa của một tích tự do $G \ast H$ là đối tích $G^{\mathrm{ab}} \oplus H^{\mathrm{ab}}$ của các nhóm abel.

Bản thân giới hạn là một liên hợp. Cho $\Delta \colon \mathcal{C} \to \mathcal{C}^J$ gửi mỗi vật tới biểu đồ hằng. Một nón có đỉnh $T$ trên $D$ là một phép biến đổi tự nhiên $\Delta(T) \Rightarrow D$, nên định nghĩa của giới hạn nói rằng $\mathcal{C}^J(\Delta(T), D) \cong \mathcal{C}(T, \lim D)$. Khi mọi biểu đồ có hình dạng $J$ đều có giới hạn, $\Delta \dashv \lim$, và tương tự $\operatorname{colim} \dashv \Delta$. Với một $J$ rời rạc có hai vật, đây là phép liên hợp $\Delta \dashv \times$ của @sec:adj-gallery.

## Hàm tử không có liên hợp

Biểu đồ rỗng có giới hạn là vật cuối và đối giới hạn là vật đầu. Vậy một liên hợp phải gửi một vật cuối tới một vật cuối, và một liên hợp trái gửi một vật đầu tới một vật đầu. Điều này cho các chứng minh nhanh rằng một số hàm tử không có liên hợp.

1. Hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ không có liên hợp phải. Nhóm tầm thường là vật đầu trong $\mathsf{Grp}$, nhưng $U$ gửi nó tới một tập một điểm, không phải là vật đầu trong $\mathsf{Set}$.
2. Hàm tử nhóm tự do $F \colon \mathsf{Set} \to \mathsf{Grp}$ không có liên hợp trái. Tập một điểm là vật cuối trong $\mathsf{Set}$, nhưng $F$ gửi nó tới $\mathbb{Z}$, không phải là vật cuối trong $\mathsf{Grp}$.
3. Hàm tử quên từ các trường tới các tập không có liên hợp trái. Một liên hợp trái sẽ gửi tập rỗng tới một trường đầu, và theo @prop:lim-fields không có trường đầu nào. Đây là lập luận của @sec:adj-free trong ngôn ngữ mới.

Tích cho một phép thử tinh hơn. Từ đây trở đi, $D \colon \mathsf{Set} \to \mathsf{Top}$ là hàm tử rời rạc của @prop:adj-discrete-indiscrete, không phải một biểu đồ. Nó là một liên hợp trái, nên nó bảo toàn đối giới hạn. Nó bảo toàn vật cuối và các tích hữu hạn, vì một tích hữu hạn của các không gian rời rạc là rời rạc. Nhưng nó không bảo toàn các tích vô hạn. Tích $\{0, 1\}^{\mathbb{N}}$ trong $\mathsf{Top}$ của các không gian rời rạc $\{0, 1\}$ có tôpô tích, trong đó mỗi tập mở cơ sở chỉ cố định hữu hạn tọa độ, nên không có điểm nào là tập mở. Nếu $D$ bảo toàn tích này thì ánh xạ từ $D(\{0, 1\}^{\mathbb{N}})$ tới tích này, là ánh xạ đồng nhất trên các điểm, sẽ là một phép đồng phôi. Vậy $D$ không phải là một liên hợp phải.

Mệnh đề đảo của @thm:adj-preserves-limits gần như đúng. Định lý hàm tử liên hợp của Freyd nói rằng một hàm tử từ một phạm trù đầy đủ nhỏ địa phương mà bảo toàn giới hạn thì có một liên hợp trái, nếu nó thỏa một điều kiện về kích thước, là điều kiện tập nghiệm [@freyd1964]. Chương 7 chứng minh định lý này.

::: check chk:adj-preserves
1. Vành đa thức $\mathbb{Z}[S]$ là liên hợp trái của hàm tử quên $\mathsf{CRing} \to \mathsf{Set}$, và $\mathbb{Z}[S] \otimes \mathbb{Z}[T]$ là một đối tích trong $\mathsf{CRing}$. Dùng @thm:adj-preserves-limits để chỉ ra rằng $\mathbb{Z}[S] \otimes \mathbb{Z}[T] \cong \mathbb{Z}[S \sqcup T]$.
2. Phép bao hàm $I \colon \mathsf{Ab} \to \mathsf{Grp}$ có liên hợp phải không? Hãy thử trên đối tích $\mathbb{Z} \oplus \mathbb{Z}$.
3. Hàm tử quên $U \colon \mathsf{Top} \to \mathsf{Set}$ có cả hai liên hợp. Nó bảo toàn những giới hạn và đối giới hạn nào?
:::

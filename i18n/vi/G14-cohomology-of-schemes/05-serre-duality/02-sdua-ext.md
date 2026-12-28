---
title: "Các nhóm Ext và các bó Ext"
source: content/G14-cohomology-of-schemes/05-serre-duality/02-sdua-ext.md
source_hash: "453f6336"
translator: agent
reviewed_by: ""
---

## Hai hàm tử và các hàm tử dẫn xuất của chúng

Tính đối ngẫu trên $\mathbb{P}^n$ sẽ nói rằng $H^{n-i}(\mathcal{F})$ đối ngẫu với $\operatorname{Ext}^i(\mathcal{F}, \omega)$. Vậy ta cần tính các nhóm $\operatorname{Ext}$ của các bó. Kế hoạch như sau: trước hết ta tính ở gần mỗi điểm, nơi $\operatorname{Ext}$ là đại số trên một vành, rồi ta ghép các kết quả địa phương lại với nhau bằng đối đồng điều.

Cho $(X, \mathcal{O}_X)$ là một không gian vành, và cho $\mathcal{F}$ và $\mathcal{G}$ là các $\mathcal{O}_X$-môđun. Theo @thm:shfc-injectives, có đủ các môđun nội xạ. Vậy ta có các nhóm $\operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G})$ của @def:exto-ext: đó là các hàm tử dẫn xuất phải của $\operatorname{Hom}_{\mathcal{O}_X}(\mathcal{F}, -)$. Hàm tử $\mathcal{H}om(\mathcal{F}, -)$ cũng khớp trái, nhưng các giá trị của nó là các bó.

::: definition def:sdua-sheaf-ext (Bó Ext) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $(X, \mathcal{O}_X)$ là một không gian vành, và cho $\mathcal{F}$ và $\mathcal{G}$ là các $\mathcal{O}_X$-môđun. **Bó Ext** $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ là giá trị tại $\mathcal{G}$ của hàm tử dẫn xuất phải thứ $i$ của $\mathcal{H}om(\mathcal{F}, -)$. Với một giải thức nội xạ $\mathcal{G} \to \mathcal{I}^\bullet$, đó là bó đối đồng điều thứ $i$ của phức $\mathcal{H}om(\mathcal{F}, \mathcal{I}^\bullet)$.
:::

::: lemma lem:sdua-injective (Môđun nội xạ và bó các đồng cấu) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $(X, \mathcal{O}_X)$ là một không gian vành, $\mathcal{I}$ là một $\mathcal{O}_X$-môđun nội xạ và $\mathcal{F}$ là một $\mathcal{O}_X$-môđun tùy ý.

1. Với mỗi tập mở $U$, $\mathcal{O}_U$-môđun $\mathcal{I}|_U$ là nội xạ.
2. Bó $\mathcal{H}om(\mathcal{F}, \mathcal{I})$ là nhão.
3. Hàm tử $\mathcal{H}om(-, \mathcal{I})$ là khớp.
:::

::: proof
Gọi $j : U \to X$ là phép bao hàm, và cho $\mathcal{A}$ là một $\mathcal{O}_U$-môđun. Phép thu hẹp lên $U$ là một song ánh $\operatorname{Hom}_X(j_!\mathcal{A}, \mathcal{G}) \to \operatorname{Hom}_U(\mathcal{A}, \mathcal{G}|_U)$ với mỗi $\mathcal{O}_X$-môđun $\mathcal{G}$. Phép này là đơn ánh vì $j_!\mathcal{A}$ có thớ bằng $0$ ở ngoài $U$. Bây giờ cho $\psi : \mathcal{A} \to \mathcal{G}|_U$. Theo @prop:shfc-extension-zero, một lát cắt của $j_!\mathcal{A}$ trên $V$ là một lát cắt $s \in \mathcal{A}(U \cap V)$ có giá đóng trong $V$. Lát cắt $\psi(s)$ trên $U \cap V$ và lát cắt $0$ trên $V \setminus \operatorname{Supp}(s)$ trùng nhau ở nơi cả hai cùng xác định, nên chúng dán lại thành một lát cắt của $\mathcal{G}(V)$. Cách làm này thác triển $\psi$ lên $j_!\mathcal{A}$.

1. Hàm tử $j_!$ là khớp, như ta thấy trên các thớ. Vậy $\operatorname{Hom}_U(-, \mathcal{I}|_U) = \operatorname{Hom}_X(j_!(-), \mathcal{I})$ là khớp.
2. Các lát cắt của $\mathcal{H}om(\mathcal{F}, \mathcal{I})$ trên $U$ là $\operatorname{Hom}_U(\mathcal{F}|_U, \mathcal{I}|_U) = \operatorname{Hom}_X(j_!(\mathcal{F}|_U), \mathcal{I})$. Phép thu hẹp từ $X$ xuống $U$ là phép hợp thành với đơn cấu $j_!(\mathcal{F}|_U) \to \mathcal{F}$ của @eq:shfc-open-closed. Phép thu hẹp này là toàn ánh, vì $\mathcal{I}$ là nội xạ. Nếu các phép thu hẹp từ $X$ là toàn ánh thì mọi phép thu hẹp cũng vậy.
3. Cho dãy khớp $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$. Theo phần 1, dãy các nhóm $\operatorname{Hom}_U(-, \mathcal{I}|_U)$ là khớp trên mỗi tập mở $U$. Vậy dãy các bó là khớp. $\square$
:::

::: proposition prop:sdua-ext-rules (Các quy tắc cho bó Ext) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $(X, \mathcal{O}_X)$ là một không gian vành, và cho $\mathcal{F}$ và $\mathcal{G}$ là các $\mathcal{O}_X$-môđun.

1. Ta có $\mathcal{E}xt^0(\mathcal{F}, \mathcal{G}) = \mathcal{H}om(\mathcal{F}, \mathcal{G})$, và $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})|_U = \mathcal{E}xt^i(\mathcal{F}|_U, \mathcal{G}|_U)$ với các tập mở $U$.
2. Một dãy khớp ngắn $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ cho ta một dãy khớp dài
$$ \cdots \to \mathcal{E}xt^i(\mathcal{F}'', \mathcal{G}) \to \mathcal{E}xt^i(\mathcal{F}, \mathcal{G}) \to \mathcal{E}xt^i(\mathcal{F}', \mathcal{G}) \xrightarrow{\ \partial\ } \mathcal{E}xt^{i+1}(\mathcal{F}'', \mathcal{G}) \to \cdots , $$ {#eq:sdua-ext-long}
và điều tương tự đúng với các nhóm $\operatorname{Ext}^i_X$.

3. Cho $\mathcal{L}$ là một bó tự do địa phương hạng hữu hạn, với đối ngẫu $\mathcal{L}^\vee$. Khi đó $\operatorname{Ext}^i_X(\mathcal{F} \otimes \mathcal{L}, \mathcal{G}) \cong \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{G})$ và $\mathcal{E}xt^i(\mathcal{F} \otimes \mathcal{L}, \mathcal{G}) \cong \mathcal{E}xt^i(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{G}) \cong \mathcal{L}^\vee \otimes \mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$. Nói riêng, $\operatorname{Ext}^i_X(\mathcal{L}, \mathcal{G}) \cong H^i(X, \mathcal{L}^\vee \otimes \mathcal{G})$.
4. Giả sử dãy $\cdots \to \mathcal{E}_1 \to \mathcal{E}_0 \to \mathcal{F} \to 0$ là khớp và mọi $\mathcal{E}_j$ là tự do địa phương hạng hữu hạn. Khi đó $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ là bó đối đồng điều thứ $i$ của phức $\mathcal{H}om(\mathcal{E}_\bullet, \mathcal{G})$.
:::

::: proof
Cho $\mathcal{G} \to \mathcal{I}^\bullet$ là một giải thức nội xạ.

1. Khẳng định thứ nhất đúng vì $\mathcal{H}om(\mathcal{F}, -)$ khớp trái. Với khẳng định thứ hai, $\mathcal{I}^\bullet|_U$ là một giải thức nội xạ của $\mathcal{G}|_U$ theo @lem:sdua-injective.
2. Theo phần 3 của @lem:sdua-injective, dãy các phức $0 \to \mathcal{H}om(\mathcal{F}'', \mathcal{I}^\bullet) \to \mathcal{H}om(\mathcal{F}, \mathcal{I}^\bullet) \to \mathcal{H}om(\mathcal{F}', \mathcal{I}^\bullet) \to 0$ là khớp. Dãy khớp dài của nó là @eq:sdua-ext-long. Với các nhóm, ta lấy $\operatorname{Hom}_X(-, \mathcal{I}^\bullet)$.
3. Một cấu xạ $\mathcal{F} \otimes \mathcal{L} \to \mathcal{G}$ cũng chính là một cấu xạ từ $\mathcal{F}$ đến $\mathcal{H}om(\mathcal{L}, \mathcal{G}) = \mathcal{L}^\vee \otimes \mathcal{G}$. Vậy $\operatorname{Hom}_X(-, \mathcal{L}^\vee \otimes \mathcal{I}^j) = \operatorname{Hom}_X(- \otimes \mathcal{L}, \mathcal{I}^j)$ là khớp, và $\mathcal{L}^\vee \otimes \mathcal{I}^j$ là nội xạ. Hàm tử $\mathcal{L}^\vee \otimes -$ là khớp, nên $\mathcal{L}^\vee \otimes \mathcal{I}^\bullet$ là một giải thức nội xạ của $\mathcal{L}^\vee \otimes \mathcal{G}$. Bây giờ ta lấy đối đồng điều của $\operatorname{Hom}_X(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{I}^\bullet) = \operatorname{Hom}_X(\mathcal{F} \otimes \mathcal{L}, \mathcal{I}^\bullet)$, và làm tương tự với $\mathcal{H}om$. Cuối cùng, $\mathcal{H}om(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{I}^j) = \mathcal{L}^\vee \otimes \mathcal{H}om(\mathcal{F}, \mathcal{I}^j)$, như ta thấy ở nơi $\mathcal{L}$ là tự do. Trường hợp $\mathcal{F} = \mathcal{O}_X$ là @prop:shfc-ext-one.
4. Gọi $T^i(\mathcal{G})$ là bó đối đồng điều thứ $i$ của $\mathcal{H}om(\mathcal{E}_\bullet, \mathcal{G})$. Các hàm tử $\mathcal{H}om(\mathcal{E}_j, -) = \mathcal{E}_j^\vee \otimes -$ là khớp. Vậy các $T^i$ lập thành một delta-hàm tử theo $\mathcal{G}$. Ta có $T^0 = \mathcal{H}om(\mathcal{F}, -)$ do tính khớp trái. Với $\mathcal{G}$ nội xạ và $i > 0$, ta có $T^i(\mathcal{G}) = 0$ theo phần 3 của @lem:sdua-injective. Vậy $T^i$ và $\mathcal{E}xt^i(\mathcal{F}, -)$ là các hàm tử xóa được khi $i > 0$ và trùng nhau khi $i = 0$, nên chúng đẳng cấu với nhau theo @thm:drvf-universal. $\square$
:::

## Ở gần một điểm, đó là đại số

::: proposition prop:sdua-ext-affine (Bó Ext trên các lược đồ afin) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $A$ là một vành Noether và $X = \operatorname{Spec} A$. Cho $M$ là một $A$-môđun hữu hạn sinh và $N$ là một $A$-môđun tùy ý. Khi đó $\mathcal{E}xt^i(\widetilde{M}, \widetilde{N})$ là bó của $A$-môđun $\operatorname{Ext}^i_A(M, N)$ với mọi $i \geq 0$.
:::

::: proof
Vì $A$ là vành Noether, $M$ có một giải thức $E_\bullet$ gồm các môđun tự do hạng hữu hạn. Theo @prop:qcoh-tilde-rules, các bó của các $E_j$ lập thành một giải thức của $\widetilde{M}$. Phức $\mathcal{H}om(\widetilde{E_\bullet}, \widetilde{N})$ gồm các lũy thừa hữu hạn của $\widetilde{N}$, và nó là bó của phức $\operatorname{Hom}_A(E_\bullet, N)$. Phép chuyển từ môđun sang bó là khớp, nên phép này giao hoán với đối đồng điều. Đối đồng điều của $\operatorname{Hom}_A(E_\bullet, N)$ là $\operatorname{Ext}^i_A(M, N)$ theo @thm:exto-ext-balance. Bây giờ ta dùng phần 4 của @prop:sdua-ext-rules. $\square$
:::

::: corollary cor:sdua-ext-coherent (Bó Ext của các bó mạch lạc) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $X$ là một lược đồ Noether địa phương, $\mathcal{F}$ là một bó mạch lạc và $\mathcal{G}$ là một bó tựa mạch lạc trên $X$. Khi đó mọi bó $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ là tựa mạch lạc, và chúng mạch lạc nếu $\mathcal{G}$ mạch lạc. Thớ của $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ tại một điểm $x$ là $\operatorname{Ext}^i_{\mathcal{O}_{X, x}}(\mathcal{F}_x, \mathcal{G}_x)$.
:::

::: proof
Các khẳng định có tính địa phương, nên ta giả sử $X = \operatorname{Spec} A$, $\mathcal{F} = \widetilde{M}$ và $\mathcal{G} = \widetilde{N}$. Khẳng định thứ nhất là @prop:sdua-ext-affine. Nếu $N$ hữu hạn sinh thì mỗi $\operatorname{Hom}_A(E_j, N)$ cũng hữu hạn sinh, và do đó đối đồng điều cũng vậy. Phép địa phương hóa tại một iđêan nguyên tố $\mathfrak{p}$ là khớp. Phép này biến $E_\bullet$ thành một giải thức tự do của $M_\mathfrak{p}$ và biến $\operatorname{Hom}_A(E_j, N)$ thành $\operatorname{Hom}_{A_\mathfrak{p}}((E_j)_\mathfrak{p}, N_\mathfrak{p})$. $\square$
:::

::: example ex:sdua-ext-point (Một điểm và một đường thẳng trên một mặt phẳng)
Đặt $A = k[x, y]$. Gốc tọa độ $P$ có vành là $k = A/(x, y)$, và đường thẳng $L$ với phương trình $x = 0$ có vành là $A/(x)$. Theo @thm:exto-koszul-regular, phức $0 \to A \to A^2 \to A \to 0$ với các ánh xạ $c \mapsto (-yc, xc)$ và $(a, b) \mapsto xa + yb$ là một giải thức tự do của $k$. Vậy $\operatorname{Ext}^i_A(k, N)$ là đối đồng điều của
$$ N \to N^2 \to N , \qquad u \mapsto (xu, yu) , \quad (v, w) \mapsto xw - yv . $$
Với $N = k$, cả hai ánh xạ bằng $0$. Với $N = A/(x) = k[y]$, các ánh xạ là $u \mapsto (0, yu)$ và $(v, w) \mapsto -yv$. Với $N = A$, chỉ có đối hạt nhân $A/(x, y)$ của ánh xạ thứ hai là khác $0$. Còn $0 \to A \xrightarrow{x} A$ là một giải thức của $A/(x)$. Từ đó ta có các số chiều trên $k$:

| $\dim_k$ của | $i = 0$ | $i = 1$ | $i = 2$ |
| --- | --- | --- | --- |
| $\operatorname{Ext}^i_A(k, k)$ | $1$ | $2$ | $1$ |
| $\operatorname{Ext}^i_A(k, A/(x))$ | $0$ | $1$ | $1$ |
| $\operatorname{Ext}^i_A(A/(x), k)$ | $1$ | $1$ | $0$ |
| $\operatorname{Ext}^i_A(k, A)$ | $0$ | $0$ | $1$ |

Hàng thứ hai và hàng thứ ba là ảnh đối xứng gương của nhau. Hàng thứ nhất là ảnh đối xứng gương của chính nó. Đây là đối ngẫu địa phương trên một mặt phẳng, trước khi ta có một từ để gọi nó.
:::

## Từ địa phương đến toàn cục

Các lát cắt của $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ trên $X$ là $\operatorname{Hom}_X(\mathcal{F}, \mathcal{G})$. Vậy $\operatorname{Hom}_X(\mathcal{F}, -)$ là hợp thành của hai hàm tử, và các hàm tử dẫn xuất của nó đến từ hai bước này.

::: theorem thm:sdua-local-global (Dãy phổ từ địa phương đến toàn cục) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $(X, \mathcal{O}_X)$ là một không gian vành, và cho $\mathcal{F}$ và $\mathcal{G}$ là các $\mathcal{O}_X$-môđun. Có một dãy phổ ở góc phần tư thứ nhất
$$ E_2^{p,q} = H^p(X, \mathcal{E}xt^q(\mathcal{F}, \mathcal{G})) \Rightarrow \operatorname{Ext}^{p+q}_X(\mathcal{F}, \mathcal{G}) , $$ {#eq:sdua-local-global}
gọi là **dãy phổ từ địa phương đến toàn cục cho Ext**. Dãy phổ này tự nhiên theo $\mathcal{G}$.
:::

::: proof
Ta áp dụng @thm:grss-grothendieck cho hàm tử $\mathcal{H}om(\mathcal{F}, -)$, từ các $\mathcal{O}_X$-môđun đến các bó nhóm abel, và hàm tử $\Gamma(X, -)$. Cả hai hàm tử này đều khớp trái. Với một môđun nội xạ $\mathcal{I}$, bó $\mathcal{H}om(\mathcal{F}, \mathcal{I})$ là nhão theo @lem:sdua-injective. Các bó nhão không có đối đồng điều ở các bậc dương theo @thm:drvf-flasque, nên giả thiết về các vật nội xạ được thỏa mãn. $\square$
:::

Trên $X = \operatorname{Spec} A$ với $A$ là vành Noether, khi $\mathcal{F}$ mạch lạc và $\mathcal{G}$ tựa mạch lạc, chỉ có cột $p = 0$ là khác $0$, theo @thm:cech-affine. Vậy khi đó $\operatorname{Ext}^i_X(\widetilde{M}, \widetilde{N}) = \operatorname{Ext}^i_A(M, N)$. Các ví dụ tiếp theo cho thấy hai thái cực còn lại.

::: example ex:sdua-ext-plane (Các điểm và các đường thẳng trên mặt phẳng xạ ảnh)
Trên $\mathbb{P}^2_k$, cho $P$ là một điểm hữu tỉ và $L$ là một đường thẳng. Mọi bó $\mathcal{E}xt^q(k(P), \mathcal{G})$ đều chỉ tập trung tại $P$ và không có đối đồng điều bậc cao. Vậy với các điểm, các nhóm toàn cục chính là các nhóm địa phương của @ex:sdua-ext-point: các nhóm $\operatorname{Ext}^i(k(P), k(P))$ có số chiều lần lượt là $1, 2, 1$. Với $P \in L$, các nhóm $\operatorname{Ext}^i(k(P), \mathcal{O}_L)$ có số chiều lần lượt là $0, 1, 1$. Nếu $Q$ là một điểm khác thì mọi nhóm $\operatorname{Ext}^i(k(P), k(Q))$ đều bằng $0$, và mọi nhóm $\operatorname{Ext}^i(k(P), \mathcal{O}_L)$ với $P \notin L$ cũng vậy.

Với $\operatorname{Ext}^i(\mathcal{O}_L, \mathcal{O}_L)$ thì đối đồng điều của $L$ tham gia vào. Giải thức $0 \to \mathcal{O}(-1) \to \mathcal{O} \to \mathcal{O}_L \to 0$ cho ta phức $\mathcal{O}_L \xrightarrow{0} \mathcal{O}_L(1)$. Vậy $\mathcal{E}xt^0 = \mathcal{O}_L$, $\mathcal{E}xt^1 = \mathcal{O}_L(1)$, và các bó còn lại bằng $0$. Vì $H^1$ triệt tiêu với cả hai bó trên $L \cong \mathbb{P}^1$, các nhóm $\operatorname{Ext}^i(\mathcal{O}_L, \mathcal{O}_L)$ có số chiều lần lượt là $1, 2, 0$. Số $2$ là số tham số của một đường thẳng trong mặt phẳng.
:::

Sau một phép xoắn đủ lớn, đối đồng điều biến mất, và khi đó các nhóm toàn cục là các lát cắt của các bó địa phương (@fig:sdua-local-global).

::: proposition prop:sdua-ext-twist (Ext sau một phép xoắn đủ lớn) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $A$ là một vành Noether, $X$ là một lược đồ con đóng của $\mathbb{P}^N_A$, và cho $\mathcal{F}$ và $\mathcal{G}$ là các bó mạch lạc trên $X$. Với mỗi $i \geq 0$ có một số nguyên $m_0$ sao cho với mọi $m \geq m_0$
$$ \operatorname{Ext}^i_X(\mathcal{F}(-m), \mathcal{G}) \cong \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G}(m)) \cong H^0\bigl(X, \mathcal{E}xt^i(\mathcal{F}, \mathcal{G})(m)\bigr) . $$ {#eq:sdua-ext-twist}
:::

::: proof
Đẳng cấu thứ nhất là phần 3 của @prop:sdua-ext-rules với $\mathcal{L} = \mathcal{O}_X(-m)$. Cũng phần đó cho ta $\mathcal{E}xt^q(\mathcal{F}, \mathcal{G}(m)) \cong \mathcal{E}xt^q(\mathcal{F}, \mathcal{G})(m)$. Các bó $\mathcal{E}xt^q(\mathcal{F}, \mathcal{G})$ là mạch lạc theo @cor:sdua-ext-coherent. Chỉ có hữu hạn bó như vậy với $q \leq i$. Vậy theo @thm:sfin-serre có một $m_0$ sao cho $H^p(X, \mathcal{E}xt^q(\mathcal{F}, \mathcal{G})(m)) = 0$ với $p > 0$, $q \leq i$ và $m \geq m_0$. Trong dãy phổ của $\mathcal{F}$ và $\mathcal{G}(m)$, số hạng duy nhất với $p + q = i$ có thể khác $0$ là $E_2^{0,i}$. Một vi phân $d_r$ với $r \geq 2$ đi từ $E_r^{0,i}$ đến $E_r^{r, i-r+1}$, là một nhóm bằng $0$, và không có vi phân nào đi đến cột $p = 0$. Vậy $E_2^{0,i} = \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G}(m))$. $\square$
:::

::: figure fig:sdua-local-global {fig=g14-sdua-local-global width=0.95}
Trang $E_2$ của dãy phổ từ địa phương đến toàn cục cho $\mathcal{F}$ và $\mathcal{G}(m)$. Bên trái: $m$ bất kỳ. Bên phải: $m$ lớn. Trong các hàng $q \leq i$ chỉ còn lại cột $p = 0$, và vi phân xuất phát từ vị trí $(0, i)$ đi đến $0$.
:::

Số nguyên $m_0$ phụ thuộc vào $\mathcal{F}$, $\mathcal{G}$ và $i$. Nếu các bó $\mathcal{E}xt^q(\mathcal{F}, \mathcal{G})$ bằng $0$ với mọi $q$ đủ lớn thì một số $m_0$ là đủ cho mọi $i$.

::: example ex:sdua-ext-extension (Các mở rộng của bó cấu trúc bởi bó chính tắc)
Trên $\mathbb{P}^1_k$ ta có $\omega = \mathcal{O}(-2)$ và $\operatorname{Ext}^1(\mathcal{O}, \omega) = H^1(\mathbb{P}^1, \omega) \cong k$. Theo @thm:exto-extensions, sai khác một nhân tử trong $k^\times$, có đúng một mở rộng $0 \to \omega \to \mathcal{E} \to \mathcal{O} \to 0$ không chẻ ra. Ta đã biết mở rộng này: các lát cắt $x_0, x_1$ của $\mathcal{O}(1)$ cho ta dãy khớp
$$ 0 \to \mathcal{O}(-2) \xrightarrow{(-x_1, x_0)} \mathcal{O}(-1)^2 \xrightarrow{(x_0, x_1)} \mathcal{O} \to 0 . $$
Dãy này không chẻ ra, vì $H^0(\mathcal{O}(-1)^2) = 0$ và $H^0(\mathcal{O}) = k$. Trong Mục 5.8 ta tìm thấy một mở rộng như vậy trên mỗi đường cong xạ ảnh trơn.
:::

::: check chk:sdua-ext

1. Cho $Q \in \mathbb{P}^1$ là một điểm hữu tỉ. Tìm $\mathcal{E}xt^i(k(Q), \mathcal{O})$ với mọi $i$, rồi tìm $\operatorname{Ext}^i(k(Q), \mathcal{O}(m))$ với mọi $m$. Vì sao phép xoắn không làm thay đổi gì?
2. Cho $L$ và $L'$ là hai đường thẳng khác nhau trong $\mathbb{P}^2_k$. Tìm số chiều của các nhóm $\operatorname{Ext}^i(\mathcal{O}_L, \mathcal{O}_{L'})$.
3. Tìm $m_0$ nhỏ nhất trong @prop:sdua-ext-twist với $X = \mathbb{P}^1_k$, $\mathcal{F} = \mathcal{G} = \mathcal{O}$ và $i = 1$.
:::

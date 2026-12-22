---
title: "Lời giải"
source: content/A10-homological-algebra/12-derived-categories/solutions.md
source_hash: "6d0cde2d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dcat-opening
1. Phép nhúng $P \to P' = P \oplus (\mathbb{Z} \xrightarrow{1} \mathbb{Z})$ của hạng tử thứ nhất. Một hợp thành là $1_P$. Hợp thành kia khác $1_{P'}$ một lượng bằng phép chiếu lên hạng tử thứ hai, và hạng tử này co rút được.
2. Một cấu xạ là một đồng cấu $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ có hợp thành với $2$ bằng $0$. Có hai đồng cấu như vậy, $0$ và phép nhúng. Không thể có đồng luân nào, vì $I^{-1} = 0$. Vậy có hai cấu xạ trong $\mathsf{K}(\mathsf{Ab})$.
3. Cấu xạ $X \to 0$ là một tựa đẳng cấu, nên $F(X) \cong F(0) = 0$.
:::

::: answer chk:dcat-definition
1. Đối hạt nhân $B/f(A)$, theo @thm:dcat-triangulated cho $0 \to A \to B \to B/f(A) \to 0$.
2. Luôn luôn. Phức $\tau^{\ge n+1}X$ chỉ có đối đồng điều ở các bậc $\geq n + 1$, và $(\tau^{\le n}X)[1]$ chỉ có ở các bậc $\leq n - 1$.
3. Một phức acyclic các không gian vectơ co rút được, nên $\mathcal{N}$ gồm các vật không của $\mathsf{K}(\mathcal{A})$. Một tựa đẳng cấu có nón co rút được, nên nó đã là một đẳng cấu trong $\mathsf{K}(\mathcal{A})$. Vậy $\mathsf{K}(\mathcal{A})$ là địa phương hóa của chính nó.
:::

::: answer chk:dcat-ext
1. Nhóm này là $\operatorname{Ext}^{-1}(A, B) = 0$ nếu có đủ vật nội xạ hoặc đủ vật xạ ảnh. Nói chung, chứng minh của @thm:dcat-embedding dùng được: thay $W$ trong một mái bằng $\tau^{\le 0}W$. Một cấu xạ từ nó đến $B[-1]$, vật chỉ có một số hạng ở bậc $1$, bằng $0$.
2. Cấu xạ $0$, vì $c(\xi) = 0$ với một mở rộng chẻ ra.
3. Nó là $\operatorname{Ext}^1(\mathbb{Z}/6, \mathbb{Z}) \cong \mathbb{Z}/6$. Mở rộng $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$ ứng với một phần tử sinh, vì nhóm ở giữa không có xoắn.
:::

::: answer chk:dcat-injectives
1. Phần 2. Các phức $I$ và $J$ đẳng cấu trong $\mathsf{D}^+(\mathcal{A})$, vì cả hai đẳng cấu với vật đó. Hàm tử là đầy và trung thành, nên chúng đẳng cấu trong $\mathsf{K}(\mathcal{A})$.
2. Trong @lem:resl-acyclic-maps. Đồng luân được dựng từng bậc một, và ta bắt đầu ở dưới số hạng thấp nhất của $I$.
3. Không. Nhóm $H^0(\mathbb{Q}/\mathbb{Z}) = \mathbb{Q}/\mathbb{Z}$ không hữu hạn sinh.
:::

::: answer chk:dcat-unbounded
1. Có. Một phức acyclic $N$ các không gian vectơ co rút được, nên mọi cấu xạ $P \to N$ đều đồng luân với $0$.
2. Cho $x = (x_n)$ khác không, và cho $n$ là chỉ số nhỏ nhất có $x_n \neq 0$. Thành phần của $(1 - i)(x)$ tại $n$ là $x_n \neq 0$.
3. Ánh xạ đồng nhất là một cấu xạ từ phức K-xạ ảnh $P$ đến phức acyclic $P$. Vậy nó đồng luân với $0$.
:::

::: answer chk:dcat-hereditary
1. Mọi phức, theo @thm:dcat-hereditary.
2. Theo @eq:dcat-hereditary-hom nó là $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2)^2 \times \operatorname{Ext}^1(\mathbb{Z}/2, \mathbb{Z}/2)$, có cấp $8$. Nhân tử cuối là $\operatorname{Ext}^1(H^1(X), H^0(X))$.
3. Hai. Lớp $e(X)$ nằm trong một nhóm cấp $2$, và $X$ được nó xác định sai khác đẳng cấu, vì $X[1]$ là nón của $e(X)$. Hai trường hợp là tổng và phức của @ex:dcat-z4-complex.
:::

::: answer chk:dcat-t-structures
1. Chỉ với $n = 0$, vì $H^{-n}(X[n]) = H^0(X) \neq 0$.
2. Các nhóm xoắn. Đây là các vật của tim có $H^{-1}(X) = 0$.
3. Cho $A \to X \to B$ và $A' \to X \to B'$ là hai tam giác như vậy. Các nhóm $\operatorname{Hom}(A, B')$ và $\operatorname{Hom}(A, B'[-1])$ bằng $0$. Vậy $\operatorname{Hom}(A, A') \to \operatorname{Hom}(A, X)$ là song ánh theo @prop:tria-long-exact, và có đúng một cấu xạ $A \to A'$ trên $1_X$. Điều tương tự đúng khi đổi chỗ $A$ và $A'$, nên $A \cong A'$ trên $X$. Khi đó $B \cong B'$ theo @prop:tria-five.
:::

::: answer chk:dcat-perfect
1. Không. Nó có vô hạn nhóm đối đồng điều khác không. Theo @thm:dcat-perfect nó cũng không compact.
2. Các phức mà $\bigoplus_i H^i(X)$ hữu hạn chiều.
3. Lấy $X$ là một phức bị chặn gồm các môđun xạ ảnh. Nhóm này là $H^n\operatorname{Hom}^\bullet(X, Y)$, và $\operatorname{Hom}(X^{-n}, Y)$ chỉ khác không với hữu hạn $n$.
:::

## Bài tập

::: solution exr:dcat-vector-spaces
Trong cả hai phạm trù, các vật không là các phức acyclic. Trong $\mathsf{D}(k)$ đây là @prop:dcat-roofs, còn trong $\mathsf{K}(k)$ điều này đúng vì một phức acyclic các không gian vectơ co rút được. Nhóm $\operatorname{Hom}(k, k[n]) = \operatorname{Ext}_k^n(k, k)$ là $k$ với $n = 0$ và bằng $0$ trong các trường hợp khác.
:::

::: solution exr:dcat-order-three
Nó là $\operatorname{Ext}^n(\mathbb{Z}/3, \mathbb{Z}/3)$, nên nó có cấp $3$ với $n = 0$ và $n = 1$, và bằng $0$ trong các trường hợp khác. Cho $P$ là $\mathbb{Z} \xrightarrow{3} \mathbb{Z}$ ở các bậc $-1$ và $0$. Với $n = 1$ các phần tử là các mái $\mathbb{Z}/3 \leftarrow P \to \mathbb{Z}/3[1]$, trong đó mũi tên thứ hai là $x \mapsto cx$ ở bậc $-1$ với $c \in \mathbb{Z}/3$. Với $c = 0$ nón là $(\mathbb{Z}/3 \oplus \mathbb{Z}/3)[1]$. Với $c = \pm 1$ mái là cấu xạ của một mở rộng không chẻ ra, nên nhóm ở giữa là $\mathbb{Z}/9$. Nón là $\mathbb{Z}/9[1]$.
:::

::: solution exr:dcat-resolution
Nghịch đảo là $Q(1_P)Q(\varepsilon)^{-1}$, tức mái $A \xleftarrow{\varepsilon} P \xrightarrow{1} P$. Nếu nó là $Q(g)$, thì $\varepsilon g = 1_A$ theo @thm:dcat-embedding, trong đó $g\colon A \to P^0$. Vậy $A$ là một hạng tử trực tiếp của $P^0$ và là xạ ảnh. Ngược lại, nếu $A$ là xạ ảnh, thì $P^0 \to A$ có một lát cắt $g$, và $Q(\varepsilon)Q(g) = 1$. Vậy điều kiện là $A$ xạ ảnh.
:::

::: solution exr:dcat-truncation
Ở đây $\tau^{\le 0}X = \ker f$ ở bậc $0$, và $\tau^{\ge 1}X = \operatorname{coker} f$ ở bậc $1$. Tam giác là
$$ \ker f \to X \to (\operatorname{coker} f)[-1] \to (\ker f)[1] . $$
Nếu $f$ là đơn cấu, thì $X \cong (\operatorname{coker} f)[-1]$. Nếu $f$ là toàn cấu, thì $X \cong \ker f$.
:::

::: solution exr:dcat-semisimple
Các dãy $0 \to Z^i \to X^i \to B^{i+1} \to 0$ và $0 \to B^i \to Z^i \to H^i \to 0$ chẻ ra. Vậy $X^i \cong B^i \oplus H^i \oplus B^{i+1}$, và $d$ là ánh xạ đồng nhất từ hạng tử cuối của $X^i$ đến hạng tử đầu của $X^{i+1}$. Vậy $X$ là tổng trực tiếp của $\bigoplus_i H^i[-i]$ và của các phức $B^{i+1} \xrightarrow{1} B^{i+1}$, với tổng co rút được. Đây là khẳng định thứ nhất. Đặc biệt mỗi phức acyclic co rút được, nên $\mathsf{D}(\mathcal{A}) = \mathsf{K}(\mathcal{A})$. Giữa các phức có vi phân bằng không, không có đồng luân nào ngoài $0$. Vậy các cấu xạ $\bigoplus A^i[-i] \to \bigoplus B^i[-i]$ là các họ cấu xạ $A^i \to B^i$.
:::

::: solution exr:dcat-invisible
Cho $x$ tác động lên $k$ như $0$, cho $K$ là phức $k[x] \xrightarrow{x} k[x]$ ở các bậc $-1$ và $0$, và cho $\varepsilon\colon K \to k$ là giải thức. Mái $k \xleftarrow{\varepsilon} K \xrightarrow{g} k[1]$, trong đó $g$ là phép chiếu $k[x] \to k$ ở bậc $-1$, là một phần tử sinh của $\operatorname{Ext}^1(k, k) = k$. Vậy nó khác $0$. Trên đối đồng điều nó bằng $0$, vì $k$ và $k[1]$ có đối đồng điều ở các bậc khác nhau. Sai khác dấu, nó là lớp của mở rộng $k[x]/(x^2)$, nên nón của nó là $k[x]/(x^2)[1]$.
:::

::: solution exr:dcat-k-projective-lift
Trong hình vuông với các ánh xạ $\operatorname{Hom}_{\mathsf{K}(R)}(P, X) \to \operatorname{Hom}_{\mathsf{K}(R)}(P, Y)$ và $\operatorname{Hom}_{\mathsf{D}(R)}(P, X) \to \operatorname{Hom}_{\mathsf{D}(R)}(P, Y)$, các ánh xạ dọc là song ánh theo @prop:dcat-hom. Ánh xạ dưới là song ánh vì $Q(s)$ là một đẳng cấu. Vậy ánh xạ trên là song ánh. Ngược lại, cho $P$ có tính chất này, và cho $N$ là acyclic. Cấu xạ $N \to 0$ là một tựa đẳng cấu, nên $\operatorname{Hom}_{\mathsf{K}(R)}(P, N) = 0$. Điều tương tự đúng với mọi $N[n]$, nên $\operatorname{Hom}^\bullet(P, N)$ là acyclic.
:::

::: solution exr:dcat-perfect-groups
Theo @thm:dcat-hereditary, $X \cong \mathbb{Z} \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/4[-3]$. Lấy giải thức của từng hạng tử. Phức có $\mathbb{Z}$ ở bậc $-1$, $\mathbb{Z}^2$ ở bậc $0$, $\mathbb{Z}$ ở bậc $2$ và $\mathbb{Z}$ ở bậc $3$. Các vi phân là $1 \mapsto (0, 6)$ và $1 \mapsto 4$.

Bây giờ dùng @eq:dcat-hereditary-hom cho $X$ và $X[n]$. Với $n = 3$ chỉ có $\operatorname{Hom}(H^0(X), H^3(X)) = \operatorname{Hom}(\mathbb{Z} \oplus \mathbb{Z}/6, \mathbb{Z}/4) \cong \mathbb{Z}/4 \oplus \mathbb{Z}/2$. Với $n = 4$ chỉ có $\operatorname{Ext}^1(H^0(X), H^3(X)) = \operatorname{Ext}^1(\mathbb{Z}/6, \mathbb{Z}/4) \cong \mathbb{Z}/2$.
:::

::: solution exr:dcat-projectives
Cho $\mathsf{K}^-(\operatorname{Proj}\mathcal{A})$ là phạm trù các phức vật xạ ảnh bị chặn trên. Với $P$ trong phạm trù này và mọi $X$, ánh xạ $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, X) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(P, X)$ là song ánh, và $\mathsf{K}^-(\operatorname{Proj}\mathcal{A}) \to \mathsf{D}^-(\mathcal{A})$ là một tương đương của các phạm trù tam giác. Khẳng định thứ nhất là @prop:dcat-hom cùng với phần 2 của @cor:resl-complex-projective. Với khẳng định thứ hai, cho $H^i(X) = 0$ với $i > m$. Khi đó $\tau^{\le m}X \to X$ là một tựa đẳng cấu, và theo phần 1 của hệ quả đó có một tựa đẳng cấu $P \to \tau^{\le m}X$. Cũng có thể áp dụng @thm:dcat-injectives cho $\mathcal{A}^{\mathrm{op}}$.
:::

::: solution exr:dcat-extension-sign
Cho $P$ là $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$ ở các bậc $-1$ và $0$. Trong chứng minh của @thm:dcat-ext ta có $\lambda = 1$, và $ik = \lambda d$ nói rằng $nk = n$, nên $k = 1$. Mái trái là $\mathbb{Z}/n \xleftarrow{\varepsilon} P \xrightarrow{k} \mathbb{Z}[1]$ với $k = 1$ ở bậc $-1$.

Cho $I$ là $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$. Ánh xạ $\mu\colon \mathbb{Z} \to \mathbb{Q}$ với $\mu i = \eta$ là $\mu(e) = e/n$. Vậy $g\colon \mathbb{Z}/n \to \mathbb{Q}/\mathbb{Z}$ là $g(1) = 1/n$, và mái phải là $\mathbb{Z}/n \xrightarrow{g} I[1] \leftarrow \mathbb{Z}[1]$. Trong cả hai cách viết, $c(\xi) = -h$. Nó là lớp của $-k$, và cũng là lớp của $-g$.
:::

::: solution exr:dcat-not-abelian
Giả sử nó là phạm trù abel. Khi đó $2\colon \mathbb{Z} \to \mathbb{Z}$ là hợp thành của một toàn cấu $p\colon \mathbb{Z} \to J$ và một đơn cấu $j\colon J \to \mathbb{Z}$. Trong một phạm trù tam giác, $j$ có một nghịch đảo trái $r$ theo @prop:tria-mono-splits. Lập luận đối ngẫu cho một nghịch đảo phải $s$ của $p$. Vậy $jr$ là một phần tử lũy đẳng của $\operatorname{End}(\mathbb{Z}) = \mathbb{Z}$, và nó là $0$ hoặc $1$. Nếu nó là $0$, thì $j = jrj = 0$ và $2 = 0$, và điều này sai. Vậy $jr = 1$ và $j$ là một đẳng cấu. Theo cùng cách $sp = 1$ và $p$ là một đẳng cấu. Khi đó $2 = jp$ là một đẳng cấu của $\mathbb{Z}$, và điều này sai.
:::

::: solution exr:dcat-one-variable
1. Vành $R$ là một miền iđêan chính. Theo @thm:dcat-hereditary vật đó là $\bigoplus_i H^i[-i]$, và mỗi môđun hữu hạn sinh là một tổng trực tiếp hữu hạn của các môđun cyclic. Các hạng tử tự do là $R/(f)$ với $f = 0$.
2. Với giải thức $R \xrightarrow{x^a} R$ của môđun thứ nhất, ta được hạt nhân và đối hạt nhân của $x^a$ trên $R/(x^b)$. Cả hai có số chiều $\min(a, b)$. Vậy số chiều là $\min(a, b)$ với $n = 0$ và $n = 1$, và nhóm bằng $0$ với mọi $n$ khác.
3. Với cấu xạ $0$ nón là $k[1] \oplus R/(x^2)[1]$. Một cấu xạ khác không ứng với một mở rộng $0 \to R/(x^2) \to E \to k \to 0$ không chẻ ra. Môđun $E$ được sinh bởi một nghịch ảnh $u$ của $1 \in k$, vì $xu$ sinh ra $R/(x^2)$. Nếu không, ta có thể đổi $u$ sao cho $xu = 0$. Vậy $E \cong R/(x^3)$, và nón là $R/(x^3)[1]$.
:::

::: solution exr:dcat-standard
*Tính chất 1.* Cho $X$ nằm trong lớp thứ nhất và $Y$ nằm trong lớp thứ hai. Ta có thể thay $Y$ bằng $\tau^{\ge 1}Y$, nên $Y^i = 0$ với $i < 1$. Cho $X \leftarrow W \to Y$ là một mái. Khi đó $H^i(W) = 0$ với $i > 0$, nên $\tau^{\le 0}W \to W$ là một tựa đẳng cấu, và ta có thể thay $W$ bằng $\tau^{\le 0}W$. Bây giờ $W$ và $Y$ không có bậc chung nào có các số hạng khác không, nên $W \to Y$ bằng $0$.

*Tính chất 2.* Ta có $H^i(X[1]) = H^{i+1}(X)$ và $H^i(Y[-1]) = H^{i-1}(Y)$, nên $X[1]$ không có đối đồng điều ở trên bậc $-1$, và $Y[-1]$ không có ở dưới bậc $2$. Cả hai ở lại trong lớp của mình.

*Tính chất 3.* Đây là tam giác @eq:dcat-truncation với $n = 0$.
:::

::: solution exr:dcat-tilt
*Tính chất 1.* Cho $X$ và $Y$ nằm trong hai lớp. Như trong lời giải trước, cho $Y^i = 0$ với $i < 0$, và cho mái là $X \leftarrow W \to Y$ với $W^i = 0$ với $i > 0$. Một cấu xạ $W \to Y$ chỉ có thành phần $W^0 \to Y^0$. Nó bằng $0$ trên $B^0(W)$ và có giá trị trong $Z^0(Y) = H^0(Y)$. Vậy nó được cho bởi một đồng cấu từ $H^0(W) \cong H^0(X)$ đến $H^0(Y)$. Nhóm thứ nhất là một nhóm xoắn và nhóm thứ hai không xoắn, nên đồng cấu này bằng $0$.

*Tính chất 2.* Nếu $X$ nằm trong $\mathcal{T}^{\le 0}$, thì $H^i(X[1]) = 0$ với $i > -1$. Nếu $Y$ nằm trong $\mathcal{T}^{\ge 1}$, thì $H^i(Y[-1]) = 0$ với $i < 1$. Trong cả hai trường hợp, nhóm ở bậc $0$ bằng $0$.

*Tính chất 3.* Các $A^i$ trong gợi ý lập thành một phức con, vì $A^0$ chứa $B^0(X)$. Ta có $H^i(A) = H^i(X)$ với $i < 0$, $H^0(A) = tH^0(X)$ và $H^i(A) = 0$ với $i > 0$. Vậy $A$ nằm trong $\mathcal{T}^{\le 0}$. Trong dãy khớp dài của $0 \to A \to X \to X/A \to 0$, ánh xạ $H^i(A) \to H^i(X)$ là một đẳng cấu với $i < 0$ và là đơn cấu với $i = 0$. Vậy $H^i(X/A) = 0$ với $i < 0$, và $H^0(X/A) = H^0(X)/tH^0(X)$ là không xoắn. Vậy $X/A$ nằm trong $\mathcal{T}^{\ge 1}$.

*Tim.* Một vật $X = Y[1]$ với $Y$ trong $\mathcal{T}^{\ge 1}$ có $H^i(X) = 0$ với $i < -1$ và có $H^{-1}(X)$ không xoắn. Cùng với các điều kiện của $\mathcal{T}^{\le 0}$, đây là mô tả trong mệnh đề.
:::

::: solution exr:dcat-reconstruction
1. Với hai hàm tử Serre $S$ và $S'$ ta có $\operatorname{Hom}(B, SA) \cong \operatorname{Hom}(A, B)^\ast \cong \operatorname{Hom}(B, S'A)$, tự nhiên theo $B$ và $A$. Theo bổ đề Yoneda, $S \cong S'$. Cho $\Phi\colon \mathcal{T} \to \mathcal{T}'$ là một tương đương $k$-tuyến tính. Khi đó $\operatorname{Hom}(\Phi B, \Phi SA) \cong \operatorname{Hom}(A, B)^\ast \cong \operatorname{Hom}(\Phi A, \Phi B)^\ast \cong \operatorname{Hom}(\Phi B, S'\Phi A)$, và mọi vật đều đẳng cấu với một $\Phi B$ nào đó. Vậy $\Phi S \cong S'\Phi$.
2. Nếu $\operatorname{Hom}(P, P)$ là một trường, thì $P$ không có phần tử lũy đẳng nào ngoài $0$ và $1$, nên nó không là tổng trực tiếp của hai vật khác không. Theo @exr:dcat-one-variable, $P$ là một tổng các dịch chuyển của các môđun $k[x]/(f)$. Theo định lý phần dư Trung Hoa, mỗi môđun trong số đó là một tổng các môđun $k[x]/(p^m)$. Vậy $P \cong k[x]/(p^m)[n]$ với $p$ bất khả quy và $m \geq 1$. Vành tự đồng cấu của nó là $k[x]/(p^m)$, và đây là một trường đúng khi $m = 1$.
3. Phần này là một dự án. Một điểm $x$ của một đa tạp có số chiều $n$ cho một bó chọc trời $P$ với $SP \cong P[n]$, với $\operatorname{Hom}(P, P[i]) = 0$ khi $i < 0$, và với $\operatorname{Hom}(P, P)$ là một trường. Các điều kiện này chỉ dùng $S$ và phép dịch chuyển. Nếu lớp chính tắc hoặc lớp phản chính tắc là dồi dào, thì không có vật nào khác thỏa mãn chúng, sai khác một phép dịch chuyển. Trên một đường cong elliptic lớp chính tắc là tầm thường, nên $S$ là phép dịch chuyển $1$ bước. Khi đó mỗi phân thớ đường thẳng cũng thỏa mãn các điều kiện này.
:::

::: solution exr:dcat-generators
1. Ta có $\operatorname{Hom}(R, X[n]) = H^n(X)$. Nếu mọi nhóm này bằng $0$, thì $X$ là acyclic, nên $X \cong 0$.
2. Một môđun xạ ảnh hữu hạn sinh là một hạng tử trực tiếp của một $R^n$ nào đó. Vậy một tổng hữu hạn các dịch chuyển của những môđun như thế nằm trong $\langle R \rangle_1$. Cho $X$ nằm trong $\mathsf{D}^b(\mathsf{mod}_R)$. Theo @thm:dcat-hereditary nó là một tổng hữu hạn của các môđun $M[i]$ với $M$ hữu hạn sinh. Mỗi $M$ có một giải thức $0 \to P_1 \to P_0 \to M \to 0$ gồm các môđun xạ ảnh hữu hạn sinh. Nó cho tam giác $P_0 \to M \to P_1[1] \to P_0[1]$. Tổng các dịch chuyển của những tam giác này cho thấy $X$ nằm trong $\langle R \rangle_2$. Ngược lại, các phức bị chặn có đối đồng điều hữu hạn sinh chứa $R$ và đóng đối với mọi phép toán nói trên.
3. Phần này là một dự án. Kết luận là một định lý kiểu Brown: trên một đa tạp trơn và riêng, mọi hàm tử đối đồng điều phản biến kiểu hữu hạn từ phạm trù dẫn xuất bị chặn đến các không gian vectơ đều biểu diễn được. Ở đây không dùng tổng trực tiếp vô hạn nào. Vật sinh mạnh thay chỗ cho chúng, vì mọi vật đều đạt được sau một số bước bị chặn.
:::

::: solution exr:dcat-two-terms
Trên $\mathbb{Z}/4$ các phép biến đổi hàng và cột đưa mỗi ma trận về một dạng đường chéo với các phần tử $1$, $2$ và $0$. Một phần tử đường chéo $1$ cho một hạng tử co rút được. Vậy $X$ là tổng của $s$ bản sao của $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$, của $k$ bản sao của $\mathbb{Z}/4$ và của $l$ bản sao của $\mathbb{Z}/4[-1]$. Các điều kiện là $s + k \leq 2$ và $s + l \leq 2$. Các số này được xác định bởi cấp của $H^0(X)$, của $H^1(X)$ và của $2H^0(X)$. Có $9$ lớp với $s = 0$, $4$ lớp với $s = 1$ và $1$ lớp với $s = 2$. Vậy có $14$ lớp.

Nếu cả hai hạng đều là $2$, thì các hạng của phần co rút được bằng nhau, nên $k = l$. Còn lại điều kiện $s + k \leq 2$, cho $6$ lớp. Phép kiểm thử trong `examples/A10/dcat` chạy qua cả $256$ ma trận cỡ $2 \times 2$ và tìm được cùng $6$ lớp đó.
:::

::: solution exr:dcat-lean-localization
Mathlib có khẳng định này theo cả hai chiều là `DerivedCategory.isIso_Q_map_iff_quasiIso`.

```lean
import Mathlib

open CategoryTheory

universe w v u

example {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{w} C]
    {K L : CochainComplex C ℤ} (f : K ⟶ L) [QuasiIso f] :
    IsIso (DerivedCategory.Q.map f) := by
  rw [DerivedCategory.isIso_Q_map_iff_quasiIso]
  infer_instance
```
:::

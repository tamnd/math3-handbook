---
title: Đại số cơ bản và nhóm Brauer
source: content/A6-modules/14-morita-equivalence/06-mrt-basic.md
source_hash: "b4eac9c9"
translator: agent
reviewed_by: ""
---

Trên một vành Artin trái, mỗi lớp Morita chứa một vành cơ bản, trong đó không có môđun xạ ảnh không phân tích được nào lặp lại.

## Vành cơ bản

Cho $R$ là Artin trái. Khi đó $R$ có độ dài hữu hạn như một môđun trái theo @thm:jrad-hopkins-levitzki. Theo @thm:flen-krull-schmidt và @thm:lmod-summands-idempotents, $R = Re_1 \oplus \dots \oplus Re_m$ với các [[primitive-idempotent|lũy đẳng nguyên thủy]] trực giao đầy đủ $e_i$. Các $Re_i$ là các [[principal-indecomposable-module|môđun không phân tích được chính]] (@def:jrad-principal-indecomposable), và @thm:flen-krull-schmidt cho thấy các lớp đẳng cấu của chúng, cùng với bội, không phụ thuộc vào cách chọn các $e_i$.

::: definition def:mrt-basic-algebra (Vành cơ bản)
Một vành Artin trái $R$ là một **vành cơ bản** khi, trong một phân tích $R = Re_1 \oplus \dots \oplus Re_m$ thành các môđun không phân tích được chính, không có hai $Re_i$ nào đẳng cấu với nhau. Một đại số cơ bản trên một trường là một vành cơ bản đồng thời là một đại số hữu hạn chiều.
:::

::: lean def:mrt-basic-algebra
:::

Một vành chia là cơ bản, với $m = 1$. Một tích $D_1 \times \dots \times D_m$ các vành chia cũng vậy: đơn vị $e_i$ của $D_i$ tác động như $1$ trên $Re_i = D_i$ và như $0$ trên $Re_j$ với $j \neq i$. Vành $M_2(k)$ không cơ bản: $M_2(k)E_{11} \cong M_2(k)E_{22}$, vì cả hai đều là môđun cột $k^2$.

::: theorem thm:mrt-basic (Vành cơ bản của một lớp Morita) {lean="none: chứng minh dựa vào hệ quả về vành góc, mà Lean chưa có"}
Cho $R = Re_1 \oplus \dots \oplus Re_m$ là Artin trái với các lũy đẳng nguyên thủy trực giao đầy đủ $e_i$. Chọn $i_1, \dots, i_s$ sao cho mỗi $Re_i$ đẳng cấu với đúng một $Re_{i_j}$, và đặt $e = e_{i_1} + \dots + e_{i_s}$. Khi đó

1. $e$ là một lũy đẳng đầy đủ, và $R \sim eRe$;
2. $eRe$ là một vành cơ bản, với phân tích $eRe = eRe_{i_1} \oplus \dots \oplus eRe_{i_s}$.
:::

::: proof
1. $e$ là một lũy đẳng, vì các $e_{i_j}$ trực giao, và $Re = Re_{i_1} \oplus \dots \oplus Re_{i_s}$. Mỗi $Re_i$ đẳng cấu với một hạng tử của $Re$, nên $R$ là một hạng tử của $(Re)^m$, và $Re$ là một môđun sinh. Theo @prop:mrt-full-idempotent, $e$ đầy đủ, và @cor:mrt-corner cho $R \sim eRe$ với tương đương $F(M) = eM$.

2. $F(Re) = eRe$ là vành $eRe$ xem như một môđun trái trên chính nó. Môđun $Re$ là Artin, vì là một hạng tử của $R$, nên $eRe$ là Artin trái theo @thm:mrt-keeps. Các $e_{i_j}$ nằm trong $eRe$, chúng trực giao, và tổng $e$ của chúng là đơn vị của $eRe$. Vậy $eRe = \bigoplus_j (eRe)e_{i_j}$, và $(eRe)e_{i_j} = eRe_{i_j} = F(Re_{i_j})$. Mỗi $F(Re_{i_j})$ không phân tích được theo @thm:mrt-keeps, nên mỗi $e_{i_j}$ là nguyên thủy trong $eRe$. Nếu $F(Re_{i_j}) \cong F(Re_{i_l})$, thì $Re_{i_j} \cong GF(Re_{i_j}) \cong GF(Re_{i_l}) \cong Re_{i_l}$, nên $j = l$.
:::

Ta gọi $eRe$ là vành cơ bản của $R$. @exr:mrt-basic-unique chỉ ra rằng nó không phụ thuộc vào các lựa chọn, sai khác một đẳng cấu, và rằng các vành Artin trái tương đương Morita với nhau có các vành cơ bản đẳng cấu.

::: example ex:mrt-basic-examples (Các vành cơ bản)
1. Cho $R = M_2(k) \times k$. Các lũy đẳng $(E_{11}, 0)$, $(E_{22}, 0)$, $(0, 1)$ đầy đủ và trực giao. Mỗi lũy đẳng $e$ trong số đó có $eRe \cong k$, nên $\operatorname{End}_R(Re) \cong k$ không có lũy đẳng nào khác $0$ và $1$, và $e$ nguyên thủy. Hai lũy đẳng đầu cho các môđun đẳng cấu. Với $e = (E_{11}, 1)$, $eRe = kE_{11} \times k \cong k \times k$. Vậy $M_2(k) \times k \sim k \times k$, như trong @ex:mrt-product.
2. $\Lambda = T_2(k)$ là cơ bản: các môđun không phân tích được chính $\Lambda E_{11}$ và $\Lambda E_{22}$ của nó có số chiều $1$ và $2$ (@fig:jrad-pims).
3. Đại số đường đi $kA_2$ của quiver $1 \xrightarrow{a} 2$ đẳng cấu với $\Lambda$ qua $e_1 \mapsto E_{22}$, $e_2 \mapsto E_{11}$, $a \mapsto E_{12}$, nên nó cơ bản. Mỗi đại số đường đi $kQ$ của một quiver hữu hạn không có chu trình có hướng là cơ bản. Môđun $kQe_v$ của nó có các đường đi bắt đầu tại $v$ làm cơ sở. Không gian $\operatorname{Hom}(kQe_v, kQe_w) \cong e_vkQe_w$ (@prop:mrt-full-idempotent) được sinh bởi các đường đi từ $w$ đến $v$. Vậy $kQe_v \cong kQe_w$ đòi hỏi có đường đi theo cả hai chiều, và khi đó $v = w$. Ngoài ra $e_vkQe_v = ke_v$, nên $kQe_v$ không phân tích được.
:::

@fig:mrt-basic biểu diễn các vành này bằng quiver: mỗi môđun không phân tích được chính, sai khác một đẳng cấu, ứng với một đỉnh.

::: figure fig:mrt-basic {fig=a6-mrt-basic width=0.95}
Ba lớp Morita và các vành cơ bản của chúng. Bên trái: $M_2(k) \times k$ có ba môđun không phân tích được chính, hai trong số đó đẳng cấu, và vành cơ bản $k \times k$ của nó có hai đỉnh. Ở giữa: $T_2(k)$ và $kA_2$ là cơ bản, với hai đỉnh và một mũi tên. Bên phải: $M_3(k)$ thuộc lớp của $k$, một đỉnh.
:::

::: algorithm alg:mrt-basic (Vành cơ bản của một tích các vành ma trận) {lean="none: chứng minh rằng phương pháp đúng dựa vào vành cơ bản của một lớp Morita, mà Lean chưa có"}
Đầu vào: một số nguyên tố $p$ và các cỡ $n_1, \dots, n_r$. Đầu ra: lũy đẳng $e$ của @thm:mrt-basic cho $R = M_{n_1}(\mathbb{F}_p) \times \dots \times M_{n_r}(\mathbb{F}_p)$, và số chiều của $R$, $ReR$ và $eRe$.

1. viết $R$ như các ma trận chéo khối cỡ $n_1 + \dots + n_r$, với cơ sở gồm các ma trận đơn vị cơ sở của các khối
2. cho $e$ có một số $1$ ở vị trí đầu tiên của mỗi khối và $0$ ở những chỗ khác
3. kiểm tra rằng $e^2 = e$ và rằng $e$ nằm trong bao tuyến tính của cơ sở
4. tính $\dim ReR$ từ các tích $aeb$ của các phần tử cơ sở, và kiểm tra rằng nó bằng $\dim R$
5. tính $eRe$ từ các tích $eae$, và kiểm tra rằng nó giao hoán; trả về $e$ và ba số chiều
:::

Hàm `BasicAlgebra` của `examples/A6/morita` thực hiện các bước 3 đến 5. Bước 4 là @prop:mrt-full-idempotent. Bước 5 phù hợp với các tích các vành ma trận trên $\mathbb{F}_p$, có vành cơ bản là $\mathbb{F}_p^r$. Nó loại bỏ các vành cơ bản không giao hoán, như $T_2(\mathbb{F}_p)$ với $e = 1$. @exr:mrt-compute-basic sử dụng hàm này.

## Tương đương Brauer là tương đương Morita

::: proposition prop:mrt-brauer (Tương đương Brauer và tương đương Morita) {lean="none: chứng minh dựa vào định lý Morita, mà Lean chưa có"}
Các đại số đơn tâm $A$ và $B$ trên một trường $k$ tương đương Brauer đúng khi chúng tương đương Morita với nhau trên $k$.
:::

::: proof
Nếu $M_m(A) \cong M_n(B)$ như các $k$-đại số, thì $A \sim M_m(A) \cong M_n(B) \sim B$ trên $k$ theo @thm:mrt-matrix, mà các hàm tử của nó là $k$-tuyến tính. Ngược lại, cho $F$ là một tương đương $k$-tuyến tính. Theo @thm:artw-wedderburn, $A \cong M_r(D)$ và $B \cong M_s(D')$ như các $k$-đại số, với các đại số chia $D$ và $D'$. $A$-môđun đơn $V = D^r$ được gửi đến một $B$-môđun đơn $FV$ theo @thm:mrt-keeps, và $FV \cong D'^s$, môđun đơn duy nhất theo @thm:artw-matrix-simple. Vì $F$ đầy đủ và trung thành và $k$-tuyến tính, nó cho một đẳng cấu $k$-đại số $\operatorname{End}_A(V) \to \operatorname{End}_B(FV)$. Các đại số này là $D^{\mathrm{op}}$ và $D'^{\mathrm{op}}$ như các $k$-đại số theo @thm:artw-matrix-simple, nên $D \cong D'$ trên $k$. Khi đó $M_s(A) \cong M_{rs}(D) \cong M_{rs}(D') \cong M_r(B)$ như các $k$-đại số, và $A$ và $B$ tương đương Brauer theo @def:csa-brauer-equivalence.
:::

Điều kiện “trên $k$” là cần thiết. Cho $k = \mathbb{Q}(\sqrt 2)$, $D = (-1, \sqrt 2)_k$ và $D' = (-1, -\sqrt 2)_k$. Tự đẳng cấu $\sqrt 2 \mapsto -\sqrt 2$ của $k$, cùng với $i \mapsto i$ và $j \mapsto j$, là một đẳng cấu vành $D \to D'$, nên $D \sim D'$ như các vành. Nhúng $k$ vào $\mathbb{R}$ với $\sqrt 2 > 0$. Khi đó $D \otimes_k \mathbb{R}$ có ước của không $j - 2^{1/4}$, vì $j^2 = \sqrt 2$, và $D' \otimes_k \mathbb{R} \cong (-1, -1)_{\mathbb{R}} = \mathbb{H}$ sau phép đổi $j \mapsto 2^{-1/4}j$. Một đẳng cấu $k$-đại số $D \cong D'$ sẽ cho $D \otimes_k \mathbb{R} \cong \mathbb{H}$, một đại số không có ước của không. Vậy $D$ và $D'$ không tương đương Brauer. @fig:mrt-brauer biểu diễn các lớp Morita của các đại số đơn trên $\mathbb{R}$.

::: figure fig:mrt-brauer {fig=a6-mrt-brauer width=0.9}
Các đại số đơn hữu hạn chiều trên $\mathbb{R}$ trong ba lớp Morita, là các cột $M_n(\mathbb{R})$, $M_n(\mathbb{C})$ và $M_n(\mathbb{H})$ với $n = 1, 2, 3$. Các cột của $\mathbb{R}$ và $\mathbb{H}$ gồm các đại số tâm trên $\mathbb{R}$ và là hai lớp của $\operatorname{Br}(\mathbb{R})$.
:::

::: check chk:mrt-basic
1. Vành cơ bản của $M_4(\mathbb{H})$ là gì?
2. $k \times k$ có phải là một vành cơ bản không?
3. $M_2(\mathbb{H})$ và $\mathbb{H}$ có tương đương Brauer không?
:::

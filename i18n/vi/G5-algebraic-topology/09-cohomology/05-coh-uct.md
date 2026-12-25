---
title: "Định lý hệ số phổ dụng"
source: content/G5-algebraic-topology/09-cohomology/05-coh-uct.md
source_hash: "fa8344f1"
translator: agent
reviewed_by: ""
---

Với một phức xích gồm các nhóm abel tự do, mục này chứng minh rằng đồng điều nguyên xác định đối đồng điều thông qua $\operatorname{Hom}$ và $\operatorname{Ext}$, và xác định đồng điều với hệ số thông qua $\otimes$ và $\operatorname{Tor}$.

## Phát biểu

Cho $C$ là một phức xích và $G$ là một nhóm abel. Với một đối chu trình $\varphi \in \operatorname{Hom}(C_n, G)$ và một chu trình $z \in C_n$, giá trị $\varphi(z)$ chỉ phụ thuộc vào các lớp của $\varphi$ và $z$, theo phép tính ở Mục 9.1. Vậy có một đồng cấu
$$ \operatorname{ev} \colon H^n(C; G) \to \operatorname{Hom}(H_n(C), G) , \qquad \operatorname{ev}[\varphi]([z]) = \varphi(z) . $$ {#eq:coh-evaluation}
Đồng cấu này tự nhiên: với một ánh xạ xích $f \colon C \to C'$ và một đối chu trình $\varphi$ của $C'$, ta có $\operatorname{ev}(f^* [\varphi]) = \operatorname{ev}[\varphi] \circ f_*$.

::: theorem thm:coh-uct (Định lý hệ số phổ dụng cho đối đồng điều) {lean="none: Mathlib không có định lý hệ số phổ dụng"}
Cho $C$ là một phức xích gồm các nhóm abel tự do, và cho $G$ là một nhóm abel. Với mỗi $n$ có một dãy khớp ngắn
$$ 0 \to \operatorname{Ext}(H_{n-1}(C), G) \to H^n(C; G) \xrightarrow{\operatorname{ev}} \operatorname{Hom}(H_n(C), G) \to 0 . $$ {#eq:coh-uct}
Dãy này tự nhiên đối với các ánh xạ xích $C \to C'$ giữa các phức xích tự do. Nó chẻ ra, nên
$$ H^n(C; G) \cong \operatorname{Hom}(H_n(C), G) \oplus \operatorname{Ext}(H_{n-1}(C), G) , $$
nhưng phép chẻ không tự nhiên.
:::

Ta gọi kết quả này là **định lý hệ số phổ dụng** (@fig:coh-uct-diagram). Nó áp dụng cho các xích kỳ dị, đơn hình và tế bào, vốn là tự do. Với một không gian $X$ nó có dạng
$$ H^n(X; G) \cong \operatorname{Hom}(H_n(X), G) \oplus \operatorname{Ext}(H_{n-1}(X), G) . $$ {#eq:coh-uct-space}

::: figure fig:coh-uct-diagram {fig=g5-coh-uct-diagram width=0.9}
Định lý hệ số phổ dụng dưới dạng một dãy khớp ngắn gồm ba nhóm. Nhóm bên trái đến từ phần xoắn của $H_{n-1}$, và nhóm bên phải đến từ $H_n$. Mũi tên nét đứt đi ngược lại là một phép chẻ. Nó tồn tại, nhưng phụ thuộc vào một lựa chọn.
:::

## Chứng minh

::: proof
Viết $Z_n$ và $B_n$ cho các chu trình và các biên của $C$ ở bậc $n$, và $i_n \colon B_n \to Z_n$ cho phép nhúng.

1. *Một dãy chẻ ra.* Các nhóm $Z_n$ và $B_{n-1}$ là nhóm con của các nhóm tự do $C_n$ và $C_{n-1}$, nên chúng tự do (@prop:coh-subgroup-free). Dãy
$$ 0 \to Z_n \to C_n \xrightarrow{\partial} B_{n-1} \to 0 $$ {#eq:coh-uct-split}
là khớp, và nó chẻ ra vì $B_{n-1}$ tự do (@prop:modh-free-splits). Xem $Z$ và $B$ như các phức xích với các ánh xạ biên bằng không. Khi đó @eq:coh-uct-split là một dãy khớp ngắn các phức xích $0 \to Z \to C \to B' \to 0$, với $B'_n = B_{n-1}$, vì $\partial \partial = 0$.
2. *Dãy đối ngẫu.* Theo phần 2 của @lem:coh-dual, dãy đối ngẫu $0 \to \operatorname{Hom}(B', G) \to \operatorname{Hom}(C, G) \to \operatorname{Hom}(Z, G) \to 0$ là khớp. Hai phức đối xích ở hai đầu có các đối biên bằng không, nên chúng chính là đối đồng điều của mình. Dãy khớp dài @eq:coh-long-exact có dạng
$$ \cdots \to \operatorname{Hom}(Z_{n-1}, G) \xrightarrow{\delta} \operatorname{Hom}(B_{n-1}, G) \to H^n(C; G) \to \operatorname{Hom}(Z_n, G) \xrightarrow{\delta} \operatorname{Hom}(B_n, G) \to \cdots . $$
3. *Ánh xạ nối.* Ta chứng tỏ rằng $\delta$ là phép hạn chế $i_n^*$, với $i_n^* \varphi = \varphi \circ i_n$. Cho $\varphi \colon Z_n \to G$. Mở rộng nó thành $\tilde{\varphi} \colon C_n \to G$ nhờ phép chẻ. Khi đó $\delta \tilde{\varphi} = \tilde{\varphi} \circ \partial_{n+1}$, và $\partial_{n+1}$ nhận giá trị trong $B_n \subseteq Z_n$. Vậy $\delta \tilde{\varphi}$ là kéo lùi của $\varphi \circ i_n$ dọc theo $\partial \colon C_{n+1} \to B_n$. Theo định nghĩa của ánh xạ nối, $\delta \varphi = \varphi \circ i_n$.
4. *Hạt nhân và đối hạt nhân.* Dãy khớp dài cho dãy khớp ngắn
$$ 0 \to \operatorname{coker} i_{n-1}^* \to H^n(C; G) \to \ker i_n^* \to 0 . $$
Một ánh xạ $Z_n \to G$ triệt tiêu $B_n$ chính là một ánh xạ $H_n(C) \to G$, nên $\ker i_n^* = \operatorname{Hom}(H_n(C), G)$. Ánh xạ $H^n(C; G) \to \ker i_n^*$ hạn chế một đối chu trình lên các chu trình, nên nó là $\operatorname{ev}$. Dãy $0 \to B_{n-1} \xrightarrow{i_{n-1}} Z_{n-1} \to H_{n-1}(C) \to 0$ là một giải thức tự do của $H_{n-1}(C)$. Vậy $\operatorname{coker} i_{n-1}^* = \operatorname{Ext}(H_{n-1}(C), G)$ theo @def:coh-ext. Điều này cho @eq:coh-uct.
5. *Tính tự nhiên và phép chẻ.* Một ánh xạ xích $f$ biến chu trình thành chu trình và biên thành biên. Vậy nó biến các dãy ở bước 1 và bước 4 thành các dãy tương ứng của $C'$, và tính tự nhiên của @eq:coh-long-exact cho tính tự nhiên của @eq:coh-uct. Trên số hạng $\operatorname{Ext}$, $f$ biến giải thức tự do này thành giải thức tự do kia, và @thm:coh-ext-well-defined chỉ ra rằng ánh xạ thu được là ánh xạ cảm sinh bởi $f_*$. Về phép chẻ, cho $\psi \in \operatorname{Hom}(H_n(C), G)$, xem $\psi$ như một ánh xạ $Z_n \to G$ triệt tiêu $B_n$, và mở rộng nó thành $\tilde{\psi} \colon C_n \to G$ nhờ phép chẻ ở bước 1. Khi đó $\delta \tilde{\psi} = \tilde{\psi} \circ \partial = \psi \circ \partial = 0$, vì $\partial$ nhận giá trị trong $B_n$. Vậy $\tilde{\psi}$ là một đối chu trình, và $\operatorname{ev}[\tilde{\psi}] = \psi$. Ánh xạ $\psi \mapsto [\tilde{\psi}]$ là một nghịch đảo phải của $\operatorname{ev}$, và dãy chẻ ra theo @thm:modh-split.
:::

Phép chẻ ở bước 5 phụ thuộc vào phép chẻ ở bước 1. Ví dụ tiếp theo chỉ ra rằng không có cách chọn phép chẻ nào làm chúng trở nên tự nhiên. Cho $q \colon \mathbb{R}P^2 \to S^2$ co khung $1$ chiều $\mathbb{R}P^1$ của cấu trúc CW trong @prop:cw-projective về một điểm. Lấy $G = \mathbb{Z}/2$.

* Trong $S^2$, $H_1(S^2) = 0$, nên $H^2(S^2; \mathbb{Z}/2) \cong \operatorname{Hom}(H_2(S^2), \mathbb{Z}/2) \cong \mathbb{Z}/2$, không có phần $\operatorname{Ext}$.
* Trong $\mathbb{R}P^2$, $H_2(\mathbb{R}P^2) = 0$, nên $H^2(\mathbb{R}P^2; \mathbb{Z}/2) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, không có phần $\operatorname{Hom}$.
* Ánh xạ $q^*$ trên $H^2(\cdot; \mathbb{Z}/2)$ là một đẳng cấu. Ánh xạ xích $q_\sharp \colon C_\bullet(\mathbb{R}P^2, \mathbb{R}P^1) \to C_\bullet(S^2, \mathrm{pt})$ giữa các phức tự do là một đẳng cấu trên đồng điều (@prop:exc-good-pair-quotient), nên nó là một đẳng cấu trên $H^2(\cdot; \mathbb{Z}/2)$ theo @cor:coh-quasi-iso ở dưới. Theo các dãy của các cặp, $H^2(S^2, \mathrm{pt}; \mathbb{Z}/2) \to H^2(S^2; \mathbb{Z}/2)$ là một đẳng cấu, và $H^2(\mathbb{R}P^2, \mathbb{R}P^1; \mathbb{Z}/2) \to H^2(\mathbb{R}P^2; \mathbb{Z}/2)$ là toàn ánh, vì $H^2(\mathbb{R}P^1; \mathbb{Z}/2) = 0$. Một toàn ánh giữa hai nhóm cấp $2$ là một đẳng cấu.

Một phép chẻ tự nhiên sẽ buộc $q^*$ biến phần $\operatorname{Hom}$ của $H^2(S^2; \mathbb{Z}/2)$ vào phần $\operatorname{Hom}$ của $H^2(\mathbb{R}P^2; \mathbb{Z}/2)$, vốn bằng $0$. Khi đó $q^* = 0$, mâu thuẫn. Dãy @eq:coh-uct là tự nhiên, chỉ có tổng trực tiếp là không.

Nếu mọi $H_n(C)$ đều tự do, các số hạng $\operatorname{Ext}$ triệt tiêu và $H^n(C; G) \cong \operatorname{Hom}(H_n(C), G)$. Nếu $G$ là một trường có đặc số $0$, như $\mathbb{Q}$ hay $\mathbb{R}$, thì $\operatorname{Ext}(A, G) = 0$ với $A$ hữu hạn sinh, vì $G = n G$, và $H^n(C; G)$ là không gian vectơ đối ngẫu của $H_n(C; G)$. Với các nhóm hữu hạn sinh $H_n(C) \cong \mathbb{Z}^{b_n} \oplus T_n$ trong đó $T_n$ hữu hạn, và $G = \mathbb{Z}$,
$$ H^n(C) \cong \mathbb{Z}^{b_n} \oplus T_{n-1} . $$ {#eq:coh-uct-z}
Phần tự do ở lại bậc $n$, còn phần xoắn dịch lên từ bậc $n - 1$ tới bậc $n$. Với $\mathbb{R}P^2$ điều này cho $\mathbb{Z}$, $0$, $\mathbb{Z}/2$, kết quả của Mục 9.4.

## Đồng điều với hệ số

Cùng chứng minh đó, với $\cdot \otimes G$ thay cho $\operatorname{Hom}(\cdot, G)$, cho đồng điều với hệ số.

::: theorem thm:coh-uct-homology (Định lý hệ số phổ dụng cho đồng điều) {lean="none: Mathlib không có định lý hệ số phổ dụng"}
Cho $C$ là một phức xích gồm các nhóm abel tự do, và cho $G$ là một nhóm abel. Với mỗi $n$ có một dãy khớp ngắn tự nhiên
$$ 0 \to H_n(C) \otimes G \to H_n(C; G) \to \operatorname{Tor}(H_{n-1}(C), G) \to 0 . $$ {#eq:coh-uct-homology}
Dãy này chẻ ra, nhưng phép chẻ không tự nhiên.
:::

::: proof
Nhân tensor dãy chẻ ra @eq:coh-uct-split với $G$. Theo @lem:coh-right-exact, kết quả $0 \to Z \otimes G \to C \otimes G \to B' \otimes G \to 0$ là khớp. Các phức ở hai đầu có các biên bằng không, và dãy khớp dài của đồng điều (@thm:exc-long-exact) có dạng
$$ \cdots \to B_n \otimes G \xrightarrow{i_n \otimes 1} Z_n \otimes G \to H_n(C; G) \to B_{n-1} \otimes G \xrightarrow{i_{n-1} \otimes 1} Z_{n-1} \otimes G \to \cdots . $$
Như ở bước 3 của chứng minh @thm:coh-uct, ánh xạ nối là $i \otimes 1$. Vậy ta được một dãy khớp ngắn $0 \to \operatorname{coker}(i_n \otimes 1) \to H_n(C; G) \to \ker(i_{n-1} \otimes 1) \to 0$. Theo @lem:coh-right-exact áp dụng cho $B_n \to Z_n \to H_n(C) \to 0$, đối hạt nhân là $H_n(C) \otimes G$. Hạt nhân là $\operatorname{Tor}(H_{n-1}(C), G)$ theo @def:coh-tor. Tính tự nhiên suy ra như trước. Phép chiếu $C_n \to Z_n$ của phép chẻ ở bước 1, nhân tensor với $G$, cho một ánh xạ $H_n(C; G) \to H_n(C) \otimes G$ làm chẻ dãy.
:::

Với $\mathbb{R}P^2$ và $G = \mathbb{Z}/2$, định lý cho $H_2(\mathbb{R}P^2; \mathbb{Z}/2) \cong 0 \oplus \operatorname{Tor}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, như trong @prop:coh-rp2. Lớp $\sigma + \tau$ tìm được ở đó là phần $\operatorname{Tor}$.

::: corollary cor:coh-quasi-iso (Các ánh xạ xích là đẳng cấu trên đồng điều) {lean="none: chứng minh cần định lý hệ số phổ dụng, mà Mathlib không có"}
Cho $f \colon C \to C'$ là một ánh xạ xích giữa các phức xích gồm các nhóm abel tự do sao cho $f_* \colon H_n(C) \to H_n(C')$ là một đẳng cấu với mỗi $n$. Khi đó với mỗi nhóm abel $G$ và mỗi $n$, các ánh xạ $f^* \colon H^n(C'; G) \to H^n(C; G)$ và $f_* \colon H_n(C; G) \to H_n(C'; G)$ là các đẳng cấu.
:::

::: proof
Theo tính tự nhiên, $f$ biến dãy @eq:coh-uct của $C'$ thành dãy của $C$. Các ánh xạ trên các số hạng ở hai đầu được cảm sinh bởi các đẳng cấu $f_*$ trên $H_n$ và $H_{n-1}$, nên chúng là các đẳng cấu. Theo bổ đề năm (@prop:exc-five-lemma), áp dụng với các số không ở hai đầu, ánh xạ ở giữa $f^*$ là một đẳng cấu. Lập luận tương tự áp dụng cho @eq:coh-uct-homology.
:::

Với ánh xạ xích của @thm:shom-simplicial-singular, đồng điều và đối đồng điều đơn hình và kỳ dị với hệ số trùng nhau, và chứng minh phần 1 của @prop:coh-cellular được hoàn tất. Chương 8 không cho ánh xạ xích nào giữa các xích tế bào và các xích kỳ dị. Vậy với đồng điều tế bào có hệ số, các dãy chẻ ra chỉ cho một đẳng cấu trừu tượng với các nhóm kỳ dị, như trong phần 2 của @prop:coh-cellular.

## Hai thuật toán

::: algorithm alg:coh-coboundary (Đối đồng điều từ các ma trận đối biên)
1. đầu vào: các ma trận biên $\partial_n$ của một phức xích tự do hữu hạn, với $c_n$ là số ô $n$ chiều
2. với mỗi $n$, cho $\delta^n$ là ma trận chuyển vị của $\partial_{n+1}$, một ma trận có $c_{n+1}$ hàng và $c_n$ cột
3. tính dạng chuẩn Smith của mỗi $\delta^n$, với hạng $r_n$ và các nhân tử bất biến $d_1, \dots, d_{r_n}$
4. trả về $H^n = \mathbb{Z}^{c_n - r_n - r_{n-1}} \oplus \bigoplus_{d_i > 1} \mathbb{Z}/d_i$, trong đó các $d_i$ là các nhân tử của $\delta^{n-1}$
:::

Hạng của nhóm các đối chu trình $\ker \delta^n$ là $c_n - r_n$, và nhóm các đối biên $\operatorname{im} \delta^{n-1}$ có hạng $r_{n-1}$. Dạng Smith của $\delta^{n-1}$ chỉ ra rằng nhóm thương có phần xoắn $\mathbb{Z}/d_i$, như trong @thm:shom-snf-homology. Trên $\mathbb{Z}/p$ các bước đó vẫn dùng được, với hạng lấy trên trường $\mathbb{Z}/p$.

::: algorithm alg:coh-uct (Đối đồng điều từ đồng điều)
1. đầu vào: các nhóm đồng điều $H_n = \mathbb{Z}^{b_n} \oplus \bigoplus_i \mathbb{Z}/t_{n,i}$ của một phức xích tự do, và một nhóm $G$ là $\mathbb{Z}$ hoặc $\mathbb{Z}/m$
2. với mỗi $n$, tính $\operatorname{Hom}(H_n, G)$ như $G^{b_n}$ cộng với $\operatorname{Hom}(\mathbb{Z}/t_{n,i}, G)$ với mỗi $i$, theo @prop:modh-hom-cyclic
3. tính $\operatorname{Ext}(H_{n-1}, G)$ như tổng của các $\operatorname{Ext}(\mathbb{Z}/t_{n-1,i}, G)$, theo @prop:coh-ext-cyclic
4. trả về $H^n(G) = \operatorname{Hom}(H_n, G) \oplus \operatorname{Ext}(H_{n-1}, G)$, theo @thm:coh-uct
:::

Gói `examples/G5/cohomology` làm theo cả hai thuật toán, với phương thức `Cohomology` và hàm `UCT`. Với các không gian xuyên suốt của Chương 6, hai thuật toán cho cùng kết quả, với các hệ số $\mathbb{Z}$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ và $\mathbb{Z}/5$:

| Không gian | $H_0, H_1, H_2$ | $H^0, H^1, H^2$ | $H^0, H^1, H^2$ với $\mathbb{Z}/2$ |
| --- | --- | --- | --- |
| mặt xuyến | $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$ | $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$ | $\mathbb{Z}/2, (\mathbb{Z}/2)^2, \mathbb{Z}/2$ |
| $\mathbb{R}P^2$ | $\mathbb{Z}, \mathbb{Z}/2, 0$ | $\mathbb{Z}, 0, \mathbb{Z}/2$ | $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/2$ |
| chai Klein | $\mathbb{Z}, \mathbb{Z} \oplus \mathbb{Z}/2, 0$ | $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}/2$ | $\mathbb{Z}/2, (\mathbb{Z}/2)^2, \mathbb{Z}/2$ |
| $S^1 \vee S^1$ | $\mathbb{Z}, \mathbb{Z}^2, 0$ | $\mathbb{Z}, \mathbb{Z}^2, 0$ | $\mathbb{Z}/2, (\mathbb{Z}/2)^2, 0$ |

Chương trình cũng kiểm tra $\delta \delta = 0$ trên các phức này, trên các phép tam giác phân của mặt xuyến với $7$ đỉnh và của $\mathbb{R}P^2$ với $6$ đỉnh, và trên các không gian xạ ảnh và các không gian thấu kính của Mục 9.6.

::: check chk:coh-uct
1. Một không gian có $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}^2 \oplus \mathbb{Z}/3$, $H_2 = \mathbb{Z}/4$ và $H_n = 0$ với $n \ge 3$. Hãy tìm $H^n$ với mọi $n$.
2. Với cùng không gian đó, hãy tìm $H^n(\cdot; \mathbb{Z}/2)$ và $H_n(\cdot; \mathbb{Z}/2)$.
3. Vì sao định lý cần các nhóm $C_n$ là tự do? Hãy xem bước 1 của chứng minh.
:::

---
title: Phép liên hợp và tự đẳng cấu
source: content/A3-groups/03-homomorphisms-quotients/02-hom-automorphisms.md
source_hash: "ebcce3fa"
translator: agent
reviewed_by: ""
---

Quay một lục giác đều một góc $60°$, phản xạ nó qua trục nằm ngang, rồi quay nó trở lại. Kết quả lại là một phép phản xạ, nhưng qua trục đã quay đi $60°$ (@fig:hom-conjugation). Đi tới một chỗ khác, làm một việc ở đó rồi quay về là phép liên hợp. Đó là ánh xạ hữu ích nhất từ một nhóm vào chính nó.

::: figure fig:hom-conjugation {fig=a3-hom-conjugation width=0.55}
Một lục giác đều với các đỉnh từ 1 tới 6. Phép phản xạ $s$ có trục đi qua các đỉnh 1 và 4. Liên hợp $rsr^{-1}$ của nó bởi phép quay $r$ là phép phản xạ qua trục đi qua các đỉnh 2 và 5, tức là trục của $s$ đã quay bởi $r$.
:::

## Tự đẳng cấu

::: definition def:hom-automorphism (Tự đẳng cấu)
Một **tự đẳng cấu** của một nhóm $G$ là một đẳng cấu từ $G$ tới $G$. Các tự đẳng cấu của $G$ lập thành một nhóm $\operatorname{Aut}(G)$ với phép hợp thành.
:::

::: lean def:hom-automorphism
:::

Hợp thành của hai tự đẳng cấu là một đồng cấu song ánh theo @prop:hom-basic, và ánh xạ ngược của một tự đẳng cấu lại là một đồng cấu. Phép hợp thành các ánh xạ có tính kết hợp, và ánh xạ đồng nhất là phần tử đơn vị. Vậy $\operatorname{Aut}(G)$ là một nhóm.

Một tự đẳng cấu là một cách đặt lại tên các phần tử mà giữ nguyên bảng Cayley. Nó đưa mỗi phần tử tới một phần tử cùng cấp, theo phần 3 của @prop:hom-basic áp dụng cho tự đẳng cấu đó và cho nghịch đảo của nó. Nó được xác định bởi các giá trị của nó trên một tập sinh, vì nó đưa một từ theo các phần tử sinh tới cùng từ đó theo các ảnh của chúng.

::: example ex:hom-automorphisms (Các nhóm tự đẳng cấu)
1. Một tự đẳng cấu của $\mathbb{Z}$ đưa phần tử sinh $1$ tới một phần tử sinh, tức là tới $1$ hoặc $-1$. Cả $x \mapsto x$ và $x \mapsto -x$ đều là tự đẳng cấu, nên $\operatorname{Aut}(\mathbb{Z})$ có hai phần tử.
2. Trong [[klein-four-group|nhóm bốn Klein]] $V_4 = \{e, a, b, c\}$ (@def:grp-klein-four), tích của hai phần tử khác nhau của $\{a, b, c\}$ là phần tử thứ ba. Vậy mọi hoán vị của $a$, $b$, $c$ giữ cố định $e$ đều giữ nguyên bảng, và $\operatorname{Aut}(V_4)$ là một bản sao của $S_3$.
3. Với $k$ thuộc $\mathbb{Z}/n$, ánh xạ $\mu_k(a) = ka$ là một đồng cấu từ $\mathbb{Z}/n$ vào chính nó. Nó là một tự đẳng cấu khi và chỉ khi $k$ là một phần tử khả nghịch. Với $n = 5$, bốn tự đẳng cấu là $\mu_1, \mu_2, \mu_3, \mu_4$.
:::

::: proposition prop:hom-aut-cyclic (Tự đẳng cấu của một nhóm cyclic)
Ánh xạ $k \mapsto \mu_k$ là một đẳng cấu từ nhóm các phần tử khả nghịch $U(n)$ (@def:grp-units-mod-n) tới $\operatorname{Aut}(\mathbb{Z}/n)$.
:::

::: lean prop:hom-aut-cyclic
:::

Chứng minh là @exr:hom-aut-cyclic-proof. Nó dùng hai sự kiện: một tự đẳng cấu $\varphi$ được xác định bởi $k = \varphi(1)$, và $\varphi(1)$ phải là một phần tử sinh, mà theo @cor:cos-generators điều đó nghĩa là $\gcd(k, n) = 1$. Vậy $\operatorname{Aut}(\mathbb{Z}/n)$ có $\varphi(n)$ phần tử, trong đó $\varphi$ này là hàm Euler.

## Phép liên hợp

::: definition def:hom-conjugation (Phép liên hợp)
Cho $g$ là một phần tử của một nhóm $G$. **Phép liên hợp** bởi $g$ là ánh xạ $c_g : G \to G$, $c_g(x) = gxg^{-1}$. Hai phần tử $x$ và $y$ là **liên hợp** khi $y = gxg^{-1}$ với một $g$ nào đó trong $G$.
:::

::: lean def:hom-conjugation
:::

Phép liên hợp bởi $g$ là một đồng cấu: $c_g(x)c_g(y) = gxg^{-1}gyg^{-1} = gxyg^{-1} = c_g(xy)$. Nó là một song ánh, với ánh xạ ngược $c_{g^{-1}}$. Vậy $c_g$ là một tự đẳng cấu. Hơn nữa
$$ c_g(c_h(x)) = g(hxh^{-1})g^{-1} = (gh)x(gh)^{-1} = c_{gh}(x) . $$
Vậy ánh xạ $g \mapsto c_g$ là một đồng cấu từ $G$ tới $\operatorname{Aut}(G)$. Một tự đẳng cấu có dạng $c_g$ là một **tự đẳng cấu trong**, và các tự đẳng cấu trong lập thành nhóm con $\operatorname{Inn}(G)$, ảnh của $g \mapsto c_g$.

Phép liên hợp thay đổi điểm nhìn, còn bước di chuyển thì giữ nguyên. @fig:hom-conjugation cho thấy điều đó với $D_6$. Trong nhóm đối xứng, nó đặt lại tên các điểm.

::: example ex:hom-conjugate-permutations (Liên hợp một hoán vị)
Cho $\sigma$ và $\tau$ là các hoán vị trong $S_n$. Nếu $\tau(i) = j$ thì
$$ \sigma\tau\sigma^{-1}(\sigma(i)) = \sigma(\tau(i)) = \sigma(j) . $$
Vậy $\sigma\tau\sigma^{-1}$ là $\tau$ với mỗi số $i$ trong các chu trình của nó được thay bởi $\sigma(i)$. Chẳng hạn, với $\sigma = (1\ 2\ 3)$ và $\tau = (1\ 2)(3\ 4)$, ta được $\sigma\tau\sigma^{-1} = (2\ 3)(1\ 4)$. Một liên hợp của một tích hai chuyển vị rời nhau lại là một tích như vậy.
:::

Điều tương tự đúng trong $D_n$ với $r$ là phép quay một góc $2\pi/n$. Theo @prop:grp-dihedral-relations, $sr^{-1} = rs$, nên
$$ rsr^{-1} = r(sr^{-1}) = r(rs) = r^2 s . $$
Với hình vuông, với $r = (1\ 2\ 3\ 4)$ và $s = (2\ 4)$, điều này là $rsr^{-1} = (1\ 3)$, tức là $s$ được đặt lại tên bởi $r$.

## Tâm

::: definition def:hom-center (Tâm)
**Tâm** của một nhóm $G$ là tập $Z(G) = \{ z \in G : zg = gz \text{ với mọi } g \in G \}$ gồm các phần tử giao hoán với mọi phần tử.
:::

::: lean def:hom-center
:::

Một phần tử $z$ nằm trong tâm khi và chỉ khi $gzg^{-1} = z$ với mọi $g$, tức là khi $c_z$ là ánh xạ đồng nhất. Vậy $Z(G)$ là hạt nhân của $g \mapsto c_g$, và nó là một nhóm con theo @prop:hom-kernel-image. Một nhóm là abel khi và chỉ khi $Z(G) = G$.

::: example ex:hom-centers (Các tâm)
1. Trong $D_4$, phép quay nửa vòng $r^2$ giao hoán với $r$, và $sr^2 = r^{-2}s = r^2 s$, nên $r^2$ giao hoán với các phần tử sinh và với mọi phần tử. Các phép quay $r$ và $r^3$ không giao hoán với $s$, vì $rsr^{-1} = r^2 s \neq s$. Một phép phản xạ $r^k s$ không giao hoán với $r$, vì $r(r^k s)r^{-1} = r^{k+2} s$. Vậy $Z(D_4) = \{e, r^2\}$.
2. Trong $S_3$, không có phần tử nào khác $e$ giao hoán với mọi phần tử. Các chuyển vị không giao hoán với $(1\ 2\ 3)$, và $(1\ 2\ 3)$ không giao hoán với $(1\ 2)$. Vậy $Z(S_3) = \{e\}$.
3. Trong $Q_8$, các phần tử $1$ và $-1$ giao hoán với mọi phần tử, và $ij = k \neq -k = ji$. Vậy $Z(Q_8) = \{1, -1\}$.
:::

::: check chk:hom-automorphisms
1. Hãy liệt kê các phần tử của $\operatorname{Aut}(\mathbb{Z}/6)$.
2. Hãy tính $(1\ 2\ 3\ 4)(1\ 3)(1\ 2\ 3\ 4)^{-1}$ bằng quy tắc đặt lại tên.
3. Tại sao một tự đẳng cấu đưa một phần tử cấp 4 tới một phần tử cấp 4?
4. $\operatorname{Inn}(G)$ là gì khi $G$ là abel?
:::

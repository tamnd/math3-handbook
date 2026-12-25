---
title: "Phẳng và tự do địa phương"
source: content/A7-commutative-algebra/12-flatness/04-flt-local.md
source_hash: "df2bf2c0"
translator: agent
reviewed_by: ""
---

Một môđun tự do có hạng $r$ đặt cùng một không gian vectơ có số chiều $r$ trên mọi điểm của $\operatorname{Spec} A$, cụ thể là $A^r \otimes_A k(\mathfrak{p}) = k(\mathfrak{p})^r$ (@fig:flt-local). Ta chứng tỏ rằng một môđun phẳng có trình bày hữu hạn trông như thế ở gần mỗi điểm.

::: figure fig:flt-local {fig=a7-flt-local width=0.9}
Bên trái: môđun tự do $A^2$ trên $A = \mathbb{Z}$, với một thớ có số chiều $2$ trên mọi iđêan nguyên tố. Bên phải: môđun $\mathbb{Z} \oplus \mathbb{Z}/3$, có thớ với số chiều $1$ trừ trên $(3)$, nơi số chiều là $2$. Môđun này không phẳng.
:::

::: proposition prop:flt-local (Tính phẳng là một tính chất địa phương)
Với một $A$-môđun $M$, các điều sau tương đương.

1. Môđun $M$ phẳng trên $A$.
2. Môđun $M_{\mathfrak{p}}$ phẳng trên $A_{\mathfrak{p}}$ với mọi iđêan nguyên tố $\mathfrak{p}$.
3. Môđun $M_{\mathfrak{m}}$ phẳng trên $A_{\mathfrak{m}}$ với mọi iđêan tối đại $\mathfrak{m}$.
:::

::: lean prop:flt-local
:::

Chứng minh là @exr:flt-local. Nó dựa trên hai sự kiện. Một $A_{\mathfrak{p}}$-môđun $N$ có $N \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{p}} \cong N \otimes_A M$, và một ánh xạ là đơn ánh ngay khi nó là đơn ánh tại mọi iđêan tối đại (@prop:lclz-exact-local).

## Các môđun phẳng trên một vành địa phương

::: theorem thm:flt-local-free (Môđun phẳng hữu hạn sinh trên một vành địa phương là tự do)
Cho $(A, \mathfrak{m})$ là một vành địa phương và $M$ là một $A$-môđun phẳng hữu hạn sinh. Khi đó $M$ là tự do, và mọi tập sinh tối tiểu của $M$ là một cơ sở. Nói riêng, mọi môđun phẳng có trình bày hữu hạn trên một vành địa phương đều tự do.
:::

::: proof
Cho $x_1, \dots, x_n$ là một tập sinh tối tiểu. Theo A6, @prop:jrad-minimal-generators, ảnh của nó là một cơ sở của $M/\mathfrak{m}M$ trên $A/\mathfrak{m}$. Cho $\sum_i a_i x_i = 0$. Theo @thm:flt-equational hệ thức này là tầm thường, nên dưới dạng ma trận $x = By$ với $aB = 0$. Các $x_i$ sinh ra $M$, nên $y = Cx$ với một ma trận $C$ trên $A$, và $x = BCx$. Theo môđun $\mathfrak{m}$, các phần tử của $x$ độc lập tuyến tính, nên $BC$ rút gọn thành ma trận đơn vị. Do đó $\det(BC) \equiv 1 \pmod{\mathfrak{m}}$ là phần tử khả nghịch, và $BC$ khả nghịch. Từ $a(BC) = (aB)C = 0$ ta có $a = 0$. Vậy các $x_i$ độc lập tuyến tính, và chúng tạo thành một cơ sở.
:::

::: lean thm:flt-local-free
:::

Môđun phải là hữu hạn sinh. Trên $\mathbb{Z}_{(p)}$, môđun $\mathbb{Q}$ là phẳng mà không tự do: hai phần tử bất kỳ của nó phụ thuộc tuyến tính, và nó không được sinh bởi một phần tử.

## Các môđun phẳng có trình bày hữu hạn

Một môđun $M$ có trình bày hữu hạn khi có một dãy khớp $A^m \to A^n \to M \to 0$ với $m$ và $n$ hữu hạn. Trên một vành Noether, mọi môđun hữu hạn sinh đều có trình bày hữu hạn.

::: definition def:flt-locally-free (Môđun tự do địa phương)
Một $A$-môđun $M$ là một **môđun tự do địa phương** khi $M_{\mathfrak{p}}$ là một $A_{\mathfrak{p}}$-môđun tự do với mọi iđêan nguyên tố $\mathfrak{p}$. Nó là tự do địa phương có hạng $r$ khi $M_{\mathfrak{p}} \cong A_{\mathfrak{p}}^r$ với mọi iđêan nguyên tố $\mathfrak{p}$.
:::

::: lean def:flt-locally-free
:::

Chỉ cần biết rằng $M_{\mathfrak{m}}$ tự do với các iđêan tối đại $\mathfrak{m}$ là đủ, vì $M_{\mathfrak{p}}$ là một địa phương hóa của $M_{\mathfrak{m}}$ khi $\mathfrak{p} \subseteq \mathfrak{m}$.

::: proposition prop:flt-projective (Phẳng, xạ ảnh và tự do địa phương)
Với một $A$-môđun $M$ có trình bày hữu hạn, các điều sau tương đương.

1. Môđun $M$ là phẳng.
2. Môđun $M$ là xạ ảnh.
3. Môđun $M$ là tự do địa phương.

Cho $r \ge 0$, và đặt $\operatorname{Fitt}_{-1}(M) = 0$. Một $A$-môđun hữu hạn sinh $M$ là tự do địa phương có hạng $r$ đúng khi $\operatorname{Fitt}_r(M) = A$ và $\operatorname{Fitt}_{r - 1}(M) = 0$.
:::

::: proof
*Phần 1 kéo theo phần 2.* Cho $x = (x_i)$ là một cột các phần tử sinh, và cho các hàng của một ma trận $P$ cỡ $m \times n$ sinh ra các hệ thức giữa chúng, nên $Px = 0$. Theo phần 3 của @thm:flt-equational, $x = By$ với $PB = 0$ và $y \in M^q$. Định nghĩa $s : M \to A^q$ bằng cách gửi $x_i$ thành hàng thứ $i$ của $B$. Ánh xạ này xác định tốt, vì $PB = 0$ nói rằng các hàng của $B$ thỏa mãn mọi hệ thức. Định nghĩa $\pi : A^q \to M$ bởi $e_j \mapsto y_j$. Khi đó $\pi s(x_i) = \sum_j b_{ij} y_j = x_i$, nên $\pi s = 1_M$. Do đó $M$ là một hạng tử trực tiếp của $A^q$, và nó là xạ ảnh (A6, @thm:proj-equivalent).

*Phần 2 kéo theo phần 3.* Nếu $M \oplus N$ là tự do, thì $M_{\mathfrak{p}} \oplus N_{\mathfrak{p}}$ cũng tự do trên $A_{\mathfrak{p}}$. Vậy $M_{\mathfrak{p}}$ là hữu hạn sinh và xạ ảnh, và nó là tự do theo A6, @prop:jrad-local-free.

*Phần 3 kéo theo phần 1.* Các môđun tự do là phẳng, nên $M$ phẳng theo @prop:flt-local.

*Các iđêan Fitting.* Chúng không phụ thuộc vào các phần tử sinh (A6, @thm:talg-fitting-invariant), và $\operatorname{Fitt}_j(M_{\mathfrak{p}}) = \operatorname{Fitt}_j(M)A_{\mathfrak{p}}$, vì phép địa phương hóa bảo toàn các hệ thức (@sec:lclz-nakayama). Nếu $M_{\mathfrak{p}} \cong A_{\mathfrak{p}}^r$ với mọi $\mathfrak{p}$, thì không có hệ thức nào trên một cơ sở. Vậy $\operatorname{Fitt}_{r - 1}(M)A_{\mathfrak{p}} = 0$ và $\operatorname{Fitt}_r(M)A_{\mathfrak{p}} = A_{\mathfrak{p}}$ với mọi $\mathfrak{p}$. Theo @prop:lclz-exact-local, $\operatorname{Fitt}_{r - 1}(M) = 0$. Iđêan $\operatorname{Fitt}_r(M)$ không nằm trong iđêan nguyên tố nào, nên nó là $A$.

Ngược lại, cho $\operatorname{Fitt}_r(M) = A$ và $\operatorname{Fitt}_{r - 1}(M) = 0$. Theo @prop:lclz-fitting-generators, $M_{\mathfrak{p}}$ được sinh bởi $r$ phần tử. Với $r = 0$ nó bằng không. Với $r \ge 1$, iđêan $\operatorname{Fitt}_{r - 1}(M_{\mathfrak{p}}) = 0$ được sinh bởi các hệ số của mọi hệ thức giữa $r$ phần tử này. Vậy không có hệ thức nào ngoài hệ thức không, và $M_{\mathfrak{p}} \cong A_{\mathfrak{p}}^r$.
:::

::: lean prop:flt-projective
:::

Cho $M$ có trình bày hữu hạn và phẳng. Khi đó $M$ có một cơ sở không chỉ tại mỗi iđêan nguyên tố $\mathfrak{p}$ mà cả ở gần nó. Cho $x_1, \dots, x_r \in M$ cho một cơ sở của $M_{\mathfrak{p}}$. Đối hạt nhân $C$ của $A^r \to M$, $e_i \mapsto x_i$, là hữu hạn sinh, và $C_{\mathfrak{p}} = 0$. Vậy một $f \notin \mathfrak{p}$ nào đó linh hóa $C$, và $A_f^r \to M_f$ là toàn ánh. Môđun $M_f$ là xạ ảnh, nên ánh xạ này chẻ ra. Do đó hạt nhân $K$ của nó là hữu hạn sinh, và $K_{\mathfrak{p}} = 0$. Vậy một $g \notin \mathfrak{p}$ nào đó linh hóa $K$, và $M_{fg} \cong A_{fg}^r$. Nhiều sách định nghĩa tự do địa phương bằng một cơ sở trên một tập mở $D(h)$ quanh mỗi điểm. Với các môđun có trình bày hữu hạn, hai định nghĩa trùng nhau.

Không nhất thiết có một cơ sở toàn cục. Iđêan $(2, 1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ là xạ ảnh và tự do địa phương có hạng $1$, nhưng không tự do (@sec:lclz-local). Với $M = \mathbb{Z}/2 \oplus \mathbb{Z}/10$ của @ex:lclz-fitting, $\operatorname{Fitt}_0(M) = (20)$, $\operatorname{Fitt}_1(M) = (2)$ và $\operatorname{Fitt}_2(M) = \mathbb{Z}$, nên $M$ không có hạng hằng. Trên một miền nguyên, một môđun phẳng có trình bày hữu hạn có hạng hằng, vì mỗi môđun tự do $M_{\mathfrak{p}}$ địa phương hóa tiếp thành $M_{(0)}$. Vậy $M$ không phẳng.

Phần 2 không còn đúng với các môđun chỉ hữu hạn sinh. Cho $A = \prod_{n \ge 1} \mathbb{F}_2$ và cho $I$ là iđêan gồm các dãy chỉ có hữu hạn số hạng bằng một. Khi đó $A/I$ phẳng và được sinh bởi một phần tử, và nó không xạ ảnh (@exr:flt-not-projective). Nó thậm chí còn tự do địa phương theo nghĩa của @def:flt-locally-free, nhờ @thm:flt-local-free. Nhưng nó không có cơ sở ở gần mọi điểm. Một môđun có trình bày hữu hạn ở gần mọi điểm của $\operatorname{Spec} A$ thì có trình bày hữu hạn, nên khi ấy $A/I$ sẽ xạ ảnh.

::: check chk:flt-local
1. Môđun $\mathbb{Z}/2$ có phẳng trên $\mathbb{Z}/6$ không? Nó có xạ ảnh không, và có tự do không?
2. Tìm các iđêan Fitting của $\mathbb{Z}$-môđun $\mathbb{Z}^2/(1, 2)\mathbb{Z}$, và quyết định xem nó có phẳng không.
3. Iđêan $\mathfrak{m} = (x, y) \subseteq k[x, y]$ có tự do địa phương không?
:::

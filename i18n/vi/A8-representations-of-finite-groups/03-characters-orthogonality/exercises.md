---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/exercises.md
source_hash: "f210501d"
translator: agent
reviewed_by: ""
---

::: exercise exr:chor-regular-character {level=1}
Gọi $\chi_{\mathrm{reg}}$ là đặc trưng của biểu diễn chính quy của $G$.

1. Dùng các ma trận của @alg:rgal-regular để chứng minh rằng $\chi_{\mathrm{reg}}(1) = |G|$ và $\chi_{\mathrm{reg}}(g) = 0$ với $g \ne 1$.
2. Với $S_3$, tính $\langle \chi_{\mathrm{reg}}, \chi \rangle$ cho ba đặc trưng bất khả quy, và kiểm tra kết quả tại từng lớp.
3. Chứng minh rằng $\langle \chi_{\mathrm{reg}}, \chi_{\mathrm{reg}} \rangle = |G|$.
:::

::: exercise exr:chor-s3-permutation {level=1}
Gọi $\pi$ là đặc trưng của $S_3$ trên $\{1, 2, 3\}$. Chứng minh rằng $\langle \pi, \pi \rangle = 2$ và $\langle \pi, 1 \rangle = 1$, và suy ra rằng $\pi - 1$ là đặc trưng của mặt phẳng.
:::

::: exercise exr:chor-s4-exterior {level=1}
Gọi $V$ là biểu diễn chuẩn của $S_4$.

1. Dùng các trị riêng của @fig:chor-eigenvalues để tính $\sum_{i<j}\lambda_i\lambda_j$ tại từng lớp.
2. Kiểm tra kết quả bằng @prop:chor-sym-alt.
3. Chứng minh rằng $\Lambda^2 V$ bất khả quy, và đặc trưng của nó là $\chi_3'$.
:::

::: exercise exr:chor-c4-table {level=1}
Cho $C_4 = \langle g \rangle$, và đặt $\chi_k(g^j) = i^{kj}$ với $k = 0, 1, 2, 3$.

1. Chứng minh rằng các $\chi_k$ trực chuẩn.
2. Phép quay mặt phẳng một góc vuông cho một biểu diễn của $C_4$. Tìm đặc trưng của nó và viết nó thành tổng của các $\chi_k$.
:::

::: exercise exr:chor-basic-proof {level=2}
Bài tập này chứng minh phần 2 và 3 của @prop:chor-basic bằng một tích trong.

1. Cho $(u, v)$ là một tích trong Hermite trên $V$. Chứng minh rằng $\langle u, v \rangle_G = \sum_g (\rho(g)u, \rho(g)v)$ là một tích trong Hermite với $\langle \rho(h)u, \rho(h)v \rangle_G = \langle u, v \rangle_G$.
2. Suy ra rằng trong một cơ sở trực chuẩn đối với $\langle \cdot, \cdot \rangle_G$, mỗi $\rho(g)$ là một ma trận unita.
3. Suy ra rằng $\rho(g)$ chéo hóa được với các trị riêng có giá trị tuyệt đối $1$, và $\chi(g^{-1}) = \overline{\chi(g)}$.
:::

::: exercise exr:chor-sym-alt-proof {level=2}
Chứng minh @prop:chor-sym-alt mà không dùng vectơ riêng. Gọi $T$ là phép đổi chỗ trên $\mathbb{C}^n \otimes \mathbb{C}^n$, và cho $A$ là một ma trận cỡ $n \times n$.

1. Chứng minh rằng $\operatorname{tr}((A \otimes A)T) = \operatorname{tr}(A^2)$.
2. Chứng minh rằng $\frac{1}{2}(1 + T)$ là phép chiếu lên $\mathrm{Sym}$ dọc theo $\mathrm{Alt}$, và nó giao hoán với $A \otimes A$.
3. Suy ra vết của $A \otimes A$ trên $\mathrm{Sym}$ và trên $\mathrm{Alt}$, và từ đó suy ra mệnh đề.
:::

::: exercise exr:chor-kernel {level=2}
Cho $\rho$ có đặc trưng $\chi$.

1. Chứng minh rằng $\chi(g) = \chi(1)$ khi và chỉ khi $\rho(g) = I$.
2. Suy ra rằng $\ker\rho = \{g : \chi(g) = \chi(1)\}$, tức là đặc trưng tìm ra hạt nhân.
3. Tìm hạt nhân của năm đặc trưng bất khả quy của $S_4$.
:::

::: exercise exr:chor-sum-squares-proof {level=2}
1. Chứng minh @cor:chor-sum-squares từ @thm:chor-basis: đếm số phần tử của một cơ sở của $\mathcal{C}(G)$, và khai triển $\chi_{\mathrm{reg}}$ theo cơ sở $\operatorname{Irr}(G)$.
2. Các nhóm $D_4$ và $Q_8$ có cấp $8$ và có $5$ lớp liên hợp. Tìm bậc của các đặc trưng bất khả quy của chúng.
:::

::: exercise exr:chor-dihedral-count {level=2}
Cho $D_n = \langle r, s \rangle$ có cấp $2n$, với $r^n = s^2 = 1$ và $srs^{-1} = r^{-1}$, trong đó $n \ge 3$.

1. Tìm các lớp liên hợp của $D_n$, và chứng minh rằng có $(n + 3)/2$ lớp khi $n$ lẻ và $(n + 6)/2$ lớp khi $n$ chẵn.
2. Cho $\rho_k$ biến $r$ thành phép quay một góc $2\pi k/n$ và $s$ thành một phép phản xạ. Chứng minh rằng các $\rho_k$ với $0 < k < n/2$ bất khả quy và đôi một không tương đương.
3. Dùng @cor:chor-sum-squares để tìm số đặc trưng tuyến tính và bậc của mọi đặc trưng bất khả quy của $D_n$.
:::

::: exercise exr:chor-s3-class-sums {level=2}
Trong $\mathbb{C}[S_3]$, đặt $z_1 = 1$, $z_2$ là tổng của ba phép phản xạ, và $z_3 = r + r^2$.

1. Chứng minh rằng $z_2^2 = 3z_1 + 3z_3$, $z_2z_3 = 2z_2$ và $z_3^2 = 2z_1 + z_3$.
2. Kiểm tra rằng ba đặc trưng trung tâm của Mục 3.6 tôn trọng các tích này.
3. Viết ba phần tử lũy đẳng tâm theo $z_1, z_2, z_3$, và kiểm tra $e_\chi^2 = e_\chi$ cho mặt phẳng bằng phần 1.
:::

::: exercise exr:chor-cube-compute {level=2 compute=true}
Dựng $24$ phép quay của hình lập phương như trong @exr:rgal-cube-diagonals, dưới dạng các hoán vị của $26$ vectơ khác không của $\{-1, 0, 1\}^3$. $6$ vectơ có một tọa độ khác không là tâm các mặt, $12$ vectơ có hai tọa độ khác không là trung điểm các cạnh, và $8$ vectơ có ba tọa độ khác không là các đỉnh. Dùng tác động trên các đường chéo để gán mỗi phép quay với lớp của nó trong $S_4$. Sau đó tính các đặc trưng hoán vị trên các mặt, các cạnh và các đỉnh, và phân tích chúng bằng @alg:chor-decompose.
:::

::: exercise exr:chor-lean-char-one {level=2 lean=true}
Mathlib định nghĩa đặc trưng của một biểu diễn hữu hạn chiều $\rho$ là `ρ.character`, hàm $g \mapsto \operatorname{tr}\rho(g)$. Hãy chứng minh khẳng định thứ nhất của @prop:chor-basic, $\chi(1) = \dim V$, bằng `Representation.char_one`, hoặc bằng cách mở định nghĩa.

```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) :
    ρ.character 1 = Module.finrank k V := by
  sorry
```
:::

::: lean exr:chor-lean-char-one
:::

::: exercise exr:chor-orthogonality-proof {level=3}
Chứng minh @thm:chor-orthogonality thông qua các bất biến.

1. Với một biểu diễn $U$, chứng minh rằng $p = \frac{1}{|G|}\sum_g \rho_U(g)$ là một phép chiếu lên $U^G$, do đó $\dim U^G = \frac{1}{|G|}\sum_g \chi_U(g)$.
2. Suy ra rằng $\dim \operatorname{Hom}_G(V, W) = \langle \chi_W, \chi_V \rangle$.
3. Dùng bổ đề Schur để tìm $\dim \operatorname{Hom}_G(V, W)$ với $V$ và $W$ bất khả quy, và kết luận.
:::

::: exercise exr:chor-idempotents-proof {level=3}
Chứng minh phần 1 và 3 của @thm:chor-central-idempotents bằng cách tính toán trong $\mathbb{C}[G]$.

1. Dùng các hệ thức giữa các hệ số ma trận trong chứng minh của @thm:chor-orthogonality để chứng minh rằng, với $\chi, \psi \in \operatorname{Irr}(G)$ và $g \in G$,
$$ \frac{1}{|G|}\sum_{h \in G}\chi(h)\psi(h^{-1}g) = \begin{cases} \chi(g)/\chi(1) & \text{if } \psi = \chi, \\ 0 & \text{otherwise.} \end{cases} $$
2. Suy ra rằng $e_\chi e_\psi = 0$ với $\psi \ne \chi$ và $e_\chi^2 = e_\chi$.
3. Dùng @cor:chor-regular để chứng minh rằng $\sum_\chi e_\chi = 1$.
4. Chứng minh rằng $e_\chi$ thuộc tâm.
:::

::: exercise exr:chor-fourier-proof {level=3}
1. Cho $f$ là một hàm lớp và $\rho$ bất khả quy với đặc trưng $\chi$. Chứng minh rằng $\hat{f}(\rho)$ là vô hướng $\frac{|G|}{\chi(1)}\langle f, \overline{\chi} \rangle$.
2. Suy ra rằng với các hàm lớp, công thức nghịch đảo của @thm:chor-fourier-inversion là $f = \sum_{\chi}\langle f, \chi \rangle\chi$.
3. Kiểm tra công thức Plancherel cho hàm trên $S_3$ bằng $1$ trên các phép phản xạ và bằng $0$ ở những chỗ khác.
:::

::: exercise exr:chor-virtual-proof {level=3}
1. Chứng minh rằng một hàm lớp $\theta$ nằm trong $R(G)$ khi và chỉ khi $\langle \theta, \chi \rangle \in \mathbb{Z}$ với mọi $\chi \in \operatorname{Irr}(G)$.
2. Cho $\theta \in R(G)$ với $\langle \theta, \theta \rangle = 2$. Chứng minh rằng $\theta = \pm\chi \pm \psi$ với hai đặc trưng bất khả quy phân biệt.
3. Với $S_4$, chứng minh rằng $\theta = \chi_3^2 - 1 - \chi_2 - \chi_3$ là một đặc trưng bất khả quy, chỉ dùng @prop:chor-virtual-irreducible và các giá trị của $\chi_2$ và $\chi_3$.
:::

::: exercise exr:chor-group-determinant {level=4 source=frobenius1896b}
Lấy một biến $x_g$ cho mỗi $g \in G$. Định thức nhóm là $\Theta(G) = \det(x_{gh^{-1}})_{g, h \in G}$.

1. Chứng minh rằng ma trận $(x_{gh^{-1}})$ bằng $\sum_g x_g\rho_{\mathrm{reg}}(g)$.
2. Dùng @cor:chor-regular để chứng minh rằng $\Theta(G) = \prod_\rho \det\bigl(\sum_g x_g\rho(g)\bigr)^{d_\rho}$, với một $\rho$ lấy từ mỗi lớp biểu diễn bất khả quy.
3. Suy ra kết quả của Dedekind: với $G$ abel, $\Theta(G)$ là tích của các dạng tuyến tính $\sum_g \lambda(g)x_g$ trên các đặc trưng tuyến tính $\lambda$.
4. Với $S_3$, tìm các nhân tử của $\Theta(S_3)$ và bậc của chúng. Chứng minh rằng nhân tử bậc $2$ trở thành $(x_1 + \omega x_r + \omega^2 x_{r^2})(x_1 + \omega^2 x_r + \omega x_{r^2})$ khi $x_g = 0$ với mọi phép phản xạ $g$.
:::

::: exercise exr:chor-basis-fourier {level=4 source=serre1977}
Chứng minh @thm:chor-basis mà không dùng A6.

1. Cho $\varphi \in \mathcal{C}(G)$ và cho $\rho$ bất khả quy bậc $n$ với đặc trưng $\chi$. Chứng minh rằng $\rho_\varphi = \sum_g \overline{\varphi(g)}\rho(g)$ là vô hướng $\frac{|G|}{n}\langle \chi, \varphi \rangle$.
2. Giả sử $\varphi$ trực giao với mọi đặc trưng bất khả quy. Chứng minh rằng $\sum_g \overline{\varphi(g)}\sigma(g) = 0$ với mọi biểu diễn $\sigma$.
3. Áp dụng phần 2 cho biểu diễn chính quy và vectơ $1 \in \mathbb{C}[G]$, và kết luận rằng $\operatorname{Irr}(G)$ sinh ra $\mathcal{C}(G)$.
:::

---
title: "Trường hợp afin"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/05-ivbf-affine.md
source_hash: "c3cc8543"
translator: agent
reviewed_by: ""
---

Với một ma trận afin không phân tích được, các nhãn và các đối nhãn cố định một cách chọn tốt cho $D$ và cho phần bù. Khi đó dạng có ký số $(\ell + 1, 1)$, và $\delta$ nằm trên nón ánh sáng của nó.

Cho $A$ là một ma trận kiểu afin không phân tích được, với các chỉ số $0, 1, \dots, \ell$, các nhãn $a_i$ và các đối nhãn $a_i^\vee$ (@def:gcmx-marks). Trong mọi trường hợp, $a_0^\vee = 1$ (@sec:gcmx-marks). Ma trận $A$ đối xứng hóa được theo @thm:gcmx-form, và theo @eq:gcmx-comarks, các số $a_i / a_i^\vee$ là một bội dương của mọi bộ số $d_i$ đối xứng hóa $A$. Vậy $\varepsilon_i = a_i / a_i^\vee$ đối xứng hóa $A$.

Ở đây $\dim \mathfrak{h} = \ell + 2$. Cho $\mathfrak{h}$ có cơ sở $\alpha_0^\vee, \dots, \alpha_\ell^\vee, d$, và định nghĩa $\alpha_i$ bởi các giá trị $a_{ji}$ của nó trên $\alpha_j^\vee$ và $\langle \alpha_i, d \rangle = \delta_{i0}$. Đây là một thể hiện (@def:kmal-realization). Thật vậy, nếu $\sum_i c_i \alpha_i = 0$, thì các giá trị trên các đối nghiệm cho $Ac = 0$, nên $c$ là một bội $t(a_0, \dots, a_\ell)$, và giá trị $t a_0$ tại $d$ cho $t = 0$. Cho $\Lambda_0 \in \mathfrak{h}^*$ là phần tử có $\langle \Lambda_0, \alpha_i^\vee \rangle = \delta_{i0}$ và $\langle \Lambda_0, d \rangle = 0$.

::: definition def:ivbf-normalized (Nghiệm ảo cơ sở, phần tử tâm chính tắc, dạng chuẩn hóa) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Cho $A$ như trên. Ta gọi $\delta = \sum_i a_i \alpha_i \in \mathfrak{h}^*$ là **nghiệm ảo cơ sở** (null root), và gọi $K = \sum_i a_i^\vee \alpha_i^\vee \in \mathfrak{h}$ là **phần tử tâm chính tắc**. **Dạng bất biến chuẩn hóa** là dạng bất biến chuẩn (@def:ivbf-standard) với $\varepsilon_i = a_i / a_i^\vee$ và $\mathfrak{h}'' = \mathbb{C}d$.
:::

Phần tử $K$ nằm trong tâm $\mathfrak{c}$, vì $\langle \alpha_j, K \rangle = \sum_i a_i^\vee a_{ij} = 0$: vectơ các đối nhãn nằm trong hạt nhân của $A^T$. Theo @prop:kmal-centre, $\mathfrak{c}$ là một đường thẳng, nên $\mathfrak{c} = \mathbb{C}K$. Ngoài ra $\langle \delta, \alpha_j^\vee \rangle = \sum_i a_{ji} a_i = 0$, nên $\delta$ bằng không trên $\mathfrak{h}'$, và $\langle \delta, d \rangle = a_0$. Với $(2, -2; -2, 2)$ và các chỉ số của @ex:kmal-realization-affine, chỉ số $2$ đóng vai trò của $0$.

::: proposition prop:ivbf-normalized (Dạng chuẩn hóa) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Với dạng bất biến chuẩn hóa:

1. $(\alpha_i \mid \alpha_j) = a_i^\vee a_i^{-1} a_{ij}$, và $(\alpha_i^\vee \mid d) = a_0 \delta_{i0}$, $(d \mid d) = 0$;
2. $\nu(K) = \delta$, $(\delta \mid \alpha_i) = 0$ với mọi $i$, và $(\delta \mid \delta) = 0$;
3. $\nu(d) = a_0 \Lambda_0$, $(\Lambda_0 \mid \Lambda_0) = 0$, $(\alpha_i \mid \Lambda_0) = \delta_{i0} / a_0$ và $(\delta \mid \Lambda_0) = 1$;
4. trên bao tuyến tính thực $\mathfrak{h}_{\mathbb{R}}$ của $\alpha_0^\vee, \dots, \alpha_\ell^\vee, d$, dạng có ký số $(\ell + 1, 1)$.
:::

::: proof
*Phần 1.* Theo @eq:ivbf-roots, $(\alpha_i \mid \alpha_j) = a_{ij} / \varepsilon_i = a_i^\vee a_{ij} / a_i$. Theo @eq:ivbf-cartan, $(\alpha_i^\vee \mid d) = \varepsilon_i \delta_{i0} = (a_0 / a_0^\vee) \delta_{i0} = a_0 \delta_{i0}$, và $(d \mid d) = 0$ vì $(\mathfrak{h}'' \mid \mathfrak{h}'') = 0$.

*Phần 2.* Vì $\nu(\alpha_i^\vee) = \varepsilon_i \alpha_i$, ta được $\nu(K) = \sum_i a_i^\vee \varepsilon_i \alpha_i = \sum_i a_i \alpha_i = \delta$. Khi đó $(\delta \mid \alpha_i) = \langle \alpha_i, \nu^{-1}(\delta) \rangle = \langle \alpha_i, K \rangle = 0$, và $(\delta \mid \delta) = \sum_i a_i (\delta \mid \alpha_i) = 0$.

*Phần 3.* Theo phần 1, $\langle \nu(d), \alpha_i^\vee \rangle = (d \mid \alpha_i^\vee) = a_0 \delta_{i0}$ và $\langle \nu(d), d \rangle = 0$. Đây là các giá trị của $a_0 \Lambda_0$ trên cơ sở, nên $\nu(d) = a_0 \Lambda_0$. Do đó $(\Lambda_0 \mid \Lambda_0) = (d \mid d) / a_0^2 = 0$, $(\alpha_i \mid \Lambda_0) = \langle \alpha_i, d \rangle / a_0 = \delta_{i0} / a_0$, và $(\delta \mid \Lambda_0) = \sum_i a_i \delta_{i0} / a_0 = 1$.

*Phần 4.* Cho $U$ là bao tuyến tính thực của $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ và $P$ là bao tuyến tính thực của $K$ và $d$. Vì $a_0^\vee = 1$, các vectơ $\alpha_1^\vee, \dots, \alpha_\ell^\vee, K, d$ lập thành một cơ sở, nên $\mathfrak{h}_{\mathbb{R}} = U \oplus P$. Hai không gian này trực giao với nhau: $(\alpha_i^\vee \mid K) = \varepsilon_i \langle \alpha_i, K \rangle = 0$, và $(\alpha_i^\vee \mid d) = 0$ với $i \ge 1$. Trên $P$, ma trận Gram là $\left(\begin{smallmatrix} 0 & a_0 \\ a_0 & 0 \end{smallmatrix}\right)$, vì $(K \mid d) = \langle \delta, d \rangle = a_0$. Ma trận này có ký số $(1, 1)$. Trên $U$, ma trận Gram là $(\varepsilon_i \varepsilon_j b_{ij})_{i, j \ge 1}$. Theo @thm:gcmx-form, $B$ nửa xác định dương và hạt nhân của nó là bao tuyến tính của $(a_0, \dots, a_\ell)$. Một vectơ $v$ có $v_0 = 0$ và $v^T B v = 0$ thì nằm trong hạt nhân này, vì $B$ nửa xác định dương; vì $a_0 \ne 0$, ta có $v = 0$. Vậy $B$ xác định dương trên các vectơ này, và $D B D$ cũng vậy. Gộp lại, ký số là $(\ell, 0) + (1, 1) = (\ell + 1, 1)$.
:::

Với một ma trận không xoắn, $a_0 = a_0^\vee = 1$, nên $(\alpha_0 \mid \alpha_0) = 2$. Theo phần 2, vectơ $\theta = \delta - \alpha_0$ cũng có $(\theta \mid \theta) = 2$. Chương 5 chỉ ra rằng $\theta$ là nghiệm cao nhất của đại số kiểu hữu hạn tương ứng, nên dạng được chuẩn hóa theo nghiệm cao nhất.

Mệnh đề phụ thuộc vào cách chọn $d$. Một cách chọn khác là $d' = d + cK$. Dạng chuẩn hóa ứng với $d'$ có $(d' \mid d') = 0$, và với dạng ấy, $(d \mid d) = (d' - cK \mid d' - cK) = -2ca_0$. Vậy $(d \mid d)$, và cùng với nó là $\Lambda_0$ và $(\Lambda_0 \mid \Lambda_0)$, đều phụ thuộc vào lựa chọn. Các giá trị $(\alpha_i \mid \alpha_j)$ và $(\alpha_i^\vee \mid d)$, phần 2 và ký số không phụ thuộc vào lựa chọn này.

::: example ex:ivbf-normalized-twisted (Dạng chuẩn hóa của $A_2^{(2)}$)
Lấy $A_2^{(2)}$ với $a_{01} = -4$, như trong @sec:gcmx-classification. Các nhãn là $(2, 1)$ và các đối nhãn là $(1, 2)$, nên $a_0 = 2$ và $\varepsilon = (2, \tfrac12)$. Khi đó $\delta = 2\alpha_0 + \alpha_1$ và $K = \alpha_0^\vee + 2\alpha_1^\vee$, và $(\delta \mid \alpha_0) = 2 - 2 = 0$, $(\delta \mid \alpha_1) = -4 + 4 = 0$. Phần 3 và phần 1 cho $(\alpha_0 \mid \Lambda_0) = \tfrac12$ và $(\alpha_0^\vee \mid d) = 2$, không phải $1$. Điều này cũng xảy ra với mỗi $A_{2\ell}^{(2)}$, ở đó $a_0 = 2$. Phép kiểm thử `TestNormalizedTwisted` kiểm tra các giá trị này.
:::

Với $A_1^{(1)}$ ta có $a_i = a_i^\vee = 1$, và $\alpha_1$, $\delta$, $\Lambda_0$ lập thành một cơ sở của $\mathfrak{h}^*$. Theo mệnh đề, dạng chuẩn hóa trên $\mathfrak{h}^*$ là
$$ |x\alpha_1 + y\delta + z\Lambda_0|^2 = 2x^2 + 2yz , $$ {#eq:ivbf-light-cone}
trong đó $|\lambda|^2 = (\lambda \mid \lambda)$. Số $z = \langle \lambda, K \rangle$ là mức của $\lambda$. @fig:ivbf-light-cone cho thấy các mức $0$ và $1$.

::: figure fig:ivbf-light-cone {fig=a20-ivbf-light-cone width=0.95}
Dạng chuẩn hóa của $A_1^{(1)}$ trên $\lambda = x\alpha_1 + y\delta + z\Lambda_0$, theo @eq:ivbf-light-cone. (a) Mức $z = 0$: $|\lambda|^2 = 2x^2$, nên ở đó dạng nửa xác định dương, và các vectơ đẳng hướng của nó là các bội của $\delta$ (các chấm rỗng); các nghiệm $\pm\alpha_1 + n\delta$ nằm trên hai đường thẳng $|\lambda|^2 = 2$. (b) Mức $z = 1$: parabol $y = -x^2$ là nón ánh sáng $|\lambda|^2 = 0$, bên trong parabol $|\lambda|^2 < 0$, và các điểm $\Lambda_0 + n\alpha_1 - n^2\delta$ với $|n| \le 2$ nằm trên parabol.
:::

::: check chk:ivbf-affine

1. Với $A_1^{(1)}$, tính $|\Lambda_0 + \alpha_1 - \delta|^2$ theo @eq:ivbf-light-cone.
2. Với $A_2^{(2)}$ và dạng chuẩn hóa, tính $(\alpha_1 \mid \Lambda_0)$ và $|\delta + \Lambda_0|^2$.
:::

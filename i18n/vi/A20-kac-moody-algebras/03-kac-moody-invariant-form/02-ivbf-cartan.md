---
title: "Dạng trên đại số con Cartan"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/02-ivbf-cartan.md
source_hash: "134c4418"
translator: agent
reviewed_by: ""
---

Với một ma trận đối xứng hóa được, ta đặt một dạng đối xứng trên $\mathfrak{h}$. Dạng ấy không suy biến cả khi $\det A = 0$, và nó mang các nghiệm vào $\mathfrak{h}$.

Từ đây trở đi, $A$ là một ma trận Cartan suy rộng đối xứng hóa được, cỡ $n$ và có hạng $r$ (@def:gcmx-symmetrizable). Vậy $A = DB$ với $B$ đối xứng và
$$ D = \operatorname{diag}(\varepsilon_1, \dots, \varepsilon_n), \qquad \varepsilon_i > 0 . $$
Các số $\varepsilon_i$ là các số $d_i$ của @def:gcmx-symmetrizable; ta đổi chữ vì $d$ là một phần tử của $\mathfrak{h}$. Theo @eq:gcmx-sym, $\varepsilon_j a_{ij} = \varepsilon_i a_{ji}$. Cho $(\mathfrak{h}, \Pi, \Pi^\vee)$ là một thể hiện của $A$ (@def:kmal-realization), vậy $\dim \mathfrak{h} = 2n - r$. Đặt $\mathfrak{h}' = \sum_i \mathbb{C}\alpha_i^\vee$, có chiều $n$, và chọn một phần bù $\mathfrak{h}''$ sao cho $\mathfrak{h} = \mathfrak{h}' \oplus \mathfrak{h}''$.

::: proposition prop:ivbf-cartan (Dạng trên $\mathfrak{h}$) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Có duy nhất một dạng song tuyến tính đối xứng $(\cdot \mid \cdot)$ trên $\mathfrak{h}$ sao cho
$$ (\alpha_i^\vee \mid h) = \varepsilon_i \langle \alpha_i, h \rangle \quad (h \in \mathfrak{h},\ i = 1, \dots, n), \qquad (\mathfrak{h}'' \mid \mathfrak{h}'') = 0 . $$ {#eq:ivbf-cartan}
Dạng ấy không suy biến, và $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_i \varepsilon_j b_{ij}$.
:::

::: proof
Các đối nghiệm độc lập tuyến tính, nên $\alpha_1^\vee, \dots, \alpha_n^\vee$ cùng với một cơ sở của $\mathfrak{h}''$ lập thành một cơ sở của $\mathfrak{h}$. @eq:ivbf-cartan và tính đối xứng xác định dạng trên mọi cặp vectơ cơ sở, nên dạng ấy duy nhất. Để chứng minh sự tồn tại, ta định nghĩa dạng trên cơ sở bằng các giá trị ấy. Giá trị trên cặp $\alpha_i^\vee, \alpha_j^\vee$ là $\varepsilon_i a_{ji}$ theo một thứ tự và là $\varepsilon_j a_{ij}$ theo thứ tự kia. Hai số này bằng nhau theo @eq:gcmx-sym, nên dạng đối xứng. Dạng thỏa @eq:ivbf-cartan với các vectơ cơ sở $h$, nên thỏa với mọi $h$. Ngoài ra $\varepsilon_i a_{ji} = \varepsilon_i \varepsilon_j b_{ji}$.

Cho $h$ thuộc căn của dạng. Khi đó $\varepsilon_i \langle \alpha_i, h \rangle = (\alpha_i^\vee \mid h) = 0$, nên $h$ nằm trong tâm $\mathfrak{c}$ (@prop:kmal-centre). Trên $\mathfrak{h}'$, ánh xạ $h \mapsto (\langle \alpha_i, h \rangle)_i$ có hạng $r$, nên hạt nhân $\mathfrak{c} \cap \mathfrak{h}'$ của ánh xạ ấy có chiều $n - r = \dim \mathfrak{c}$. Do đó $\mathfrak{c} \subseteq \mathfrak{h}'$, và $h = \sum_j c_j \alpha_j^\vee$, trong đó $\sum_j c_j a_{ji} = 0$ với mọi $i$, tức là $A^T c = 0$. Đặt $\lambda = \sum_j c_j \varepsilon_j \alpha_j$. Với $h'' \in \mathfrak{h}''$ ta được $\langle \lambda, h'' \rangle = (h \mid h'') = 0$. Ngoài ra $\langle \lambda, \alpha_i^\vee \rangle = (ADc)_i$, và $AD = DBD = D A^T$, nên $ADc = DA^Tc = 0$. Vậy $\lambda$ bằng không trên $\mathfrak{h}$. Các $\alpha_j$ độc lập tuyến tính, nên mọi $c_j \varepsilon_j = 0$, và $h = 0$.
:::

Dạng này phụ thuộc vào hai lựa chọn: ma trận $D$, duy nhất sai khác một thừa số dương trên mỗi khối không phân tích được (@prop:gcmx-cycles), và phần bù $\mathfrak{h}''$. Khi $\det A \neq 0$ ta có $\mathfrak{h}'' = 0$, và ta chỉ chọn $D$.

Vì dạng không suy biến, ánh xạ $\nu \colon \mathfrak{h} \to \mathfrak{h}^*$ cho bởi $\langle \nu(h), h_1 \rangle = (h \mid h_1)$ là một đẳng cấu. Ta chuyển dạng sang $\mathfrak{h}^*$ bằng công thức $(\lambda \mid \mu) = (\nu^{-1}\lambda \mid \nu^{-1}\mu)$. Khi đó $(\lambda \mid \mu) = \langle \lambda, \nu^{-1}\mu \rangle$, và @eq:ivbf-cartan nói rằng $\nu(\alpha_i^\vee) = \varepsilon_i \alpha_i$. Vậy
$$ (\alpha_i \mid \alpha_j) = \frac{(\alpha_i^\vee \mid \alpha_j^\vee)}{\varepsilon_i \varepsilon_j} = b_{ij} = \frac{a_{ij}}{\varepsilon_i}, \qquad (\alpha_i \mid \alpha_i) = \frac{2}{\varepsilon_i} > 0 . $$ {#eq:ivbf-roots}
Trên các nghiệm, đây là dạng $(\alpha_i, \alpha_j) = b_{ij}$ của Chương 1. Với $\lambda \in \mathfrak{h}^*$ ta được $\langle \lambda, \alpha_i^\vee \rangle = \langle \nu(\alpha_i^\vee), \nu^{-1}\lambda \rangle = \varepsilon_i (\alpha_i \mid \lambda)$, tức là
$$ \langle \lambda, \alpha_i^\vee \rangle = \frac{2(\lambda \mid \alpha_i)}{(\alpha_i \mid \alpha_i)}, \qquad \alpha_i^\vee = \frac{2\, \nu^{-1}(\alpha_i)}{(\alpha_i \mid \alpha_i)} . $$ {#eq:ivbf-coroot}

::: example ex:ivbf-cartan-twisted (Ma trận $(2, -4; -1, 2)$)
Ở đây @eq:gcmx-sym trở thành $-4\varepsilon_2 = -\varepsilon_1$, nên ta lấy $\varepsilon = (1, \tfrac14)$ như trong Chương 1, và $B = \begin{pmatrix} 2 & -4 \\ -4 & 8 \end{pmatrix}$. Khi đó $\nu(\alpha_1^\vee) = \alpha_1$, $\nu(\alpha_2^\vee) = \tfrac14 \alpha_2$, và $(\alpha_1 \mid \alpha_1) = 2$, $(\alpha_1 \mid \alpha_2) = -4$, $(\alpha_2 \mid \alpha_2) = 8$. @eq:ivbf-coroot cho lại ma trận: $\langle \alpha_2, \alpha_1^\vee \rangle = 2 \cdot (-4)/2 = -4 = a_{12}$ và $\langle \alpha_1, \alpha_2^\vee \rangle = 2 \cdot (-4)/8 = -1 = a_{21}$. Phép kiểm thử `TestCartanForm` kiểm tra các số này.
:::

::: example ex:ivbf-cartan-affine (Ma trận $(2, -2; -2, 2)$)
Lấy thể hiện của @ex:kmal-realization-affine, với $\varepsilon_1 = \varepsilon_2 = 1$, cơ sở $\alpha_1^\vee$, $K = \alpha_1^\vee + \alpha_2^\vee$, $d$ của $\mathfrak{h}$, và $\mathfrak{h}'' = \mathbb{C}d$. Vì $\langle \alpha_i, K \rangle = 0$, $\langle \alpha_1, d \rangle = 0$ và $\langle \alpha_2, d \rangle = 1$, ma trận Gram trong cơ sở này là
$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, $$
với định thức $-2$. Trên $\mathfrak{h}'$ dạng suy biến, và $K$ nằm trong căn của nó; phần tử $d$ làm cho dạng không suy biến. Bây giờ lấy phần bù $\mathbb{C}d'$ với $d' = d + tK$. Dạng mới có $(d' \mid d') = 0$ và $(K \mid d') = \langle \alpha_1 + \alpha_2, d' \rangle = 1$, nên với dạng mới, $d = d' - tK$ cho $(d \mid d) = -2t$. Vậy phần bù làm thay đổi dạng. @fig:ivbf-cartan cho thấy dạng trên mặt phẳng của $K$ và $d$.
:::

::: figure fig:ivbf-cartan {fig=a20-ivbf-cartan width=0.6}
Dạng trên bao tuyến tính thực của $K$ và $d$ (một mặt phẳng), với $(2, -2; -2, 2)$. Tại $sK + td$, giá trị của dạng là $2st$. Các đường cong là các đường mức $2st = \pm 1, \pm 2$. Các trục là các đường đẳng hướng.
:::

::: check chk:ivbf-cartan

1. Viết ma trận Gram của dạng trên $\mathfrak{h}$ với $A = (2, -1; -1, 2)$ và $\varepsilon = (1, 1)$, trong cơ sở $\alpha_1^\vee, \alpha_2^\vee$.
2. Trong @ex:ivbf-cartan-affine, tính $(\alpha_2^\vee \mid \alpha_2^\vee)$ và $(\alpha_2^\vee \mid d)$ từ ma trận Gram.
:::

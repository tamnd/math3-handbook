---
title: "Từng nghiệm một"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/04-ivbf-roots.md
source_hash: "66d9b0b8"
translator: agent
reviewed_by: ""
---

Dạng cho biết móc của $\mathfrak{g}_\alpha$ với $\mathfrak{g}_{-\alpha}$ là gì. Sau đó dấu của $(\alpha \mid \alpha)$ quyết định ta được một bản sao của $\mathfrak{sl}_2$ hay một đại số Heisenberg.

Trong mục này, $A$ đối xứng hóa được, và $(\cdot \mid \cdot)$ là một dạng bất biến chuẩn trên $\mathfrak{g} = \mathfrak{g}(A)$ (@def:ivbf-standard).

::: proposition prop:ivbf-root-bracket (Móc của hai không gian nghiệm đối nhau) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Cho $\alpha \in Q$, $x \in \mathfrak{g}_\alpha$ và $y \in \mathfrak{g}_{-\alpha}$. Khi đó
$$ [x, y] = (x \mid y)\, \nu^{-1}(\alpha) . $$ {#eq:ivbf-root-bracket}
:::

::: proof
Móc $[x, y]$ có trọng $0$, nên nó nằm trong $\mathfrak{g}_0 = \mathfrak{h}$. Với $h \in \mathfrak{h}$ ta có $[y, h] = -[h, y] = \langle \alpha, h \rangle y$, nên tính bất biến cho
$$ ([x, y] \mid h) = (x \mid [y, h]) = \langle \alpha, h \rangle (x \mid y) = \big( (x \mid y)\, \nu^{-1}(\alpha) \bigm| h \big) . $$
Dạng không suy biến trên $\mathfrak{h}$ (@prop:ivbf-cartan), nên hai phần tử ấy của $\mathfrak{h}$ bằng nhau.
:::

Với $\alpha = \alpha_i$, $x = e_i$ và $y = f_i$, mệnh đề cho lại $[e_i, f_i] = \varepsilon_i \nu^{-1}(\alpha_i) = \alpha_i^\vee$. Bây giờ cho $\alpha$ là một nghiệm. Theo phần 2 của @thm:ivbf-form, với mỗi phần tử khác không $x \in \mathfrak{g}_\alpha$ và mỗi số $c$, có $y \in \mathfrak{g}_{-\alpha}$ sao cho $(x \mid y) = c$.

*Trường hợp $(\alpha \mid \alpha) \neq 0$.* Đặt $t = 2\nu^{-1}(\alpha) / (\alpha \mid \alpha)$, và chọn $x \ne 0$ và $y$ sao cho $(x \mid y) = 2/(\alpha \mid \alpha)$. Khi đó $[x, y] = t$ theo @eq:ivbf-root-bracket, và $\langle \alpha, t \rangle = 2$, nên
$$ [t, x] = 2x, \qquad [t, y] = -2y, \qquad [x, y] = t . $$
Vậy $(x, t, y)$ là một bộ ba sl2 (@def:sltw-triple). Với $\alpha = \alpha_i$, bộ ba ấy là $(e_i, \alpha_i^\vee, f_i)$, theo @eq:ivbf-coroot. Điều này cũng đúng khi $(\alpha \mid \alpha) < 0$. Với $A = (2, -3; -3, 2)$ và $\varepsilon = (1, 1)$, nghiệm $\alpha_1 + \alpha_2$ có $(\alpha \mid \alpha) = 2 - 6 + 2 = -2$, và nó vẫn cho một bộ ba sl2.

*Trường hợp $(\alpha \mid \alpha) = 0$.* Chọn $x$ và $y$ sao cho $(x \mid y) = 1$, và đặt $z = [x, y] = \nu^{-1}(\alpha)$. Khi đó $z \ne 0$, và $[z, x] = \langle \alpha, \nu^{-1}(\alpha) \rangle x = (\alpha \mid \alpha) x = 0$. Theo cùng cách $[z, y] = 0$. Các phần tử $x$, $y$, $z$ có các trọng khác nhau $\alpha$, $-\alpha$, $0$, nên chúng độc lập tuyến tính. Bao tuyến tính của chúng là một đại số Lie Heisenberg (@def:lalg-heisenberg).

::: example ex:ivbf-heisenberg (Đại số Heisenberg của $\delta$ ở hạng $2$)
Lấy $A = (2, -2; -2, 2)$ với $\varepsilon = (1, 1)$, như trong @ex:ivbf-cartan-affine, và $\delta = \alpha_1 + \alpha_2$. Khi đó $(\delta \mid \delta) = 2 - 2 - 2 + 2 = 0$. Đặt $x = [e_1, e_2]$ và $y = [f_2, f_1]$. Tính bất biến và đẳng thức $[e_2, [f_2, f_1]] = [\alpha_2^\vee, f_1]$ cho
$$ (x \mid y) = (e_1 \mid [\alpha_2^\vee, f_1]) = -a_{21} (e_1 \mid f_1) = 2 . $$
Ngoài ra $\nu^{-1}(\delta) = \alpha_1^\vee + \alpha_2^\vee = K$, nên $[x, y] = 2K$, và bao tuyến tính của $x$, $y$, $2K$ là một đại số Heisenberg. Phép kiểm thử `TestAffineExample` tính trực tiếp móc này.
:::

@fig:ivbf-pairing cho thấy tính đối ngẫu với một ma trận có cả nghiệm với $(\beta \mid \beta) > 0$ và nghiệm với $(\beta \mid \beta) < 0$.

::: figure fig:ivbf-pairing {fig=a20-ivbf-pairing width=0.9}
Các nghiệm $\beta = x\alpha_1 + y\alpha_2$ có chiều cao không quá $6$ của $(2, -3; -3, 2)$ với $\varepsilon = (1, 1)$, và các số đối của chúng. Mỗi $\beta$ được nối với $-\beta$, và số tại $\beta$ là $\dim \mathfrak{g}_{\pm\beta}$. Các điểm đặc có $(\beta \mid \beta) > 0$; các điểm rỗng có $(\beta \mid \beta) < 0$. Không có nghiệm nào của ma trận này có $(\beta \mid \beta) = 0$, vì chỉ có cặp số nguyên $x = y = 0$ thỏa $x^2 - 3xy + y^2 = 0$.
:::

Chứng minh của @thm:ivbf-form đã dùng ma trận $D$ ngay từ đầu, trong @prop:ivbf-cartan. Mệnh đề đảo nói rằng điều này là cần thiết.

::: proposition prop:ivbf-converse (Chỉ các ma trận đối xứng hóa được mới có dạng ấy) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng, và cho $\varphi$ là một dạng song tuyến bất biến trên $\mathfrak{g}(A)$ sao cho $\varphi(e_i, f_i) \ne 0$ với mọi $i$. Chẳng hạn, $\varphi$ có thể là một dạng bất biến không suy biến bất kỳ. Khi đó $A$ đối xứng hóa được.
:::

::: proof
Đặt $c_i = \varphi(e_i, f_i)$. Nếu $\varphi$ không suy biến, thì $c_i \ne 0$: theo phần *Trọng* của chứng minh @thm:ivbf-form, $\varphi(e_i, \mathfrak{g}_\beta) = 0$ với $\beta \ne -\alpha_i$, và $\mathfrak{g}_{-\alpha_i} = \mathbb{C}f_i$. Phần ấy chỉ dùng tính bất biến. Với $h \in \mathfrak{h}$,
$$ \varphi(\alpha_i^\vee, h) = \varphi(e_i, [f_i, h]) = c_i \langle \alpha_i, h \rangle, \qquad \varphi(h, \alpha_j^\vee) = \varphi([h, e_j], f_j) = c_j \langle \alpha_j, h \rangle . $$
Lấy $h = \alpha_j^\vee$ trong đẳng thức thứ nhất và $h = \alpha_i^\vee$ trong đẳng thức thứ hai. Cả hai cùng tính $\varphi(\alpha_i^\vee, \alpha_j^\vee)$, nên $c_i a_{ji} = c_j a_{ij}$ với mọi $i, j$. Ta không dùng tính đối xứng của $\varphi$.

Các $c_i$ là số phức. Nếu $a_{ij} \ne 0$, thì $a_{ji} \ne 0$, cả hai đều âm, và $c_j / c_i = a_{ji} / a_{ij}$ là một số hữu tỉ dương. Cố định một chỉ số $k$ trong mỗi khối không phân tích được $J$, và đặt $d_j = c_j / c_k$ với $j \in J$. Hai chỉ số bất kỳ của $J$ được nối với nhau bởi một đường đi qua các phần tử khác không, nên mỗi $d_j$ là một số hữu tỉ dương. Khi đó $a_{ij} d_j = a_{ji} d_i$ với $i, j$ trong cùng một khối, và với $i, j$ ở hai khối khác nhau, cả hai vế bằng $0$. Đây là @eq:gcmx-sym.
:::

Mệnh đề này nói về $\mathfrak{g}(A)$. Trên $\mathfrak{g}'(A)$, mọi dạng bất biến $\psi$ đều suy biến khi $\det A = 0$. Thật vậy, $\mathfrak{g}'(A)$ chứa $e_i = \tfrac12 [\alpha_i^\vee, e_i]$, $f_i = -\tfrac12 [\alpha_i^\vee, f_i]$ và $\alpha_i^\vee$, nên nó bằng đại số dẫn xuất của nó (@prop:kmal-derived). Với $c$ trong tâm $\mathfrak{c} \subseteq \mathfrak{h}'$, ta có $\psi(c, [a, b]) = \psi([c, a], b) = 0$ và $\psi([a, b], c) = \psi(a, [b, c]) = 0$. Vậy $\mathfrak{c} \ne 0$ (@prop:kmal-centre) nằm trong căn của $\psi$.

::: example ex:ivbf-converse-affine (Hai ma trận afin)
Với $A = (2, -2; -2, 2)$, hệ thức $c_1 a_{21} = c_2 a_{12}$ cho $c_1 = c_2$. Trên $\mathfrak{g}(A)$, phần tử $d$ ghép cặp với $K$ (@ex:ivbf-cartan-affine); trên $\mathfrak{g}'(A)$, $K$ nằm trong căn. Với $A = (2, -4; -1, 2)$, hệ thức $c_1 a_{21} = c_2 a_{12}$ trở thành $-c_1 = -4c_2$. Vậy $c$ là một bội của $(1, \tfrac14)$, tức là của $\varepsilon$ trong @ex:ivbf-cartan-twisted, và căn của thu hẹp của dạng chuẩn trên $\mathfrak{g}'(A)$ là $\mathbb{C}(\alpha_1^\vee + 2\alpha_2^\vee)$.
:::

::: check chk:ivbf-roots

1. Trong @ex:ivbf-heisenberg, tìm $y' \in \mathfrak{g}_{-\delta}$ sao cho $[x, y'] = K$, và tính $(x \mid y')$.
2. Với $A = (2, -3; -3, 2)$ và $\varepsilon = (1, 1)$, tìm $t$ ứng với nghiệm $\alpha_1 + \alpha_2$, viết thành một tổ hợp của $\alpha_1^\vee$ và $\alpha_2^\vee$.
:::

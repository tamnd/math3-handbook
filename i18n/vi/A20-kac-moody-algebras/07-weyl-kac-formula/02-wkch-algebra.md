---
title: "Đại số của các đặc trưng"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/02-wkch-algebra.md
source_hash: "5d96f024"
translator: agent
reviewed_by: ""
---

Nhóm Weyl không tác động lên vành $\mathcal{E}$ của @sec:ihwm-characters. Nó tác động lên mọi tổng hình thức, và ta chỉ dùng nó trên các tích được xác định.

Ta giữ $\mathcal{E}$, các tích trong nó, các tích vô hạn, $\operatorname{ch}$, $K(\beta)$ và $[V : L(\mu)]$ từ @sec:ihwm-characters. Trong suốt mục này, $\rho$ là một vectơ Weyl (@def:ivbf-weyl-vector).

## Mọi tổng hình thức

Một *tổng hình thức* là một hàm $f \colon \mathfrak{h}^* \to \mathbb{Z}$, viết là $f = \sum_\lambda f(\lambda) e^\lambda$, không có điều kiện nào trên giá của nó. Các tổng hình thức tạo thành một nhóm abel, và $\mathcal{E}$ là một nhóm con. Với hai tổng hình thức $f$ và $g$, ta nói rằng tích $fg$ *được xác định* nếu với mỗi $\nu$, chỉ có hữu hạn cặp $(\lambda, \mu)$ sao cho $\lambda + \mu = \nu$ và $f(\lambda)g(\mu) \ne 0$. Khi đó
$$ (fg)(\nu) = \sum_{\lambda + \mu = \nu} f(\lambda) g(\mu) . $$
Theo @sec:ihwm-characters, điều này đúng với $f, g \in \mathcal{E}$, và @fig:wkch-cones cho thấy vì sao.

::: figure fig:wkch-cones {fig=a20-wkch-cones width=0.75}
Một hình vẽ hạng $2$, trong đó $\lambda - a\alpha_1 - b\alpha_2$ được vẽ tại $\lambda + (-a, -b)$. Các chấm là giá $D(\lambda_1) \cup D(\lambda_2)$ của một phần tử của $\mathcal{E}$. Với một $\nu$ cố định, chỉ các trọng trong hợp tô màu của hai hình chữ nhật nằm trên $\nu$, nên một hệ số của một tích là một tổng hữu hạn.
:::

Nhóm $W$ tác động lên mọi tổng hình thức bởi
$$ (wf)(\lambda) = f(w^{-1}\lambda), \qquad \text{nên} \qquad w \sum_\lambda c_\lambda e^\lambda = \sum_\lambda c_\lambda e^{w\lambda} . $$
Đây là một tác động, vì $(w(w'f))(\lambda) = (w'f)(w^{-1}\lambda) = f(w'^{-1}w^{-1}\lambda)$. Tác động này không bảo toàn $\mathcal{E}$. Với $\widehat{\mathfrak{sl}}_2$, $\operatorname{ch} M(0)$ có các số hạng $e^{-k\alpha_1}$, $k \ge 0$, nên $r_1 \operatorname{ch} M(0)$ có các số hạng $e^{k\alpha_1}$. Nếu $k\alpha_1 \le \lambda_j$ thì $\lambda_j - k\alpha_1 \in Q_+$, nên hệ số của $\alpha_1$ trong $\lambda_j$ ít nhất là $k$. Vậy mỗi nón chỉ chứa hữu hạn phần tử $k\alpha_1$, và không có hợp hữu hạn nào của các nón chứa tất cả các phần tử đó.

::: lemma lem:wkch-action (Nhóm Weyl và các tích) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $f, g$ là các tổng hình thức sao cho $fg$ được xác định, và cho $w \in W$. Khi đó $(wf)(wg)$ được xác định, và $w(fg) = (wf)(wg)$.
:::

::: proof
Với mỗi $\nu$, các cặp $(\lambda', \mu')$ sao cho $\lambda' + \mu' = \nu$ và $(wf)(\lambda')(wg)(\mu') \ne 0$ là các cặp $(w\lambda, w\mu)$ sao cho $\lambda + \mu = w^{-1}\nu$ và $f(\lambda)g(\mu) \ne 0$. Có hữu hạn cặp như vậy, và
$$ \big((wf)(wg)\big)(\nu) = \sum_{\lambda + \mu = w^{-1}\nu} f(\lambda) g(\mu) = (fg)(w^{-1}\nu) = \big(w(fg)\big)(\nu) . $$
:::

Ta cũng cần các tổng của vô hạn phần tử của $\mathcal{E}$. Cho $(f_t)_{t \in T}$ là các phần tử của $\mathcal{E}$ có giá nằm trong cùng một hợp hữu hạn của các nón, sao cho mỗi $\lambda$ chỉ nằm trong giá của hữu hạn $f_t$. Khi đó $\sum_t f_t$ được xác định theo từng hệ số, và nó thuộc $\mathcal{E}$. Với $g \in \mathcal{E}$,
$$ g \sum_t f_t = \sum_t g f_t . $$ {#eq:wkch-distributive}
Thật vậy, hệ số của $e^\nu$ ở vế trái là $\sum_{\lambda + \mu = \nu} g(\lambda) \sum_t f_t(\mu)$. Chỉ có hữu hạn cặp $(\lambda, \mu)$ và hữu hạn $t$ cho các số hạng khác $0$, nên ta có thể đổi thứ tự của các tổng. Ta gọi một họ như vậy là *hữu hạn địa phương*.

## Dấu và phần tử $R$

Với $w \in W$, đặt $\varepsilon(w) = (-1)^{\ell(w)}$, với độ dài $\ell$ của @sec:rirt-coxeter.

::: lemma lem:wkch-sign (Dấu là định thức) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Với mỗi $w \in W$, $\varepsilon(w) = \det(w)$, định thức của $w$ trên $\mathfrak{h}^*$. Vậy $\varepsilon \colon W \to \{\pm 1\}$ là một đồng cấu.
:::

::: proof
Phép phản xạ $r_i$ giữ cố định mọi điểm của siêu phẳng $\{\lambda : \langle \lambda, \alpha_i^\vee \rangle = 0\}$, và $r_i\alpha_i = -\alpha_i$, trong đó $\alpha_i$ không nằm trong siêu phẳng vì $\langle \alpha_i, \alpha_i^\vee \rangle = 2$. Vậy $\det r_i = -1$. Nếu $w = r_{i_1} \cdots r_{i_k}$ là một từ ngắn nhất thì $\det w = (-1)^k = \varepsilon(w)$. Định thức là một đồng cấu, nên $\varepsilon$ cũng là một đồng cấu.
:::

Như trong @sec:ihwm-characters, tích vô hạn
$$ R = \prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{\operatorname{mult}\alpha} $$
được xác định và thuộc $\mathcal{E}$. Hệ số của $e^{-\gamma}$ trong nó bằng hệ số đó của tích hữu hạn trên các $\alpha \le \gamma$. Tích của $R$ và $\prod_\alpha (1 - e^{-\alpha})^{-\operatorname{mult}\alpha}$ bằng $1$: mỗi hệ số là hệ số của một tích hữu hạn của các nhân tử $1 - e^{-\alpha}$ và các nghịch đảo của chúng. Vậy $R$ khả nghịch trong $\mathcal{E}$, và @eq:ihwm-verma-character cho
$$ e^\rho R \operatorname{ch} M(\lambda) = e^{\lambda + \rho} \qquad (\lambda \in \mathfrak{h}^*) . $$ {#eq:wkch-verma}

## Tính phản đối xứng

Một tổng hình thức $F$ là *phản đối xứng* nếu $wF = \varepsilon(w)F$ với mọi $w \in W$. Trong kiểu hữu hạn, @lem:wchf-alternating mô tả các tổng như vậy.

::: lemma lem:wkch-antisymmetric (Mẫu thức Weyl là phản đối xứng) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Với mọi ma trận Cartan suy rộng $A$ và mọi $w \in W$,
$$ w(e^\rho R) = \varepsilon(w)\, e^\rho R . $$
:::

::: proof
Theo @lem:wkch-sign và vì $W$ tác động lên các tổng hình thức, chỉ cần chứng minh $r_i(e^\rho R) = -e^\rho R$ với mỗi $i$.

Cố định $i$, và gọi $R'$ là tích của các nhân tử $(1 - e^{-\alpha})^{\operatorname{mult}\alpha}$ trên $\alpha \in \Delta_+ \setminus \{\alpha_i\}$. Vì $\operatorname{mult}\alpha_i = 1$, ta có $R = (1 - e^{-\alpha_i}) R'$ trong $\mathcal{E}$.

Thứ nhất, $r_i R' = R'$. Gán cho mỗi nghiệm $\alpha \in \Delta_+ \setminus \{\alpha_i\}$ một tập $K_\alpha$ gồm $\operatorname{mult}\alpha$ *loại*. Khai triển tích: hệ số của $e^{-\beta}$ trong $R'$ là $\sum_S (-1)^{|S|}$, lấy trên các tập hữu hạn $S$ gồm các loại, với các phần tử phân biệt, sao cho tổng các nghiệm của chúng bằng $\beta$. Có hữu hạn tập $S$ như vậy, vì chỉ có hữu hạn nghiệm dương $\le \beta$. Theo @lem:rirt-simple-permutes, $r_i$ hoán vị $\Delta_+ \setminus \{\alpha_i\}$, và theo @thm:rirt-weyl-roots nó giữ nguyên các bội. Vậy ta có thể chọn các song ánh $K_\alpha \to K_{r_i\alpha}$ sao cho chúng cùng nhau cho một phép đối hợp của tập mọi loại. Phép đối hợp này biến các tập $S$ ứng với $\beta$ lên các tập ứng với $r_i\beta$, và nó giữ nguyên $|S|$. Vậy $R'$ có cùng hệ số tại $e^{-\beta}$ và tại $e^{-r_i\beta}$, và điều này nói rằng $r_i R' = R'$.

Thứ hai, $\langle \rho, \alpha_i^\vee \rangle = 1$ cho $r_i\rho = \rho - \alpha_i$ và $r_i(\rho - \alpha_i) = \rho$. Vậy
$$ r_i\big(e^\rho (1 - e^{-\alpha_i})\big) = e^{\rho - \alpha_i} - e^{\rho} = -e^\rho (1 - e^{-\alpha_i}) . $$
Tích của $e^\rho(1 - e^{-\alpha_i})$ và $R'$ được xác định, nên @lem:wkch-action cho $r_i(e^\rho R) = -e^\rho(1 - e^{-\alpha_i}) R' = -e^\rho R$.
:::

Trong kiểu hữu hạn, $e^\rho R = \prod_{\alpha > 0}(e^{\alpha/2} - e^{-\alpha/2})$, vế trái của @eq:wchf-identity. Với $\widehat{\mathfrak{sl}}_2$, vì $r_0(\rho - \beta) = \rho - \alpha_0 - r_0\beta$, phép phản xạ $r_0$ đổi chỗ theo từng cặp các số hạng $e^{\rho - \beta}$ của tích của $e^\rho$ với vế tổng của @eq:wkch-opening: $(0, 0)$ với $(1, 0)$, $(0, 1)$ với $(3, 1)$, và $(1, 3)$ với $(6, 3)$. Hai số hạng của mỗi cặp có dấu ngược nhau.

::: check chk:wkch-algebra

1. Với $\widehat{\mathfrak{sl}}_2$, hãy tính $r_1 e^{\rho - (3, 1)}$ dưới dạng $e^{\rho - (a, b)}$, và so sánh với các dấu trong bảng của @sec:wkch-opening.
2. Hãy cho hai tổng hình thức $f, g$ có giá nằm trong các nón sao cho $f(r_1 g)$ không được xác định.
:::

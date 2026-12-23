---
title: "Các tiên đề"
source: content/A9-lie-algebras/07-root-systems/02-rsys-axioms.md
source_hash: "41839135"
translator: agent
reviewed_by: ""
---

Cho $E$ là một không gian euclid. Trước hết ta mô tả các gương bằng một công thức, rồi mô tả các tập mà chúng bảo toàn.

## Các phép phản xạ

Cho $\alpha \in E$ với $\alpha \neq 0$. Phép phản xạ qua siêu phẳng trực giao với $\alpha$ là ánh xạ
$$ s_\alpha(v) = v - \langle v, \alpha \rangle\alpha = v - \frac{2(v, \alpha)}{(\alpha, \alpha)}\alpha . $$ {#eq:rsys-reflection}
Trong một cơ sở trực chuẩn của $E$, ma trận của nó là phép phản xạ Householder với pháp tuyến $\alpha$ (@def:householder-reflection). Vậy theo @prop:orth-householder, $s_\alpha$ tuyến tính, $s_\alpha^2 = 1$, $s_\alpha(\alpha) = -\alpha$, và $s_\alpha(v) = v$ với $v$ trực giao với $\alpha$. Nó giữ nguyên tích trong: $(s_\alpha v, s_\alpha w) = (v, w)$. Ngoài ra $s_{c\alpha} = s_\alpha$ với mọi số thực $c \neq 0$.

## Hệ nghiệm

::: definition def:rsys-root-system (Hệ nghiệm)
Một **hệ nghiệm** trong một không gian euclid $E$ là một tập con $\Phi$ của $E$ có các tính chất sau. Các phần tử của nó được gọi là các nghiệm.

- (R1) $\Phi$ hữu hạn và khác rỗng, nó sinh ra $E$, và nó không chứa $0$.
- (R2) Nếu $\alpha \in \Phi$ và $c\alpha \in \Phi$ với $c \in \mathbb{R}$, thì $c = \pm1$.
- (R3) Nếu $\alpha \in \Phi$, thì $s_\alpha(\Phi) = \Phi$.
- (R4) Nếu $\alpha, \beta \in \Phi$, thì $\langle\beta, \alpha\rangle \in \mathbb{Z}$.
:::

::: lean def:rsys-root-system
:::

Theo (R3), $-\alpha = s_\alpha(\alpha)$ là một nghiệm khi $\alpha$ là nghiệm. Vậy các bội của $\alpha$ trong $\Phi$ đúng là $\alpha$ và $-\alpha$. Với (R3) chỉ cần kiểm tra $s_\alpha(\Phi) \subseteq \Phi$, vì $s_\alpha$ là đơn ánh và $\Phi$ hữu hạn.

::: definition def:rsys-rank (Hạng)
Đại lượng **hạng của hệ nghiệm** $\Phi$ trong $E$ là số chiều của $E$.
:::

::: lean def:rsys-rank
:::

Trong hạng $1$ một hệ nghiệm là $\{\alpha, -\alpha\}$ với một $\alpha \neq 0$ nào đó, theo (R2), và mỗi tập như vậy là một hệ nghiệm. Nó có tên $A_1$.

Ba trong các tiên đề loại ra một thứ mà một nhà hình học có thể muốn giữ lại.

- Nếu $\Phi$ không sinh ra $E$, ta có thể thay $E$ bằng không gian sinh của $\Phi$. Vậy tiên đề thứ nhất làm cho hạng có ý nghĩa và không mất gì.
- (R2) là điều kiện *thu gọn*. Không có nó thì xuất hiện thêm một họ hệ bất khả quy (ta không chứng minh rằng không có họ nào khác): các vectơ $\pm\varepsilon_i$, $\pm2\varepsilon_i$ và $\pm\varepsilon_i \pm \varepsilon_j$ trong $\mathbb{R}^n$, mà sách vở gọi là $BC_n$. Nó thỏa mãn các tiên đề khác. Với $n = 1$ nó là $\pm\varepsilon_1, \pm2\varepsilon_1$.
- (R4) là điều kiện *tinh thể học*. Không có nó thì các vectơ đến các đỉnh của mọi đa giác đều $2m$ cạnh với $m \geq 2$ sẽ được phép, và cùng với chúng là thập giác của Mục 7.1.

Trong các chứng minh ta sẽ nói (R2) và (R4) xuất hiện ở đâu.

::: example ex:rsys-four (Bốn hình thỏa mãn các tiên đề)
Với $m \in \{2, 3, 4, 6\}$ cho $R_m \subseteq \mathbb{R}^2$ là tập gồm $2m$ vectơ $\beta_k$, $k = 0, \dots, 2m - 1$, trong đó $\beta_k$ có hướng $k \cdot 180^\circ/m$. Với $m = 2$ và $m = 3$ mọi độ dài là $1$. Với $m = 4$ và $m = 6$ độ dài của $\beta_k$ là $1$ khi $k$ chẵn, và khi $k$ lẻ nó là $\sqrt2$ nếu $m = 4$ và $\sqrt3$ nếu $m = 6$. Đây là các hình (a), (b), (c), (d).

(R1) và (R2) thấy rõ từ các hướng. Với (R3), phép phản xạ $s_\alpha$ với $\alpha$ có hướng $\psi$ đưa hướng $\varphi$ đến $2\psi - \varphi + 180^\circ$. Vậy $s_{\beta_k}$ đưa hướng của $\beta_j$ đến hướng của $\beta_i$ với $i = 2k - j + m$, sai khác một bội của $2m$. Nếu $m$ chẵn, thì $i$ và $j$ cùng chẵn hoặc cùng lẻ, nên các độ dài khớp nhau. Nếu $m = 3$, mọi độ dài bằng nhau. Vậy $s_{\beta_k}(\beta_j) = \beta_i$.

Với (R4), $\langle\beta, \alpha\rangle = 2\cos\theta$ nhân với độ dài của $\beta$ chia cho độ dài của $\alpha$. Các vectơ có độ dài bằng nhau tạo các góc là bội của $90^\circ$ với $m = 2, 4$ và bội của $60^\circ$ với $m = 3, 6$, và $2\cos\theta$ là một số nguyên. Với $m = 4$ và hai độ dài khác nhau, $2\cos\theta = \pm\sqrt2$, và các số nguyên là $\pm\sqrt2 \cdot \sqrt2 = \pm2$ và $\pm\sqrt2/\sqrt2 = \pm1$. Với $m = 6$ và hai độ dài khác nhau, $2\cos\theta$ là $0$ hoặc $\pm\sqrt3$, và các số nguyên là $0$, $\pm3$ và $\pm1$.
:::

Trong $\mathbb{R}^2$ tập $R_4$ cũng là $\{\pm\varepsilon_1, \pm\varepsilon_2, \pm\varepsilon_1 \pm \varepsilon_2\}$. @fig:rsys-b2 vẽ nó cùng bốn gương của nó.

::: figure fig:rsys-b2 {fig=a9-rsys-b2 width=0.5}
Hệ nghiệm $B_2$. Bốn nghiệm ngắn chỉ đến các trung điểm của các cạnh của một hình vuông, và bốn nghiệm dài chỉ đến các đỉnh của nó. Mỗi đường trong bốn đường gương, vẽ bằng nét đứt, chứa hai nghiệm.
:::

## Đẳng cấu

::: definition def:rsys-isomorphism (Đẳng cấu của các hệ nghiệm)
Cho $\Phi$ và $\Phi'$ là các hệ nghiệm trong $E$ và $E'$. Một đẳng cấu từ $\Phi$ đến $\Phi'$ là một đẳng cấu tuyến tính $f \colon E \to E'$ với $f(\Phi) = \Phi'$ và $\langle f(\beta), f(\alpha) \rangle = \langle\beta, \alpha\rangle$ với mọi $\alpha, \beta \in \Phi$.
:::

::: lean def:rsys-isomorphism
:::

Ánh xạ $f$ giữ nguyên các số nguyên, và nó không nhất thiết giữ nguyên độ dài. Chẳng hạn, $v \mapsto 2v$ là một đẳng cấu từ $\Phi$ đến $2\Phi$. Trong $A_1 \times A_1$ ta thậm chí có thể co giãn hai đường thẳng theo hai số khác nhau. Một đẳng cấu tương thích với các phép phản xạ: $f(s_\alpha(\beta)) = f(\beta) - \langle\beta, \alpha\rangle f(\alpha) = s_{f(\alpha)}(f(\beta))$ với các nghiệm $\beta$, và do đó $f \circ s_\alpha = s_{f(\alpha)} \circ f$ trên $E$, vì các nghiệm sinh ra $E$.

## Các nghiệm của một đại số Lie

::: theorem thm:rsys-from-lie (Hệ nghiệm từ đại số Lie)
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$ với một đại số con xuyến tối đại $H$, và cho $\Phi$ là tập các nghiệm của nó. Cho $E \subseteq H^*$ là không gian sinh thực của $\Phi$ với tích trong của @thm:rtsp-euclidean. Khi đó $\Phi$ là một hệ nghiệm trong $E$, có hạng $\dim_{\mathbb{C}} H$.
:::

::: proof
Tập $\Phi$ hữu hạn, vì $L$ hữu hạn chiều. Nó khác rỗng, vì nếu không thì $L = H$ sẽ abel, mà một đại số nửa đơn không abel. Nó không chứa $0$ theo định nghĩa của nghiệm (@def:rtsp-root), và nó sinh ra $E$ theo định nghĩa của $E$. Đây là (R1). Với (R2), @thm:rtsp-dim-one nói rằng $c\alpha \in \Phi$ với $c \in \mathbb{C}$ chỉ có thể xảy ra khi $c = \pm1$. Phần 3 của @thm:rtsp-euclidean nói rằng $\langle\beta, \alpha\rangle \in \mathbb{Z}$ và $s_\alpha(\beta) \in \Phi$ với mọi $\alpha, \beta \in \Phi$. Đây là (R4) và (R3). Theo phần 1 của cùng định lý đó, $\dim_{\mathbb{R}} E = \dim_{\mathbb{C}} H$.
:::

::: lean thm:rsys-from-lie
:::

Theo @eq:rtsp-cartan-integer số nguyên $\langle\beta, \alpha\rangle$ là $\beta(h_\alpha)$. Đại số con $H$ không duy nhất. Theo @thm:rtsp-conjugacy, mà ta đã phát biểu không chứng minh, một tự đẳng cấu của $L$ đưa một lựa chọn của $H$ đến một lựa chọn bất kỳ khác. Một tự đẳng cấu giữ nguyên dạng Killing, nên các hệ nghiệm của hai lựa chọn đẳng cấu với nhau. Ta không dùng sự kiện này.

## Hệ nghiệm đối ngẫu

::: definition def:rsys-dual (Hệ nghiệm đối ngẫu)
Cho $\Phi$ là một hệ nghiệm. Đối nghiệm của $\alpha \in \Phi$ là vectơ $\alpha^\vee = 2\alpha/(\alpha, \alpha)$. Tập $\Phi^\vee = \{\alpha^\vee : \alpha \in \Phi\}$ là **hệ nghiệm đối ngẫu** của $\Phi$.
:::

::: lean def:rsys-dual
:::

Vậy $\langle v, \alpha\rangle = (v, \alpha^\vee)$. Trong trường hợp của một đại số Lie, đối nghiệm trong Chương 6 là phần tử $h_\alpha = 2t_\alpha/(\alpha, \alpha)$ của $H$. Đẳng cấu $\lambda \mapsto t_\lambda$ từ $H^*$ đến $H$ đưa $\alpha^\vee$ đến $h_\alpha$, nên hai nghĩa khớp nhau.

::: proposition prop:rsys-dual (Đối ngẫu là một hệ nghiệm)
Cho $\Phi$ là một hệ nghiệm trong $E$. Khi đó $\Phi^\vee$ là một hệ nghiệm trong $E$ có cùng hạng, với $s_{\alpha^\vee} = s_\alpha$ và
$$ \langle\beta^\vee, \alpha^\vee\rangle = \langle\alpha, \beta\rangle \qquad \text{với } \alpha, \beta \in \Phi . $$ {#eq:rsys-dual-pairing}
Hơn nữa, $(\alpha^\vee)^\vee = \alpha$, nên $(\Phi^\vee)^\vee = \Phi$.
:::

::: proof
Đối nghiệm $\alpha^\vee$ là một bội khác không của $\alpha$, nên $s_{\alpha^\vee} = s_\alpha$, và $\Phi^\vee$ hữu hạn, sinh ra $E$ và không chứa $0$. Nếu $\beta^\vee = c\alpha^\vee$, thì $\beta$ là một bội của $\alpha$, nên $\beta = \pm\alpha$ và $c = \pm1$. Điều này cho (R1) và (R2). Phép phản xạ $s_\alpha$ giữ nguyên độ dài, nên
$$ s_\alpha(\beta^\vee) = \frac{2s_\alpha(\beta)}{(\beta, \beta)} = \frac{2s_\alpha(\beta)}{(s_\alpha\beta, s_\alpha\beta)} = (s_\alpha\beta)^\vee \in \Phi^\vee, $$
và (R3) đúng. Từ $(\alpha^\vee, \alpha^\vee) = 4/(\alpha, \alpha)$ ta được
$$ \langle\beta^\vee, \alpha^\vee\rangle = \frac{2(\beta^\vee, \alpha^\vee)}{(\alpha^\vee, \alpha^\vee)} = 2 \cdot \frac{4(\beta, \alpha)}{(\beta, \beta)(\alpha, \alpha)} \cdot \frac{(\alpha, \alpha)}{4} = \frac{2(\alpha, \beta)}{(\beta, \beta)} = \langle\alpha, \beta\rangle, $$
là một số nguyên. Cuối cùng $(\alpha^\vee)^\vee = \tfrac{(\alpha, \alpha)}{4} \cdot 2\alpha^\vee = \alpha$.
:::

::: lean prop:rsys-dual
:::

Một nghiệm dài có một đối nghiệm ngắn. Với $B_2$ các đối nghiệm là $\pm2\varepsilon_i$ và $\pm\varepsilon_1 \pm \varepsilon_2$, nên bốn nghiệm trên các trục bây giờ là các nghiệm dài. Đây là các nghiệm của $\mathfrak{sp}_4$ (@ex:rtsp-sp4). Ánh xạ $\alpha \mapsto \alpha^\vee$ không tuyến tính: $\varepsilon_1 + \varepsilon_2$ là tổng của $\varepsilon_1$ và $\varepsilon_2$, và đối nghiệm của nó không phải là tổng của các đối nghiệm của chúng.

::: check chk:rsys-axioms
1. Tập $\{\pm\varepsilon_1, \pm2\varepsilon_1\}$ trong $\mathbb{R}^1$ thỏa mãn những tiên đề nào? Trả lời cùng câu hỏi đó cho $\{\pm\varepsilon_1, \pm\varepsilon_2, \pm\tfrac12(\varepsilon_1 + \varepsilon_2)\}$ trong $\mathbb{R}^2$.
2. Có phải mọi đẳng cấu của $A_2$ với chính nó là một ánh xạ giữ nguyên độ dài không?
3. Cho $\Phi$ là một hệ nghiệm trong đó mọi nghiệm có độ dài $\sqrt2$. $\Phi^\vee$ là gì?
:::

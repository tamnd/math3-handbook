---
title: "Vectơ Weyl và mẫu thức"
source: content/A9-lie-algebras/12-weyl-character-formula/03-wchf-denominator.md
source_hash: "ce57aec5"
translator: agent
reviewed_by: ""
---

Với $\mathfrak{sl}_2$ mẫu thức là $x - x^{-1}$ với $x = e^{\alpha/2}$, trong đó $\alpha$ là nghiệm dương. Nói chung ta lấy tích của các thừa số như vậy trên mọi nghiệm dương.

## Vectơ Weyl

::: definition def:wchf-weyl-vector (Vectơ Weyl)
Theo định nghĩa, **vectơ Weyl** của $\Phi$ và $\Delta$ là một nửa tổng của các nghiệm dương:
$$ \rho = \tfrac12\sum_{\alpha \in \Phi^+} \alpha . $$
:::

::: lean def:wchf-weyl-vector
:::

Ta đã gặp nó trong @eq:hwm-rho. Một nửa của một tổng các nghiệm không nhất thiết là một trọng, nên khẳng định tiếp theo không hiển nhiên.

::: proposition prop:wchf-rho (Vectơ Weyl theo các trọng cơ bản) {lean="none: needs the existence of the fundamental weights, which Mathlib does not give"}
$\rho = \omega_1 + \dots + \omega_\ell$. Nói riêng, $\rho \in \Lambda$, và $\langle\rho, \alpha_i\rangle = 1$ với mọi $i$.
:::

::: proof
Cho $1 \leq i \leq \ell$. Theo @lem:wgrp-simple-permutes, $s_i$ hoán vị các nghiệm dương khác $\alpha_i$, và nó đưa $\alpha_i$ đến $-\alpha_i$. Vậy tổng $2\rho$ thay đổi một lượng $-2\alpha_i$, và $s_i\rho = \rho - \alpha_i$. Nhưng $s_i\rho = \rho - \langle\rho, \alpha_i\rangle\alpha_i$. Vậy $\langle\rho, \alpha_i\rangle = 1$. Vectơ $\omega_1 + \dots + \omega_\ell$ có cùng các giá trị, và một vectơ của $E$ được xác định bởi chúng.
:::

Vậy $\rho$ là trội, và mọi tọa độ của nó là $1$. Ta gọi $\nu \in \Lambda$ là trội ngặt nếu $\langle\nu, \alpha_i\rangle \geq 1$ với mọi $i$. Theo mệnh đề các trọng trội ngặt là các $\lambda + \rho$ với $\lambda \in \Lambda^+$.

::: example ex:wchf-rho-rank-two (Hạng hai)
Với $A_2$ ta được $\rho = \alpha_1 + \alpha_2$. Với $B_2$ các nghiệm dương là $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ và $\alpha_1 + 2\alpha_2$, nên $\rho = \tfrac32\alpha_1 + 2\alpha_2$. Vectơ này thuộc $\Lambda$ nhưng không thuộc $Q$. Với $G_2$ ta được $\rho = 5\alpha_1 + 3\alpha_2$ (@exr:wchf-rho-g2). @fig:wchf-rho cho thấy ba trường hợp.
:::

::: figure fig:wchf-rho {fig=a9-wchf-rho width=0.98}
Các nghiệm dương của $A_2$, $B_2$ và $G_2$ là các mũi tên mảnh, và vectơ Weyl $\rho$ là một mũi tên đậm. Phần được tô màu là buồng cơ bản. Trong mỗi trường hợp $\rho$ là tổng của hai trọng cơ bản, là các đầu mút của các đường nét đứt trên các tường của buồng. Với $A_2$ mũi tên của $\rho$ che nghiệm thứ ba $\alpha_1 + \alpha_2$.
:::

## Tổng đan dấu

Với $w \in W$ cho $\varepsilon(w) = \det w = \pm 1$, định thức trên $E$. Theo @def:wgrp-length nó là $(-1)^{\ell(w)}$, trong đó $\ell(w)$ là độ dài của $w$. Ánh xạ $\varepsilon : W \to \{1, -1\}$ là một đồng cấu thỏa mãn $\varepsilon(s_\alpha) = -1$ với mọi nghiệm $\alpha$. Dấu này không phải là một trong các hàm $\varepsilon_i$ trên các ma trận đường chéo.

Ta gọi $f \in \mathbb{Z}[\Lambda]$ là phản đối xứng nếu $w(f) = \varepsilon(w)f$ với mọi $w \in W$. Với $\nu \in \Lambda$ đặt
$$ A_\nu = \sum_{w \in W} \varepsilon(w)\, e^{w\nu} . $$ {#eq:wchf-alternating}
Phần tử này phản đối xứng: $u(A_\nu) = \sum_w \varepsilon(w)e^{uw\nu} = \varepsilon(u)A_\nu$, khi ta thay $w$ bằng $u^{-1}w$.

::: lemma lem:wchf-alternating (Các phần tử phản đối xứng) {lean="none: needs the action of the Weyl group on the group ring and the sign of its elements; Mathlib has neither"}
Mọi phần tử phản đối xứng $f = \sum_\nu f_\nu e^\nu$ trong $\mathbb{Z}[\Lambda]$ là
$$ f = \sum_{\nu} f_\nu A_\nu , $$
trong đó tổng lấy trên các $\nu \in \Lambda$ trội ngặt.
:::

::: proof
So sánh các hệ số của $e^{w\nu}$ trong $w(f) = \varepsilon(w)f$. Điều này cho $f_\nu = \varepsilon(w)f_{w\nu}$, nên $f_{w\nu} = \varepsilon(w)f_\nu$ với mọi $w$ và $\nu$.

Giả sử $(\nu, \alpha) = 0$ với một nghiệm $\alpha$ nào đó. Khi đó $s_\alpha\nu = \nu$, và $f_\nu = -f_\nu$. Vậy $f_\nu = 0$. Các $\nu \in \Lambda$ khác nằm trong các buồng. Theo @thm:wgrp-regular, $W$ hoán vị các buồng, và chỉ $w = 1$ đưa một buồng vào chính nó. Vậy mỗi trọng như thế là $w\nu$ với đúng một $w \in W$ và đúng một $\nu \in \Lambda$ trong buồng cơ bản. Các $\nu$ này có $\langle\nu, \alpha_i\rangle > 0$ với mọi $i$, nên chúng là trội ngặt. Bây giờ $f = \sum_\nu\sum_w f_{w\nu}e^{w\nu} = \sum_\nu f_\nu A_\nu$.
:::

## Đồng nhất thức mẫu thức

::: definition def:wchf-denominator (Mẫu thức Weyl)
Theo định nghĩa, **mẫu thức Weyl** của $\Phi$ và $\Delta$ là
$$ D = e^\rho\prod_{\alpha \in \Phi^+} (1 - e^{-\alpha}) \in \mathbb{Z}[\Lambda] . $$ {#eq:wchf-denominator}
:::

::: lean def:wchf-denominator
:::

Ta có thể viết nó dưới một dạng đối xứng hơn. Các vectơ $\tfrac12\alpha$ không nhất thiết thuộc $\Lambda$: với $\mathfrak{sl}_3$, $\langle\tfrac12\alpha_1, \alpha_2\rangle = -\tfrac12$. Nhưng chúng thuộc dàn $\tfrac12\Lambda$. Vành $\mathbb{Z}[\tfrac12\Lambda]$, được định nghĩa theo cùng cách, chứa $\mathbb{Z}[\Lambda]$, và $W$ tác động lên nó. Trong đó
$$ D = \prod_{\alpha \in \Phi^+} (e^{\alpha/2} - e^{-\alpha/2}) , $$ {#eq:wchf-denominator-half}
vì $e^{\alpha/2}(1 - e^{-\alpha}) = e^{\alpha/2} - e^{-\alpha/2}$ và tích của các $e^{\alpha/2}$ là $e^\rho$. Các thừa số riêng lẻ cần dàn lớn hơn. Tích thì không, vì $\rho \in \Lambda$.

::: proposition prop:wchf-denominator (Đồng nhất thức mẫu thức) {lean="none: needs alternating elements and the longest element, which Mathlib does not have"}
$$ \prod_{\alpha \in \Phi^+} (e^{\alpha/2} - e^{-\alpha/2}) = \sum_{w \in W} \varepsilon(w)\, e^{w\rho} . $$ {#eq:wchf-identity}
:::

::: proof
Kế hoạch là chứng tỏ rằng $D$ phản đối xứng, rồi chứng tỏ rằng chỉ một trọng trội ngặt có thể xuất hiện trong nó.

*$D$ phản đối xứng.* Áp dụng $s_i$ vào @eq:wchf-denominator-half. Theo @lem:wgrp-simple-permutes nó hoán vị các thừa số với $\alpha \neq \alpha_i$. Thừa số của $\alpha_i$ trở thành $e^{-\alpha_i/2} - e^{\alpha_i/2}$, nên nó đổi dấu. Vậy $s_i(D) = -D$. Các $s_i$ sinh ra $W$ (@thm:wgrp-generated), nên $w(D) = \varepsilon(w)D$ với mọi $w$.

*Còn lại một trọng.* Khai triển tích @eq:wchf-denominator. Các số hạng là $\pm e^{\rho - \gamma}$, trong đó $\gamma$ là một tổng các nghiệm dương khác nhau. Vậy mọi trọng trong $D$ đều $\leq \rho$. Hệ số của $e^\rho$ là $1$, vì chỉ tổng rỗng cho $\gamma = 0$. Cho $\nu$ là một trọng trội ngặt có hệ số $\neq 0$ trong $D$. Khi đó $\nu = \rho + \tau$ với $\tau \in \Lambda^+$, và $-\tau = \rho - \nu$ là một tổng $\sum k_i\alpha_i$ với $k_i \geq 0$. Vậy
$$ (\tau, \tau) = -\sum_i k_i(\tau, \alpha_i) \leq 0 , $$
và $\tau = 0$. Theo @lem:wchf-alternating, $D = A_\rho$.
:::

Đồng nhất thức nói rằng tất cả trừ $\lvert W\rvert$ trong số $2^N$ số hạng của tích triệt tiêu nhau, trong đó $N$ là số các nghiệm dương. Với $A_2$, $B_2$ và $G_2$ có $8$, $16$ và $64$ số hạng, và $6$, $8$ và $12$ trong số đó còn lại.

::: example ex:wchf-vandermonde (Mẫu thức của $\mathfrak{sl}_n$)
Cho $x_i = e^{\varepsilon_i}$, nên $x_1 \cdots x_n = 1$. Các nghiệm dương là $\varepsilon_i - \varepsilon_j$ với $i < j$. Vì $\varepsilon_1 + \dots + \varepsilon_n = 0$, ta có $\rho = \sum_i (n - i)\varepsilon_i$. Vậy $e^\rho = \prod_{i<j} x_i$, và
$$ D = \prod_{i < j} x_i(1 - x_jx_i^{-1}) = \prod_{i < j} (x_i - x_j), \qquad A_\rho = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \prod_{i=1}^{n} x_{\sigma(i)}^{n-i} . $$
Tổng này là định thức của ma trận $(x_i^{n-j})$. Vậy với $\mathfrak{sl}_n$ đồng nhất thức mẫu thức là công thức tích cho định thức Vandermonde.
:::

::: algorithm alg:wchf-alternating (Tổng đan dấu)
Đầu vào: các số nguyên $\langle\alpha_i, \alpha_j\rangle$ và một trọng trội ngặt $\nu$. Đầu ra: các hệ số của $A_\nu$.

1. Cho $\nu$ hệ số $1$ và đặt nó vào một danh sách.
2. Với mỗi $\mu$ của danh sách, theo thứ tự, và mỗi $i$, tính $s_i\mu$. Nếu nó là mới, cho nó hệ số của $\mu$ với dấu ngược lại, và thêm nó vào cuối danh sách.
3. Trả về các trọng cùng các hệ số của chúng.
:::

Thuật toán liệt kê quỹ đạo của $\nu$ như @alg:hwm-orbit đã làm. Theo @thm:wgrp-regular các trọng $w\nu$ khác nhau, nên danh sách kết thúc với $\lvert W\rvert$ mục, và hệ số của $w\nu$ là $\varepsilon(w)$.

```go file=examples/A9/characters/laurent.go region=alternating
sum := Laurent{p: 1}
for list := []Weight{p}; len(list) > 0; list = list[1:] {
    for i := range c {
        q := weyl.Reflect(c, list[0][:], i)
        if image := (Weight{q[0], q[1]}); sum[image] == 0 {
            sum[image] = -sum[list[0]] // one more reflection
            list = append(list, image)
        }
    }
}
return sum
```

::: check chk:wchf-denominator
1. Tính $\rho$ với $\mathfrak{sl}_4$ theo $\alpha_1, \alpha_2, \alpha_3$.
2. $A_\nu$ là gì với $\nu = \omega_1$ trong $A_2$?
3. Đặt mọi $e^\mu$ bằng $1$ trong đồng nhất thức mẫu thức. Hai vế cho gì?
:::

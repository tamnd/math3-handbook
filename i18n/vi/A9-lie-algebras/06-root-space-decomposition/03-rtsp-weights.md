---
title: "Trọng và không gian trọng"
source: content/A9-lie-algebras/06-root-space-decomposition/03-rtsp-weights.md
source_hash: "8c2bb08d"
translator: agent
reviewed_by: ""
---

Một ma trận đường chéo có các trị riêng. Một không gian các ma trận đường chéo có các hàm tuyến tính ở chỗ của chúng.

## Các không gian riêng chung

::: definition def:rtsp-weight (Trọng)
Cho $H$ là một đại số con xuyến của một đại số Lie nửa đơn $L$ trên $\mathbb{C}$, cho $V$ là một môđun hữu hạn chiều trên $L$, và cho $\mu \in H^*$. Ta đặt
$$ V_\mu = \{v \in V : h v = \mu(h)v \ \text{ với mọi } h \in H\} . $$
Hàm $\mu$ là một **trọng của môđun** $V$ đối với $H$ khi $V_\mu \neq 0$.
:::

::: lean def:rtsp-weight
:::

::: definition def:rtsp-weight-space (Không gian trọng)
Nếu $\mu$ là một trọng của $V$ đối với $H$, thì $V_\mu$ là **không gian trọng** của $\mu$. Số $\dim V_\mu$ là bội của trọng $\mu$.
:::

::: lean def:rtsp-weight-space
:::

Vậy một trọng ghi lại các trị riêng của mọi $h \in H$ trên một vectơ riêng chung. Với $L = \mathfrak{sl}_2$ và $H = \mathbb{C}h$, ta biết một hàm $\mu$ khi biết số $\mu(h)$, và $V_\mu$ là không gian riêng của $h$ ứng với số này. Đây là không gian trọng của @def:sltw-weight.

::: proposition prop:rtsp-weight-decomposition (Phân tích thành các không gian trọng) {lean="none: needs toral subalgebras, which Mathlib does not have"}
Cho $H$ là một đại số con xuyến của $L$, và cho $V$ là một môđun hữu hạn chiều trên $L$.

1. $V$ chỉ có hữu hạn trọng, và $V$ là tổng trực tiếp của các không gian trọng của nó.
2. Nếu $W \subseteq V$ là một không gian con với $hW \subseteq W$ với mọi $h \in H$, thì $W$ là tổng trực tiếp của các không gian $W \cap V_\mu$.
:::

::: proof
1. Cho $h_1, \dots, h_r$ là một cơ sở của $H$. Mỗi $h_i$ là một phần tử nửa đơn của $L$, nên nó tác động lên $V$ bằng một toán tử chéo hóa được (@thm:ssla-preserve-jordan). Các toán tử này giao hoán, vì $H$ abel (@prop:rtsp-toral-abelian). Theo @lem:rtsp-common-basis, $V$ có một cơ sở $v_1, \dots, v_d$ với $h_iv_j = \mu_j(h_i)v_j$ với các số nào đó, và các số này xác định các hàm $\mu_j \in H^*$. Theo tính tuyến tính $hv_j = \mu_j(h)v_j$ với mọi $h \in H$. Vậy $v_j \in V_{\mu_j}$, và $V$ là tổng của các không gian $V_{\mu_1}, \dots, V_{\mu_d}$.

Bây giờ cho $v = \sum_j c_jv_j$ nằm trong $V_\mu$ với một $\mu \in H^*$ nào đó. So sánh các hệ số trong $hv = \mu(h)v$ cho $c_j(\mu_j(h) - \mu(h)) = 0$ với mọi $h$. Vậy $c_j = 0$ khi $\mu_j \neq \mu$. Điều này chỉ ra rằng $V_\mu$ là không gian sinh bởi các $v_j$ có $\mu_j = \mu$. Vậy các trọng là các hàm khác nhau trong $\mu_1, \dots, \mu_d$, và tổng của các không gian trọng của chúng là trực tiếp.

2. Các hạn chế của các toán tử của $h_1, \dots, h_r$ lên $W$ giao hoán và chéo hóa được (@lem:inv-restriction-diagonalizable). Vậy $W$ có một cơ sở gồm các vectơ riêng chung, và mỗi vectơ nằm trong một $W \cap V_\mu$ nào đó. Các không gian này nằm trong các không gian $V_\mu$ khác nhau, nên tổng của chúng là trực tiếp.
:::

::: example ex:rtsp-weights-tensor (Các trọng của $\mathbb{C}^3 \otimes \mathbb{C}^3$)
Cho $L = \mathfrak{sl}_3$ với các ma trận đường chéo $H$. Trên $\mathbb{C}^3$ vectơ $e_i$ có trọng $\varepsilon_i$. Trên tích tensor, $h(v \otimes w) = hv \otimes w + v \otimes hw$, nên
$$ h(e_i \otimes e_j) = (h_i + h_j)\, e_i \otimes e_j . $$
Chín vectơ $e_i \otimes e_j$ là các vectơ riêng chung. Các trọng là $2\varepsilon_i$ với bội $1$ và $\varepsilon_i + \varepsilon_j$ cho $i < j$ với bội $2$, và $3 + 3 \cdot 2 = 9$ (@fig:rtsp-weight-spaces). Sáu hàm này khác nhau trên $H$: ví dụ, $h = \operatorname{diag}(4, 1, -5)$ cho $8, 2, -10, 5, -1, -4$. Không gian trọng của $\varepsilon_1 + \varepsilon_2$ là không gian sinh bởi $e_1 \otimes e_2$ và $e_2 \otimes e_1$. Vì $\varepsilon_1 + \varepsilon_2 + \varepsilon_3 = 0$ trên $H$, trọng này cũng là $-\varepsilon_3$.
:::

::: figure fig:rtsp-weight-spaces {fig=a9-rtsp-weight-spaces width=0.85}
Sáu không gian trọng của $\mathbb{C}^3 \otimes \mathbb{C}^3$ được vẽ như các cột. Một cột có chiều cao $1$ đứng trên mỗi $2\varepsilon_i$, và một cột có chiều cao $2$ đứng trên mỗi $\varepsilon_i + \varepsilon_j$. Mỗi ô là một vectơ $e_i \otimes e_j$, viết là $ij$.
:::

## Môđun phụ hợp

Đại số $L$ tự nó là một môđun trên $L$, với $x$ tác động bằng $\operatorname{ad} x$. Với $\alpha \in H^*$ các không gian trọng của nó là
$$ L_\alpha = \{x \in L : [h, x] = \alpha(h)x \ \text{ với mọi } h \in H\}, $$ {#eq:rtsp-l-alpha}
và ta dùng ký hiệu $L_\alpha$ cả khi không gian này bằng $0$. Không gian $L_0$ gồm các phần tử giao hoán với cả $H$. Với $\mathfrak{sl}_3$ các trọng là $0$ và sáu hàm của Mục 6.1.

Các phần tử của $L_\alpha$ dịch các không gian trọng của mọi môđun đi $\alpha$. Với $\mathfrak{sl}_2$ đây là @prop:sltw-raise-lower: $e$ nâng trọng lên $2$, và $f$ hạ nó xuống $2$.

::: proposition prop:rtsp-additive (Các trọng cộng lại)
Cho $H$ là một đại số con xuyến của $L$, cho $\alpha, \beta, \mu \in H^*$, và cho $V$ là một môđun hữu hạn chiều trên $L$. Khi đó
$$ L_\alpha V_\mu \subseteq V_{\mu + \alpha}, \qquad [L_\alpha, L_\beta] \subseteq L_{\alpha + \beta} . $$
Nếu $\alpha \neq 0$ và $x \in L_\alpha$, thì $x$ tác động lên $V$ như một toán tử lũy linh, và $\operatorname{ad} x$ lũy linh.
:::

::: proof
Cho $x \in L_\alpha$, $v \in V_\mu$ và $h \in H$. Khi đó $h(xv) = [h, x]v + x(hv) = \alpha(h)xv + \mu(h)xv = (\mu + \alpha)(h)\,xv$. Vậy $xv \in V_{\mu + \alpha}$. Bao hàm thứ hai là bao hàm thứ nhất cho môđun phụ hợp.

Cho $\alpha \neq 0$. Theo quy nạp $x^kV_\mu \subseteq V_{\mu + k\alpha}$. Các hàm $\mu, \mu + \alpha, \mu + 2\alpha, \dots$ đều khác nhau, và $V$ có hữu hạn trọng. Vậy $x^kV_\mu = 0$ với $k$ lớn. Một $k$ dùng được cho mọi trọng $\mu$, và $V$ là tổng của các không gian trọng của nó. Vậy $x^k = 0$ trên $V$.
:::

::: lean prop:rtsp-additive
:::

@fig:rtsp-additivity cho thấy bao hàm thứ nhất cho $\alpha = \varepsilon_1 - \varepsilon_2$ trên $\mathbb{C}^3 \otimes \mathbb{C}^3$. Không gian $L_\alpha$ là đường thẳng của $E_{12}$, và $E_{12}$ đưa $e_2 \otimes e_2$ đến $e_1 \otimes e_2 + e_2 \otimes e_1$, có trọng $2\varepsilon_2 + \alpha = \varepsilon_1 + \varepsilon_2$.

::: figure fig:rtsp-additivity {fig=a9-rtsp-additivity width=0.7}
Sáu trọng của $\mathbb{C}^3 \otimes \mathbb{C}^3$ trong mặt phẳng. Ba mũi tên cho thấy các phép dịch của $L_\alpha$ với $\alpha = \varepsilon_1 - \varepsilon_2$. Một trọng không có mũi tên đi ra có một không gian trọng mà $L_\alpha$ đưa về $0$.
:::

## Tính các không gian trọng

Với một đại số Lie gồm các ma trận và một không gian $H$ gồm các ma trận đường chéo, các trọng của môđun phụ hợp không cần tính trị riêng. Một ma trận $x = \sum x_{ij}E_{ij}$ là tổng của các phần của nó có từng trọng $\varepsilon_i - \varepsilon_j$, hạn chế lên $H$. Hai vị trí có thể có cùng một trọng trên $H$. Khi đó chúng thuộc cùng một phần.

::: algorithm alg:rtsp-weights (Các không gian trọng của môđun phụ hợp)
Đầu vào: một cơ sở của một đại số Lie $L \subseteq \mathfrak{gl}_n$, và một cơ sở $a_1, \dots, a_r$ của một không gian $H \subseteq L$ gồm các ma trận đường chéo. Đầu ra: các trọng của $H$ trên $L$, mỗi trọng kèm một cơ sở của không gian trọng của nó.

1. Với mỗi vị trí $(i, j)$, cho $w_{ij}$ là danh sách các số $(a_k)_{ii} - (a_k)_{jj}$ với $k = 1, \dots, r$.
2. Tách mỗi phần tử cơ sở $x$ thành các phần: phần ứng với $w$ có các phần tử của $x$ ở các vị trí có $w_{ij} = w$, và $0$ ở các vị trí khác.
3. Với mỗi $w$, thu thập các phần khác không. Giữ lại một phần khi nó độc lập tuyến tính với các phần đã giữ trước đó.
4. Trả về các danh sách $w$ cùng các phần được giữ.
:::

Danh sách $w$ chứa các giá trị của một trọng trên cơ sở của $H$. Không gian $H$ tác động lên $\mathfrak{gl}_n$ bằng các toán tử chéo hóa được, giao hoán với nhau và đưa $L$ vào $L$. Các hạn chế của chúng lên $L$ chéo hóa được (@lem:inv-restriction-diagonalizable), nên $L$ có một cơ sở gồm các vectơ riêng chung (@lem:rtsp-common-basis), và các phần nằm trong $L$. Các phần ứng với $w$ sinh ra $L_w$, vì mỗi phần tử của $L_w$ là một tổ hợp của các phần tử cơ sở và bằng phần của chính nó ứng với $w$. Trong Go các ma trận đường chéo được cho dưới dạng các danh sách `diag`, và hàm `position` tính $w_{ij}$.

```go file=examples/A9/roots/roots.go region=weights
spaces := map[string]*Space{}
for _, x := range l.Basis {
    parts := map[string]algebras.Matrix{}
    for i := range x {
        for j := range x[i] {
            if x[i][j].Sign() != 0 {
                w := position(diag, i, j) // the numbers a_k[i] - a_k[j]
                if parts[w.key()] == nil {
                    parts[w.key()] = algebras.Zero(len(x), len(x))
                }
                parts[w.key()][i][j].Set(x[i][j])
                if spaces[w.key()] == nil {
                    spaces[w.key()] = &Space{Weight: w}
                }
            }
        }
    }
    for k, part := range parts {
        spaces[k].add(part) // keeps part when it is independent
    }
}
return spaces
```

::: example ex:rtsp-so3-weights (Các phần trong $\mathfrak{so}_3$)
Cho $L$ là đại số của dạng đối xứng $B$ với $B(e_1, e_2) = 1$, $B(e_3, e_3) = 1$ và các giá trị khác bằng $0$. Ta gặp lại nó trong Mục 6.9 như một bản sao của $\mathfrak{so}_3$. Nó có cơ sở $E_{11} - E_{22}$, $E_{13} - E_{32}$, $E_{23} - E_{31}$. Cho $H$ là đường thẳng của $a = E_{11} - E_{22}$, nên $a_{11} = 1$, $a_{22} = -1$, $a_{33} = 0$. Cả hai vị trí $(1, 3)$ và $(3, 2)$ có $w = 1$. Vậy $E_{13} - E_{32}$ là một phần có trọng $1$. Tương tự $E_{23} - E_{31}$ có trọng $-1$. Các số chiều là $1 + 1 + 1 = 3$.
:::

## Dạng Killing ghép cặp các trọng đối nhau

Dạng Killing nhìn thấy những không gian trọng nào cùng nhau? Chỉ một trọng và trọng đối của nó.

::: proposition prop:rtsp-orthogonality (Các không gian trọng trực giao)
Cho $H$ là một đại số con xuyến của $L$ với các không gian trọng $L_\alpha$ của môđun phụ hợp, và cho $\alpha, \beta \in H^*$.

1. Nếu $\alpha + \beta \neq 0$, thì $\kappa(L_\alpha, L_\beta) = 0$.
2. Dạng Killing ghép cặp $L_\alpha$ và $L_{-\alpha}$ một cách không suy biến: với mỗi $x \neq 0$ trong $L_\alpha$ có $y \in L_{-\alpha}$ với $\kappa(x, y) \neq 0$. Vậy $\dim L_\alpha = \dim L_{-\alpha}$.
3. Hạn chế của $\kappa$ lên $L_0$ không suy biến.
:::

::: proof
1. Chọn $h \in H$ với $(\alpha + \beta)(h) \neq 0$. Cho $x \in L_\alpha$ và $y \in L_\beta$. Dạng này bất biến (@prop:kill-invariant), nên
$$ \alpha(h)\kappa(x, y) = \kappa([h, x], y) = -\kappa([x, h], y) = -\kappa(x, [h, y]) = -\beta(h)\kappa(x, y) . $$
Vậy $(\alpha + \beta)(h)\,\kappa(x, y) = 0$, và $\kappa(x, y) = 0$.

2. Cho $x \in L_\alpha$ với $\kappa(x, y) = 0$ với mọi $y \in L_{-\alpha}$. Theo phần 1, $\kappa(x, L_\beta) = 0$ với mọi $\beta \neq -\alpha$. Vì $L$ là tổng của các không gian trọng của nó, $\kappa(x, L) = 0$. Dạng Killing của một đại số nửa đơn không suy biến (@thm:kill-cartan-semisimple), nên $x = 0$. Điều này chỉ ra rằng $x \mapsto \kappa(x, \,\cdot\,)$ là một ánh xạ đơn ánh $L_\alpha \to (L_{-\alpha})^*$, và $\dim L_\alpha \leq \dim L_{-\alpha}$. Cùng lập luận đó cho $-\alpha$ cho bất đẳng thức còn lại.

3. Đây là phần 2 với $\alpha = 0$.
:::

::: lean prop:rtsp-orthogonality
:::

::: check chk:rtsp-weights
1. Tìm các trọng của các ma trận đường chéo của $\mathfrak{sl}_3$ trên $\operatorname{Sym}^2(\mathbb{C}^3)$, cùng các bội của chúng.
2. Cho $H = 0$. Với một môđun trên $L$ là $V \neq 0$, các trọng là gì, và $L_0$ là gì?
3. Cho $H$ là đường thẳng của $z = \operatorname{diag}(1, 1, -2)$ trong $\mathfrak{sl}_3$. Tìm các trọng của môđun phụ hợp theo giá trị của chúng tại $z$, cùng các bội của chúng.
:::

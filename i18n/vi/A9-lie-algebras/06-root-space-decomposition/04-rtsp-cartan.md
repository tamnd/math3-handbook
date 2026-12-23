---
title: "Đại số con Cartan"
source: content/A9-lie-algebras/06-root-space-decomposition/04-rtsp-cartan.md
source_hash: "fcd9046f"
translator: agent
reviewed_by: ""
---

Với $\mathfrak{sl}_3$ không gian $L_0$ là chính $H$. Với đường thẳng của $\operatorname{diag}(1, 1, -2)$ nó lớn hơn. Mục này chỉ ra rằng $L_0 = H$ ngay khi $H$ là một đại số con xuyến tối đại.

## Tâm hóa tử của một đại số con xuyến tối đại

Với một tập con $K$ của một đại số Lie $L$ ta viết $C_L(K)$ cho tập các $x \in L$ có $[x, y] = 0$ với mọi $y \in K$. Đây là tâm hóa tử[tâm hóa tử]{.idx} của $K$. Nó là một đại số con theo đồng nhất thức Jacobi: $[[x, x'], y] = [x, [x', y]] - [x', [x, y]] = 0$. Với một đại số con xuyến $H$ ta có $C_L(H) = L_0$.

::: theorem thm:rtsp-centralizer (Tâm hóa tử của một đại số con xuyến tối đại)
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $H$ là một đại số con xuyến tối đại của $L$. Khi đó $C_L(H) = H$.
:::

::: proof
Đặt $C = C_L(H)$. Theo @prop:rtsp-toral-abelian, $H \subseteq C$. Ta chứng minh $C \subseteq H$ trong sáu bước.

*Bước 1. Nếu $x \in C$, thì $x_s \in C$ và $x_n \in C$.* Cho $h \in H$. Từ $[x, h] = 0$ phân tích Jordan trừu tượng cho $[x_s, h] = [x_n, h] = 0$ (@thm:ssla-abstract-jordan).

*Bước 2. Nếu $x \in C$, thì $x_s \in H$.* Theo bước 1, $x_s$ giao hoán với $H$. Theo @prop:rtsp-commuting-toral, $H + \mathbb{C}x_s$ là một đại số con xuyến. Nó chứa $H$, và $H$ tối đại. Vậy $x_s \in H$.

*Bước 3. Dạng $\kappa$ không suy biến trên $C$.* Vì $C = L_0$, đây là phần 3 của @prop:rtsp-orthogonality.

*Bước 4. $C$ là một đại số Lie lũy linh.* Cho $x \in C$. Khi đó $x_s \in H$ theo bước 2, nên $x_s$ giao hoán với $C$, và $\operatorname{ad}_C x = \operatorname{ad}_C x_n$. Toán tử $\operatorname{ad} x_n$ lũy linh trên $L$, nên nó lũy linh trên $C$. Vậy $\operatorname{ad}_C x$ lũy linh với mọi $x \in C$, và $C$ lũy linh theo @thm:nsol-engel.

*Bước 5. $C$ abel.* Theo bước 4 và @prop:nsol-nilpotent-solvable, $C$ giải được. Vậy $\operatorname{ad}_L C$ là một đại số con giải được của $\mathfrak{gl}(L)$. Theo @cor:nsol-triangular, $L$ có một cơ sở mà trong đó $\operatorname{ad} x$ là tam giác trên với mọi $x \in C$. Với $y \in [C, C]$ ma trận của $\operatorname{ad} y$ là một tổng các hoán tử của các ma trận tam giác trên, nên đường chéo của nó bằng $0$. Khi đó $\operatorname{ad} x \operatorname{ad} y$ là tam giác trên với đường chéo $0$, và
$$ \kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) = 0 \qquad \text{với } x \in C,\ y \in [C, C] . $$
Vì $[C, C] \subseteq C$, bước 3 cho $[C, C] = 0$.

*Bước 6. Nếu $x \in C$, thì $x_n = 0$.* Theo bước 1, $x_n \in C$. Cho $c \in C$. Theo bước 5, $[x_n, c] = 0$, nên $\operatorname{ad} x_n$ và $\operatorname{ad} c$ giao hoán. Vì $\operatorname{ad} x_n$ lũy linh, tích $\operatorname{ad} x_n \operatorname{ad} c$ lũy linh, và vết $\kappa(x_n, c)$ của nó là $0$. Theo bước 3, $x_n = 0$.

Vậy với mỗi $x \in C$ ta có $x = x_s$, và $x_s \in H$ theo bước 2.
:::

::: lean thm:rtsp-centralizer
:::

::: corollary cor:rtsp-form-on-h (Dạng trên $H$)
Cho $H$ là một đại số con xuyến tối đại của $L$. Hạn chế của $\kappa$ lên $H$ không suy biến. Vậy với mỗi $\lambda \in H^*$ có đúng một $t_\lambda \in H$ với
$$ \lambda(h) = \kappa(t_\lambda, h) \qquad \text{với mọi } h \in H, $$ {#eq:rtsp-t-lambda}
và $\lambda \mapsto t_\lambda$ là một đẳng cấu $H^* \to H$ của các không gian vectơ.
:::

::: proof
Theo @thm:rtsp-centralizer, $H = L_0$, và $\kappa$ không suy biến trên $L_0$ (@prop:rtsp-orthogonality). Vậy ánh xạ tuyến tính $H \to H^*$, $t \mapsto \kappa(t, \,\cdot\,)$, là đơn ánh. Cả hai không gian có cùng số chiều, nên nó là một đẳng cấu. Ánh xạ ngược của nó là $\lambda \mapsto t_\lambda$.
:::

::: lean cor:rtsp-form-on-h
:::

::: example ex:rtsp-t-sl3 (Các phần tử $t_\lambda$ trong $\mathfrak{sl}_3$)
Theo @prop:kill-sl-n, $\kappa(x, y) = 6\operatorname{tr}(xy)$ trên $\mathfrak{sl}_3$. Cho $\alpha = \varepsilon_1 - \varepsilon_2$ và $t = \tfrac16\operatorname{diag}(1, -1, 0)$. Với $h = \operatorname{diag}(h_1, h_2, h_3)$ ta được $\kappa(t, h) = h_1 - h_2 = \alpha(h)$. Vậy $t_\alpha = \tfrac16(E_{11} - E_{22})$. Với $\lambda = \varepsilon_1$ ma trận $\tfrac16E_{11}$ cũng cho các giá trị $\kappa$ bằng $h_1$, nhưng nó có vết $\tfrac16$ và không nằm trong $H$. Ta trừ đi một bội của $I$, có dạng vết bằng $0$ với $H$: $t_{\varepsilon_1} = \tfrac16\operatorname{diag}(\tfrac23, -\tfrac13, -\tfrac13) = \tfrac1{18}\operatorname{diag}(2, -1, -1)$.
:::

## Một định nghĩa không dùng các phần tử nửa đơn

Định nghĩa của một đại số con xuyến dùng phân tích Jordan. Có một mô tả thứ hai có nghĩa trong mọi đại số Lie. Với một đại số con $K \subseteq L$ chuẩn hóa tử[chuẩn hóa tử]{.idx} là
$$ N_L(K) = \{x \in L : [x, K] \subseteq K\} . $$
Nó là một đại số con chứa $K$, và $K$ là một iđêan của nó.

::: definition def:rtsp-cartan (Đại số con Cartan)
Cho $L$ là một đại số Lie hữu hạn chiều trên $\mathbb{C}$. Một **đại số con Cartan** của $L$ là một đại số con $K$ có $N_L(K) = K$ và là [[nilpotent-lie-algebra|đại số Lie lũy linh]].
:::

::: lean def:rtsp-cartan
:::

::: proposition prop:rtsp-toral-cartan (Các đại số con xuyến tối đại là các đại số con Cartan) {lean="none: needs toral subalgebras, which Mathlib does not have"}
Cho $H$ là một đại số con xuyến tối đại của đại số Lie nửa đơn $L$. Khi đó $H$ là một đại số con Cartan của $L$. Vậy mọi đại số Lie nửa đơn trên $\mathbb{C}$ có một đại số con Cartan khác không.
:::

::: proof
$H$ abel, nên nó lũy linh. Cho $x \in N_L(H)$ và $h \in H$. Khi đó $[h, x] \in H$, và $H$ abel, nên $(\operatorname{ad} h)^2x = [h, [h, x]] = 0$. Toán tử $\operatorname{ad} h$ chéo hóa được, nên $\ker(\operatorname{ad} h)^2 = \ker \operatorname{ad} h$, và $[h, x] = 0$. Điều này đúng với mọi $h \in H$, nên $x \in C_L(H) = H$ theo @thm:rtsp-centralizer. Khẳng định cuối suy ra từ @lem:rtsp-toral-exists.
:::

::: example ex:rtsp-cartan-tests (Ba phép kiểm tra)
1. Các ma trận đường chéo có vết $0$ lập thành một đại số con Cartan của $\mathfrak{sl}_n$ với $n \geq 2$. Một ma trận $x$ có $[h, x]$ là đường chéo với mọi $h$ đường chéo thì có $(h_i - h_j)x_{ij} = 0$ với $i \neq j$ và mọi $h$ như vậy, nên $x_{ij} = 0$.
2. Trong $\mathfrak{sl}_2$ đường thẳng $\mathbb{C}e$ lũy linh, nhưng $[h, e] = 2e$. Vậy chuẩn hóa tử của nó chứa $h$. Chuẩn hóa tử là $\mathbb{C}e \oplus \mathbb{C}h$, vì $[f, e] = -h$ không nằm trong $\mathbb{C}e$. Vậy $\mathbb{C}e$ không phải là một đại số con Cartan.
3. Cho $L$ là [[heisenberg-lie-algebra|đại số Heisenberg]] với $[p, q] = z$ và $z$ nằm trong tâm. $L$ lũy linh và bằng chuẩn hóa tử của chính nó, nên $L$ là một đại số con Cartan của chính nó. Nó không có đại số con Cartan nào khác. Cho $K \neq L$ là một đại số con. Nếu $z \notin K$, thì $[z, K] = 0$ chỉ ra rằng $z \in N_L(K)$. Nếu $z \in K$, thì $[L, K] \subseteq \mathbb{C}z \subseteq K$ và $N_L(K) = L$. Trong cả hai trường hợp $N_L(K) \neq K$.
:::

Ví dụ thứ ba cho thấy rằng nói chung một đại số con Cartan không nhất thiết abel. Trong một đại số nửa đơn mọi đại số con Cartan là một đại số con xuyến tối đại. Đây là một trong các hệ quả của định lý tiếp theo.

## Cách chọn $H$

Hai đại số con xuyến tối đại của $L$ có thể khác nhau. Trong $\mathfrak{sl}_2$ cả hai đường thẳng $\mathbb{C}h$ và $\mathbb{C}(e + f)$ đều tối đại. Cách chọn có ảnh hưởng đến những gì tiếp theo không? Câu trả lời là một định lý của Chevalley. Ta phát biểu nó không có chứng minh. Các tích trong nó là các tự đẳng cấu của $L$: nếu $\operatorname{ad} x$ lũy linh, thì $\exp(\operatorname{ad} x)$ là một tự đẳng cấu của $L$. Thật vậy $D = \operatorname{ad} x$ là một phép suy dẫn, nên $\frac{D^n}{n!}[y, z] = \sum_{i + j = n} [\frac{D^i}{i!}y, \frac{D^j}{j!}z]$. Các tổng theo $n$ là hữu hạn vì $D$ lũy linh, và $\exp(-D)$ là nghịch đảo của $\exp D$.

::: theorem thm:rtsp-conjugacy (Định lý liên hợp của Chevalley, không có chứng minh) {lean="none: Mathlib has no conjugacy theorem for Cartan subalgebras"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $K$ và $K'$ là các đại số con Cartan của $L$. Khi đó có các phần tử ad-lũy linh $x_1, \dots, x_r \in L$ sao cho tự đẳng cấu $g = \exp(\operatorname{ad} x_1) \cdots \exp(\operatorname{ad} x_r)$ thỏa mãn $g(K) = K'$.
:::

Một chứng minh có trong [@humphreys1972, Section 16], phần này xử lý mọi đại số Lie trên một trường đóng đại số có đặc số $0$. Ta dùng hai hệ quả để định hướng, và không chứng minh nào của chương này phụ thuộc vào chúng.

- Mọi đại số con Cartan của $L$ là một đại số con xuyến tối đại, vì có một $g$ đưa nó đến một đại số con xuyến tối đại. Vậy số chiều của nó chỉ phụ thuộc vào $L$. Số này được gọi là hạng[hạng của đại số Lie nửa đơn]{.idx} của $L$.
- Các hàm mà ta tìm được từ $K$ và từ $K'$ tương ứng với nhau dưới ánh xạ tuyến tính $\lambda \mapsto \lambda \circ g^{-1}$ từ $K^*$ đến $(K')^*$.

Với $\mathfrak{sl}_n$ cả hai sự kiện có một chứng minh bằng đại số tuyến tính (@exr:rtsp-sln-conjugate).

::: check chk:rtsp-cartan
1. Những bước nào của chứng minh của @thm:rtsp-centralizer không còn đúng cho đường thẳng $H$ của $\operatorname{diag}(1, 1, -2)$ trong $\mathfrak{sl}_3$?
2. Cho $L$ có cơ sở $x, y$ với $[x, y] = y$. $\mathbb{C}x$ có là một đại số con Cartan không? $\mathbb{C}y$ có không?
3. Tìm $t_\alpha$ cho $\alpha = \varepsilon_2 - \varepsilon_3$ trong $\mathfrak{sl}_3$, và tính $\alpha(t_\alpha)$.
:::

---
title: "Phân tích không gian nghiệm"
source: content/A9-lie-algebras/06-root-space-decomposition/05-rtsp-decomposition.md
source_hash: "26f967da"
translator: agent
reviewed_by: ""
---

Từ đây đến cuối chương, $H$ là một đại số con xuyến tối đại cố định của đại số nửa đơn $L$. Mọi nghiệm đều là nghiệm đối với $H$ này.

## Nghiệm

::: definition def:rtsp-root (Nghiệm)
Một **nghiệm của đại số Lie** $L$ đối với $H$ là một trọng khác không của môđun phụ hợp đối với $H$. Vậy $\alpha \in H^*$ là một nghiệm khi và chỉ khi $\alpha \neq 0$ và $L_\alpha \neq 0$. Tập mọi nghiệm là $\Phi$.
:::

::: lean def:rtsp-root
:::

::: definition def:rtsp-root-space (Không gian nghiệm)
Với $\alpha \in \Phi$ không gian trọng $L_\alpha = \{x \in L : [h, x] = \alpha(h)x \text{ với mọi } h \in H\}$ là **không gian nghiệm** của $\alpha$. Các phần tử khác không của nó là các vectơ nghiệm của $\alpha$.
:::

::: lean def:rtsp-root-space
:::

Hàm $0$ là một trọng của môđun phụ hợp, nhưng nó không phải là một nghiệm. Không gian trọng của nó có một vai trò khác: nó là $H$.

::: proposition prop:rtsp-decomposition (Phân tích)
Cho $H$ là một đại số con xuyến tối đại của đại số Lie nửa đơn $L$ trên $\mathbb{C}$, và cho $\Phi$ là tập các nghiệm. Khi đó $\Phi$ hữu hạn, và
$$ L = H \oplus \bigoplus_{\alpha \in \Phi} L_\alpha . $$ {#eq:rtsp-decomposition}
Đây là **phân tích không gian nghiệm** của $L$. Các hạng tử thỏa mãn:

1. $[H, H] = 0$, và $[h, x] = \alpha(h)x$ với $h \in H$ và $x \in L_\alpha$;
2. $[L_\alpha, L_\beta] \subseteq L_{\alpha + \beta}$ với $\alpha, \beta \in \Phi$. Vậy móc này nằm trong $H$ khi $\beta = -\alpha$, và nó bằng $0$ khi $\alpha + \beta$ không là nghiệm và cũng không là $0$;
3. $\kappa(H, L_\alpha) = 0$, và $\kappa(L_\alpha, L_\beta) = 0$ khi $\alpha + \beta \neq 0$.
:::

::: proof
Theo @prop:rtsp-weight-decomposition, $L$ là tổng trực tiếp của hữu hạn không gian trọng của môđun phụ hợp. Các trọng khác không là các nghiệm, và $L_0 = C_L(H) = H$ theo @thm:rtsp-centralizer. Phần 1 là @prop:rtsp-toral-abelian và định nghĩa của $L_\alpha$. Phần 2 là @prop:rtsp-additive với $L_0 = H$, trong đó $L_{\alpha + \beta} = 0$ khi $\alpha + \beta$ không phải là một trọng. Phần 3 là @prop:rtsp-orthogonality.
:::

::: lean prop:rtsp-decomposition
:::

::: example ex:rtsp-sln-roots (Các nghiệm của $\mathfrak{sl}_n$)
Cho $n \geq 2$, và cho $H$ là không gian các ma trận đường chéo có vết $0$ trong $\mathfrak{sl}_n$. Nó là đại số con xuyến, vì theo @eq:lalg-matrix-units mỗi $\operatorname{ad} h$ là đường chéo trong cơ sở gồm các $E_{ij}$ có $i \neq j$ và một cơ sở của $H$. Một ma trận giao hoán với cả $H$ là đường chéo, nên $H$ tối đại. Các nghiệm là
$$ \Phi = \{\varepsilon_i - \varepsilon_j : 1 \leq i, j \leq n,\ i \neq j\}, \qquad L_{\varepsilon_i - \varepsilon_j} = \mathbb{C}E_{ij} . $$
Các hàm này khác nhau trên $H$. Với $n = 2$ có hai hàm. Với $n \geq 3$ ta có thể chọn các phần tử của $h$ với $h_1 + \dots + h_n = 0$ sao cho mọi hiệu $h_i - h_j$ khác nhau. Phép đếm là $n^2 - 1 = (n - 1) + n(n - 1)$.
:::

## Dạng Killing theo khối

Chọn một cơ sở của $L$ từ một cơ sở của $H$ và các cơ sở của các không gian nghiệm, với $\alpha$ đứng cạnh $-\alpha$. Theo phần 3 của mệnh đề, ma trận của $\kappa$ có các khối dọc theo đường chéo: một khối cho $H$, và một khối cho mỗi cặp $\pm\alpha$. Trong khối của một cặp, các phần tử của $L_\alpha$ với chính nó bằng $0$. @fig:rtsp-orthogonality cho thấy $\mathfrak{sl}_3$, ở đó $\kappa(x, y) = 6\operatorname{tr}(xy)$. Trên cơ sở $E_{11} - E_{22}$, $E_{22} - E_{33}$ của $H$ khối là
$$ \begin{bmatrix} 12 & -6 \\ -6 & 12 \end{bmatrix} . $$ {#eq:rtsp-sl3-gram}

::: figure fig:rtsp-orthogonality {fig=a9-rtsp-orthogonality width=0.65}
Ma trận của $\kappa = 6\operatorname{tr}(xy)$ trên $\mathfrak{sl}_3$ trong cơ sở gồm hai ma trận đường chéo và sáu $E_{ij}$, xếp thành các cặp đối nhau. Mọi phần tử nằm ngoài bốn khối có cỡ $2$ bằng $0$.
:::

Trên $H$ các nghiệm cho dạng Killing một cách trực tiếp.

::: proposition prop:rtsp-form-sum (Dạng Killing trên $H$)
Với $h, h' \in H$,
$$ \kappa(h, h') = \sum_{\alpha \in \Phi} \dim(L_\alpha)\,\alpha(h)\alpha(h') . $$ {#eq:rtsp-form-sum}
:::

::: proof
Toán tử $\operatorname{ad} h \operatorname{ad} h'$ bằng $0$ trên $H$ và nhân $L_\alpha$ với $\alpha(h)\alpha(h')$. Vết của nó là tổng ở vế phải.
:::

::: lean prop:rtsp-form-sum
:::

::: example ex:rtsp-form-sum (Một phép kiểm tra trong $\mathfrak{sl}_3$)
Cho $h = E_{11} - E_{22} = \operatorname{diag}(1, -1, 0)$. Sáu nghiệm có các giá trị $\pm2$, $\pm1$, $\pm1$ tại $h$. Tổng các bình phương là $8 + 2 + 2 = 12$, và đây là phần tử đầu tiên của @eq:rtsp-sl3-gram. Với $h' = \operatorname{diag}(0, 1, -1)$ các nghiệm $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2 - \varepsilon_3$, $\varepsilon_1 - \varepsilon_3$ có các giá trị $-1, 2, 1$. Vậy $\kappa(h, h') = 2(2 \cdot (-1) + (-1) \cdot 2 + 1 \cdot 1) = -6$.
:::

## Những gì phân tích chưa nói

Trong $\mathfrak{sl}_3$ mọi không gian nghiệm là một đường thẳng, và $[L_\alpha, L_\beta]$ là cả $L_{\alpha + \beta}$ khi đây là một không gian nghiệm. Mệnh đề không cho sự kiện nào trong hai sự kiện này. Nó không loại trừ rằng $2\alpha$ là một nghiệm cùng với $\alpha$. Để có các sự kiện này ta cần thêm một công cụ, một bản sao của $\mathfrak{sl}_2$ cho mỗi nghiệm.

::: check chk:rtsp-decomposition
1. Cho $\alpha$ là một nghiệm, và cho $x \in L_\alpha$. $\kappa(x, x)$ là gì? $\kappa$ có thể bằng $0$ trên cả $L_\alpha \oplus L_{-\alpha}$ không?
2. Viết $x = E_{12} + 2E_{21} + \operatorname{diag}(1, 1, -2)$ trong $\mathfrak{sl}_3$ thành một tổng theo phân tích không gian nghiệm, và tính $\kappa(x, x)$ từ đó.
3. $L$ có số chiều $14$, và $H$ có số chiều $2$. Tổng các số chiều của các không gian nghiệm là bao nhiêu? Vì sao số các nghiệm phải chẵn?
:::

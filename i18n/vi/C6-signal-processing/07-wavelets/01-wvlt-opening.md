---
title: "Trung bình và hiệu"
source: content/C6-signal-processing/07-wavelets/01-wvlt-opening.md
source_hash: "3bf339bc"
translator: agent
reviewed_by: ""
---

Lấy tín hiệu khối $x = (3, 5, 4, 8, 13, 11, 7, 5)$. Trung bình của các cặp là $(4, 6, 12, 6)$, và các nửa hiệu, trái trừ phải, là $(-1, -2, 1, 1)$. Mỗi cặp được lấy lại bằng trung bình cộng và trừ nửa hiệu: $3 = 4 - 1$ và $5 = 4 + 1$. Hai bước tiếp theo cho

| Trung bình | Nửa hiệu |
| --- | --- |
| $(4, 6, 12, 6)$ | $(-1, -2, 1, 1)$ |
| $(5, 9)$ | $(-1, 3)$ |
| $(7)$ | $(-2)$ |

Tám số $7$, $-2$, $-1$, $3$, $-1$, $-2$, $1$, $1$ chứa toàn bộ tín hiệu. Số đầu tiên là trung bình của nó.

Năng lượng của $x$ là $478$, nhưng tổng bình phương của tám số là $70$. Với một thừa số khác, mỗi bước giữ nguyên năng lượng.

::: proposition prop:wvlt-haar-step (Một bước lấy trung bình và hiệu)
Với $x \in \ell^2(\mathbb{Z})$, cho
$$ a[k] = \frac{x[2k] + x[2k + 1]}{\sqrt2} , \qquad d[k] = \frac{x[2k] - x[2k + 1]}{\sqrt2} . $$ {#eq:wvlt-haar-step}
Khi đó $\lVert a \rVert^2 + \lVert d \rVert^2 = \lVert x \rVert^2$, và
$$ x[2k] = \frac{a[k] + d[k]}{\sqrt2} , \qquad x[2k + 1] = \frac{a[k] - d[k]}{\sqrt2} . $$ {#eq:wvlt-haar-back}
Ánh xạ $x \mapsto (a, d)$ là một ánh xạ unita từ $\ell^2(\mathbb{Z})$ lên $\ell^2(\mathbb{Z}) \times \ell^2(\mathbb{Z})$.
:::

::: lean prop:wvlt-haar-step
:::

Ma trận $\frac{1}{\sqrt2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ tác động lên mỗi cặp, và nó trực giao. Các chi tiết là nội dung của @exr:wvlt-haar-step.

::: example ex:wvlt-haar (Năng lượng của tín hiệu khối)
Sau $s$ bước với thừa số $\frac{1}{\sqrt2}$, các trung bình mang thừa số $2^{s/2}$, và các nửa hiệu cũng vậy. Do đó biến đổi của $x$ là
$$ \sqrt8 \cdot 7 , \quad \sqrt8 \cdot (-2) , \quad 2 \cdot (-1, 3) , \quad \sqrt2 \cdot (-1, -2, 1, 1) . $$
Các năng lượng là $392$, $32$, $40$ và $14$, và tổng của chúng là $478 = \lVert x \rVert^2$. Trung bình giữ $82$ phần trăm năng lượng. Nếu ta giữ trung bình cùng hai hiệu $\sqrt8 \cdot (-2)$ và $2 \cdot 3$ thì năng lượng của sai số là $4 + 14 = 18$, chưa đến $4$ phần trăm.
:::

## Các hàm Haar

Trên đường thẳng, trung bình trên một khoảng là tích trong với một hàm bậc thang, và nửa hiệu là tích trong với một hàm nhận các giá trị $1$ và $-1$.

::: definition def:wvlt-haar (Sóng con Haar)
Cho $\varphi = \mathbf{1}_{[0, 1)}$. **Sóng con Haar** là $\psi = \mathbf{1}_{[0, 1/2)} - \mathbf{1}_{[1/2, 1)}$. Các hàm Haar là các hàm $\psi_{j, k}(x) = 2^{j/2} \psi(2^j x - k)$ với $j, k \in \mathbb{Z}$.
:::

::: lean def:wvlt-haar
:::

Hàm $\psi_{j, k}$ sống trên khoảng nhị phân $[k 2^{-j}, (k + 1) 2^{-j})$. Trên hai nửa của khoảng này nó có các giá trị $2^{j/2}$ và $-2^{j/2}$. N7 đã dùng các hàm Haar với $j \ge 0$ trên $[0, 1]$, cùng với hằng số $1$. Trên cả đường thẳng thì không cần hằng số này.

*Các hàm Haar là một cơ sở trực chuẩn của $L^2(\mathbb{R})$.* Chúng trực chuẩn vì lý do đã nêu ở N7: hai hàm bất kỳ hoặc có giá rời nhau, hoặc một hàm là hằng trên giá của hàm kia. Bây giờ cho $f$ bằng không ở ngoài $[-2^J, 2^J)$. Theo @prop:hilb-haar-complete, đưa về tỉ lệ của mỗi nửa của khoảng này, $f$ là tổng của một chuỗi các hàm Haar và của một hàm $c \, \mathbf{1}_{[0, 2^J)} + c' \, \mathbf{1}_{[-2^J, 0)}$, với $c$ và $c'$ là hai giá trị trung bình. Giá trị trung bình trên $[0, 2^{J + i})$ là $2^{-i} c$, nên các hàm Haar ở những tỉ lệ thô hơn biến $c \, \mathbf{1}_{[0, 2^J)}$ thành $2^{-i} c \, \mathbf{1}_{[0, 2^{J + i})}$. Chuẩn của phần còn lại này là $2^{-i/2} \cdot |c| \, 2^{J/2}$, và nó tiến đến $0$. Ở bên trái cũng vậy. Các hàm $f$ như thế trù mật trong $L^2(\mathbb{R})$, nên hệ là đầy đủ.

::: remark rem:wvlt-integral
Mỗi $\psi_{j, k}$ có tích phân $0$, còn $f$ thì không nhất thiết. Điều này không mâu thuẫn, vì chuỗi hội tụ trong $L^2$ chứ không phải trong $L^1$. Phần còn lại $2^{-i} c \, \mathbf{1}_{[0, 2^{J + i})}$ trở nên thấp và dài. Chuẩn của nó trong $L^2$ tiến đến $0$, còn tích phân của nó không đổi.
:::

::: example ex:wvlt-jump-third (Một bước nhảy)
Cho $f = \mathbf{1}_{[1/3, 1)}$ trên $[0, 1)$. Một hệ số $\langle \psi_{j, k}, f \rangle$ chỉ khác không khi bước nhảy nằm bên trong khoảng của $\psi_{j, k}$. Vậy mỗi tỉ lệ $j \ge 0$ có một hệ số khác không. Khoảng cách từ $\frac13$ đến bội gần nhất của $2^{-j}$ là $\frac13 2^{-j}$, với mọi $j \ge 0$, nên
$$ |\langle \psi_{j, k}, f \rangle| = 2^{j/2} \cdot \tfrac13 \, 2^{-j} = \tfrac13 \, 2^{-j/2} . $$ {#eq:wvlt-jump-third}
Các bình phương có tổng $\frac19 (1 + \frac12 + \frac14 + \dots) = \frac29$. Cùng với bình phương $\frac49$ của trung bình, ta được $\frac23 = \lVert f \rVert^2$.
:::

::: check chk:wvlt-opening
1. Trung bình cuối cùng của một bản ghi là $7$. Tổng của $8$ mẫu của nó là bao nhiêu?
2. Một bản ghi gồm $2^J$ mẫu là hằng trừ tại một bước nhảy. Số hiệu khác không lớn nhất có thể là bao nhiêu?
3. Những hệ số $\langle \psi_{j, k}, f \rangle$ nào của $f = \mathbf{1}_{[0, 1)}$ khác không, và tổng bình phương của chúng là bao nhiêu?
:::

---
title: "Các hạt nhân đã đi đâu?"
source: content/A10-homological-algebra/11-triangulated-categories/01-tria-opening.md
source_hash: "87a4327d"
translator: agent
reviewed_by: ""
---

## Một đơn cấu không còn là đơn cấu

Phạm trù đồng luân $\mathsf{K}(\mathcal{A})$ có cùng các vật như $\mathsf{Ch}(\mathcal{A})$, nhưng trong nó các cấu xạ đồng luân là bằng nhau. Trong các khái niệm hạt nhân, đối hạt nhân và tính khớp, khái niệm nào còn lại?

::: example ex:tria-opening (Phép nhân với 2)
Đọc $2\colon \mathbb{Z} \to \mathbb{Z}$ như một cấu xạ của các phức ở bậc $0$. Nón $P$ của nó là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $-1$ và $0$. Phép chiếu $\pi\colon P \to \mathbb{Z}[1]$ là ánh xạ đồng nhất ở bậc $-1$.

Một đồng luân từ $0$ đến một cấu xạ $f\colon P \to \mathbb{Z}[1]$ là một số nguyên $s\colon P^0 \to \mathbb{Z}$, và nó nói rằng $f^{-1} = 2s$. Vậy $\pi$ không đồng luân với $0$, vì $1 = 2s$ không có nghiệm. Nhưng $2\pi$ đồng luân với $0$, với $s = 1$. Trong $\mathsf{K}(\mathsf{Ab})$, ta có
$$ \pi \neq 0, \qquad 2[1] \circ \pi = 0 . $$
Vậy $2[1]$ không là đơn cấu trong $\mathsf{K}(\mathsf{Ab})$, và $2\colon \mathbb{Z} \to \mathbb{Z}$ cũng không.
:::

@fig:tria-opening cho thấy hai cấu xạ và đồng luân.

Tương tự, $\mathbb{Z} \to \mathbb{Z}/2$ không là toàn cấu trong $\mathsf{K}(\mathsf{Ab})$. Mục tiếp theo chỉ ra rằng mọi đơn cấu trong $\mathsf{K}(\mathcal{A})$ là phép nhúng của một hạng tử trực tiếp. Vậy một cấu xạ chỉ có hạt nhân ở đó nếu hạt nhân chẻ ra, và @exr:tria-semisimple chỉ ra rằng $\mathsf{K}(\mathsf{Ab})$ không là một phạm trù abel.

## Điều còn lại

Nón là một vật thay thế cho đối hạt nhân. Theo @eq:lexh-hom-into, một cấu xạ $g\colon B \to W$ với $gf = 0$ trong $\mathsf{K}(\mathcal{A})$ mở rộng được lên $\operatorname{cone}(f)$. Mở rộng này không duy nhất, vì nó phụ thuộc vào đồng luân từ $gf$ đến $0$. Sau một phép dịch chuyển, nón cũng là một vật thay thế cho hạt nhân: một cấu xạ $e\colon W \to A$ với $fe = 0$ phân tích qua $\operatorname{cone}(f)[-1] \to A$.

Vậy chúng ta không còn các dãy khớp ngắn, nhưng chúng ta có các tam giác $A \to B \to \operatorname{cone}(f) \to A[1]$. Chúng xoay được (@thm:lexh-rotation), và các hàm tử $\operatorname{Hom}(W, -)$ tạo ra các dãy khớp dài từ chúng (@cor:lexh-hom-sequence). Verdier lấy các tính chất như vậy làm tiên đề [@verdier1996]. Trong nhiều chứng minh, một phạm trù với các tiên đề này có thể thay cho một phạm trù abel.

::: check chk:tria-opening
1. Cho $k$ là một trường. Một đơn cấu $f\colon V \to W$ của các không gian vectơ, đọc như các phức ở bậc $0$, có là đơn cấu trong $\mathsf{K}(\mathsf{Vect}_k)$ không?
2. Chỉ ra rằng $\mathbb{Z} \to \mathbb{Z}/2$ không là toàn cấu trong $\mathsf{K}(\mathsf{Ab})$. (Gợi ý: tìm một cấu xạ từ $\mathbb{Z}/2$ đến một phức có hai số hạng.)
3. Với các số nguyên $n$ nào ta có $n\pi = 0$ trong $\mathsf{K}(\mathsf{Ab})$?
:::

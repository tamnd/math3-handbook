---
title: "Bài tập"
source: content/A10-homological-algebra/11-triangulated-categories/exercises.md
source_hash: "40ed1658"
translator: agent
reviewed_by: ""
---

::: exercise exr:tria-rotate {level=1}
Xoay một tam giác phân biệt $(u, v, w)$ năm lần sang phải bằng TR2. Viết tam giác thu được với mọi dấu.
:::

::: exercise exr:tria-iso {level=1}
Cho $u\colon X \to Y$ là một đẳng cấu. Chỉ ra rằng $X \xrightarrow{u} Y \to 0 \to X[1]$ là phân biệt.
:::

::: exercise exr:tria-k0-shift {level=1}
Chỉ ra trong $K_0(\mathcal{T})$ rằng $[X[n]] = (-1)^n[X]$ và $[X \oplus Y] = [X] + [Y]$. Chỉ ra rằng mỗi phần tử của $K_0(\mathcal{T})$ là $[X]$ với một vật $X$ nào đó.
:::

::: exercise exr:tria-sum {level=1}
Chỉ ra rằng tổng trực tiếp của hai tam giác phân biệt là phân biệt. Vật thứ ba của $0\colon X' \to X$ là gì?
:::

::: exercise exr:tria-composites {level=2}
Chứng minh @prop:tria-composites. (Gợi ý: so sánh với tam giác của $1_X$.)
:::

::: exercise exr:tria-mono-splits {level=2}
Chứng minh @prop:tria-mono-splits.
:::

::: exercise exr:tria-two-of-three {level=2}
Cho $(a, b, c)$ là một cấu xạ của các tam giác phân biệt. Chỉ ra rằng nếu hai trong ba cấu xạ là đẳng cấu, thì cấu xạ còn lại cũng vậy. Một bộ ba các đẳng cấu $X \cong X'$, $Y \cong Y'$, $Z \cong Z'$ có đủ để hai tam giác phân biệt đẳng cấu với nhau không?
:::

::: exercise exr:tria-split {level=2}
Cho $(u, v, 0)$ là phân biệt. Chỉ ra rằng nó đẳng cấu với $X \to X \oplus Z \to Z \xrightarrow{0} X[1]$ với phép nhúng và phép chiếu.
:::

::: exercise exr:tria-graded {level=2}
Cho $\mathcal{T}$ là phạm trù các không gian vectơ $\mathbb{Z}$-phân bậc với $V[1]^i = V^{i+1}$. Chỉ ra rằng các tam giác khớp tại mọi vị trí làm cho $\mathcal{T}$ thành một phạm trù tam giác, và rằng $\mathcal{T}$ tương đương với $\mathsf{K}(\mathsf{Vect}_k)$.
:::

::: exercise exr:tria-kernel {level=2}
Cho $H$ là một hàm tử đồng điều trên $\mathcal{T}$. Chỉ ra rằng các vật $X$ với $H(X[n]) = 0$ với mọi $n$ lập thành một phạm trù con dày. Khi nào một cấu xạ nằm trong $S_{\mathcal{N}}$?
:::

::: exercise exr:tria-semisimple {level=3}
Cho $\mathcal{T}$ vừa là tam giác vừa là abel. Chỉ ra rằng mọi dãy khớp ngắn trong $\mathcal{T}$ chẻ ra. Suy ra rằng $\mathsf{K}(\mathsf{Ab})$ không là phạm trù abel.
:::

::: exercise exr:tria-cone-not-functor {level=3}
Chứng minh @prop:tria-cone-not-functor. (Gợi ý: với một tam giác $(u, v, w)$ và $C = C(u)$, các hình vuông từ $C[-1] \to 0$ đến $u$ và từ $u$ đến $0 \to C$ cho hai tự đồng cấu $c$ và $e$ của $C$ với $wc = w$, $ev = v$ và $ec = 0$.)
:::

::: exercise exr:tria-nine {level=3}
Cho $bu = u'a$ là một hình vuông giao hoán trong $\mathcal{T}$. Chỉ ra rằng nó là góc của một biểu đồ có ba hàng và ba cột là các tam giác phân biệt, trong đó mọi hình vuông giao hoán, trừ hình vuông cuối cùng, vốn giao hoán sai khác dấu $-1$. (Gợi ý: dùng ba hình bát diện trên $bu = u'a$.)
:::

::: exercise exr:tria-idempotent {level=3}
Cho $\mathcal{T}$ có các đối tích đếm được, và cho $e\colon X \to X$ thỏa $e^2 = e$. Chỉ ra rằng $X \cong X_1 \oplus X_2$ sao cho $e$ là phép chiếu lên $X_1$. (Gợi ý: lấy các ống lồng của $e$ và của $1 - e$.)
:::

::: exercise exr:tria-no-model {level=4 source=muroschwedestrickland2007}
Cho $\mathcal{T}$ là phạm trù các môđun tự do hữu hạn sinh trên $\mathbb{Z}/4$ với $X[1] = X$. Bài báo được trích dẫn chỉ ra rằng $\mathcal{T}$ có đúng một cấu trúc tam giác trong đó $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ là phân biệt. Kiểm tra TR2 cho tam giác này. Chỉ ra rằng trong mọi phạm trù $\mathsf{K}(\mathcal{A})$, cấu xạ $2$ là $0$ trên nón của $2\colon X \to X$. Suy ra rằng $\mathcal{T}$ không tương đương với một phạm trù con tam giác của một phạm trù $\mathsf{K}(\mathcal{A})$.
:::

::: exercise exr:tria-k-theory {level=4 source=schlichting2002}
Nhóm $K_0$ chỉ phụ thuộc vào phạm trù tam giác. Bài báo được trích dẫn bàn về câu hỏi điều này có đúng với các nhóm bậc cao của K-lý thuyết hay không. Với $R = \mathbb{Z}/p^2$ và $R = \mathbb{F}_p[x]/(x^2)$, cho $\mathcal{T}_R$ có các $R$-môđun hữu hạn sinh làm vật, và có các ánh xạ $R$-tuyến tính modulo các ánh xạ phân tích qua một môđun tự do làm cấu xạ. Chỉ ra rằng cả hai phạm trù $\mathcal{T}_R$ tương đương với phạm trù các không gian vectơ hữu hạn chiều trên $\mathbb{F}_p$. $\mathcal{T}_R$ quên các bất biến nào của $R$?
:::

::: exercise exr:tria-search {level=2 compute=true}
Lấy các phức ngẫu nhiên của các không gian vectơ trên $\mathbb{F}_2$ ở các bậc $0$ và $1$ với các số hạng có số chiều nhiều nhất là $2$, và $u$ và $v$ ngẫu nhiên. Kiểm tra bằng @alg:tria-octahedron rằng $(f, g, h)$ cho một dãy khớp trong đối đồng điều. $h$ khác $0$ trong đối đồng điều thường xuyên đến mức nào?
:::

::: exercise exr:tria-lean {level=1 lean=true}
Chứng minh trong Lean với Mathlib rằng hợp thành của hai cấu xạ đầu tiên của một tam giác phân biệt là $0$. Phát biểu khẳng định cho `Pretriangulated.distinguishedTriangles`.
:::

::: lean exr:tria-lean
:::

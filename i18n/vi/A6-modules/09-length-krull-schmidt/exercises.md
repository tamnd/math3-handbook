---
title: Bài tập
source: content/A6-modules/09-length-krull-schmidt/exercises.md
source_hash: "ca972787"
translator: agent
reviewed_by: ""
---

::: exercise exr:flen-z360 {level=1}
Tìm độ dài của $\mathbb{Z}/360$, các nhân tử hợp thành của nó, và một dãy hợp thành.
:::

::: exercise exr:flen-kx3 {level=1}
Cho $k$ là một trường. Tìm một dãy hợp thành của $k[x]/(x^3)$ như một $k[x]$-môđun, và chứng minh rằng đó là dãy hợp thành duy nhất. Sau đó tìm hai dãy hợp thành của $\mathbb{Q}[x]/(x^3 - x)$.
:::

::: exercise exr:flen-prufer-fg {level=1}
Chứng minh rằng $\mathbb{Z}(p^\infty)$ không hữu hạn sinh. Hãy dùng sự kiện mỗi tập con hữu hạn nằm trong một $H_k$ nào đó.
:::

::: exercise exr:flen-which-finite {level=1}
Trong các $\mathbb{Z}$-môđun $\mathbb{Z}/8 \oplus \mathbb{Z}/9$, $\mathbb{Q}$, $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}/2$ và $\mathbb{Q}/\mathbb{Z}$, môđun nào có độ dài hữu hạn? Cho biết độ dài khi nó hữu hạn.
:::

::: exercise exr:flen-matrix-length {level=2}
Cho $k$ là một trường và $R = M_2(k)$.

1. Chứng minh rằng các ma trận có cột thứ hai bằng $0$ tạo thành một iđêan trái $C_1$, và $C_1$ là môđun đơn.
2. Tìm $\ell({}_R R)$. Với $k = \mathbb{F}_q$, chứng minh rằng $R$ có đúng $q + 1$ dãy hợp thành khi xem như một môđun trái.
:::

::: exercise exr:flen-z8 {level=2}
1. Chứng minh rằng mỗi tự đồng cấu của $\mathbb{Z}/8$ hoặc lũy linh hoặc khả nghịch, và tìm các tự đồng cấu lũy linh.
2. Tìm một tự đồng cấu của $\mathbb{Z}/12$ không lũy linh cũng không khả nghịch, và giải thích sự khác biệt với @cor:flen-nilpotent-or-unit.
:::

::: exercise exr:flen-fitting-matrix {level=2}
Cho $A = \begin{bmatrix} 1 & 1 & 0 \\ -1 & -1 & 0 \\ 0 & 1 & 3 \end{bmatrix}$ trên $\mathbb{Q}$. Tìm hạng của $A$, $A^2$ và $A^3$, số $n$ của @thm:flen-fitting, và các cơ sở của $\ker A^n$ và $A^n(\mathbb{Q}^3)$. Viết ma trận của $A$ trong cơ sở ghép từ hai cơ sở đó.
:::

::: exercise exr:flen-t2-ideals {level=2}
Cho $k$ là một trường và $T_2(k)$ là vành các ma trận tam giác trên cỡ $2 \times 2$.

1. Tìm mọi iđêan trái của $T_2(k)$ có số chiều $1$ trên $k$.
2. Những iđêan nào trong số đó cũng là iđêan phải?
:::

::: exercise exr:flen-local-examples {level=2}
Xác định những vành nào là vành địa phương, và tìm $\mathfrak{m}$ cho các vành đó: $\mathbb{Z}/27$, $\mathbb{Z}/12$, $\mathbb{R}[x]/(x^2 + 1)$, $\mathbb{R}[x]/(x^2 - 1)$, $\mathbb{Q}[[x]]$, và vành $M_2(k)$.
:::

::: exercise exr:flen-length-lattice {level=3}
Cho $N$ và $K$ là các môđun con của một môđun $M$ có độ dài hữu hạn.

1. Theo định lý đẳng cấu thứ hai, $(N + K)/K \cong N/(N \cap K)$. Hãy suy ra
$$ \ell(N + K) + \ell(N \cap K) = \ell(N) + \ell(K) . $$
2. Kiểm tra công thức với $M = \mathbb{Z}/60$, $N = (4)$ và $K = (6)$.
:::

::: exercise exr:flen-noetherian-onto {level=3}
1. Cho $M$ là môđun Noether và $f : M \to M$ là toàn ánh. Chứng minh rằng $f$ là đơn ánh. Hãy dùng dây chuyền $\ker f^k$.
2. Cho $M$ là môđun Artin và $f : M \to M$ là đơn ánh. Chứng minh rằng $f$ là toàn ánh. Hãy dùng dây chuyền $f^k(M)$.
3. Cho các ví dụ chứng tỏ rằng không thể đổi chỗ hai giả thiết cho nhau.
:::

::: exercise exr:flen-cancel {level=3}
Cho $M$, $N$ và $N'$ có độ dài hữu hạn, với $M \oplus N \cong M \oplus N'$. Dùng @thm:flen-krull-schmidt để chứng minh rằng $N \cong N'$. Chứng minh rằng luật giản ước không đúng với các $\mathbb{Z}$-môđun $M = \mathbb{Z}^{(\mathbb{N})}$, tổng trực tiếp của một số đếm được bản sao của $\mathbb{Z}$, $N = \mathbb{Z}$ và $N' = 0$.
:::

::: exercise exr:flen-local-one-minus {level=3}
Cho $R \neq 0$ là một vành.

1. Chứng minh rằng $R$ là vành địa phương khi và chỉ khi, với mỗi $x \in R$, $x$ hoặc $1 - x$ là phần tử khả nghịch.
2. Chứng minh rằng $R$ là vành địa phương khi và chỉ khi $R$ có đúng một iđêan trái tối đại.
:::

::: exercise exr:flen-length-two {level=3}
Cho $p$ là một số nguyên tố. Tìm, sai khác một đẳng cấu, mọi $\mathbb{Z}$-môđun có độ dài $2$ mà cả hai nhân tử hợp thành đều là $\mathbb{Z}/p$. Những môđun nào trong số đó không phân tích được? Làm tương tự cho các $k[x]$-môđun có cả hai nhân tử là $k[x]/(x)$.
:::

::: exercise exr:flen-remak1911 {level=4 source=remak1911}
Remak chứng minh rằng các nhân tử không phân tích được của một nhóm hữu hạn, xét như một tích trực tiếp, là duy nhất sai khác một đẳng cấu [@remak1911]. Krull chứng minh điều tương tự cho các nhóm abel có toán tử thỏa các điều kiện dây chuyền, tức là các môđun có độ dài hữu hạn [@krull1925].

1. Chứng minh rằng $\mathbb{Z}/4 \oplus \mathbb{Z}/2$ là tổng trực tiếp của một nhóm con không phân tích được cấp $4$ và một nhóm con cấp $2$ theo đúng bốn cách.
2. Chứng minh rằng các hạng tử cấp $2$ trong phần 1 không phải đều là cùng một nhóm con, nhưng đều đẳng cấu với nhau.
3. Suy ra định lý Remak cho các nhóm abel hữu hạn từ @thm:flen-krull-schmidt.
:::

::: exercise exr:flen-lam2001 {level=4 source=lam2001}
Lam chỉ ra rằng lập luận trao đổi cần các vành tự đồng cấu địa phương [@lam2001]. Cho $R$ là một miền nguyên giao hoán với trường các thương $F$, và $I \neq 0$ là một iđêan.

1. Chứng minh rằng mỗi ánh xạ $R$-tuyến tính $f : I \to I$ là phép nhân với một phần tử $q \in F$, với $qI \subseteq I$. Suy ra rằng $\operatorname{End}_R(I) \cong R$ khi $I$ là iđêan chính.
2. Chứng minh rằng $\operatorname{End}_R(I)$ không phải vành địa phương khi $R = \mathbb{Z}$ và $I = 6\mathbb{Z}$, và khi $R = \mathbb{Z}[\sqrt{-5}]$ và $I = (2, 1 + \sqrt{-5})$.
3. Cho $M = \mathbb{Z} \oplus \mathbb{Z} = M_1 \oplus M'$ với $M_1 = \mathbb{Z} \oplus 0$ và $M' = 0 \oplus \mathbb{Z}$. Ngoài ra $M = N_1 \oplus N_2$ với $N_1 = \mathbb{Z}(2, 1)$ và $N_2 = \mathbb{Z}(3, 2)$. Chứng minh rằng cả $N_1 \oplus M'$ lẫn $N_2 \oplus M'$ đều không bằng $M$, nên kết luận của @lem:flen-exchange không đúng.
:::

::: exercise exr:flen-compute {level=2 compute=true}
Dùng `Factors` và `PolyLength` của `examples/A6/length`, hoặc một chương trình của riêng bạn theo @alg:flen-length.

1. Liệt kê các nhóm abel cấp $n \leq 200$ theo các nhân tử bất biến của chúng, cùng với độ dài và các nhân tử hợp thành của mỗi nhóm.
2. Kiểm tra rằng độ dài và các nhân tử chỉ phụ thuộc vào $n$. Số $n \leq 200$ nào có nhiều nhóm nhất?
3. Tìm $\ell(\mathbb{F}_2[x]/(x^{15} - 1))$ và $\ell(\mathbb{F}_3[x]/(x^{8} - 1))$.
:::

::: exercise exr:flen-lean {level=2 lean=true}
Trong Mathlib, `IsNilpotent x` có nghĩa là $x^n = 0$ với một $n$ nào đó. Chứng minh rằng $2$ lũy linh trong $\mathbb{Z}/8$. Hãy đưa ra số mũ, và để `decide` kiểm tra lũy thừa.

```lean
example : IsNilpotent (2 : ZMod 8) := by
  sorry
```
:::

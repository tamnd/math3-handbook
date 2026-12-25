---
title: "Bài tập"
source: content/A10-homological-algebra/09-double-filtered/exercises.md
source_hash: "982b7650"
translator: agent
reviewed_by: ""
---

::: exercise exr:dbcx-subcomplex {level=1}
Cho $B$ là một phức con của $C$, với $F^0C = C$, $F^1C = B$ và $F^2C = 0$. Viết $E_1$, $d_1$ và $E_2$. Bạn được dãy khớp dài nào?
:::

::: exercise exr:dbcx-square {level=1}
Cho $C$ có số hạng $k$ tại $(0, 0)$, $(1, 0)$, $(0, 1)$ và $(1, 1)$. Ánh xạ $d_I$ trên hàng $0$ là một đẳng cấu, và mọi ánh xạ khác là $0$. Tìm cả hai trang thứ hai.
:::

::: exercise exr:dbcx-one-row {level=1}
Cho $C$ là một phức kép với $C^{p,q} = 0$ với $q \neq 0$. Từ trang nào trở đi mỗi dãy trong hai dãy của nó bằng giới hạn của dãy đó?
:::

::: exercise exr:dbcx-brutal {level=1}
Cho $F^pC^n = C^n$ với $n \geq p$ và $F^pC^n = 0$ với $n < p$. Tìm $E_1$ và $E_2$.
:::

::: exercise exr:dbcx-snake {level=2}
Chứng minh bổ đề con rắn (@thm:chcx-snake) bằng hai dãy của một phức kép có hai hàng. Vi phân nào là nghịch đảo của cấu xạ nối?
:::

::: exercise exr:dbcx-truncation {level=2}
Cho $F^pC = \tau^{\leq -p}C$, với các phép cắt cụt của @def:chcx-truncation. Chỉ ra rằng đây là một bộ lọc, tìm $E_1$, và chỉ ra rằng mọi $d_r$ với $r \geq 1$ là $0$.
:::

::: exercise exr:dbcx-first-differential {level=2}
Chứng minh @prop:dbcx-first-differential.
:::

::: exercise exr:dbcx-resolution-each {level=2}
(a) Chứng minh @prop:dbcx-resolution-each. (b) Cho $C^{p,q} = \mathbb{Z}/4$ với mọi $p$ và mọi $q \leq 0$, với $d_I = d_{II} = 2$. Chỉ ra rằng phần 2 sai với $C$ này.
:::

::: exercise exr:dbcx-tor-z4 {level=2}
Tính $\operatorname{Tor}_n^{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2)$ với mọi $n$ từ @eq:dbcx-quotient-tor, các nhóm trên $\mathbb{Z}$, và $\operatorname{Tor}_1^{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$.
:::

::: exercise exr:dbcx-page-one {level=2}
Cho $f\colon C \to C'$ là một cấu xạ của các phức với các bộ lọc bị chặn, và là một đẳng cấu trên $E_1$. Chỉ ra rằng $F^pC \to F^pC'$ là một tựa đẳng cấu với mọi $p$. Chỉ ra bằng một ví dụ có hai tầng rằng một đẳng cấu trên $E_2$ là không đủ.
:::

::: exercise exr:dbcx-couple-agrees {level=3}
Chứng minh @prop:dbcx-couple-agrees bằng công thức cho các cặp dẫn xuất trong @prop:spsq-explicit.
:::

::: exercise exr:dbcx-ext-second {level=3}
Cho $R \to S$ là một đồng cấu vành, $A$ là một $R$-môđun trái và $B$ là một $S$-môđun trái. Chứng minh rằng
$$ E_2^{p,q} = \operatorname{Ext}_S^p\big(\operatorname{Tor}_q^R(S, A), B\big) \Rightarrow \operatorname{Ext}_R^{p+q}(A, B) . $$
Nó nói gì nếu $S$ là phẳng như một $R$-môđun phải? So sánh với @thm:dbcx-change-rings.
:::

::: exercise exr:dbcx-power-series {level=3}
Cho $C$ là $k[x] \xrightarrow{1 - x} k[x]$ ở các bậc $0$ và $1$, với $F^pC = x^pC$ với $p \geq 0$ và $F^pC = C$ với $p < 0$. So sánh $E_1$ với $H(C)$. Điều gì xảy ra với $k[[x]]$?
:::

::: exercise exr:dbcx-tensor {level=3}
Cho $C$ và $C'$ là các phức trên một trường với các bộ lọc bị chặn. Cho $C \otimes C'$ bộ lọc bởi $\sum_{i+j=p} F^iC \otimes F^jC'$, và giả sử nó bị chặn. Chỉ ra rằng trang $E_r$ của nó là tích tensor của các trang của $C$ và $C'$, với mọi $r \geq 0$.
:::

::: exercise exr:dbcx-triple {level=4}
*Dự án.* Một phức ba có ba vi phân giao hoán. Định nghĩa phức toàn phần và ba bộ lọc của nó. Biểu diễn mỗi $E_2$ qua các dãy của các phức kép. Ta có thể lấy ba đối đồng điều theo các thứ tự nào, và bạn tìm được bao nhiêu trang khác nhau trong các ví dụ nhỏ trên $\mathbb{F}_2$?
:::

::: exercise exr:dbcx-formal {level=4 source=delignegriffithsmorgansullivan1975}
Cho $A$ là một dg đại số trên một trường. Cho $a$, $b$, $c$ là các đối chu trình với $ab = dx$ và $bc = dy$. *Tích Massey* của các lớp của chúng là lớp của $xc - (-1)^{|a|}ay$, sai khác $[a]H(A) + H(A)[c]$. Chỉ ra rằng nó được định nghĩa tốt, và rằng nó chứa $0$ nếu $A$ được nối với $H(A)$ bằng các tựa đẳng cấu của các dg đại số. Khi đó $A$ được gọi là *hình thức*. Chỉ ra rằng phức $C(\mathfrak{h}, k)$ của đại số Lie Heisenberg không là hình thức. Bài báo được trích dẫn chứng minh rằng các dạng vi phân thực của một đa tạp Kähler compact là hình thức.
:::

::: exercise exr:dbcx-random {level=2 compute=true}
Tạo $100$ phức kép ngẫu nhiên với các hình vuông giao hoán trên $\mathbb{F}_3$. Tính cả hai dãy bằng @alg:dbcx-two và so sánh các giới hạn. Một $d_2$ khác $0$ xuất hiện thường xuyên đến mức nào?
:::

::: exercise exr:dbcx-lean {level=2 lean=true}
Chứng minh trong Lean trường hợp hai hàng khớp: cho $f\colon A \to B$ là một đồng cấu với $fd = df$, trong đó $A$ và $B$ là các nhóm abel với một tự đồng cấu $d$ và $\ker d = \operatorname{im} d$. Khi đó $D(a, b) = (-da, fa + db)$ có cùng tính chất trên $A \times B$.
:::

::: lean exr:dbcx-lean
:::

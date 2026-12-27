---
title: Khi nào hai nhóm là một
source: content/A3-groups/01-symmetries/07-grp-isomorphic.md
source_hash: "35eff82e"
translator: agent
reviewed_by: ""
---

Các số nguyên modulo 4 với phép cộng và các phần tử khả nghịch modulo 5 với phép nhân trông khác nhau. Nhóm thứ nhất dùng $+$, nhóm thứ hai dùng $\times$, và các phần tử của chúng là những số khác nhau. Thế nhưng bảng của chúng có cùng một khuôn mẫu. Mục này làm chính xác ý “cùng một khuôn mẫu”, và đưa ra các phép thử cho biết khi nào hai nhóm không phải là một.

## Đặt lại tên cho một bảng

Liệt kê $\mathbb{Z}/4$ là $0, 1, 2, 3$ và $U(5)$ là $1, 2, 4, 3$. Đây là các lũy thừa $2^0, 2^1, 2^2, 2^3$ modulo 5. Bây giờ đặt lại tên mỗi $k$ trong $\mathbb{Z}/4$ là $2^k \bmod 5$. Tổng $1 + 2 = 3$ trở thành tích $2 \cdot 4 = 8 = 3$, và tổng $3 + 3 = 2$ trở thành $3 \cdot 3 = 9 = 4$. @fig:grp-same-tables kiểm tra cả 16 ô: sau khi đặt lại tên, bảng thứ nhất chính là bảng thứ hai.

::: figure fig:grp-same-tables {fig=a3-grp-same-tables width=0.75}
Bảng của $\mathbb{Z}/4$ với phép cộng và bảng của $U(5)$ với phép nhân, trong đó các phần tử của $U(5)$ được liệt kê là $1, 2, 4, 3$. Mỗi ô có màu ứng với vị trí của giá trị trong ô trong danh sách. Hai bảng có cùng màu ở cùng các ô.
:::

Việc đặt lại tên có hiệu quả vì $2^{a+b} = 2^a 2^b$, và vì $2^4 = 16 = 1$ modulo 5 khiến các số mũ được đếm theo modulo 4. Một cách đặt lại tên kiểu này chính là ý tưởng của định nghĩa tiếp theo.

::: definition def:grp-isomorphism (Đẳng cấu nhóm)
Cho $G$ và $H$ là các nhóm. Một **đẳng cấu** từ $G$ tới $H$ là một song ánh $\varphi \colon G \to H$ thỏa mãn
$$ \varphi(ab) = \varphi(a)\,\varphi(b) \quad \text{với mọi } a, b \in G . $$ {#eq:grp-hom-rule}
Nếu có một đẳng cấu từ $G$ tới $H$ thì hai nhóm đẳng cấu với nhau, ký hiệu $G \cong H$.
:::

::: lean def:grp-isomorphism
:::

Tích $ab$ ở vế trái được lấy trong $G$, và tích ở vế phải được lấy trong $H$. Nếu một nhóm được viết bằng phép $+$ thì quy tắc dùng $+$ ở vế đó: với $\varphi(k) = 2^k$ ở trên, quy tắc là $\varphi(a + b) = \varphi(a)\varphi(b)$. Theo ngôn ngữ bảng, $\varphi$ gửi giá trị ở hàng của $a$ và cột của $b$ tới giá trị ở hàng của $\varphi(a)$ và cột của $\varphi(b)$. Vậy một đẳng cấu là một cách đặt lại tên các phần tử biến [[cayley-table|bảng Cayley]] này thành bảng kia.

Thêm hai ví dụ. Ánh xạ $\mathbb{Z}/2 \to \{1, -1\}$ với $0 \mapsto 1$ và $1 \mapsto -1$ là một đẳng cấu tới nhóm $\{1, -1\}$ với phép nhân: $1 + 1 = 0$ được gửi tới $(-1)(-1) = 1$. Hàm mũ $x \mapsto e^x$ là một song ánh từ $\mathbb{R}$ lên tập các số thực dương, và $e^{a+b} = e^a e^b$. Vậy các số thực với phép cộng và các số thực dương với phép nhân là đẳng cấu với nhau, và hàm lôgarit là đẳng cấu ngược. Trong ba thế kỷ, các bảng lôgarit đã biến tích thành tổng nhờ đẳng cấu này.

## Những gì một đẳng cấu giữ lại

::: proposition prop:grp-isomorphism-basics (Phần tử đơn vị, nghịch đảo và lũy thừa)
Cho $\varphi \colon G \to H$ là một đẳng cấu. Khi đó $\varphi(e_G) = e_H$, $\varphi(g^{-1}) = \varphi(g)^{-1}$ và $\varphi(g^n) = \varphi(g)^n$ với mọi $g$ thuộc $G$ và mọi số nguyên $n$. Ánh xạ ngược $\varphi^{-1} \colon H \to G$ là một đẳng cấu.
:::

::: proof
Từ $e_G e_G = e_G$ ta được $\varphi(e_G)\varphi(e_G) = \varphi(e_G)$, và luật giản ước (@prop:grp-cancellation) cho $\varphi(e_G) = e_H$. Tiếp theo, $\varphi(g)\varphi(g^{-1}) = \varphi(g g^{-1}) = e_H$, nên $\varphi(g^{-1})$ là nghịch đảo của $\varphi(g)$. Với $n \geq 0$, quy tắc lũy thừa suy ra bằng quy nạp từ @eq:grp-hom-rule, và với $n < 0$ ta áp dụng nó cho $g^{-1}$.

Ánh xạ ngược $\varphi^{-1}$ là một song ánh (@thm:bijective-iff-inverse). Lấy $x$ và $y$ thuộc $H$, và đặt $a = \varphi^{-1}(x)$ và $b = \varphi^{-1}(y)$. Khi đó $\varphi(ab) = xy$, nên $\varphi^{-1}(xy) = ab = \varphi^{-1}(x)\varphi^{-1}(y)$.
:::

::: lean prop:grp-isomorphism-basics
:::

Đẳng cấu hành xử giống như đẳng thức. Mỗi nhóm đẳng cấu với chính nó qua ánh xạ đồng nhất. Nếu $G \cong H$ thì $H \cong G$ theo mệnh đề trên. Nếu $\varphi \colon G \to H$ và $\psi \colon H \to K$ là các đẳng cấu thì $\psi \circ \varphi$ là một song ánh (@cor:fun-comp-bijective) và $\psi(\varphi(ab)) = \psi(\varphi(a))\,\psi(\varphi(b))$. Vậy $\cong$ có ba tính chất của một [[equivalence-relation|quan hệ tương đương]] trên một tập nhóm bất kỳ.

::: proposition prop:grp-isomorphism-invariants (Các bất biến của đẳng cấu)
Cho $G \cong H$. Khi đó:

1. $|G| = |H|$;
2. $G$ là abel khi và chỉ khi $H$ là abel;
3. với mỗi $n \geq 1$, $G$ và $H$ có cùng số phần tử cấp $n$.
:::

::: proof
Một đẳng cấu $\varphi$ là một song ánh, điều này cho khẳng định thứ nhất. Nếu $G$ là abel, lấy $x = \varphi(a)$ và $y = \varphi(b)$ thuộc $H$. Khi đó $xy = \varphi(ab) = \varphi(ba) = yx$. Lập luận tương tự với $\varphi^{-1}$ cho chiều ngược lại. Với khẳng định thứ ba, $g^k = e_G$ khi và chỉ khi $\varphi(g)^k = \varphi(g^k) = e_H$, vì $\varphi$ là đơn ánh và gửi $e_G$ tới $e_H$. Vậy $g$ và $\varphi(g)$ có cùng cấp, và $\varphi$ gửi các phần tử cấp $n$ của $G$ lên các phần tử cấp $n$ của $H$.
:::

::: lean prop:grp-isomorphism-invariants
:::

Các bất biến trả lời câu hỏi “các nhóm này có khác nhau không?” Hai nhóm $\mathbb{Z}/6$ và $S_3$ đều có sáu phần tử, nhưng $\mathbb{Z}/6$ là abel còn $S_3$ thì không, nên chúng không đẳng cấu. Hai nhóm $\mathbb{Z}/4$ và $U(8)$ đều là nhóm abel cấp 4. Nhưng $1$ có cấp 4 trong $\mathbb{Z}/4$, còn mọi phần tử của $U(8)$ khác $1$ đều có cấp 2. Vậy $U(8) \not\cong \mathbb{Z}/4$, và nhóm bốn Klein là một nhóm thứ hai có cấp 4.

::: pitfall pit:grp-invariants-not-enough
Ba bất biến có thể trùng nhau cho những nhóm không đẳng cấu. Các ví dụ nhỏ nhất có cấp 16. Vậy các bất biến chứng minh được rằng hai nhóm khác nhau, nhưng không chứng minh được rằng hai nhóm là một. Để làm điều đó, bạn cần một đẳng cấu.
:::

## Tìm một đẳng cấu

Để chứng minh $G \cong H$, hãy viết ra một song ánh và kiểm tra @eq:grp-hom-rule. Với các nhóm cho bằng phần tử sinh, việc kiểm tra rất ngắn. Ví dụ tiếp theo minh họa điều này cho tam giác.

::: example ex:grp-d3-s3 (Nhóm của tam giác là $S_3$)
Gửi mỗi phép đối xứng của tam giác tới hoán vị của các vị trí 1, 2, 3 mà nó tạo ra. Phép quay $r$ được gửi tới $(1\ 2\ 3)$, và phép phản xạ $s$ qua trục đi qua vị trí 1 được gửi tới $(2\ 3)$. Một phép đối xứng được xác định bởi tác dụng của nó lên ba đỉnh không nằm trên một đường thẳng (@lem:grp-three-points). Vậy các phép đối xứng khác nhau cho các hoán vị khác nhau, và ánh xạ là đơn ánh. Cả hai nhóm đều có sáu phần tử, nên nó là một song ánh. Quy tắc về tích đúng vì hợp các phép biến đổi thì hợp tác dụng của chúng lên các vị trí. Do đó $D_3 \cong S_3$. Với $n \geq 4$, cùng ánh xạ đó là đơn ánh nhưng không là toàn ánh, vì $2n < n!$.
:::

Theo cách tương tự, @sec:grp-permutations đã cho một bản sao của $S_n$ bên trong $GL_n$: ánh xạ $\sigma \mapsto M_\sigma$ thỏa mãn $M_\sigma M_\tau = M_{\sigma\tau}$, và nó là một đẳng cấu từ $S_n$ lên nhóm các ma trận hoán vị.

Có bao nhiêu nhóm cấp 4, sai khác một đẳng cấu? @exr:grp-cayley-1854 chỉ ra rằng có hai nhóm, $\mathbb{Z}/4$ và nhóm bốn Klein, và có hai nhóm cấp 6, $\mathbb{Z}/6$ và $S_3$. Arthur Cayley tìm ra cả hai con số này vào năm 1854. Chương 12 mở rộng danh sách tới mọi cấp không quá 15.

::: check chk:grp-isomorphic
1. Viết ra một đẳng cấu từ $\mathbb{Z}/2$ tới nhóm gồm hai phép đối xứng $e$ và $s$ của một tam giác cân nhưng không đều.
2. $\mathbb{Z}/6$ và $U(7)$ có đẳng cấu với nhau không? Tìm cấp của $3$ trong $U(7)$.
3. $\mathbb{Z}/8$ có đẳng cấu với $D_4$ không? $D_4$ có đẳng cấu với $U(15)$ không?
:::

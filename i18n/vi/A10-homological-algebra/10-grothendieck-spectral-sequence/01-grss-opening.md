---
title: "Hai bước đến một câu trả lời"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/01-grss-opening.md
source_hash: "3ff974c3"
translator: agent
reviewed_by: ""
---

Cho $N$ là một nhóm con chuẩn tắc của $G$ và $Q = G/N$. Nếu $n \in N$ cố định $a$, thì $n(ga) = g(g^{-1}ng)a = ga$. Vậy $G$ tác động lên $A^N$, và $N$ tác động ở đó như ánh xạ đồng nhất. Vậy $A^N$ là một $Q$-môđun, và
$$ A^G = (A^N)^Q . $$ {#eq:grss-opening}
Đây là trường hợp $n = 0$ của một câu hỏi. Ta có thể tìm $H^n(G, A)$ từ đối đồng điều của các nhóm nhỏ hơn $N$ và $Q$ không?

Phỏng đoán đầu tiên là $H^n(G, A) \cong H^n(Q, A^N)$. Phỏng đoán này sai khi $N = G$. Một phỏng đoán tốt hơn để mọi nhóm $H^q(N, A)$ cùng tham gia. Nhóm $Q$ tác động lên mỗi nhóm đó, như ta sẽ thấy, nên các nhóm $H^p(Q, H^q(N, A))$ có nghĩa. Với $p = q = 0$, đây là vế phải của @eq:grss-opening.

::: example ex:grss-opening (Nhóm đối xứng cấp sáu)
Cho $G = S_3$, $N = C_3$ và $Q = C_2$, với $A = \mathbb{Z}$. Theo @thm:grco-cyclic, các nhóm $H^q(N, \mathbb{Z})$ là $\mathbb{Z}, 0, \mathbb{Z}/3, 0, \mathbb{Z}/3, \dots$ với $q = 0, 1, 2, \dots$. Một chuyển vị tác động lên $C_3$ bởi $s \mapsto s^{-1}$. Nó tác động lên $H^2(C_3, \mathbb{Z}) \cong \operatorname{Hom}(C_3, \mathbb{Q}/\mathbb{Z})$ như $-1$. Theo @prop:grco-cyclic-ring, nhóm $H^{2k}(C_3, \mathbb{Z})$ được sinh bởi lũy thừa bậc $k$ của một phần tử sinh của $H^2$. Tác động này tôn trọng các tích, nên ở đó nó là $(-1)^k$.

Với $q > 0$, cấp của $H^q(N, \mathbb{Z})$ là số lẻ. Vậy $H^p(C_2, H^q(N, \mathbb{Z})) = 0$ với $p > 0$ (@cor:grco-annihilate). Với $p = 0$ ta được các phần tử bất biến, tức là $\mathbb{Z}/3$ nếu $4$ là ước của $q$, và $0$ nếu không. Với $q = 0$ ta được $H^p(C_2, \mathbb{Z}) = \mathbb{Z}, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2, \dots$. Bây giờ ta gom mọi nhóm có $p + q = n$ lại với nhau:

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $p = n$, $q = 0$ | $\mathbb{Z}$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/2$ |
| $p = 0$, $q = n$ | | $0$ | $0$ | $0$ | $\mathbb{Z}/3$ | $0$ | $0$ | $0$ | $\mathbb{Z}/3$ |
| Cộng lại | $\mathbb{Z}$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/6$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/6$ |
:::

Dòng cuối có chu kỳ $4$ kể từ $n = 1$. Nó có phải là $H^n(S_3, \mathbb{Z})$ không? Với $n = 1$ và $n = 2$ ta có thể kiểm tra: $\operatorname{Hom}(S_3, \mathbb{Z}) = 0$, và $H^2(S_3, \mathbb{Z}) \cong \operatorname{Hom}(S_3, \mathbb{Q}/\mathbb{Z}) = \mathbb{Z}/2$, vì nhóm con hoán tử của $S_3$ là $C_3$. Ta sẽ thấy rằng cả dòng đều đúng (@sec:grss-tables).

Nhưng không phải lúc nào cũng dễ như vậy. Với $C_2 \subseteq C_4$ và $A = \mathbb{F}_2$, mọi nhóm $H^q(N, A)$ và $H^p(Q, H^q(N, A))$ đều là $\mathbb{F}_2$. Vậy có $n + 1$ nhóm $\mathbb{F}_2$ với $p + q = n$. Nhưng $H^n(C_4, \mathbb{F}_2)$ có cấp $2$. Các nhóm nhỏ cho một cận trên, và các vi phân bỏ đi một phần của chúng. Các nhóm $H^p(Q, H^q(N, A))$ là trang thứ hai của một dãy phổ.

::: check chk:grss-opening
1. Lấy $G = C_2 \times C_2$, $N = C_2 \times 1$ và $A = \mathbb{Q}$. Những nhóm nào trong các nhóm $H^p(Q, H^q(N, A))$ khác không? Bạn trông đợi $H^n(G, \mathbb{Q})$ là gì?
2. Lấy $N = G$. Những nhóm $H^p(Q, H^q(N, A))$ nào khác không, và tổng trên $p + q = n$ là gì?
3. Cho $a \in A$ được $N$ cố định, và cho $x \in Q$. Chỉ ra rằng phần tử $ga$ là như nhau với mọi $g$ trong lớp kề $x$.
:::

---
title: "Thiết kế từ tính đối xứng"
source: content/D5-coding-theory/11-assmus-mattson/03-asm-transitive.md
source_hash: "e89d72a8"
translator: agent
reviewed_by: ""
---

Nếu một mã có đủ nhiều đối xứng thì mọi tập $t$ vị trí đều trông như nhau, và ta có các thiết kế mà không cần đếm gì.

::: theorem thm:asm-transitive (Thiết kế từ một nhóm)
Cho $C$ là một mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$, và cho $G$ là một nhóm các hoán vị của $n$ vị trí biến $C$ thành chính nó. Cho $1 \le t \le n$. Giả sử với mọi tập con $t$ phần tử $T$ và $T'$ của tập vị trí, có một $g \in G$ biến $T$ thành $T'$. Khi đó với mỗi $w \ge t$ mà $C$ có một từ trọng số $w$, giá của các từ trọng số $w$ tạo thành một $t$-thiết kế.
:::

::: proof
Một hoán vị $g \in G$ chuyển các chữ cái của một từ sang các vị trí khác và không thay đổi chúng. Vậy nó biến một từ mã $c$ có trọng số $w$ thành một từ mã có trọng số $w$ với giá $g(\operatorname{supp}(c))$. Do đó $g$ hoán vị tập $\mathcal{S}$ gồm giá của các từ trọng số $w$, vì nghịch đảo $g^{-1}$ cũng làm như vậy.

Cho $g(T) = T'$. Một tập $B \in \mathcal{S}$ chứa $T$ khi và chỉ khi $g(B)$ chứa $T'$. Vậy $T$ và $T'$ nằm trong cùng một số $\lambda$ phần tử của $\mathcal{S}$. Vì $\mathcal{S}$ khác rỗng và $w \ge t$ nên có một tập con $t$ phần tử nằm trong một phần tử của $\mathcal{S}$. Vậy $\lambda \ge 1$.
:::

::: lean thm:asm-transitive
:::

Theo ngôn ngữ của A3, nhóm $G$ tác động trên các tập con $t$ phần tử, và giả thiết nói rằng chúng tạo thành một [[orbit|quỹ đạo]]. Thứ tự của các điểm trong $T$ không đóng vai trò gì, như ví dụ tiếp theo cho thấy.

Xét dạng cyclic của mã $[7, 4]$ trong @ex:cycc-seven, với các vị trí $0, 1, \dots, 6$ modulo 7. Theo @prop:cycc-multiplier, phép dịch $i \mapsto i + 1$ và phép nhân đôi $i \mapsto 2i$ biến mã thành chính nó, và cùng nhau chúng sinh ra một nhóm gồm $7 \cdot 3 = 21$ hoán vị.

::: proposition prop:asm-hamming-designs (Các thiết kế trong mã Hamming)
1. Nhóm gồm 21 ánh xạ $i \mapsto ai + c$ với $a \in \{1, 2, 4\}$ và $c \in \mathbb{Z}/7$ có thể biến mỗi cặp vị trí modulo 7 thành mỗi cặp khác.
2. Giá của các từ trọng số 3, 4 và 7 của mã cyclic $[7, 4]$ tạo thành các 2-thiết kế với $\lambda = 1$, $2$ và $1$.
:::

::: proof
1. Hiệu của hai vị trí $x \ne y$ là một trong các số $\pm 1, \pm 2, \pm 3$, trong đó dấu phụ thuộc vào thứ tự của $x$ và $y$. Phép nhân đôi biến các cặp có hiệu $\pm 1$ thành các cặp có hiệu $\pm 2$, và biến các cặp này thành các cặp có hiệu $\pm 4 = \mp 3$. Vậy có một ánh xạ $i \mapsto ai$ đưa $\{x, y\}$ về một cặp $\{z, z + 1\}$, và một phép dịch đưa cặp này về $\{0, 1\}$. Nếu $g$ biến một cặp thành $\{0, 1\}$ và $h$ làm điều đó với một cặp khác thì $h^{-1} g$ biến cặp thứ nhất thành cặp thứ hai.

2. Theo @thm:asm-transitive, các giá tạo thành các 2-thiết kế. Mã tương đương với mã Hamming, nên có $7, 7, 1$ từ trọng số $3, 4, 7$. Theo @eq:asm-lambda-s với $s = 0$ và $t = 2$, ta có $\lambda = b \binom{w}{2} / \binom{7}{2}$. Các số này là $7 \cdot 3/21$, $7 \cdot 6/21$ và $21/21$.
:::

::: lean prop:asm-hamming-designs
:::

Các phép dịch không đủ ở đây: chúng có ba quỹ đạo trên tập các cặp, mỗi quỹ đạo ứng với một trong các hiệu $\pm 1, \pm 2, \pm 3$. Và 21 ánh xạ không thể biến mỗi cặp có thứ tự trong 42 cặp có thứ tự thành mỗi cặp khác.

Nhóm tự đẳng cấu đầy đủ có 168 phần tử, như một chương trình đã tìm ra trong @ex:lcod-aut-hamming. Nhưng nó không thể biến một đường thẳng thành một tập ba điểm không phải là đường thẳng. Vậy nó không bắc cầu trên các tập con 3 phần tử, và các đường thẳng không tạo thành một 3-thiết kế.

Với $\mathcal{G}_{24}$, phương pháp này khó hơn. Mục 6.7 đưa ra một nhóm gồm 6072 hoán vị biến mã thành chính nó. Có 42504 tập năm vị trí, và một quỹ đạo có không quá số phần tử của nhóm (@thm:act-orbit-stabilizer). Vậy nhóm này quá nhỏ với $t = 5$. Nhóm đầy đủ thì đủ lớn, nhưng trước hết phải tìm thêm các phần tử của nó. Mục tiếp theo không cần đến nhóm nào.

::: check chk:asm-transitive
1. Một mã cyclic độ dài 15 có một từ trọng số 5. Theo @thm:asm-transitive với nhóm các phép dịch, giá của các từ trọng số 5 tạo thành $t$-thiết kế nào?
2. Trong định lý, chứng minh dùng $w \ge t$ ở đâu?
3. Lấy nhóm chỉ chứa phần tử đơn vị. Với những $t$ nào thỏa $1 \le t \le n$ thì nhóm này thỏa giả thiết?
:::

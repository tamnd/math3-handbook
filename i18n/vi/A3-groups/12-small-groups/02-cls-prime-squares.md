---
title: Các cấp p và p bình phương
source: content/A3-groups/12-small-groups/02-cls-prime-squares.md
source_hash: "8488aa26"
translator: agent
reviewed_by: ""
---

Có một nhóm cấp 1, nhóm tầm thường $\{e\}$. Với cấp 2 chỉ có một bảng có thể có: phần tử $a \neq e$ phải thỏa mãn $a^2 = e$, vì $a^2 = a$ sẽ cho $a = e$. Với cấp 4 có hai bảng. Nếu có một phần tử cấp 4, nhóm là cyclic. Nếu không, mọi phần tử $g$ thỏa mãn $g^2 = e$, và một nhóm như vậy là abel (@exr:grp-exponent-two). Bảng của nó là bảng của $\mathbb{Z}/2 \times \mathbb{Z}/2$, các phép quay nửa vòng của một chiếc hộp quanh ba trục của nó. Mục này làm điều tương tự cho mọi số nguyên tố $p$ và mọi bình phương $p^2$.

## Cấp nguyên tố

::: proposition prop:cls-prime (Các nhóm cấp nguyên tố)
Cho $p$ là một số nguyên tố. Mọi nhóm cấp $p$ đều đẳng cấu với $\mathbb{Z}/p$. Phân bố cấp của nó là $1{:}1 \ p{:}(p-1)$.
:::

::: proof
Cho $|G| = p$. Theo @cor:cos-prime-order, $G$ là cyclic. Cho $g$ sinh ra $G$. Ánh xạ $\mathbb{Z}/p \to G$, $k \mapsto g^k$, được định nghĩa tốt vì $g^p = e$, nó là một đồng cấu theo các quy tắc lũy thừa, và nó là toàn ánh. Cả hai tập đều có $p$ phần tử, nên nó là một song ánh. Mọi phần tử khác $e$ đều có cấp $p$, theo định lý Lagrange.
:::

::: lean prop:cls-prime
:::

Vậy các cấp 2, 3, 5, 7, 11 và 13 mỗi cấp cho một nhóm. Một nhóm cấp nguyên tố không có nhóm con nào ngoài $\{e\}$ và chính nó, vì cấp của một nhóm con chia hết $p$.

## Các cấp p bình phương

::: proposition prop:cls-p-squared (Các nhóm cấp p bình phương) {lean="none: Lean chỉ chứng minh nhóm cấp p bình phương là nhóm giao hoán, và nó là nhóm cyclic hoặc mọi phần tử thỏa g^p = e. Hai lớp đẳng cấu, việc nhóm thuộc đúng một trong hai lớp, và các hồ sơ cấp chưa được chứng minh"}
Cho $p$ là một số nguyên tố. Mọi nhóm cấp $p^2$ đều đẳng cấu với đúng một trong hai nhóm $\mathbb{Z}/p^2$ và $\mathbb{Z}/p \times \mathbb{Z}/p$. Phân bố cấp của chúng là
$$ \mathbb{Z}/p^2 : \ 1{:}1 \ \ p{:}(p - 1) \ \ p^2{:}(p^2 - p), \qquad \mathbb{Z}/p \times \mathbb{Z}/p : \ 1{:}1 \ \ p{:}(p^2 - 1). $$ {#eq:cls-p-squared-profiles}
:::

::: proof
Cho $|G| = p^2$. Theo @cor:act-order-p-squared, $G$ là abel. Theo @prop:fab-count-p-power có $p(2) = 2$ nhóm abel cấp $p^2$, mỗi nhóm ứng với một trong hai phân hoạch $2$ và $1 + 1$, cụ thể là $\mathbb{Z}/p^2$ và $\mathbb{Z}/p \times \mathbb{Z}/p$. Phân bố của $\mathbb{Z}/p^2$ suy ra từ @prop:cos-phi-sum: có $\varphi(p) = p - 1$ phần tử cấp $p$ và $\varphi(p^2) = p^2 - p$ phần tử cấp $p^2$. Trong $\mathbb{Z}/p \times \mathbb{Z}/p$ mọi phần tử $x$ thỏa mãn $px = 0$, nên mọi phần tử khác $0$ đều có cấp $p$. Hai phân bố khác nhau, vì chỉ nhóm thứ nhất có phần tử cấp $p^2$.
:::

Với $p = 2$ hai nhóm cấp 4 là $\mathbb{Z}/4$, với phân bố $1{:}1 \ 2{:}1 \ 4{:}2$, và $\mathbb{Z}/2 \times \mathbb{Z}/2$, với phân bố $1{:}1 \ 2{:}3$. Nhóm thứ hai thường được gọi là nhóm Klein $V_4$. Bạn gặp nó dưới nhiều dạng:

- các phép đối xứng của một hình chữ nhật không vuông: phép đồng nhất, phép quay nửa vòng, và hai phép phản xạ qua các trục;
- các phép quay nửa vòng của một chiếc hộp có ba cạnh dài khác nhau quanh một trong ba trục của nó;
- nhóm $U(8) = \{1, 3, 5, 7\}$, trong đó $3^2 = 5^2 = 7^2 = 1$;
- nhóm con $\{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ của $A_4$.

Nhóm $U(5) = \{1, 2, 3, 4\}$ là nhóm còn lại: $2^2 = 4$, nên $2$ có cấp 4, và $U(5) \cong \mathbb{Z}/4$.

Với $p = 3$ hai nhóm cấp 9 là $\mathbb{Z}/9$, với phân bố $1{:}1 \ 3{:}2 \ 9{:}6$, và $\mathbb{Z}/3 \times \mathbb{Z}/3$, với phân bố $1{:}1 \ 3{:}8$. Nhóm thứ hai là nhóm các phép tịnh tiến của một lưới $3 \times 3$ trong đó bạn ra khỏi một cạnh thì quay lại ở cạnh đối diện.

Chứng minh đã dùng phương trình lớp, thông qua @cor:act-order-p-squared, để chứng tỏ rằng $G$ là abel. Với $p = 2$ lập luận ở đầu mục này cho kết quả mà không cần đến nó. Với $p = 3$ có một lập luận thứ hai bằng các phần tử. Một nhóm cấp 9 không có phần tử cấp 9 thì có tám phần tử cấp 3, nằm trong bốn nhóm con cấp 3, và @exr:cls-order-nine chứng minh rằng nó là abel.

::: check chk:cls-prime-squares
1. Tìm phân bố cấp của $\mathbb{Z}/25$ và của $\mathbb{Z}/5 \times \mathbb{Z}/5$.
2. $U(10)$ đẳng cấu với $\mathbb{Z}/4$ hay với $\mathbb{Z}/2 \times \mathbb{Z}/2$? Còn $U(12)$ thì sao?
3. $\mathbb{Z}/p \times \mathbb{Z}/p$ có bao nhiêu nhóm con cấp $p$?
:::

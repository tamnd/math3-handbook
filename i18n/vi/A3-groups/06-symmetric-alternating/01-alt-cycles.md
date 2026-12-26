---
title: Chu trình
source: content/A3-groups/06-symmetric-alternating/01-alt-cycles.md
source_hash: "efab4653"
translator: agent
reviewed_by: ""
---

Chương 1 đã viết các hoán vị dưới dạng tích các chu trình bằng một cách đi: bắt đầu tại một điểm, đi theo các mũi tên cho đến khi trở về, rồi lại bắt đầu tại một điểm chưa được dùng. Mục này làm cho cách đi đó chặt chẽ bằng các quỹ đạo của Chương 4, và chứng minh rằng kết quả là duy nhất. Các chu trình là hình dạng của một hoán vị, và phần còn lại của chương đọc ra các tính chất của một hoán vị từ chúng.

## Chu trình

::: definition def:alt-cycle (Chu trình)
Cho $X$ là một tập hữu hạn, và cho $a_1, \dots, a_k$ là $k \geq 2$ điểm phân biệt của $X$. **Chu trình** $(a_1\ a_2\ \dots\ a_k)$ là hoán vị của $X$ gửi $a_i$ tới $a_{i+1}$ với $i < k$, gửi $a_k$ tới $a_1$, và giữ cố định mọi điểm khác. Độ dài của nó là $k$, và một chu trình độ dài $k$ là một [$k$-chu trình]{.idx}. Tập $\{a_1, \dots, a_k\}$ là [giá]{.idx} của chu trình. Hai chu trình là [rời nhau]{.idx} khi giá của chúng rời nhau.
:::

::: lean def:alt-cycle
:::

Cùng một chu trình có $k$ tên, mỗi tên ứng với một điểm bắt đầu: $(1\ 5\ 9\ 4) = (5\ 9\ 4\ 1) = (9\ 4\ 1\ 5) = (4\ 1\ 5\ 9)$. Giá của một chu trình là tập các điểm mà nó di chuyển. Một $k$-chu trình có cấp $k$, và nghịch đảo của nó chạy theo chiều ngược lại: $(a_1\ a_2\ \dots\ a_k)^{-1} = (a_k\ \dots\ a_2\ a_1)$. Các chu trình rời nhau giao hoán với nhau, như ta đã thấy ở @sec:grp-order.

Lấy hoán vị $\sigma$ của $\{1, \dots, 9\}$ có dòng dưới là $5\ 7\ 2\ 1\ 9\ 8\ 3\ 6\ 4$ trong ký hiệu hai dòng. Khung bên trái của @fig:alt-cycle-arrows vẽ một mũi tên từ mỗi điểm tới ảnh của nó. Các mũi tên khép lại thành ba vòng, trong khung bên phải:
$$ \sigma = (1\ 5\ 9\ 4)(2\ 7\ 3)(6\ 8) . $$

::: figure fig:alt-cycle-arrows {fig=a3-alt-cycle-arrows width=0.95}
Hoán vị $\sigma$ của chín điểm có dòng dưới là $5\ 7\ 2\ 1\ 9\ 8\ 3\ 6\ 4$. Bên trái: một mũi tên từ mỗi điểm tới ảnh của nó. Bên phải: cùng các mũi tên đó xếp thành các chu trình $(1\ 5\ 9\ 4)$, $(2\ 7\ 3)$ và $(6\ 8)$. Cấp của $\sigma$ là $\operatorname{lcm}(4, 3, 2) = 12$.
:::

## Các chu trình là các quỹ đạo

Nhóm cyclic $\langle \sigma \rangle$ tác động lên $X$, và các quỹ đạo của nó là các vòng trong hình vẽ. Quỹ đạo của một điểm $a$ là $\{a, \sigma(a), \sigma^2(a), \dots\}$, tập các điểm mà cách đi từ $a$ ghé qua. Theo @prop:act-orbits-partition, các quỹ đạo tạo thành một phân hoạch của $X$. Đây là lý do cách đi không bao giờ gặp lại một vòng đã vẽ.

::: theorem thm:alt-cycle-decomposition (Phân tích thành chu trình)
Cho $X$ là một tập hữu hạn. Mọi hoán vị $\sigma \neq e$ của $X$ là một tích các chu trình rời nhau. Các chu trình đó là các hoán vị trùng với $\sigma$ trên một quỹ đạo có ít nhất hai điểm của $\langle \sigma \rangle$, và giữ cố định mọi điểm khác. Vậy tích này là duy nhất nếu không kể thứ tự các thừa số.
:::

::: proof
Cho $O$ là một quỹ đạo của $\langle \sigma \rangle$, cho $a \in O$, và cho $k$ là số $j \geq 1$ nhỏ nhất với $\sigma^j(a) = a$. Số này tồn tại, vì $\sigma$ có cấp hữu hạn (@prop:grp-finite-order). Các điểm $a, \sigma(a), \dots, \sigma^{k-1}(a)$ phân biệt: nếu $\sigma^i(a) = \sigma^j(a)$ với $0 \leq i < j < k$, thì $\sigma^{j - i}(a) = a$ với $0 < j - i < k$. Mọi lũy thừa $\sigma^m(a)$ là một trong các điểm đó, vì $\sigma^m(a) = \sigma^r(a)$ với $r$ là số dư của $m$ khi chia cho $k$. Vậy $O = \{a, \sigma(a), \dots, \sigma^{k-1}(a)\}$ có $k$ điểm, và trên $O$ hoán vị $\sigma$ trùng với chu trình
$$ c_O = (a\ \ \sigma(a)\ \ \sigma^2(a)\ \dots\ \sigma^{k-1}(a)) $$
khi $k \geq 2$.

Cho $O_1, \dots, O_r$ là các quỹ đạo có ít nhất hai điểm. Các chu trình $c_{O_1}, \dots, c_{O_r}$ rời nhau, nên chúng giao hoán với nhau. Tích của chúng gửi một điểm $x$ của $O_i$ tới $c_{O_i}(x) = \sigma(x)$, vì các chu trình khác giữ cố định $x$ và $c_{O_i}(x)$. Nó giữ cố định một điểm không nằm trong $O_i$ nào, và $\sigma$ cũng vậy. Vậy $\sigma = c_{O_1} \cdots c_{O_r}$.

Về tính duy nhất, cho $\sigma = d_1 \cdots d_s$ với các chu trình rời nhau $d_j$. Trên giá $D_j$ của $d_j$, các chu trình khác tác động như phép đồng nhất, nên $\sigma$ trùng với $d_j$ trên $D_j$. Vậy $D_j$ đóng dưới $\sigma$ và là một vòng của $d_j$, do đó là một quỹ đạo của $\langle \sigma \rangle$, và $d_j = c_{D_j}$. Mọi điểm bị $\sigma$ di chuyển nằm trong một $D_j$ nào đó, nên mọi quỹ đạo có từ hai điểm trở lên là một $D_j$ nào đó. Do đó các $d_j$ chính là các $c_{O_i}$ theo một thứ tự nào đó.
:::

::: lean thm:alt-cycle-decomposition
:::

Định lý này là phép phân tích đã hứa ở Chương 1. Các quỹ đạo cỡ 1 là các điểm bất động của $\sigma$. Ta bỏ chúng khỏi tích, nhưng ta đếm chúng khi mô tả hình dạng của $\sigma$ ở @sec:alt-conjugacy. Chương trình của Chương 1, `Cycles` trong gói `perm`, chính là cách đi trong chứng minh. Với phép phân tích này, @prop:grp-permutation-order cho ta cấp: $\sigma$ ở trên có cấp $\operatorname{lcm}(4, 3, 2) = 12$.

## Lũy thừa của một chu trình

Một lũy thừa của một chu trình không nhất thiết là một chu trình. Đặt $c = (1\ 2\ 3\ 4\ 5\ 6)$. Khi đó $c^2$ đưa mỗi điểm đi hai bước dọc theo vòng, và
$$ c^2 = (1\ 3\ 5)(2\ 4\ 6), \qquad c^3 = (1\ 4)(2\ 5)(3\ 6), \qquad c^4 = (1\ 5\ 3)(2\ 6\ 4) . $$
Bình phương của một 6-chu trình tách thành hai 3-chu trình, và lập phương tách thành ba chuyển vị. Tổng quát, nếu $c$ là một $k$-chu trình và $d = \gcd(k, m)$, thì $c^m$ là tích của $d$ chu trình rời nhau độ dài $k/d$ (@exr:alt-cycle-powers).

::: example ex:alt-cycles (Phân tích thành chu trình)
1. Trong $S_6$, cho $\sigma$ có dòng dưới là $3\ 6\ 1\ 5\ 4\ 2$. Cách đi từ 1 cho $1 \mapsto 3 \mapsto 1$, rồi $2 \mapsto 6 \mapsto 2$, rồi $4 \mapsto 5 \mapsto 4$. Vậy $\sigma = (1\ 3)(2\ 6)(4\ 5)$, có cấp 2.
2. Tích $(1\ 2\ 3)(3\ 4\ 5)$ như đã viết không phải là một tích các chu trình rời nhau. Theo dõi mỗi điểm từ phải sang trái: $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 4$, $4 \mapsto 5$, và $5 \mapsto 3 \mapsto 1$. Vậy nó là 5-chu trình $(1\ 2\ 3\ 4\ 5)$, có cấp 5.
3. Hoán vị $(1\ 2)(3\ 4\ 5)$ có cấp 6. Bình phương của nó là $(3\ 5\ 4)$ và lập phương của nó là $(1\ 2)$.
:::

::: check chk:alt-cycles
1. Viết hoán vị của $\{1, \dots, 8\}$ có dòng dưới là $4\ 8\ 6\ 1\ 3\ 5\ 7\ 2$ dưới dạng tích các chu trình rời nhau, và tìm cấp của nó.
2. Tính $(1\ 3\ 5\ 7)^2$ và $(1\ 2\ 3\ 4\ 5\ 6\ 7\ 8)^6$.
3. Nhóm $\langle (1\ 2)(3\ 4\ 5) \rangle$ có bao nhiêu quỹ đạo trên $\{1, \dots, 7\}$?
:::

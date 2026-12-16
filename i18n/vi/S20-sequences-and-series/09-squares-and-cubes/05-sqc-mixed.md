---
title: "Các tổng mới từ các tổng cũ"
source: content/S20-sequences-and-series/09-squares-and-cubes/05-sqc-mixed.md
source_hash: "d9fa7986"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã biết ba tổng: $T_n = \sum k$, $P_n = \sum k^2$ và $C_n = \sum k^3$. Với các quy tắc của Chương 6, chúng cho ta tổng của mọi số hạng là một đa thức theo $k$ có bậc không quá 3. Khai triển số hạng, tách tổng, và thay các công thức vào.

## Tích của các số liền nhau

::: proposition prop:sqc-neighbours (Tích của các số liền nhau)
Với mọi số tự nhiên $n \ge 1$,
$$ 1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}. $$
:::

::: proof
Vì $k(k + 1) = k^2 + k$, quy tắc tính tổng @prop:sig-add cho
$$ \sum_{k=1}^{n} k(k + 1) = P_n + T_n = \frac{n(n + 1)(2n + 1)}{6} + \frac{3n(n + 1)}{6} = \frac{n(n + 1)(2n + 4)}{6} = \frac{n(n + 1)(n + 2)}{3}. $$
:::

Công thức này dễ nhớ. Tổng các tích của hai số liền nhau bằng tích của ba số liền nhau, chia cho 3. Tương tự, tổng $1 + 2 + \dots + n$ của các số đơn lẻ bằng tích của hai số liền nhau, $n(n + 1)$, chia cho 2. @exr:sqc-three-neighbours yêu cầu trường hợp tiếp theo.

::: example ex:sqc-odd-squares (Các bình phương lẻ)
Tính $1^2 + 3^2 + 5^2 + \dots + (2n - 1)^2$. Khai triển $(2k - 1)^2 = 4k^2 - 4k + 1$. Theo các quy tắc,
$$ \sum_{k=1}^{n} (2k - 1)^2 = 4P_n - 4T_n + n = \frac{2n(n + 1)(2n + 1)}{3} - 2n(n + 1) + n. $$
Đặt thừa số $\frac{n}{3}$ ra ngoài: biểu thức trong ngoặc là $2(n + 1)(2n + 1) - 6(n + 1) + 3 = 4n^2 - 1$. Vậy tổng là $\frac{n(2n - 1)(2n + 1)}{3}$. Với $n = 3$: $1 + 9 + 25 = 35 = \frac{3 \cdot 5 \cdot 7}{3}$.
:::

Có một cách thứ hai. Các bình phương lẻ đến $(2n - 1)^2$ là tất cả các số chính phương đến $(2n)^2$ trừ đi các bình phương chẵn, và các bình phương chẵn là $(2k)^2 = 4k^2$. Vậy tổng là $P_{2n} - 4P_n$. Với $n = 3$: $P_6 - 4P_3 = 91 - 56 = 35$.

## Các đống có đáy tam giác

Đạn đại bác và cam cũng có thể tạo thành một đống mà các tầng là các tam giác. Tầng trên cùng là một quả bóng. Tầng ngay dưới nó là một tam giác 3 quả bóng, rồi 6, rồi 10. Tầng thứ $k$ là một tam giác $T_k$ quả bóng (@fig:sqc-tetra). Đống có hình một tứ diện, một hình chóp có bốn mặt là các tam giác.

::: figure fig:sqc-tetra {fig=s20-sqc-tetra width=0.6}
Bốn tầng của một đống tam giác có 4 tầng, nhìn từ trên xuống. Chúng chứa 1, 3, 6 và 10 quả bóng, nên đống chứa 20 quả bóng.
:::

::: definition def:sqc-tetrahedral (Số tứ diện)
Với một số tự nhiên $n \ge 1$, **số tứ diện** thứ $n$ là
$$ \mathrm{Te}_n = T_1 + T_2 + \dots + T_n = \sum_{k=1}^{n} \frac{k(k + 1)}{2}. $$
Nó là số quả bóng trong một đống $n$ tầng, trong đó tầng thứ $k$ là một tam giác $T_k$ quả bóng.
:::

Các số tứ diện đầu tiên là 1, 4, 10, 20, 35, 56. Mỗi số là một tổng các [[triangle-number|số tam giác]].

::: proposition prop:sqc-tetrahedral (Các số tứ diện)
Với mọi số tự nhiên $n \ge 1$, $\mathrm{Te}_n = \frac{n(n + 1)(n + 2)}{6}$.
:::

::: proof
Mỗi số hạng bằng một nửa tích của hai số liền nhau, $T_k = \frac12 k(k + 1)$. Theo @prop:sig-factor và @prop:sqc-neighbours, $\mathrm{Te}_n = \frac12 \cdot \frac{n(n + 1)(n + 2)}{3}$.
:::

::: example ex:sqc-tetra-pile (Một đống 12 tầng)
Ana xếp một đống tam giác bằng cam với 12 tầng. Tầng dưới cùng chứa $T_{12} = 78$ quả cam, và đống chứa $\mathrm{Te}_{12} = \frac{12 \cdot 13 \cdot 14}{6} = 364$ quả cam. Một tháp đáy vuông có 12 tầng chứa $P_{12} = 650$ quả.
:::

## Các tháp đáy vuông từ các đống tam giác

Một tầng hình vuông $k$ nhân $k$ quả bóng được tách theo một đường chéo thành một tam giác $T_k$ quả bóng và một tam giác $T_{k-1}$ quả bóng, như trong @fig:sqc-split-layers. Đây là @prop:gau-neighbours: $k^2 = T_k + T_{k-1}$, với $T_0 = 0$.

::: figure fig:sqc-split-layers {fig=s20-sqc-split-layers width=0.6}
Các tầng hình vuông gồm 1, 4, 9 và 16 quả bóng. Các quả bóng đậm nằm trên đường chéo và ở bên dưới đường chéo tạo thành một tam giác $T_k$ quả bóng, và các quả bóng nhạt tạo thành một tam giác $T_{k-1}$ quả bóng.
:::

::: proposition prop:sqc-two-piles (Một tháp đáy vuông từ hai đống tam giác)
Với mọi số tự nhiên $n \ge 2$, $P_n = \mathrm{Te}_n + \mathrm{Te}_{n-1}$.
:::

::: proof
Theo @prop:gau-neighbours, $P_n = \sum_{k=1}^{n} \left(T_k + T_{k-1}\right) = \sum_{k=1}^{n} T_k + \sum_{k=1}^{n} T_{k-1}$. Tổng thứ nhất là $\mathrm{Te}_n$. Trong tổng thứ hai, số hạng ứng với $k = 1$ là $T_0 = 0$, và các số hạng còn lại là $T_1, \dots, T_{n-1}$, nên nó là $\mathrm{Te}_{n-1}$.
:::

Vậy một tháp quả bóng đáy vuông là hai đống tam giác, đống này ít hơn đống kia một tầng. Ví dụ, $P_4 = 30 = 20 + 10 = \mathrm{Te}_4 + \mathrm{Te}_3$. Các công thức khớp với điều này, vì theo @prop:sqc-tetrahedral
$$ \frac{n(n + 1)(n + 2)}{6} + \frac{(n - 1)n(n + 1)}{6} = \frac{n(n + 1)\left((n + 2) + (n - 1)\right)}{6} = \frac{n(n + 1)(2n + 1)}{6}. $$

::: check chk:sqc-mixed
1. Tính $1 \cdot 2 + 2 \cdot 3 + \dots + 10 \cdot 11$.
2. Tính $\mathrm{Te}_{10}$, và kiểm tra rằng $\mathrm{Te}_{10} - \mathrm{Te}_9 = T_{10}$.
3. Tính $\sum_{k=1}^{10} (k^2 - 2k)$.
4. Một tháp đáy vuông có 9 tầng. Nó có bao nhiêu quả bóng? Hãy viết số đó thành tổng của hai số tứ diện.
:::

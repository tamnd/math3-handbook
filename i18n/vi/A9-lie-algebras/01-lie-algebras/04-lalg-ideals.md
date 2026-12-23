---
title: "Đại số con và iđêan"
source: content/A9-lie-algebras/01-lie-algebras/04-lalg-ideals.md
source_hash: "9aca46b5"
translator: agent
reviewed_by: ""
---

## Đại số con, iđêan và thương

::: definition def:lalg-subalgebra (Đại số Lie con)
Một **đại số Lie con** của một đại số Lie $L$ là một không gian con $K$ của $L$ với $[x, y] \in K$ với mọi $x, y \in K$.
:::

::: lean def:lalg-subalgebra
:::

Các đại số của Mục 1.3 là các đại số Lie con của $\mathfrak{gl}_n$ hoặc $\mathfrak{gl}_{2n}$, và mọi đường thẳng $kx$ cũng là một đại số Lie con. Với các không gian con $I$ và $J$ của $L$, ta viết $[I, J]$ cho không gian sinh bởi các móc $[x, y]$ với $x \in I$ và $y \in J$.

::: definition def:lalg-ideal (Iđêan Lie)
Một **iđêan Lie** của một đại số Lie $L$ là một không gian con $I$ của $L$ với $[x, y] \in I$ với mọi $x \in L$ và $y \in I$, tức là với $[L, I] \subseteq I$.
:::

::: lean def:lalg-ideal
:::

Ta nói gọn là iđêan. Vì $[y, x] = -[x, y]$, iđêan trái và iđêan phải là một. Mọi móc trong $\mathfrak{gl}_n$ có vết $0$, nên $\mathfrak{sl}_n$ là một iđêan của $\mathfrak{gl}_n$. Mục 1.3 đã chỉ ra rằng $[\mathfrak{b}_n, \mathfrak{b}_n] \subseteq \mathfrak{n}_n$, nên $\mathfrak{n}_n$ là một iđêan của $\mathfrak{b}_n$. Nhưng $\mathfrak{b}_n$ không là iđêan của $\mathfrak{gl}_n$ với $n \ge 2$, vì $[E_{21}, E_{11}] = E_{21}$.

Tổng và giao của các iđêan là iđêan, và $[I, J]$ cũng vậy với các iđêan $I$ và $J$. Với $x \in L$, $a \in I$ và $b \in J$, dạng @eq:lalg-jacobi-leibniz của đồng nhất thức Jacobi cho $[x, [a, b]] = [[x, a], b] + [a, [x, b]]$, và cả hai số hạng nằm trong $[I, J]$, vì $[x, a] \in I$ và $[x, b] \in J$.

::: definition def:lalg-quotient (Đại số Lie thương)
Cho $I$ là một iđêan của một đại số Lie $L$. Khi đó **đại số Lie thương** $L/I$ là không gian thương của @def:quo-quotient-space với móc $[x + I, y + I] = [x, y] + I$.
:::

::: lean def:lalg-quotient
:::

Móc này xác định tốt: với $x' = x + a$ và $y' = y + b$ trong đó $a, b \in I$, $[x', y'] = [x, y] + [x, b] + [a, y] + [a, b]$, và ba số hạng cuối nằm trong $I$. Các quy tắc của @def:lalg-lie-algebra đúng trong $L/I$ vì chúng đúng trong $L$, và ánh xạ thương giữ nguyên móc. Một đại số con thì không đủ. Với $K = kx$ trong đại số có $[x, y] = y$, các phần tử $0$ và $x$ có cùng lớp, nhưng $[0, y] = 0$ và $[x, y] = y$ thì không.

## Tâm và đại số dẫn xuất

::: definition def:lalg-center (Tâm của đại số Lie)
Theo định nghĩa, **tâm của đại số Lie** $L$ là $Z(L) = \{ z \in L : [z, x] = 0 \text{ với mọi } x \in L \}$.
:::

::: lean def:lalg-center
:::

::: definition def:lalg-derived-algebra (Đại số dẫn xuất)
Theo định nghĩa, **đại số dẫn xuất** của một đại số Lie $L$ là không gian con $[L, L]$, không gian sinh bởi mọi móc $[x, y]$.
:::

::: lean def:lalg-derived-algebra
:::

Cả hai đều là iđêan, vì $[x, z] = 0 \in Z(L)$ và mọi móc nằm trong $[L, L]$. $L$ là abel khi và chỉ khi $Z(L) = L$, và khi và chỉ khi $[L, L] = 0$. Với một iđêan $I$, thương $L/I$ là abel khi và chỉ khi $[L, L] \subseteq I$. Vậy $[L, L]$ là iđêan nhỏ nhất có thương abel, như nhóm con hoán tử đối với nhóm.

Trong đại số với $[x, y] = y$, đại số dẫn xuất là $ky$. Trong $\mathfrak{sl}_2$ các móc $2e$, $-2f$ và $h$ cho thấy đại số dẫn xuất là $\mathfrak{sl}_2$ ngoài đặc số $2$.

::: proposition prop:lalg-derived-gl (Đại số dẫn xuất và tâm của $\mathfrak{gl}_n$) {lean="none: a computation with matrix units; Mathlib does not state the derived algebra or the center of gl n"}
Với $n \ge 1$ và mọi trường $k$, $[\mathfrak{gl}_n, \mathfrak{gl}_n] = \mathfrak{sl}_n$, và $Z(\mathfrak{gl}_n)$ là đường thẳng $kI$ gồm các ma trận vô hướng.
:::

::: proof
Mọi móc có vết $0$, nên $[\mathfrak{gl}_n, \mathfrak{gl}_n] \subseteq \mathfrak{sl}_n$. Với bao hàm thức còn lại, cho $i \ne j$. Theo @eq:lalg-matrix-units, $[E_{ii}, E_{ij}] = E_{ij}$ và $[E_{ij}, E_{ji}] = E_{ii} - E_{jj}$. Các đơn vị $E_{ij}$ với $i \ne j$ và các hiệu $E_{ii} - E_{i+1, i+1}$ là $n^2 - 1$ ma trận độc lập có vết $0$, nên chúng sinh ra $\mathfrak{sl}_n$.

Các ma trận vô hướng nằm trong tâm. Ngược lại, cho $x$ giao hoán với mọi $E_{ij}$, $i \ne j$. Tích $x E_{ij}$ có cột $i$ của $x$ ở cột $j$, và $E_{ij} x$ có hàng $j$ của $x$ ở hàng $i$, với các số không ở chỗ khác. Vậy cột $i$ của $x$ bằng $0$ ngoài hàng $i$, và $x_{ii} = x_{jj}$. Vậy $x$ là ma trận chéo với các phần tử chéo bằng nhau.
:::

Khi đặc số của $k$ không chia hết $n$, $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus kI$ là một tổng các iđêan (@exr:lalg-gl-split).

## Đại số Lie đơn

::: definition def:lalg-simple (Đại số Lie đơn)
Một đại số Lie $L$ là một **đại số Lie đơn** nếu nó không abel và các iđêan duy nhất của nó là $0$ và $L$.
:::

::: lean def:lalg-simple
:::

Một đại số đơn có $Z(L) = 0$ và $[L, L] = L$, vì cả hai đều là iđêan và khả năng kia sẽ làm cho $L$ abel. Điều kiện “không abel” loại bỏ đại số có số chiều $1$.

::: theorem thm:lalg-sl2-simple ($\mathfrak{sl}_2$ là đơn) {lean="none: Mathlib does not prove that sl2 over a field is simple; the proof is a computation in the standard basis"}
Nếu đặc số của $k$ khác $2$, thì $\mathfrak{sl}_2$ là một đại số Lie đơn. Trong đặc số $2$, đường thẳng $kh$ là một iđêan của $\mathfrak{sl}_2$.
:::

::: proof
Giả sử đặc số khác $2$. Đại số này không abel, vì $[e, f] = h \ne 0$. Cho $I$ là một iđêan khác không, và cho $x = ae + bh + cf$ là một phần tử khác không của $I$. Theo @eq:lalg-sl2-table, với $[e, h] = -2e$ và $[f, h] = 2f$,
$$ [e, x] = -2b e + c h, \qquad [e, [e, x]] = -2c e, \qquad [f, x] = -a h + 2b f, \qquad [f, [f, x]] = -2a f . $$
Cả bốn đều nằm trong $I$.

Nếu $c \ne 0$, thì $e \in I$, nên $h = [e, f] \in I$ và $-2f = [h, f] \in I$. Nếu $a \ne 0$, thì $f \in I$, nên $h \in I$ và $2e = [h, e] \in I$. Nếu $a = c = 0$, thì $h \in I$, nên $2e$ và $-2f$ nằm trong $I$. Trong mỗi trường hợp $I = \mathfrak{sl}_2$.

Trong đặc số $2$, bảng @eq:lalg-sl2-table trở thành $[h, e] = 0$ và $[h, f] = 0$. Vậy $h$ nằm trong tâm, và đường thẳng $kh$ là một iđêan.
:::

Trong đặc số $2$, $h = \operatorname{diag}(1, -1)$ là ma trận đơn vị. @exr:lalg-sl2-simple cho một chứng minh thứ hai bằng các vectơ riêng của ánh xạ $y \mapsto [h, y]$, và chỉ ra rằng $\mathfrak{sl}_2$ trong đặc số $2$ là một bản sao của đại số Heisenberg.

## Các iđêan của hai đại số nhỏ

::: example ex:lalg-ideals-b2-gl2 (Các iđêan của $\mathfrak{b}_2$ và $\mathfrak{gl}_2$)
Trong $\mathfrak{b}_2$ lấy cơ sở $a = E_{11}$, $n = E_{12}$, $d = E_{22}$, và đặt $z = a + d = I$. Các móc là $[a, n] = n$, $[d, n] = -n$ và $[a, d] = 0$. Cho $K$ là một iđêan, và $u = \alpha a + \beta n + \gamma d \in K$. Khi đó $[a, u] = \beta n$ và $[n, u] = (\gamma - \alpha) n$ nằm trong $K$. Vậy $n \in K$ trừ khi $u \in kz$. Do đó hoặc $K \subseteq kz$, hoặc $n \in K$, và khi ấy mọi không gian con chứa $n$ là một iđêan, vì mọi móc nằm trong $kn$. Vậy các iđêan của $\mathfrak{b}_2$ là $0$, $kz$, $kn$, mọi mặt phẳng chứa $n$, và $\mathfrak{b}_2$.

Bây giờ cho đặc số của $k$ khác $2$, và cho $K$ là một iđêan của $\mathfrak{gl}_2$. Giao $K \cap \mathfrak{sl}_2$ là một iđêan của $\mathfrak{sl}_2$, nên theo @thm:lalg-sl2-simple nó là $\mathfrak{sl}_2$ hoặc $0$. Trong trường hợp đầu $K$ là $\mathfrak{sl}_2$ hoặc $\mathfrak{gl}_2$. Trong trường hợp thứ hai, $[\mathfrak{gl}_2, K] \subseteq K \cap \mathfrak{sl}_2 = 0$, nên $K \subseteq Z(\mathfrak{gl}_2) = kI$ theo @prop:lalg-derived-gl. Các iđêan của $\mathfrak{gl}_2$ là $0$, $kI$, $\mathfrak{sl}_2$ và $\mathfrak{gl}_2$ (@fig:lalg-ideal-lattice).
:::

::: figure fig:lalg-ideal-lattice {fig=a9-lalg-ideal-lattice width=0.95}
Các iđêan của $\mathfrak{b}_2$ (trái) và của $\mathfrak{gl}_2$ (phải), sắp thứ tự theo quan hệ bao hàm. Trong $\mathfrak{b}_2$ các mặt phẳng chứa $n = E_{12}$ tạo thành một họ, mỗi mặt phẳng ứng với một đường thẳng của $\mathfrak{b}_2 / kn$.
:::

::: check chk:lalg-ideals
1. $\mathfrak{so}_n$ có là iđêan của $\mathfrak{gl}_n$ với $n = 2$ không? Hãy dùng $[E_{11}, E_{12} - E_{21}]$.
2. Trong đại số với $[x, y] = y$, chứng minh rằng mọi $z$ có $[x, z] = 0$ là một bội của $x$. Suy ra tâm bằng $0$.
3. Trong $\mathfrak{b}_2$, mặt phẳng sinh bởi $a$ và $n$ có là một iđêan không?
:::

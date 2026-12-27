---
title: "Lời giải"
source: content/A9-lie-algebras/03-nilpotent-solvable/solutions.md
source_hash: "7271af72"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nsol-opening
1. Với $a = E_{11} + E_{23}$ và $b = E_{12} + E_{33}$, $ab = E_{12} + E_{23}$ và $ba = E_{13}$. Vậy $[a, b] = E_{12} - E_{13} + E_{23}$, với đường chéo $0$.
2. $[N_1, N_2] \subseteq N_3 = kE_{14}$, và $[E_{12}, E_{24}] = E_{14}$. Vậy $[N_1, N_2] = kE_{14}$, với cơ sở $E_{14}$.
3. Có. Với $b \in \mathfrak{b}_3$, $bE_{13} = b_{11}E_{13}$ và $E_{13}b = b_{33}E_{13}$, nên $[b, E_{13}] = (b_{11} - b_{33})E_{13}$.
:::

::: answer chk:nsol-solvable
1. Đường thẳng $kx$ không phải là một iđêan, vì $[y, x] = -y \notin kx$. Đường thẳng $ky$ là một iđêan, vì $[x, y] = y$ và $[y, y] = 0$.
2. Phần 1, vì một iđêan là một đại số con.
3. Cả hai đại số đều giải được, nên $\operatorname{Rad} \mathfrak{b}_2 = \mathfrak{b}_2$ và $\operatorname{Rad} \mathfrak{n}_3 = \mathfrak{n}_3$.
:::

::: answer chk:nsol-nilpotent
1. $L^1 = ky$ và $L^2 = [L, ky] = ky$, vì $[x, y] = y$. Dãy đứng yên ở $ky$, nên $L$ không lũy linh.
2. Không, khi đặc số khác $2$. Khi đó $[E_{11} - E_{22}, E_{12}] = 2E_{12}$, nên $(\operatorname{ad}(E_{11} - E_{22}))^j E_{12} = 2^j E_{12} \ne 0$ với mọi $j$. Trong đặc số $2$, $E_{11} - E_{22} = E_{11} + E_{22}$ là ma trận đơn vị, nên $\operatorname{ad}(E_{11} - E_{22}) = 0$ và phần tử này là ad-lũy linh.
3. Ma trận đơn vị $I$, hoặc bất kỳ ma trận vô hướng khác không nào: $\operatorname{ad} I = 0$, nhưng $I^j = I \ne 0$.
:::

::: answer chk:nsol-engel
1. Không. $[E_{12}, E_{23}] = E_{13}$ không nằm trong không gian sinh ấy.
2. Theo @cor:nsol-strict-triangular, $L \subseteq \mathfrak{n}_2$ trong một cơ sở thích hợp, và $\dim \mathfrak{n}_2 = 1$.
3. Có. $\mathfrak{n}_3^2 = [\mathfrak{n}_3, [\mathfrak{n}_3, \mathfrak{n}_3]] = 0$, nên $(\operatorname{ad} x)^2 y = [x, [x, y]] = 0$ với mọi $x$ và $y$.
:::

::: answer chk:nsol-lie
1. Các bội khác không của $e_1$. Nếu $v = (v_1, v_2)$ là một vectơ riêng của $E_{12}$, thì $E_{12}v = v_2 e_1$ là một bội của $v$, điều này buộc $v_2 = 0$. Mọi phần tử của $\mathfrak{b}_2$ chuyển $e_1$ thành một bội của $e_1$.
2. $U$ bất biến dưới $a$ và dưới $x$, nên $[a, x]|_U$ là hoán tử của $a|_U$ và $x|_U$. Vết của một hoán tử là $0$.
3. Không. $[\mathfrak{gl}_2, \mathfrak{gl}_2] = \mathfrak{sl}_2$, đại số này không giải được và do đó không lũy linh. Hệ quả cần $L$ giải được, và $\mathfrak{gl}_2$ thì không.
:::

::: answer chk:nsol-limits
1. $x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $y = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Khi đó $yx = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ và $xy = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, nên $[y, x] = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, và nó là $x$ theo mod $2$.
2. Không. Một vectơ riêng chung sẽ là một vectơ riêng của $J$, và $J$ không có vectơ riêng nào trong $\mathbb{R}^2$.
3. $(e + f)^2 = I$, nên $e + f$ không lũy linh. Nó có các trị riêng $1$ và $-1$, nên nó liên hợp với $h$, và $\operatorname{ad}(e + f)$ có các trị riêng $2, 0, -2$. Vậy nó không ad-lũy linh.
:::

::: answer chk:nsol-low-dimension
1. Ở mục 4, với $\mu = 1$. Ở đó $\operatorname{ad} x$ là ánh xạ đồng nhất trên $D$.
2. $Z(L_\mu) = 0$. Nếu $u = ax + by + cz$ nằm trong tâm, thì $[x, u] = by + \mu cz = 0$ cho $b = c = 0$, và $[u, y] = ay = 0$ cho $a = 0$.
3. Đại số abel và đại số Heisenberg. Các đại số khác có dãy tâm dưới dừng ở $[L, L] \ne 0$.
:::

::: answer chk:nsol-semisimple
1. Không. $L_\mu$ giải được, vì $[L_\mu, L_\mu]$ là abel. Vậy $\operatorname{Rad} L_\mu = L_\mu$.
2. $\operatorname{Rad} L = \mathbb{C}z$. Đường thẳng $\mathbb{C}z$ là một iđêan abel, và ảnh của $\operatorname{Rad} L$ trong $L/\mathbb{C}z \cong \mathfrak{sl}_2$ là một iđêan giải được, nên nó là $0$.
3. $Z(L)$ là một iđêan abel của $L$, nên nó là $0$ theo @prop:nsol-no-abelian.
:::

::: solution exr:nsol-derived-b3
Đại số $\mathfrak{b}_3$ có cơ sở $E_{11}, E_{22}, E_{33}, E_{12}, E_{13}, E_{23}$. Mọi móc có đường chéo $0$, nên $\mathfrak{b}_3^{(1)} \subseteq \mathfrak{n}_3$. Ngoài ra $[E_{11}, E_{12}] = E_{12}$, $[E_{11}, E_{13}] = E_{13}$ và $[E_{22}, E_{23}] = E_{23}$, nên $\mathfrak{b}_3^{(1)} = \mathfrak{n}_3$, với cơ sở $E_{12}, E_{13}, E_{23}$. Trong $\mathfrak{n}_3$ móc khác không duy nhất của các vectơ cơ sở là $[E_{12}, E_{23}] = E_{13}$, nên $\mathfrak{b}_3^{(2)} = kE_{13}$. Khi đó $\mathfrak{b}_3^{(3)} = [kE_{13}, kE_{13}] = 0$. Các số chiều là $6, 3, 1, 0$. Các số hạng $kE_{13}$ và $0$ là abel. Các số hạng $\mathfrak{b}_3$ và $\mathfrak{n}_3$ thì không.
:::

::: solution exr:nsol-lower-central-n4
Theo quy tắc về mức, $\mathfrak{n}_4^i \subseteq N_{i+1}$. Số hạng $\mathfrak{n}_4^0 = N_1$ có cơ sở $E_{12}, E_{13}, E_{14}, E_{23}, E_{24}, E_{34}$. Vì $E_{13} = [E_{12}, E_{23}]$, $E_{24} = [E_{23}, E_{34}]$ và $E_{14} = [E_{12}, E_{24}]$, ta được $\mathfrak{n}_4^1 = N_2$, với cơ sở $E_{13}, E_{14}, E_{24}$. Tiếp theo $E_{14} = [E_{12}, E_{24}]$ nằm trong $[N_1, N_2]$, nên $\mathfrak{n}_4^2 = N_3 = kE_{14}$. Cuối cùng $\mathfrak{n}_4^3 \subseteq N_4 = 0$. Các số chiều là $6, 3, 1, 0$.

Dãy dẫn xuất bắt đầu theo cùng cách, với $\mathfrak{n}_4^{(1)} = N_2$. Nhưng $\mathfrak{n}_4^{(2)} = [N_2, N_2] \subseteq N_4 = 0$. Vậy dãy dẫn xuất có các số chiều $6, 3, 0$ và ngắn hơn.
:::

::: solution exr:nsol-b2
1. $[\mathfrak{b}_2, \mathfrak{b}_2] = kE_{12}$, vì mọi móc có đường chéo $0$ và $[E_{11}, E_{12}] = E_{12}$. Khi đó $L^{(2)} = 0$, nên dãy dẫn xuất có các số chiều $3, 1, 0$, và $L$ giải được. Với dãy tâm dưới, $L^1 = kE_{12}$ và $L^2 = [L, kE_{12}]$ chứa $[E_{11}, E_{12}] = E_{12}$. Vậy $L^i = kE_{12}$ với mọi $i \ge 1$, các số chiều là $3, 1, 1, \dots$, và $L$ không lũy linh.
2. $\operatorname{ad} E_{11}$ chuyển $E_{11} \mapsto 0$, $E_{12} \mapsto E_{12}$ và $E_{22} \mapsto 0$. Ma trận của nó là $\operatorname{diag}(0, 1, 0)$, với trị riêng $1$. Vậy $E_{11}$ không ad-lũy linh. Điều này khớp với @thm:nsol-engel: vì $L$ không lũy linh, có một phần tử không ad-lũy linh, và $E_{11}$ là một phần tử như thế.
:::

::: solution exr:nsol-ad-h
Từ $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$, các ma trận trong cơ sở $e, h, f$ là

$$
\operatorname{ad} e = \begin{pmatrix} 0 & -2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}, \quad \operatorname{ad} h = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{pmatrix}, \quad \operatorname{ad} f = \begin{pmatrix} 0 & 0 & 0 \\ -1 & 0 & 0 \\ 0 & 2 & 0 \end{pmatrix}.
$$

Các ánh xạ $\operatorname{ad} e$ và $\operatorname{ad} f$ là tam giác ngặt, nên chúng lũy linh, với $(\operatorname{ad} e)^3 = (\operatorname{ad} f)^3 = 0$. Chẳng hạn $f \mapsto h \mapsto -2e \mapsto 0$. Ánh xạ $\operatorname{ad} h$ có trị riêng $2 \ne 0$, nên $h$ không ad-lũy linh. Theo @thm:nsol-engel, $\mathfrak{sl}_2$ không lũy linh.
:::

::: solution exr:nsol-solvable-closed
1. $K^0 = K \subseteq L = L^0$, và nếu $K^i \subseteq L^i$, thì $K^{i+1} = [K, K^i] \subseteq [L, L^i] = L^{i+1}$. Với một đồng cấu $\pi$, $\pi([A, B]) = [\pi A, \pi B]$ cho các không gian con $A$ và $B$, nên bằng quy nạp $\pi(L^{i+1}) = [\pi L, \pi(L^i)] = [\pi L, (\pi L)^i] = (\pi L)^{i+1}$. Nếu $L^n = 0$, thì $K^n = 0$ và $(\pi L)^n = 0$. Một thương $L/I$ là ảnh của ánh xạ $L \to L/I$.
2. $J = kE_{12}$ là abel, do đó lũy linh. Trong $\mathfrak{b}_2/J$ mọi móc nằm trong $J$, nên thương là abel có số chiều $2$ và lũy linh. Nhưng $\mathfrak{b}_2$ không lũy linh, theo @exr:nsol-b2.
3. $Z(\mathfrak{b}_2) = kI$, theo @exr:nsol-center. Mọi không gian con của $Z(L)$ là một iđêan, nên các iđêan ấy là $0$ và $kI$. Thương $L/0 = \mathfrak{b}_2$ không lũy linh. Trong $L/kI$ các lớp $\bar{E}_{11}$ và $\bar{E}_{12}$ tạo thành một cơ sở, và $[\bar{E}_{11}, \bar{E}_{12}] = \bar{E}_{12} \ne 0$. Vậy $L/kI$ là đại số với $[x, y] = y$, không lũy linh. Điều này khớp với @prop:nsol-center, phần 2: nếu $L/kI$ lũy linh, thì $L/Z(L)$ lũy linh, và $L$ cũng vậy.
:::

::: solution exr:nsol-center
1. Cho $z \in Z(\mathfrak{n}_n)$. Ma trận $zE_{i,i+1}$ có cột $i$ của $z$ ở cột $i + 1$ và $0$ ở mọi chỗ khác. Ma trận $E_{i,i+1}z$ có hàng $i + 1$ của $z$ ở hàng $i$ và $0$ ở mọi chỗ khác. So sánh các phần tử $(r, i+1)$ với $r \ne i$: $z_{ri} = 0$. Phần tử $(i, i+1)$ cho $z_{ii} = z_{i+1,i+1}$, và cả hai đều là $0$. Vậy các cột từ $1$ đến $n - 1$ của $z$ là $0$. Tương tự, so sánh hàng $i$ cho biết các hàng từ $2$ đến $n$ là $0$. Vậy $z \in kE_{1n}$. Ngược lại $E_{ij}E_{1n} = 0$ và $E_{1n}E_{ij} = 0$ với $i < j$, vì $j \ne 1$ và $i \ne n$.
2. Cho $z \in Z(\mathfrak{b}_n)$. Với $j \ne i$, phần tử $(i, j)$ của $[E_{ii}, z]$ là $z_{ij}$, nên $z$ là ma trận đường chéo. Khi đó $[z, E_{i,i+1}] = (z_{ii} - z_{i+1,i+1})E_{i,i+1} = 0$, nên mọi phần tử đường chéo bằng nhau và $z \in kI$. Các ma trận vô hướng nằm trong tâm.
3. $\mathfrak{b}_2$ có $Z(\mathfrak{b}_2) = kI \ne 0$ và không lũy linh.
4. Theo quy tắc về mức và @ex:nsol-nilpotent-examples, $\mathfrak{n}_n^i \subseteq N_{i+1}$. Với chiều ngược lại dùng quy nạp theo $i$, từ $\mathfrak{n}_n^0 = N_1$. Nếu $\mathfrak{n}_n^i = N_{i+1}$, một đơn vị ma trận $E_{ab}$ có mức ít nhất $i + 2$ là $[E_{a,a+1}, E_{a+1,b}]$ với $E_{a+1,b} \in N_{i+1}$. Vậy $N_{i+2} \subseteq \mathfrak{n}_n^{i+1}$, và $\mathfrak{n}_n^i = N_{i+1}$ với mọi $i$. Số hạng khác không cuối cùng là $N_{n-1} = kE_{1n} = Z(\mathfrak{n}_n)$. Trong $L = \mathfrak{n}_3 \oplus kc$ với $c$ nằm trong tâm, $L^1 = kE_{13}$ và $L^2 = 0$. Số hạng khác không cuối cùng là $kE_{13}$, nhưng $Z(L)$ là không gian sinh bởi $E_{13}$ và $c$.
:::

::: solution exr:nsol-ad-of-nilpotent
1. Chứng minh của @lem:nsol-ad-of-nilpotent cho

$$
(\operatorname{ad} x)^j y = \sum_{i=0}^{j} (-1)^{j-i} \binom{j}{i} x^i y x^{j-i}.
$$

Ở đây $x^2 = E_{13}$ và $x^3 = 0$. Với $j = 4$ số hạng duy nhất với $i \le 2$ và $4 - i \le 2$ là $i = 2$. Nó cho $\binom{4}{2} x^2 E_{31} x^2 = 6E_{13}E_{31}E_{13} = 6E_{13}$. Vậy $(\operatorname{ad} x)^4 \ne 0$, trong khi $(\operatorname{ad} x)^5 = 0$ theo bổ đề với $n = 3$.

2. Giờ $x^{n-1} = E_{1n}$ và $x^n = 0$. Với $j = 2n - 2$, số hạng duy nhất với $i \le n - 1$ và $j - i \le n - 1$ là $i = n - 1$, với dấu $(-1)^{n-1}$. Nó cho $(-1)^{n-1}\binom{2n-2}{n-1} E_{1n}E_{n1}E_{1n} = (-1)^{n-1}\binom{2n-2}{n-1} E_{1n}$. Với $n = 2, 3, 4, 5$ các hệ số là $-2, 6, -20, 70$. Vậy $(\operatorname{ad} x)^{2n-2} \ne 0$ trên $\mathbb{Q}$.
:::

::: solution exr:nsol-sl2-nilpotent-basis
1. Có $n(n-1)$ ma trận $E_{ij}$ với $i \ne j$ và $n - 1$ ma trận $u_i = h_i + E_{i,i+1} - E_{i+1,i}$, nên có tất cả $n^2 - 1 = \dim \mathfrak{sl}_n$. Chúng độc lập. Trong một hệ thức, phần đường chéo là một tổ hợp của các $h_i$ độc lập, nên các hệ số của các $u_i$ là $0$. Khi đó các hệ số của các $E_{ij}$ là $0$. Mỗi $E_{ij}$ với $i \ne j$ có bình phương $0$. Ma trận $u_i$ là khối $\begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}$ ở các hàng và cột $i$ và $i + 1$, và khối này có bình phương $0$.
2. Không gian sinh bởi $E_{12}$, $E_{21}$ và $h_1$ là một bản sao của $\mathfrak{sl}_2$, không giải được. Theo @prop:nsol-solvable-closed, $\mathfrak{sl}_n$ không giải được, nên nó không lũy linh theo @prop:nsol-nilpotent-solvable. Phần tử $h_1$ có $[h_1, E_{12}] = 2E_{12}$, nên nó không ad-lũy linh.
3. Một ma trận lũy linh có đa thức đặc trưng $t^n$, nên vết của nó là $0$. Vậy mọi ma trận lũy linh nằm trong $\mathfrak{sl}_n \ne \mathfrak{gl}_n$, và chúng không sinh ra $\mathfrak{gl}_n$.
:::

::: solution exr:nsol-irreducible-one
1. Một môđun có số chiều $1$ là một đồng cấu $\rho \colon L \to \mathfrak{gl}_1 = \mathbb{C}$, và $\mathfrak{gl}_1$ là abel. Vậy $\rho(E_{12}) = \rho([E_{11}, E_{12}]) = [\rho(E_{11}), \rho(E_{12})] = 0$. Ngược lại, cho trước $(a, b)$, đặt $\rho(E_{11}) = a$, $\rho(E_{22}) = b$ và $\rho(E_{12}) = 0$. Các móc $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{12}] = -E_{12}$ và $[E_{11}, E_{22}] = 0$ đều chuyển thành $0 = 0$, nên $\rho$ là một đồng cấu.
2. $\mathfrak{b}_2$ giải được, nên theo @cor:nsol-irreducible-one mỗi môđun bất khả quy hữu hạn chiều có số chiều $1$, và phần 1 mô tả nó.
3. Đường thẳng $\mathbb{C}e_1$ là một môđun con, nên $\mathbb{C}^2$ không bất khả quy. Một môđun con có số chiều $1$ là một đường thẳng các vectơ riêng chung, và theo @chk:nsol-lie đường thẳng duy nhất như thế là $\mathbb{C}e_1$. Vậy $\mathbb{C}^2$ không phải là tổng của hai đường thẳng như thế.
:::

::: solution exr:nsol-dim-three-series
Theo thứ tự của @prop:nsol-dim-three, với $\mu \ne 0$:

| Đại số | Dãy dẫn xuất | Dãy tâm dưới | $\dim Z(L)$ |
| --- | --- | --- | --- |
| abel | 3, 0 | 3, 0 | 3 |
| Heisenberg | 3, 1, 0 | 3, 1, 0 | 1 |
| $[x, y] = y$ cộng thêm một đường thẳng | 3, 1, 0 | 3, 1, 1 | 1 |
| $L_\mu$ | 3, 2, 0 | 3, 2, 2 | 0 |
| khối Jordan | 3, 2, 0 | 3, 2, 2 | 0 |
| $\mathfrak{sl}_2$ | 3, 3 | 3, 3 | 0 |

Với $L_\mu$ và đại số khối Jordan, $L^2 = [L, D] = \operatorname{ad} x(D) = D$, vì $\operatorname{ad} x|_D$ khả nghịch. Mọi đại số trừ $\mathfrak{sl}_2$ đều giải được. Chỉ đại số abel và đại số Heisenberg lũy linh. Bài kiểm tra `TestDimThree` kiểm tra các con số này, với $\mu = 3$.
:::

::: solution exr:nsol-compute-series
Các hàm cho các danh sách sau.

| $n$ | dãy dẫn xuất của $\mathfrak{b}_n$ | dãy tâm dưới của $\mathfrak{n}_n$ | dãy dẫn xuất của $\mathfrak{n}_n$ |
| --- | --- | --- | --- |
| 3 | 6, 3, 1, 0 | 3, 1, 0 | 3, 1, 0 |
| 4 | 10, 6, 3, 0 | 6, 3, 1, 0 | 6, 3, 0 |
| 5 | 15, 10, 6, 1, 0 | 10, 6, 3, 1, 0 | 10, 6, 1, 0 |
| 6 | 21, 15, 10, 3, 0 | 15, 10, 6, 3, 1, 0 | 15, 10, 3, 0 |

Dãy tâm dưới của $\mathfrak{b}_n$ dừng ở $\mathfrak{n}_n$, với các số chiều $6, 3, 3$, rồi $10, 6, 6$, rồi $15, 10, 10$, rồi $21, 15, 15$. Độ dài dẫn xuất của $\mathfrak{n}_n$ nhỏ hơn độ dài tâm dưới của nó với $n = 4, 5, 6$. Với $n = 3$ cả hai đều là $2$.
:::

::: solution exr:nsol-lean
```lean
import Mathlib

example (K L : Type*) [Field K] [LieRing L] [LieAlgebra K L] [FiniteDimensional K L]
    (h : ∀ x : L, IsNilpotent (LieAlgebra.ad K L x)) : LieRing.IsNilpotent L := by
  exact (LieAlgebra.isNilpotent_iff_forall (R := K)).mpr h
```

Tên `LieAlgebra.isNilpotent_iff_forall` là @thm:nsol-engel trong Mathlib. Đối số `(R := K)` nêu tên trường, điều Lean không tìm được từ mục tiêu.
:::

::: solution exr:nsol-engel-common
1. Với $a \in K$, $\operatorname{ad} a$ chuyển $L$ vào $L$ và $K$ vào $K$, nên nó tác động lên $L/K \ne 0$. Theo @lem:nsol-ad-of-nilpotent, $\operatorname{ad} a$ lũy linh trên $\mathfrak{gl}(V)$, nên nó lũy linh trên $L/K$. Ảnh của $K$ trong $\mathfrak{gl}(L/K)$ là một đại số Lie gồm các ánh xạ lũy linh có số chiều nhiều nhất $\dim K < \dim L$. Bằng quy nạp nó triệt tiêu một lớp khác không $y + K$ nào đó. Vậy $y \notin K$ và $[a, y] \in K$ với mọi $a \in K$.
2. Nếu $L \ne 0$, lấy $K_1 = kx$ với một $x \ne 0$ nào đó. Nếu $K_i \ne L$, phần 1 cho $y \notin K_i$ với $[y, K_i] \subseteq K_i$. Khi đó $K_{i+1} = K_i + ky$ đóng với móc, và $K_i$ là một iđêan của nó. Số chiều tăng thêm $1$ ở mỗi bước, nên dãy đi đến $L$.
3. Nếu $L = 0$, mọi vectơ khác không đều được. Nếu không, $W_0 = V \ne 0$. Cho $W_i \ne 0$ và $K_{i+1} = K_i + ky$. Với $w \in W_i$ và $a \in K_i$, $a(yw) = y(aw) - [y, a]w = 0$, vì $[y, a] \in K_i$. Vậy $y$ chuyển $W_i$ vào $W_i$. Nó lũy linh ở đó, nên nó triệt tiêu một $w \ne 0$ nào đó trong $W_i$. Vectơ $w$ này bị $K_i$ và $y$ triệt tiêu, nên $w \in W_{i+1}$. Cuối cùng $W_m \ne 0$, và mọi vectơ khác không của $W_m$ bị $L$ triệt tiêu.
:::

::: solution exr:nsol-invariance
1. Chứng minh của @lem:nsol-invariance chỉ dùng đặc số ở dòng cuối cùng. Ở đó $m = \dim U \le n < p$ và $m \ge 1$, nên $m \ne 0$ trong $k$, và $m\lambda([a, x]) = 0$ vẫn cho $\lambda([a, x]) = 0$.
2. Chứng minh của @thm:nsol-lie dùng ba điều. Một $L \ne 0$ giải được có một iđêan $K$ có đối chiều $1$, điều này đúng trên mọi trường. Bổ đề đúng theo phần 1, vì mọi đại số con tác động lên cùng một $V$. Và mọi ánh xạ của một không gian $W \ne 0$ có một vectơ riêng, vì $k$ đóng đại số. Vậy cùng phép quy nạp ấy vẫn đúng.
3. Trên bao đóng đại số của $\mathbb{F}_p$, @prop:nsol-char-p cho một đại số con giải được của $\mathfrak{gl}(V)$ với $\dim V = p$ và không có vectơ riêng chung.
:::

::: solution exr:nsol-char-p
1. Ở đây $x e_i = e_{i+1}$ với các chỉ số theo mod $5$, nên $x^5 = 1$. Một trị riêng $c$ của $x$ có $c^5 = 1$, và $c^5 - 1 = (c - 1)^5$ trong $\mathbb{F}_5$, nên $c = 1$. Vectơ $v = \sum v_i e_i$ có $xv = \sum v_{i-1} e_i$. Vậy $xv = v$ có nghĩa là $v_0 = v_1 = \dots = v_4$, và các vectơ riêng của $x$ là các bội khác không của $u = e_0 + e_1 + e_2 + e_3 + e_4$. Các trị riêng $0, 1, 2, 3, 4$ của $y$ phân biệt, nên các vectơ riêng của $y$ là các bội khác không của năm vectơ $e_i$. Vectơ $u$ có năm tọa độ khác không, nên nó không phải là một bội của $e_i$ nào, và không có vectơ riêng nào chung. Hàm Go `CommonEigenvectorsMod` tìm ra cùng các đường thẳng ấy.
2. Cho $W \ne 0$ là một môđun con. Nó bất biến dưới $y$, và $y$ là ánh xạ chéo với các trị riêng phân biệt, nên $W$ được sinh bởi các $e_i$ mà nó chứa. Vậy có một $e_i \in W$. Khi đó $x$ cho $e_{i+1}, e_{i+2}, \dots$, mọi chỉ số lấy theo mod $p$, nên $W = k^p$. Môđun này bất khả quy có số chiều $p > 1$, mặc dù $L$ giải được.
3. Vì $\operatorname{ad} y$ là một phép suy dẫn, $[y, x^j] = [y, x]x^{j-1} + x[y, x^{j-1}] = x^j + (j - 1)x^j = jx^j$ bằng quy nạp. Một hoán tử có vết $0$, nên $j\operatorname{tr}(x^j) = 0$ và $\operatorname{tr}(x^j) = 0$ với $j \ge 1$. Vậy các tổng lũy thừa của các trị riêng của $x$ là $0$. Theo hằng đẳng thức Newton mọi hệ số của đa thức đặc trưng trừ hệ số cao nhất đều là $0$, nên nó là $t^n$ và $x$ lũy linh. Trong đặc số $p$ lập luận hỏng ở hai chỗ: $j\operatorname{tr}(x^j) = 0$ không nói gì với $j = p$, và hằng đẳng thức Newton chia cho các số nguyên đến $n$. Thật vậy phép dịch của $k^p$ có $\operatorname{tr}(x^j) = 0$ với mọi $j \ge 1$, vì $x^j$ dời mọi $e_i$ khi $p$ không chia hết $j$, và $x^j = 1$ với vết $p = 0$ trong trường hợp còn lại. Nhưng nó không lũy linh.
:::

::: solution exr:nsol-no-abelian
1. Một iđêan lũy linh thì giải được, nên nó nằm trong $\operatorname{Rad} L$. Vậy nếu $L$ nửa đơn, iđêan lũy linh duy nhất của nó là $0$. Ngược lại, một iđêan abel thì lũy linh. Nếu không có iđêan lũy linh khác không, thì không có iđêan abel khác không, và $L$ nửa đơn theo @prop:nsol-no-abelian.
2. $[b, E_{12}] \in kE_{12}$ và $[b, I] = 0$ với $b \in \mathfrak{b}_2$, nên $N$ là một iđêan, và nó là abel, do đó lũy linh. Cho $J$ là một iđêan lũy linh. Nếu $E_{12} \notin J$, thì $[\mathfrak{b}_2, J] \subseteq J \cap kE_{12} = 0$, nên $J \subseteq Z(\mathfrak{b}_2) = kI \subseteq N$. Nếu $E_{12} \in J$ và $J \ne kE_{12}$, thì $J \ne \mathfrak{b}_2$, vì $\mathfrak{b}_2$ không lũy linh. Vậy $J$ được sinh bởi $E_{12}$ và một $v = aE_{11} + bE_{22}$ nào đó. Khi đó $[v, E_{12}] = (a - b)E_{12}$. Nếu $a \ne b$, $J$ là đại số với $[x, y] = y$, không lũy linh. Vậy $a = b$ và $J = N$. Ở đây $\operatorname{Rad} \mathfrak{b}_2 = \mathfrak{b}_2$ lớn hơn $N$.
:::

::: solution exr:nsol-weakly-closed
Với một tập con $S \subseteq W$, $S^*$ là một đại số kết hợp không có đơn vị. Với $a \in W$, $\{a\}^*$ là không gian sinh bởi các lũy thừa của $a$, và nó lũy linh. Trong các tập con $S$ của $W$ với $S^*$ lũy linh, chọn một tập có $A = S^*$ với số chiều lớn nhất. Cho $A^N = 0$. Nếu $W \subseteq A$, thì $W^* = A$ và ta xong. Vậy giả sử một $b_0 \in W$ nào đó không nằm trong $A$, và đặt $S_0 = W \cap A$. Khi đó $S_0^* = A$.

Bước 1. Ta tìm $b \in W$ với $b \notin A$ và $ba + \gamma ab \in A$ cho mọi $a \in S_0$, với $\gamma = \gamma(b, a)$. Nếu $b_0$ không được, chọn $a_1 \in S_0$ với $b_1 = b_0 a_1 + \gamma_1 a_1 b_0 \notin A$. Khi đó $b_1 \in W$, vì $W$ đóng yếu. Lặp lại với $b_1$. Bằng quy nạp, $b_j$ nằm trong tổng của các không gian $A^i b_0 A^{j - i}$, trong đó $A^0 b_0 A^j$ nghĩa là $b_0 A^j$. Với $j \ge 2N - 1$, mỗi số hạng có $i \ge N$ hoặc $j - i \ge N$, nên $b_j = 0 \in A$. Vậy quá trình dừng ở một $b = b_j \notin A$ nào đó có tính chất ấy.

Bước 2. Khi đó $bA \subseteq Ab + A$. Thật vậy $A$ được sinh bởi các tích $a_1 \cdots a_r$ với $a_i \in S_0$, và $ba_1 = -\gamma a_1 b + c$ với $c \in A$. Bằng quy nạp theo $r$, $ba_1 \cdots a_r = -\gamma a_1 (b a_2 \cdots a_r) + c a_2 \cdots a_r \in Ab + A$. Từ đó $bA^i \subseteq A^i b + A^i$ với mọi $i \ge 1$.

Bước 3. Đặt $V_i = A^i V$, với $V_0 = V$. Khi đó $V = V_0 \supseteq V_1 \supseteq \dots \supseteq V_N = 0$, $A$ chuyển $V_i$ vào $V_{i+1}$, và $bV_i \subseteq A^i bV + A^i V \subseteq V_i$ theo bước 2. Giữa $V_{i+1}$ và $V_i$, đặt các không gian $V_{i+1} + b^j V_i$ với $j = 0, 1, 2, \dots$. Vì $b$ lũy linh, chúng giảm từ $V_i$ đến $V_{i+1}$. Ta được một dãy không gian con từ $V$ đến $0$, và mỗi phần tử của $S_0 \cup \{b\}$ chuyển mỗi không gian của dãy vào không gian kế tiếp. Nếu dãy có $M$ bước, mọi tích của $M$ phần tử như thế là $0$. Vậy $(S_0 \cup \{b\})^*$ lũy linh. Nó chứa $A$ và $b \notin A$, nên nó lớn hơn $A$. Điều này mâu thuẫn với cách chọn $A$. Vậy $W \subseteq A$ và $W^*$ lũy linh.

Với @thm:nsol-engel-common, cho $W = L \subseteq \mathfrak{gl}(V)$, một tập các ánh xạ lũy linh với $ab - ba \in L$, nên $\gamma = -1$ dùng được. Cho $A = W^*$ và cho $i$ lớn nhất với $A^i V \ne 0$. Khi đó $A$ triệt tiêu $A^i V$. Với @thm:nsol-engel, lấy $W = \operatorname{ad} L$. Khi đó $(W^*)^N = 0$ cho $\operatorname{ad} x_1 \cdots \operatorname{ad} x_N = 0$ với mọi $x_i \in L$, nên $L^N = 0$.
:::

::: solution exr:nsol-vector-fields
1. Gọi $D_p$ là ánh xạ $u \mapsto pu'$ của $\mathbb{C}[x]$. Khi đó $D_p D_q u - D_q D_p u = p(qu')' - q(pu')' = (pq' - p'q)u'$, nên $[D_p, D_q] = D_{pq' - p'q}$. Ánh xạ $p\,\partial \mapsto D_p$ tuyến tính và là đơn ánh, vì $D_p(x) = p$. Vậy móc này khớp với hoán tử của các ánh xạ, và đồng nhất thức Jacobi đúng. Các trường $x^j\,\partial$ độc lập, nên số chiều là vô hạn.
2. $[e, h] = [\partial, -2x\,\partial] = -2\,\partial = -2e$, $[e, f] = [\partial, -x^2\,\partial] = -2x\,\partial = h$, và $[h, f] = [-2x\,\partial, -x^2\,\partial] = 2(2x^2 - x^2)\,\partial = 2x^2\,\partial = -2f$. Đây là các móc của $\mathfrak{sl}_2$, và $e, h, f$ độc lập.
3. Cho $L$ là một đại số con có số chiều $n$, và cho $D$ là tập các bậc của các đa thức $p$ với $p\,\partial \in L$ và $p \ne 0$. Phép rút gọn theo hàng bằng các hạng tử cao nhất cho một cơ sở có các bậc phân biệt, nên $D$ có $n$ phần tử. Nếu $p = x^a + \dots$ và $q = x^b + \dots$, thì $pq' - p'q = (b - a)x^{a+b-1} + \dots$. Vậy nếu $a, b \in D$ và $a \ne b$, thì $a + b - 1 \in D$. Gọi $m$ là phần tử lớn nhất của $D$. Nếu một $a \in D$ nào đó có $2 \le a < m$, thì $a + m - 1 > m$ nằm trong $D$, điều này không thể. Vậy $D \subseteq \{0, 1, m\}$, và $n \le 3$.
:::

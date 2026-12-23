---
title: "Lời giải"
source: content/A9-lie-algebras/04-killing-form/solutions.md
source_hash: "7f6fb511"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kill-opening
1. $\operatorname{ad} e$ đưa $f \mapsto h$, $h \mapsto -2e$ và $e \mapsto 0$. Vậy $(\operatorname{ad} e)^2$ đưa $f$ đến $-2e$ và đưa $e$, $h$ đến $0$. Phần tử khác không duy nhất của nó là $-2$, ở hàng của $e$ và cột của $f$. Đường chéo bằng $0$.
2. $\kappa(e + f, e + f) = 2\kappa(e, f) = 8$ và $\kappa(e - f, e - f) = -2\kappa(e, f) = -8$.
3. Trong cơ sở $x$, $y$, $\operatorname{ad} x = \operatorname{diag}(0, 1)$, và $\operatorname{ad} y$ đưa $x \mapsto -y$ và $y \mapsto 0$. Vậy $\kappa(x, x) = 1$, và $\kappa(x, y) = \kappa(y, y) = 0$. Ma trận là $\operatorname{diag}(1, 0)$.
:::

::: answer chk:kill-trace-forms
1. Các ánh xạ $x_V$ và $y_V$ là các số, nên chúng giao hoán, và $[x, y]_V = x_Vy_V - y_Vx_V = 0$. Vậy $z_V = 0$ với mỗi $z \in [L, L]$.
2. Với $z \in Z(L)$, $\operatorname{ad} z = 0$. Vậy $\kappa(z, y) = 0$ với mọi $y$.
3. Có. Nếu $U \supseteq [L, L]$, thì $[L, U] \subseteq [L, L] \subseteq U$. Trong $\mathfrak{b}_2$, $[L, L] = kE_{12}$. Vậy không gian sinh bởi $E_{11}$ và $E_{12}$ là một iđêan, và nó không phải là $\operatorname{rad} \kappa$, vì $\kappa(E_{11}, E_{11}) = 1$.
:::

::: answer chk:kill-computing
1. $h^2 = E_{11} + E_{22}$, nên $\kappa(h, h) = 2n \cdot 2 = 4n$.
2. Với $n \equiv 4$ modulo $5$. Ở đó $2n + 2 = 0$ trong $\mathbb{F}_5$. Với các $n$ khác dạng không bằng $0$: với $x = E_{11} - E_{n+1,n+1}$, $\operatorname{tr}(x^2) = 2$.
3. Cho $x_1 = x$ và $x_2 = y$. $c_{1a}^b$ khác không duy nhất là $c_{12}^2 = 1$. Vậy tổng có một số hạng khác không, $c_{12}^2c_{12}^2 = 1$.
:::

::: answer chk:kill-solvability
1. $E = 2\mathbb{Q} = \mathbb{Q}$, và $f$ được xác định bởi số hữu tỉ $f(2)$, số này có thể là bất kỳ. Với $f(2) = 1$, $y = \operatorname{diag}(1, -1)$.
2. Không, vì $\operatorname{tr}(E_{11}^2) = 1$. Không có mâu thuẫn: $[L, L] = 0$, và mệnh đề chỉ nói về $x \in [L, L]$.
3. Cho $h = E_{11} - E_{22} = [E_{12}, E_{21}]$. Khi đó $h \in [L, L]$ và $\kappa(h, h) = 4n \neq 0$. Theo @prop:kill-solvable-converse, $\mathfrak{sl}_n$ không giải được.
:::

::: answer chk:kill-semisimplicity
1. $\kappa(t, t) = 1 + 1 = 2$. Không gian sinh bởi $u$ và $v$ là một iđêan abel, nên nó nằm trong $\operatorname{rad} \kappa$ theo @lem:kill-abelian-ideal. Hạng là $1$, và $L$ không nửa đơn.
2. Với $z \in Z(L)$, $\operatorname{ad} z = 0$, nên $z \in \operatorname{rad} \kappa = 0$.
3. Có. Hạt nhân của nó là $Z(L) = 0$.
:::

::: answer chk:kill-simple-ideals
1. Cho $I$ là iđêan có số chiều $3$. Theo @lem:kill-split, $I$ là nửa đơn. Mỗi iđêan đơn của nó có số chiều ít nhất là $3$, nên $I$ là đơn. Điều tương tự đúng cho $I^{\perp}$, vốn cũng có số chiều $3$. Vậy $L$ có hai iđêan đơn và $2^2 = 4$ iđêan.
2. Các iđêan duy nhất là $0$ và $L$. Ngoài ra $L$ không abel, vì nếu không thì $\operatorname{Rad} L = L \neq 0$. Vậy $L$ là đơn.
3. Hạt nhân của $\varphi$ là $0$ hoặc $L$. Nếu nó là $0$, thì $L$ đẳng cấu với một đại số con của $K$, nên nó giải được. Nhưng $\operatorname{Rad} L = 0 \neq L$. Vậy hạt nhân là $L$.
:::

::: answer chk:kill-derivations
1. $\operatorname{ad} h$ có ma trận $\operatorname{diag}(2, 0, -2)$. Cho $D$ là một phép suy dẫn chéo. Theo @thm:kill-derivations-inner, $D = \operatorname{ad} x$, và $[x, h] = Dh$ là một bội của $h$. Với $x = \alpha e + \beta h + \gamma f$, $[x, h] = -2\alpha e + 2\gamma f$, nên $\alpha = \gamma = 0$. Vậy $D = \beta \operatorname{ad} h = \beta \operatorname{diag}(2, 0, -2)$.
2. $D = \operatorname{ad} x$ với $x \in L = [L, L]$. Vậy $D$ là một tổng các hoán tử $[\operatorname{ad} u, \operatorname{ad} v]$, vốn có vết $0$.
3. Mọi ánh xạ tuyến tính của $k^2$ là một phép suy dẫn, vì mọi móc bằng $0$. Phép suy dẫn trong duy nhất là $0$. Vậy ánh xạ đồng nhất là một ví dụ.
:::

::: answer chk:kill-real-forms
1. Hai thừa số là các iđêan và trực giao với nhau, nên các ký số cộng lại: $(0, 3) + (2, 1) = (2, 4)$.
2. Không cho cả hai. Ký số của $\mathfrak{sl}_2(\mathbb{C})$ trên $\mathbb{R}$ là $(3, 3)$. Ký số của $\mathfrak{so}_4$ là $(0, 6)$, và ký số của $\mathfrak{sl}_2(\mathbb{R}) \times \mathfrak{sl}_2(\mathbb{R})$ là $(4, 2)$.
3. Một phần tử dương, không có phần tử âm và hai số không, vì $\kappa(x, x) = (x_{11} - x_{22})^2$.
:::

## Bài tập

::: solution exr:kill-b2
Từ các móc của @ex:kill-b2,
$$ \operatorname{ad} E_{11} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \operatorname{ad} E_{22} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -1 \end{bmatrix}, \qquad \operatorname{ad} E_{12} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ -1 & 1 & 0 \end{bmatrix} . $$
Vết của các tích là $\kappa(E_{11}, E_{11}) = \kappa(E_{22}, E_{22}) = 1$ và $\kappa(E_{11}, E_{22}) = -1$. Các tích với $\operatorname{ad} E_{12}$ có đường chéo bằng không. Điều này khớp với $\kappa(x, y) = (x_{11} - x_{22})(y_{11} - y_{22})$. Căn của $\kappa$ là mặt phẳng $x_{11} = x_{22}$. Nhưng $\mathfrak{b}_2$ giải được, nên $\operatorname{Rad} \mathfrak{b}_2 = \mathfrak{b}_2$, và hai không gian không bằng nhau.
:::

::: solution exr:kill-heisenberg
1. Cho $L^i$ là dãy tâm dưới, với $L^c = 0$. Khi đó $\operatorname{ad} x$ đưa $L^i$ vào $L^{i+1}$ với mọi $x$. Vậy $\operatorname{ad} x \operatorname{ad} y$ đưa $L^i$ vào $L^{i+2}$, và nó lũy linh. Vết của nó bằng $0$.
2. Không gian sinh bởi $u$ và $v$ là một iđêan abel, nên nó nằm trong $\operatorname{rad} \kappa$ theo @lem:kill-abelian-ideal. Ánh xạ $\operatorname{ad} t$ là $\operatorname{diag}(0, 1, i)$, nên $\kappa(t, t) = 1 + i^2 = 0$. Vậy $\kappa = 0$. Nhưng $\operatorname{ad} t$ có trị riêng $1$, nên nó không lũy linh, và $L$ không lũy linh theo @thm:nsol-engel.
:::

::: solution exr:kill-so3
Ánh xạ $\operatorname{ad} u \operatorname{ad} v$ đưa $w$ đến $u \times (v \times w) = v(u \cdot w) - w(u \cdot v)$. Ánh xạ $w \mapsto v(u \cdot w)$ có ma trận $(v_iu_j)$, với vết $u \cdot v$. Ánh xạ $w \mapsto w(u \cdot v)$ là một vô hướng trên một không gian có số chiều $3$, với vết $3\, u \cdot v$. Vậy $\kappa(u, v) = -2\, u \cdot v$. Ma trận là $-2I$, với định thức $-8$.
:::

::: solution exr:kill-invariant
Cho $x$ và $z$ là các vectơ cơ sở với $[h, x] = \lambda x$ và $[h, z] = \mu z$. Theo @eq:kill-skew với $y = h$, $(\lambda + \mu)(x, z) = 0$. Các số $\lambda$ và $\mu$ nằm trong số $2$, $0$ và $-2$. Vậy mọi giá trị trên cơ sở bằng $0$, có thể trừ $(e, f)$, $(f, e)$ và $(h, h)$. Bây giờ
$$ (h, h) = ([e, f], h) = (e, [f, h]) = 2(e, f), \qquad (h, h) = -([f, e], h) = -(f, [e, h]) = 2(f, e) . $$
Vậy $(f, e) = (e, f)$ và $(h, h) = 2(e, f)$. Dạng $\kappa$ có $\kappa(e, f) = \kappa(f, e) = 4$ và $\kappa(h, h) = 8$. Vậy $(\ ,\ ) = c\kappa$ với $c = \tfrac14(e, f)$. Với dạng vết của $k^2$, $\operatorname{tr}(ef) = 1$, và $c = \tfrac14$.
:::

::: solution exr:kill-perp
1. Ta có $x \in [L, L]^{\perp}$ khi và chỉ khi $([x, y], z) = (x, [y, z]) = 0$ với mọi $y$ và $z$. Dạng không suy biến, nên điều này đúng khi và chỉ khi $[x, y] = 0$ với mọi $y$. Đó là $x \in Z(L)$. Dạng $\operatorname{tr}(xy)$ trên $\mathfrak{gl}_n$ không suy biến, vì $\operatorname{tr}(xE_{ji}) = x_{ij}$. Trong đặc số $0$, $[\mathfrak{gl}_n, \mathfrak{gl}_n] = \mathfrak{sl}_n$. Nếu $x \in \mathfrak{sl}_n^{\perp}$, thì $x_{ij} = \operatorname{tr}(xE_{ji}) = 0$ với $i \neq j$, và $x_{ii} - x_{jj} = \operatorname{tr}(x(E_{ii} - E_{jj})) = 0$. Vậy $x \in kI$. Ngược lại $\operatorname{tr}(cIy) = c\operatorname{tr} y = 0$ trên $\mathfrak{sl}_n$. Vậy $\mathfrak{sl}_n^{\perp} = kI$, và đó là tâm.
2. Với $x = \alpha e + \beta h + \gamma f$, $\kappa(x, h) = 8\beta$ và $\kappa(x, e) = 4\gamma$. Vậy $U^{\perp} = \mathbb{C}e$. Nó không phải là một iđêan, vì $[f, e] = -h$. Điều này không mâu thuẫn với @prop:kill-perp-ideal, vì $U$ không phải là một iđêan.
:::

::: solution exr:kill-sl-n
1. Cho $x = \operatorname{diag}(a_1, \dots, a_n)$ với $\sum_i a_i = 0$. Trên $\mathfrak{gl}_n$, $[x, E_{ij}] = (a_i - a_j)E_{ij}$. Trên $\mathfrak{sl}_n$, các $E_{ij}$ với $i \neq j$ có các trị riêng $a_i - a_j$, và các ma trận chéo có trị riêng $0$. Vậy
$$ \kappa(x, x) = \sum_{i,j}(a_i - a_j)^2 = 2n\sum_i a_i^2 - 2\Bigl(\sum_i a_i\Bigr)^2 = 2n\operatorname{tr}(x^2) . $$
2. Một ma trận $x$ có các trị riêng phân biệt là $gx'g^{-1}$ với $x'$ chéo. Phép liên hợp bởi $g$ là một tự đẳng cấu của $\mathfrak{sl}_n$, nên $\operatorname{ad} x$ liên hợp với $\operatorname{ad} x'$ và $\kappa(x, x) = \kappa(x', x')$. Ngoài ra $\operatorname{tr}(x^2) = \operatorname{tr}(x'^2)$. Vậy đa thức $q(x) = \kappa(x, x) - 2n\operatorname{tr}(x^2)$ bằng $0$ ở mọi chỗ mà biệt thức $\Delta(x)$ của đa thức đặc trưng khác $0$. Do đó $q\Delta = 0$ tại mọi điểm của $\mathfrak{sl}_n$, nên $q\Delta$ là đa thức không. Vì $\Delta \neq 0$ (một ma trận chéo $x$ nào đó có vết $0$ có các phần tử phân biệt), $q = 0$. Cả hai dạng đều đối xứng, và $\kappa(x, y) = \tfrac12(\kappa(x + y, x + y) - \kappa(x, x) - \kappa(y, y))$. Vậy $\kappa(x, y) = 2n\operatorname{tr}(xy)$ với mọi $x$ và $y$.
:::

::: solution exr:kill-gl-n
Theo @prop:kill-sl-n, $\kappa(x, y) = 2\operatorname{tr}((nx - (\operatorname{tr} x)I)y)$. Dạng $\operatorname{tr}(xy)$ không suy biến trên $\mathfrak{gl}_n$. Trong đặc số $2$, $\kappa = 0$ và căn là $\mathfrak{gl}_n$. Trong các trường hợp khác, $x \in \operatorname{rad} \kappa$ khi và chỉ khi $nx = (\operatorname{tr} x)I$. Nếu $n \neq 0$ trong $k$, thì $x$ là một ma trận vô hướng, và mọi $x = cI$ thỏa mãn $ncI = (nc)I$. Vậy căn là $kI$. Điều này gồm đặc số $0$ và các $p$ lẻ không chia hết $n$. Nếu số nguyên tố lẻ $p$ chia hết $n$, điều kiện là $\operatorname{tr} x = 0$, và căn là $\mathfrak{sl}_n$.

Các số chiều của $\mathfrak{sl}_n$ và $kI$ cộng lại thành $n^2$. Vậy tổng là trực tiếp và bằng $\mathfrak{gl}_n$ khi và chỉ khi $I \notin \mathfrak{sl}_n$, tức là $n \neq 0$ trong $k$. Điều này đúng trong mọi đặc số không chia hết $n$, kể cả với $p = 2$.
:::

::: solution exr:kill-real-forms
1. Ở đây $\kappa(x, x) = 2n\operatorname{tr}(x^2)$. Với một $x \neq 0$ đối xứng, $\operatorname{tr}(x^2) = \sum_{i,j} x_{ij}^2 > 0$. Với một $x \neq 0$ phản đối xứng, $\operatorname{tr}(x^2) = -\sum_{i,j} x_{ij}^2 < 0$. Nếu $x$ đối xứng và $y$ phản đối xứng, thì $\operatorname{tr}(xy) = \operatorname{tr}((xy)^{\mathsf T}) = \operatorname{tr}(y^{\mathsf T}x^{\mathsf T}) = -\operatorname{tr}(yx)$, nên $\operatorname{tr}(xy) = 0$. Mọi ma trận là tổng của một ma trận đối xứng và một ma trận phản đối xứng, và ma trận thứ hai có vết $0$. Vậy $\mathfrak{sl}_n(\mathbb{R})$ là tổng trực giao của các ma trận đối xứng có vết $0$ và các ma trận phản đối xứng. Các số chiều là $\tfrac12n(n + 1) - 1$ và $\tfrac12n(n - 1)$.
2. Trong $\mathfrak{sl}_2(\mathbb{R})$ không gian sinh bởi $h$ và $e$ là một đại số con, vì $[h, e] = 2e$. Trong $\mathfrak{so}_3 = \mathbb{R}^3$ với tích có hướng, cho $u$ và $v$ là một cơ sở của một mặt phẳng $U$. Khi đó $u \times v \neq 0$ trực giao với $U$, nên nó không nằm trong $U$. Vậy $U$ không phải là một đại số con.
:::

::: solution exr:kill-affine
Viết $x = (a, v)$ và $y = (b, w)$. Khi đó $[x, y] = (ab - ba, aw - bv)$. Vậy $V = \{(0, v)\}$ là một iđêan, và $\operatorname{ad} x$ tác động lên $V$ như $a$ và lên $L/V \cong \mathfrak{sl}_2$ như $\operatorname{ad} a$. Trong một cơ sở của $L$ mở rộng một cơ sở của $V$, ma trận của $\operatorname{ad} x \operatorname{ad} y$ có hai khối chéo, với các vết $\operatorname{tr}(ab)$ và $4\operatorname{tr}(ab)$. Vậy $\kappa(x, y) = 5\operatorname{tr}(ab)$.

Dạng $\operatorname{tr}(ab)$ không suy biến trên $\mathfrak{sl}_2$, nên $\operatorname{rad} \kappa = V$, có số chiều $2$. Iđêan $V$ là abel, nên $V \subseteq \operatorname{Rad} L$. Ảnh của $\operatorname{Rad} L$ trong $L/V \cong \mathfrak{sl}_2$ là một iđêan giải được, nên nó bằng $0$. Vậy $\operatorname{Rad} L = V$.

Vì $[\mathfrak{sl}_2, \mathfrak{sl}_2] = \mathfrak{sl}_2$, $[L, L]$ chứa mọi $(a, 0)$. Ngoài ra $[h, E_{13}] = E_{13}$ và $[h, E_{23}] = -E_{23}$. Vậy $[L, L] = L$.
:::

::: solution exr:kill-compute-sl3
Chương trình trả về ma trận của @fig:kill-gram-sl3. Phép kiểm thử `TestSL3Gram` của gói so sánh mỗi phần tử với $6\operatorname{tr}(xy)$ và kiểm tra định thức. Mọi phần tử là $0$ hoặc $\pm 6$ hoặc $12$, nên chúng bằng $0$ modulo $2$ và modulo $3$, và hạng ở đó là $0$. Modulo $5$ định thức là $-3 \cdot 6^8 \equiv -3 \neq 0$, nên hạng là $8$.
:::

::: solution exr:kill-lean
```lean
import Mathlib

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L]
    (h : ∀ x : L, ∀ y ∈ LieAlgebra.derivedSeries K L 1, killingForm K L x y = 0) :
    LieAlgebra.IsSolvable L := by
  exact LieAlgebra.isSolvable_of_killingForm_apply_lie_eq_zero h
```

Lean tìm ra trường $K$ từ kiểu của `h`. Biến thứ nhất của dạng chạy trên $L$ và biến thứ hai chạy trên $[L, L]$. Dạng đối xứng, nên đây là giả thiết của @cor:kill-solvable-killing.
:::

::: solution exr:kill-char-two
Theo @prop:kill-sl-n, $\kappa(x, y) = 6\operatorname{tr}(xy) = 0$. Cho $I$ là một iđêan abel của $\mathfrak{sl}_3$, và giả sử $x \in I$ và $x \neq 0$. Với $y \in \mathfrak{sl}_3$, $[x, y] \in I$, nên $[x, [x, y]] = 0$. Trong đặc số $2$,
$$ [x, [x, y]] = x^2y - 2xyx + yx^2 = x^2y - yx^2 = [x^2, y] . $$
Vậy $x^2$ giao hoán với mọi $E_{ij}$, $i \neq j$. Chúng sinh ra mọi ma trận, vì $E_{ii} = E_{ij}E_{ji}$. Vậy $x^2 = cI_3$ với một $c \in K$ nào đó.

Trên một bao đóng đại số cho $c = b^2$. Khi đó $(x - b)^2 = x^2 - b^2 = 0$, nên $b$ là trị riêng duy nhất của $x$, và $\operatorname{tr} x = 3b = b$. Nhưng $\operatorname{tr} x = 0$. Vậy $b = 0$ và $x^2 = 0$.

Một ma trận $3 \times 3$ $x \neq 0$ với $x^2 = 0$ có hạng $1$, và $x = gE_{12}g^{-1}$ với một $g$ khả nghịch trên $K$. Phép liên hợp bởi $g^{-1}$ là một tự đẳng cấu của $\mathfrak{sl}_3$. Nó đưa $I$ đến một iđêan abel $I'$ chứa $E_{12}$. Khi đó $I'$ cũng chứa $z = [E_{21}, E_{12}] = E_{22} - E_{11}$. Theo lập luận ở trên, áp dụng cho $I'$ và $z$, $z^2 = 0$. Nhưng $z^2 = E_{11} + E_{22} \neq 0$. Đây là một mâu thuẫn. Vậy $\mathfrak{sl}_3$ không có iđêan abel khác không, và nó nửa đơn theo @prop:nsol-no-abelian.
:::

::: solution exr:kill-trace-lemma
1. Như trước, $x = s + n$ với $s = \operatorname{diag}(a_1, \dots, a_m)$. Với $y = \operatorname{diag}(\overline{a_1}, \dots, \overline{a_m})$, $[y, E_{ij}] = (\overline{a_i} - \overline{a_j})E_{ij}$, và $\overline{a_i} - \overline{a_j} = \overline{a_i - a_j}$ chỉ phụ thuộc vào $a_i - a_j$. Vậy có một đa thức $r$ với $r(a_i - a_j) = \overline{a_i - a_j}$ và $r(0) = 0$, và $\operatorname{ad} y = r(\operatorname{ad} s)$. Như trong chứng minh ở phần chính, $\operatorname{ad} s$ là một đa thức theo $\operatorname{ad} x$ không có hạng tử tự do khi $x \neq 0$. Vậy $\operatorname{ad} y$ đưa $B$ vào $A$, và $y \in M$. Ngoài ra $y$ là một đa thức theo $s$, nên $ny$ lũy linh. Giả thiết cho $0 = \operatorname{tr}(xy) = \sum_i a_i\overline{a_i} = \sum_i |a_i|^2$. Vậy mọi $a_i$ bằng $0$, và $x = n$.
2. Chọn một cơ sở của $V$. Khi đó $A$, $B$ và $M$ là các không gian ma trận trên $k$. Cho $A'$, $B'$ là các không gian sinh phức của $A$ và $B$ trong $\mathfrak{gl}_m(\mathbb{C})$, và cho $M'$ là không gian các $z$ phức với $[z, B'] \subseteq A'$. Điều kiện $[z, B] \subseteq A$ là một hệ phương trình tuyến tính thuần nhất với các hệ số trong $k$: áp dụng các hàm tuyến tính trên $k$ xác định $A$ cho các móc với một cơ sở của $B$. Cùng các phương trình ấy xác định $M'$ trên $\mathbb{C}$. Phép khử cho một cơ sở của các nghiệm trên $k$ cũng là một cơ sở trên $\mathbb{C}$. Vậy $M'$ là không gian sinh phức của $M$. Nếu $x \in M$ và $\operatorname{tr}(xy) = 0$ với mọi $y \in M$, thì điều này đúng với mọi $y \in M'$. Theo bổ đề trên $\mathbb{C}$, $x$ lũy linh.
:::

::: solution exr:kill-simple-ideals
Không gian $S$ là một iđêan, nên $L = S \oplus S^{\perp}$ và $S \cap S^{\perp} = 0$ theo @lem:kill-split. Giả sử $S^{\perp} \neq 0$. Cho $J$ là một iđêan khác không của $L$ nằm trong $S^{\perp}$ có số chiều nhỏ nhất. Theo @lem:kill-split mọi iđêan của $J$ là một iđêan của $L$, nên $J$ chỉ có các iđêan $0$ và $J$. Nó không abel, theo @prop:nsol-no-abelian. Vậy $J$ là một iđêan đơn, và $J \subseteq S$. Khi đó $J \subseteq S \cap S^{\perp} = 0$, một mâu thuẫn. Vậy $S^{\perp} = 0$ và $S = L$.

Cho $S_1, \dots, S_r$ là các iđêan đơn khác nhau. Với $i \neq j$, $S_i \cap S_j$ là một iđêan của $S_i$ và của $S_j$. Nếu nó khác $0$, nó bằng cả hai, và điều đó không thể xảy ra. Vậy $[S_i, S_j] \subseteq S_i \cap S_j = 0$. Cho $x \in S_1 \cap (S_2 + \dots + S_r)$. Khi đó $[x, S_1] = 0$, vì $x$ là một tổng các phần tử của $S_2, \dots, S_r$. Vậy $x$ nằm trong tâm của $S_1$, vốn là một iđêan của $S_1$ và không phải là $S_1$, nên nó bằng $0$. Điều tương tự đúng cho mỗi $S_i$ ở chỗ của $S_1$. Vậy tổng là trực tiếp, và chỉ có hữu hạn iđêan đơn. Về tính duy nhất, các $L_i$ ở đây là mọi iđêan đơn. Khẳng định $\kappa(L_i, L_j) = 0$ suy ra như trong phần chính.
:::

::: solution exr:kill-classical
1. Ta có $M_{12}^2 = -E_{11} - E_{22}$, nên $\operatorname{tr}(M_{12}^2) = -2$. Nhân các đơn vị ma trận ta được, với $j \ge 3$, $[M_{12}, M_{1j}] = M_{2j}$ và $[M_{12}, M_{2j}] = -M_{1j}$. Ngoài ra $[M_{12}, M_{ab}] = 0$ với $a, b \ge 3$, và $[M_{12}, M_{12}] = 0$. Vậy $(\operatorname{ad} M_{12})^2$ là $-1$ trên $2(n - 2)$ vectơ $M_{1j}$, $M_{2j}$ và là $0$ trên các vectơ khác. Vết của nó là $-2(n - 2)$.

   Cho $\{a, b\} \neq \{c, d\}$. Khi đó một chỉ số nào đó nằm trong đúng một trong hai tập, chẳng hạn $a$. Cho $g$ là ma trận chéo với $-1$ ở vị trí $a$ và $1$ ở các vị trí khác. Ánh xạ $x \mapsto gxg^{-1}$ là một tự đẳng cấu của $\mathfrak{so}_n$, vì $g$ trực giao. Nó đưa $M_{ab}$ đến $-M_{ab}$ và $M_{cd}$ đến $M_{cd}$. Một tự đẳng cấu bảo toàn $\kappa$ (@prop:kill-iso), nên $\kappa(M_{ab}, M_{cd}) = -\kappa(M_{ab}, M_{cd}) = 0$. Theo cùng cách $\operatorname{tr}(M_{ab}M_{cd}) = 0$. Một ma trận hoán vị cũng trực giao. Phép liên hợp với một ma trận như vậy đưa $M_{12}$ đến $M_{ab}$ bất kỳ, nên $\kappa(M_{ab}, M_{ab}) = -2(n - 2)$ và $\operatorname{tr}(M_{ab}^2) = -2$. Vậy $\kappa$ và $(n - 2)\operatorname{tr}(xy)$ trùng nhau trên một cơ sở.
2. Các phần tử của $\mathfrak{sp}_{2n}$ có các khối $a$, $b$ ở các hàng trên và $c$, $-a^{\mathsf T}$ ở các hàng dưới, với $b$ và $c$ đối xứng. Vậy $\operatorname{ad} x$ có các trị riêng $t_i - t_j$ với mọi cặp $(i, j)$, từ $a$, và $t_i + t_j$ và $-(t_i + t_j)$ với $i \le j$, từ $b$ và $c$. Cho $P = \sum_i t_i^2$ và $Q = (\sum_i t_i)^2$. Khi đó
$$ \sum_{i,j}(t_i - t_j)^2 = 2nP - 2Q, \qquad 2\sum_{i \le j}(t_i + t_j)^2 = \sum_{i,j}(t_i + t_j)^2 + \sum_i(2t_i)^2 = 2nP + 2Q + 4P . $$
Tổng là $\kappa(x, x) = (4n + 4)P$. Vì $\operatorname{tr}(x^2) = 2P$, đây là $(2n + 2)\operatorname{tr}(x^2)$, như trong phần 2 của mệnh đề.
:::

::: solution exr:kill-derivations-inner
1. Ánh xạ $x \mapsto \operatorname{tr}(D \operatorname{ad} x)$ là một hàm tuyến tính trên $L$. Vì $\kappa$ không suy biến, nó là $\kappa(d, \cdot)$ với một $d \in L$. Khi đó $\operatorname{tr}(E \operatorname{ad} x) = \operatorname{tr}(D \operatorname{ad} x) - \kappa(d, x) = 0$ với mọi $x$. Ánh xạ $E$ là một phép suy dẫn, nên $\operatorname{ad}(Ex) = [E, \operatorname{ad} x]$ theo @eq:kill-der-ad. Dạng $\operatorname{tr}(ab)$ trên $\mathfrak{gl}(L)$ là bất biến, và
$$ \kappa(Ex, y) = \operatorname{tr}([E, \operatorname{ad} x]\operatorname{ad} y) = \operatorname{tr}(E[\operatorname{ad} x, \operatorname{ad} y]) = \operatorname{tr}(E \operatorname{ad}[x, y]) = 0 . $$
Vậy $Ex = 0$ với mọi $x$, vì $\kappa$ không suy biến. Do đó $D = \operatorname{ad} d$.
2. Ánh xạ $\operatorname{ad} m$ đưa iđêan $L$ vào $L$, và nó là một phép suy dẫn của $L$. Theo phần 1 có $x \in L$ với $[m, y] = [x, y]$ với mọi $y \in L$. Vậy $m - x \in C$, và $M = L + C$. Ngoài ra $L \cap C = Z(L) = 0$. Không gian $C$ là một iđêan của $M$, theo đồng nhất thức Jacobi: với $c \in C$, $m \in M$ và $y \in L$, $[[m, c], y] = [m, [c, y]] - [c, [m, y]] = 0$.
:::

::: solution exr:kill-char-poly
1. Cho $p_j(x) = \operatorname{tr}((\operatorname{ad} x)^j)$. Theo các hằng đẳng thức Newton, mỗi $c_i$ là một đa thức theo $p_1, \dots, p_i$ với các hệ số hữu tỉ. Vậy chỉ cần chứng minh rằng $p_j$ là bất biến. Đặt $a = \operatorname{ad} x$ và $b = \operatorname{ad} y$. Khi đó $\operatorname{ad}(x + s[y, x]) = a + s[b, a]$. Theo quy tắc tích và $\operatorname{tr}(uv) = \operatorname{tr}(vu)$, đạo hàm của $\operatorname{tr}((a + s[b, a])^j)$ tại $s = 0$ là
$$ j\operatorname{tr}(a^{j-1}[b, a]) = j\operatorname{tr}(a^{j-1}ba) - j\operatorname{tr}(a^{j-1}ab) = j\operatorname{tr}(a^jb) - j\operatorname{tr}(a^jb) = 0 . $$
Với các trị riêng $\lambda_i$ của $\operatorname{ad} x$, $c_2 = \sum_{i<j}\lambda_i\lambda_j = \tfrac12(p_1^2 - p_2)$, và $p_2(x) = \kappa(x, x)$. Nếu $L = [L, L]$, thì $\operatorname{ad} x$ là một tổng các hoán tử, nên $p_1 = 0$ và $c_2(x) = -\tfrac12\kappa(x, x)$.
2. Trước hết cho $x = \operatorname{diag}(a_1, a_2, a_3)$. Các trị riêng của $\operatorname{ad} x$ là $0$ hai lần và $\pm(a_i - a_j)$ với $i < j$. Cho $u_1, u_2, u_3$ là ba bình phương $(a_i - a_j)^2$. Khi đó $\det(T - \operatorname{ad} x) = T^2(T^2 - u_1)(T^2 - u_2)(T^2 - u_3)$, và
$$ c_2 = -(u_1 + u_2 + u_3), \qquad c_4 = u_1u_2 + u_1u_3 + u_2u_3, \qquad c_6 = -u_1u_2u_3 . $$
Ở đây $a_1 + a_2 + a_3 = 0$ và $p = a_1a_2 + a_1a_3 + a_2a_3$. Vậy $\sum_i a_i^2 = -2p$, và $u_1 + u_2 + u_3 = 2\sum_i a_i^2 - 2p = -6p$. Điều này cho $c_2 = 6p$. Tích $u_1u_2u_3$ là biệt thức $-4p^3 - 27q^2$ của $T^3 + pT - q$, nên $c_6 = 4p^3 + 27q^2$.

   Với $c_4$, cho $l$ là chỉ số thứ ba. Khi đó $(a_i - a_j)^2 = (a_i + a_j)^2 - 4a_ia_j = a_l^2 - 4a_ia_j$, và $a_ia_j = p - a_l(a_i + a_j) = p + a_l^2$. Vậy bình phương là $-3a_l^2 - 4p$. Tổng các tích của hai trong các số $-3a_l^2 - 4p$ là $9\sum_{l<m}a_l^2a_m^2 + 24p\sum_l a_l^2 + 48p^2$. Với $\sum_{l<m}a_l^2a_m^2 = p^2 - 2a_1a_2a_3(a_1 + a_2 + a_3) = p^2$, đây là $9p^2 - 48p^2 + 48p^2 = 9p^2$.

   Cả hai vế của ba phương trình không đổi qua phép liên hợp, nên chúng đúng với mọi $x$ có các trị riêng phân biệt. Chúng là các đa thức, nên chúng đúng với mọi $x \in \mathfrak{sl}_3$, như trong lời giải của @exr:kill-sl-n.

   Giả sử $F(c_2, c_6) = 0$ trên $\mathfrak{sl}_3$ với một đa thức $F$ theo hai biến. Mỗi cặp $(p, q) \in \mathbb{C}^2$ thuộc về một $x \in \mathfrak{sl}_3$ nào đó, chẳng hạn ma trận đồng hành của $T^3 + pT - q$. Với các số phức $r$ và $s$ cho trước lấy $p = r/6$ và $q$ với $27q^2 = s - 4p^3$. Vậy $F(r, s) = 0$ với mọi $r$ và $s$, và $F = 0$.
:::

::: solution exr:kill-cartan-thesis
1. Đặt $J = I \cap I^{\perp}$. Nó là một iđêan theo @prop:kill-perp-ideal. Cho $x, y \in J$ và $z \in L$. Khi đó $\kappa([x, y], z) = \kappa(x, [y, z]) = 0$, vì $x \in I^{\perp}$ và $[y, z] \in I$. Vậy $[x, y] \in \operatorname{rad} \kappa = 0$, và $J$ là abel. Theo @lem:kill-abelian-ideal, $J \subseteq \operatorname{rad} \kappa = 0$.
2. Dùng quy nạp theo $\dim L$. Cho $I$ là một iđêan khác không của $L$ có số chiều nhỏ nhất. Theo phần 1 và công thức số chiều, $L = I \oplus I^{\perp}$, và $[I, I^{\perp}] \subseteq I \cap I^{\perp} = 0$. Vậy mọi iđêan của $I$ là một iđêan của $L$, và điều tương tự đúng cho $I^{\perp}$. Iđêan $I$ không abel, theo @lem:kill-abelian-ideal. Vậy $I$ là đơn. Nếu $I^{\perp} \neq 0$, dạng Killing của nó là thu hẹp của $\kappa$ (@prop:kill-ideal-restriction). Nó không suy biến, vì $L$ là tổng trực giao của $I$ và $I^{\perp}$. Theo quy nạp $I^{\perp}$ là tổng trực tiếp của các iđêan đơn, và chúng là các iđêan của $L$.
3. Trong Mục 4.6 giả thiết là $\operatorname{Rad} L = 0$. Ở đó $I \cap I^{\perp}$ có dạng Killing bằng $0$, và @cor:kill-solvable-killing, vốn cần đặc số $0$, làm cho nó giải được. Tính không suy biến của $\kappa$ cũng đến từ tiêu chuẩn Cartan. Với giả thiết rằng $\kappa$ không suy biến, một phép tính ngắn với các móc là đủ, và trường không quan trọng. Cái giá là một giả thiết mạnh hơn: theo @exr:kill-char-two, trong đặc số $2$ một đại số nửa đơn có thể có $\kappa = 0$.
:::

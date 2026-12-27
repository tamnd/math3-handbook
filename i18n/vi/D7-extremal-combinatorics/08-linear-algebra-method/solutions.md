---
title: "Lời giải"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/solutions.md
source_hash: "97cb0987"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ldim-opening
1. Không. Câu lạc bộ có kích thước 5 có mọi người là thành viên, nên nó có đúng một thành viên chung với mỗi câu lạc bộ có kích thước 1.
2. Các hợp của ba cặp vợ chồng cho 8 câu lạc bộ. Người độc thân không thuộc câu lạc bộ nào trong số đó.
3. Chúng là các kích thước của các câu lạc bộ.
:::

::: answer chk:ldim-oddtown
1. Ở bước cuối: tích với $v_j$ cho $c_j (v_j \cdot v_j)$, và số này bằng $c_j$ chỉ vì $\lvert S_j \rvert$ là số lẻ.
2. Không quá $2^{\lfloor 9/2 \rfloor} = 16$, và số 16 đạt được.
3. Ở đây $A A^{\mathsf T} = 2J + 2I$ với 7 hàng. Định thức là $2^7 (1 + 2 \cdot \frac72) = 2^{10} = 1024$. Có những tập như vậy: hãy lấy phần bù của các đường thẳng của một mặt phẳng Fano.
:::

::: answer chk:ldim-graham-pollak
1. Ta cần $\bigl( \sum_i x_i \bigr)^2 = 0$. Khi đó tổng theo các cặp $i < j$ và tổng các bình phương có liên hệ với nhau.
2. Ít nhất 9. Kích thước của mảnh đầu tiên không quan trọng.
3. Vectơ $(1, 1, 0)$.
:::

::: answer chk:ldim-two-distance
1. Cận là $\binom52 = 10$, và ví dụ có 6 điểm.
2. Các khoảng cách $a$ và $b$ là các số dương.
3. Có. Các khoảng cách là cạnh và đường chéo.
:::

::: answer chk:ldim-intersections
1. Cả hai cho không quá $n$ tập. Trong @thm:ldim-ray-chaudhuri-wilson, ta có $s = 1$.
2. Giao của hai thành viên phải chẵn, và cận là $\binom n1 = n$. Đây là @thm:ldim-oddtown cho các tập có cùng kích thước.
3. Ta có $x(x - 2) = 2 \binom x2 - \binom x1$.
:::

::: answer chk:ldim-ramsey
1. Các kích thước 4, 9, 14, 19 cho một cạnh. Một clique có không quá $\binom{125}{4} = 9\,691\,375$ đỉnh.
2. Số các kích thước xuất hiện là $p^2 - p$. Với $p = 3$, số này là 6, và $\binom{27}{6} = 296\,010$ lớn hơn 351 rất nhiều.
3. Không. Một bộ ba như vậy có hai điểm $x, y$ trong $[7]$. Nếu bộ ba này không phải là một đường thẳng, thì đường thẳng qua $x$ và $y$ có hai phần tử chung với nó, chứ không phải một.
:::

::: answer chk:ldim-borsuk
1. Có $\binom73 = 35$ tập nửa. Một họ không có cặp nào với $\lvert A \cap B \rvert = 2$ có không quá $\binom71 = 7$ thành viên.
2. Các vectơ $x$ ở khoảng cách lớn nhất có tích nhỏ nhất, và tích này âm. @lem:ldim-half-sets nói về tích bằng 0. Phép bình phương làm cho 0 trở thành giá trị nhỏ nhất.
3. Ta có $\binom53 / \binom51 = 2$, nên cần ít nhất hai màu.
:::

::: answer chk:ldim-skew-pairs
1. Ta được $a = 2$, $b = 3$, và có không quá $\binom52 = 10$ cạnh còn thiếu. Vậy cần ít nhất 18 trong số 28 cạnh.
2. Điều kiện này cho $D_{ii} \ne 0$, vì $a + b$ hàng ứng với các phần tử khác nhau.
3. Có, vì chu trình này liên thông. Nó không phải là nhỏ nhất: một đường đi có 5 đỉnh chỉ có 4 cạnh.
:::

::: answer chk:ldim-computing
1. Ở đây $n - 1 = 6$. Hạng là 6 trên $\mathbb{F}_2$ và trên $\mathbb{F}_3$, và là 7 trên $\mathbb{F}_5$.
2. Các hàng độc lập modulo $p$ có một phần vuông với định thức khác 0 modulo $p$, nên định thức này khác 0. Một định thức bằng 0 modulo $p$ có thể là một bội khác 0 của $p$.
3. Cạnh mới $uv$ cùng với $r - 2$ đỉnh như vậy là một bản sao của $K_r$, và mỗi bản sao chứa $uv$ có dạng này.
:::

## Bài tập

::: solution exr:ldim-four-clubs
Các tập có kích thước lẻ trong $[4]$ là 4 tập một phần tử và 4 bộ ba. Hai tập một phần tử khác nhau thì rời nhau, và hai bộ ba khác nhau có 2 phần tử chung. Một tập $\{i\}$ và một bộ ba chỉ có giao chẵn nếu $i$ không thuộc bộ ba, tức là bộ ba đó là $[4] \setminus \{i\}$. Nếu một danh sách chứa cả hai loại, thì mỗi tập một phần tử trong danh sách ứng với mỗi bộ ba trong danh sách theo cách này, nên mỗi loại có đúng một tập, và danh sách có 2 câu lạc bộ. Vậy một danh sách gồm bốn câu lạc bộ chỉ gồm các tập một phần tử hoặc chỉ gồm các bộ ba. Có 2 danh sách.
:::

::: solution exr:ldim-size-one
1. Mọi kích thước bằng 1, mọi giao đều rỗng, và có $n$ tập. Theo @thm:ldim-oddtown, không có họ nào lớn hơn.
2. Với $n = 1$ và $n = 2$, không có tập nào khác có kích thước lẻ. Với $n = 3$, tập khác duy nhất là $[3]$. Tập này có một phần tử chung với mỗi $\{i\}$, nên không thể đứng cùng tập nào khác. Vậy họ này là họ lớn nhất duy nhất với $n \le 3$. Với $n \ge 4$, bốn bộ ba trong $[4]$ cùng với $\{5\}, \dots, \{n\}$ là một họ khác có $n$ thành viên.
:::

::: solution exr:ldim-k5-bicliques
1. Lấy hình sao từ 5 đến $\{1, 2, 3, 4\}$, rồi $K_{2,2}$ giữa $\{1, 2\}$ và $\{3, 4\}$, và hai cạnh đơn $12$ và $34$.
2. Một biclique không phải hình sao là $K_{2,2}$ hoặc $K_{2,3}$, vì chỉ có 5 đỉnh, và cả hai chứa một chu trình có 4 đỉnh. Ta chứng minh rằng hai biclique như vậy không thể rời nhau. Các cạnh ngoài $K_{2,3}$ là một cạnh và một tam giác, không có chu trình nào như thế. Các cạnh ngoài một $K_{2,2}$ giữa $\{1, 2\}$ và $\{3, 4\}$ là $12$, $34$ và bốn cạnh tại 5. Một chu trình có 4 đỉnh bỏ qua một đỉnh. Nếu chu trình bỏ qua 5, thì chỉ còn hai cạnh. Nếu chu trình bỏ qua 1, thì đỉnh 2 chỉ có một đỉnh kề là 5. Các đỉnh khác cũng như đỉnh 1. Vậy có không quá một thành viên không phải là hình sao.
:::

::: solution exr:ldim-pair-points
1. Cặp $\{i, j\}$ có một phần tử chung với $2 \cdot 3 = 6$ cặp khác, và rời với $\binom32 = 3$ cặp. Vậy có 6 điểm ở khoảng cách $\sqrt 2$ và 3 điểm ở khoảng cách 2.
2. Các đỉnh là các cặp trong một tập có 5 phần tử, được nối nếu chúng rời nhau. Đây là đồ thị Petersen.
3. Hai đường thẳng có đúng một điểm chung, nên hai điểm trong số các điểm này khác nhau ở 4 tọa độ. Khoảng cách duy nhất là 2. Bảy điểm này là các đỉnh của một đơn hình đều trong siêu phẳng $\sum_i x_i = 3$, có số chiều 6.
:::

::: solution exr:ldim-odd-odd
Cho $m \ge 1$ là số thành viên, và đặt $u_i = v_i + v_1$ trên $\mathbb{F}_2$. Mọi tích $v_i \cdot v_j$ bằng 1, cả khi $i = j$. Vậy $u_i \cdot u_j = 1 + 1 + 1 + 1 = 0$ và $u_i \cdot v_1 = 1 + 1 = 0$. Gọi $U$ là không gian sinh bởi các $u_i$, có số chiều $d$, và gọi $W$ là không gian sinh bởi $U$ và $v_1$. Vectơ $v_1$ không thuộc $U$, vì $v_1 \cdot v_1 = 1$, còn $u \cdot v_1 = 0$ với mọi $u \in U$. Vậy $\dim W = d + 1$. Mỗi vectơ của $W$ có tích bằng 0 với mỗi vectơ của $U$, nên $W \subseteq U^{\perp}$ và $d + 1 \le n - d$. Vậy $d \le \lfloor (n-1)/2 \rfloor$. Các vectơ $u_i$ là $m$ phần tử khác nhau của $U$, nên $m \le 2^d$.

Để có dấu bằng, lấy các hợp của các cặp $\{1, 2\}, \{3, 4\}, \dots$ trong $[n - 1]$, và thêm phần tử $n$ vào mỗi hợp. Có $2^{\lfloor (n-1)/2 \rfloor}$ tập như vậy.
:::

::: solution exr:ldim-fano
1. Các hiệu của hai phần tử của $\{0, 1, 3\}$ modulo 7 là $\pm 1, \pm 2, \pm 3$, và mỗi lớp khác 0 xuất hiện đúng một lần. Vậy hai tập được tịnh tiến khác nhau có đúng một phần tử chung. Ta có $n = m = 7$ và $\lambda = 1$, và mọi kích thước bằng 3. Khi đó $A A^{\mathsf T} = 2I + J$, có định thức $2^7 (1 + \frac72) = 576$. Vậy $\lvert \det A \rvert = 24$.
2. Cho $A$ là bảng cỡ $n \times n$, có một hàng cho mỗi tập. Khi đó $A A^{\mathsf T} = (k - \lambda) I + \lambda J$ và $A J = k J$. Theo chứng minh của @thm:ldim-fisher, các hàng của $A$ độc lập, nên $A$ khả nghịch và $A^{-1} J = \frac1k J$. Vậy

$$ A^{\mathsf T} A = A^{-1} (A A^{\mathsf T}) A = (k - \lambda) I + \lambda A^{-1} J A = (k - \lambda) I + \tfrac{\lambda}{k} J A . $$

Gọi $r_j$ là số tập chứa $j$. Phần tử của $A^{\mathsf T} A$ tại $(j, j)$ là $r_j$, và mỗi phần tử của $J A$ trong cột $j$ là $r_j$. Vậy $r_j = (k - \lambda) + \frac{\lambda}{k} r_j$. Từ đó $r_j \frac{k - \lambda}{k} = k - \lambda$, và $r_j = k$.
:::

::: solution exr:ldim-one-distance
Cho các điểm là $x_0 = 0, x_1, \dots, x_m$, và cho $d > 0$ là khoảng cách. Với $i, j \ge 1$, ta có $x_i \cdot x_i = d^2$, và $d^2 = \lvert x_i - x_j \rvert^2 = 2 d^2 - 2 x_i \cdot x_j$ với $i \ne j$, nên $x_i \cdot x_j = \frac12 d^2$. Nếu $\sum_i c_i x_i = 0$, thì như trong @eq:ldim-fisher

$$ 0 = \Bigl\lvert \sum_i c_i x_i \Bigr\rvert^2 = \tfrac12 d^2 \Bigl( \sum_i c_i \Bigr)^2 + \tfrac12 d^2 \sum_i c_i^2 , $$

nên mọi $c_i$ bằng 0. Các vectơ $x_1, \dots, x_m$ độc lập trong $\mathbb{R}^n$, nên $m \le n$, và có không quá $n + 1$ điểm.

Các điểm $e_1, \dots, e_{n+1}$ của $\mathbb{R}^{n+1}$ có mọi khoảng cách bằng $\sqrt 2$, và chúng nằm trong siêu phẳng $\sum_i x_i = 1$, một bản sao của $\mathbb{R}^n$.
:::

::: solution exr:ldim-lines
1. Gọi $\Lambda$ là tập gồm mọi đường thẳng này, và với mỗi điểm $x$ gọi $S_x \subseteq \Lambda$ là tập các đường thẳng qua $x$. Hai điểm khác nhau $x, y$ cùng nằm trên đúng một đường thẳng, nên $\lvert S_x \cap S_y \rvert = 1$. Nếu $S_x = S_y$, thì $S_x$ chỉ có một đường thẳng, và đường thẳng này chứa $x$ và mỗi điểm khác. Điều này không xảy ra. Vậy ta có $n$ tập con khác nhau của $\Lambda$ với $\lambda = 1$, và @thm:ldim-fisher cho $n \le \lvert \Lambda \rvert$.
2. Lấy $n - 1$ điểm trên một đường thẳng và một điểm ở ngoài. Các đường thẳng là đường thẳng này và $n - 1$ đường thẳng qua điểm ở ngoài.
3. Ta chỉ dùng hai điều: hai điểm cùng nằm trên đúng một đường thẳng, và không có đường thẳng nào chứa mọi điểm. Vậy ta có định lý sau. Cho $P$ là một tập có $n \ge 2$ phần tử, và cho $\Lambda$ là một họ các tập con của $P$, không tập nào bằng $P$. Giả sử hai phần tử bất kỳ của $P$ cùng thuộc đúng một thành viên. Khi đó $\Lambda$ có ít nhất $n$ thành viên.
:::

::: solution exr:ldim-two-sizes
1. Hai cặp khác nhau có 0 hoặc 1 phần tử chung, nên cả $\binom n2$ cặp đều được phép. Cận với $s = 2$ là chính số này.
2. Cố định một tập $C$ gồm $k - 2$ phần tử, và lấy mọi tập $C \cup \{x, y\}$ với hai phần tử khác nhau $x, y \notin C$. Có $\binom{n-k+2}{2}$ tập như vậy, và hai tập trong số đó có $k - 2$ hoặc $k - 1$ phần tử chung.
3. Điều kiện nói rằng họ các bộ ba là họ giao nhau. Với $n \ge 6$, @thm:sset-ekr cho không quá $\binom{n-1}{2}$ bộ ba. Phần 2 với $k = 3$ cho đúng số này. Vậy $f(n, 3, \{1, 2\}) = \binom{n-1}{2}$.
4. Mỗi bộ ba chứa 3 cặp, và không có cặp nào thuộc hai bộ ba. Vậy có không quá $\binom72 / 3 = 7$ bộ ba, và các đường thẳng của một mặt phẳng Fano là 7 bộ ba như vậy. Định lý chỉ cho $\binom72 = 21$.
:::

::: solution exr:ldim-sphere
1. Tịnh tiến tâm về 0, và gọi $R$ là bán kính. Với $x, y \in X$, ta có $\lvert y - x \rvert^2 = 2R^2 - 2 x \cdot y$. Vậy ta định nghĩa $f_x(y) = (2R^2 - a^2 - 2 x \cdot y)(2R^2 - b^2 - 2 x \cdot y)$ như một hàm trên mặt cầu. Ta lại có $f_x(x) = a^2 b^2 \ne 0$ và $f_x(x') = 0$ với các điểm khác, nên các hàm này độc lập. Chúng nằm trong không gian sinh bởi các hàm $y_i y_j$ với $i \le j$, các hàm $y_i$ và hàm 1. Đó là $\binom{n+1}{2} + n + 1$ hàm. Trên mặt cầu, $y_1^2 + \dots + y_n^2 = R^2$, nên một hàm trong số đó là một tổ hợp của các hàm khác. Số chiều không quá $\binom{n+1}{2} + n = \frac12 n (n + 3)$.
2. Ngũ giác đều có 5 điểm trên một đường tròn, và $\frac12 \cdot 2 \cdot 5 = 5$.
3. Mỗi điểm $e_i + e_j$ có cùng khoảng cách đến điểm $\frac{2}{n+1} (1, \dots, 1)$ của siêu phẳng. Cận là $\frac12 n(n+3)$ và tập này có $\frac12 n (n + 1)$ điểm, nên hiệu là $n$.
:::

::: solution exr:ldim-weak-triangles
1. Một bước nối hai đỉnh có một đỉnh kề chung, nên hai đỉnh này đã thuộc cùng một thành phần. Vậy các bước không làm thay đổi các thành phần, và một đồ thị dẫn đến $K_n$ thì liên thông. Ngược lại, cho $G$ liên thông và không đầy đủ. Lấy hai đỉnh không kề nhau và một đường đi ngắn nhất giữa chúng. Đỉnh thứ nhất và đỉnh thứ ba của đường đi này không kề nhau, và chúng có một đỉnh kề chung. Vậy có thể thực hiện một bước, và đồ thị vẫn liên thông. Sau hữu hạn bước, đồ thị là $K_n$.
2. Một cây có $n - 1$ cạnh, nên có $\binom n2 - (n - 1) = \binom{n-1}{2}$ bước.
3. Một vòng nối mọi cặp ở khoảng cách 2. Khi đó hai đỉnh ở khoảng cách $k$ có khoảng cách mới là $\lceil k/2 \rceil$. Lúc đầu khoảng cách lớn nhất là $n - 1$, và cuối cùng nó phải là 1. Vậy số vòng là số $t$ nhỏ nhất với $2^t \ge n - 1$, tức là $\lceil \log_2 (n-1) \rceil$.
:::

::: solution exr:ldim-plane
1. Hai tam giác có cạnh chung $QR$, nên $PS$ bằng hai lần đường cao của một tam giác, và $PS = \sqrt 3$. Với 3 màu, $P, Q, R$ có ba màu khác nhau, và $Q, R, S$ cũng vậy. Vậy $S$ có màu của $P$.
2. Điểm $S$ chuyển động trên một đường tròn bán kính $\sqrt 3$ quanh $P$. Vì $1 < 2 \sqrt 3$, có một phép quay cho $\lvert S S' \rvert = 1$. Trong một cách tô bằng 3 màu, cả $S$ và $S'$ có màu của $P$. Nhưng khoảng cách giữa chúng là 1, mâu thuẫn. Vậy 3 màu không đủ cho 7 điểm này.
3. Cận là $\binom n3 / \binom n1 = \frac16 (n-1)(n-2)$. Cận này bằng $\frac{20}{6}$ với $n = 6$ và bằng 5 với $n = 7$. Vậy số $n$ nhỏ nhất là 7.
:::

::: solution exr:ldim-cube
1. Chương trình tìm được 16, với các khoảng cách $\sqrt 2$ và 2. Hàm `CubeTwoDistance` của gói `linalg` lập một đồ thị cho mỗi cặp khoảng cách và tìm một clique lớn nhất.
2. Lấy mọi từ có một số chẵn chữ số 1. Hai từ trong số đó khác nhau ở 2 hoặc 4 vị trí. Ngược lại, giả sử mọi khoảng cách là $\sqrt 2$ hoặc 2. Khi đó hai từ bất kỳ khác nhau ở một số chẵn vị trí, nên các số chữ số 1 có cùng tính chẵn lẻ. Có 16 từ với mỗi tính chẵn lẻ.
3. Cận của định lý là $\binom72 = 21$ với $n = 5$. Với $\{0, 1\}^4$, chương trình tìm được 8 điểm, và cận là 15. Với $\{0, 1\}^6$, chương trình tìm được 16 điểm, và cận là 28.
:::

::: solution exr:ldim-lean
Không gian $\mathbb{F}_2^n$ có số chiều $n$, nên $n + 1$ vectơ này phụ thuộc. Một hệ số trong $\mathbb{F}_2$ là 0 hoặc 1. Vậy một hệ thức có một hệ số khác 0 là một tổng theo một tập khác rỗng $S$. Với Phần 2, hãy dùng các vectơ liên thuộc của các câu lạc bộ. Tọa độ $x$ của tổng là số câu lạc bộ trong $S$ chứa $x$, modulo 2.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic

open Finset

theorem sum_zero {n : ℕ} (v : Fin (n + 1) → (Fin n → ZMod 2)) :
    ∃ S : Finset (Fin (n + 1)), S.Nonempty ∧ ∑ i ∈ S, v i = 0 := by
  have h : ¬ LinearIndependent (ZMod 2) v := by
    intro h
    have := h.fintype_card_le_finrank
    simp at this
  obtain ⟨g, hg, i, hi⟩ := Fintype.not_linearIndependent_iff.mp h
  refine ⟨univ.filter (fun j => g j ≠ 0), ⟨i, by simp [hi]⟩, ?_⟩
  rw [sum_filter]
  refine Eq.trans (sum_congr rfl fun j _ => ?_) hg
  have two : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  rcases two (g j) with hj | hj <;> simp [hj]

theorem clubs {n : ℕ} (C : Fin (n + 1) → Finset (Fin n)) :
    ∃ S : Finset (Fin (n + 1)), S.Nonempty ∧
      ∀ x, Even (S.filter (fun i => x ∈ C i)).card := by
  obtain ⟨S, hS, h⟩ := sum_zero (fun i x => if x ∈ C i then (1 : ZMod 2) else 0)
  refine ⟨S, hS, fun x => ?_⟩
  have := congrFun h x
  rw [Finset.sum_apply, sum_boole] at this
  exact ZMod.natCast_eq_zero_iff_even.mp this
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:ldim-nonuniform
1. Ta có $f_i(v_i) = \prod_l (\lvert A_i \rvert - l)$ với $l < \lvert A_i \rvert$ trong mọi nhân tử, nên giá trị này khác 0. Cho $j < i$ và $l = \lvert A_i \cap A_j \rvert \in L$. Nếu $l = \lvert A_i \rvert$, thì $A_i \subseteq A_j$, và $\lvert A_j \rvert \le \lvert A_i \rvert$ cho $A_i = A_j$, điều này sai. Vậy $l < \lvert A_i \rvert$, và $f_i(v_j)$ có nhân tử $l - l = 0$.
2. Giả sử $\sum_i c_i f_i = 0$ và không phải mọi $c_i$ đều bằng 0. Gọi $j$ là chỉ số nhỏ nhất với $c_j \ne 0$. Tại điểm $v_j$, mọi $f_i$ với $i > j$ bằng 0. Vậy $c_j f_j(v_j) = 0$, mâu thuẫn.
3. Mỗi $f_i$ là một đa thức bậc không quá $s$. Trên $\{0, 1\}^n$, ta có thể thay mỗi lũy thừa $x_i^e$ với $e \ge 1$ bằng $x_i$. Khi đó $f_i$ là một tổ hợp của các tích của không quá $s$ biến khác nhau. Có $\sum_{i=0}^{s} \binom ni$ tích như vậy.
4. Lấy mọi tập con của $[n]$ có không quá $s$ phần tử và $L = \{0, \dots, s - 1\}$. Hai tập khác nhau có không quá $s$ phần tử thì có không quá $s - 1$ phần tử chung.
:::

::: solution exr:ldim-raigorodskii
1. Với $x \ne y$, ta có $x \cdot y \le a + b - 1$, vì $\lvert x - y \rvert^2 = 2(a + b) - 2 x \cdot y$ là số dương. Một số hạng $x_i y_i = -1$ dùng một thành phần $-1$ của $x$ hoặc của $y$, nên $x \cdot y \ge -2b$. Trong lớp của $a + b$, số nhỏ hơn kế tiếp sau $a + b - p$ là $a + b - 2p$. Theo điều kiện về $p$, số này nhỏ hơn $a + b - (a + 3b) = -2b$. Vậy chỉ còn lại $a + b - p$. Khi đó khoảng cách là $\sqrt{2p}$.
2. Với $x \in X$, đặt $f_x(y) = \prod_l (x \cdot y - l)$ trên $\mathbb{F}_p$, trong đó $l$ chạy qua $p - 1$ lớp khác với lớp của $a + b$. Khi đó $f_x(x) \ne 0$, và $f_x(y) = 0$ với mỗi $y \in X$ khác $x$, theo Phần 1. Vậy các hàm này độc lập trên $X$. Bậc của $f_x$ không quá $p - 1$. Các thành phần của các vectơ là $-1, 0, 1$, nên $y_i^3 = y_i$, và ta có thể làm cho mỗi số mũ không quá 2 mà không tăng bậc. Vậy $D$ đơn thức này sinh ra một không gian chứa mọi $f_x$.
3. Với mỗi đơn thức mà ta đếm, $q^{\sum c_i - (p - 1)} \ge 1$. Vậy $D \le q^{-(p-1)} \sum q^{\sum c_i}$, và ta có thể cho tổng chạy qua mọi $c \in \{0, 1, 2\}^n$. Tổng này là $(1 + q + q^2)^n$.
4. Đặt $a = \lfloor 0.3 n \rfloor$ và $b = \lfloor 0.06 n \rfloor$, và gọi $p$ là số nguyên tố nhỏ nhất lớn hơn $\frac12 (a + 3b)$. Theo tính chất của các số nguyên tố trong chứng minh của @thm:ldim-chromatic-space, $p / n \to 0.24$, nên $p \le a + b$ với $n$ lớn. Sau một phép co giãn, hai vectơ của $V$ có cùng màu không ở khoảng cách $\sqrt{2p}$. Vậy $\chi(\mathbb{R}^n) \ge \lvert V \rvert / D$. Ở đây $\lvert V \rvert = \binom na \binom{n-a}{b}$. Theo ước lượng của các hệ số nhị thức trong cùng chứng minh đó, $\frac1n \log \lvert V \rvert$ tiến đến $-0.3 \log 0.3 - 0.06 \log 0.06 - 0.64 \log 0.64$, nên $\lvert V \rvert = (2.2605\dots + o(1))^n$. Theo Phần 3, $D \le (0.23^{-0.24} \cdot 1.2829 + o(1))^n = (1.8254\dots + o(1))^n$. Thương của hai cơ số là $1.2383\dots$, lớn hơn 1.238.
:::

::: solution exr:ldim-parts
1. Đặt $r_k = a_k + b_k$. Với mỗi $k$, gán cho các phần tử của $X_k$ các vectơ trong $\mathbb{R}^{r_k}$ như trong chứng minh của @thm:ldim-skew-bollobas, và gọi $D^{(k)}_{ij}$ là định thức của các hàng ứng với $A_i \cap X_k$ và $B_j \cap X_k$. (Nếu $r_k = 0$, cho nó bằng 1.) Định thức này bằng 0 đúng khi $A_i \cap B_j$ có một phần tử trong $X_k$. Đặt $D_{ij} = \prod_k D^{(k)}_{ij}$. Khi đó $D_{ii} \ne 0$, và $D_{ij} = 0$ với $i < j$, nên ma trận $D$ có hạng $m$. Theo @eq:ldim-laplace, $D^{(k)}_{ij} = u^{(k)}_i \cdot z^{(k)}_j$ với các vectơ có $\binom{r_k}{a_k}$ tọa độ. Khai triển tích theo $k$: $D_{ij}$ là tích vô hướng của hai vectơ có một tọa độ cho mỗi cách chọn một tọa độ từ mỗi nhân tử. Vậy hạng không quá $\prod_k \binom{r_k}{a_k}$.
2. Gọi $e_1, \dots, e_m$ là các cạnh còn thiếu theo thứ tự của các bước, và gọi $K^i$ là tập đỉnh của bản sao của $K_{s,t}$ mà $e_i$ hoàn thành. Như trong @cor:ldim-weak-saturation, đặt $A_i = e_i$, và gọi $B_i$ là tập gồm mọi đỉnh ngoài $K^i$. Các phần là $X_1 = M$ với $a_1 = 1$, $b_1 = \mu - s$ và $X_2 = N$ với $a_2 = 1$, $b_2 = \nu - t$. Với $j > i$, cạnh $e_j$ không thuộc bản sao trên $K^i$. Cạnh này nối $M$ với $N$, nên $e_j \not\subseteq K^i$. Phần 1 theo thứ tự ngược lại cho $m \le (\mu - s + 1)(\nu - t + 1)$. Để có dấu bằng, chọn $s - 1$ đỉnh trong $M$ và $t - 1$ đỉnh trong $N$, và lấy mọi cạnh có ít nhất một đầu mút trong số đó. Mỗi cạnh còn thiếu hoàn thành ngay một bản sao với các đỉnh này.
:::

::: solution exr:ldim-odd-cover
1. Theo @ex:ldim-rank-j, hạng là $n$ với $n$ chẵn và $n - 1$ với $n$ lẻ, nên hạng là $2 \lfloor n/2 \rfloor$. Gọi $B_k$ là ma trận có số 1 tại $(i, j)$ với $i \in X_k$, $j \in Y_k$. Điều kiện nói rằng $J - I = \sum_k (B_k + B_k^{\mathsf T})$ trên $\mathbb{F}_2$. Mỗi $B_k$ có hạng 1, nên hạng của tổng không quá $2m$. Từ đó $m \ge \lfloor n/2 \rfloor$.
2. Gán cho mỗi đỉnh một từ có bốn ký hiệu: ký hiệu thứ $k$ là 1 nếu đỉnh thuộc $X_k$, là 0 nếu đỉnh thuộc $Y_k$, và là $*$ trong các trường hợp khác. Các từ của $1, \dots, 8$ là

$$ {*}111, \quad {*}000, \quad 1{*}10, \quad 110{*}, \quad 10{*}1, \quad 0{*}01, \quad 01{*}0, \quad 001{*} . $$

Một cạnh được phủ một lần cho mỗi vị trí mà một từ có 1 và từ kia có 0. Kiểm tra 28 cặp cho thấy có 1 hoặc 3 vị trí như vậy. Các cạnh $12$, $36$, $48$ và $57$ được phủ ba lần, và các cạnh khác được phủ một lần. Để kiểm tra: $4 \cdot 9 = 36 = 24 + 3 \cdot 4$.

3. Với $n = 3$, cận là 1. Nhưng một biclique không có tam giác, nên không thể phủ ba cạnh của $K_3$. Theo @thm:ldim-graham-pollak, hai biclique là đủ.
:::

::: solution exr:ldim-mod-six
1. Với $k \equiv 0$, phần tử trên đường chéo là $f(k) \equiv (-1)(-2)(-3)(-4)(-5) = -120 \equiv 0 \pmod 6$. Không có nhân tử nào chia hết cho 6, nhưng tích thì có. Vậy ta không thể nói rằng định thức khác 0.
2. Viết $j$ trong cơ số 2 với các chữ số $j_0, j_1, \dots$. Modulo 2, ta có $(1 + x)^{2^i} \equiv 1 + x^{2^i}$, nên $(1 + x)^j \equiv \prod_i (1 + x^{2^i})^{j_i}$. Hệ số của $x^{2^i}$ là $j_i$. Vậy $\binom{j}{2^i} \equiv j_i \pmod 2$, và $8 \mid j$ nghĩa là $j_0 = j_1 = j_2 = 0$. Trong cơ số 3, cùng lập luận đó cho $\binom{j}{3^i} \equiv j_i \pmod 3$, và $9 \mid j$ nghĩa là $j_0 = j_1 = 0$.
3. Gọi $E_r(x)$ là tổng của mọi tích của $r$ biến khác nhau trong $x_1, \dots, x_{71}$. Nếu $x \in \{0, 1\}^{71}$ có $j$ số 1, thì $E_r(x) = \binom jr$. Đặt

$$ Q_2 = 1 - (1 - E_1)(1 - E_2)(1 - E_4), \qquad Q_3 = 1 - (1 - E_1^2)(1 - E_3^2) . $$

Khi đó $Q_2$ chẵn đúng khi $8 \mid j$. Modulo 3, mỗi nhân tử $1 - E_r^2$ là 0 hoặc 1, nên $Q_3$ chia hết cho 3 đúng khi $9 \mid j$. Các bậc là 7 và 8. Đặt $Q = 3 Q_2 + 4 Q_3$. Đa thức này đồng dư với $Q_2$ modulo 2 và với $Q_3$ modulo 3. Vậy $6 \mid Q(x)$ đúng khi $72 \mid j$. Vì $0 \le j \le 71$, điều này nghĩa là $j = 0$.

4. Với các giá trị 0 và 1, ta có thể thay $z_i^e$ bằng $z_i$. Vậy modulo 6, đa thức là $\sum_I c_I \prod_{i \in I} z_i$, trong đó $I$ chạy qua các tập con của $[71]$ có không quá 8 phần tử và $c_I \in \{0, \dots, 5\}$. Gọi $S_w$ là tập gồm mọi bộ ba $(I, u, c)$ với $1 \le c \le c_I$, trong đó $u$ là phần của từ $w$ tại các vị trí thuộc $I$. Các từ $w$ và $w'$ có một bộ ba chung $(I, u, c)$ đúng khi chúng trùng nhau tại mọi vị trí thuộc $I$. Vậy $\lvert S_w \cap S_{w'} \rvert = \sum_I c_I \prod_{i \in I} z_i$.
5. Với $w = w'$, mọi $z_i$ bằng 1, nên $\lvert S_w \rvert = \sum_I c_I = k$ là như nhau với mọi từ, và $k \equiv Q(0) \equiv 0 \pmod 6$. Với $w \ne w'$, có một $1 - z_i$ bằng 1, nên kích thước của giao không chia hết cho 6. Đặc biệt, các tập này khác nhau, nên $k > 0$. Có $q^{71}$ tập. Số $h$ các bộ ba không quá $5 \sum_{i \le 8} \binom{71}{i} q^i \le C q^8$ với $C = 5 \cdot 2^{71}$. Vậy $\binom h5 \le h^5 \le C^5 q^{40}$, và số này nhỏ hơn $q^{71}$ với $q$ lớn. Nguồn dùng các lũy thừa cao hơn của 2 và 3. Khi đó số biến tăng nhanh hơn bậc, và số tập lớn hơn mỗi lũy thừa cố định của $h$.
:::

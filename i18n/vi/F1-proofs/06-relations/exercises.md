---
title: Bài tập
source: content/F1-proofs/06-relations/exercises.md
source_hash: "7b463004"
translator: agent
reviewed_by: ""
---

::: exercise exr:rel-test-properties {level=1}
Với mỗi quan hệ sau, hãy xác định xem nó có phản xạ, đối xứng, phản đối xứng và bắc cầu hay không. Với mỗi câu trả lời, hãy đưa ra một chứng minh ngắn hoặc một phản ví dụ.

1. Trên $\mathbb{Z}$: $a \mathrel{R} b$ khi $a \leq b + 1$.
2. Trên $\mathbb{R}$: $x \mathrel{R} y$ khi $xy > 0$.
3. Trên $\mathbb{R}$: $x \mathrel{R} y$ khi $xy \geq 0$.
4. Trên $\mathbb{Z}$: $a \mathrel{R} b$ khi $a - b$ là một bội của 5.
5. Trên $\{1, 2, 3, 4\}$: $R = \{(1, 1), (2, 2), (3, 3), (4, 4), (1, 3), (3, 4), (1, 4)\}$.
6. Trên tập những người sống trong một thị trấn, mỗi người sống trên đúng một con phố: $p \mathrel{R} q$ khi $p$ và $q$ sống trên cùng một con phố.
:::

::: exercise exr:rel-tables-graphs {level=1}
Cho $A = \{1, 2, 3, 4\}$ và $R = \{(1, 2), (2, 3), (3, 4), (4, 1), (2, 2)\}$.

1. Hãy viết bảng của $R$ và vẽ đồ thị có hướng của nó.
2. Hãy viết $R^{-1}$ dưới dạng một tập các cặp, và vẽ đồ thị có hướng của nó.
3. Bạn phải thêm những cặp nào vào $R$ để nó trở thành phản xạ? Những cặp nào để nó trở thành đối xứng?
4. $R$ có phải là đồ thị của một hàm từ $A$ đến $A$ không? Còn $R^{-1}$ thì sao?
:::

::: exercise exr:rel-classes-compute {level=1}
Hãy tìm các lớp tương đương.

1. Đồng dư theo môđun 5 trên $\mathbb{Z}$. Liệt kê năm phần tử của mỗi lớp.
2. Trên $\mathbb{R}$, $x \sim y$ khi $x - y \in \mathbb{Z}$. Hãy mô tả $[0]$, $[\frac12]$ và $[\pi]$, và tìm một đại diện của mỗi lớp trong khoảng $[0, 1)$.
3. Trên $\mathbb{R}^2$, $(x, y) \sim (x', y')$ khi $x^2 + y^2 = x'^2 + y'^2$. Hãy mô tả các lớp như những hình trong mặt phẳng.
4. Quan hệ của @def:int-pair. Hãy liệt kê các cặp $(a, b)$ với $a, b \leq 5$ trong lớp của $(1, 3)$.
:::

::: exercise exr:rel-hasse-draw {level=1}
1. Hãy vẽ biểu đồ Hasse của các ước của 30 theo quan hệ chia hết. So sánh nó với @fig:hasse-subsets, và giải thích vì sao chúng giống nhau.
2. Hãy vẽ biểu đồ Hasse của $\{1, 2, \dots, 8\}$ theo quan hệ chia hết. Tìm các phần tử tối đại và các phần tử tối tiểu của nó. Có phần tử lớn nhất không?
3. Hãy vẽ biểu đồ Hasse của $\{1, 2, 3, 4\}$ theo $\leq$.
:::

::: exercise exr:rel-bounds-compute {level=1}
Trong $(\mathbb{R}, \leq)$, hãy tìm các cận trên, các cận dưới, cận trên nhỏ nhất và cận dưới lớn nhất của mỗi tập sau, nếu chúng tồn tại. Cũng cho biết tập đó có phần tử lớn nhất và phần tử nhỏ nhất hay không.

1. $(0, 1]$.
2. $\{\frac{1}{n} : n = 1, 2, 3, \dots\}$.
3. $\{x \in \mathbb{R} : x^2 < 4\}$.
4. $\{(-1)^n : n \in \mathbb{N}\}$.
5. $\mathbb{Z}$.
:::

::: exercise exr:rel-five-equivalences {level=2}
1. Hãy viết mỗi quan hệ trong năm quan hệ tương đương trên $\{1, 2, 3\}$ dưới dạng một tập các cặp, và cho biết phân hoạch của mỗi quan hệ.
2. Hãy chứng minh rằng một tập bốn phần tử có đúng 15 phân hoạch. Đếm chúng theo cỡ của các khối: $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ và $1 + 1 + 1 + 1$.
3. Có bao nhiêu quan hệ trên $\{1, 2, 3\}$ là phản xạ? Có bao nhiêu quan hệ vừa phản xạ vừa đối xứng?
:::

::: exercise exr:rel-congruence-classes {level=2}
Cho $n$ là một số nguyên dương.

1. Hãy chứng minh rằng $a \equiv b \pmod{n}$ khi và chỉ khi $a$ và $b$ có cùng số dư khi chia cho $n$.
2. Hãy viết bảng nhân của $\mathbb{Z}_4$ với các lớp $[0], [1], [2], [3]$.
3. Hãy chứng minh rằng bình phương của mỗi số nguyên đồng dư với 0 hoặc 1 theo môđun 4. Từ đó suy ra rằng không có số nguyên nào có dạng $4k + 3$ là tổng của hai số chính phương.
:::

::: exercise exr:rel-kernel-equivalence {level=2}
Cho $f \colon A \to B$ là một hàm, và trên $A$ cho $a \sim a'$ nghĩa là $f(a) = f(a')$.

1. Hãy chứng minh rằng $\sim$ là một quan hệ tương đương.
2. Hãy chứng minh rằng lớp của $a$ là nghịch ảnh $f^{-1}(\{f(a)\})$.
3. Hãy chứng minh rằng $\bar f([a]) = f(a)$ định nghĩa một hàm $\bar f \colon A/{\sim} \to B$, và $\bar f$ là đơn ánh.
4. Từ đó suy ra rằng $\bar f$ là một song ánh từ $A/{\sim}$ đến tập giá trị $f(A)$.
:::

::: exercise exr:rel-intersection-union {level=2}
Cho $R$ và $S$ là hai quan hệ tương đương trên một tập $A$, được xem như các tập con của $A \times A$.

1. Hãy chứng minh rằng $R \cap S$ là một quan hệ tương đương. Các lớp của nó là gì, nếu biểu diễn qua các lớp của $R$ và của $S$?
2. Hãy chỉ ra bằng một ví dụ trên $\{1, 2, 3\}$ rằng $R \cup S$ không nhất thiết là một quan hệ tương đương. Tính chất nào có thể không thỏa mãn?
3. Giao của hai thứ tự bộ phận trên $A$ có phải là một thứ tự bộ phận không?
:::

::: exercise exr:rel-well-defined {level=2}
Hãy xác định xem mỗi quy tắc sau có xác định tốt hay không. Hãy chứng minh điều đó, hoặc đưa ra hai đại diện của cùng một lớp cho hai giá trị khác nhau.

1. $f \colon \mathbb{Z}_6 \to \mathbb{Z}_3$, $f([a]) = [a]$.
2. $g \colon \mathbb{Z}_3 \to \mathbb{Z}_6$, $g([a]) = [a]$.
3. $h \colon \mathbb{Z}_6 \to \mathbb{Z}_6$, $h([a]) = [3a]$.
4. $k \colon \mathbb{Z}_5 \to \mathbb{Z}_5$, $k([a]) = [a^3 + 2a]$.
5. $p \colon \mathbb{Z}_4 \to \mathbb{Z}_4$, $p([a]) = [2^a]$, chỉ với $a \geq 0$.
:::

::: exercise exr:rel-lean-equivalence {level=2 lean=true}
Trong Lean với Mathlib, `Equivalence r` có nghĩa là quan hệ `r` phản xạ, đối xứng và bắc cầu. Chứng minh dưới đây chỉ ra rằng “có cùng số dư khi chia cho 3” là một quan hệ tương đương trên `ℕ`. Lệnh `constructor` tách mục tiêu thành ba tính chất, và mỗi dấu `·` mở đầu chứng minh của một tính chất.

```lean
example : Equivalence (fun a b : ℕ => a % 3 = b % 3) := by
  constructor
  · intro a
    rfl
  · intro a b h
    exact h.symm
  · intro a b c hab hbc
    sorry
```

Phần thứ nhất đúng nhờ `rfl`, vì cả hai vế đều là `a % 3`. Trong phần thứ hai, `h` là đẳng thức `a % 3 = b % 3`, và `h.symm` đảo chiều nó. Hãy thay `sorry` bằng một dòng, theo cùng phong cách, chứng minh `a % 3 = c % 3` từ `hab` và `hbc`. Sau đó hãy sửa chứng minh để chỉ ra điều tương tự cho số dư khi chia cho 7.
:::

::: exercise exr:rel-rationals-quotient {level=3}
Cho $F = \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$, tập các cặp số nguyên $(a, b)$ với $b \neq 0$. Cặp $(a, b)$ đại diện cho phân số $\frac{a}{b}$. Cho $(a, b) \sim (c, d)$ nghĩa là $ad = bc$.

1. Hãy chứng minh rằng $\sim$ là một quan hệ tương đương trên $F$. Trong chứng minh tính bắc cầu, hãy dùng điều kiện $d \neq 0$.
2. Hãy chứng minh rằng quy tắc $[(a, b)] + [(c, d)] = [(ad + bc, bd)]$ xác định tốt. Vì sao $bd \neq 0$?
3. Hãy chứng minh rằng quy tắc $[(a, b)] \cdot [(c, d)] = [(ac, bd)]$ xác định tốt.
4. Hãy chỉ ra rằng quy tắc $[(a, b)] \mapsto a$ không xác định tốt.
:::

::: exercise exr:rel-maximal-finite {level=3}
1. Hãy chứng minh rằng mỗi tập con hữu hạn khác rỗng $S$ của một tập sắp thứ tự bộ phận đều có một phần tử tối đại. (Bắt đầu từ một phần tử bất kỳ; nếu nó không tối đại, hãy chuyển sang một phần tử lớn hơn. Vì sao quá trình này phải dừng?)
2. Hãy chứng minh rằng nếu một tập sắp thứ tự bộ phận hữu hạn có đúng một phần tử tối đại, thì phần tử này là phần tử lớn nhất.
3. Hãy chỉ ra rằng phần 2 không còn đúng với các tập sắp thứ tự bộ phận vô hạn. Lấy $A = \mathbb{N} \cup \{m\}$, trong đó $\mathbb{N}$ có thứ tự $\leq$ của nó và $m$ không so sánh được với phần tử nào ngoài chính nó. Hãy chứng minh rằng $m$ là phần tử tối đại duy nhất, và $A$ không có phần tử lớn nhất.
:::

::: exercise exr:rel-int-pairs-multiplication {level=3}
Dùng quan hệ $\sim$ của @def:int-pair.

1. Hãy tìm cặp $(e, f)$ sao cho quy tắc $[(a, b)] \cdot [(c, d)] = [(e, f)]$ khớp với $(a - b)(c - d)$, trong đó $e$ và $f$ được dựng từ $a, b, c, d$ chỉ bằng phép cộng và phép nhân.
2. Hãy chứng minh rằng quy tắc này xác định tốt. (Thay đổi từng cặp một.)
3. Hãy chứng minh rằng $[(0, 1)] \cdot [(0, 1)] = [(1, 0)]$, tức là $(-1) \cdot (-1) = 1$.
:::

::: exercise exr:rel-lub-lcm {level=3}
Sắp thứ tự các số nguyên dương theo quan hệ chia hết.

1. Hãy chứng minh rằng cận trên nhỏ nhất của $\{a, b\}$ là bội chung nhỏ nhất của $a$ và $b$. Bạn có thể dùng sự kiện rằng mỗi bội chung của $a$ và $b$ là một bội của bội chung nhỏ nhất của chúng (Chương 8 chứng minh điều này).
2. Hãy tìm cận trên nhỏ nhất của tập mọi số nguyên dương, hoặc chứng minh rằng nó không tồn tại.
3. Thêm 0 vào tập và sắp thứ tự $\mathbb{N}$ theo quan hệ chia hết, trong đó $a \mid 0$ với mọi $a$. Hãy chỉ ra rằng 0 là phần tử lớn nhất, và mọi tập con của $\mathbb{N}$ đều có cận trên nhỏ nhất. (Bạn có thể dùng sự kiện rằng mọi tập khác rỗng các số nguyên dương đều có phần tử nhỏ nhất.)
:::

::: exercise exr:rel-lean-dvd-trans {level=3 lean=true}
Trong Lean, `a ∣ b` (gõ `\mid`) có nghĩa là `∃ c, b = a * c`. Hãy chứng minh rằng quan hệ chia hết có tính bắc cầu trên `ℕ`:

```lean
example (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  obtain ⟨k, hk⟩ := h1
  sorry
```

Sau `obtain`, giả thiết `hk` là `b = a * k`. Hãy lấy thừa số của `h2` theo cùng cách. Sau đó hãy cho thừa số của mục tiêu dưới dạng một cặp `⟨_, _⟩` gồm một số và một chứng minh, như trong chứng minh của @ex:rel-divides-order. Lệnh `rw` với `hk`, đẳng thức thứ hai và `Nat.mul_assoc` hoàn tất chứng minh. Cuối cùng, hãy tìm bổ đề của Mathlib chứng minh mệnh đề này trong một dòng.
:::

::: exercise exr:rel-szpilrajn {level=4 source=szpilrajn1930}
Một thứ tự toàn phần $\leq$ trên $A$ mở rộng một thứ tự bộ phận $\preceq$ nếu $a \preceq b$ kéo theo $a \leq b$. Chẳng hạn, $\leq$ trên các số nguyên dương mở rộng quan hệ chia hết.

1. Cho $\preceq$ là một thứ tự bộ phận trên một tập hữu hạn $A$ có $n$ phần tử. Hãy chứng minh rằng có một thứ tự toàn phần trên $A$ mở rộng $\preceq$. Lấy một phần tử tối tiểu $a_1$ của $A$ (nó tồn tại theo @exr:rel-maximal-finite, với thứ tự đảo ngược lại), rồi một phần tử tối tiểu $a_2$ của $A \setminus \{a_1\}$, và cứ thế tiếp tục. Sắp thứ tự $A$ thành $a_1, a_2, \dots, a_n$, và chứng minh rằng thứ tự này mở rộng $\preceq$.
2. Hãy tìm mọi thứ tự toàn phần trên $\{1, 2, 3, 4, 6, 12\}$ mở rộng quan hệ chia hết.
3. Năm 1930, Edward Szpilrajn chứng minh rằng mọi thứ tự bộ phận trên một tập bất kỳ, kể cả tập vô hạn, đều mở rộng được thành một thứ tự toàn phần [@szpilrajn1930]. Với các tập con hữu hạn của $\mathbb{N}$, bạn có thể tự tay dựng một thứ tự như vậy. Hãy tìm một thứ tự toàn phần trên tập các tập con hữu hạn của $\mathbb{N}$ sao cho $S \subsetneq T$ kéo theo $S$ đứng trước $T$. (So sánh phần tử lớn nhất của $(S \setminus T) \cup (T \setminus S)$.)
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao quan hệ “có cùng ngày sinh nhật với” chia những người trong một trường học thành các lớp, còn quan hệ “là bạn của” thì không. Tính chất nào trong ba tính chất của một quan hệ tương đương không thỏa mãn với quan hệ bạn bè?
- Một tập thương “quên đi” một số khác biệt giữa các phần tử. Hãy tìm những ví dụ ngoài toán học mà ở đó ta xem các đối tượng khác nhau là như nhau: những đồng xu cùng mệnh giá, các bản in của một cuốn sách, các nốt nhạc của một bài hát ở những quãng tám khác nhau. Quan hệ tương đương trong mỗi trường hợp là gì, và các lớp đại diện cho điều gì?
- Thứ tự từ điển có phải là thứ tự tốt nhất cho một cuốn từ điển không? Hãy bàn về các thứ tự khác trên các từ, chẳng hạn xếp theo độ dài trước, và xem mỗi thứ tự đó có những tính chất nào của một thứ tự toàn phần.

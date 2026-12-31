---
title: "Lời giải"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/solutions.md
source_hash: "4095897d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ptab-opening
1. A nhận các phiếu 1, 2, 6, B nhận 3, 5 và C nhận 4. Bảng Young là $126|35|4$.
2. Cả ba. Nếu ta bỏ phiếu cuối cùng của A, của B hoặc của C, thì còn lại các số $(2, 2, 1)$, $(3, 1, 1)$ và $(3, 2, 0)$, và mỗi dãy này đều không tăng.
3. Các độ dài móc của $(2, 2, 2)$ là $4, 3$ và $3, 2$ và $2, 1$, với tích 144. Vậy có $720/144 = 5$ thứ tự tốt.
:::

::: answer chk:ptab-lattice
1. Supremum là $(4, 3, 1)$ có cỡ 8, và infimum là $(3, 1)$ có cỡ 4. Tổng hai cỡ là $6 + 6 = 12$.
2. Xích là $\emptyset, (1), (2), (2, 1), (2, 2), (3, 2)$, và dãy lá phiếu là $1\,1\,2\,2\,1$.
3. Mỗi xích từ $\emptyset$ đến $(3, 1)$ đi qua $(1)$ ở bước 1. Vậy số xích là $f^{(3, 1)} = 3$.
:::

::: answer chk:ptab-skew
1. $(4, 2)/(2)$ có các ô $(1, 3), (1, 4), (2, 1), (2, 2)$, nên nó là một dải ngang và không phải là một dải dọc. $(3, 3)/(2)$ có hai ô trong cột 3 và ba ô trong hàng 2, nên nó không phải là dải nào cả. $(3, 2, 1)/(2, 1)$ có các ô $(1, 3), (2, 2), (3, 1)$, nên nó vừa là dải ngang vừa là dải dọc.
2. Số 1 ở cột 1 ghép với số 2 bên dưới nó. Hàng 1 có hai số 1 tự do và một số 2 tự do. Số 2 ở hàng 2 là ghép. Kết quả có các hàng $1\,1\,2\,2$ và $2\,3$.
3. Các dãy $(0, 2, 1, 0, \dots)$ và $(2, 1, 0, 0, \dots)$ có cùng các số hạng theo một thứ tự khác, nên ta áp dụng được @thm:ptab-bender-knuth.
:::

::: answer chk:ptab-up-down
1. $DU(1^2) = D\big((2, 1) + (1^3)\big) = (2) + (1^2) + (1^2)$ và $UD(1^2) = U(1) = (2) + (1^2)$. Hiệu là $(1^2)$.
2. Ở chỗ $D\emptyset = 0$. Với một điểm đầu $\lambda$ khác, số hạng $(U + D)^m D\lambda$ sẽ còn lại.
3. $t_8 = t_7 + 7\, t_6 = 232 + 7 \cdot 76 = 764$.
:::

::: answer chk:ptab-hillman-grassl
1. Cột đầu tiên không phải toàn số 0 là $s = 1$. Đường đi bắt đầu tại $(2, 1)$, đi sang phải đến $(2, 2)$ và đi lên đến $(1, 2)$. Ta ghi lại $(1, 1)$, với độ dài móc 3. Bây giờ cách điền là 0, nên $m(1, 1) = 1$ và mọi số khác là 0.
2. Các hàng là $0\,0\,2$ và $0\,0$; $0\,0\,1$ và $0\,1$; $0\,0\,0$ và $1\,1$; $0\,0\,0$ và $0\,2$.
3. Trong đoạn văn cuối, nếu $(t, j)$ là điểm đầu của đường đi. Ở đó cột bên trái phải là 0.
:::

::: answer chk:ptab-hook-formula
1. Các độ dài móc của $(4, 2)$ là $5, 4, 2, 1$ và $2, 1$, với tích 80, nên $f^{(4, 2)} = 9$. Các độ dài móc của $(3, 3)$ là $4, 3, 2$ và $3, 2, 1$, với tích 144, nên $f^{(3, 3)} = 5$.
2. Một cách điền là một cặp $a \leq b$. Các cặp có $a < b$ cho $S(q) = \frac{q}{(1 - q)(1 - q^2)}$, và các cặp có $a = b$ cho $R(q) = \frac{1}{1 - q^2}$. Tổng là $\frac{q + (1 - q)}{(1 - q)(1 - q^2)}$.
3. Theo tính đối xứng, xác suất là $\frac{1}{3}$. Đó là thể tích của $V_{(2, 1)}$.
:::

::: answer chk:ptab-skew-counting
1. Hành trình là $(3, 1), (2, 1), (2, 2), (1, 2), (1, 3)$, nên $w = 3\,2\,5\,1\,4$.
2. Các biểu đồ kích thích là $\{(1, 1)\}$ và $\{(2, 2)\}$, vì $(3, 3)$ không phải là một ô. Các độ dài móc là $4, 3, 2$ và $3, 2, 1$, với tích 144. Vậy $f^{(3, 3)/(1)} = 5! \left(\frac{4}{144} + \frac{2}{144}\right) = 5$.
3. Không có ô nào của $\lambda$ nằm ngoài $\mu$, nên không có bước nào thực hiện được. Tích theo tập ô rỗng là 1 và $N = 0$, nên công thức nói rằng $f^{\lambda/\lambda} = 1$. Cách điền rỗng là bảng Young duy nhất.
:::

::: answer chk:ptab-map
1. Các bảng Young có các cột $1, 2$ và $1, 3$ và $2, 3$. Tổng là $x_1 x_2 + x_1 x_3 + x_2 x_3$, và tổng này đối xứng.
2. Đó là $132$, $213$, $231$ và $312$. Có $4 = 2^2$ thứ tự như vậy, và $f^{(2, 1)} = 2$.
3. Các phần tử cấp 2 là $(2, 0)$, $(0, 1)$ và $(2, 1)$. Mỗi phần tử sinh một nhóm con cấp 2, nên có $3 = p + 1$ nhóm con.
:::

## Bài tập

::: solution exr:ptab-partitions-five
Các phân hoạch là $(5)$, $(4, 1)$, $(3, 2)$, $(3, 1^2)$, $(2^2, 1)$, $(2, 1^3)$ và $(1^5)$. Phép lấy liên hợp đổi chỗ $(5)$ và $(1^5)$, $(4, 1)$ và $(2, 1^3)$, $(3, 2)$ và $(2^2, 1)$. Phân hoạch $(3, 1^2)$ là liên hợp của chính nó.
:::

::: solution exr:ptab-list-three-two
Các bảng Young và các dãy lá phiếu của chúng là

$$ \begin{aligned} 123|45 &: 1\,1\,1\,2\,2, & \quad 124|35 &: 1\,1\,2\,1\,2, & \quad 125|34 &: 1\,1\,2\,2\,1, \\ 134|25 &: 1\,2\,1\,1\,2, & \quad 135|24 &: 1\,2\,1\,2\,1 . \end{aligned} $$

Vậy $f^{(3, 2)} = 5$. Phân hoạch $(3, 2)$ phủ $(2, 2)$ và $(3, 1)$, với $f^{(2, 2)} = 2$ và $f^{(3, 1)} = 3$, và $2 + 3 = 5$.
:::

::: solution exr:ptab-hooks-four-two-one
Phân hoạch liên hợp là $(3, 2, 1, 1)$. Các độ dài móc là $6, 4, 2, 1$ ở hàng 1, $3, 1$ ở hàng 2 và $1$ ở hàng 3. Tích của chúng là $48 \cdot 3 = 144$. Vậy $f^{(4, 2, 1)} = 5040/144 = 35$.
:::

::: solution exr:ptab-weight-chain
Các hàng $1\,1\,2\,4$, $2\,3$ và $4$ không giảm. Các cột là $1, 2, 4$ và $1, 3$ và $2$ và $4$, và chúng tăng ngặt. Trọng số là $(2, 2, 1, 2)$. Xích là

$$ \emptyset \subseteq (2) \subseteq (3, 1) \subseteq (3, 2) \subseteq (4, 2, 1) . $$

Các dải là $\{(1, 1), (1, 2)\}$, $\{(1, 3), (2, 1)\}$, $\{(2, 2)\}$ và $\{(1, 4), (3, 1)\}$. Trong mỗi dải, các ô nằm trong các cột khác nhau.
:::

::: solution exr:ptab-du-three-one
Thêm một ô cho $U(3, 1) = (4, 1) + (3, 2) + (3, 1, 1)$. Vậy

$$ DU(3, 1) = \big((4) + (3, 1)\big) + \big((3, 1) + (2, 2)\big) + \big((3, 1) + (2, 1, 1)\big) . $$

Bỏ một ô cho $D(3, 1) = (2, 1) + (3)$. Vậy

$$ UD(3, 1) = \big((3, 1) + (2, 2) + (2, 1, 1)\big) + \big((4) + (3, 1)\big) . $$

Tổng thứ nhất chứa $(3, 1)$ ba lần, còn tổng thứ hai chứa nó hai lần. Các số hạng khác trùng nhau.
:::

::: solution exr:ptab-catalan
Các độ dài móc của $(n, n)$ là $n + 1, n, \dots, 2$ ở hàng 1 và $n, n - 1, \dots, 1$ ở hàng 2. Tích của chúng là $(n + 1)!$ và $n!$. Vậy

$$ f^{(n, n)} = \frac{(2n)!}{(n + 1)!\, n!} = \frac{1}{n + 1} \binom{2n}{n} . $$

Để có song ánh, cho bước $k$ của đường đi đi lên nếu $k$ nằm ở hàng 1 của bảng Young, và đi xuống nếu $k$ nằm ở hàng 2. Theo phần 3 của @prop:ptab-chains, các bảng Young tương ứng với các dãy lá phiếu có $n$ chữ 1 và $n$ chữ 2. Điều kiện lá phiếu nói rằng không có phần đầu nào của đường đi có số bước đi xuống nhiều hơn số bước đi lên. Đó là điều kiện của một đường Dyck.
:::

::: solution exr:ptab-two-rows
Theo @lem:ptab-strips với các ô đơn, $f^{\lambda/\mu}$ là số các xích bão hòa từ $(c, d)$ đến $(a, b)$. Một xích như vậy là một đường đi trong mặt phẳng có $N$ bước từ điểm $(c, d)$ đến $(a, b)$. Mỗi bước cộng 1 vào một tọa độ, và mọi điểm $(x, y)$ thỏa mãn $x \geq y$.

Nếu không có điều kiện, có $\binom{N}{a - c}$ đường đi, ứng với cách chọn các bước theo hướng $x$. Một đường đi vi phạm điều kiện thì gặp đường thẳng $y = x + 1$. Phản xạ qua đường thẳng này phần của đường đi đứng trước điểm gặp đầu tiên. Phép phản xạ biến $(x, y)$ thành $(y - 1, x + 1)$, nên đường đi mới bắt đầu tại $(d - 1, c + 1)$ và kết thúc tại $(a, b)$. Ngược lại, một đường đi từ $(d - 1, c + 1)$ đến $(a, b)$ bắt đầu trên hoặc phía trên đường thẳng, vì $c + 1 \geq d = (d - 1) + 1$, và kết thúc phía dưới đường thẳng, vì $a \geq b$. Vậy nó gặp đường thẳng, và phản xạ phần đầu của nó cho lại một đường đi xấu. Số đường đi xấu bằng số mọi đường đi từ $(d - 1, c + 1)$ đến $(a, b)$. Các đường đi này có $N$ bước, và $a - d + 1$ bước trong số đó đi theo hướng $x$. Vậy có $\binom{N}{a - d + 1}$ đường đi xấu. Nếu $a - d + 1 > N$, tức là $b < c + 1$, thì không có đường đi xấu nào.
:::

::: solution exr:ptab-distributive

1. Infimum và supremum là giao và hợp của các tập ô. Một ô nằm trong vế trái khi và chỉ khi nó nằm trong $\lambda$ và nằm trong ít nhất một trong hai phân hoạch $\mu$ và $\nu$. Điều này cũng đúng cho vế phải.
2. Các phân hoạch được $\lambda$ phủ nhận được bằng cách bỏ đi một góc. Vậy số các phân hoạch này bằng số góc. Theo chứng minh của @prop:ptab-commutation, đây là số các giá trị khác nhau trong các phần khác 0 của $\lambda$. Số này là 1 khi và chỉ khi mọi phần khác 0 đều bằng nhau và có ít nhất một phần như vậy. Khi đó biểu đồ là một hình chữ nhật.
:::

::: solution exr:ptab-inverse-hg
Theo thứ tự của chứng minh, các ô được ghi là $(1, 1)$, $(2, 2)$, $(1, 3)$, $(1, 3)$. Ta đi qua danh sách này từ cuối và mỗi lần cộng 1 dọc theo đường đi ngược.

1. Với $(1, 3)$, đường đi ngược là ô $(1, 3)$. Sau hai bước như vậy, các hàng là $0\,0\,2$ và $0\,0$.
2. Với $(2, 2)$, đường đi ngược là ô $(2, 2)$. Các hàng là $0\,0\,2$ và $0\,1$.
3. Với $(1, 1)$, đường đi ngược bắt đầu tại $(1, 3)$ và đi sang trái đến $(1, 2)$. Số 1 bên dưới khác 0, nên nó đi sang trái đến $(1, 1)$. Số 0 bên dưới bằng số trong ô $(1, 1)$, nên nó đi xuống $(2, 1)$ và dừng. Các hàng là $1\,1\,3$ và $1\,1$.

Cỡ là $7 = 4 + 1 + 1 + 1$. Để kiểm tra: đường đi trong cách điền cuối cùng bắt đầu tại $(2, 1)$ và đi lên đến số bằng nó ở $(1, 1)$. Sau đó nó đi sang phải đến $(1, 2)$ và đến $(1, 3)$. Đường đi có 4 ô và ghi lại $(1, 1)$. Tiếp theo $(2, 2)$ được ghi, và $(1, 3)$ được ghi hai lần.
:::

::: solution exr:ptab-small-walks

1. Sau bước đầu tiên, mỗi hành trình ở $(1)$. Ba hành trình là $\emptyset, (1), \emptyset, (1), \emptyset$, rồi $\emptyset, (1), (2), (1), \emptyset$ và $\emptyset, (1), (1^2), (1), \emptyset$.
2. Các hành trình độ dài 3 đi ra từ $\emptyset$ kết thúc tại $(3)$, $(2, 1)$, $(1^3)$ hoặc $(1)$. Có một hành trình đến $(3)$, có hai hành trình đến $(2, 1)$, và có một hành trình đến $(1^3)$. Có ba hành trình đến $(1)$, vì sau hai bước hành trình ở $\emptyset$, $(2)$ hoặc $(1^2)$, và có một hành trình đến mỗi phân hoạch này. Một hành trình đóng độ dài 6 gồm một hành trình độ dài 3 và đảo ngược của một hành trình khác có cùng điểm cuối. Vậy có $1 + 4 + 1 + 9 = 15 = 1 \cdot 3 \cdot 5$ hành trình đóng.
:::

::: solution exr:ptab-involution-compute
Hệ thức truy hồi cho $1, 1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496$ với $n = 0, \dots, 10$. Với $n = 11, \dots, 20$, nó cho

$$ \begin{aligned} & 35696, \quad 140152, \quad 568504, \quad 2390480, \quad 10349536, \\ & 46206736, \quad 211799312, \quad 997313824, \quad 4809701440, \quad 23758664096 . \end{aligned} $$

Các hàm `Involutions` và `HookCount` của `examples/D6/tableaux` tính theo cả hai cách, và bài kiểm thử so sánh chúng với mọi $n \leq 20$. Với $n = 20$, cách thứ hai cần cả $p(20) = 627$ phân hoạch của 20.
:::

::: solution exr:ptab-hook-sum
Theo @eq:ptab-hook, tổng các độ dài móc là tổng của ba số hạng. Các số $\lambda_i - j$ với $j = 1, \dots, \lambda_i$ là $0, 1, \dots, \lambda_i - 1$, với tổng $\binom{\lambda_i}{2}$. Trong cột $j$ của $\lambda'$, các số $i - 1$ với các hàng $i = 1, \dots, \lambda_j$ cũng có tổng $\binom{\lambda_j}{2}$. Lấy tổng theo mọi cột của $\lambda'$, ta được $n(\lambda')$, vì $n(\lambda')$ là tổng các số $i - 1$ theo mọi ô $(i, j)$ của $\lambda'$. Vậy $\sum_{c}(\lambda_i - j) = n(\lambda')$. Theo phép đối xứng, $\sum_c (\lambda'_j - i) = n(\lambda)$. Số hạng thứ ba là 1 và cho $\lvert \lambda \rvert$.
:::

::: solution exr:ptab-square-rpp
Gọi $x$ là số ở ô $(1, 1)$, gọi $x + u$ và $x + v$ là các số ở $(1, 2)$ và $(2, 1)$, và gọi $x + \max(u, v) + w$ là số ở $(2, 2)$. Các số $x, u, v, w \geq 0$ là tự do, và cỡ là $4x + u + v + \max(u, v) + w$.

Trước hết lấy tổng theo $u$ và $v$. Đặt $k = \min(u, v)$ và $i = \lvert u - v \rvert$. Khi đó $u + v + \max(u, v) = 3k + 2i$. Với $i = 0$ có một cặp $(u, v)$, và với $i \geq 1$ có hai cặp. Vậy tổng theo $u$ và $v$ là

$$ \frac{1}{1 - q^3} \left( 1 + \frac{2q^2}{1 - q^2} \right) = \frac{1 + q^2}{(1 - q^2)(1 - q^3)} . $$

Các tổng theo $x$ và $w$ cho các thừa số $\frac{1}{1 - q^4}$ và $\frac{1}{1 - q}$. Vì $1 - q^4 = (1 - q^2)(1 + q^2)$, tích là $\frac{1}{(1 - q)(1 - q^2)^2(1 - q^3)}$.
:::

::: solution exr:ptab-lean-conjugate
Mathlib có các sự kiện này dưới các tên `YoungDiagram.card_transpose`, `YoungDiagram.transpose_transpose` và `YoungDiagram.transpose_le_iff`. Các chứng minh dưới đây chỉ dùng mô tả các ô của biểu đồ liên hợp. Ô $(i, j)$ nằm trong liên hợp của $\mu$ khi và chỉ khi $(j, i)$ nằm trong $\mu$.

```lean
example (μ : YoungDiagram) : μ.transpose.card = μ.card :=
  Finset.card_map _

example (μ : YoungDiagram) : μ.transpose.transpose = μ := by
  ext ⟨i, j⟩
  simp only [YoungDiagram.mem_cells, YoungDiagram.mem_transpose, Prod.swap_swap]

example (μ ν : YoungDiagram) : μ.transpose ≤ ν.transpose ↔ μ ≤ ν := by
  constructor
  · intro h c hc
    have hc' : c.swap ∈ μ.transpose := by simpa using hc
    have hν : c.swap ∈ ν.transpose := h hc'
    simpa using hν
  · intro h c hc
    exact YoungDiagram.mem_transpose.mpr (h (YoungDiagram.mem_transpose.mp hc))
```

Chứng minh thứ nhất dùng việc các ô của biểu đồ liên hợp là ảnh của các ô của $\mu$ qua một đơn ánh. Hai chứng minh còn lại biến mỗi khẳng định thành một khẳng định về từng ô.
:::

::: solution exr:ptab-walks-any-end
Gọi $c_n(\lambda)$ là hệ số của $\lambda$ trong $(U + D)^n \emptyset$. Công thức $D(U + D)^n \emptyset = n (U + D)^{n-1} \emptyset$ trong chứng minh của @prop:ptab-closed-walks cho, với $n \geq 1$,

$$ (U + D)^{n+1} \emptyset = U (U + D)^n \emptyset + n (U + D)^{n-1} \emptyset . $$

Vậy $c_{n+1}(\lambda) = \sum_\mu c_n(\mu) + n\, c_{n-1}(\lambda)$, trong đó $\mu$ chạy trên các phân hoạch được $\lambda$ phủ. Ta quy nạp theo $n$. Với $n = 0$ và $n = 1$, các tổng là $\emptyset$ và $(1)$, đúng như khẳng định. Đặt $k = \lvert \lambda \rvert$. Nếu $n + 1 - k$ lẻ hoặc âm thì mọi số hạng đều là 0. Trong trường hợp khác, khẳng định cho $n$ và $n - 1$ cùng với @eq:ptab-recurrence cho, với $1 \leq k \leq n - 1$,

$$ c_{n+1}(\lambda) = \binom{n}{k-1} (n - k)!!\, f^\lambda + n \binom{n-1}{k} (n - k - 2)!!\, f^\lambda . $$

Ta có $n \binom{n-1}{k} = (n - k) \binom{n}{k}$ và $(n - k)(n - k - 2)!! = (n - k)!!$. Vậy

$$ c_{n+1}(\lambda) = \left( \binom{n}{k-1} + \binom{n}{k} \right) (n - k)!!\, f^\lambda = \binom{n+1}{k} (n - k)!!\, f^\lambda . $$

Với $k = 0$, số hạng thứ nhất không có, và số hạng thứ hai là $n\,(n - 2)!! = n!!$. Với $k = n + 1$, chỉ có số hạng thứ nhất, bằng $\binom{n}{n} (-1)!! f^\lambda = f^\lambda$. Cả hai đều khớp với khẳng định.

Hệ số $c_n(\lambda)$ là số các hành trình độ dài $n$ từ $\emptyset$ đến $\lambda$. Công thức trông như việc chọn $k$ trong $n$ bước, một xích đến $\lambda$, và một cách ghép cặp $n - k$ bước còn lại.
:::

::: solution exr:ptab-two-row-count
Các hình dạng là $(n - b, b)$ với $0 \leq b \leq \lfloor n/2 \rfloor$. Công thức của @exr:ptab-two-rows với $c = d = 0$ cho $f^{(n - b, b)} = \binom{n}{n - b} - \binom{n}{n - b + 1} = \binom{n}{b} - \binom{n}{b - 1}$. Tổng theo $b$ là một tổng rút gọn liên tiếp, và còn lại $\binom{n}{\lfloor n/2 \rfloor}$.

Theo phần 3 của @prop:ptab-chains, số này đếm các từ độ dài $n$ trên các chữ 1 và 2 trong đó không có phần đầu nào có số chữ 2 nhiều hơn số chữ 1. Nếu 1 là một bước đi lên và 2 là một bước đi xuống, đây là các đường đi có $n$ bước bắt đầu ở độ cao 0 và không bao giờ xuống dưới 0. Chúng có thể kết thúc ở độ cao bất kỳ.
:::

::: solution exr:ptab-naruse-strip
Một bước của một đường đi làm $j - i$ tăng thêm 1. Vậy một đường đi có một ô trên mỗi đường chéo $j - i = d$ với $d$ từ $1 - \ell$ đến $\lambda_1 - 1$. Như vậy có $N = \lambda_1 + \ell - 1$ ô. Viền chứa ô cuối cùng của $\lambda$ trên mỗi đường chéo này, nên viền cũng có $N$ ô.

*Phần 1.* Cho $D$ là một tập ô sao cho $\lambda \setminus D$ là một đường đi, và thực hiện một bước kích thích từ $(i, j)$ đến $(i + 1, j + 1)$. Các ô $(i + 1, j)$, $(i + 1, j + 1)$, $(i, j + 1)$ nằm trên các đường chéo kề nhau, nên chúng nối tiếp nhau trên đường đi. Bước kích thích thay ô ở giữa bằng $(i, j)$, và kết quả lại là một đường đi.

Ngược lại, cho $A$ là một đường đi không nằm trong viền. Gọi một ô $(a, b)$ của $A$ là ô trong nếu $(a + 1, b + 1) \in \lambda$. Ô đầu tiên và ô cuối cùng của $A$ không phải là ô trong. Cho $(a, b)$ là một ô trong. Nếu đường đi rời nó đi lên thì $(a - 1, b)$ cũng là ô trong, vì $(a, b + 1) \in \lambda$. Nếu đường đi đến nó từ bên trái thì $(a, b - 1)$ cũng là ô trong, vì $(a + 1, b) \in \lambda$. Vậy hãy bắt đầu tại một ô trong và đi tới dọc theo đường đi cho đến khi đường đi rời một ô trong sang bên phải. Sau đó đi lùi lại cho đến khi đường đi đến một ô trong từ bên dưới. Đường đi rời mọi ô trên quãng lùi này sang bên phải. Ô $(i, j)$ mà ta đến được là ô trong, và đường đi đi từ $(i + 1, j)$ đến $(i, j)$ rồi đến $(i, j + 1)$. Ô $(i + 1, j + 1)$ nằm trong $\lambda$ và không nằm trên đường đi. Thay $(i, j)$ bằng $(i + 1, j + 1)$. Ta được một đường đi $A'$, và $\lambda \setminus A$ nhận được từ $\lambda \setminus A'$ bằng bước kích thích từ $(i, j)$ đến $(i + 1, j + 1)$.

Lặp lại việc này. Tổng các $i + j$ theo các ô tăng lên, nên ta dừng tại một đường đi nằm trong viền. Cả đường đi đó và viền đều có $N$ ô, nên đường đi đó chính là viền. Có ít nhất một đường đi, cụ thể là đường đi lên theo cột 1 rồi dọc theo hàng 1. Vậy viền là một đường đi, và viền là $\lambda \setminus \mu$. Do đó mỗi đường đi $A$ là $\lambda \setminus D$ với một biểu đồ kích thích $D$ nào đó, và theo đoạn thứ nhất, phần bù của mỗi biểu đồ kích thích là một đường đi.

*Phần 2.* Theo @eq:ptab-hook, ta có thể viết $h(i, j) = x_i + y_j$ với $x_i = \lambda_i - i + 1$ và $y_j = \lambda'_j - j$. Gọi các đáy theo thứ tự của đường đi là $(i_1, j_1), \dots, (i_r, j_r)$. Trước đáy đầu tiên, đường đi chỉ đi lên, nên $j_1 = 1$. Sau đáy cuối cùng, nó chỉ đi sang phải, nên $i_r = 1$. Giữa hai đáy có một đỉnh, và đỉnh đó là ô $(i_k, j_{k+1})$. Vậy tổng theo các đáy trừ đi tổng theo các đỉnh là

$$ \sum_{k=1}^r (x_{i_k} + y_{j_k}) - \sum_{k=1}^{r-1} (x_{i_k} + y_{j_{k+1}}) = x_{i_r} + y_{j_1} = x_1 + y_1 = h(1, 1) . $$

Và $h(1, 1) = \lambda_1 + \ell - 1 = N$.

*Phần 3.* Viết $F(A \setminus p)$ cho tích các $\frac{1}{h(c)}$ theo các ô $c \neq p$ của $A$. Theo phần 2

$$ N\, G(\lambda) = \sum_A \sum_{p \text{ là đáy của } A} F(A \setminus p) - \sum_A \sum_{p \text{ là đỉnh của } A} F(A \setminus p) . $$

Nếu $(i + 1, j + 1)$ là một đỉnh của $A$, hãy thay nó bằng $(i, j)$. Ta được một đường đi $A'$ có đáy $(i, j)$, và các ô còn lại giữ nguyên. Đáy này là ô trong. Ngược lại, mỗi đáy là ô trong của một đường đi trở thành một đỉnh theo cách này. Vậy các đỉnh triệt tiêu mọi đáy là ô trong. Các đáy không phải là ô trong nằm trong viền, và chúng còn lại.

Cho $p = (i, j)$ là một đáy như vậy của $A$. Các ô của $A$ đứng trước $p$ nằm trong các hàng phía dưới hàng $i$, và các ô đứng sau $p$ nằm trong các cột bên phải cột $j$. Gọi $B$ là phân hoạch tạo bởi các hàng của $\lambda$ phía dưới hàng $i$. Gọi $C$ là phân hoạch tạo bởi các cột của $\lambda$ bên phải cột $j$. Nếu $p$ không phải là ô đầu tiên của $A$ thì $(i + 1, j) \in \lambda$ và $(i + 1, j + 1) \notin \lambda$, nên $\lambda_{i+1} = j$. Các ô đứng trước $p$ lập thành một đường đi của $B$ từ ô ở góc dưới bên trái của $B$ đến ô cuối $(i + 1, j)$ của hàng đầu tiên của $B$. Nếu $p$ là ô đầu tiên thì $i = \ell$ và $B$ rỗng. Tương tự, các ô đứng sau $p$ lập thành một đường đi của $C$, và $C$ rỗng nếu $p$ là ô cuối cùng. Ngược lại, một đường đi của $B$, ô $p$ và một đường đi của $C$ cùng nhau lập thành một đường đi của $\lambda$ có đáy $p$. Móc của một ô trong $B$ hoặc trong $C$ giống như móc của ô đó trong $\lambda$. Các ô $p$ có thể có là các đáy của chính viền, vì các ô kề $(i + 1, j)$ và $(i, j + 1)$ của $p$ trên đường đi cũng nằm trong viền. Vậy

$$ N\, G(\lambda) = \sum_{p \text{ là đáy của viền}} G(B_p)\, G(C_p) . $$

*Phần 4.* Đặt $g(\lambda) = \frac{1}{N!} f^{\lambda/\mu}$, với $g(\emptyset) = 1$. Trong một cách điền viền, mỗi điều kiện là giữa hai ô kề nhau trên đường đi. Một bước đi lên dẫn đến một số nhỏ hơn, và một bước sang phải dẫn đến một số lớn hơn. Trong một bảng Young chuẩn, số 1 đứng ở một đáy $p$ của viền. Các ô còn lại lập thành viền của $B_p$ và viền của $C_p$. Không có điều kiện nào giữa hai phần, nên ta chọn $N_B$ số trong $N - 1$ số còn lại để đặt vào $B_p$. Điều này cho

$$ f^{\lambda/\mu} = \sum_p \frac{(N - 1)!}{N_B!\, N_C!} f_B f_C , $$

trong đó $N_B$ và $N_C$ là cỡ của viền của $B_p$ và của $C_p$, còn $f_B$ và $f_C$ là số bảng Young chuẩn của hai viền đó. Chia cho $(N - 1)!$, ta được $N\, g(\lambda) = \sum_p g(B_p)\, g(C_p)$. Đây là hệ thức truy hồi của phần 3 với cùng điểm khởi đầu. Viền của $B_p$ và của $C_p$ nhỏ hơn, nên quy nạp theo $N$ cho $g = G$. Do đó

$$ f^{\lambda/\mu} = N!\, G(\lambda) = N! \sum_D \prod_{c \in \lambda \setminus D} \frac{1}{h(c)} . $$
:::

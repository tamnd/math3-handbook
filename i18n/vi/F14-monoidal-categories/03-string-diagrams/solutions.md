---
title: Lời giải
source: content/F14-monoidal-categories/03-string-diagrams/solutions.md
source_hash: "e5a366d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:strd-diagrams
1. Các tầng là $((), i, a)$ và $((), m, ())$. Các từ là $a$, rồi $a \, a$, rồi $a$.
2. Tầng thứ nhất có nguồn $a \, a \, a \, a$. Các từ là $a^4$, $a^3$, $a^2$ và $a$, nên nguồn là $a^4$ và đích là $a$.
3. Trong danh sách thứ ba, $k$ là tầng thứ hai và $f$ là tầng cuối cùng, nên ở đó $k$ đứng cao hơn $f$. Trong hai danh sách đầu, $f$ đứng cao hơn.
:::

::: answer chk:strd-interchange
1. Hai biểu đồ là $((), f, b), (a, g, ())$ và $(a, g, ()), ((), f, b)$. Bước này có $u = v = w = ()$.
2. Không. Từ ở giữa hai tầng là $b \, a$, với $t(g) = b$ và $s(f) = a$. Chỉ dạng thứ nhất của bước hoán đổi áp dụng được, với $g$ là hộp bên trái. Nó cho lại $((), f, ())$, $((), g, ())$.
3. Nó dùng $4 \cdot 5 = 20$ bước.
:::

::: answer chk:strd-value
1. Một cách chọn là $X_m \circ (1 \otimes X_i) \circ \rho^{-1} \colon X_a \to X_a \otimes I \to X_a \otimes X_a \to X_a$. Nó chứa $\rho^{-1}$.
2. Có: lấy $X_f = 1$. Không suy ra được, vì một bước hoán đổi giữ nguyên số tầng, mà hai biểu đồ có hai tầng và một tầng.
3. Chứng minh chỉ cần phạm trù $\mathcal{D}(\Sigma)$, vốn là ngặt. Với ít phạm trù hơn trong giả thiết, hệ quả nói được nhiều hơn.
:::

::: answer chk:strd-calculus
1. Quy tắc thứ nhất có hai cây ba lá. Hai quy tắc kia có một sợi bắt đầu tại $i$ và nhập vào sợi $a$ từ bên trái hoặc từ bên phải. Vế phải của chúng là một sợi thẳng.
2. Trên sợi bên trái có hai hộp $z$, và quy tắc thay chúng bằng một hộp. Vậy hợp thành là $z \otimes z$.
3. Ảnh gương, và hình quay nửa vòng. Chính hình đó và hình lộn ngược có vô hướng ở bên trái.
:::

::: answer chk:strd-decide
1. Các cột có 2, 1 và 1 hộp, nên có $4!/2! = 12$ biểu đồ.
2. Lớp có $3! = 6$ biểu đồ, mỗi thứ tự một biểu đồ, vì mỗi cặp kề nhau đều hoán đổi được. Phần 2 không áp dụng được, vì các từ là rỗng.
:::

::: answer chk:strd-functors
1. Ở giữa $R$ và $L$ là $\mathcal{D}$, và ở bên ngoài là $\mathcal{C}$.
2. Hình có các sợi $L \, R$ ở trên, và một cung của $\eta$ mở ra giữa chúng. Luật đối kết hợp $(\delta L R) \circ \delta = (L R \delta) \circ \delta$ là một bước hoán đổi của hai bản sao của $\eta$.
:::

## Bài tập

::: solution exr:strd-layers
$m \circ (m \otimes 1)$ có các tầng $((), m, a)$, $((), m, ())$. Công thức $m \circ (i \otimes m)$ có các tầng $((), i, a \, a)$, $(a, m, ())$, $((), m, ())$. Công thức $(m \otimes 1) \circ (1 \otimes i \otimes 1)$ có các tầng $(a, i, a)$, $((), m, a)$. Chỉ công thức thứ hai có một danh sách khác: $i$ và $m$ thứ nhất hoán đổi được, và điều này cho $((), m, ())$, $((), i, a)$, $((), m, ())$. Trong hai công thức kia, hộp thứ hai dùng một sợi của hộp thứ nhất.
:::

::: solution exr:strd-formula
1. Các từ là $a$, $b \, b$, $b$, $a$. Công thức là $h \circ (g \otimes 1) \circ f$.
2. Các từ là $a \, a$, $a \, b \, b$, $b \, b \, b \, b$, $b \, b \, b$. Công thức là $(1 \otimes g \otimes 1 \otimes 1) \circ (f \otimes f)$.
3. Các từ là $b \, b$, $a \, b$, $a$, $b \, b$. Công thức là $f \circ (h \otimes g)$.
:::

::: solution exr:strd-orders
1. Có $5!/(2! \, 3!) = 10$ biểu đồ: LLRRR, LRLRR, LRRLR, LRRRL, RLLRR, RLRLR, RLRRL, RRLLR, RRLRL, RRRLL.
2. Có $4!/(1! \, 1! \, 2!) = 12$ biểu đồ.
:::

::: solution exr:strd-equal
1 và 2 tương đương qua một bước với $u = v = w = ()$. Cả 5 và 6 cũng tương đương: trong 5, đích của $e$ là rỗng, và bước với $u = v = w = ()$ cho $(a, f, ())$, $((), e, a)$. Không có cặp nào khác. Các biểu đồ từ 1 đến 4 có đích $a \, a$, còn 5 và 6 có đích $a$. Lớp của 1 là $\{1, 2\}$, vì hai biểu đồ này không có bước nào khác. Lớp của 3 gồm 3 và $(a, f, ()), ((), g, a)$. Biểu đồ 4 không có bước nào.
:::

::: solution exr:strd-floating
1. Đây là @lem:strd-exchange cho các biểu đồ $s \colon () \to ()$ và $f \colon p \to q$: $(1_{()} \cdot f) \circ (s \cdot p) \sim (s \cdot q) \circ f$. Với $s$ ở bên phải, ta áp dụng bổ đề cho $f$ và $s$.
2. Cả hai biểu đồ có một tầng, nên chúng không có bước nào. Các tầng $((), s, a)$ và $(a, s, ())$ khác nhau.
3. Nếu $q = ()$, thì $s \cdot q = s = q \cdot s$, và hai vế là cùng một danh sách. Nếu $p = ()$, thì phần 1 cho $(s \cdot q) \circ f \sim f \circ s$, và với $s$ ở bên phải, $(q \cdot s) \circ f \sim f \circ s$. Vậy một vô hướng có thể đi vòng quanh một hộp không có sợi nào ở trên.
:::

::: solution exr:strd-subsets
1. Trong @eq:strd-move, ta có $s(f) = s(g) = ()$ và $t(f) = t(g) = a$. Với $u = a^j$ và $v = a^l$, các số $(j, j + 1 + l)$ được thay bằng $(j + l, j)$. Vậy quy tắc là $(j, j') \leftrightarrow (j' - 1, j)$ với $j' > j$.
2. Nếu hai số kề nhau $(x, y)$ có $x \ge y$, thì quy tắc thay chúng bằng $(y, x + 1)$, và hai số này tăng. Tổng của mọi số tăng thêm 1. Các số nhiều nhất là $n - 1$, nên tổng bị chặn, và quá trình kết thúc. Khi kết thúc, mọi cặp số kề nhau đều tăng.
3. Các biểu đồ $a^m \to a^n$ có các số tăng $j_1 < \dots < j_{n - m}$ ứng với các tập con của $\{0, \dots, n - 1\}$ có $n - m$ phần tử. Mỗi hộp sau đứng ở bên phải các hộp trước, nên $j_1, \dots, j_{n - m}$ là các chỗ của các sợi mới trong đích, đếm từ 0. Mỗi tập con đều xuất hiện: ta có $j_i \le n - 1 - (n - m - i) = m + i - 1$, và đây là số sợi ở trên tầng $i$. Vậy có nhiều nhất $\binom{n}{n - m} = \binom{n}{m}$ lớp. Hai tập con khác nhau cho hai lớp khác nhau. Để thấy điều đó, lấy phạm trù có các vật $0, 1, 2, \dots$ và các ánh xạ tăng ngặt $\{1, \dots, m\} \to \{1, \dots, n\}$ làm cấu xạ, với tích là đặt các ánh xạ cạnh nhau. Nó là ngặt. Phép gán $X_a = 1$, với $X_i$ là ánh xạ rỗng $\emptyset \to \{1\}$, gửi một biểu đồ tới ánh xạ có ảnh là tập hợp các sợi cũ. Đó là phần bù của tập con, nếu ta đếm các chỗ từ 1.
:::

::: solution exr:strd-discrete
1. Không có hộp thì không có tầng, nên mỗi biểu đồ là một $1_p$ nào đó. Các vật là các từ $a^n$, và $\mathcal{D}(\Sigma)$ là vị nhóm $(\mathbb{N}, +)$ xem như một phạm trù monoidal chỉ có các cấu xạ đồng nhất.
2. Một bước hoán đổi giữ nguyên số tầng, nên số này được xác định cho mỗi lớp, và các số cộng lại khi hợp thành. Nếu $e \circ d \sim 1_p$, thì các số của $d$ và $e$ có tổng 0. Vậy cả hai không có tầng nào, và $d$ là một cấu xạ đồng nhất.
3. Lấy các chữ $a$ và $b$, các hộp $f \colon a \to b$ và $g \colon b \to a$, và các quy tắc $g \circ f = 1_a$ và $f \circ g = 1_b$.
:::

::: solution exr:strd-mirror
1. Ảnh gương của luật kết hợp vẫn là luật ấy với hai vế đổi chỗ cho nhau. Hai quy tắc đơn vị đổi chỗ cho nhau.
2. Theo quy tắc đơn vị và quy tắc cho $z$, ta có $z = z \circ m \circ (i \otimes 1) = m \circ (z \otimes 1) \circ (i \otimes 1) = m \circ (z i \otimes 1)$. Ảnh gương nói: nếu $m \circ (1 \otimes z) = z \circ m$, thì $z = m \circ (1 \otimes z i)$.
3. Với một đối vị nhóm có $\delta \colon a \to a \, a$ và $e \colon a \to ()$: nếu $(z \otimes 1) \circ \delta = \delta \circ z$, thì $z = (e z \otimes 1) \circ \delta$.
:::

::: solution exr:strd-functor-image
1. Với $v = r(s(f))$ và $w = r(t(f))$, đặt $(FX)_f = \varphi_w^{-1} \circ F(X_f) \circ \varphi_v$.
2. Chỉ cần kiểm tra một hợp thành có dấu ngoặc theo từng bước. Với một đẳng cấu hình thức $c$, đẳng thức $\varphi_w \circ c(FX) = F(c(X)) \circ \varphi_v$ là một phần của @thm:mlch-iterated. Với một bước $z[X_f]$, ta dùng quy nạp theo từ có dấu ngoặc $z$. Với $z = \bullet$, đó là định nghĩa trong phần 1. Với $z = z' \otimes y$, ta có $\varphi_z = \varphi \circ (\varphi_{z'} \otimes \varphi_y)$, và khẳng định suy ra từ khẳng định cho $z'$ và tính tự nhiên của $\varphi$. Trường hợp $z = y \otimes z'$ cũng như vậy.
3. Nếu $d_{v, w}(X) = e_{v, w}(X)$, thì $\varphi_w \circ d_{v, w}(FX) = \varphi_w \circ e_{v, w}(FX)$ theo phần 2, và $\varphi_w$ là một đẳng cấu.
:::

::: solution exr:strd-composite
Hình bắt đầu bằng các sợi $L' \, L$. Ở bên phải chúng, cung của $\eta$ mở ra với $R \, L$ ở dưới nó, và cung của $\eta'$ mở ra ở bên trong cung ấy. Sau đó $\varepsilon$ nối $L$ thứ nhất với $R$, và $\varepsilon'$ nối $L'$ thứ nhất với $R'$. Bằng công thức, các tầng là
$$ L' L \eta , \quad L' L R \eta' L , \quad L' \varepsilon R' L' L , \quad \varepsilon' L' L . $$
Các hộp $\eta'$ và $\varepsilon$ đứng cạnh nhau, với $\varepsilon$ ở bên trái. Ta hoán đổi chúng:
$$ L' L \eta , \quad L' \varepsilon L , \quad L' \eta' L , \quad \varepsilon' L' L . $$
Hai tầng đầu là $L' \bigl( (\varepsilon L) \circ (L \eta) \bigr) = 1$. Hai tầng cuối là $\bigl( (\varepsilon' L') \circ (L' \eta') \bigr) L = 1$. Đẳng thức zigzag kia suy ra theo cùng cách.
:::

::: solution exr:strd-random
Gói Go `strings` trong thư mục `examples/F14/strings` có chương trình này, và kiểm thử của nó chạy hai lượt đó với một giá trị khởi đầu cố định cho các số ngẫu nhiên. Với 8 hộp có sợi ở trên và ở dưới, lớp nhỏ nhất có 1 biểu đồ, trung vị là 77 và lớp lớn nhất có 888. Số này nhỏ hơn nhiều so với $8! = 40320$. Với 6 hộp, trong đó có $() \to a$ và $a \to ()$, các số là 6, 211 và 5670. Số cuối lớn hơn $6! = 720$. Vậy với các từ rỗng, một thứ tự của các hộp có thể ứng với nhiều biểu đồ, như trong @ex:strd-cup. Các số của bạn sẽ khác, nhưng các lớp lớn hẳn sẽ xuất hiện trong lượt chạy thứ hai.
:::

::: solution exr:strd-lean
Bổ đề `whisker_exchange` là bước hoán đổi. Phần còn lại là quy tắc nói rằng phép thêm một sợi ở bên cạnh (whiskering) tương thích với hợp thành.

```lean
example {C : Type*} [Category C] [MonoidalCategory C] {A B D A' B' D' : C}
    (f : A ⟶ B) (g : B ⟶ D) (h : A' ⟶ B') (k : B' ⟶ D') :
    (f ▷ A' ≫ B ◁ h) ≫ (g ▷ B' ≫ D ◁ k) = (f ≫ g) ▷ A' ≫ D ◁ (h ≫ k) := by
  with_panel_widgets [Mathlib.Tactic.Widget.StringDiagram]
    simp only [comp_whiskerRight, MonoidalCategory.whiskerLeft_comp, Category.assoc]
    rw [← Category.assoc (B ◁ h), whisker_exchange, Category.assoc]
```
:::

::: solution exr:strd-mates
1. Hình có sợi $R'$ ở trên. Ở bên trái nó, cung của $\eta$ mở ra với các sợi $R$ và $L$ ở dưới. Hộp $\theta$ đổi $L$ thành $L'$, và $\varepsilon'$ nối $L'$ với $R'$. Với $\theta = 1_L$, đó là zigzag thứ hai.
2. Hình của $\hat\theta \circ \hat\theta'$ có các tầng $\eta'$, $\theta'$, $\varepsilon''$, $\eta$, $\theta$, $\varepsilon'$. Các hộp $\eta$ và $\theta$ đứng ở bên trái ba hộp đầu, nên các bước hoán đổi đưa chúng lên trên cùng. Khi đó $\varepsilon'$ đứng ở bên trái $\theta'$ và $\varepsilon''$, nên nó chuyển lên trên cả hai. Thứ tự mới là
$$ \eta R'' , \quad R \theta R'' , \quad R L' \eta' R'' , \quad R \varepsilon' L' R'' , \quad R \theta' R'' , \quad R \varepsilon'' . $$
Tầng thứ ba và tầng thứ tư là $R \bigl( (\varepsilon' L') \circ (L' \eta') \bigr) R'' = 1$. Còn lại là đối tác của $\theta' \circ \theta$.
3. Với $\sigma \colon R' \Rightarrow R$, cho $\check\sigma = (\varepsilon L') \circ (L \sigma L') \circ (L \eta') \colon L \Rightarrow L'$. Nếu ta thay $\sigma = \hat\theta$ vào, thì các bước hoán đổi đưa $\varepsilon$ tới chỗ quay của $\eta$, và còn lại một zigzag của $L$ và một zigzag của $L'$. Vậy $\check\sigma = \theta$, và cũng như vậy $\hat\theta = \sigma$ với $\theta = \check\sigma$. Nếu $R = R'$ với hai liên hợp trái $L$ và $L'$, thì các phép biến đổi ứng với $1_R$ là nghịch đảo của nhau theo các phần 1 và 2.
:::

::: solution exr:strd-trees
Cho $r_1 = 1_a$ và $r_{j + 1} = m \circ (r_j \otimes 1) \colon a^{j + 1} \to a$.

*Bước 1: $m \circ (r_i \otimes r_j) = r_{i + j}$.* Với $j = 1$, đó là định nghĩa. Để đi từ $j$ tới $j + 1$,
$$ m \circ (r_i \otimes r_{j + 1}) = m \circ (1 \otimes m) \circ (r_i \otimes r_j \otimes 1) = m \circ (m \otimes 1) \circ (r_i \otimes r_j \otimes 1) = m \circ (r_{i + j} \otimes 1) = r_{i + j + 1} . $$

*Bước 2: mỗi cấu xạ $a^k \to a^n$ là $r_{k_1} \otimes \dots \otimes r_{k_n}$ với $k_1 + \dots + k_n = k$ và mọi $k_i \ge 1$.* Ta dùng quy nạp theo số tầng. Khi không có tầng nào, mọi $k_i$ là 1. Nếu tầng cuối cùng là $(a^j, m, a^l)$, thì biểu đồ ở trên nó là một tích có dạng này với $n + 1$ nhân tử. Hộp $m$ nhập hai nhân tử kề nhau, và theo bước 1, chúng trở thành một nhân tử.

*Bước 3: các cấu xạ này khác nhau.* Lấy phạm trù có các vật $0, 1, 2, \dots$ và các toàn ánh không giảm $\{1, \dots, k\} \to \{1, \dots, n\}$, với tích là đặt các ánh xạ cạnh nhau. Nó là monoidal ngặt. Phép gán $X_a = 1$, với $X_m$ là ánh xạ $\{1, 2\} \to \{1\}$, thỏa mãn luật kết hợp. Theo @prop:strd-presentation, nó cho một hàm tử. Hàm tử này gửi $r_{k_1} \otimes \dots \otimes r_{k_n}$ tới ánh xạ nhận mỗi giá trị $i$ đúng $k_i$ lần. Vậy các số $k_i$ được xác định.

Số cách viết $k = k_1 + \dots + k_n$ với $k_i \ge 1$ là $\binom{k - 1}{n - 1}$: ta chọn $n - 1$ trong số $k - 1$ khoảng trống giữa $k$ điểm.
:::

::: solution exr:strd-cancel
1. Mỗi tầng của $d \cdot a$ có dạng $(u, f, v \, a)$, trong đó chữ cuối cùng thuộc về sợi mà ta đã thêm. Ta chứng minh rằng một bước hoán đổi giữ dạng này. Trong cặp thứ nhất của @eq:strd-move, tầng thứ hai là $(u \, t(f) \, v, g, w)$, nên $w = w' a$. Khi đó các tầng của cặp thứ hai có các từ $w' a$ và $v \, t(g) \, w' a$ ở bên phải, và chúng cũng có dạng ấy. Chiều kia cũng như vậy. Nếu ta bỏ chữ $a$ cuối cùng khỏi mọi tầng, thì bước ấy trở thành bước với các từ $u, v, w'$. Vậy một dãy các bước từ $d \cdot a$ tới $e \cdot a$ cho một dãy các bước từ $d$ tới $e$.
2. Lấy $\mathsf{Set}$ với $\times$ và $A = \emptyset$. Với hai ánh xạ khác nhau $h, k \colon Y \to Z$, cả $h \times 1_\emptyset$ lẫn $k \times 1_\emptyset$ đều là ánh xạ rỗng.
:::

::: hint exr:strd-normal-form
Trong phần 1, có một đường đi gồm các sợi chạy từ đường phía trên qua mỗi hộp tới đường phía dưới, vì không có nguồn nào và không có đích nào là rỗng. Mỗi hộp khác nằm trên đường đi này, ở bên trái nó hoặc ở bên phải nó, và một bước hoán đổi không làm thay đổi điều này. Vậy hai hộp được hoán đổi nhiều nhất một lần. Rồi chứng minh rằng hai bước khác nhau trên cùng một biểu đồ có thể được tiếp tục tới một biểu đồ chung. Hai cặp tầng rời nhau hoặc có chung một tầng. Phần 2 là định lý chính của nguồn, và ở đó không có các đường đi này.
:::

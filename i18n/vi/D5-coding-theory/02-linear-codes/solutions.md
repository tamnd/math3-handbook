---
title: "Lời giải"
source: content/D5-coding-theory/02-linear-codes/solutions.md
source_hash: "133b284d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcod-opening
1. Có. Tổng của hai từ bất kỳ của nó thuộc tập. Nó là một mã $[4, 2, 2]$.
2. Nó có $3^4 = 81$ từ mã và tốc độ $4/10 = 0.4$.
3. $d$ là trọng số khác không nhỏ nhất, nên $d \ge 4$ và $d \le 5$. Vậy $d$ bằng 4 hoặc 5.
:::

::: answer chk:lcod-generator
1. Các hàng $1001$, $0101$ và $0011$.
2. $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$ và $\{2, 4\}$. Trên $\{1, 2\}$ từ mã $0011$ bằng không, và trên $\{3, 4\}$ từ mã $1100$ bằng không.
3. Hai mã đầu tương đương: đổi chỗ các vị trí 1 và 3. Hai mã sau thì không, vì trọng số của các từ khác không của chúng là 2 và 3.
:::

::: answer chk:lcod-parity
1. Chẳng hạn các hàng $1100$, $1010$ và $1001$. Chúng độc lập, và chúng nói rằng $x_1 = x_2 = x_3 = x_4$.
2. $n = 5$ và $k = 5 - 3 = 2$. Các cột khác không và khác nhau, và $100 + 010 = 110$, nên $d = 3$.
3. Một hoán vị các vị trí của $C$ hoán vị các cột của $H$. Một cách chọn mới các phép kiểm tra chẵn lẻ thay $H$ bằng $BH$ với $B$ khả nghịch, tức là bằng các phép biến đổi hàng.
:::

::: answer chk:lcod-dual
1. Một từ $x$ thuộc mã đối ngẫu khi $x_1 = x_2$ và $x_3 = x_4$. Vậy mã này là mã đối ngẫu của chính nó.
2. Cả hai đều không. Một mã tự trực giao có $k \le n/2 = 4.5$, và một mã tự đối ngẫu có $k = n/2$, nên độ dài của nó chẵn.
3. Các hàng có trọng số 4 và có chung hai vị trí, nên mọi tích bằng 0 và mã là tự trực giao. Các từ là $000000$, $111100$, $001111$ và $110011$, với các trọng số 0, 4, 4 và 4.
:::

::: answer chk:lcod-syndrome
1. $H$ có các cột $110$, $011$, $100$, $010$, $001$. Hội chứng của $11110$ là $110 + 011 + 100 + 010 = 011$, với đại diện $01000$, nên kết quả là $10110$. Hội chứng của $00111$ là $100 + 010 + 001 = 111$, với đại diện $01100$, nên kết quả là $01011$. Ở đây $10110$ cũng gần như vậy.
2. Nó có $2^{11} = 2048$ lớp kề. Vì $7 \ge 2 \cdot 3 + 1$, $V_2(23, 3) = 2048$ từ có trọng số không quá 3 là các đại diện duy nhất của các lớp kề khác nhau. Vậy chúng là đại diện của mọi lớp kề.
3. Hội chứng $s$ trở thành $Bs$. Các lớp kề giữ nguyên, nên với cùng các đại diện thì bộ giải mã không thay đổi.
:::

::: answer chk:lcod-counting
1. $(27 - 1)/(3 - 1) = 13$. Mỗi mã nhị phân $[3, 2]$ có một phép kiểm tra, là một hàng khác không: $100$, $010$, $001$, $110$, $101$, $011$ hoặc $111$. Vậy có 7 mã.
2. $(2^5 - 1)/(2^{10} - 1) = 31/1023 = 1/33$.
3. Chỉ với $k = n$.
:::

::: answer chk:lcod-hard
1. Cận là $\binom{6}{4}/\binom{7}{4} = 15/35 = 3/7$. Trong bảy tập không phải là tập thông tin, mỗi tập là tập các vị trí bằng không của một từ mã trọng số 3. Vị trí 1 nằm trong giá của ba từ trong số này, nên ba trong bảy tập tránh được nó. Vậy $P = (15 - 3)/35 = 12/35$.
2. Nó dựng các từ mã từ $k$ chữ cái, và nó kiểm tra một từ mã bằng khoảng cách đến $y$. Không cần đặt tên cho lớp kề nào.
3. Mệnh đề nói về một thuật toán dùng được cho mọi ma trận. Một bộ giải mã cho một họ mã dùng cấu trúc của họ đó.
:::

## Bài tập

::: solution exr:lcod-min-distance
Các từ khác không là $1110100$, $0111010$, $0011101$, $1001110$, $0100111$, $1101001$ và $1010011$. Tất cả có trọng số 4, và ba từ sinh độc lập vì cả 7 tổng đều khác không. Vậy mã này là một mã $[7, 3, 4]$. Nó phát hiện được 3 lỗi và sửa được 1 lỗi. Một tập gồm ba vị trí không phải là tập thông tin khi và chỉ khi có một từ khác không bằng không trên tập đó. Mỗi từ có ba chữ số không, nên bảy tập đó, theo thứ tự của các từ ở trên, là $\{4, 6, 7\}$, $\{1, 5, 7\}$, $\{1, 2, 6\}$, $\{2, 3, 7\}$, $\{1, 3, 4\}$, $\{3, 5, 6\}$ và $\{2, 4, 5\}$.
:::

::: solution exr:lcod-repetition-dual
Mã lặp $C$ được sinh bởi $11 \dots 1$, và $x \cdot 11 \dots 1 = x_1 + \dots + x_n$. Vậy $x \in C^{\perp}$ khi và chỉ khi $x$ có một số chẵn chữ số 1. Hàng $[\, 1 \cdots 1 \,]$ sinh ra $C$ và kiểm tra $C^{\perp}$. $n - 1$ từ có chữ số 1 ở các vị trí $i$ và $n$, với $i < n$, sinh ra $C^{\perp}$ và kiểm tra $C$. Trên $\mathbb{F}_q$, cùng lập luận đó cho mọi từ có $x_1 + \dots + x_n = 0$ trong $\mathbb{F}_q$.
:::

::: solution exr:lcod-count-four-two
Số đếm là $(15 \cdot 14)/(3 \cdot 2) = 35$. Theo @prop:lcod-random-contains, mỗi từ khác không nằm trong $35 \cdot 3/15 = 7$ mã, nên $1111$ nằm trong 7 mã. Bốn từ trọng số 1 cho $4 \cdot 7 = 28$ cặp gồm một từ và một mã. Hai từ trọng số 1 cùng nằm trong đúng một mã, là mã do chúng sinh ra, và không mã $[4, 2]$ nào chứa ba từ như vậy. Có 6 cặp hai từ như vậy, nên $28 - 6 = 22$ mã chứa một từ trọng số 1. $35 - 22 = 13$ mã còn lại có $d \ge 2$. Nếu $d \ge 3$, hai từ khác nhau và khác không sẽ có nhiều nhất một chữ số 0 mỗi từ, và tổng của chúng sẽ có trọng số không quá 2. Vậy $d = 2$.
:::

::: solution exr:lcod-tetracode-syndrome
Các cột của $H$ là $(2, 2)$, $(2, 1)$, $(1, 0)$ và $(0, 1)$, và không cột nào là bội của một cột khác. Vậy các từ $a e_j$ với $a \in \{1, 2\}$ có 8 hội chứng khác nhau và khác không. Chúng nằm trong 8 lớp kề khác nhau, và một từ trọng số 1 có trọng số nhỏ nhất ở đó, vì $0 \in C$. Có $3^2 = 9$ lớp kề, nên đây là tất cả các lớp kề còn lại.

Từ $(2, 0, 1, 2)$ có hội chứng $(4 + 1, 4 + 2) = (2, 0)$, bằng 2 lần cột thứ ba. Vậy $e = (0, 0, 2, 0)$ và kết quả là $(2, 0, 2, 2)$. Từ $(1, 2, 1, 0)$ có hội chứng $(2 + 4 + 1, 2 + 2) = (1, 1)$, bằng 2 lần cột thứ nhất. Vậy $e = (2, 0, 0, 0)$ và kết quả là $(2, 2, 1, 0)$.
:::

::: solution exr:lcod-min-weight
Ánh xạ $c' \mapsto c' - c$ là một song ánh từ $C$ lên $C$, với nghịch đảo $c'' \mapsto c'' + c$. Vì $d(c, c') = \operatorname{wt}(c' - c)$, nó đưa các từ mã ở khoảng cách $w$ tính từ $c$ lên các từ mã trọng số $w$. Vậy với mọi $c$, các khoảng cách từ $c$ đến các từ mã khác là các trọng số của các từ mã khác không, và hai giá trị nhỏ nhất trùng nhau. Mã $\{000, 110, 111\}$ chứa $0$ và không tuyến tính. Trọng số khác không nhỏ nhất của nó là 2, nhưng $d(110, 111) = 1$.
:::

::: solution exr:lcod-columns
Theo định lý, $d \ge 3$ khi và chỉ khi không có một hoặc hai cột nào phụ thuộc. Một cột là phụ thuộc khi và chỉ khi nó bằng không. Hai cột khác không là phụ thuộc khi và chỉ khi cột này là bội của cột kia. Bây giờ cho $d \ge 3$. $q^r - 1$ vectơ khác không của $\mathbb{F}_q^r$ chia thành các lớp gồm $q - 1$ vectơ, là các bội khác không của một vectơ. Các cột nằm trong các lớp khác nhau, và có $(q^r - 1)/(q - 1)$ lớp.
:::

::: solution exr:lcod-double-dual
Một từ trực giao với mọi tổng $c + d$ với $c \in C$ và $d \in D$ khi và chỉ khi nó trực giao với toàn bộ $C$ và toàn bộ $D$. Với một chiều, lấy $d = 0$ hoặc $c = 0$; với chiều kia, cộng lại. Đây là công thức thứ nhất. Áp dụng nó cho $C^{\perp}$ và $D^{\perp}$. Theo @prop:lcod-double-dual, $(C^{\perp} + D^{\perp})^{\perp} = C \cap D$. Lấy đối ngẫu của cả hai vế và dùng lại mệnh đề đó: $C^{\perp} + D^{\perp} = (C \cap D)^{\perp}$.
:::

::: solution exr:lcod-even-weights
Trong $\mathbb{F}_3$, ta có $1^2 = 2^2 = 1$. Vậy $c \cdot c$ là số chữ cái khác không của $c$ theo môđun 3, tức là $\operatorname{wt}(c)$ theo môđun 3. Với một mã tự trực giao, $c \cdot c = 0$, nên 3 chia hết trọng số. Tetracode có các trọng số 0 và 3. Trên $\mathbb{F}_5$, chứng minh này không đúng, vì $2^2 = 4 \ne 1$. Từ $(1, 2)$ có $1 + 4 = 0$, nên nó sinh ra một mã tự trực giao có một từ trọng số 2.
:::

::: solution exr:lcod-half-weights
Ánh xạ $c \mapsto \operatorname{wt}(c)$ theo môđun 2 là ánh xạ tuyến tính $c \mapsto c_1 + \dots + c_n$ từ $C$ đến $\mathbb{F}_2$. Ảnh của nó là $\{0\}$, hoặc là $\mathbb{F}_2$ và hạt nhân có $2^{k-1}$ phần tử. Cùng lập luận đó cho ánh xạ tuyến tính $c \mapsto c_i$ cho khẳng định thứ hai. Vậy mỗi vị trí cho nhiều nhất $2^{k-1}$ chữ số 1 trên mọi từ mã, và tổng của mọi trọng số không vượt quá $n 2^{k-1}$. Mỗi từ trong $2^k - 1$ từ khác không có trọng số ít nhất $d$, nên $(2^k - 1) d \le n 2^{k-1}$. Mã $[7, 3, 4]$ của @exr:lcod-min-distance có $7 \cdot 4 = 28 = 7 \cdot 2^2$.
:::

::: solution exr:lcod-information-sets
Cho $S$ có $n - d + 1$ vị trí. Một từ mã bằng không trên $S$ có trọng số không quá $d - 1$, nên nó bằng không. Vậy $m \mapsto m G_S$ là đơn ánh, và $G_S$ có hạng $k$. Khi đó có $k$ cột của nó độc lập, và các vị trí của chúng là một tập thông tin. Với khẳng định thứ hai, lấy một từ mã $c$ trọng số $d$, và gọi $S$ là tập gồm $n - d$ vị trí bằng không của nó. Một tập thông tin nằm trong $S$ sẽ xác định $c$ từ các chữ số không, nên $c$ sẽ bằng không.
:::

::: solution exr:lcod-standard-array
Ma trận kiểm tra với các hàng $011100$, $101010$ và $110001$ cho bảng sau.

| hội chứng | 000 | 011 | 101 | 110 | 100 | 010 | 001 | 111 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| đại diện | 000000 | 100000 | 010000 | 001000 | 000100 | 000010 | 000001 | 100100 |

Với cả 64 từ, bảng trả về một từ mã ở khoảng cách nhỏ nhất. Mã có $d = 3$, nên trong bảy lớp kề đầu tiên đại diện là duy nhất, và $7 \cdot 8 = 56$ từ này chỉ có một từ mã gần nhất. Lớp kề cuối có ba từ trọng số 2, là $100100$, $010010$ và $001001$. Vậy mỗi từ trong 8 từ của nó có ba từ mã gần nhất, và bảng chọn một trong số đó. Phép tìm kiếm có thể chọn một từ khác, nhưng khoảng cách là như nhau.
:::

::: solution exr:lcod-lean-difference
```lean
import Mathlib.InformationTheory.Hamming
import Mathlib.FieldTheory.Finiteness

variable {F : Type*} [Field F] [DecidableEq F] {n : ℕ}

/-- The distance of two words is the weight of their difference. -/
theorem dist_eq_weight (x y : Fin n → F) : hammingDist x y = hammingNorm (x - y) := by
  rw [hammingDist_comm, hammingDist_eq_hammingNorm, neg_add_eq_sub]

/-- The distance of two codewords is the weight of a nonzero codeword. -/
example (C : Submodule F (Fin n → F)) {x y : Fin n → F} (hx : x ∈ C) (hy : y ∈ C)
    (h : x ≠ y) : ∃ c ∈ C, c ≠ 0 ∧ hammingDist x y = hammingNorm c :=
  ⟨x - y, C.sub_mem hx hy, sub_ne_zero.mpr h, dist_eq_weight x y⟩

/-- Conversely, each weight is a distance from zero. -/
example (c : Fin n → F) : hammingNorm c = hammingDist c 0 :=
  (hammingDist_zero_right c).symm

/-- A linear code of dimension k has q ^ k words. -/
example [Fintype F] (C : Submodule F (Fin n → F)) [Fintype C] :
    Fintype.card C = Fintype.card F ^ Module.finrank F C :=
  Module.card_eq_pow_finrank
```
Mathlib viết hiệu dưới dạng $-x + y$, nên chứng minh đầu tiên đổi chỗ hai từ. Khẳng định thứ hai và thứ ba cùng nhau cho @thm:lcod-min-weight.
:::

::: solution exr:lcod-syndrome-decoding
Theo @thm:lcod-syndrome-decoding, $D(c + e) = c$ khi và chỉ khi $e$ là một đại diện đã chọn. Kênh tạo ra lỗi $e$ với xác suất $p^{\operatorname{wt}(e)} (1 - p)^{n - \operatorname{wt}(e)}$, với mọi $c$. Tổng trên các đại diện là khẳng định thứ nhất.

Cho $D'$ là một bộ giải mã bất kỳ. Trung bình của xác suất thành công của nó trên $2^k$ từ mã là
$$ 2^{-k} \sum_{c \in C} \ \sum_{y : D'(y) = c} \mathbb{P}(y \mid c) = 2^{-k} \sum_y \mathbb{P}(y \mid D'(y)) \le 2^{-k} \sum_y \max_{c \in C} \mathbb{P}(y \mid c) , $$
trong đó các từ $y$ có $D'(y) \notin C$ không đóng góp gì. Với $0 < p < 1/2$, giá trị lớn nhất đạt được tại một từ mã gần $y$ nhất (@prop:chan-ml-nearest), và $D(y)$ là một từ mã như vậy theo phần 1 của định lý. Vậy $D$ đạt dấu bằng.
:::

::: solution exr:lcod-random-contains
Cho $\pi : \mathbb{F}_q^n \to V = \mathbb{F}_q^n / \langle v \rangle$ là ánh xạ thương. Ánh xạ $C \mapsto \pi(C)$ đưa một không gian con có số chiều $k$ chứa $v$ đến một không gian con có số chiều $k - 1$, và $U \mapsto \pi^{-1}(U)$ là nghịch đảo của nó. Vì $\dim V = n - 1$, có $\binom{n-1}{k-1}_q$ mã như vậy. Giản ước các thừa số chung trong thương của hai hệ số nhị thức Gauss cho
$$ \binom{n-1}{k-1}_q \Big/ \binom{n}{k}_q = \frac{q^k - 1}{q^n - 1} . $$

Một mã chứa $u$ và $v$ khi và chỉ khi nó chứa mặt phẳng do chúng sinh ra. Tương tự, có $\binom{n-2}{k-2}_q$ mã như vậy, và
$$ \mathbb{P}(u, v \in C) = \frac{q^k - 1}{q^n - 1} \cdot \frac{q^{k-1} - 1}{q^{n-1} - 1} . $$
Thừa số thứ hai nhỏ hơn thừa số thứ nhất: $(q^{k-1} - 1)(q^n - 1) < (q^k - 1)(q^{n-1} - 1)$ tương đương với $q^k - q^{k-1} < q^n - q^{n-1}$, và điều này đúng vì $k < n$.
:::

::: solution exr:lcod-self-dual-ones
Một mã tự đối ngẫu có $k = n/2$ theo @thm:lcod-dual-dimension, nên $n$ chẵn. Đặt $u = 11 \dots 1$. Với $c \in C$, $u \cdot c$ là $\operatorname{wt}(c)$ theo môđun 2, và số này bằng 0 theo @prop:lcod-even-weights. Vậy $u \in C^{\perp} = C$. Nếu 4 chia hết mọi trọng số thì 4 chia hết $\operatorname{wt}(u) = n$.
:::

::: hint exr:lcod-hardness
Cho $H$ có một hàng cho mỗi phần tử trong $3m$ phần tử và một cột cho mỗi bộ ba, với ba chữ số 1 ở các phần tử của bộ ba. Lấy $s$ là cột gồm $3m$ số một, và $w = m$. Một cách ghép cho một từ $e$ trọng số $m$ với $H e^{\mathsf T} = s$. Ngược lại, cho $\operatorname{wt}(e) \le m$ và $H e^{\mathsf T} = s$. Các cột được chọn có tổng cộng nhiều nhất $3m$ số một, và mỗi hàng trong $3m$ hàng cần một số lẻ số một. Vậy mỗi hàng có đúng một số một, $\operatorname{wt}(e) = m$, và các bộ ba tạo thành một cách ghép. Ma trận này được tính trong thời gian đa thức, nên một thuật toán nhanh cho bài toán của @prop:lcod-hard sẽ cho một thuật toán nhanh cho bài toán ghép, và do đó cho mọi bài toán trong NP.
:::

---
title: Tập đếm được
source: content/F1-proofs/10-cardinality/03-countable-sets.md
source_hash: "a315059f"
translator: agent
reviewed_by: ""
---

Khách sạn ở phần mở đầu có một phòng cho mỗi số tự nhiên. Những tập khách nào xếp vừa vào đó, mỗi phòng một khách? Một tập hữu hạn xếp vừa, và $\mathbb{N}$ cũng vậy. @ex:card-integers xếp $\mathbb{Z}$ vào khách sạn. Mục này chỉ ra rằng $\mathbb{N} \times \mathbb{N}$ và $\mathbb{Q}$ cũng xếp vừa. Các tập xếp vừa là những tập vô hạn nhỏ nhất, và đó là những tập mà ta có thể liệt kê các phần tử thành một dãy.

## Đếm được và vô hạn đếm được

::: definition def:countable (Tập đếm được)
Một tập $A$ là **vô hạn đếm được** nếu $A \approx \mathbb{N}$. Một tập là **đếm được** nếu nó hữu hạn hoặc vô hạn đếm được.
:::

::: lean def:countable
:::

Một song ánh $f \colon \mathbb{N} \to A$ là một danh sách $f(0), f(1), f(2), \dots$ các phần tử của $A$, trong đó mỗi phần tử xuất hiện đúng một lần. Vậy một tập vô hạn đếm được là một tập mà ta có thể liệt kê các phần tử thành một dãy. Theo @ex:card-even-numbers và @ex:card-integers, tập các số chẵn và tập các số nguyên là vô hạn đếm được. Một số sách chỉ dùng từ “đếm được” cho các tập vô hạn đếm được, và một số sách nói “khả số” (tiếng Anh là “denumerable”); trong cuốn sách này, các tập đếm được bao gồm cả các tập hữu hạn.

Sự kiện đầu tiên là $\mathbb{N}$ không có tập con vô hạn nào có cỡ nhỏ hơn.

::: lemma lem:card-subset-nat (Các tập con vô hạn của tập số tự nhiên)
Mỗi tập con vô hạn $S$ của $\mathbb{N}$ là vô hạn đếm được. Do đó mỗi tập con của $\mathbb{N}$ là đếm được.
:::

::: proof
Ta liệt kê các phần tử của $S$ theo thứ tự tăng dần. Theo nguyên lý sắp thứ tự tốt (@thm:well-ordering), mỗi tập con khác rỗng của $\mathbb{N}$ có một phần tử nhỏ nhất. Định nghĩa $s \colon \mathbb{N} \to S$ bằng đệ quy:
$$ s(0) = \min S, \qquad s(k + 1) = \min \{x \in S \mid x > s(k)\} . $$
Tập trong công thức thứ hai khác rỗng: nếu không, $S \subseteq \{0, 1, \dots, s(k)\}$, và $S$ sẽ hữu hạn theo @prop:card-subset-finite. Vậy $s$ được xác định, và $s(k) < s(k + 1)$ với mỗi $k$. Do đó $s$ tăng ngặt, nên là đơn ánh. Bằng quy nạp, $s(k) \geq k$ với mỗi $k$.

Để chứng minh $s$ là toàn ánh, lấy $x \in S$. Vì $s(x) \geq x$, có một $k$ nhỏ nhất với $s(k) \geq x$. Nếu $k = 0$, thì $s(0) = \min S \leq x$, nên $s(0) = x$. Nếu $k > 0$, thì $s(k - 1) < x$ theo cách chọn $k$, nên $x$ nằm trong tập $\{y \in S \mid y > s(k - 1)\}$, tập có phần tử nhỏ nhất là $s(k)$. Do đó $s(k) \leq x$, và vì vậy $s(k) = x$. Vậy $s$ là một song ánh, và $S \approx \mathbb{N}$.
:::

::: lean lem:card-subset-nat
:::

## Ba cách nhận biết tập đếm được

Để chứng minh một tập là đếm được, bạn không cần một song ánh. Một đơn ánh vào $\mathbb{N}$ là đủ, và một danh sách trong đó các phần tử có thể lặp lại cũng đủ.

::: proposition prop:countable-iff-injection (Ba dạng của tính đếm được)
Với một tập $A$, các điều sau là tương đương.

1. $A$ là đếm được.
2. Có một hàm đơn ánh $f \colon A \to \mathbb{N}$.
3. $A$ rỗng, hoặc có một hàm toàn ánh $g \colon \mathbb{N} \to A$.
:::

::: proof
(1) kéo theo (2). Nếu $A$ là vô hạn đếm được, một song ánh $A \to \mathbb{N}$ là đơn ánh. Nếu $A$ hữu hạn, lấy một song ánh $u \colon A \to \{1, \dots, n\}$; xem như một hàm vào $\mathbb{N}$, nó là đơn ánh.

(2) kéo theo (1). Hàm $f$ là một song ánh từ $A$ lên ảnh $f(A)$ của nó, một tập con của $\mathbb{N}$. Theo @lem:card-subset-nat, $f(A)$ hữu hạn hoặc $f(A) \approx \mathbb{N}$. Trong trường hợp thứ nhất $A$ hữu hạn, và trong trường hợp thứ hai $A \approx \mathbb{N}$, theo @prop:card-equinumerous-equivalence.

(1) kéo theo (3). Nếu $A$ là vô hạn đếm được, một song ánh $\mathbb{N} \to A$ là toàn ánh. Cho $A$ hữu hạn và khác rỗng, với một song ánh $h \colon \{1, \dots, n\} \to A$, trong đó $n \geq 1$. Định nghĩa $g(k) = h(k)$ với $1 \leq k \leq n$, và $g(k) = h(1)$ với $k = 0$ và với $k > n$. Khi đó $g$ nhận mọi giá trị của $h$, nên nó là toàn ánh.

(3) kéo theo (2). Nếu $A$ rỗng, hàm rỗng là đơn ánh. Nếu không, cho $g \colon \mathbb{N} \to A$ là toàn ánh. Với $a \in A$, tập $g^{-1}(\{a\})$ là một tập con khác rỗng của $\mathbb{N}$, nên nó có một phần tử nhỏ nhất theo @thm:well-ordering. Đặt $f(a)$ là phần tử nhỏ nhất này. Khi đó $g(f(a)) = a$ với mỗi $a \in A$. Vậy $g$ là một nghịch đảo trái của $f$, và $f$ là đơn ánh theo @prop:left-inverse-injective.
:::

::: lean prop:countable-iff-injection
:::

Dạng (3) là dạng danh sách: $g(0), g(1), g(2), \dots$ là một danh sách các phần tử của $A$, trong đó mỗi phần tử xuất hiện ít nhất một lần. Bước cuối của chứng minh bỏ đi các lần lặp: nó giữ mỗi phần tử ở vị trí đầu tiên của nó trong danh sách. Việc chọn “vị trí đầu tiên” này là một quy tắc, nên chứng minh không cần tiên đề chọn.

::: corollary cor:card-subset-countable (Tập con của tập đếm được)
Mỗi tập con của một tập đếm được là đếm được.
:::

::: proof
Cho $S \subseteq A$ và cho $f \colon A \to \mathbb{N}$ là đơn ánh. Khi đó thu hẹp của $f$ lên $S$ là đơn ánh, nên $S$ đếm được theo @prop:countable-iff-injection.
:::

::: lean cor:card-subset-countable
:::

::: corollary cor:card-image-countable (Ảnh của tập đếm được)
Cho $A$ đếm được và $f \colon A \to B$ là toàn ánh. Khi đó $B$ đếm được.
:::

::: proof
Nếu $A$ rỗng thì $B$ cũng rỗng. Nếu không, có một toàn ánh $g \colon \mathbb{N} \to A$. Khi đó $f \circ g \colon \mathbb{N} \to B$ là toàn ánh theo @prop:comp-surjective, nên $B$ đếm được theo @prop:countable-iff-injection.
:::

::: lean cor:card-image-countable
:::

## Các cặp số tự nhiên

Tập $\mathbb{N} \times \mathbb{N}$ trông lớn hơn $\mathbb{N}$: nó là cả một lưới, với một bản sao của $\mathbb{N}$ trên mỗi hàng. Nếu bạn liệt kê hàng $m = 0$ trước, bạn sẽ không bao giờ tới được hàng thứ hai. Mẹo ở đây là liệt kê lưới theo các đường chéo của nó, như trong @fig:pairing-zigzag. Đường chéo $m + n = d$ chứa $d + 1$ cặp $(d, 0), (d - 1, 1), \dots, (0, d)$. Các đường chéo đứng trước nó chứa $1 + 2 + \dots + d$ cặp. Đặt
$$ T(d) = 0 + 1 + 2 + \dots + d = \frac{d(d + 1)}{2} , $$
là các số tam giác $0, 1, 3, 6, 10, 15, \dots$, theo @prop:gauss-sum. Khi đó đường chéo $d$ bắt đầu ở vị trí $T(d)$ của danh sách, và $(m, n)$ ở vị trí $T(m + n) + n$.

::: figure fig:pairing-zigzag {fig=f1-pairing-zigzag width=0.62}
Hàm ghép cặp Cantor. Cặp $(m, n)$ nằm ở điểm có tọa độ $m$ và $n$, và số của nó là vị trí của nó trong danh sách. Danh sách chạy theo các đường chéo $m + n = 0, 1, 2, \dots$, mỗi đường chéo đi từ trục của $m$ tới trục của $n$. Cặp $(3, 4)$ có số $T(7) + 4 = 32$.
:::

::: proposition prop:card-pairing (Hàm ghép cặp Cantor)
Hàm $\pi \colon \mathbb{N} \times \mathbb{N} \to \mathbb{N}$, $\pi(m, n) = T(m + n) + n$, là một song ánh. Do đó $\mathbb{N} \times \mathbb{N}$ là vô hạn đếm được.
:::

::: proof
Với $d \in \mathbb{N}$, gọi $B_d$ là khối các số tự nhiên $p$ với $T(d) \leq p < T(d + 1)$. Vì $T(d + 1) = T(d) + d + 1$, khối $B_d$ chứa $d + 1$ số $T(d), T(d) + 1, \dots, T(d) + d$. Vì $T(0) = 0$ và $T$ tăng ngặt, các khối rời nhau, và mỗi số tự nhiên $p$ nằm trong đúng một khối: khối $B_d$ với $d$ lớn nhất sao cho $T(d) \leq p$.

Nếu $m + n = d$, thì $0 \leq n \leq d$, nên $\pi(m, n) = T(d) + n$ nằm trong $B_d$.

Đơn ánh: cho $\pi(m, n) = \pi(m', n') = p$. Khi đó $p$ nằm trong $B_{m + n}$ và trong $B_{m' + n'}$, nên $m + n = m' + n' = d$. Từ đó $n = p - T(d) = n'$, và $m = d - n = m'$.

Toàn ánh: cho $p \in \mathbb{N}$, và gọi $B_d$ là khối của nó. Đặt $n = p - T(d)$, số này nằm trong $\{0, \dots, d\}$, và $m = d - n \geq 0$. Khi đó $\pi(m, n) = T(d) + n = p$.
:::

::: lean prop:card-pairing
:::

::: example ex:card-pairing-compute (Ghép cặp bằng tay)
Với $(3, 4)$: $d = 7$ và $T(7) = 28$, nên $\pi(3, 4) = 28 + 4 = 32$. Theo chiều ngược lại, lấy $p = 100$. Các số tam giác gần 100 là $T(13) = 91$ và $T(14) = 105$, nên $p$ nằm trong khối $B_{13}$. Khi đó $n = 100 - 91 = 9$ và $m = 13 - 9 = 4$, nên $\pi(4, 9) = 100$.
:::

Chứng minh tính toàn ánh là một phương pháp tính hàm ngược của $\pi$. Nó tìm khối của $p$ bằng cách thử lần lượt $d = 0, 1, 2, \dots$.

::: algorithm alg:pairing (Hàm ghép cặp Cantor và hàm ngược của nó)
1. để tính $\pi(m, n)$: đặt $d = m + n$, và trả về $d(d + 1)/2 + n$
2. để tính hàm ngược tại $p$: đặt $d = 0$
3. trong khi $(d + 1)(d + 2)/2 \leq p$
4. | $d = d + 1$
5. đặt $n = p - d(d + 1)/2$ và $m = d - n$, và trả về $(m, n)$
:::

Các chương trình Go của tập sách này đi theo thuật toán từng dòng một:

```go file=examples/F1/pairing/pairing.go region=pair
d := m + n           // the diagonal of (m, n)
return d*(d+1)/2 + n // the places of the earlier diagonals, then n
```

```go file=examples/F1/pairing/pairing.go region=unpair
d := uint64(0)
for (d+1)*(d+2)/2 <= p { // the diagonal d+1 starts at or before p
    d++
}
n = p - d*(d+1)/2 // the place of p on its diagonal
m = d - n
return m, n
```

Vòng lặp chạy khoảng $\sqrt{2p}$ lần, vì $T(d)$ gần bằng $d^2/2$. Một chương trình cho các số lớn sẽ tính $d$ từ một căn bậc hai thay vì vậy (@exr:card-pairing-compute).

## Các số hữu tỉ

::: theorem thm:rationals-countable (Tập các số hữu tỉ là đếm được)
Tập $\mathbb{Q}$ là vô hạn đếm được.
:::

::: proof
Đặt $P = \{1, 2, 3, \dots\}$. Hàm $q \colon \mathbb{Z} \times P \to \mathbb{Q}$, $q(a, b) = a / b$, là toàn ánh, vì mỗi số hữu tỉ là một phân số có tử là một số nguyên và mẫu là một số nguyên dương. Tập $\mathbb{Z} \times P$ là vô hạn đếm được: với song ánh $z \colon \mathbb{N} \to \mathbb{Z}$ của @ex:card-integers, hàm $(m, n) \mapsto (z(m), n + 1)$ là một song ánh từ $\mathbb{N} \times \mathbb{N}$ tới $\mathbb{Z} \times P$, và $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ theo @prop:card-pairing. Vậy $\mathbb{Q}$ đếm được theo @cor:card-image-countable. Nó vô hạn theo @prop:card-nat-infinite, vì $\mathbb{N} \subseteq \mathbb{Q}$. Một tập đếm được và vô hạn thì vô hạn đếm được.
:::

::: lean thm:rationals-countable
:::

Chứng minh này liệt kê mỗi số hữu tỉ nhiều lần, vì $\frac12 = \frac24 = \frac36$, và @prop:countable-iff-injection bỏ đi các lần lặp. @fig:rationals-grid làm điều tương tự bằng tay cho các số hữu tỉ dương. Hình viết $a/b$ ở cột $a$ và hàng $b$, đi theo các đường chéo, và bỏ qua mỗi phân số chưa tối giản. Danh sách bắt đầu bằng
$$ 1, \ \tfrac12, \ 2, \ 3, \ \tfrac13, \ \tfrac14, \ \tfrac23, \ \tfrac32, \ 4, \ 5, \ \tfrac15, \ \dots $$
Nếu $r_1, r_2, r_3, \dots$ là danh sách này, thì $0, r_1, -r_1, r_2, -r_2, \dots$ liệt kê toàn bộ $\mathbb{Q}$, mỗi số một lần.

::: figure fig:rationals-grid {fig=f1-rationals-grid width=0.62}
Các phân số dương $a/b$, với $a$ chạy dọc cạnh trên và $b$ chạy xuống theo cạnh bên. Đường đi theo các đường chéo $a + b = 2, 3, 4, \dots$, và lấy mỗi phân số tối giản. Các phân số màu xám, như $\frac22$ và $\frac42$, lặp lại các phân số đã gặp, và đường đi bỏ qua chúng.
:::

Đây là điều bất ngờ mà Cantor tìm ra năm 1874 [@cantor1874]. Giữa hai số hữu tỉ bất kỳ có vô số số hữu tỉ khác, nên $\mathbb{Q}$ trông lớn hơn nhiều so với $\mathbb{N}$, tập có các phần tử cách xa nhau. Nhưng thứ tự trên đường thẳng không đóng vai trò gì trong cỡ của một tập. Một danh sách các số hữu tỉ nhảy tới nhảy lui trên đường thẳng.

## Một danh sách không lặp: cây Calkin-Wilf

Lưới phân số cần một phép thử tính tối giản ở mỗi bước. Năm 2000, Neil Calkin và Herbert Wilf tìm ra một danh sách các số hữu tỉ dương không có lần lặp nào [@calkin2000]. Hãy dựng một cây: gốc là $\frac11$, và mỗi phân số $\frac ab$ có hai con, $\frac{a}{a + b}$ ở bên trái và $\frac{a + b}{b}$ ở bên phải. @fig:calkin-wilf-tree vẽ bốn tầng đầu tiên.

::: figure fig:calkin-wilf-tree {fig=f1-calkin-wilf-tree width=1.0}
Bốn tầng đầu tiên của cây Calkin-Wilf. Con trái của $\frac ab$ là $\frac{a}{a + b}$, nhỏ hơn 1, và con phải là $\frac{a + b}{b}$, lớn hơn 1. Đọc từng tầng một, từ trái sang phải, cây liệt kê mỗi số hữu tỉ dương đúng một lần.
:::

::: proposition prop:card-calkin-wilf (Cây Calkin-Wilf)
Mỗi phân số trong cây Calkin-Wilf đều tối giản, và mỗi số hữu tỉ dương xuất hiện trong cây đúng một lần.
:::

::: proof
Tính tối giản. Gốc $\frac11$ là tối giản. Cho $\frac ab$ tối giản. Một ước chung của $a$ và $a + b$ chia hết $(a + b) - a = b$, nên nó chia hết cả $a$ lẫn $b$, và nó bằng 1. Vậy $\frac{a}{a + b}$ tối giản, và tương tự $\frac{a + b}{b}$ tối giản. Bằng quy nạp theo tầng, mỗi phân số của cây đều tối giản.

Mỗi số hữu tỉ đều xuất hiện. Cho $\frac ab$ tối giản, với $a, b \geq 1$. Ta dùng quy nạp mạnh theo $a + b$ (@thm:strong-induction). Nếu $a = b$, thì $a = b = 1$, và $\frac11$ là gốc. Nếu $a < b$, thì $\frac{a}{b - a}$ tối giản (một ước chung của $a$ và $b - a$ chia hết $b$) và có tổng nhỏ hơn là $b$. Theo giả thiết, nó xuất hiện trong cây, và con trái của nó là $\frac{a}{a + (b - a)} = \frac ab$. Nếu $a > b$, thì $\frac{a - b}{b}$ xuất hiện theo cách tương tự, và con phải của nó là $\frac ab$.

Mỗi số hữu tỉ xuất hiện một lần. Một con trái $\frac{a}{a + b}$ nhỏ hơn 1, một con phải $\frac{a + b}{b}$ lớn hơn 1, và gốc bằng 1. Vậy $\frac11$ chỉ xuất hiện ở gốc, một phân số nhỏ hơn 1 chỉ xuất hiện như một con trái, và một phân số lớn hơn 1 chỉ xuất hiện như một con phải. Giả sử có một phân số xuất hiện ở hai vị trí trong cây, và lấy một phân số như vậy, $\frac ab$, với $a + b$ nhỏ nhất có thể. Nó không phải là $\frac11$. Giả sử $a < b$. Khi đó cả hai vị trí đều là con trái, và cha của chúng đều chứa $\frac{a}{b - a}$. Hai cha là hai vị trí khác nhau, vì một vị trí chỉ có một con trái. Vậy $\frac{a}{b - a}$ xuất hiện hai lần, với tổng nhỏ hơn là $b$. Điều này mâu thuẫn với cách chọn $\frac ab$. Trường hợp $a > b$ cũng vậy, với các con phải.
:::

::: lean prop:card-calkin-wilf
:::

Đọc cây theo từng tầng: $\frac11, \frac12, \frac21, \frac13, \frac32, \frac23, \frac31, \frac14, \frac43, \frac35, \dots$ Đây là một song ánh từ $\mathbb{N}$ tới tập các số hữu tỉ dương. Để tính nó, ta giữ một danh sách. Bắt đầu với gốc, và lần lượt với mỗi phân số của danh sách, đặt hai con của nó vào cuối danh sách.

::: algorithm alg:calkin-wilf (n số hữu tỉ dương đầu tiên của danh sách Calkin-Wilf)
1. cho danh sách là $\frac11$, và đặt $i = 0$
2. trong khi danh sách có ít hơn $n$ phần tử
3. | gọi $\frac ab$ là phần tử thứ $i$ của danh sách
4. | đặt $\frac{a}{a + b}$ rồi đến $\frac{a + b}{b}$ vào cuối danh sách
5. | $i = i + 1$
6. trả về $n$ phần tử đầu tiên của danh sách
:::

```go file=examples/F1/calkinwilf/calkinwilf.go region=levels
list := []Frac{{1, 1}} // the root
for i := 0; len(list) < n; i++ {
    a, b := list[i].A, list[i].B
    list = append(list, Frac{a, a + b}, Frac{a + b, b}) // the children of list[i]
}
return list[:n]
```

Các phép thử của chương trình kiểm tra mười phân số đầu tiên ở trên, và kiểm tra trên 4095 phần tử đầu tiên rằng không có phân số nào lặp lại và mỗi phân số tối giản $\frac ab$ với $a + b \leq 13$ đều xuất hiện.

::: pitfall pit:card-list-order
Một danh sách của một tập đếm được không nhất thiết tuân theo một thứ tự nào của tập. Các số hữu tỉ không có phần tử dương nhỏ nhất, nên không danh sách nào của chúng có thể theo thứ tự tăng dần. Một chứng minh rằng một tập là đếm được không được giả thiết rằng danh sách là tăng dần.
:::

::: pitfall pit:card-row-by-row
Liệt kê $\mathbb{N} \times \mathbb{N}$ theo từng hàng, $(0, 0), (0, 1), (0, 2), \dots$, cho một dãy không bao giờ tới được $(1, 0)$. Vậy đó không phải là một danh sách của $\mathbb{N} \times \mathbb{N}$. Mỗi phần tử phải xuất hiện ở một vị trí hữu hạn nào đó.
:::

::: check chk:card-countable
1. Tính $\pi(2, 5)$, và tìm cặp ở vị trí 20.
2. Tìm cha của $\frac57$ trong cây Calkin-Wilf, rồi cha của cha đó, và cứ thế cho tới gốc.
3. Vì sao tập các số lẻ dương là đếm được?
:::

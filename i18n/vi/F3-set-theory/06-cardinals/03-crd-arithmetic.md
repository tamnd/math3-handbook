---
title: Phép cộng và phép nhân
source: content/F3-set-theory/06-cardinals/03-crd-arithmetic.md
source_hash: "9b3f3af1"
translator: agent
reviewed_by: ""
---

Tổng của hai số tự nhiên đếm các phần tử của hai tập rời nhau gộp lại, và tích đếm các cặp. Cùng các định nghĩa đó dùng được cho hai bản số bất kỳ. Mục này đưa ra chúng, chứng minh các luật của chúng, và chứng tỏ rằng $\aleph_0 + \aleph_0 = \aleph_0 \cdot \aleph_0 = \aleph_0$ bằng một song ánh tường minh.

## Các định nghĩa

Hai tập $A$ và $B$ có thể có chung phần tử, nên trước hết ta làm cho chúng rời nhau. Các tập $A \times \{0\}$ và $B \times \{1\}$ là các bản sao của $A$ và $B$ không có phần tử chung, như @fig:crd-disjoint-union cho thấy.

::: figure fig:crd-disjoint-union {fig=f3-crd-disjoint-union width=0.85}
Tổng $\kappa + \lambda$ như lực lượng của một hợp rời. Các tập $A$ và $B$ có chung điểm $c$, nên hợp của chúng có 6 điểm. Các bản sao $A \times \{0\}$ và $B \times \{1\}$ rời nhau, và hợp của chúng có $3 + 4 = 7$ điểm.
:::

::: definition def:crd-sum (Tổng của hai bản số)
Với các bản số $\kappa$ và $\lambda$, tổng là

$$
\kappa + \lambda = |(\kappa \times \{0\}) \cup (\lambda \times \{1\})|.
$$

Phép toán này là **phép cộng bản số**.
:::

::: lean def:crd-sum
:::

::: definition def:crd-product (Tích của hai bản số)
Với các bản số $\kappa$ và $\lambda$, tích là $\kappa \cdot \lambda = |\kappa \times \lambda|$. Phép toán này là **phép nhân bản số**.
:::

::: lean def:crd-product
:::

Cả hai tập đều có thứ tự tốt mà không cần dùng tiên đề chọn. Tập $(\kappa \times \{0\}) \cup (\lambda \times \{1\})$ là tổng có thứ tự của Chương 5, đặt bản sao của $\kappa$ lên trước. Tích $\kappa \times \lambda$ có thứ tự từ điển của @prop:wo-lex-product. Vậy hai bản số tồn tại. Như các số thứ tự, các thứ tự tốt này có các kiểu $\kappa + \lambda$ và $\lambda \cdot \kappa$ của Chương 5, và các bản số là lực lượng của các số thứ tự này.

::: pitfall
Trong chương này, $+$ và $\cdot$ giữa các bản số là các phép toán của @def:crd-sum và @def:crd-product, và $\kappa^\lambda$ là lũy thừa của @def:crd-power. Các phép toán số thứ tự của Chương 5 cho các kết quả khác trên cùng các tập. Với tư cách số thứ tự, $\omega + 1 \ne 1 + \omega$, còn với tư cách bản số $\aleph_0 + 1 = 1 + \aleph_0 = \aleph_0$. Khi một công thức có các phép toán số thứ tự, văn bản sẽ nói rõ.
:::

Các định nghĩa không phụ thuộc vào các tập ta dùng. Nếu $A \approx \kappa$ và $B \approx \lambda$, và $A$ và $B$ rời nhau, thì một song ánh trên mỗi phần cho $A \cup B \approx (\kappa \times \{0\}) \cup (\lambda \times \{1\})$. Vậy $|A \cup B| = \kappa + \lambda$. Theo cùng cách, $|A \times B| = \kappa \cdot \lambda$.

Với các bản số hữu hạn, các phép toán là các phép toán của số tự nhiên. Chứng minh bằng quy nạp trên $n$: $m + 0 = m$, và thêm một phần tử nữa vào một tập có lực lượng $m + n$ cho một tập có lực lượng $m + n + 1$. Tích suy ra từ tổng, vì $m \times (n + 1)$ là hợp rời của $m \times n$ và $m \times \{n\}$.

## Các luật

::: proposition prop:crd-laws (Các luật của số học bản số)
Với mọi bản số $\kappa$, $\lambda$ và $\mu$:

1. $\kappa + \lambda = \lambda + \kappa$ và $\kappa \cdot \lambda = \lambda \cdot \kappa$;
2. $(\kappa + \lambda) + \mu = \kappa + (\lambda + \mu)$ và $(\kappa \cdot \lambda) \cdot \mu = \kappa \cdot (\lambda \cdot \mu)$;
3. $\kappa \cdot (\lambda + \mu) = \kappa \cdot \lambda + \kappa \cdot \mu$;
4. $\kappa + 0 = \kappa$, $\kappa \cdot 1 = \kappa$ và $\kappa \cdot 0 = 0$;
5. nếu $\kappa \le \kappa'$ và $\lambda \le \lambda'$, thì $\kappa + \lambda \le \kappa' + \lambda'$ và $\kappa \cdot \lambda \le \kappa' \cdot \lambda'$.
:::

::: proof
Mỗi phần gọi tên một song ánh hoặc một đơn ánh giữa các tập của các định nghĩa.

1. Ánh xạ $(x, 0) \mapsto (x, 1)$, $(y, 1) \mapsto (y, 0)$ là một song ánh giữa hai hợp rời. Ánh xạ $(x, y) \mapsto (y, x)$ là một song ánh từ $\kappa \times \lambda$ lên $\lambda \times \kappa$.
2. Cả hai tổng là lực lượng của một hợp của ba bản sao rời nhau của $\kappa$, $\lambda$ và $\mu$. Cả hai tích là lực lượng của tập các bộ ba, vì $((x, y), z) \mapsto (x, (y, z))$ là một song ánh.
3. Tập $\kappa \times (B \cup C)$, với $B$ và $C$ rời nhau, là hợp rời của $\kappa \times B$ và $\kappa \times C$.
4. Tập rỗng không thêm gì, $\kappa \times 1 = \kappa \times \{0\}$ là một bản sao của $\kappa$, và $\kappa \times \emptyset = \emptyset$.
5. Ở đây $\kappa \subseteq \kappa'$ và $\lambda \subseteq \lambda'$, nên mỗi tập cho $\kappa$ và $\lambda$ là một tập con của tập cho $\kappa'$ và $\lambda'$. Phần 2 của @prop:crd-compare kết thúc chứng minh.
:::

::: lean prop:crd-laws
:::

Hai luật của số tự nhiên không còn đúng. Không có luật giản ước: $1 + \aleph_0 = 2 + \aleph_0$ trong khi $1 \ne 2$. Và các bất đẳng thức ngặt không được giữ: $1 < 2$, nhưng $1 + \aleph_0 = 2 + \aleph_0$. Vậy không có phép trừ và không có phép chia các bản số vô hạn.

## Tổng và tích đếm được

Các số chẵn và các số lẻ là hai bản sao rời nhau của $\omega$, với hợp là $\omega$. Vậy $\aleph_0 + \aleph_0 = \aleph_0$. Với tích, ta cần một song ánh từ $\omega \times \omega$ lên $\omega$. F1 đã đếm $\mathbb{N} \times \mathbb{N}$ theo các đường chéo. Thuật toán sau cho phép đếm đó dưới dạng một công thức.

::: algorithm alg:crd-cantor-pairing (Hàm ghép cặp của Cantor)
1. đầu vào: một cặp $(x, y)$ các số tự nhiên
2. đặt $d = x + y$, đường chéo của cặp
3. trả về $d(d + 1)/2 + y$
:::

Các đường chéo $0, 1, \dots, d - 1$ chứa $1 + 2 + \dots + d = d(d + 1)/2$ cặp. Trên đường chéo $d$, cặp $(x, y)$ đến sau $y$ cặp $(d, 0), (d - 1, 1), \dots$ có tọa độ thứ hai nhỏ hơn. Vậy dòng 3 cho vị trí của $(x, y)$ trong cách liệt kê của @fig:crd-pairing, và ánh xạ là một song ánh từ $\omega \times \omega$ lên $\omega$. Gói `examples/F3/pairing` tính nó, và hàm ngược của nó tìm $d$ từ căn bậc hai của $8z + 1$:

```go file=examples/F3/pairing/pairing.go region=cantor
d := x + y           // the diagonal of the pair
return d*(d+1)/2 + y // the pairs of earlier diagonals, then y
```

::: figure fig:crd-pairing {fig=f3-crd-pairing width=0.5}
Hàm ghép cặp của Cantor trên $\omega \times \omega$. Các cặp được liệt kê theo từng đường chéo, từ trục $x$ lên tới trục $y$. Đường chéo $x + y = d$ chứa $d + 1$ cặp, và vị trí của $(x, y)$ là $d(d + 1)/2 + y$.
:::

Các phép kiểm thử của gói kiểm tra rằng ánh xạ và hàm ngược của nó triệt tiêu lẫn nhau với mỗi $z < 10^6$ và trên một lưới $1000 \times 1000$ cặp. Vậy $\aleph_0 \cdot \aleph_0 = \aleph_0$. Từ các luật, $\aleph_0 \cdot n = \aleph_0$ và $\aleph_0 + n = \aleph_0$ với mỗi số tự nhiên $n \ge 1$, theo phần 5 của @prop:crd-laws.

::: example ex:crd-rationals (Các số hữu tỉ)
Mỗi số hữu tỉ là $\pm p/q$ với các số tự nhiên $p$ và $q \ge 1$. Vậy $\mathbb{Q}$ là ảnh của $2 \times \omega \times \omega$, và nó có một thứ tự tốt với nhiều nhất $2 \cdot \aleph_0 \cdot \aleph_0 = \aleph_0$ phần tử. Vì $\omega \subseteq \mathbb{Q}$, ta được $|\mathbb{Q}| = \aleph_0$.
:::

::: check chk:crd-arithmetic
1. Tính $3 + 4$, $3 \cdot \aleph_0$ và $\aleph_0 + \aleph_1$ như các bản số, với $\aleph_1 \le \aleph_0 + \aleph_1 \le \aleph_1 + \aleph_1$ cho phép tính cuối.
2. Tìm vị trí của $(2, 3)$ trong cách liệt kê của Cantor, và cặp ở vị trí $12$.
3. Cho một số thứ tự $\alpha$ sao cho tổng số thứ tự $\alpha + 1$ và tổng bản số $|\alpha| + 1$ khác nhau.
:::

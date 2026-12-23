---
title: "Giá trị tuyệt đối trên một trường"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/02-padl-absolute-values.md
source_hash: "2d520d59"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Giá trị tuyệt đối thông thường và giá trị tuyệt đối $p$-adic thỏa mãn cùng ba quy tắc. Ta lấy chúng làm định nghĩa và hỏi còn cái gì khác thỏa mãn chúng.

::: definition def:padl-absolute-value (Giá trị tuyệt đối)
Cho $F$ là một trường. Ta gọi **giá trị tuyệt đối trên một trường** $F$ là một hàm cho mỗi $x \in F$ một số thực $\lvert x \rvert \geq 0$ sao cho với mọi $x, y \in F$:

1. $\lvert x \rvert = 0$ khi và chỉ khi $x = 0$;
2. $\lvert xy \rvert = \lvert x \rvert \lvert y \rvert$;
3. $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$.

Nó là *tầm thường* nếu $\lvert x \rvert = 1$ với mọi $x \neq 0$. Nó là một **giá trị tuyệt đối phi Archimedes** nếu nó thỏa mãn quy tắc mạnh hơn $\lvert x + y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$. Nếu không, nó là *Archimedes*.
:::

::: lean def:padl-absolute-value
:::

Quy tắc 2 cho $\lvert 1 \rvert = 1$ và $\lvert {-1} \rvert = 1$, nên $\lvert x - y \rvert$ là một khoảng cách trên $F$. Với một giá trị tuyệt đối phi Archimedes, khoảng cách này là một [[ultrametric|siêu mêtric]]. Ta luôn dùng một sự kiện về nó (N3, @prop:ms-p-adic-rules):
$$ \lvert x + y \rvert = \max(\lvert x \rvert, \lvert y \rvert) \quad \text{nếu } \lvert x \rvert \neq \lvert y \rvert . $$ {#eq:padl-isosceles}
Thật vậy, cho $\lvert x \rvert > \lvert y \rvert$. Khi đó $\lvert x \rvert = \lvert (x + y) - y \rvert \leq \max(\lvert x + y \rvert, \lvert y \rvert)$, và giá trị lớn nhất không thể là $\lvert y \rvert$. Vậy trong mọi tam giác, hai cạnh dài nhất bằng nhau, như trong @fig:padl-triangles. Trong một tổng có đúng một số hạng lớn nhất, số hạng này quyết định độ lớn.

::: figure fig:padl-triangles {fig=t2-padl-triangles width=0.95}
Ba tam giác có các đỉnh trong $\mathbb{Q}$ và độ dài các cạnh của chúng theo khoảng cách $5$-adic. Trong mỗi tam giác, hai cạnh dài nhất bằng nhau.
:::

::: proposition prop:padl-nonarchimedean (Một phép thử trên các số nguyên) {lean="none: Mathlib không có bổ đề rằng một giá trị tuyệt đối bị chặn bởi 1 trên các số nguyên thỏa mãn bất đẳng thức siêu metric, và chứng minh là một ước lượng nhị thức"}
Một giá trị tuyệt đối trên $F$ là phi Archimedes khi và chỉ khi $\lvert n \rvert \leq 1$ với mọi số nguyên $n$. Ở đây $n$ thay cho phần tử $n \cdot 1$ của $F$.
:::

::: proof
Nếu nó là phi Archimedes thì $\lvert 1 + \dots + 1 \rvert \leq 1$. Ngược lại, cho $\lvert n \rvert \leq 1$ với mọi số nguyên $n$, cho $x, y \in F$ và $M = \max(\lvert x \rvert, \lvert y \rvert)$. Công thức nhị thức cho với mỗi $k \geq 1$
$$ \lvert x + y \rvert^k \leq \sum_{i = 0}^{k} \Bigl\lvert \binom ki \Bigr\rvert \lvert x \rvert^i \lvert y \rvert^{k - i} \leq (k + 1)M^k . $$
Ta lấy căn bậc $k$ và cho $k \to \infty$. Khi đó $\sqrt[k]{k + 1} \to 1$, và $\lvert x + y \rvert \leq M$.
:::

## Các chỗ

Nếu $\lvert x \rvert$ là một giá trị tuyệt đối và $0 < s \leq 1$ thì $\lvert x \rvert^s$ cũng vậy, vì $(a + b)^s \leq a^s + b^s$ với $a, b \geq 0$. Với một giá trị tuyệt đối phi Archimedes, mọi $s > 0$ đều được phép. Các lũy thừa này có cùng các dãy hội tụ, nên ta không muốn đếm chúng riêng rẽ.

::: definition def:padl-place (Giá trị tuyệt đối tương đương, chỗ)
Hai giá trị tuyệt đối trên $F$ là *tương đương* nếu có $s > 0$ với $\lvert x \rvert_1 = \lvert x \rvert_2^s$ với mọi $x \in F$. Cho $K$ là một trường số. Ta gọi **chỗ của một trường số** $K$ là một lớp các giá trị tuyệt đối không tầm thường tương đương với nhau trên $K$.
:::

::: lean def:padl-place
:::

::: pitfall pit:padl-square
Không phải mọi lũy thừa của một giá trị tuyệt đối là một giá trị tuyệt đối. Bình phương của giá trị tuyệt đối thông thường không thỏa mãn quy tắc 3, vì $\lvert 1 + 1 \rvert^2 = 4 > 1 + 1$. Ta sẽ gặp bình phương này trong @sec:padl-places.
:::

::: proposition prop:padl-equivalent (Tương đương qua hình cầu đơn vị)
Với hai giá trị tuyệt đối không tầm thường $\lvert x \rvert_1$ và $\lvert x \rvert_2$ trên một trường $F$, các khẳng định sau tương đương:

1. chúng tương đương;
2. một dãy trong $F$ hội tụ tới $0$ theo giá trị thứ nhất khi và chỉ khi nó hội tụ tới $0$ theo giá trị thứ hai;
3. với mọi $x \in F$ có $\lvert x \rvert_1 < 1$, ta có $\lvert x \rvert_2 < 1$.
:::

::: lean prop:padl-equivalent
:::

Bước từ 1 tới 2 suy ra từ định nghĩa. Bước từ 2 tới 3 dùng dãy $x, x^2, x^3, \dots$. Bước từ 3 tới 1 là @exr:padl-equivalent.

## Các chỗ của các số hữu tỉ

::: theorem thm:padl-ostrowski (Ostrowski)
Cho $\lvert x \rvert$ là một giá trị tuyệt đối không tầm thường trên $\mathbb{Q}$. Khi đó đúng một trong hai khẳng định sau xảy ra:

1. có $s$ với $0 < s \leq 1$ và $\lvert x \rvert = \lvert x \rvert_\infty^s$ với mọi $x \in \mathbb{Q}$;
2. có một số nguyên tố $p$ và một $s > 0$ với $\lvert x \rvert = \lvert x \rvert_p^s$ với mọi $x \in \mathbb{Q}$.

Vậy các chỗ của $\mathbb{Q}$ là $\infty$ và các số nguyên tố.
:::

::: lean thm:padl-ostrowski
:::

Đây là **định lý Ostrowski**. Theo quy tắc 2, chỉ cần tìm $\lvert n \rvert$ với các số nguyên dương $n$. Chứng minh có hai trường hợp, được @prop:padl-nonarchimedean tách ra.

::: proof
*Trường hợp 1: $\lvert n \rvert \leq 1$ với mọi số nguyên $n$.* Khi đó giá trị tuyệt đối là phi Archimedes. Tập hợp $\mathfrak{a} = \{n \in \mathbb{Z} : \lvert n \rvert < 1\}$ là một iđêan của $\mathbb{Z}$ và không chứa $1$. Nó khác $0$, vì nếu không thì mọi phân số khác không có giá trị tuyệt đối $1$. Nếu $m, n \notin \mathfrak{a}$ thì $\lvert mn \rvert = 1$ và $mn \notin \mathfrak{a}$. Vậy $\mathfrak{a}$ là một iđêan nguyên tố khác không, và $\mathfrak{a} = p\mathbb{Z}$ với một số nguyên tố $p$. Bây giờ cho $x = p^k\frac ab$ với các số nguyên $a, b$ không chia hết cho $p$. Khi đó $\lvert a \rvert = \lvert b \rvert = 1$ và $\lvert x \rvert = \lvert p \rvert^k$. Với $\lvert p \rvert = p^{-s}$, số này là $\lvert x \rvert_p^s$. Số nguyên tố $p$ là số nguyên tố duy nhất với $\lvert p \rvert < 1$, nên nó được xác định duy nhất, và $s$ cũng vậy.

*Trường hợp 2: $\lvert n_0 \rvert > 1$ với một số nguyên $n_0$ nào đó.* Vì $\lvert {-1} \rvert = 1$, ta có thể lấy $n_0 > 1$. Cho $a, b > 1$ là các số nguyên. Ta viết $b^k = c_0 + c_1a + \dots + c_ma^m$ trong cơ số $a$, với $0 \leq c_i < a$ và $a^m \leq b^k$. Vậy $m \leq k\frac{\log b}{\log a}$. Theo quy tắc 3, $\lvert c_i \rvert \leq c_i < a$. Vậy
$$ \lvert b \rvert^k \leq (m + 1)\, a \max(1, \lvert a \rvert)^m \leq \Bigl(k\frac{\log b}{\log a} + 1\Bigr)\, a \max(1, \lvert a \rvert)^{k\log b/\log a} . $$
Ta lấy căn bậc $k$ và cho $k \to \infty$. Điều này cho
$$ \lvert b \rvert \leq \max(1, \lvert a \rvert)^{\log b/\log a} . $$ {#eq:padl-compare}
Với $b = n_0$, suy ra $\lvert a \rvert > 1$ với mọi số nguyên $a > 1$. Vậy giá trị lớn nhất trong @eq:padl-compare luôn là $\lvert a \rvert$, và $\lvert b \rvert^{1/\log b} \leq \lvert a \rvert^{1/\log a}$. Ta đổi chỗ $a$ và $b$ và được đẳng thức. Vậy $\lvert a \rvert^{1/\log a} = e^s$ với cùng một số $s > 0$ cho mọi $a$, và $\lvert a \rvert = a^s$. Từ $2^s = \lvert 1 + 1 \rvert \leq 2$ ta được $s \leq 1$. Theo quy tắc 2, công thức đúng với mọi số hữu tỉ.

Hai trường hợp loại trừ nhau.
:::

## Công thức tích

Với một số hữu tỉ, hãy nhìn vào mọi chỗ cùng một lúc (@fig:padl-product). Với $x = \frac{12}{35}$, ta có
$$ \lvert x \rvert_2 = \tfrac14 , \quad \lvert x \rvert_3 = \tfrac13 , \quad \lvert x \rvert_5 = 5 , \quad \lvert x \rvert_7 = 7 , \quad \lvert x \rvert_\infty = \tfrac{12}{35} , $$
và mọi $\lvert x \rvert_p$ khác là $1$. Tích của các số này là $\frac{1}{12} \cdot 35 \cdot \frac{12}{35} = 1$.

::: figure fig:padl-product {fig=t2-padl-product width=0.95}
Số $\frac{12}{35}$ tại các chỗ của $\mathbb{Q}$, trên một thang lôgarit. Các thanh về bên phải và các thanh về bên trái có cùng tổng độ dài.
:::

::: proposition prop:padl-product (Công thức tích)
Cho $x$ là một số hữu tỉ khác không. Khi đó $\lvert x \rvert_p = 1$ với mọi số nguyên tố $p$ trừ hữu hạn số, và
$$ \lvert x \rvert_\infty \cdot \prod_p \lvert x \rvert_p = 1 . $$ {#eq:padl-product}
:::

::: lean prop:padl-product
:::

Đây là **công thức tích**. Nó là sự phân tích duy nhất của $x$ ở một dạng khác (@exr:padl-product). Nó nói rằng một số hữu tỉ không thể nhỏ tại mọi chỗ. Đây là lý do của các lũy thừa đúng là $\lvert p \rvert_p = p^{-1}$: nếu ta giữ giá trị tuyệt đối thông thường tại $\infty$ thì mọi cách chọn khác của các số mũ $s$ làm hỏng công thức.

::: check chk:padl-absolute-values
1. Tìm $\lvert x \rvert$ với $x = \frac{18}{25}$ tại mọi chỗ của $\mathbb{Q}$, và kiểm tra công thức tích.
2. Cho $\lvert x \rvert$ là một giá trị tuyệt đối trên $\mathbb{Q}$ với $\lvert 6 \rvert = \frac12$ và $\lvert 5 \rvert = 1$. Nó có thể thuộc về chỗ nào? Chỗ đó có được xác định không?
3. Chứng tỏ rằng mọi giá trị tuyệt đối trên một trường hữu hạn là tầm thường.
:::

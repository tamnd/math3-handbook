---
title: Các tập hữu hạn di truyền
source: content/F3-set-theory/01-paradoxes-axioms/07-zfc-hereditarily-finite.md
source_hash: "217aa30c"
translator: agent
reviewed_by: ""
---

Những tập nào ta dựng được từ $\emptyset$ bằng tiên đề cặp, tiên đề hợp và tiên đề tập lũy thừa trong hữu hạn bước? Mục này mô tả tất cả chúng, mã hóa mỗi tập bằng một số tự nhiên, và chỉ ra rằng gộp lại chúng thỏa mọi tiên đề của ZFC trừ tiên đề vô hạn. Vậy tiên đề vô hạn không suy ra từ các tiên đề khác, và máy tính có thể lưu mỗi tập này dưới dạng một số nguyên.

## Các tầng

Định nghĩa các tập $H_n$ bằng đệ quy theo $n$:
$$ H_0 = \emptyset, \qquad H_{n+1} = \mathcal{P}(H_n) . $$
Vậy $H_1 = \{\emptyset\}$, $H_2 = \{\emptyset, \{\emptyset\}\}$ và $H_3 = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$, như trong @ex:zfc-power-small. Tập $H_n$ có $t(n)$ phần tử, trong đó $t(0) = 0$ và $t(n + 1) = 2^{t(n)}$. Các số $t(n)$ là $0, 1, 2, 4, 16, 65536$, và $t(6) = 2^{65536}$ có 19729 chữ số thập phân.

::: definition def:zfc-hereditarily-finite (Tập hữu hạn di truyền)
Một tập $x$ là một **tập hữu hạn di truyền** nếu $x \in H_n$ với một số tự nhiên $n$ nào đó. Ta viết $\mathrm{HF}$ cho lớp các tập hữu hạn di truyền.
:::

::: lean def:zfc-hereditarily-finite
:::

Cái tên có lý do sau. Mỗi $H_n$ là hữu hạn, nên mỗi tập hữu hạn di truyền là hữu hạn; các phần tử của nó nằm trong $H_{n-1}$, nên chúng cũng hữu hạn; và cứ thế đi xuống. Ngược lại, dưới tiên đề chính quy, một tập là hữu hạn di truyền đúng khi nó hữu hạn, các phần tử của nó hữu hạn, các phần tử của chúng hữu hạn, và cứ thế (@exr:zfc-hf-finite). Với tiên đề vô hạn, $\mathrm{HF} = \bigcup \{H_n : n \in \omega\}$ là một tập theo tiên đề thay thế và tiên đề hợp. Chương 10 gọi nó là $V_\omega$.

::: lemma lem:zfc-stages (Các tầng lớn dần)
Với mỗi $n$:

1. $H_n \subseteq H_{n+1}$;
2. nếu $x \in H_n$ và $y \in x$, thì $y \in H_n$;
3. nếu $x \subseteq H_n$, thì $x \in H_{n+1}$.
:::

::: proof
Phần 3 là định nghĩa của $H_{n+1}$. Ta chứng minh phần 1 và 2 cùng lúc bằng quy nạp theo $n$. Với $n = 0$ không có gì phải chứng minh, vì $H_0$ rỗng. Giả sử cả hai phần đúng với $n$. Cho $x \in H_{n+1}$, nên $x \subseteq H_n$. Theo phần 1 với $n$, $x \subseteq H_{n+1}$, nên $x \in H_{n+2}$. Đây là phần 1 với $n + 1$. Nếu $y \in x$, thì $y \in H_n \subseteq H_{n+1}$. Đây là phần 2 với $n + 1$.
:::

::: lean lem:zfc-stages
:::

Theo phần 2, một phần tử của một tập hữu hạn di truyền là hữu hạn di truyền. Một lớp có tính chất này là *bắc cầu*. Chương 2 biến các tập bắc cầu thành một công cụ chính.

## Cách mã hóa của Ackermann

Mỗi số tự nhiên $n$ có một khai triển nhị phân duy nhất $n = \sum_{i \in B(n)} 2^i$, trong đó $B(n)$ là tập hữu hạn các vị trí của các bit 1 của $n$. Chẳng hạn $B(11) = \{0, 1, 3\}$, vì $11 = 2^0 + 2^1 + 2^3$. Vì $i < 2^i \le n$ với mỗi $i \in B(n)$, mỗi phần tử của $B(n)$ nhỏ hơn $n$. Vậy ta có thể định nghĩa các tập $d(n)$ bằng đệ quy mạnh:
$$ d(n) = \{d(i) : i \in B(n)\} . $$
Khi đó $d(0) = \emptyset$, vì $B(0)$ rỗng, và $d(1) = \{d(0)\} = \{\emptyset\}$. Tiếp theo $d(2) = \{d(1)\} = \{\{\emptyset\}\}$, $d(3) = \{d(0), d(1)\} = \{\emptyset, \{\emptyset\}\}$, và $d(11) = \{d(0), d(1), d(3)\} = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$. @fig:zfc-hf-trees vẽ các tập $d(0)$ tới $d(15)$ thành cây.

::: figure fig:zfc-hf-trees {fig=f3-zfc-hf-trees width=0.95}
Các tập $d(0)$ tới $d(15)$ dưới dạng cây. Các con của một nút là các phần tử của nó, và một nút không có con là $\emptyset$. Dưới mỗi cây là mã $n$ của nó ở hệ thập phân và hệ nhị phân. Các bit 1 của $n$ gọi tên các con: cây của $n$ có cây của $i$ làm một con đúng khi bit $i$ của $n$ bằng 1.
:::

::: theorem thm:zfc-ackermann (Cách mã hóa của Ackermann)
Ánh xạ $d$ là một song ánh từ $\mathbb{N}$ lên $\mathrm{HF}$. Ánh xạ ngược $c$ của nó thỏa
$$ c(x) = \sum_{y \in x} 2^{c(y)} $$
với mỗi $x \in \mathrm{HF}$. Với $x$ và $y$ hữu hạn di truyền, $y \in x$ đúng khi bit $c(y)$ của $c(x)$ bằng 1, và khi đó $c(y) < c(x)$. Tập $H_n$ là $\{d(i) : i < t(n)\}$.
:::

::: proof
*$d$ là đơn ánh.* Ta chỉ ra bằng quy nạp mạnh theo $k$: nếu $\max(m, n) = k$ và $d(m) = d(n)$, thì $m = n$. Cho $i \in B(m)$. Khi đó $d(i) \in d(m) = d(n)$, nên $d(i) = d(j)$ với một $j \in B(n)$ nào đó. Cả $i$ và $j$ đều nhỏ hơn $k$, nên $i = j$ theo giả thiết quy nạp. Vậy $B(m) \subseteq B(n)$. Tương tự $B(n) \subseteq B(m)$. Vậy $m$ và $n$ có cùng khai triển nhị phân, và $m = n$.

*Ảnh của $d$.* Ta chỉ ra bằng quy nạp theo $k$ rằng $H_k = \{d(i) : i < t(k)\}$. Với $k = 0$ cả hai vế đều rỗng. Giả sử khẳng định đúng với $k$. Cho $n < t(k + 1) = 2^{t(k)}$. Khi đó $B(n) \subseteq \{0, \dots, t(k) - 1\}$, nên $d(n) \subseteq H_k$ theo giả thiết, và $d(n) \in H_{k+1}$. Ngược lại cho $x \in H_{k+1}$, nên $x \subseteq H_k$. Mỗi $y \in x$ là $d(i_y)$ với một $i_y < t(k)$, và các số $i_y$ khác nhau với các $y$ khác nhau vì $d$ là một hàm. Đặt $n = \sum_{y \in x} 2^{i_y}$. Khi đó $n < 2^{t(k)}$, $B(n) = \{i_y : y \in x\}$, và $d(n) = x$.

Vậy $d$ ánh xạ $\mathbb{N}$ lên $\mathrm{HF}$, vì $t(k) \to \infty$, và $d$ là một song ánh. Cho $c$ là ánh xạ ngược của nó. Với $x = d(n)$ tập $B(n)$ là $\{c(y) : y \in x\}$, điều này cho công thức của $c(x)$ và quy tắc cho quan hệ thuộc. Nếu $y \in x$, thì $c(y) < 2^{c(y)} \le c(x)$.
:::

Quy tắc thuộc biến $\mathrm{HF}$ thành số học. Quan hệ $y \in x$ trở thành “bit $c(y)$ của $c(x)$ bằng 1”, điều mà máy tính kiểm tra bằng một phép dịch bit. Ackermann đưa ra cách mã hóa này năm 1937, trong một bài báo về tính phi mâu thuẫn của lý thuyết tập hợp [@ackermann1937].

::: example ex:zfc-codes (Mã của các tập nhỏ)
Mã của $\{\emptyset, \{\{\emptyset\}\}\}$ là $2^{c(\emptyset)} + 2^{c(\{\{\emptyset\}\})} = 2^0 + 2^2 = 5$, vì $c(\{\{\emptyset\}\}) = 2^{c(\{\emptyset\})} = 2^1$. Theo chiều ngược lại, $13 = 2^0 + 2^2 + 2^3$, nên $d(13) = \{d(0), d(2), d(3)\} = \{\emptyset, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$. Mã của $H_n$ là $\sum_{i < t(n)} 2^i = 2^{t(n)} - 1 = t(n+1) - 1$, nên mã của $H_0, \dots, H_4$ là $0, 1, 3, 15, 65535$.
:::

## Cách mã hóa dưới dạng chương trình

Hai ánh xạ $c$ và $d$ là các phép đệ quy trên cây và trên bit.

::: algorithm alg:zfc-ackermann (Mã hóa Ackermann)
1. encode($x$): đặt $n = 0$; với mỗi phần tử $y$ của $x$: đặt bit encode($y$) của $n$ bằng 1; trả về $n$
2. decode($n$): đặt $x = \emptyset$; với mỗi $i$ mà bit $i$ của $n$ bằng 1: thêm decode($i$) vào $x$; trả về $x$
:::

Gói examples/F3/hfset lưu một tập dưới dạng một `Tree`, lát cắt các phần tử của nó, và một mã dưới dạng một `*big.Int`, vì các mã tăng rất nhanh. Đặt một bit đã được đặt thì không làm gì, nên một phần tử được liệt kê hai lần chỉ được tính một lần, đúng như tiên đề ngoại diên đòi hỏi.

```go file=examples/F3/hfset/hfset.go region=encode
n := new(big.Int)
for _, y := range t {
    c := Encode(y)
    if !c.IsInt64() || c.Int64() > 1<<30 {
        panic("hfset: a member has a code too large for a bit position")
    }
    n.SetBit(n, int(c.Int64()), 1) // add 2^code(y), once for each member
}
return n
```

```go file=examples/F3/hfset/hfset.go region=decode
t := Tree{}
for i := 0; i < n.BitLen(); i++ {
    if n.Bit(i) == 1 {
        t = append(t, Decode(big.NewInt(int64(i)))) // bit i is set: the set with code i is a member
    }
}
return t
```

Các phép toán của Mục 1.3 và 1.4 trở thành các phép toán bit trên mã. Một mã nhỏ hơn $2^{64}$ vừa trong một `uint64`, và các phần tử của nó có mã nhỏ hơn 64.

::: algorithm alg:zfc-hf-ops (Các phép toán trên mã)
1. thuộc: $y \in x$ khi bit $y$ của $x$ bằng 1
2. cặp: $\{a, b\}$ có mã $2^a \mathbin{|} 2^b$, trong đó $|$ là phép hoặc theo bit
3. hợp: $\bigcup x$ có mã $y_1 \mathbin{|} \dots \mathbin{|} y_k$, trong đó $y_1, \dots, y_k$ là các phần tử của $x$
4. tách: $\{y \in x : p(y)\}$ có mã của $x$ với các bit $y$ không thỏa $p$ được đặt bằng 0
5. tập lũy thừa: $\mathcal{P}(x)$ có mã $\sum 2^s$ lấy trên mọi $s$ với $s \mathbin{\&} x = s$, trong đó $\&$ là phép và theo bit
:::

Bước 3 đúng vì các bit của $y_i$ là các phần tử của $y_i$, nên một bit của kết quả được đặt đúng khi nó là một phần tử của một phần tử nào đó của $x$. Bước 5 đúng vì các tập con của $x$ là các mã mà các bit của chúng là một số bit của $x$. Chương trình chạy qua các mặt nạ con này bằng quy tắc $s \mapsto (s - 1) \mathbin{\&} x$, quy tắc cho mỗi mặt nạ con đúng một lần, từ $x$ xuống 0.

```go file=examples/F3/hfset/hfset.go region=union
var u uint64
for _, y := range Members(x) {
    u |= y // the bits of y are the members of y
}
return u
```

```go file=examples/F3/hfset/hfset.go region=power
p := new(big.Int)
for s := x; ; s = (s - 1) & x { // the subsets s of x, from x down to 0
    p.SetBit(p, int(s), 1)
    if s == 0 {
        break
    }
}
return p
```

Các bài kiểm thử kiểm tra rằng $\lvert \mathcal{P}(x) \rvert = 2^{\lvert x \rvert}$ với mọi mã $x < 2^{12}$, và rằng một danh sách các phần tử và các hoán vị của nó có lặp lại cho cùng một mã. Chúng cũng kiểm tra rằng mỗi mã khác rỗng có một phần tử $\in$-tối tiểu, là bit thấp nhất của nó. Cuối cùng, chúng tính mã của $H_0, \dots, H_4$: mã của $H_4$ là $65535$, và mã của $H_5$ có $65536$ bit.

## Một mô hình của mọi tiên đề trừ tiên đề vô hạn

Ta nói một công thức *đúng trong* $\mathrm{HF}$ nếu nó đúng khi mỗi lượng từ $\forall x$ và $\exists x$ chỉ chạy trên các tập hữu hạn di truyền. Điều này giống như tính đúng trong cấu trúc $(\mathrm{HF}, \in)$ theo nghĩa của logic bậc nhất trong F2.

::: theorem thm:zfc-hf-model (Các tập hữu hạn di truyền như một mô hình)
Mỗi tiên đề của ZFC trừ tiên đề vô hạn đều đúng trong $\mathrm{HF}$. Phủ định của tiên đề vô hạn đúng trong $\mathrm{HF}$.
:::

::: proof
Ta dùng @lem:zfc-stages và @thm:zfc-ackermann. Các phần tử của các tập hữu hạn di truyền là hữu hạn di truyền, và một tập hữu hạn $x \subseteq \mathrm{HF}$ thuộc $\mathrm{HF}$: mỗi phần tử nằm trong một $H_{n}$ nào đó, lấy $n$ lớn hơn tất cả chúng, và khi đó $x \subseteq H_n$, nên $x \in H_{n+1}$.

*Ngoại diên.* Nếu $x, y \in \mathrm{HF}$ có cùng các phần tử hữu hạn di truyền, thì chúng có cùng các phần tử, vì mọi phần tử của chúng đều hữu hạn di truyền. Vậy $x = y$.

*Tách.* Với $x \in \mathrm{HF}$ và một công thức $\varphi$, tập $\{y \in x : \varphi(y) \text{ holds in } \mathrm{HF}\}$ là một tập con hữu hạn của $\mathrm{HF}$, nên nó thuộc $\mathrm{HF}$.

*Cặp, hợp và tập lũy thừa.* Với $a, b \in \mathrm{HF}$ tập $\{a, b\}$ là một tập con hữu hạn của $\mathrm{HF}$. Với $x \in \mathrm{HF}$ tập $\bigcup x$ là một hợp hữu hạn của các tập hữu hạn gồm các tập hữu hạn di truyền, nên nó thuộc $\mathrm{HF}$. Nếu $x \subseteq H_n$, mỗi tập con của $x$ thuộc $H_{n+1}$, nên $\mathcal{P}(x) \subseteq H_{n+1}$ và $\mathcal{P}(x) \in H_{n+2}$. Trong mỗi trường hợp tập mà tiên đề đòi hỏi là tập thật, và nó thuộc $\mathrm{HF}$.

*Thay thế.* Cho $\psi$ định nghĩa một hàm lớp $F$ trên $x \in \mathrm{HF}$ khi các lượng từ của nó chạy trên $\mathrm{HF}$. Các giá trị $F(y)$ với $y \in x$ là hữu hạn di truyền, và có hữu hạn giá trị như vậy. Vậy $F[x]$ là một tập con hữu hạn của $\mathrm{HF}$, và nó thuộc $\mathrm{HF}$.

*Chính quy.* Cho $x \in \mathrm{HF}$ khác rỗng, và cho $y$ là phần tử của nó có mã nhỏ nhất. Nếu $z \in y \cap x$, thì $c(z) < c(y)$ theo @thm:zfc-ackermann, mâu thuẫn với cách chọn $y$. Vậy $y \cap x = \emptyset$.

*Chọn.* Cho $\mathcal{F} \in \mathrm{HF}$ là một tập gồm các tập khác rỗng. Đặt $f(X)$ là phần tử của $X$ có mã nhỏ nhất. Hàm $f$ là một tập hữu hạn các cặp có thứ tự gồm các tập hữu hạn di truyền. Với các cặp của Chương 2, mỗi cặp như vậy thuộc $\mathrm{HF}$, nên $f \in \mathrm{HF}$.

*Tiên đề vô hạn không đúng.* Một tập quy nạp chứa các tập khác nhau $\emptyset, S(\emptyset), S(S(\emptyset)), \dots$ (@exr:zfc-successors-differ), nên nó vô hạn. Mỗi tập hữu hạn di truyền là hữu hạn, nên không tập nào trong chúng là tập quy nạp.
:::

::: lean thm:zfc-hf-model
:::

Vậy, nếu ZFC phi mâu thuẫn, các tiên đề của ZFC không có tiên đề vô hạn không chứng minh được tiên đề vô hạn. Nếu chúng chứng minh được, chứng minh đó cũng sẽ đúng bên trong $\mathrm{HF}$, nơi tiên đề vô hạn sai, và ZFC sẽ chứng minh được một mâu thuẫn. Theo nghĩa này tiên đề vô hạn là tiên đề duy nhất đưa lý thuyết tập hợp vượt qua cái hữu hạn. Các tiên đề khác chỉ dựng các tập hữu hạn từ các tập hữu hạn.

::: check chk:zfc-hereditarily-finite
1. Hãy tính $d(6)$ và $d(9)$, và tìm mã của $\{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$.
2. Tập có mã 11 có những phần tử nào, dưới dạng mã? Mã của hợp của nó là gì?
3. Vì sao $\omega$ không thuộc $\mathrm{HF}$?
:::

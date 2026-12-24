---
title: Cặp có thứ tự như những tập hợp
source: content/F3-set-theory/02-relations-naturals/01-zrel-pairs.md
source_hash: "26e276fa"
translator: agent
reviewed_by: ""
---

Trong F1, một cặp có thứ tự $(a, b)$ là một loại đối tượng mới, được cho bởi một quy tắc (@def:sets-ordered-pair): hai cặp bằng nhau đúng khi các thành phần thứ nhất bằng nhau và các thành phần thứ hai bằng nhau. ZFC không có đối tượng nào ngoài tập hợp, nên một cặp phải là một tập. Ta cần một tập, dựng từ $a$ và $b$ bằng các tiên đề, mà từ đó ta đọc lại được $a$ và $b$, theo đúng thứ tự. Tập $\{a, b\}$ không dùng được, vì $\{a, b\} = \{b, a\}$. Nó quên mất thứ tự.

## Cặp Kuratowski

Ý tưởng là đánh dấu thành phần thứ nhất bằng cách đặt nó vào một tập riêng.

::: definition def:zrel-kuratowski-pair (Cặp Kuratowski)
Với các tập $a$ và $b$, **cặp Kuratowski** của $a$ và $b$ là tập
$$ (a, b) = \{\{a\}, \{a, b\}\} . $$
Ta gọi $a$ là *tọa độ thứ nhất* và $b$ là *tọa độ thứ hai* của nó.
:::

::: lean def:zrel-kuratowski-pair
:::

Cặp này tồn tại nhờ tiên đề cặp, dùng ba lần: một lần cho $\{a\} = \{a, a\}$, một lần cho $\{a, b\}$, và một lần cho tập gồm hai tập này. @fig:zrel-kuratowski vẽ nó thành một cây. Tọa độ thứ nhất $a$ nằm trong cả hai phần tử của cặp, còn tọa độ thứ hai $b$ chỉ nằm trong một phần tử, trừ khi $b = a$.

::: figure fig:zrel-kuratowski {fig=f3-zrel-kuratowski width=0.85}
Cặp $(a, b)$ dưới dạng một cây thuộc: các con của một nút là các phần tử của nó. Trái: với $a \ne b$ cặp có hai phần tử, $\{a\}$ và $\{a, b\}$, và $a$ nằm dưới cả hai. Phải: với $a = b$ hai phần tử là cùng một tập $\{a\}$, nên $(a, a) = \{\{a\}\}$ có một phần tử.
:::

::: example ex:zrel-small-pairs (Cặp của các tập nhỏ)
Đặt $0 = \emptyset$ và $1 = \{\emptyset\}$, như trong Mục 2.4. Khi đó
$$ (0, 0) = \{\{0\}\} = \{1\}, \qquad (0, 1) = \{\{0\}, \{0, 1\}\}, \qquad (1, 0) = \{\{1\}, \{0, 1\}\} . $$
Hai tập $(0, 1)$ và $(1, 0)$ khác nhau: tập thứ nhất có phần tử $\{0\}$, còn tập thứ hai thì không, vì $\{1\} \ne \{0\}$. Theo cách mã hóa của Mục 1.7, $\{0\}$ có mã $2^0 = 1$ và $\{0, 1\}$ có mã $2^0 + 2^1 = 3$, nên $(0, 1)$ có mã $2^1 + 2^3 = 10$.
:::

## Tính chất chính

Định nghĩa là đúng nếu nó có tính chất mà F1 đòi hỏi ở một cặp.

::: theorem thm:zrel-pair (Tính chất của cặp)
Với mọi tập $a, b, c, d$:
$$ (a, b) = (c, d) \quad \text{khi và chỉ khi} \quad a = c \text{ và } b = d . $$
:::

::: proof
Nếu $a = c$ và $b = d$ thì hai cặp được dựng từ cùng các tập, nên chúng bằng nhau. Ngược lại, giả sử $(a, b) = (c, d)$. Ta xét hai trường hợp.

Trường hợp $a = b$. Khi đó $(a, b) = \{\{a\}\}$ có một phần tử. Vậy $(c, d)$ có một phần tử, và $\{c\} = \{c, d\}$, suy ra $c = d$. Khi đó $\{\{a\}\} = \{\{c\}\}$, nên $\{a\} = \{c\}$ và $a = c$. Vậy $a = b = c = d$.

Trường hợp $a \ne b$. Khi đó $(a, b)$ có hai phần tử, nên $(c, d)$ có hai phần tử, và $c \ne d$. Phần tử $\{a\}$ của $(a, b)$ có một phần tử, nên trong $(c, d)$ nó phải là phần tử có một phần tử, tức là $\{c\}$. Vậy $\{a\} = \{c\}$ và $a = c$. Các phần tử còn lại cũng phải bằng nhau: $\{a, b\} = \{c, d\} = \{a, d\}$. Vì $b \ne a$ và $b \in \{a, d\}$, ta được $b = d$.
:::

::: lean thm:zrel-pair
:::

Vậy cặp Kuratowski thỏa @def:sets-ordered-pair, và từ đây “cặp có thứ tự” nghĩa là tập này. Một chứng minh trong F1 chỉ dùng quy tắc của cặp vẫn là một chứng minh. Tập này có những tính chất khác mà quy tắc không cho, chẳng hạn $\{a\} \in (a, b)$. Không có gì trong toán học phụ thuộc vào chúng, và một cách chọn cặp khác cũng dùng được. @exr:zrel-other-pair đưa ra một cách như vậy.

## Đọc các tọa độ

Làm sao tìm lại $a$ và $b$ từ tập $p = (a, b)$? Tọa độ thứ nhất là phần tử nằm trong mọi phần tử của $p$:
$$ \bigcap p = \{a\} \cap \{a, b\} = \{a\}, \qquad \bigcup p = \{a\} \cup \{a, b\} = \{a, b\} . $$
Vậy $a$ là phần tử duy nhất của $\bigcap p$. Tọa độ thứ hai là phần tử của $\bigcup p$ khác $a$, hoặc chính $a$ nếu $\bigcup p$ chỉ có một phần tử. Cả hai mô tả chỉ dùng $\in$ và $=$, nên “$x$ là tọa độ thứ nhất của $p$” viết được thành một công thức của Mục 1.2. Đây là điều mà tiên đề tách cần khi nó cắt các tập cặp ra từ các tập lớn hơn trong mục sau.

Cùng ý tưởng đó cho ta bộ ba có thứ tự và danh sách. Ta đặt $(a, b, c) = ((a, b), c)$, và tổng quát $(a_1, \dots, a_{n+1}) = ((a_1, \dots, a_n), a_{n+1})$. Dùng @thm:zrel-pair hai lần, ta thấy $(a, b, c) = (a', b', c')$ đúng khi $a = a'$, $b = b'$ và $c = c'$. Mục 2.3 cho một cách thứ hai để tạo danh sách: một danh sách độ dài $n$ là một hàm trên $\{0, 1, \dots, n - 1\}$.

## Cặp như những mã

Với các tập hữu hạn di truyền, phép lập cặp là một phép tính trên các mã. Nếu $a$ và $b$ có mã $a$ và $b$, thì $\{a\}$ có mã $2^a$ và $\{a, b\}$ có mã $2^a + 2^b$ khi $a \ne b$.

::: algorithm alg:zrel-pair (Cặp và các tọa độ của nó)
1. pair($a$, $b$): đặt $s = 2^a$ và $p = s \mathbin{|} 2^b$; nếu $p = s$, trả về danh sách phần tử $[s]$; ngược lại trả về $[s, p]$
2. coordinates($[s]$): $a$ = phần tử duy nhất của $s$; trả về $(a, a)$
3. coordinates($[s, p]$): $a$ = phần tử duy nhất của $s$, $b$ = phần tử duy nhất của $p$ không nằm trong $s$; trả về $(a, b)$
:::

Mã của cặp là $2^s + 2^p$, và khi $b$ gần 64 thì mã này có hơn $2^{63}$ chữ số nhị phân. Vì vậy `KPair` trong gói examples/F3/hfset trả về mã của hai phần tử của cặp, chứ không trả về mã của cặp.

```go file=examples/F3/hfset/hfset.go region=pair
s := uint64(1) << a // the code of {a}
p := s | 1<<b       // the code of {a, b}
if p == s {
    return []uint64{s} // a = b, and the pair is {{a}}
}
return []uint64{s, p} // s < p, since p has the bit of s and one more bit
```

Hàm `Coords` đọc lại các tọa độ. Nó cũng kiểm tra rằng đầu vào là một cặp: một phần tử có một phần tử, hoặc hai phần tử, một cái có một phần tử và một cái có hai, cái thứ nhất nằm trong cái thứ hai.

```go file=examples/F3/hfset/hfset.go region=coords
switch len(ms) {
case 1: // {{a}} is the pair (a, a)
    if Size(ms[0]) != 1 {
        return 0, 0, false
    }
    a = Members(ms[0])[0]
    return a, a, true
case 2: // {{a}, {a, b}} with a ≠ b
    s, p := ms[0], ms[1]
    if s > p {
        s, p = p, s
    }
    if Size(s) != 1 || Size(p) != 2 || s&p != s {
        return 0, 0, false
    }
    a = Members(s)[0]      // the first coordinate is in both members
    b = Members(p &^ s)[0] // the second coordinate is in {a, b} only
    return a, b, true
}
return 0, 0, false
```

Các phép thử của gói kiểm tra @thm:zrel-pair trên tất cả $64 \cdot 64 = 4096$ cặp tập có mã nhỏ hơn 64: 4096 danh sách phần tử đều khác nhau, và `Coords` trả về hai tọa độ của mỗi cặp.

::: check chk:zrel-pairs
1. Hãy viết $(1, 1)$ và $(0, \{1\})$ chỉ bằng dấu ngoặc nhọn, trong đó $0 = \emptyset$ và $1 = \{\emptyset\}$.
2. Chứng tỏ rằng $(a, b) = \{\{b\}, \{a, b\}\}$ chỉ khi $a = b$.
3. Tập $\{\{0\}, \{1\}\}$ có phải là một cặp không? Hãy giải thích bằng mô tả các tọa độ.
:::

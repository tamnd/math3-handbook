---
title: Bộ lọc và iđêan trên một tập
source: content/F3-set-theory/09-filters-clubs/01-club-filters.md
source_hash: "15bfd993"
translator: agent
reviewed_by: ""
---

Nhiều phát biểu trong giải tích nói rằng một điều gì đó đúng với “hầu hết” các điểm. Một dãy hội tụ tới $L$ khi các số hạng của nó gần $L$ với mọi chỉ số trừ hữu hạn chỉ số. Một bộ lọc làm chính xác chữ “hầu hết”: nó là một họ các tập được coi là lớn. Trong suốt mục này, $S$ là một tập khác rỗng.

::: definition def:club-filter (Bộ lọc)
Một **bộ lọc** trên $S$ là một họ $F \subseteq \mathcal{P}(S)$ có bốn tính chất sau.

1. $S \in F$.
2. $\emptyset \notin F$.
3. Nếu $A \in F$ và $A \subseteq B \subseteq S$ thì $B \in F$.
4. Nếu $A \in F$ và $B \in F$ thì $A \cap B \in F$.
:::

::: lean def:club-filter
:::

Hãy đọc $A \in F$ là “$A$ lớn”. Khi đó toàn bộ tập là lớn còn tập rỗng thì không, một tập chứa một tập lớn là lớn, và hai tập lớn giao nhau thành một tập lớn. Bằng quy nạp, giao của hữu hạn phần tử của $F$ thuộc $F$, nên nó khác rỗng. Một số sách bỏ tính chất 2 và gọi một bộ lọc có tính chất 2 là *thực sự*. Mathlib cũng làm vậy, như Mục 9.8 cho thấy.

::: definition def:club-principal (Bộ lọc chính)
Cho $A$ là một tập con khác rỗng của $S$. **Bộ lọc chính** của $A$ là họ $\langle A \rangle = \{B \subseteq S : A \subseteq B\}$. Một bộ lọc là *chính* nếu nó bằng $\langle A \rangle$ với một $A$ nào đó, và *không chính* nếu ngược lại.
:::

::: lean def:club-principal
:::

Họ $\langle A \rangle$ có bốn tính chất. Nó chứa $S$. Nó không chứa $\emptyset$, vì $A \ne \emptyset$. Một tập chứa một tập chứa $A$ thì chứa $A$, và nếu $B \supseteq A$ và $C \supseteq A$ thì $B \cap C \supseteq A$. Bộ lọc nhỏ nhất trên $S$ là $\langle S \rangle = \{S\}$. Nếu $A \subseteq B$ thì $\langle B \rangle \subseteq \langle A \rangle$: một tập nhỏ hơn cho một bộ lọc lớn hơn.

Trên một tập hữu hạn, mỗi bộ lọc là bộ lọc chính. Cho $F$ là một bộ lọc trên một tập hữu hạn $S$, và gọi $A$ là giao của mọi phần tử của $F$. Có hữu hạn phần tử, nên $A \in F$ theo tính chất 4, và $A$ khác rỗng. Mỗi phần tử của $F$ chứa $A$, và mỗi tập chứa $A$ thuộc $F$ theo tính chất 3. Vậy $F = \langle A \rangle$. Do đó một tập có $n$ điểm có đúng $2^n - 1$ bộ lọc, mỗi bộ lọc ứng với một tập con khác rỗng. @fig:club-filter-lattice cho thấy bảy bộ lọc trên một tập ba điểm.

::: figure fig:club-filter-lattice {fig=f3-club-filter-lattice width=0.7}
Các bộ lọc trên $S = \{a, b, c\}$. Mỗi bộ lọc là bộ lọc chính $\langle A \rangle$ của một $A \subseteq S$ khác rỗng. Một đoạn thẳng đi lên từ một bộ lọc tới một bộ lọc lớn hơn. Bộ lọc nhỏ nhất là $\langle S \rangle = \{S\}$. Ba bộ lọc ở trên cùng, được tô màu, là các siêu lọc của Mục 9.2.
:::

Các tập vô hạn có những bộ lọc không phải là bộ lọc chính.

::: definition def:club-frechet (Bộ lọc Fréchet)
Cho $S$ là một tập vô hạn. **Bộ lọc Fréchet** trên $S$ là họ các tập con có phần bù hữu hạn của $S$: các tập $A \subseteq S$ sao cho $S \setminus A$ hữu hạn.
:::

::: lean def:club-frechet
:::

Bộ lọc Fréchet là một bộ lọc. Tập $S \setminus S = \emptyset$ hữu hạn, còn $S \setminus \emptyset = S$ thì không. Nếu $A \subseteq B$ thì $S \setminus B \subseteq S \setminus A$. Và $S \setminus (A \cap B) = (S \setminus A) \cup (S \setminus B)$ là hợp của hai tập hữu hạn. Bộ lọc Fréchet không chính. Giả sử nó bằng $\langle A \rangle$. Với mỗi $x \in S$, tập $S \setminus \{x\}$ có phần bù hữu hạn, nên $A \subseteq S \setminus \{x\}$. Khi đó $A$ không có phần tử nào, điều này không thể xảy ra.

Trên $\omega$, bộ lọc Fréchet cho các giới hạn của F1 và của giải tích. Một dãy số thực $(x_n)$ hội tụ tới $L$ khi và chỉ khi, với mỗi $\varepsilon > 0$, tập $\{n : |x_n - L| < \varepsilon\}$ thuộc bộ lọc Fréchet. Đây là cụm từ “với mọi $n$ trừ hữu hạn giá trị” dưới một hình thức mới.

*Bộ lọc sinh bởi một họ.* Một họ $\mathcal{B}$ các tập con của $S$ có *tính chất giao hữu hạn* nếu mỗi giao $B_1 \cap \dots \cap B_k$ của hữu hạn phần tử của $\mathcal{B}$, với $k \ge 1$, đều khác rỗng. Khi đó các tập $C \subseteq S$ chứa một giao như thế, cùng với $S$, tạo thành một bộ lọc. Đó là *bộ lọc sinh bởi* $\mathcal{B}$. Mỗi bộ lọc chứa $\mathcal{B}$ đều chứa nó, theo tính chất 3 và 4. Chẳng hạn, họ $\{\{a, b\}, \{b, c\}\}$ trên $\{a, b, c\}$ sinh ra $\langle \{b\} \rangle$. Trên một tập không đếm được $S$, họ các tập $S \setminus \{x\}$ sinh ra bộ lọc Fréchet. Các tập có phần bù đếm được tạo thành một bộ lọc lớn hơn, vì hợp của hai tập đếm được là đếm được.

Bộ lọc gom các tập lớn. Iđêan gom các tập nhỏ.

::: definition def:club-ideal (Iđêan)
Một **iđêan** trên $S$ là một họ $I \subseteq \mathcal{P}(S)$ sao cho $\emptyset \in I$ và $S \notin I$, mỗi tập con của một phần tử của $I$ thuộc $I$, và hợp của hai phần tử của $I$ thuộc $I$.
:::

::: lean def:club-ideal
:::

Hai khái niệm này đối ngẫu nhau. Nếu $F$ là một bộ lọc trên $S$ thì $\{S \setminus A : A \in F\}$ là một iđêan, *iđêan đối ngẫu* của $F$. Bốn tính chất của một iđêan suy ra từ các tính chất của một bộ lọc nhờ luật De Morgan. Cùng ánh xạ đó biến một iđêan thành một bộ lọc, *bộ lọc đối ngẫu* của nó. Các tập con hữu hạn của một tập vô hạn tạo thành iđêan đối ngẫu với bộ lọc Fréchet. Iđêan đối ngẫu của $\langle A \rangle$ là họ các tập con của $S \setminus A$.

*Mọi bộ lọc trên một tập hữu hạn.* Một máy tính có thể tìm các bộ lọc trên một tập nhỏ bằng cách duyệt mọi họ. Ta mã hóa các tập con của $S = \{0, 1, \dots, n - 1\}$ bằng các số nhỏ hơn $2^n$: mã của $A$ có bit $x$ bật khi $x \in A$. Khi đó $A \subseteq B$ là phép thử `a&b == a`, và $A \cap B$ có mã `a&b`.

::: algorithm alg:club-filters (Các bộ lọc trên một tập hữu hạn)
1. đầu vào: một số $n \le 4$
2. với mỗi họ $F$ các tập con của $S = \{0, \dots, n - 1\}$:
3. | nếu $S \in F$ và $\emptyset \notin F$:
4. | | nếu với mọi $A \in F$ và $B \subseteq S$, $A \subseteq B$ kéo theo $B \in F$, và $B \in F$ kéo theo $A \cap B \in F$:
5. | | | xuất ra $F$
:::

Gói `examples/F3/filter` mã hóa một họ bằng một từ 64 bit, trong đó bit $a$ bật khi tập con có mã $a$ là một phần tử của họ. Dòng 3 và 4 là phép thử

```go file=examples/F3/filter/filter.go region=filter
full := uint(1)<<n - 1 // the code of the whole set S
if !f.Has(full) || f.Has(0) {
    return false
}
for a := uint(0); a <= full; a++ {
    if !f.Has(a) {
        continue
    }
    for b := uint(0); b <= full; b++ {
        if a&b == a && !f.Has(b) { // a is a subset of b
            return false
        }
        if f.Has(b) && !f.Has(a&b) { // the intersection is missing
            return false
        }
    }
}
return true
```

và phép duyệt chạy qua mọi $2^{2^n}$ họ:

```go file=examples/F3/filter/filter.go region=filters
var out []Family
m := uint(1) << n // the number of subsets of S
for f := uint64(0); f < uint64(1)<<m; f++ {
    if IsFilter(n, Family(f)) {
        out = append(out, Family(f))
    }
}
return out
```

Với $n = 0, 1, 2, 3, 4$, nó tìm được $0, 1, 3, 7$ và $15$ bộ lọc, tức là $2^n - 1$. Các phép kiểm thử kiểm tra rằng mỗi bộ lọc là bộ lọc chính của giao các phần tử của nó, như lập luận ở trên chứng minh. Với $n = 4$, phép duyệt thử $65536$ họ. Với $n = 5$ có khoảng $4.3 \times 10^9$ họ, và lập luận ở trên nhanh hơn mọi phép duyệt.

::: check chk:club-filters
1. Họ nào sau đây các tập con của $\omega$ là bộ lọc? (a) Các tập chứa $0$ và $1$. (b) Các tập vô hạn. (c) Các tập chứa mỗi số chẵn. (d) Các tập chứa mọi số chẵn trừ hữu hạn số.
2. Hãy viết ra bộ lọc trên $\{a, b, c\}$ sinh bởi $\{\{a, b\}, \{b, c\}\}$, dưới dạng một danh sách các tập.
3. Bộ lọc đối ngẫu của iđêan các tập con đếm được của $\omega_1$ là gì?
:::

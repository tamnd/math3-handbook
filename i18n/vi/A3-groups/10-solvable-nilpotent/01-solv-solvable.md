---
title: Nhóm giải được
source: content/A3-groups/10-solvable-nilpotent/01-solv-solvable.md
source_hash: "48883412"
translator: agent
reviewed_by: ""
---

Nhóm $S_4$ không abel, nhưng nó tách được thành các lớp abel. Nhóm con hoán tử của nó là $A_4$ (@sec:hom-abelianization), và nhóm thương $S_4/A_4$ có cấp 2. Nhóm con hoán tử của $A_4$ là nhóm Klein $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$, và $A_4/V$ có cấp 3. Nhóm $V$ là abel, nên nhóm con hoán tử của nó là $\{e\}$. Điều này cho chuỗi
$$ S_4 \supseteq A_4 \supseteq V \supseteq \{e\} $$
với các cấp $24, 12, 4, 1$, và mỗi nhóm thương $\mathbb{Z}/2$, $\mathbb{Z}/3$, $V$ là abel. Nhóm $S_5$ hành xử khác. Nhóm con hoán tử của nó là $A_5$, và nhóm con hoán tử của $A_5$ lại là $A_5$, nên chuỗi dừng lại ở một nhóm cấp 60. Mục này đặt tên cho các chuỗi đó và tìm xem những nhóm nào có chúng.

## Dãy có các nhân tử abel

::: definition def:solv-solvable (Nhóm giải được)
Một nhóm $G$ là **giải được** khi nó có một dãy á chuẩn tắc
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\} $$
mà các nhân tử $G_i/G_{i+1}$ của nó đều abel.
:::

::: lean def:solv-solvable
:::

Mọi nhóm abel đều giải được, với dãy $G \supseteq \{e\}$. Nhóm $S_3$ giải được, với dãy $S_3 \supseteq A_3 \supseteq \{e\}$ và các nhân tử $\mathbb{Z}/2$ và $\mathbb{Z}/3$. Nhóm nhị diện $D_n$ giải được với mọi $n$: các phép quay $\langle r \rangle$ tạo thành một nhóm con chỉ số 2, nhóm con này chuẩn tắc (@prop:hom-index-two), và
$$ D_n \supseteq \langle r \rangle \supseteq \{e\} $$
có các nhân tử $\mathbb{Z}/2$ và $\langle r \rangle \cong \mathbb{Z}/n$. Một nhóm cấp $p^n$ với $p$ nguyên tố là giải được, vì dãy của @prop:jh-p-group-series có các nhân tử $\mathbb{Z}/p$.

Để kiểm tra một nhóm có giải được không, bạn không cần duyệt qua mọi dãy của nó. Chỉ cần xét một dãy.

::: definition def:solv-derived-series (Dãy dẫn xuất)
Cho $G$ là một nhóm. Đặt $G^{(0)} = G$ và $G^{(i+1)} = (G^{(i)})'$, nhóm con hoán tử của $G^{(i)}$ (@def:hom-commutator-subgroup). Chuỗi
$$ G = G^{(0)} \supseteq G^{(1)} \supseteq G^{(2)} \supseteq \dots $$
là **dãy dẫn xuất** của $G$.
:::

::: lean def:solv-derived-series
:::

Vậy $G^{(1)} = G'$, và $G^{(2)} = G''$. Với $S_4$, dãy dẫn xuất là $S_4 \supseteq A_4 \supseteq V \supseteq \{e\}$, như trong @fig:solv-derived-s4. Mỗi số hạng của dãy dẫn xuất chuẩn tắc trong $G$, chứ không chỉ trong số hạng đứng trước nó.

::: figure fig:solv-derived-s4 {fig=a3-solv-derived-s4 width=0.85}
Dãy dẫn xuất của $S_4$. Các cột có chiều cao $24, 12, 4, 1$ của $S_4$, $A_4$, $V$ và $\{e\}$, và mỗi mũi tên mang nhóm thương abel của một số hạng theo số hạng kế tiếp.
:::

::: lemma lem:solv-derived-normal (Dãy dẫn xuất là chuẩn tắc)
Cho $G$ là một nhóm, và cho $\varphi$ là một tự đẳng cấu của $G$. Khi đó $\varphi(G^{(i)}) = G^{(i)}$ với mọi $i$. Nói riêng, mỗi $G^{(i)}$ là một nhóm con chuẩn tắc của $G$.
:::

::: proof
Một đồng cấu biến một hoán tử thành một hoán tử: $\varphi([a, b]) = \varphi(a)\varphi(b)\varphi(a)^{-1}\varphi(b)^{-1} = [\varphi(a), \varphi(b)]$. Ta chứng minh $\varphi(G^{(i)}) \subseteq G^{(i)}$ bằng quy nạp theo $i$. Với $i = 0$ không có gì phải chứng minh. Nếu $\varphi(G^{(i)}) \subseteq G^{(i)}$, thì $\varphi$ biến mỗi hoán tử $[a, b]$ với $a, b \in G^{(i)}$ thành một hoán tử của hai phần tử của $G^{(i)}$. Các hoán tử này sinh ra $G^{(i+1)}$, nên $\varphi(G^{(i+1)}) \subseteq G^{(i+1)}$. Điều tương tự đúng cho $\varphi^{-1}$, và điều đó cho $G^{(i)} \subseteq \varphi(G^{(i)})$. Với $g \in G$, phép liên hợp $x \mapsto gxg^{-1}$ là một tự đẳng cấu, nên $gG^{(i)}g^{-1} = G^{(i)}$.
:::

::: lean lem:solv-derived-normal
:::

::: proposition prop:solv-derived-criterion (Dãy dẫn xuất quyết định)
Một nhóm $G$ giải được khi và chỉ khi $G^{(n)} = \{e\}$ với một $n$ nào đó. Chính xác hơn, nếu $G = G_0 \supseteq \dots \supseteq G_n = \{e\}$ là một dãy á chuẩn tắc có các nhân tử abel, thì $G^{(i)} \subseteq G_i$ với mọi $i$.
:::

::: proof
Giả sử $G^{(n)} = \{e\}$. Theo @prop:hom-abelianization, $G^{(i+1)}$ chuẩn tắc trong $G^{(i)}$ và nhóm thương $G^{(i)}/G^{(i+1)}$ là abel. Vậy dãy dẫn xuất là một dãy á chuẩn tắc có các nhân tử abel, và $G$ giải được.

Ngược lại, cho $G_0 \supseteq \dots \supseteq G_n$ là một dãy á chuẩn tắc có các nhân tử abel. Ta chứng minh $G^{(i)} \subseteq G_i$ bằng quy nạp theo $i$. Với $i = 0$ cả hai vế đều là $G$. Giả sử $G^{(i)} \subseteq G_i$. Khi đó mọi hoán tử của hai phần tử của $G^{(i)}$ là một hoán tử của hai phần tử của $G_i$, nên $G^{(i+1)} \subseteq G_i'$. Nhóm thương $G_i/G_{i+1}$ là abel, nên @prop:hom-abelianization cho $G_i' \subseteq G_{i+1}$. Do đó $G^{(i+1)} \subseteq G_{i+1}$. Với $i = n$ điều này cho $G^{(n)} \subseteq \{e\}$.
:::

::: lean prop:solv-derived-criterion
:::

Dãy dẫn xuất là đường đi xuống nhanh nhất: không có dãy nào có các nhân tử abel đạt tới $\{e\}$ sau ít bước hơn. Số bước mà nó cần là độ dài dẫn xuất của $G$. Nhóm $S_4$ có độ dài dẫn xuất 3, một nhóm abel khác $\{e\}$ có độ dài dẫn xuất 1, và $S_3$ và $D_n$ có độ dài dẫn xuất 2 khi chúng không abel.

Với một nhóm hữu hạn, tính giải được cũng có thể đọc ra từ các nhân tử hợp thành của Chương 9.

::: proposition prop:solv-composition (Nhóm giải được và các nhân tử hợp thành)
Một nhóm hữu hạn $G$ giải được khi và chỉ khi mọi nhân tử hợp thành của nó đều là nhóm cyclic cấp nguyên tố.
:::

::: proof
Nếu mọi nhân tử hợp thành đều có cấp nguyên tố, thì một dãy hợp thành là một dãy á chuẩn tắc có các nhân tử abel. Ngược lại, cho $G$ giải được, và lấy một dãy á chuẩn tắc có các nhân tử abel. Mỗi nhân tử $G_i/G_{i+1}$ là một nhóm abel hữu hạn, và nó có một dãy hợp thành. Theo định lý tương ứng (@thm:hom-correspondence), các số hạng của dãy đó là $H/G_{i+1}$ với các nhóm con $H$ thỏa $G_{i+1} \subseteq H \subseteq G_i$. Theo định lý đẳng cấu thứ ba (@thm:hom-third-isomorphism), các nhóm con $H$ này lấp đầy bước từ $G_i$ đến $G_{i+1}$ bằng các nhân tử đơn và abel. Một nhóm đơn abel là nhóm cyclic cấp nguyên tố (@sec:alt-simplicity). Làm như vậy với mỗi $i$ cho một dãy hợp thành của $G$ mà mọi nhân tử đều có cấp nguyên tố. Theo định lý Jordan-Hölder (@thm:jh-jordan-holder), mọi dãy hợp thành của $G$ có cùng các nhân tử.
:::

## Các nhóm đối xứng

Các nhóm $S_1$ và $S_2$ là abel, và $S_3$ và $S_4$ giải được nhờ các dãy ở trên. Từ $n = 5$ trở đi, dãy dẫn xuất của $S_n$ dừng lại ở $A_n$, như @fig:solv-s5-stuck cho thấy với $n = 5$.

::: theorem thm:solv-sn (Các nhóm đối xứng giải được)
Nhóm đối xứng $S_n$ giải được khi và chỉ khi $n \leq 4$. Với $n \geq 5$, $S_n' = A_n$ và $A_n' = A_n$.
:::

::: proof
Với $n \leq 4$ ta đã tìm được ở trên một dãy có các nhân tử abel. Cho $n \geq 5$. Nhóm thương $S_n/A_n$ có cấp 2, nên nó là abel, và $S_n' \subseteq A_n$ theo @prop:hom-abelianization. Nhóm con $S_n'$ chuẩn tắc trong $S_n$, và nó không là $\{e\}$, vì $S_n$ không abel. Theo @cor:alt-normal-sn, $S_n' = A_n$. Tiếp theo, $A_n'$ là một nhóm con chuẩn tắc của $A_n$, và $A_n$ là đơn (@thm:alt-an-simple). Vậy $A_n' = \{e\}$ hoặc $A_n' = A_n$. Trường hợp đầu sẽ làm $A_n$ abel, nhưng $(1\ 2\ 3)$ và $(1\ 2\ 4)$ không giao hoán. Vậy $A_n' = A_n$. Khi đó $S_n^{(i)} = A_n \neq \{e\}$ với mọi $i \geq 1$, và $S_n$ không giải được theo @prop:solv-derived-criterion.
:::

::: lean thm:solv-sn
:::

::: figure fig:solv-s5-stuck {fig=a3-solv-s5-stuck width=0.85}
Dãy dẫn xuất của $S_5$. Bước đầu tiên đi từ 120 xuống 60 với nhóm thương $\mathbb{Z}/2$. Sau đó nhóm con hoán tử của $A_5$ lại là $A_5$, và dãy không bao giờ đạt tới $\{e\}$.
:::

## Tính dãy dẫn xuất

Với một nhóm các hoán vị cho bởi các phần tử sinh, ta tính dãy dẫn xuất mà không liệt kê các phần tử. Hai sự kiện làm điều này khả thi. Cho $G = \langle S \rangle$.

1. Nhóm con hoán tử $G'$ là nhóm con chuẩn tắc nhỏ nhất của $G$ chứa các hoán tử $[s, t]$ với $s, t \in S$. Gọi nó là $N$. Khi đó $N \subseteq G'$, vì $G'$ chuẩn tắc và chứa các hoán tử này. Trong $G/N$ ảnh của các phần tử sinh giao hoán với nhau từng đôi một, nên $G/N$ là abel, và $G' \subseteq N$ theo @prop:hom-abelianization.
2. Một nhóm con $H = \langle T \rangle$ chuẩn tắc trong $G$ khi $s t s^{-1} \in H$ với mọi $s \in S$ và $t \in T$. Khi đó $sHs^{-1} \subseteq H$ với mỗi phần tử sinh $s$. Trong một nhóm hữu hạn, $s^{-1}$ là một lũy thừa của $s$, nên điều tương tự đúng với $s^{-1}$, và do đó với mọi phần tử của $G$.

::: algorithm alg:solv-derived-series (Dãy dẫn xuất)
Đầu vào: một tập $S$ các hoán vị sinh ra một nhóm $G$. Đầu ra: cấp của các số hạng của dãy dẫn xuất của $G$.

1. Đặt $T$ bằng tập các hoán tử $[s, t]$ với $s, t \in S$, bỏ đi phần tử đơn vị. Đặt $H = \langle T \rangle$.
2. Với mỗi $t \in T$ và $s \in S$, kiểm tra xem $s t s^{-1} \in H$ hay không. Nếu không, thêm $s t s^{-1}$ vào $T$ và mở rộng $H$. Lặp lại cho đến khi mọi phép kiểm tra đều qua. Khi đó $H = G'$.
3. Ghi lại $|H|$. Nếu $|H| = 1$, dừng: $G$ giải được. Nếu $|H| = |G|$, dừng: $G' = G$, và $G$ không giải được. Nếu không, thay $S$ bằng $T$ và $G$ bằng $H$, rồi quay lại bước 1.
:::

Các phép kiểm tra và các cấp đến từ một chuỗi ổn định hóa dựng bằng thuật toán Schreier-Sims (@alg:alt-schreier-sims). Gói `solvable` tính bao đóng chuẩn tắc của bước 2 như sau.

```go file=examples/A3/solvable/solvable.go region=closure
var gens []perm.Perm
for _, x := range s {
    if !isIdentity(x) {
        gens = append(gens, x)
    }
}
h := New(g.N, gens)
for i := 0; i < len(h.Gens); i++ {
    for _, y := range g.Gens {
        c := perm.Mul(perm.Mul(y, h.Gens[i]), y.Inv())
        if !h.Chain.Contains(c) {
            h = New(g.N, append(h.Gens, c))
        }
    }
}
return h
```

Vòng lặp chạy qua các phần tử sinh của $H$ trong khi các phần tử sinh mới được thêm vào cuối danh sách, nên nó chỉ dừng khi $H$ đóng với phép liên hợp bởi mọi phần tử sinh của $G$. Dãy dẫn xuất lặp lại bước này.

```go file=examples/A3/solvable/solvable.go region=derived
orders := []*big.Int{g.Order()}
for {
    h := Derived(g)
    if h.Order().Cmp(g.Order()) == 0 {
        return orders // G' = G: the series is stuck
    }
    orders = append(orders, h.Order())
    if h.Order().Cmp(big.NewInt(1)) == 0 {
        return orders // G is solvable
    }
    g = h
}
```

Các phép thử trong `examples/A3/solvable/` cho các cấp sau đây. Nhóm khối Rubik là nhóm của khối Rubik ở @sec:alt-puzzles, sinh bởi sáu phép xoay các mặt.

| Nhóm | Cấp của các số hạng của dãy dẫn xuất |
|---|---|
| $S_4$ | $24, 12, 4, 1$ |
| $S_5$ | $120, 60$, rồi $A_5' = A_5$ |
| $S_6$ | $720, 360$, rồi $A_6' = A_6$ |
| $D_4$, $Q_8$ | $8, 2, 1$ |
| $D_6$ | $12, 3, 1$ |
| $D_8$ | $16, 4, 1$ |
| Nhóm Heisenberg modulo 3 | $27, 3, 1$ |
| nhóm khối Rubik | $43\,252\,003\,274\,489\,856\,000$, $21\,626\,001\,637\,244\,928\,000$, rồi $G'' = G'$ |

Nhóm con hoán tử của nhóm khối Rubik có chỉ số 2, và nó là nhóm con hoán tử của chính nó. Vậy nhóm khối Rubik không giải được. Chỉ số 2 có một lý do mà bạn có thể thấy trên khối Rubik. Một phép xoay một phần tư vòng di chuyển bốn khối góc theo một chu trình độ dài 4, nên dấu của hoán vị của tám khối góc là một đồng cấu từ nhóm khối Rubik lên $\{\pm 1\}$. Hạt nhân của nó có chỉ số 2 và chứa $G'$ theo @prop:hom-abelianization, nên hạt nhân chính là $G'$.

::: check chk:solv-solvable
1. Hãy viết ra dãy dẫn xuất của $D_4$ và của $\mathbb{Z}/2 \times S_3$.
2. $A_4 \times \mathbb{Z}/5$ có giải được không? $A_5 \times \mathbb{Z}/2$ thì sao?
3. Vì sao mỗi số hạng của một dãy có các nhân tử abel chứa số hạng tương ứng của dãy dẫn xuất?
:::

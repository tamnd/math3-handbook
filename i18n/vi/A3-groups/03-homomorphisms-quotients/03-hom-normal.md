---
title: Nhóm con chuẩn tắc
source: content/A3-groups/03-homomorphisms-quotients/03-hom-normal.md
source_hash: "a2cb96e8"
translator: agent
reviewed_by: ""
---

Trong @sec:cos-cosets, các lớp kề trái và lớp kề phải của $\langle (1\ 2) \rangle$ trong $S_3$ khác nhau (@fig:cos-left-right). Với các phép quay $A_3 = \langle (1\ 2\ 3) \rangle$ thì chúng trùng nhau: cả hai phân hoạch đều là $A_3$ và tập gồm ba chuyển vị. Các nhóm con có lớp kề trái và lớp kề phải trùng nhau là những nhóm con mà ta có thể chia cho, như @sec:hom-quotients cho thấy.

## Định nghĩa và các phép kiểm tra

::: definition def:hom-normal (Nhóm con chuẩn tắc)
Một nhóm con $N$ của một nhóm $G$ là một **nhóm con chuẩn tắc** khi $gNg^{-1} = N$ với mọi $g$ thuộc $G$, trong đó $gNg^{-1} = \{gng^{-1} : n \in N\}$. Ta viết $N \trianglelefteq G$.
:::

::: lean def:hom-normal
:::

::: proposition prop:hom-normal-test (Các phép kiểm tra tính chuẩn tắc)
Với một nhóm con $N$ của $G$, các điều sau là tương đương:

1. $gng^{-1} \in N$ với mọi $g \in G$ và $n \in N$;
2. $gNg^{-1} = N$ với mọi $g \in G$, tức là $N$ chuẩn tắc;
3. $gN = Ng$ với mọi $g \in G$;
4. mọi lớp kề trái của $N$ là một lớp kề phải của $N$.
:::

::: proof
($1 \Rightarrow 2$) Phần 1 cho $gNg^{-1} \subseteq N$ với mọi $g$. Áp dụng cho $g^{-1}$, nó cho $g^{-1}Ng \subseteq N$, và liên hợp bởi $g$ cho $N \subseteq gNg^{-1}$.

($2 \Rightarrow 3$) Nhân bên phải $gNg^{-1} = N$ với $g$: mỗi phần tử $gn$ của $gN$ bằng $(gng^{-1})g$, phần tử này nằm trong $Ng$, và tương tự $Ng \subseteq gN$.

($3 \Rightarrow 4$) Lớp kề trái $gN$ là lớp kề phải $Ng$.

($4 \Rightarrow 1$) Giả sử $gN = Ng'$ với một $g'$ nào đó. Lớp kề $gN$ chứa $g$, và lớp kề phải $Ng$ cũng vậy. Các lớp kề phải lập thành một phân hoạch, nên $Ng' = Ng$, và $gN = Ng$. Khi đó với $n$ thuộc $N$, $gn = n'g$ với một $n'$ nào đó thuộc $N$, và $gng^{-1} = n' \in N$.
:::

::: lean prop:hom-normal-test
:::

Phép kiểm tra 1 là phép nên dùng trong thực hành. Nó nói rằng $N$ đóng với phép liên hợp bởi toàn bộ $G$: một nhóm con chuẩn tắc là hợp của các lớp liên hợp trọn vẹn. Trong @fig:hom-conjugation, phép phản xạ $s$ của lục giác có liên hợp $r^2 s$, nên $\langle s \rangle$ không chuẩn tắc trong $D_6$.

::: proposition prop:hom-kernel-normal (Hạt nhân là chuẩn tắc)
Hạt nhân của một đồng cấu $\varphi : G \to H$ là một nhóm con chuẩn tắc của $G$.
:::

::: proof
Nếu $\varphi(n) = e$ thì $\varphi(gng^{-1}) = \varphi(g)\,e\,\varphi(g)^{-1} = e$.
:::

::: lean prop:hom-kernel-normal
:::

::: proposition prop:hom-index-two (Chỉ số hai)
Một nhóm con $N$ có chỉ số 2 trong $G$ là chuẩn tắc.
:::

::: proof
Có hai lớp kề trái, $N$ và phần bù $G \setminus N$ của nó, và tương tự có hai lớp kề phải, $N$ và $G \setminus N$. Vậy với $g$ thuộc $N$, $gN = N = Ng$, và với $g$ không thuộc $N$, $gN = G \setminus N = Ng$. Phép kiểm tra 3 của @prop:hom-normal-test được thỏa mãn.
:::

::: lean prop:hom-index-two
:::

::: example ex:hom-normal-examples (Các nhóm con chuẩn tắc)
1. Mọi nhóm con của một nhóm abel đều chuẩn tắc, vì $gng^{-1} = n$. Các nhóm con $\{e\}$ và $G$ của một nhóm bất kỳ đều chuẩn tắc.
2. Tâm $Z(G)$ là chuẩn tắc, vì $gzg^{-1} = z$ với $z$ thuộc nó.
3. $\mathrm{SL}_n(\mathbb{R})$ chuẩn tắc trong $\mathrm{GL}_n(\mathbb{R})$, và $A_n$ chuẩn tắc trong $S_n$, vì chúng là hạt nhân của $\det$ và $\operatorname{sgn}$.
4. Các phép quay $\langle r \rangle$ có chỉ số 2 trong $D_n$, nên chúng lập thành một nhóm con chuẩn tắc.
5. $\langle (1\ 2) \rangle$ không chuẩn tắc trong $S_3$: liên hợp $(1\ 3)(1\ 2)(1\ 3)^{-1} = (3\ 2)$ của nó không nằm trong nó.
6. Trong $S_4$, nhóm con $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ là chuẩn tắc. Theo @ex:hom-conjugate-permutations, một liên hợp của một tích hai chuyển vị rời nhau lại là một tích như vậy, và $V$ chứa cả ba tích đó.
:::

## Tính chuẩn tắc không có tính bắc cầu

::: pitfall pit:hom-normal-not-transitive (Một nhóm con chuẩn tắc của một nhóm con chuẩn tắc)
Nếu $K \trianglelefteq N$ và $N \trianglelefteq G$ thì $K$ không nhất thiết chuẩn tắc trong $G$. Trong $D_4$, cho $N = \{e, r^2, s, r^2 s\}$ và $K = \langle s \rangle = \{e, s\}$. Khi đó $N$ có chỉ số 2 trong $D_4$ và $K$ có chỉ số 2 trong $N$, nên cả hai đều chuẩn tắc theo @prop:hom-index-two. Nhưng $rsr^{-1} = r^2 s$ không nằm trong $K$, nên $K$ không chuẩn tắc trong $D_4$.
:::

## Một phép kiểm tra bằng các phần tử sinh

Để kiểm tra tính chuẩn tắc của một nhóm con bằng phần 1 của @prop:hom-normal-test, ta không cần thử mọi $g$ và mọi $n$.

::: algorithm alg:hom-normal-test (Kiểm tra tính chuẩn tắc)
Đầu vào: một nhóm hữu hạn $G$ với các phần tử sinh $g_1, \dots, g_k$, và một nhóm con $N$ với các phần tử sinh $n_1, \dots, n_l$. Đầu ra: $N$ có chuẩn tắc trong $G$ hay không.

1. Với mỗi $i$ từ 1 tới $k$ và mỗi $j$ từ 1 tới $l$:
2. | nếu $g_i n_j g_i^{-1}$ không nằm trong $N$, trả về “không chuẩn tắc”.
3. Trả về “chuẩn tắc”.
:::

Phép kiểm tra này đúng. Nếu mọi $g_i n_j g_i^{-1}$ nằm trong $N$ thì đồng cấu $c_{g_i}$ đưa một tập sinh của $N$ vào $N$. Vậy nó đưa mọi từ theo các phần tử đó vào $N$, và $g_i N g_i^{-1} \subseteq N$. Vì $c_{gh} = c_g c_h$, tập các $g$ với $gNg^{-1} \subseteq N$ đóng với phép nhân. Trong một nhóm hữu hạn, nghịch đảo của $g$ là một lũy thừa của $g$, nên tập này chứa $\langle g_1, \dots, g_k \rangle = G$. Gói `quotient` chạy vòng lặp trên một bảng Cayley, trong đó `t[a][b]` là tích $ab$:

```go file=examples/A3/quotient/quotient.go region=normal
for _, g := range gGens {
    for _, x := range nGens {
        y := t[t[g][x]][inv[g]] // g x g^(-1)
        if !slices.Contains(n, y) {
            return false
        }
    }
}
```

Các phép thử của gói so sánh phép kiểm tra này với phép kiểm tra đầy đủ trên mọi $g$ và $n$, trên mọi nhóm con của bốn nhóm. Trong 6 nhóm con của $S_3$, có 3 nhóm con chuẩn tắc. Trong 10 nhóm con của $D_4$, có 6 nhóm con chuẩn tắc; trong 10 nhóm con của $A_4$ có 3, và trong 30 nhóm con của $S_4$ có 4: $\{e\}$, $V$, $A_4$ và $S_4$.

::: check chk:hom-normal
1. $\langle r^2 \rangle$ có chuẩn tắc trong $D_4$ không? $\langle s \rangle$ thì sao?
2. Hãy chứng minh rằng $\{1, -1, i, -i\}$ chuẩn tắc trong $Q_8$.
3. Cho $N \le G$ và giả sử $N$ là nhóm con duy nhất có cấp của nó. Tại sao $N$ chuẩn tắc?
:::

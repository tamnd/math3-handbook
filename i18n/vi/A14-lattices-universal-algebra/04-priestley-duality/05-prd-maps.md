---
title: "Ánh xạ"
source: content/A14-lattices-universal-algebra/04-priestley-duality/05-prd-maps.md
source_hash: "8d1183a4"
translator: agent
reviewed_by: ""
---

Cho $h \colon L \to M$ là một đồng cấu bị chặn giữa các dàn phân phối bị chặn. Với $G \in X(M)$, đặt
$$ h^*(G) = h^{-1}(G) = \{a \in L : h(a) \in G\} . $$ {#eq:prd-dual-map}
Khi đó $\chi_{h^*(G)} = \chi_G \circ h$ là một đồng cấu bị chặn $L \to \mathbf{2}$. Vậy $h^*(G)$ là một lọc nguyên tố của $L$, và $h^*$ là một ánh xạ từ $X(M)$ vào $X(L)$. Bước này dùng phần tử nhỏ nhất và phần tử lớn nhất, như @sec:prd-dual-space đã cho thấy.

::: example ex:prd-maps-example (Một đồng cấu và ánh xạ đối ngẫu của nó)
Cho $h \colon \mathbf{3} \to \mathbf{2} \times \mathbf{2}$ là ánh xạ $0 \mapsto 0$, $a \mapsto b$ và $1 \mapsto 1$. Một ánh xạ từ một xích mà bảo toàn thứ tự thì bảo toàn các giao và các hội, vì đó là phần tử nhỏ hơn và phần tử lớn hơn. Vậy $h$ là một đồng cấu bị chặn. Ánh xạ đối ngẫu của nó cho
$$ h^*(\mathord{\uparrow} b) = \{a, 1\} = \mathord{\uparrow} a , \quad h^*(\mathord{\uparrow} c) = \{1\} = \mathord{\uparrow} 1 . $$
Vậy $h^*$ là một song ánh từ hai điểm không so sánh được lên xích $\mathord{\uparrow} 1 \subseteq \mathord{\uparrow} a$. Nó bảo toàn thứ tự, nhưng nó không phải là một phép nhúng thứ tự. Ở đây $h$ là đơn ánh và không phải là toàn ánh, và @fig:prd-maps vẽ cặp ánh xạ này.
:::

::: figure fig:prd-maps {fig=a14-prd-maps width=0.85}
Phía trên: đồng cấu $h$ từ $\mathbf{3}$ đến $\mathbf{2} \times \mathbf{2}$ với $a \mapsto b$. Phía dưới: ánh xạ đối ngẫu $h^*$ của nó, theo chiều ngược lại. Nó biến hai điểm $\mathord{\uparrow} b$ và $\mathord{\uparrow} c$ thành các điểm $\mathord{\uparrow} a$ và $\mathord{\uparrow} 1$ của một xích.
:::

::: theorem thm:prd-maps (Đồng cấu và ánh xạ) {lean="none: Mathlib has BddDistLat and ContinuousOrderHom, documented as Priestley homomorphisms, at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $L$, $M$ và $N$ là các dàn phân phối bị chặn.

1. Với mỗi đồng cấu bị chặn $h \colon L \to M$, ánh xạ $h^*$ của @eq:prd-dual-map là một ánh xạ liên tục $X(M) \to X(L)$ bảo toàn thứ tự. Với mỗi $a \in L$, $(h^*)^{-1}(\widehat{a}) = \widehat{h(a)}$.
2. Mỗi ánh xạ liên tục $f \colon X(M) \to X(L)$ bảo toàn thứ tự đều bằng $h^*$ với một đồng cấu bị chặn $h \colon L \to M$, và chỉ có đúng một đồng cấu như thế.
3. Với các đồng cấu bị chặn $h \colon L \to M$ và $g \colon M \to N$, $(g \circ h)^* = h^* \circ g^*$. Ánh xạ đồng nhất của $L$ cho ánh xạ đồng nhất của $X(L)$.
4. Một đồng cấu bị chặn $h$ là đơn ánh khi và chỉ khi $h^*$ là toàn ánh. Nếu $h$ là toàn ánh, thì $h^*$ là một phép nhúng thứ tự và là một phép đồng phôi từ $X(M)$ lên một không gian con đóng của $X(L)$.
:::

::: proof
(1) Nếu $G \subseteq G'$, thì $h^{-1}(G) \subseteq h^{-1}(G')$. Với $a \in L$, ta có $a \in h^*(G)$ khi và chỉ khi $G \in \widehat{h(a)}$. Điều này chứng minh đẳng thức, và các phần bù của hai tập tương ứng với nhau theo cùng cách đó. Các tập này mở, nên $h^*$ liên tục theo @prop:tmap-subbasis-test.

(2) Cho $a \in L$. Tập $f^{-1}(\widehat{a})$ vừa mở vừa đóng, vì nó là ảnh ngược của một tập vừa mở vừa đóng. Nó là một tập trên, vì $f$ bảo toàn thứ tự. Theo @thm:prd-recover (1), nó bằng $\widehat{c}$ với một $c \in M$, và chỉ có đúng một phần tử như thế; đặt $h(a) = c$. Ảnh ngược bảo toàn $\cap$, $\cup$, $\varnothing$ và toàn bộ không gian. Dùng @thm:prd-recover (1) ở cả hai phía, chẳng hạn
$$ \widehat{h(a \wedge b)} = f^{-1}(\widehat{a} \cap \widehat{b}) = \widehat{h(a)} \cap \widehat{h(b)} = \widehat{h(a) \wedge h(b)} . $$
Vậy $h(a \wedge b) = h(a) \wedge h(b)$, và tương tự $h$ bảo toàn các hội, phần tử nhỏ nhất và phần tử lớn nhất. Với $G \in X(M)$, $a \in h^*(G)$ khi và chỉ khi $G \in \widehat{h(a)} = f^{-1}(\widehat{a})$, tức là khi và chỉ khi $a \in f(G)$. Vậy $h^* = f$. Nếu cũng có $k^* = f$, thì $\widehat{k(a)} = f^{-1}(\widehat{a}) = \widehat{h(a)}$ theo (1), nên $k = h$.

(3) Ta có $(g \circ h)^{-1}(H) = h^{-1}(g^{-1}(H))$ với mỗi $H \in X(N)$.

(4) Cho $h$ là đơn ánh, và cho $F \in X(L)$. Gọi $F'$ là tập các $b \in M$ sao cho $b \ge h(a)$ với ít nhất một $a \in F$. Nó là một lọc, vì $h(a) \wedge h(a') = h(a \wedge a')$. Gọi $I$ là tập các $b$ sao cho $b \le h(c)$ với ít nhất một $c \notin F$. Nó là một iđêan, vì $L \setminus F$ là một iđêan (@lem:mdi-prime-complement). Giả sử $h(a) \le b \le h(c)$ với $a \in F$ và $c \notin F$. Khi đó $h(a \wedge c) = h(a)$, nên $a \wedge c = a$ theo tính đơn ánh. Điều này cho $a \le c$ và $c \in F$, vô lý. Vậy $F' \cap I = \varnothing$. Theo @thm:mdi-prime-ideal và @lem:mdi-prime-complement, có một lọc nguyên tố $G \supseteq F'$ rời nhau với $I$. Nó chứa $h(F)$ và rời nhau với $h(L \setminus F)$, nên $h^*(G) = F$.

Ngược lại, cho $h^*$ là toàn ánh, và cho $a \ne b$. Theo @thm:prd-recover (1), có một $F$ nằm trong đúng một trong hai tập $\widehat{a}$ và $\widehat{b}$, chẳng hạn trong $\widehat{a}$. Viết $F = h^*(G)$. Khi đó $h(a) \in G$ và $h(b) \notin G$, nên $h(a) \ne h(b)$.

Cho $h$ là toàn ánh, và cho $h^*(G) \subseteq h^*(G')$. Với $b \in G$, chọn $a$ với $h(a) = b$. Khi đó $a \in h^*(G) \subseteq h^*(G')$, nên $b \in G'$. Vậy $G \subseteq G'$, và $h^*$ là một phép nhúng thứ tự, nói riêng là đơn ánh. Không gian $X(M)$ compact và $X(L)$ là Hausdorff, nên $h^*$ là một ánh xạ đóng theo @thm:tcpt-homeomorphism. Ảnh của nó là đóng, và $h^*$ là một phép đồng phôi lên ảnh đó.
:::

@thm:prd-recover và @thm:prd-maps cùng nhau tạo thành **đối ngẫu Priestley**. Các dàn phân phối bị chặn cùng với các đồng cấu bị chặn tương ứng với các không gian Priestley cùng với các ánh xạ liên tục bảo toàn thứ tự, và mọi mũi tên đều đổi chiều. @exr:prd-onto chứng minh điều ngược lại của khẳng định cuối cùng trong (4).

::: example ex:prd-maps-onto (Một đồng cấu toàn ánh)
Cho $g \colon \mathbf{3} \to \mathbf{2}$ là ánh xạ $0 \mapsto 0$ và $a, 1 \mapsto 1$. Nó bảo toàn thứ tự, nên nó là một đồng cấu bị chặn, và nó là toàn ánh. Lọc nguyên tố duy nhất của $\mathbf{2}$ là $\{1\}$, và $g^*(\{1\}) = \{a, 1\} = \mathord{\uparrow} a$. Vậy $g^*$ biến điểm duy nhất của $X(\mathbf{2})$ thành điểm $\mathord{\uparrow} a$ của xích $X(\mathbf{3})$. Nó là một phép nhúng thứ tự, và nó không phải là toàn ánh, vì $g$ không phải là đơn ánh.

Điều tương tự xảy ra với xích $C$ của @ex:prd-omega-dual. Cho $k \colon C \to \mathbf{3}$ là ánh xạ có $0 \mapsto 0$, biến mỗi số $n \ge 1$ thành $a$, và có $\omega \mapsto 1$. Nó bảo toàn thứ tự và là toàn ánh. Khi đó $k^*(\mathord{\uparrow} a) = \mathord{\uparrow} 1$ và $k^*(\mathord{\uparrow} 1) = \mathord{\uparrow} \omega$. Ảnh là tập đóng gồm điểm đầu tiên và giới hạn của dãy.
:::

Gói `examples/A14/priestley` tính các ánh xạ đối ngẫu của các dàn hữu hạn. Nó lưu một lọc nguyên tố dưới dạng một tập bit, và lưu $h$ dưới dạng danh sách các giá trị của nó.

```go file=examples/A14/priestley/priestley.go region=dual-map
index := map[uint]int{}
for i, f := range pl {
    index[f] = i
}
out := make([]int, len(pm))
for k, g := range pm {
    var f uint // the set of the a with h(a) in g
    for a, ha := range h {
        if g>>ha&1 == 1 {
            f |= 1 << a
        }
    }
    i, ok := index[f]
    if !ok {
        i = -1
    }
    out[k] = i
}
return out
```

Phép thử của gói chạy qua tất cả 373 đồng cấu bị chặn giữa các dàn phân phối có từ hai đến năm phần tử. Nó kiểm tra (4) và kiểm tra rằng mỗi $h^*$ bảo toàn thứ tự.

Với một dàn hữu hạn, đối ngẫu này là định lý Birkhoff. Gọi $J(L)$ là tập các phần tử bất khả quy đối với hội của $L$, như trong @sec:mdi-representation.

::: proposition prop:prd-finite (Dàn hữu hạn) {lean="none: Mathlib has OrderIso.lowerSetSupIrred at commit fc4f59e577f; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $L$ là một dàn phân phối hữu hạn.

1. Không gian $X(L)$ hữu hạn và rời rạc. Ánh xạ $j \mapsto \mathord{\uparrow} j$ là một đẳng cấu thứ tự từ $J(L)$ với thứ tự đảo ngược lên $X(L)$.
2. Qua ánh xạ này, $\widehat{a}$ tương ứng với tập dưới $\{j \in J(L) : j \le a\}$ của $J(L)$. Vậy @thm:prd-recover (1) cho lại @prop:mdi-finite-birkhoff.
:::

::: proof
Tập $X(L)$ hữu hạn, và nó là Hausdorff theo @prop:prd-hausdorff. Vậy mỗi điểm là đóng, mỗi tập con là đóng, và không gian này rời rạc. Chứng minh của @prop:mdi-finite-birkhoff cho thấy $j \mapsto \mathord{\uparrow} j$ là một song ánh từ $J(L)$ lên tập các lọc nguyên tố. Ngoài ra $\mathord{\uparrow} j \subseteq \mathord{\uparrow} k$ khi và chỉ khi $k \le j$, nên ánh xạ này đảo ngược thứ tự. Điều này chứng minh (1). Lọc $\mathord{\uparrow} j$ chứa $a$ khi và chỉ khi $j \le a$, và điều này cho khẳng định thứ nhất của (2). Qua ánh xạ này, các tập trên của $X(L)$ trở thành các tập dưới của $J(L)$, và mọi tập như thế đều vừa mở vừa đóng. Vậy $a \mapsto \widehat{a}$ trở thành ánh xạ của @prop:mdi-finite-birkhoff.
:::

Ngược lại, một tập sắp thứ tự hữu hạn $P$ với tôpô rời rạc là một không gian Priestley, và $\operatorname{ClopUp} P$ là dàn các tập trên của nó. Theo @thm:prd-recover (2), $P$ đẳng cấu với $X(\operatorname{ClopUp} P)$. Vậy các dàn phân phối hữu hạn và các tập sắp thứ tự hữu hạn xác định lẫn nhau.

::: check chk:prd-maps

1. Cho $h \colon \mathbf{2} \to \mathbf{3}$ là ánh xạ $0 \mapsto 0$ và $1 \mapsto 1$. Tìm $h^*$.
2. Dùng @prop:prd-finite để tìm không gian đối ngẫu của dàn các ước của $12$.
:::

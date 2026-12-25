---
title: Giới hạn của một biểu đồ
source: content/F6-category-theory/05-limits/04-lim-general.md
source_hash: "c9ed12c9"
translator: agent
reviewed_by: ""
---

Tích, bộ cân bằng, tích thớ và vật cuối có chung một hình dạng. Mỗi khái niệm bắt đầu từ một số vật và cấu xạ, và tìm vật tốt nhất có các cấu xạ đến tất cả các vật đó, khớp với các cấu xạ đã cho. Mục này phát biểu hình dạng đó một lần, cho một phạm trù chỉ số nhỏ bất kỳ.

## Biểu đồ và nón

::: definition def:lim-diagram (Biểu đồ)
Cho $\mathcal{C}$ là một phạm trù và $J$ là một phạm trù nhỏ. Một **biểu đồ trong một phạm trù** $\mathcal{C}$ có hình dạng $J$ là một hàm tử $D \colon J \to \mathcal{C}$. Biểu đồ là hữu hạn khi $J$ có hữu hạn cấu xạ.
:::

::: lean def:lim-diagram
:::

Hình dạng cho biết biểu đồ có những vật và cấu xạ nào, và hàm tử $D$ vẽ chúng trong $\mathcal{C}$. Sau đây là các hình dạng của các mục trước.

1. Phạm trù rỗng: biểu đồ rỗng.
2. Một [[discrete-category|phạm trù rời rạc]] trên một tập $I$: một họ vật $(X_i)_{i \in I}$, không có cấu xạ nào ngoài các cấu xạ đồng nhất.
3. Cặp song song $0 \rightrightarrows 1$ (@ex:cat-finite): hai cấu xạ $f, g \colon X \to Y$.
4. Cospan $0 \to 2 \leftarrow 1$: hai cấu xạ $f \colon X \to Z$ và $g \colon Y \to Z$.
5. Span $1 \leftarrow 0 \to 2$: hai cấu xạ $f \colon A \to B$ và $g \colon A \to C$.
6. Tập sắp thứ tự bộ phận $\mathbb{N}$, hoặc phạm trù đối của nó: một xích $X_0 \to X_1 \to X_2 \to \cdots$, hoặc một tháp $\cdots \to X_2 \to X_1 \to X_0$.

::: definition def:lim-cone (Nón và đối nón)
Cho $D \colon J \to \mathcal{C}$ là một biểu đồ. Một **nón trên một biểu đồ** $D$ là một vật $T$, gọi là đỉnh, cùng một cấu xạ $t_i \colon T \to D(i)$ cho mỗi vật $i$ của $J$, sao cho $D(u) \circ t_i = t_j$ với mỗi cấu xạ $u \colon i \to j$ của $J$. Một cấu xạ giữa các nón từ $(T, t)$ đến $(T', t')$ là một cấu xạ $m \colon T \to T'$ với $t'_i \circ m = t_i$ với mỗi $i$.

Một **đối nón trên một biểu đồ** $D$ là một vật $S$ cùng các cấu xạ $s_i \colon D(i) \to S$ sao cho $s_j \circ D(u) = s_i$ với mỗi $u \colon i \to j$.
:::

::: lean def:lim-cone
:::

Các nón trên $D$ và các cấu xạ giữa chúng tạo thành một phạm trù, với phép hợp thành của $\mathcal{C}$. Một nón trên một biểu đồ $D \colon J \to \mathcal{C}$ là một đối nón trên biểu đồ $D^{\mathrm{op}} \colon J^{\mathrm{op}} \to \mathcal{C}^{\mathrm{op}}$.

Một nón có đỉnh $T$ là một phép biến đổi tự nhiên. Cho $\Delta T \colon J \to \mathcal{C}$ là hàm tử hằng, với $\Delta T(i) = T$ và $\Delta T(u) = 1_T$. Một phép biến đổi tự nhiên $t \colon \Delta T \Rightarrow D$ có các thành phần $t_i \colon T \to D(i)$, và hình vuông của nó ứng với $u \colon i \to j$ có dạng $D(u) \circ t_i = t_j \circ 1_T$. Đây là điều kiện của một nón.

## Giới hạn

::: definition def:lim-limit (Giới hạn và đối giới hạn)
Một **giới hạn của một biểu đồ** $D \colon J \to \mathcal{C}$ là một nón $(L, p)$ trên $D$ sao cho với mỗi nón $(T, t)$ trên $D$ có đúng một cấu xạ $u \colon T \to L$ với $p_i \circ u = t_i$ với mọi vật $i$ của $J$. Một **đối giới hạn của một biểu đồ** $D$ là một đối nón $(S, s)$ sao cho với mỗi đối nón $(T, t)$ có đúng một $v \colon S \to T$ với $v \circ s_i = t_i$ với mọi $i$.
:::

::: lean def:lim-limit
:::

Vậy một giới hạn là một vật cuối của phạm trù các nón trên $D$, và một đối giới hạn là một vật đầu của phạm trù các đối nón. Ta viết $\lim D$ cho đỉnh của một giới hạn, và $\operatorname{colim} D$ cho đỉnh của một đối giới hạn. Các cấu xạ $p_i$ là các phép chiếu của giới hạn, và các $s_i$ là các phép nhúng của đối giới hạn, ngay cả khi chúng không phải là phép chiếu hay phép nhúng giữa các tập. @fig:lim-cone vẽ một nón, một giới hạn và phép phân tích cho hình dạng cospan.

::: figure fig:lim-cone {fig=f6-lim-cone width=0.7}
Một nón trên một biểu đồ có hình dạng $\bullet \to \bullet \leftarrow \bullet$ và phép phân tích của nó. Biểu đồ là $f \colon X \to Z \leftarrow Y \colon g$. Một nón có đỉnh $T$ có các cạnh đến $X$, $Y$ và $Z$, và các tam giác giao hoán. Cạnh đến $Z$ là $f \circ t_X = g \circ t_Y$, nên hình vẽ bỏ nó đi ở $T$ và vẽ $p_Z$ bằng màu nhạt ở $L$. Mọi nón đều phân tích qua giới hạn $L$ bởi đúng một ánh xạ, vẽ nét đứt. Chương trình lấy $X = \{0, 1, 2, 3\}$, $Y = \{0, 1, 2\}$, $Z = \{0, 1\}$, và $f$ và $g$ là phép lấy số dư mod $2$. Nó tính $L$ dưới dạng các họ tương thích $(x, y, z)$, tìm được $6$ họ, và kiểm tra rằng mỗi nón trong $43$ nón có đỉnh với nhiều nhất hai phần tử đều phân tích qua $L$ bởi đúng một ánh xạ.
:::

Các mục trước là các trường hợp riêng của @def:lim-limit. Một nón trên một biểu đồ rời rạc $(X_i)$ là một họ cấu xạ $T \to X_i$, không có điều kiện nào, nên một giới hạn là một tích (@def:lim-product). Một nón trên cặp song song là một cặp $t_0 \colon T \to X$, $t_1 \colon T \to Y$ với $f \circ t_0 = t_1$ và $g \circ t_0 = t_1$. Nón được xác định bởi $t_0$, và cấu xạ này phải thỏa mãn $f \circ t_0 = g \circ t_0$, nên một giới hạn là một bộ cân bằng (@def:lim-equalizer). Tương tự, một giới hạn của một cospan là một tích thớ, và một giới hạn của biểu đồ rỗng là một vật cuối. Các đối giới hạn của các hình dạng này là các đối tích, các bộ đối cân bằng, các đối tích thớ và các vật đầu.

::: theorem thm:lim-unique (Giới hạn là duy nhất)
Cho $(L, p)$ và $(L', p')$ là các giới hạn của cùng một biểu đồ $D$. Có đúng một cấu xạ $m \colon L' \to L$ với $p_i \circ m = p'_i$ với mọi $i$, và $m$ là một đẳng cấu. Điều tương tự đúng cho hai đối giới hạn.
:::

::: proof
Hai giới hạn là các vật cuối của phạm trù các nón trên $D$. Theo @prop:lim-terminal-unique, có đúng một cấu xạ giữa các nón $m \colon (L', p') \to (L, p)$, và nó là một đẳng cấu giữa các nón. Nghịch đảo của nó là một cấu xạ giữa các nón, nên nó là một đẳng cấu của $\mathcal{C}$. Trường hợp đối giới hạn là mệnh đề đối ngẫu.
:::

::: lean thm:lim-unique
:::

Định lý không nói rằng hai giới hạn bằng nhau, và cũng không nói rằng giữa $L$ và $L'$ chỉ có một đẳng cấu. Nó nói rằng có một đẳng cấu tương thích với các phép chiếu, và chỉ một. Với một tích $X \times X$ của một tập $X$ có từ hai phần tử trở lên, phép hoán đổi hai tọa độ là một đẳng cấu của $X \times X$ không tương thích với các phép chiếu.

## Giới hạn như các biểu diễn

Chương 4 đã đưa ra một chứng minh thứ hai cho tính duy nhất của mọi tính chất phổ dụng, bằng các biểu diễn. Giới hạn là một ví dụ. Với một vật $T$, gọi $\operatorname{Cone}(T, D)$ là tập các nón trên $D$ có đỉnh $T$. Một cấu xạ $h \colon T' \to T$ biến một nón $(T, t)$ thành nón $(T', t \circ h)$, với các cạnh $t_i \circ h$. Điều này làm cho $\operatorname{Cone}(-, D)$ thành một tiền bó trên $\mathcal{C}$, khi $\mathcal{C}$ nhỏ địa phương.

::: proposition prop:lim-representation (Một giới hạn biểu diễn các nón)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương, và cho $D \colon J \to \mathcal{C}$ là một biểu đồ. Một nón $(L, p)$ là một giới hạn của $D$ khi và chỉ khi nó là một phần tử phổ dụng của tiền bó $\operatorname{Cone}(-, D)$. Khi đó các ánh xạ $u \mapsto p \circ u$ tạo thành một đẳng cấu tự nhiên $\operatorname{Hom}(-, L) \cong \operatorname{Cone}(-, D)$.
:::

::: proof
Một phần tử phổ dụng của $\operatorname{Cone}(-, D)$ là một vật $L$ cùng một phần tử $p \in \operatorname{Cone}(L, D)$ sao cho mỗi phần tử $t \in \operatorname{Cone}(T, D)$ bằng $\operatorname{Cone}(u, D)(p) = p \circ u$ với đúng một $u \colon T \to L$ (@def:yon-universal-element). Đây là điều kiện của @def:lim-limit. Theo @prop:yon-universal, một phần tử phổ dụng cho đẳng cấu tự nhiên $u \mapsto p \circ u$.
:::

::: lean prop:lim-representation
:::

Với mệnh đề này, @thm:lim-unique là một trường hợp riêng của @thm:yon-unique. Mệnh đề cũng nói rằng $\operatorname{Hom}(T, \lim D)$ là tập các nón có đỉnh $T$. Theo nghĩa này, giới hạn là vật của mọi nón.

## Giới hạn của các tập

Trong $\mathsf{Set}$, một nón có đỉnh $\{\ast\}$ là một họ phần tử $x_i = t_i(\ast) \in D(i)$, mỗi vật một phần tử, với $D(u)(x_i) = x_j$ với mỗi $u \colon i \to j$. Ta gọi một họ như vậy là tương thích. Theo @prop:lim-representation, các họ này phải là các phần tử của giới hạn.

::: proposition prop:lim-set (Giới hạn và đối giới hạn của các tập)
Cho $D \colon J \to \mathsf{Set}$ là một biểu đồ, với $J$ nhỏ.

1. Tập $L$ các họ tương thích $(x_i) \in \prod_i D(i)$, cùng các phép chiếu $p_i(x) = x_i$, là một giới hạn của $D$.
2. Cho $\sim$ là quan hệ tương đương trên hợp rời $\coprod_i D(i)$ sinh bởi $(i, x) \sim (j, D(u)(x))$ với mỗi $u \colon i \to j$ và $x \in D(i)$. Thương $\coprod_i D(i) / {\sim}$, cùng $s_i(x) = [(i, x)]$, là một đối giới hạn của $D$.
:::

::: proof
1. Mỗi $p_i$ là một ánh xạ, và $D(u) \circ p_i = p_j$ chính là điều kiện tương thích, nên $(L, p)$ là một nón. Cho $(T, t)$ là một nón. Với $\tau \in T$, họ $(t_i(\tau))_i$ tương thích, vì $D(u)(t_i(\tau)) = t_j(\tau)$. Nên $m(\tau) = (t_i(\tau))_i$ là một ánh xạ $T \to L$ với $p_i \circ m = t_i$. Nó là ánh xạ duy nhất như vậy, vì các phương trình này xác định mỗi tọa độ của $m(\tau)$.
2. Các ánh xạ $s_i$ tạo thành một đối nón, vì $(i, x) \sim (j, D(u)(x))$. Cho $(T, t)$ là một đối nón. Quan hệ $t_i(x) = t_j(y)$ trên các cặp $(i, x)$ và $(j, y)$ là một quan hệ tương đương, và nó chứa các cặp sinh, vì $t_j(D(u)(x)) = t_i(x)$. Nên $v([(i, x)]) = t_i(x)$ xác định tốt, với $v \circ s_i = t_i$. Nó là ánh xạ duy nhất như vậy, vì mọi lớp đều có dạng $s_i(x)$ nào đó.
:::

::: lean prop:lim-set
:::

Với một cospan, điều này cho tích thớ của @ex:lim-pullbacks, và với một cặp song song, nó cho bộ cân bằng và bộ đối cân bằng của @ex:lim-equalizers và @ex:lim-coequalizers.

## Tính giới hạn của các tập hữu hạn

Gói `finlim` lưu một biểu đồ các tập hữu hạn dưới dạng một hàm tử từ một phạm trù hữu hạn của gói `fincat` của Chương 1. Tập tại vật $i$ là $\{0, \dots, n_i - 1\}$, và mỗi cấu xạ có bảng của ánh xạ của nó. Hàm `Limit` liệt kê các họ tương thích bằng một phép tìm kiếm. Nó cố định các thành phần lần lượt tại từng vật, theo thứ tự $0, 1, 2, \dots$, và loại bỏ một họ dở dang ngay khi một cấu xạ giữa các vật đã cố định không được thỏa mãn.

::: algorithm alg:lim-finset (Giới hạn của một biểu đồ hữu hạn gồm các tập hữu hạn)
1. để điền thành phần tại vật $k$, với $x_0, \dots, x_{k-1}$ đã cố định và tương thích
2. | nếu mọi thành phần đã được cố định, giữ lại họ và trả về
3. | với mỗi $v$ trong $D(k)$
4. | | đặt $x_k = v$
5. | | nếu mỗi cấu xạ $u \colon i \to j$ với $i, j \le k$ và $k \in \{i, j\}$ đều có $D(u)(x_i) = x_j$
6. | | | điền thành phần tại $k + 1$
:::

::: lean alg:lim-finset
:::

```go file=examples/F6/finlim/finlim.go region=limit
var fill func(k int)
fill = func(k int) { // the entries x_0, ..., x_{k-1} are fixed and compatible
    if k == C.Objects {
        out = append(out, append([]int{}, x...))
        return
    }
    for v := 0; v < d.Size[k]; v++ {
        x[k] = v
        ok := true
        for f := range C.Src { // test each morphism between fixed objects
            i, j := C.Src[f], C.Tgt[f]
            if i <= k && j <= k && (i == k || j == k) && d.Map[f][x[i]] != x[j] {
                ok = false
                break
            }
        }
        if ok {
            fill(k + 1)
        }
    }
}
fill(0)
```

Mỗi cấu xạ được kiểm tra một lần, khi đầu muộn hơn trong hai đầu của nó nhận thành phần. Nên phép tìm kiếm giữ lại đúng các họ tương thích của @prop:lim-set. Hàm `Colimit` tính đối giới hạn của @prop:lim-set bằng union-find, như `Coequalizer` làm trong @sec:lim-equalizers.

Phép tìm kiếm dùng @prop:lim-set, nên câu trả lời của nó vẫn cần được kiểm tra với @def:lim-limit. Hàm `IsLimitCone` nhận một nón $(L, p)$ và một kích thước $t$. Nó liệt kê mọi nón có đỉnh $\{0, \dots, t - 1\}$, và mọi ánh xạ từ đỉnh này đến $L$, và đếm các phép phân tích của mỗi nón.

::: algorithm alg:lim-check (Kiểm tra tính chất của một nón giới hạn)
1. với mỗi nón $q$ trên $D$ có đỉnh $\{0, \dots, t - 1\}$
2. | đếm các ánh xạ $u$ từ đỉnh đến $L$ với $p_i \circ u = q_i$ với mỗi vật $i$
3. | nếu số đếm khác $1$, báo rằng $(L, p)$ không phải là một giới hạn
:::

::: lean alg:lim-check
:::

```go file=examples/F6/finlim/finlim.go region=check
for _, q := range d.Cones(t) {
    found := 0
    for _, u := range us { // count the maps u with p_i ∘ u = q_i for each i
        ok := true
        for i := range q {
            for a := range u {
                if p[i][u[a]] != q[i][a] {
                    ok = false
                }
            }
        }
        if ok {
            found++
        }
    }
    if found != 1 {
        return false, fmt.Sprintf("a cone factors in %d ways", found)
    }
}
```

Phép kiểm tra này vét cạn và chậm: với một giới hạn có kích thước $n$, có $n^t$ ánh xạ $u$. Nó là một phép thử cho định nghĩa, không phải cho công thức. Phép thử `TestProductOfTwoAndThree` tính tích của các tập có kích thước $2$ và $3$, và `IsLimitCone` chấp nhận nó với mỗi kích thước đỉnh tới $3$. Nó bác bỏ một nón có $5$ phần tử thiếu một cặp, và một nón có $6$ phần tử lặp lại cặp $(1, 1)$. Phép thử `TestPullback` tìm được $6$ họ cho cospan $\{0, 1\} \to \{\ast\} \leftarrow \{0, 1, 2\}$, tức một tích trên một điểm, và kiểm tra tích thớ chẵn lẻ của @fig:lim-pullback với các kích thước đỉnh tới $2$.

## Tháp và xích

Giới hạn của các tháp dựng các vật mới từ các vật cũ. Cố định một số nguyên tố $p$, và cho $D(n) = \mathbb{Z}/p^n$ với $n \ge 1$, cùng các ánh xạ rút gọn $\mathbb{Z}/p^{n+1} \to \mathbb{Z}/p^n$. Theo @prop:lim-set, giới hạn trong $\mathsf{Set}$ là tập các dãy $(x_n)$ với $x_n \in \mathbb{Z}/p^n$ và $x_{n+1} \equiv x_n \pmod{p^n}$. @fig:lim-padic vẽ ba tập đầu tiên của tháp với $p = 2$.

::: figure fig:lim-padic {fig=f6-lim-padic width=0.7}
Tháp $\mathbb{Z}/8 \to \mathbb{Z}/4 \to \mathbb{Z}/2$ và một họ tương thích. Mỗi lớp thặng dư có một đường nối đến số dư của nó ở cột tiếp theo. Một họ tương thích chọn một lớp thặng dư trong mỗi cột, được nối với nhau bởi các đường. Họ màu nhấn là $(7, 3, 1)$, ảnh của $-1$, có các chữ số nhị phân đều bằng $1$. Chương trình kiểm tra rằng tháp có đúng $8$ họ tương thích, mỗi họ ứng với một lớp thặng dư mod $8$. Với tháp tới $\mathbb{Z}/2^{10}$, nó kiểm tra rằng họ của $-1$ là $(2^n - 1)_n$.
:::

Các dãy có thể được cộng và nhân theo từng số hạng, vì các phép rút gọn là đồng cấu vành. Với các phép toán này, giới hạn là một vành, và @sec:lim-preservation chỉ ra rằng nó là giới hạn trong $\mathsf{Ring}$. Một dãy tương thích có các chữ số trong cơ số $p$ là $c_0, c_1, \dots$, với $x_n = c_0 + c_1 p + \dots + c_{n-1} p^{n-1}$ mod $p^n$. Đây là các chữ số của các [[p-adic-number|số nguyên p-adic]] $\mathbb{Z}_p$ của N3 (@def:cmpl-p-adic-numbers), có các tổng riêng là các $x_n$. Vậy giới hạn là một bản sao của $\mathbb{Z}_p$, được dựng mà không cần khoảng cách. Số nguyên $-1$ cho họ $x_n = p^n - 1$, với mọi chữ số bằng $p - 1$, như trong @fig:lim-padic. Phép thử `TestTwoAdic` tính giới hạn của tháp tới $\mathbb{Z}/64$: nó có $64$ họ, mỗi họ ứng với một phần tử của $\mathbb{Z}/64$, và họ của $-1$ là $(2^n - 1)_n$.

Một tháp hữu hạn $D(N) \to \dots \to D(1)$ có giới hạn là $D(N)$, số hạng đầu tiên của nó. Tháp gồm mọi $n$ có giới hạn lớn hơn mỗi $D(n)$, và thực ra không đếm được, vì mỗi dãy chữ số cho một họ.

Đối giới hạn của các xích là các hợp. Cho $X_0 \subseteq X_1 \subseteq X_2 \subseteq \cdots$ là các tập, với các phép bao hàm làm ánh xạ. Theo @prop:lim-set, đối giới hạn là hợp rời của các $X_n$, trong đó mỗi $x \in X_n$ được đồng nhất với bản sao của nó trong $X_{n+1}$. Vậy nó là hợp $\bigcup_n X_n$, với các phép bao hàm làm các ánh xạ $s_n$. Phép thử `TestChainColimit` tính đối giới hạn của $\{0\} \subseteq \{0, 1\} \subseteq \{0, 1, 2\}$ và tìm được $3$ lớp. @sec:lim-filtered nghiên cứu các đối giới hạn này trong các nhóm.

::: check chk:lim-general
1. Một nón trên một biểu đồ có hình dạng $\mathsf{2}$, với một cấu xạ $f \colon X \to Y$, là gì? Chứng minh rằng $(X, 1_X, f)$ là một giới hạn.
2. Tìm giới hạn trong $\mathsf{Set}$ của tháp $\mathbb{Z}/9 \to \mathbb{Z}/3$, và họ tương thích của số nguyên $5$ trong tháp gồm mọi $\mathbb{Z}/3^n$.
3. Cho $J$ có một vật và có các cấu xạ là các phần tử của một nhóm $G$, sao cho một biểu đồ $D \colon J \to \mathsf{Set}$ là một tác động của $G$ lên một tập $X$. Chứng minh rằng $\lim D$ là tập các điểm bất động, và $\operatorname{colim} D$ là tập các quỹ đạo.
:::

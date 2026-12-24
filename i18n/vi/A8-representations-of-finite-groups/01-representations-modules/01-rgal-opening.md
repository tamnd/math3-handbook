---
title: "Tam giác"
source: content/A8-representations-of-finite-groups/01-representations-modules/01-rgal-opening.md
source_hash: "2d6b1a11"
translator: agent
reviewed_by: ""
---

Đặt một tam giác đều trong mặt phẳng với tâm ở gốc tọa độ, đỉnh $1$ ở $(0, 1)$, và các đỉnh $2$ và $3$ ở các góc $210^\circ$ và $330^\circ$. Gọi $r$ là phép quay một góc $120^\circ$, phép này đưa đỉnh $1$ tới $2$, $2$ tới $3$ và $3$ tới $1$. Gọi $s_1$ là phép phản xạ qua trục thẳng đứng, phép này giữ nguyên đỉnh $1$ và đổi chỗ $2$ và $3$. Ma trận của chúng trong cơ sở chuẩn là
$$ r = \begin{pmatrix} -\tfrac{1}{2} & -\tfrac{\sqrt{3}}{2} \\ \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \end{pmatrix}, \qquad s_1 = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}. $$
Các phép đối xứng còn lại là tích của hai phép này: $r^2$, $s_2 = s_1 r$ và $s_3 = r s_1$, trong đó $s_i$ giữ nguyên đỉnh $i$. Sáu phép đối xứng này tạo thành nhóm $S_3$, và @fig:rgal-opening cho thấy cả sáu ma trận.

Điều cốt lõi là tích của các phép đối xứng khớp với tích của các ma trận. Để áp dụng $gh$, ta áp dụng $h$ rồi đến $g$, và ma trận của một hợp thành các ánh xạ tuyến tính là tích các ma trận của chúng. Vậy $g \mapsto$ (ma trận của $g$) là một đồng cấu từ $S_3$ vào $\mathrm{GL}_2(\mathbb{R})$.

Cũng nhóm này hoán vị ba đỉnh. Gọi $P(g)$ là ma trận $3 \times 3$ với $P(g)e_i = e_{g(i)}$. Khi đó $P(gh)e_i = e_{g(h(i))} = P(g)P(h)e_i$, nên $g \mapsto P(g)$ là một đồng cấu thứ hai, từ $S_3$ vào $\mathrm{GL}_3(\mathbb{R})$. Đây là hai cách để một nhóm tác động bằng ma trận. Câu hỏi mở đầu của cuốn sách này là có bao nhiêu cách như vậy.

## Biểu diễn

::: definition def:rgal-representation (Biểu diễn)
Cho $G$ là một nhóm và $k$ là một trường. Một **biểu diễn** của $G$ trên $k$ là một không gian vectơ $V$ trên $k$ cùng một đồng cấu $\rho: G \to \mathrm{GL}(V)$ vào nhóm các ánh xạ tuyến tính khả nghịch của $V$. **Bậc của biểu diễn** là $\dim V$.
:::

::: lean def:rgal-representation
:::

Ta nói $V$ là một biểu diễn khi $\rho$ đã rõ, và ta viết $gv$ thay cho $\rho(g)v$. Một đồng cấu cho $\rho(1) = I$ và $\rho(g^{-1}) = \rho(g)^{-1}$ (@exr:rgal-lean-inverse). Trong cuốn sách này $G$ hữu hạn và $V$ có số chiều hữu hạn, trừ khi ta nói khác. Một cơ sở $e_1, \dots, e_n$ của $V$ biến mỗi $\rho(g)$ thành một ma trận, và do đó cho một đồng cấu $G \to \mathrm{GL}_n(k)$, một biểu diễn ma trận bậc $n$. Tam giác cho một biểu diễn của $S_3$ bậc $2$, và các đỉnh cho một biểu diễn bậc $3$.

## Đổi cơ sở

Một cơ sở khác cho các ma trận khác của cùng các ánh xạ tuyến tính ấy. Nếu $P$ là ma trận đổi tọa độ, thì các ma trận mới là $P\rho(g)P^{-1}$. Với tam giác, lấy cơ sở $v_1, v_2$ của mặt phẳng, trong đó $v_i$ là vectơ đi từ tâm tới đỉnh $i$. Khi đó $v_3 = -v_1 - v_2$, và mỗi phép đối xứng hoán vị $v_1, v_2, v_3$. Vậy
$$ r = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}, \quad r^2 = \begin{pmatrix} -1 & 1 \\ -1 & 0 \end{pmatrix}, \quad s_1 = \begin{pmatrix} 1 & -1 \\ 0 & -1 \end{pmatrix}, \quad s_2 = \begin{pmatrix} -1 & 0 \\ -1 & 1 \end{pmatrix}, \quad s_3 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
Chẳng hạn, $r v_1 = v_2$ và $r v_2 = v_3 = -v_1 - v_2$, đó là hai cột của $r$. Các ma trận này có hệ số nguyên, nên chúng cũng xác định một biểu diễn của $S_3$ trên $\mathbb{Q}$ và trên mọi trường. @fig:rgal-matrices cho thấy chúng bên cạnh các ma trận hoán vị $P(g)$.

::: figure fig:rgal-matrices {fig=a8-rgal-matrices width=0.95}
Sáu phần tử của $S_3$, hai lần. Hàng trên cho thấy các ma trận hoán vị $3 \times 3$ của các đỉnh, với một ô vuông tô đậm cho mỗi hệ số $1$. Hàng dưới cho thấy các ma trận $2 \times 2$ trong cơ sở $v_1, v_2$. Dưới mỗi ma trận là vết của nó: $3, 0, 0, 1, 1, 1$ ở trên và $2, -1, -1, 0, 0, 0$ ở dưới.
:::

Vết không đổi khi đổi cơ sở, vì $\operatorname{tr}(PAP^{-1}) = \operatorname{tr}(A)$. Hình cũng cho vết của hai biểu diễn, và chúng chênh nhau $1$ tại mỗi phần tử. @prop:rgal-sign-standard giải thích điều này: biểu diễn bậc $3$ là tổng của mặt phẳng và một đường thẳng mà trên đó $S_3$ không làm gì cả. Trong Chương 3, hàm $g \mapsto \operatorname{tr}\rho(g)$ trở thành đặc trưng của $\rho$, công cụ chính của cuốn sách.

## Câu hỏi của cuốn sách

Hai biểu diễn ma trận sai khác nhau một phép đổi cơ sở mô tả cùng một tác động, và @sec:rgal-intertwiners gọi chúng là tương đương. Câu hỏi của cuốn sách này là tìm mọi biểu diễn của một nhóm hữu hạn, sai khác một tương đương, và từ chúng tìm hiểu về nhóm. Chương 2 đưa câu hỏi về các biểu diễn bất khả quy, và Chương 3 chỉ ra rằng trên $\mathbb{C}$ các vết quyết định mọi thứ.

## Nhóm và biểu diễn trên máy tính

Một nhóm hữu hạn các hoán vị được cho bởi một vài phần tử sinh. Để kiểm tra một biểu diễn trên máy tính, ta liệt kê nhóm cùng bảng nhân của nó.

::: algorithm alg:rgal-perm-group (Bao đóng của các phần tử sinh)
Đầu vào: các hoán vị $g_1, \dots, g_s$ của $\{0, \dots, n - 1\}$. Đầu ra: danh sách các phần tử của nhóm $G$ mà chúng sinh ra, cùng bảng nhân của nhóm ấy.

1. Bắt đầu danh sách với phần tử đơn vị.
2. Với mỗi phần tử $x$ của danh sách, theo thứ tự, và mỗi phần tử sinh $g_k$, tính $g_k x$. Nếu nó là mới, thêm nó vào cuối danh sách, và ghi lại $x$ là phần tử cha của nó và $k$ là bước của nó.
3. Khi tới cuối danh sách, tính chỉ số của $xy$ cho mỗi cặp $x, y$.
:::

Danh sách chứa $1$ và đóng với phép $x \mapsto g_k x$, nên nó chứa mọi tích của các phần tử sinh. Mỗi $g_k^{-1}$ là một lũy thừa của $g_k$, nên các tích này tạo thành cả nhóm $G$. Hàm `Closure` giữ một ánh xạ `index` từ mỗi hoán vị tới vị trí của nó:

```go file=examples/A8/fingroup/fingroup.go region=perm-group
e := groups.Identity(len(gens[0]))
G.Elems, G.Parent, G.Via = []groups.Perm{e}, []int{-1}, []int{-1}
index[key(e)] = 0
for i := 0; i < len(G.Elems); i++ {
    for k, g := range gens {
        y := groups.Mul(g, G.Elems[i])
        if _, ok := index[key(y)]; !ok {
            index[key(y)] = len(G.Elems)
            G.Elems = append(G.Elems, y)
            G.Parent, G.Via = append(G.Parent, i), append(G.Via, k)
        }
    }
}
G.Table = make([][]int, len(G.Elems))
for i, x := range G.Elems {
    G.Table[i] = make([]int, len(G.Elems))
    for j, y := range G.Elems {
        G.Table[i][j] = index[key(groups.Mul(x, y))]
    }
}
```

::: algorithm alg:rgal-check-rep (Kiểm tra một biểu diễn)
Đầu vào: các phần tử sinh $g_1, \dots, g_s$ của $G$, các ma trận $A_1, \dots, A_s$ trên $\mathbb{F}_p$, hoặc trên $\mathbb{Z}$ với $p = 0$. Đầu ra: có hay không một biểu diễn $\rho$ với $\rho(g_k) = A_k$ cho mọi $k$.

1. Dựng $G$ bằng @alg:rgal-perm-group. Đặt $M(1) = I$, và $M(x) = A_k M(y)$ khi $y$ là phần tử cha và $k$ là bước của $x$.
2. Kiểm tra rằng $M(g_k) = A_k$ với mỗi $k$.
3. Kiểm tra rằng $M(xy) = M(x)M(y)$ với mọi $x, y$, nhờ bảng nhân.
:::

Nếu tồn tại một biểu diễn $\rho$ với $\rho(g_k) = A_k$, thì $\rho(x) = A_k\rho(y)$, nên $\rho = M$ và cả hai phép kiểm tra đều qua. Ngược lại, nếu cả hai phép kiểm tra đều qua, thì $M$ là một đồng cấu, và $M(x)M(x^{-1}) = M(1) = I$ cho thấy mỗi $M(x)$ khả nghịch. Bước 2 là cần thiết, vì một phần tử sinh cũng có thể đạt được qua một từ khác. Hàm `CheckRep` trả về các ma trận $M(x)$ cùng câu trả lời:

```go file=examples/A8/fingroup/fingroup.go region=check-rep
M := make([]Mat, len(G.Elems))
M[0] = Identity(n)
for i := 1; i < len(G.Elems); i++ {
    M[i] = MulMod(mats[G.Via[i]], M[G.Parent[i]], p)
}
for k, g := range G.Gens {
    if !Equal(M[G.Index(g)], mats[k], p) {
        return M, false
    }
}
for i := range G.Elems {
    for j := range G.Elems {
        if !Equal(M[G.Table[i][j]], MulMod(M[i], M[j], p), p) {
            return M, false
        }
    }
}
```

Các phép kiểm thử của gói dựng $S_4$ từ $(0\ 1)$ và $(0\ 1\ 2\ 3)$ và tìm được $24$ phần tử, và chúng dựng $\mathrm{GL}_2(\mathbb{F}_3)$ từ ba ma trận và tìm được $48$ phần tử.

::: check chk:rgal-opening
1. Tính $s_1 r$ bằng các ma trận trong cơ sở chuẩn, và kiểm tra rằng nó giữ nguyên đỉnh $2$.
2. Tìm vết của mỗi ma trận $P(g)$ cỡ $3 \times 3$, và cho biết vết ấy đếm cái gì.
3. $g \mapsto \det P(g)$ có là một đồng cấu $S_3 \to \mathbb{R}^{\times}$ không? Nó nhận những giá trị nào?
:::

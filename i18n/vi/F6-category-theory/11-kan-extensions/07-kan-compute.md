---
title: Mở rộng Kan bằng máy tính
source: content/F6-category-theory/11-kan-extensions/07-kan-compute.md
source_hash: "7680a87c"
translator: agent
reviewed_by: ""
---

Trên các phạm trù hữu hạn, công thức theo điểm là một thuật toán. Gói `kan` lưu một phạm trù hữu hạn trong các bảng của gói `fincat` ở Chương 1, và lưu một hàm tử tới các tập hữu hạn dưới dạng một `finlim.Diagram` của Chương 5. Nó tính Lan và Ran bằng các đối giới hạn và các giới hạn của gói `finlim`.

## Các phạm trù dấu phẩy

Cho $K \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử giữa các phạm trù hữu hạn, và cho $d$ là một vật của $\mathcal{D}$. Phạm trù dấu phẩy $(K \downarrow d)$ có các vật là các cặp $(c, a)$ với $c$ là một vật của $\mathcal{C}$ và $a \colon K(c) \to d$. Một cấu xạ $(c_i, a_i) \to (c_j, a_j)$ là một cấu xạ $h \colon c_i \to c_j$ của $\mathcal{C}$ vượt qua một phép kiểm tra trong bảng hợp thành của $\mathcal{D}$.

::: algorithm alg:kan-comma (Phạm trù dấu phẩy của một hàm tử hữu hạn)
1. với mỗi vật $c$ của $\mathcal{C}$ và mỗi $a \colon K(c) \to d$
2. | thêm vật $(c, a)$
3. với mỗi cặp vật $(c_i, a_i)$, $(c_j, a_j)$ và mỗi $h \colon c_i \to c_j$
4. | nếu $a_j \circ K(h) = a_i$, thêm cấu xạ $h$ từ $(c_i, a_i)$ tới $(c_j, a_j)$
5. hợp thành các cấu xạ như trong $\mathcal{C}$, và trả về phạm trù
:::

::: lean alg:kan-comma
:::

Với $(d \downarrow K)$, các vật dùng $a \colon d \to K(c)$, và phép kiểm tra ở dòng 4 là $K(h) \circ a_i = a_j$.

Các vật cần $O(|\mathcal{C}_0| \, |\mathcal{D}_1|)$ bước, và các cấu xạ cần $O(n^2 \, |\mathcal{C}_1|)$ bước, với $n$ là số vật của phạm trù dấu phẩy.

## Mở rộng Kan trái và mở rộng Kan phải

Hàm `Lan` áp dụng @eq:kan-pointwise tại mỗi vật $d$. Nó tính đối giới hạn của $F \circ P_d$ bằng hàm `Colimit` của @sec:lim-general, hàm này hợp nhất các lớp của các cặp như @alg:lim-coeq làm. Một cấu xạ $g \colon d \to e$ tác động lên các lớp như trong chứng minh của @thm:kan-pointwise.

::: algorithm alg:kan-lan (Mở rộng Kan trái bằng công thức theo điểm)
1. với mỗi vật $d$ của $\mathcal{D}$
2. | dựng $(K \downarrow d)$ bằng @alg:kan-comma
3. | gọi $L(d)$ là đối giới hạn của $F \circ P_d$, tức các cặp $[(c, a), x]$ với $x \in F(c)$ lấy thương theo quan hệ của @prop:lim-set
4. với mỗi cấu xạ $g \colon d \to e$ của $\mathcal{D}$
5. | đặt $L(g)[(c, a), x] = [(c, g \circ a), x]$
6. đặt $\eta_c(x) = [(c, 1_{K(c)}), x]$, và trả về $(L, \eta)$
:::

::: lean alg:kan-lan
:::

```go file=examples/F6/kan/kan.go region=lan
for d := 0; d < D.Objects; d++ {
    commas[d] = Over(K, d)
    class[d], offset[d], L.Size[d] = restrict(commas[d], F).Colimit()
}
for g := 0; g < D.Morphisms(); g++ { // g: d → e sends [(c, a), x] to [(c, g ∘ a), x]
    d, e := D.Src[g], D.Tgt[g]
    L.Map[g] = make([]int, L.Size[d])
    for i := range commas[d].C {
        c, a := commas[d].C[i], commas[d].A[i]
        j := commas[e].Index(c, D.Comp[g][a])
        for x := 0; x < F.Size[c]; x++ {
            L.Map[g][class[d][offset[d][i]+x]] = class[e][offset[e][j]+x]
        }
    }
}
```

Dòng 5 xác định tốt: một cấu xạ $h$ từ $(c, a)$ tới $(c', a')$ trong $(K \downarrow d)$ cũng là một cấu xạ từ $(c, g \circ a)$ tới $(c', g \circ a')$ trong $(K \downarrow e)$. Hàm `Ran` là đối ngẫu. Nó liệt kê các họ tương thích bằng @alg:lim-finset.

::: algorithm alg:kan-ran (Mở rộng Kan phải bằng công thức theo điểm)
1. với mỗi vật $d$ của $\mathcal{D}$
2. | dựng $(d \downarrow K)$, và gọi $R(d)$ là tập các họ $(x_{(c, a)})$ trong giới hạn của $F \circ P_d$
3. với mỗi cấu xạ $g \colon d \to e$ của $\mathcal{D}$ và mỗi họ $t \in R(d)$
4. | gọi $R(g)(t)$ là họ có thành phần $t_{(c, a \circ g)}$ tại mỗi vật $(c, a)$ của $(e \downarrow K)$
5. đặt $\varepsilon_c(t) = t_{(c, 1_{K(c)})}$, và trả về $(R, \varepsilon)$
:::

::: lean alg:kan-ran
:::

Hàm `Nats` liệt kê các phép biến đổi tự nhiên giữa hai hàm tử tới các tập hữu hạn bằng một phép tìm kiếm trên mọi họ ánh xạ. Với hàm này, `IsLan` kiểm tra rằng $\beta \mapsto \beta K \circ \eta$ là một song ánh, như trong @eq:kan-left, với một hàm tử $S$ cho trước. Hàm `IsRan` kiểm tra ánh xạ đối ngẫu $\beta \mapsto \varepsilon \circ \beta K$. Phép tìm kiếm tăng như $|S(d)|^{|L(d)|}$, nên các phép thử dùng các tập có nhiều nhất $3$ phần tử.

## Các G-tập cảm sinh

Với một nhóm con $H$ của một nhóm $G$ gồm các hoán vị, hàm `Induced` dựng $G \times_H X$ của @eq:kan-induced. Nó đánh số cặp $(g, x)$ là $g |X| + x$ và hợp nhất các lớp bằng một cấu trúc union-find, như trong @alg:lim-coeq.

::: algorithm alg:kan-induced (G-tập cảm sinh) {lean="none: đầu ra là G-tập cảm sinh của định lý về G-tập cảm sinh, mà chưa có dạng Lean"}
1. tạo một lớp cho mỗi cặp $(g, x)$ trong $G \times X$
2. với mỗi $g \in G$, $h \in H$ và $x \in X$
3. | hợp nhất các lớp của $(g h, x)$ và $(g, h \cdot x)$
4. cho $g'$ gửi lớp của $(g, x)$ tới lớp của $(g' g, x)$, và trả về các lớp
:::

Hàm `Coinduced` chọn một phần tử $g$ của mỗi lớp kề phải $H g$ và liệt kê các ánh xạ $\varphi$ theo giá trị của chúng trên các phần tử này, nên nó tìm được $|X|^{[G : H]}$ ánh xạ.

## Các phép thử

Các phép thử trong `kan_test.go` kiểm tra các kết quả của chương này trên các trường hợp nhỏ.

1. Với tập sắp thứ tự bộ phận có $0 < 2$ và $1 < 2$ và phép bao hàm của nó vào xích $0 < 1 < 2$, các phạm trù $(K \downarrow d)$ có $1$, $2$ và $3$ vật và $1$, $2$ và $5$ cấu xạ, như trong @fig:kan-comma.
2. Dọc theo một hàm tử đồng nhất, cả hai mở rộng đều trả lại $F$, với $\eta$ và $\varepsilon$ là các song ánh.
3. Với $H = \{e, (1\,2)\}$ trong $S_3$, $G$-tập cảm sinh có $6$ phần tử với tác động hoán đổi và với tác động tầm thường, còn tập đối cảm sinh có $2^3 = 8$ phần tử. Lan và Ran dọc theo $\mathsf{B}H \to \mathsf{B}G$ cho cùng các kích thước đó.
4. Dọc theo hàm tử tới $\mathsf{1}$, Lan và Ran cho đối giới hạn và giới hạn của @prop:kan-limits.
5. Dọc theo phép bao hàm của phạm trù rời rạc $\{0, 1\}$ vào $\mathsf{2}$, Lan và Ran khớp với @eq:kan-pointwise được tính bằng tay.
6. Với các hàm tử ngẫu nhiên trên các tập sắp thứ tự bộ phận nhỏ, `IsLan` và `IsRan` đúng với mọi $S$ nhỏ.

Một phép thử nữa kiểm tra một bộ đối cân bằng. Cho $\mathcal{C}$ là cặp song song $u, v \colon 0 \to 1$, và cho $\mathcal{D}$ thêm một đỉnh nón $2$ với một cấu xạ $1 \to 2$ làm cho hai hợp thành từ $0$ bằng nhau. Khi đó $(K \downarrow 2)$ là $\mathcal{C}$, và phép thử so sánh Lan tại $2$ với @alg:lim-coeq trên $50$ cặp ánh xạ ngẫu nhiên.

::: check chk:kan-compute
1. Cho $K$ là hàm tử đồng nhất của xích $0 < 1 < 2$. $(K \downarrow 2)$ có bao nhiêu vật và bao nhiêu cấu xạ?
2. Cho $F(0) = \{0, 1\}$ và $F(1) = \{0, 1, 2\}$, với $F(u) = (0, 1)$ và $F(v) = (1, 2)$ là các danh sách giá trị. Lan có bao nhiêu phần tử tại đỉnh nón?
3. Vì sao dòng 4 của @alg:kan-ran dùng $a \circ g$, chứ không phải $g \circ a$?
:::

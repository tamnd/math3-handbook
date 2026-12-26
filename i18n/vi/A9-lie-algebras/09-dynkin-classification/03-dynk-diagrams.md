---
title: "Đồ thị Coxeter và sơ đồ Dynkin"
source: content/A9-lie-algebras/09-dynkin-classification/03-dynk-diagrams.md
source_hash: "0620b988"
translator: agent
reviewed_by: ""
---


Một ma trận Cartan có hạng $8$ có $64$ phần tử, và phần lớn trong đó là $0$ hoặc $2$. Một đồ thị cho ta thấy ngay số ít phần tử còn lại.

## Hai đồ thị

::: definition def:dynk-coxeter-graph (Đồ thị Coxeter)
Cho $C$ là ma trận Cartan của một cơ sở nghiệm $\Delta$ có $n$ phần tử. Theo định nghĩa, **đồ thị Coxeter** của $\Delta$ có các đỉnh $1, \dots, n$, và với $i \neq j$ các đỉnh $i$ và $j$ được nối bằng $c_{ij}c_{ji}$ cạnh.
:::

::: lean def:dynk-coxeter-graph
:::

Theo @eq:rsys-four-cos số cạnh là $4\cos^2\theta$, trong đó $\theta$ là góc giữa $\alpha_i$ và $\alpha_j$. Vậy đồ thị Coxeter ghi lại các góc.

| Số cạnh giữa $i$ và $j$ | Góc của $\alpha_i$ và $\alpha_j$ | Tỉ số các độ dài | Các phần tử $c_{ij}$ và $c_{ji}$ |
| --- | --- | --- | --- |
| $0$ | $90^\circ$ | tùy ý | $0$ và $0$ |
| $1$ | $120^\circ$ | $1$ | $-1$ và $-1$ |
| $2$ | $135^\circ$ | $\sqrt2$ | $-1$ và $-2$, theo một trong hai thứ tự |
| $3$ | $150^\circ$ | $\sqrt3$ | $-1$ và $-3$, theo một trong hai thứ tự |

Đồ thị không nói nghiệm nào trong hai nghiệm dài hơn. Nếu có hai hoặc ba cạnh, ta phải bổ sung điều này.

::: definition def:dynk-diagram (Sơ đồ Dynkin)
Theo định nghĩa, **sơ đồ Dynkin** của $\Delta$ là đồ thị Coxeter với một mũi tên trên mỗi cạnh kép và mỗi cạnh ba. Mũi tên chỉ từ nghiệm dài hơn đến nghiệm ngắn hơn.
:::

::: lean def:dynk-diagram
:::

Một đẳng cấu của hai sơ đồ là một song ánh giữa các đỉnh giữ nguyên số cạnh và các mũi tên. Ta nói rằng hai sơ đồ là như nhau nếu chúng đẳng cấu.

Mũi tên trông giống dấu $>$ giữa hai độ dài: đầu lớn nằm ở nghiệm dài. Nếu mũi tên đi từ $i$ đến $j$, thì $(\alpha_i, \alpha_i) = m(\alpha_j, \alpha_j)$ với $m = c_{ij}c_{ji}$. Vậy $c_{ij} = -m$ và $c_{ji} = -1$ theo @eq:dynk-entry. Đây là quy tắc của Mục 9.1. Vậy sơ đồ và ma trận Cartan chứa cùng một thông tin, và @thm:dynk-cartan-determines cho điều sau: các hệ nghiệm có cùng sơ đồ Dynkin thì đẳng cấu với nhau.

Theo @ex:dynk-classical-matrices các cơ sở nghiệm của @prop:rsys-classical có các sơ đồ ở cột thứ nhất của @fig:dynk-opening. Trong $B_n$ mũi tên chỉ đến đỉnh cuối cùng, vì $\varepsilon_n$ ngắn. Trong $C_n$ nó chỉ ra xa đỉnh cuối cùng, vì $2\varepsilon_n$ dài.

Đây là bước từ ma trận đến danh sách các cạnh trong chương trình. Các đỉnh được đếm từ $1$ và các chỉ số từ $0$.

```go file=examples/A9/dynkin/dynkin.go region=diagram
for i := range c {
    for j := range i {
        switch lines := c[i][j] * c[j][i]; {
        case lines == 0:
        case c[i][j] < -1: // the root j+1 is shorter
            edges = append(edges, Edge{i + 1, j + 1, lines})
        default:
            edges = append(edges, Edge{j + 1, i + 1, lines})
        }
    }
}
```

::: pitfall pit:dynk-arrow
Phần tử $-2$ đứng ở vị trí $(i, j)$ khi mũi tên đi từ $i$ đến $j$. Với quy ước chuyển vị cho ma trận nó đứng ở vị trí $(j, i)$, nhưng mũi tên vẫn thế. Mũi tên có một ý nghĩa mà không quy ước nào thay đổi: nó chỉ đến nghiệm ngắn.
:::

## Sơ đồ liên thông

::: proposition prop:dynk-connected (Sơ đồ liên thông và hệ nghiệm bất khả quy) {lean="none: thư viện này chỉ có việc sơ đồ của một hệ nghiệm bất khả quy là liên thông, chưa có chiều ngược lại và các thành phần"}
Một hệ nghiệm là bất khả quy khi và chỉ khi sơ đồ Dynkin của một cơ sở nghiệm liên thông. Tổng quát, các thành phần liên thông của sơ đồ là các sơ đồ Dynkin của các phần bất khả quy của $\Phi$.
:::

::: proof
Sơ đồ không liên thông khi và chỉ khi $\Delta$ là hợp của hai tập con khác rỗng không có cạnh nào giữa chúng. Không có cạnh nghĩa là trực giao. Vậy khẳng định thứ nhất là @prop:rsys-irreducible-base.

Với khẳng định thứ hai cho $\Phi$ là hợp trực giao của các phần bất khả quy $\Phi_1, \dots, \Phi_m$ của nó, và đặt $\Delta_k = \Delta \cap \Phi_k$. Một nghiệm $\beta \in \Phi_k$ là một tổ hợp của $\Delta$. Các không gian sinh của các phần trực giao với nhau, nên chỉ các phần tử của $\Delta_k$ xuất hiện. Vậy $\Delta_k$ là một cơ sở nghiệm của $\Phi_k$. Sơ đồ của nó liên thông theo khẳng định thứ nhất, và không có cạnh nào giữa $\Delta_k$ và $\Delta_l$ với $k \neq l$.
:::

Vậy chỉ cần tìm các sơ đồ liên thông. Với một đại số Lie nửa đơn, các thành phần của sơ đồ thuộc về các iđêan đơn, theo @thm:rsys-simple-irreducible và @thm:kill-simple-ideals.

::: example ex:dynk-components (Một sơ đồ có hai thành phần)
Lấy sơ đồ với một cạnh đơn giữa $1$ và $2$ và thêm một đỉnh $3$. Nó thuộc về hợp trực giao của $A_2$ và $A_1$. Hệ nghiệm có $6 + 2 = 8$ nghiệm và hạng $3$. Đại số $\mathfrak{sl}_3 \oplus \mathfrak{sl}_2$ có hệ nghiệm này và số chiều $3 + 8 = 11$.
:::

Sơ đồ có phụ thuộc vào cơ sở nghiệm không? Định nghĩa dùng một cơ sở nghiệm của $\Phi$. Mục 9.6 chứng tỏ bằng cách đếm rằng mọi cơ sở nghiệm của một hệ nghiệm bất khả quy có cùng sơ đồ. Cho đến lúc đó ta nói về sơ đồ của một cơ sở nghiệm.

::: check chk:dynk-diagrams
1. Vẽ sơ đồ Dynkin của cơ sở nghiệm $\varepsilon_1 - \varepsilon_2, \varepsilon_2$ của $B_2$ và của cơ sở nghiệm $\varepsilon_1 - \varepsilon_2, 2\varepsilon_2$ của $C_2$. Chúng có như nhau không?
2. Sơ đồ Dynkin của hệ nghiệm đối ngẫu thu được từ sơ đồ của $\Phi$ như thế nào?
3. Chứng tỏ rằng một cơ sở nghiệm của một hệ nghiệm bất khả quy có hạng $n$ có ít nhất $n - 1$ cặp nghiệm được nối.
:::

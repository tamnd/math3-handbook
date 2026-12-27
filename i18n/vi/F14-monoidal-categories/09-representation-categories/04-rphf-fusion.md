---
title: "Vành biểu diễn"
source: content/F14-monoidal-categories/09-representation-categories/04-rphf-fusion.md
source_hash: "76fb7e37"
translator: agent
reviewed_by: ""
---

Trong mục này và mục tiếp theo, $G$ là một nhóm hữu hạn, và $\operatorname{Rep}_{\mathbb{C}}(G)$ là phạm trù các biểu diễn của $G$ trên các không gian vectơ phức hữu hạn chiều. Theo @thm:msk-maschke, mỗi biểu diễn là một tổng trực tiếp của các [[irreducible-representation|biểu diễn bất khả quy]]. Vậy còn lại một câu hỏi về tích tensor: tích của hai biểu diễn bất khả quy tách ra như thế nào?

## Một vành từ tích tensor

Gọi $V_1, \dots, V_k$ là các biểu diễn bất khả quy, sai khác một đẳng cấu, trong đó $V_1$ là biểu diễn tầm thường, và gọi $\chi_1, \dots, \chi_k$ là các đặc trưng của chúng. Số biểu diễn này bằng số lớp liên hợp của $G$ (@thm:chor-basis). Tích $V_i \otimes V_j$ có đặc trưng $\chi_i \chi_j$ (@prop:chor-constructions). Theo @cor:chor-multiplicity, tích ấy chứa $V_l$ với bội
$$ N_{ij}^l = \langle \chi_i \chi_j , \chi_l \rangle = \frac{1}{|G|} \sum_{g \in G} \chi_i(g) \chi_j(g) \overline{\chi_l(g)} . $$ {#eq:rphf-fusion}

::: definition def:rphf-representation-ring (Vành biểu diễn)
**Vành biểu diễn** $R(G)$ là nhóm abel tự do trên $V_1, \dots, V_k$ với tích $V_i V_j = \sum_l N_{ij}^l V_l$.
:::

Một biểu diễn $W$ cho phần tử $[W] = \sum_l m_l V_l$ của $R(G)$, trong đó $m_l$ là bội của $V_l$ trong $W$. Khi đó $[W \oplus W'] = [W] + [W']$ và $[W \otimes W'] = [W] [W']$, vì $\otimes$ phân phối đối với $\oplus$. Vậy vành này có tính kết hợp với đơn vị $V_1$, và nó giao hoán nhờ phép đổi chỗ. Các đẳng thức cho các tích $V_i V_j$ còn được gọi là các *quy tắc hợp nhất* (fusion rules). Các số $N_{ij}^l$ không âm, nhưng các phần tử của $R(G)$ có thể có hệ số âm.

::: example ex:rphf-fusion-s3 (Nhóm các hoán vị của ba chữ)
Nhóm $S_3$ có biểu diễn tầm thường $1$, biểu diễn dấu $s$ và mặt phẳng $V$. Trên các lớp liên hợp của $1$, $(12)$ và $(123)$, lần lượt có 1, 3 và 2 phần tử, các đặc trưng là
$$ 1 = (1, 1, 1) , \qquad s = (1, -1, 1) , \qquad V = (2, 0, -1) . $$
Vậy $s^2 = 1$ và $sV = V$. Đặc trưng của $V^2$ là $(4, 0, 1)$, tổng của ba hàng. Do đó (@fig:rphf-fusion-s3)
$$ s^2 = 1 , \qquad s V = V , \qquad V^2 = 1 + s + V . $$ {#eq:rphf-s3}
Bây giờ ta có thể tính toán chỉ với vành này. Chẳng hạn $V^3 = V + sV + V^2 = 1 + s + 3V$. Tổng quát, cho $V^n = a + b s + c V$. Khi đó $V^{n + 1} = c + c s + (a + b + c) V$. Nếu $c_n$ là bội của $V$ trong $V^n$ thì ta được $c_{n + 1} = c_n + 2 c_{n - 1}$ với $n \ge 2$. Do đó các bội với $n = 1, 2, \dots$ là
$$ 1, 1, 3, 5, 11, 21, \dots , \qquad c_n = \frac{2^n - (-1)^n}{3} . $$
:::

::: figure fig:rphf-fusion-s3 {fig=f14-rphf-fusion-s3 width=0.95}
Các tích với $V$ đối với nhóm $S_3$. Bên trái: một cạnh từ $X$ đến $Y$ cho biết $Y$ xuất hiện trong $X \otimes V$. Khuyên cho biết $V \otimes V$ chứa $V$. Bên phải: các bội trong $V^n$, mỗi $n$ ứng với một cột. Mỗi số là số đường đi gồm $n$ bước từ $1$ đến điểm đó.
:::

Chương trình Go trong `examples/F14/fusion` tìm các bội từ bảng đặc trưng. Ba bảng mà ta cần chỉ có các giá trị nguyên, nên không phải lấy liên hợp phức.

```go file=examples/F14/fusion/fusion.go region=fusion
// Multiplicities returns the multiplicity of each irreducible
// representation in a representation with the character chi.
func (t Table) Multiplicities(chi []int) []int {
    m := make([]int, len(t.Chi))
    for k, irreducible := range t.Chi {
        sum := 0
        for c, size := range t.Size {
            sum += size * chi[c] * irreducible[c]
        }
        m[k] = sum / t.Order()
    }
    return m
}
```

## Vành biểu diễn và bảng đặc trưng

Đặc trưng của mặt phẳng $V$ của $S_3$ có các giá trị $2$, $0$ và $-1$ tại $1$, tại ba phép chuyển vị và tại hai phép quay. Công thức cho $c_n$ là tổng $\frac{1}{6} (2 \cdot 2^n + 3 \cdot 0 \cdot 0^n + 2 \cdot (-1) (-1)^n)$ trên nhóm, nên nó chứa các lũy thừa của các giá trị này. Mệnh đề sau đây cho thấy các giá trị ấy đến từ vành biểu diễn như thế nào.

::: proposition prop:rphf-character-ring (Các đặc trưng của vành biểu diễn)
Cho $G$ là một nhóm hữu hạn.

1. Ánh xạ $R(G) \to \mathbb{C}^G$ đưa $V_i$ đến $\chi_i$ là một đồng cấu vành đơn ánh. Nó mở rộng thành một đẳng cấu từ $\mathbb{C} \otimes_{\mathbb{Z}} R(G)$ đến đại số các [[class-function|hàm lớp]] trên $G$.
2. Với mỗi lớp liên hợp $c$, cột $(\chi_1(c), \dots, \chi_k(c))$ của bảng đặc trưng là một vectơ riêng của ma trận $N_i = (N_{ij}^l)_{j, l}$, với trị riêng $\chi_i(c)$.
3. Vành $R(G)$ cùng với cơ sở $V_1, \dots, V_k$ của nó xác định bảng đặc trưng, sai khác thứ tự của các cột.
:::

::: proof
*Phần 1.* Ánh xạ này bảo toàn tích theo @prop:chor-constructions. Các đặc trưng bất khả quy là một cơ sở của không gian các hàm lớp theo @thm:chor-basis, và từ đó suy ra cả hai khẳng định.

*Phần 2.* Đẳng thức $\chi_i(c) \chi_j(c) = \sum_l N_{ij}^l \chi_l(c)$ là hàng $j$ của $N_i v = \chi_i(c) v$ với $v$ là cột đã cho.

*Phần 3.* Các cột là các đồng cấu vành $R(G) \to \mathbb{C}$, được tính giá trị trên cơ sở. Ta chỉ ra rằng không có đồng cấu nào khác. Mỗi đồng cấu như thế mở rộng thành một đồng cấu đại số $\varphi$ từ $\mathbb{C} \otimes R(G)$ đến $\mathbb{C}$. Theo phần 1, đại số này là tích của các bản sao của $\mathbb{C}$, mỗi lớp liên hợp ứng với một bản sao. Gọi $e_c$ là hàm bằng 1 trên lớp $c$ và bằng 0 trên các lớp khác. Khi đó $\varphi(e_c) \varphi(e_d) = 0$ với $c \ne d$, và $\sum_c \varphi(e_c) = 1$. Vậy $\varphi(e_c) = 1$ với đúng một $c$, và $\varphi$ là phép tính giá trị tại $c$.
:::

Vậy vành biểu diễn cùng với cơ sở của nó không biết nhiều hơn bảng đặc trưng. Đối với hai nhóm có cùng một bảng, như $D_4$ và $Q_8$, vành này không giúp được gì. Ta cần đến chính phạm trù.

::: check chk:rphf-fusion
1. Không tính đặc trưng, hãy giải thích vì sao $s V \cong V$ với biểu diễn dấu $s$ của $S_3$.
2. Tìm các vectơ riêng của ma trận $N_V$ đối với $S_3$.
3. Vành $R(G)$ là gì với $G = \mathbb{Z}/2$?
:::

---
title: "Hàm tử phẳng và định lý Diaconescu"
source: content/F10-topos-theory/07-geometric-morphisms/03-gmor-flat.md
source_hash: "ce1d67ca"
translator: agent
reviewed_by: ""
---

Một cấu xạ hình học vào $\mathsf{PSh}(\mathcal{C})$ được xác định bởi tác dụng của ảnh ngược của nó lên các tiền bó biểu diễn được. Mục này tìm các hàm tử $\mathcal{C} \to \mathcal{E}$ xuất hiện theo cách đó. Trong Mục 7.3 đến Mục 7.5, $\mathcal{C}$ là một phạm trù nhỏ, và $\mathcal{E} = \mathsf{Sh}(\mathcal{D}, K)$ là topos các bó trên một site nhỏ. Mỗi topos Grothendieck tương đương với một topos như vậy. Topos $\mathcal{E}$ là nhỏ địa phương và có mọi đối giới hạn nhỏ (@prop:shfs-limits-colimits). Topos $\mathsf{Set}$ có dạng này: nó là $\mathsf{Sh}(1, J)$, trong đó theo $J$ chỉ có sàng cực đại là sàng phủ.

## Tích tensor

::: definition def:gmor-tensor (Tích tensor với một hàm tử) {lean="none: chương này không có liên kết với Lean"}
Cho $A \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử và $P$ là một tiền bó trên $\mathcal{C}$. Với một tập $S$ và một vật $Y$, viết $S \cdot Y = \coprod_{x \in S} Y$. *Tích tensor* $P \otimes_{\mathcal{C}} A$ là bộ đối cân bằng của hai ánh xạ
$$ \coprod_{f \colon d \to c} P(c) \cdot A(d) \rightrightarrows \coprod_{c} P(c) \cdot A(c) . $$
Trên bản sao của $A(d)$ có chỉ số $(f, x)$, với $x \in P(c)$, ánh xạ thứ nhất là $A(f)$ vào bản sao có chỉ số $x$. Ánh xạ thứ hai là ánh xạ đồng nhất vào bản sao có chỉ số $x \cdot f \in P(d)$.
:::

Một ánh xạ đi ra từ bộ đối cân bằng là một họ các ánh xạ $A(c) \to Z$, mỗi ánh xạ cho một vật $(c, x)$ của $\operatorname{el}(P)$, sao cho chúng trùng nhau dọc theo mỗi mũi tên $f \colon (d, x \cdot f) \to (c, x)$. Đó là một đối nón trên $A \circ \pi$, với $\pi(c, x) = c$. Vậy
$$ P \otimes_{\mathcal{C}} A = \operatorname{colim}_{(c, x) \in \operatorname{el}(P)} A(c) = (\operatorname{Lan}_{\mathsf{y}} A)(P) . $$
Theo @thm:kan-yoneda-extension, $\mathsf{y}(c) \otimes_{\mathcal{C}} A \cong A(c)$, và $- \otimes_{\mathcal{C}} A$ là liên hợp trái của hàm tử
$$ X \longmapsto \mathcal{E}(A(-), X) . $$
Giá trị tại $X$ là một tiền bó trên $\mathcal{C}$: một mũi tên $g \colon d \to c$ tác động bởi $\varphi \mapsto \varphi \circ A(g)$, từ $\mathcal{E}(A(c), X)$ đến $\mathcal{E}(A(d), X)$. Tiền bó này phản biến vì $A$ hiệp biến.

Trong $\mathsf{Set}$, bộ đối cân bằng là một thương. Với $A \colon \mathcal{C} \to \mathsf{Set}$, $P \otimes_{\mathcal{C}} A$ là tập các cặp $(x, a)$ với $x \in P(c)$ và $a \in A(c)$, lấy thương theo quan hệ tương đương sinh bởi
$$ (x, A(f) a) \sim (x \cdot f, a) \qquad (f \colon d \to c, \ x \in P(c), \ a \in A(d)) . $$ {#eq:gmor-tensor-relation}
Ta viết $[x, a]$ cho lớp của $(x, a)$. Trong $\mathcal{E}$, các đối giới hạn là bó hóa của các đối giới hạn của tiền bó (@prop:shfs-limits-colimits). Với $d$ trong $\mathcal{D}$, cho $A_d \colon \mathcal{C} \to \mathsf{Set}$ là $c \mapsto A(c)(d)$, và cho $T(P)(d) = P \otimes_{\mathcal{C}} A_d$. Khi đó $T(P)$ là một tiền bó trên $\mathcal{D}$, và
$$ P \otimes_{\mathcal{C}} A = \mathbf{a} \, T(P) . $$ {#eq:gmor-tensor-stage}

Công thức của @def:gmor-tensor có nghĩa với mỗi phạm trù đối đầy đủ thay cho $\mathcal{E}$. Ví dụ tiếp theo dùng các không gian.

::: example ex:gmor-realization (Hiện thực của một đồ thị)
Cho $R \colon \mathbb{G} \to \mathsf{Top}$ gửi $V$ đến một điểm và $E$ đến đoạn $[0, 1]$, với $R(s)$ là đầu mút $0$ và $R(t)$ là đầu mút $1$. Với một đồ thị $X$, không gian $X \otimes_{\mathbb{G}} R$ là tổng của một điểm cho mỗi đỉnh và một đoạn cho mỗi cạnh $e$. Đầu mút $0$ của đoạn của $e$ được dán vào $e \cdot s$, và đầu mút $1$ được dán vào $e \cdot t$. Đó là hiện thực của $X$ như một không gian, và hàm `Realize` trong `examples/F10/points` tính các thành phần liên thông và các chu trình độc lập của nó. Phạm trù $\mathsf{Top}$ là nhỏ địa phương và đối đầy đủ. Vậy @thm:kan-yoneda-extension áp dụng được, và $- \otimes_{\mathbb{G}} R$ là liên hợp trái của hàm tử gửi một không gian $Y$ đến đồ thị các điểm của nó và các đường đi $[0, 1] \to Y$ của nó.

Ta không khẳng định gì hơn. $\mathsf{Top}$ không phải là một topos, và $- \otimes_{\mathbb{G}} R$ không bảo toàn các tích. Đồ thị $\mathsf{y}(E) \times \mathsf{y}(E)$ có bốn đỉnh và một cạnh, từ $(s, s)$ đến $(t, t)$. Hiện thực của nó là một đoạn thẳng và hai điểm cô lập, với ba thành phần liên thông. Tích của các hiện thực là một hình vuông, với một thành phần liên thông. @fig:gmor-tensor vẽ cả hai.
:::

```go file=examples/F10/points/points.go region=realize
// Realize computes the realization of X with a union-find on the vertices:
// the colimit glues the end 0 of edge e to Src[e] and the end 1 to Tgt[e].
func Realize(X Graph) Realization {
    parent := make([]int, X.V)
    for v := range parent {
        parent[v] = v
    }
    var find func(v int) int
    find = func(v int) int {
        for parent[v] != v {
            parent[v] = parent[parent[v]]
            v = parent[v]
        }
        return v
    }
    comps := X.V
    for e := range X.Src {
        a, b := find(X.Src[e]), find(X.Tgt[e])
        if a != b {
            parent[a] = b
            comps--
        }
    }
    E := len(X.Src)
    return Realization{Vertices: X.V, Edges: E, Components: comps, Loops: E - X.V + comps}
}
```

::: figure fig:gmor-tensor {fig=f10-gmor-tensor width=0.9}
Bên trái: một đồ thị và hiện thực của nó, một điểm cho mỗi đỉnh và một đoạn cho mỗi cạnh. Bên phải: hình vuông $[0, 1] \times [0, 1]$, tích của hiện thực của cạnh $\mathsf{y}(E)$ với chính nó. Hiện thực của đồ thị tích $\mathsf{y}(E) \times \mathsf{y}(E)$ nằm bên trong hình vuông, gồm đường chéo và hai góc còn lại. Chương trình đếm các thành phần liên thông bằng một cấu trúc hợp và tìm: hai cho đồ thị bên trái, ba cho đồ thị tích, một cho hình vuông.
:::

## Hàm tử phẳng

::: definition def:gmor-flat (Hàm tử phẳng) {lean="none: chương này không có liên kết với Lean"}
Một hàm tử $A \colon \mathcal{C} \to \mathcal{E}$ là một **hàm tử phẳng** nếu $- \otimes_{\mathcal{C}} A \colon \mathsf{PSh}(\mathcal{C}) \to \mathcal{E}$ bảo toàn các giới hạn hữu hạn. Các hàm tử phẳng và mọi phép biến đổi tự nhiên giữa chúng tạo thành phạm trù con đầy đủ $\mathsf{Flat}(\mathcal{C}, \mathcal{E})$ của phạm trù các hàm tử $\mathcal{C} \to \mathcal{E}$.
:::

Hàm tử biểu diễn được $\mathcal{C}(c, -)$ là phẳng với $\mathcal{E} = \mathsf{Set}$. Hàm tử $P \mapsto P(c)$ bảo toàn các đối giới hạn và gửi $\mathsf{y}(d)$ đến $\mathsf{y}(d)(c)$, tức là đến $\mathcal{C}(c, d)$, giá trị của $\mathcal{C}(c, -)$ tại $d$. Theo phần 3 của @thm:kan-yoneda-extension, $P \otimes_{\mathcal{C}} \mathcal{C}(c, -) \cong P(c)$. Phép lấy giá trị bảo toàn mọi giới hạn.

Với một hàm tử hiệp biến $A \colon \mathcal{C} \to \mathsf{Set}$, *phạm trù các phần tử* $\operatorname{el}(A)$ có các vật $(c, a)$ với $a \in A(c)$. Một mũi tên $f \colon (c, a) \to (d, b)$ là một mũi tên $f \colon c \to d$ với $A(f) a = b$. Một phạm trù $I$ là *đối lọc* nếu $I^{\mathrm{op}}$ là lọc (@def:lim-filtered). Với $A = \mathcal{C}(c, -)$, vật $(c, 1_c)$ là vật đầu trong $\operatorname{el}(A)$: với $(d, g)$, mũi tên duy nhất là $g$, vì $A(h) 1_c = h$. Vậy $\operatorname{el}(\mathcal{C}(c, -))$ là đối lọc. Mục 7.4 chứng minh rằng $A \colon \mathcal{C} \to \mathsf{Set}$ là phẳng khi và chỉ khi $\operatorname{el}(A)$ là đối lọc.

Quan hệ @eq:gmor-tensor-relation có dạng của một đối giới hạn trên $\operatorname{el}(A)^{\mathrm{op}}$. Một mũi tên $f \colon (d, a) \to (c, A(f) a)$ của $\operatorname{el}(A)$ cho ánh xạ $P(c) \to P(d)$, $x \mapsto x \cdot f$. Với các ánh xạ này,
$$ P \otimes_{\mathcal{C}} A = \operatorname{colim}_{(c, a) \in \operatorname{el}(A)^{\mathrm{op}}} P(c) , $$ {#eq:gmor-tensor-elements}
vì cả hai vế đều là $\coprod P(c) \times A(c)$ lấy thương theo cùng một quan hệ.

::: theorem thm:gmor-lex-extension (Hàm tử phẳng trên một phạm trù có các giới hạn hữu hạn) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ có các giới hạn hữu hạn. Một hàm tử $A \colon \mathcal{C} \to \mathcal{E}$ là phẳng khi và chỉ khi nó bảo toàn các giới hạn hữu hạn.
:::

::: proof
*Từ phẳng suy ra bảo toàn các giới hạn hữu hạn.* Theo @thm:kan-yoneda-extension, $A \cong (- \otimes_{\mathcal{C}} A) \circ \mathsf{y}$. Phép nhúng Yoneda bảo toàn các giới hạn, vì $\mathcal{C}(e, \lim_k c_k) = \lim_k \mathcal{C}(e, c_k)$ và các giới hạn của tiền bó được tính tại từng giai đoạn. Một hợp thành của các hàm tử bảo toàn các giới hạn hữu hạn thì bảo toàn chúng.

*Từ bảo toàn các giới hạn hữu hạn suy ra phẳng.* Các giới hạn của bó được tính tại từng giai đoạn (@prop:shfs-limits-colimits), nên mỗi $A_d$ bảo toàn các giới hạn hữu hạn. Khi đó $\operatorname{el}(A_d)$ là đối lọc. Nó khác rỗng, vì $A_d(1) = 1$. Với $(c, a)$ và $(c', a')$, cặp $(a, a')$ nằm trong $A_d(c \times c') = A_d(c) \times A_d(c')$, và các phép chiếu là các mũi tên đến $(c, a)$ và $(c', a')$. Với các mũi tên $f, g \colon (c, a) \to (c', a')$, cho $h \colon e \to c$ là bộ cân bằng của $f$ và $g$. Khi đó $A_d(h)$ là bộ cân bằng của $A_d(f)$ và $A_d(g)$, và $a$ nằm trong nó, nên $a = A_d(h) b$ với $f h = g h$.

Vậy @eq:gmor-tensor-elements là một đối giới hạn lọc, và $P \mapsto P(c)$ bảo toàn các giới hạn hữu hạn. Theo @thm:lim-filtered-commute, $P \mapsto P \otimes A_d$ bảo toàn các giới hạn hữu hạn, với mỗi $d$. Vì các giới hạn hữu hạn của tiền bó được lập tại từng giai đoạn, $T$ bảo toàn các giới hạn hữu hạn. Phép bó hóa bảo toàn các giới hạn hữu hạn (@thm:shfs-sheafification). Theo @eq:gmor-tensor-stage, $- \otimes_{\mathcal{C}} A = \mathbf{a} \circ T$ bảo toàn các giới hạn hữu hạn.
:::

## Cấu xạ hình học vào các tiền bó

::: theorem thm:gmor-diaconescu (Định lý Diaconescu) {lean="none: chương này không có liên kết với Lean"}
Hàm tử
$$ \Phi \colon \mathsf{Geom}(\mathcal{E}, \mathsf{PSh}(\mathcal{C})) \to \mathsf{Flat}(\mathcal{C}, \mathcal{E}) , \qquad \Phi(f) = f^\ast \circ \mathsf{y} , \quad \Phi(\alpha) = \alpha \mathsf{y} , $$
là một tương đương phạm trù. Một nghịch đảo gửi một hàm tử phẳng $A$ đến cấu xạ hình học có ảnh ngược $- \otimes_{\mathcal{C}} A$ và ảnh trực tiếp $X \mapsto \mathcal{E}(A(-), X)$.
:::

::: proof
Với một tiền bó $P$ và $x \in P(c)$, cho $\hat{x} \colon \mathsf{y}(c) \to P$ là ánh xạ của bổ đề Yoneda. Theo @thm:kan-density, các ánh xạ $\hat{x}$ tạo thành một đối nón đối giới hạn $\operatorname{colim}_{\operatorname{el}(P)} \mathsf{y}(c) \cong P$.

*$\Phi$ được định nghĩa tốt.* Cho $f$ là một cấu xạ hình học và $A = f^\ast \mathsf{y}$. Là một liên hợp trái, $f^\ast$ bảo toàn đối giới hạn của @thm:kan-density. Vậy các ánh xạ $f^\ast(\hat{x}) \colon A(c) \to f^\ast P$ tạo thành một đối nón đối giới hạn. Theo nhận xét sau @def:gmor-tensor, chúng cảm sinh một đẳng cấu
$$ \theta^f_P \colon P \otimes_{\mathcal{C}} A \to f^\ast P , $$
tự nhiên theo $P$. Vì $f^\ast$ bảo toàn các giới hạn hữu hạn, $- \otimes_{\mathcal{C}} A$ cũng vậy, và $A$ là phẳng.

*$\Psi$.* Với $A$ phẳng, cho $\Psi(A)$ là cặp $(- \otimes_{\mathcal{C}} A, \mathcal{E}(A(-), -))$. Nó là một phép liên hợp theo @thm:kan-yoneda-extension, và liên hợp trái bảo toàn các giới hạn hữu hạn theo @def:gmor-flat. Một phép biến đổi tự nhiên $\sigma \colon A \Rightarrow B$ cho $\Psi(\sigma)_P \colon P \otimes A \to P \otimes B$, ánh xạ bằng $\sigma_c$ trên bản sao của $A(c)$ có chỉ số $x \in P(c)$. Nó tương thích với bộ đối cân bằng, vì $\sigma_c A(f) = B(f) \sigma_d$.

*$\Phi \Psi \cong 1$.* $\Phi \Psi(A) = \mathsf{y}(-) \otimes_{\mathcal{C}} A$, và đơn vị của @thm:kan-yoneda-extension là một đẳng cấu $A(c) \to \mathsf{y}(c) \otimes A$. Nó gửi $a$ đến lớp của $a$ trong bản sao có chỉ số $1_c$. Đẳng cấu này tự nhiên theo $c$ và theo $A$.

*$\Psi \Phi \cong 1$.* Đẳng cấu $\theta^f \colon \Psi \Phi(f)^\ast \to f^\ast$ là một đẳng cấu của các cấu xạ hình học. Còn phải chỉ ra rằng nó tự nhiên theo $f$. Cho $\alpha \colon f \Rightarrow g$. Trên bản sao của $f^\ast \mathsf{y}(c)$ có chỉ số $x$, ánh xạ $\theta^g_P \circ \Psi \Phi(\alpha)_P$ là $g^\ast(\hat{x}) \circ \alpha_{\mathsf{y}(c)}$, và $\alpha_P \circ \theta^f_P$ là $\alpha_P \circ f^\ast(\hat{x})$. Hai ánh xạ này bằng nhau theo tính tự nhiên của $\alpha$ tại $\hat{x}$. Các bản sao phủ bộ đối cân bằng, nên $\theta^g_P \circ \Psi \Phi(\alpha)_P = \alpha_P \circ \theta^f_P$.

Vậy $\Phi$ và $\Psi$ là các tương đương nghịch đảo của nhau (@def:eqv-equivalence).
:::

Với $\mathcal{E} = \mathsf{Set}$, định lý nói rằng một điểm của $\mathsf{PSh}(\mathcal{C})$ là một hàm tử phẳng $\mathcal{C} \to \mathsf{Set}$. Theo phép tính ở trên, điểm của các đỉnh trong Mục 7.1 là $\mathcal{C}(V, -)$.

::: check chk:gmor-flat
Cho $A \colon \mathbb{G} \to \mathsf{Set}$ là hàm tử hằng có giá trị $1$. Chỉ ra rằng $X \otimes_{\mathbb{G}} A$ là tập các thành phần liên thông của đồ thị $X$. Dùng $\mathsf{y}(E) \times \mathsf{y}(E)$ để chỉ ra rằng $A$ không phẳng.
:::

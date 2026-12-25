---
title: "Số chiều"
source: content/G13-schemes/11-flat-morphisms/03-flm-dimension.md
source_hash: "ea1f4ba7"
translator: agent
reviewed_by: ""
---

## Phép đếm tại một điểm

Phép nổ mặt phẳng có một thớ quá lớn. Định lý của mục này biến “quá lớn” thành một con số.

::: theorem thm:flm-dimension (Các số chiều trong một họ phẳng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to S$ là một cấu xạ phẳng của các lược đồ Noether địa phương, $x \in X$ và $s = f(x)$. Khi đó
$$ \dim\mathcal{O}_{X,x} = \dim\mathcal{O}_{S,s} + \dim\mathcal{O}_{X_s,x} . $$ {#eq:flm-dimension}
:::

::: proof
Vành địa phương của thớ $X_s$ tại $x$ là $\mathcal{O}_{X,x} \otimes_{\mathcal{O}_{S,s}} \kappa(s) = \mathcal{O}_{X,x}/\mathfrak{m}_s\mathcal{O}_{X,x}$ (@eq:fpr-fibre và một phép địa phương hóa). Đồng cấu $\mathcal{O}_{S,s} \to \mathcal{O}_{X,x}$ là một đồng cấu địa phương phẳng của các vành địa phương Noether. Vậy khẳng định là @eq:flt-dimension.
:::

Ba con số này là số chiều của các vành địa phương tại $x$ và $s$, chứ không phải các số chiều toàn cục. Với $xy = t$ và điểm đóng $x = (0, 0)$, chúng là $2 = 1 + 1$. Tại điểm tổng quát của đường thẳng $y = 0$, chúng là $1 = 1 + 0$, vì điểm này là điểm tổng quát của một thành phần của thớ trên $t = 0$.

::: example ex:flm-blow-up (Phép nổ mặt phẳng không phẳng)
Cho $\beta : X \to \mathbb{A}^2_k$ là phép nổ tại gốc tọa độ $o$, với hai bản đồ của @ex:mph-blow-up, và cho $E = \beta^{-1}(o) \cong \mathbb{P}^1_k$. Ta tính hai vế của @eq:flm-dimension tại các điểm $x \in E$ (@fig:flm-dimension).

Điểm đáy luôn là $o$, và $\dim\mathcal{O}_{\mathbb{A}^2,o} = 2$. Cho $x$ là một điểm đóng của $E$. Khi đó $x$ là một điểm đóng của một bản đồ $\mathbb{A}^2_k$, nên $\dim\mathcal{O}_{X,x} = 2$ (@prop:mph-dimension). Thớ là $E$, và $\dim\mathcal{O}_{E,x} = 1$. Nhưng $2 \neq 2 + 1$. Bây giờ cho $x$ là điểm tổng quát của $E$. Trong một bản đồ, $E$ là một đường thẳng trong mặt phẳng, nên $\dim\mathcal{O}_{X,x} = 1$. Vành địa phương của $E$ là một trường, và $1 \neq 2 + 0$. Vậy $\beta$ không phẳng tại bất kỳ điểm nào của $E$. Bên ngoài $E$ nó là một đẳng cấu, và ở đó nó phẳng.
:::

::: figure fig:flm-dimension {fig=g13-flm-dimension width=0.95}
Bên trái: phép nổ trên mặt phẳng, với thớ $E$ trên gốc tọa độ. Bên phải: phép đếm tại một điểm đóng của $E$. Cột của nguồn có chiều cao $2$. Một cấu xạ phẳng sẽ cần tổng $2 + 1$ của đáy và thớ.
:::

Với một cấu xạ bất kỳ của các lược đồ Noether địa phương, vế trái của @eq:flm-dimension không vượt quá vế phải (@prop:kpit-fibre-dimension). Vậy một thớ có thể quá lớn, nhưng không bao giờ quá nhỏ.

## Các thớ có cùng số chiều

Với các lược đồ trên một trường, ta có thể loại các vành địa phương khỏi phát biểu. Nhớ lại rằng $\dim_x X$ là số chiều lớn nhất của một thành phần đi qua $x$ (@eq:mph-local-dimension).

::: corollary cor:flm-equal-dimension (Mọi thớ có cùng số chiều) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ và $S$ là các lược đồ bất khả quy kiểu hữu hạn trên một trường $k$, và cho $f : X \to S$ là một $k$-cấu xạ phẳng. Khi đó
$$ \dim_x X_{f(x)} = \dim X - \dim S \quad\text{với mọi } x \in X . $$ {#eq:flm-equal-dimension}
Vậy mỗi thành phần của mỗi thớ khác rỗng có số chiều $\dim X - \dim S$.
:::

::: proof
Cho $s = f(x)$. Theo @eq:mph-dimension-at-point cho $X$ trên $k$, cho $S$ trên $k$ và cho $X_s$ trên $\kappa(s)$, ta có
$$ \begin{aligned} \dim X &= \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x), \\ \dim S &= \dim\mathcal{O}_{S,s} + \operatorname{trdeg}_k\kappa(s), \\ \dim_x X_s &= \dim\mathcal{O}_{X_s,x} + \operatorname{trdeg}_{\kappa(s)}\kappa(x) . \end{aligned} $$
Lấy dòng thứ nhất trừ đi dòng thứ hai. Theo @thm:flm-dimension, hiệu của các số chiều địa phương là $\dim\mathcal{O}_{X_s,x}$. Hiệu của các bậc siêu việt là $\operatorname{trdeg}_{\kappa(s)}\kappa(x)$, vì chúng cộng lại trong các tháp. Vậy kết quả là dòng thứ ba. Với khẳng định cuối cùng, lấy $x$ là điểm tổng quát của một thành phần của thớ.
:::

Hãy so sánh điều này với @thm:mph-fibre-dimension. Ở đó $f$ là một cấu xạ bất kỳ với ảnh trù mật, và số chiều $\dim X - \dim S$ chỉ là một cận dưới, với đẳng thức trên một tập mở. Tính phẳng cho đẳng thức ở mọi nơi.

Chiều ngược lại sai. Phép chuẩn hóa của đường cong có điểm nút có các thớ với số chiều $0 = 1 - 1$, nhưng nó không phẳng (@exr:flm-node). Nếu đáy là chính quy và nguồn không quá xấu thì chiều ngược lại đúng. Đó là @exr:flm-miracle, và nó bao gồm mọi cấu xạ giữa các đa tạp trơn.

::: check chk:flm-dimension
1. Tính ba con số của @eq:flm-dimension cho $\mathbb{A}^1_{\mathbb{Z}} \to \operatorname{Spec}\mathbb{Z}$ tại điểm $(5, x^2 + 2)$ và tại điểm $(x)$.
2. Cho $S$ là mặt phẳng và $i : \operatorname{Spec} k \to S$ là phép nhúng đóng của gốc tọa độ. Những con số nào vi phạm định lý?
3. Thớ nào của $\mathbb{A}^3_k \to \mathbb{A}^2_k$, $(x, y, z) \mapsto (1 + xy, x + z + xyz)$, là rỗng? Số chiều của các thớ khác trên các điểm đóng với tọa độ trong $k$ là bao nhiêu? Một cấu xạ phẳng $\mathbb{A}^3_k \to \mathbb{A}^2_k$ trên $k$ có thể có một thớ với số chiều $2$ không?
4. Chứng minh của @cor:flm-equal-dimension dùng giả thiết $X$ bất khả quy ở đâu? Cho một họ phẳng trên một đường thẳng với các thớ có các thành phần với các số chiều khác nhau.
:::

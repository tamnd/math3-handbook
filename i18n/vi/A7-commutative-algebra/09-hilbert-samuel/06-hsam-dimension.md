---
title: "Định lý chiều"
source: content/A7-commutative-algebra/09-hilbert-samuel/06-hsam-dimension.md
source_hash: "90bdf5f6"
translator: agent
reviewed_by: ""
---

Còn lại một cạnh của tam giác: một vành có số chiều $d$ có một iđêan định nghĩa với $d$ phần tử sinh. Chương 7 đã chứng minh điều này, như định lý đảo của định lý độ cao. Chứng minh đó dùng các iđêan nguyên tố tối tiểu, lũy thừa ký hiệu và tránh nguyên tố, chứ không dùng hàm Hilbert nào, nên lập luận dưới đây không luẩn quẩn.

::: theorem thm:hsam-dimension (Định lý chiều cho vành địa phương)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether. Khi đó
$$ \dim A = d(A) = \delta(A) . $$
:::

::: proof
Theo @prop:hsam-dim-le-d và @prop:hsam-d-le-delta, $\dim A \le d(A) \le \delta(A)$, và các số này là hữu hạn. Còn phải chỉ ra rằng $\delta(A) \le \dim A$. Đặt $d = \dim A$. Đây là độ cao của $\mathfrak{m}$, vì mọi iđêan nguyên tố của $A$ đều nằm trong $\mathfrak{m}$. Theo @thm:kpit-converse, có $x_1, \dots, x_d \in \mathfrak{m}$ sao cho $\mathfrak{m}$ là tối tiểu trong các iđêan nguyên tố chứa $\mathfrak{q} = (x_1, \dots, x_d)$. Mọi iđêan nguyên tố đều nằm trong $\mathfrak{m}$, nên $\mathfrak{m}$ là iđêan nguyên tố duy nhất chứa $\mathfrak{q}$. Do đó $\mathfrak{q}$ là một iđêan định nghĩa với $d$ phần tử sinh, và $\delta(A) \le d$. Với $d = 0$, điều này nói rằng $\mathfrak{q} = 0$ là một iđêan định nghĩa.
:::

::: lean thm:hsam-dimension
:::

Đây là **định lý chiều cho vành địa phương**. Nó có ba công dụng. Một iđêan định nghĩa chặn trên số chiều, một xích iđêan nguyên tố chặn dưới số chiều, và một phép đếm cho giá trị chính xác. Với $R = k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$, số đếm của @prop:hsam-hypersurface-lengths có bậc $r$, nên $\dim R = r$. Với một siêu mặt $R/(f)$ đi qua gốc tọa độ, số đếm có bậc $r - 1$, vì hiệu của hai hệ số nhị thức làm mất hạng tử cao nhất.

Định lý cũng giải thích nhận xét của @sec:hsam-opening. Cho $S$ là một vành phân bậc với $S_0 = k$, được sinh bởi hữu hạn phần tử của $S_1$, và cho $A$ là địa phương hóa của nó tại $S_+$. Theo @lem:hsam-vertex và @eq:hsam-sum, $\ell(A/\mathfrak{m}^n) = \sum_{i < n} H_S(i)$. Nếu $P_S = 0$, thì $S_n = 0$ với $n$ đủ lớn, nên $A$ có độ dài hữu hạn và $\dim A = 0$. Khi đó chuỗi là một đa thức, với cực điểm cấp $0$. Nếu $P_S \ne 0$, thì @lem:hsam-difference cho
$$ \dim A = d(A) = \deg P_S + 1 , $$ {#eq:hsam-vertex-dimension}
và theo @thm:hsam-hilbert, đây là cấp $c$ của cực điểm của $\operatorname{HS}_S(t)$ tại $t = 1$. Với đường bậc ba xoắn, $P_S = 3n + 1$, nên nón trên đường cong này là một mặt: vành địa phương của nó tại đỉnh có số chiều $2$.

Theo bổ đề Nakayama, $\mathfrak{m}$ được sinh bởi $\dim_k \mathfrak{m}/\mathfrak{m}^2$ phần tử và không thể ít hơn (A6, @prop:jrad-minimal-generators). Vậy
$$ \dim A = \delta(A) \le \dim_k \mathfrak{m}/\mathfrak{m}^2 . $$ {#eq:hsam-embedding}
Các vành mà ở đó có đẳng thức là chủ đề của Chương 11.

## Môđun

::: corollary cor:hsam-module-dimension (Sự tăng trưởng của một môđun)
Cho $M \ne 0$ là một $A$-môđun hữu hạn sinh với linh hóa tử $I = \{a \in A : aM = 0\}$. Khi đó $d(M) = \dim A/I$.
:::

::: proof
Đặt $B = A/I$. Khi đó $M$ là một $B$-môđun, và các lũy thừa của $\mathfrak{m}$ và của iđêan tối đại của $B$ tác động lên nó theo cùng một cách. Cho $u_1, \dots, u_s$ sinh ra $M$. Toàn cấu $B^s \to M$ cho $\ell(M/\mathfrak{m}^nM) \le s\,\ell(B/\mathfrak{m}^nB)$, nên $d(M) \le d(B)$. Ánh xạ $B \to M^s$, $b \mapsto (bu_1, \dots, bu_s)$, là đơn ánh, vì chỉ có $0 \in B$ triệt tiêu toàn bộ $M$. Theo @lem:hsam-additive, $d(B) \le d(M^s) = d(M)$. Cuối cùng, $d(B) = \dim B$ theo @thm:hsam-dimension.
:::

::: lean cor:hsam-module-dimension
:::

## Đầy đủ hóa

::: corollary cor:hsam-completion (Đầy đủ hóa bảo toàn số chiều)
Cho $\hat{A}$ là đầy đủ hóa $\mathfrak{m}$-adic của $A$. Khi đó $\dim \hat{A} = \dim A$, và $A$ và $\hat{A}$ có cùng hàm Hilbert-Samuel.
:::

::: proof
Vành $\hat{A}$ là Noether theo @thm:acmp-noetherian. Theo @prop:acmp-local, nó là vành địa phương với iđêan tối đại $\mathfrak{m}\hat{A}$, và lũy thừa bậc $n$ của iđêan này là $\mathfrak{m}^n\hat{A}$. Theo @prop:acmp-complete,
$$ \hat{A}/\mathfrak{m}^n\hat{A} \cong A/\mathfrak{m}^n \qquad \text{với mọi } n \ge 1 . $$
Mọi $\hat{A}$-môđun con của $\hat{A}/\mathfrak{m}^n\hat{A}$ đều là một $A$-môđun con, và ngược lại, vì ánh xạ $A \to \hat{A}/\mathfrak{m}^n\hat{A}$ là toàn ánh. Vậy các độ dài trùng nhau với mọi $n$, và $d(\hat{A}) = d(A)$. Theo @thm:hsam-dimension, các số chiều trùng nhau.
:::

::: lean cor:hsam-completion
:::

Như vậy $\dim k[[x_1, \dots, x_r]] = r$ và $\dim \mathbb{Z}_p = 1$. Trong đầy đủ hóa, đường cong nút $y^2 = x^2(1 + x)$ tách thành hai nhánh nếu $2 \ne 0$ trong $k$, nhưng số chiều của nó vẫn là $1$.

## Một phương trình

::: proposition prop:hsam-hypersurface (Chia cho một phần tử)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether và $f \in \mathfrak{m}$.

1. Ta có $\dim A - 1 \le \dim A/(f) \le \dim A$.
2. Ta có $\dim A/(f) = \dim A - 1$ khi và chỉ khi $f$ không nằm trong iđêan nguyên tố $\mathfrak{p}$ nào với $\dim A/\mathfrak{p} = \dim A$.
3. Nếu $f$ là một phần tử không là ước của không, thì $\dim A/(f) = \dim A - 1$.
:::

::: proof
1. Các iđêan nguyên tố của $A/(f)$ là các iđêan nguyên tố của $A$ chứa $f$, và điều này cho bất đẳng thức thứ hai. Với bất đẳng thức thứ nhất, đặt $B = A/(f)$ và $j = \delta(B)$. Cho $y_1, \dots, y_j \in \mathfrak{m}$ có ảnh là các phần tử sinh của một iđêan định nghĩa của $B$. Khi đó $A/(y_1, \dots, y_j, f)$ là vành Artin. Vậy $\delta(A) \le j + 1$, và @thm:hsam-dimension cho $A$ và cho $B$ kéo theo khẳng định.
2. Nếu một iđêan $\mathfrak{p}$ như vậy chứa $f$, thì $\dim A/(f) \ge \dim A/\mathfrak{p} = \dim A$. Ngược lại, cho $\dim A/(f) = \dim A$. Một xích có độ dài này trong $A/(f)$ bắt đầu tại một iđêan nguyên tố $\mathfrak{p}$ của $A$ chứa $f$, và $\dim A/\mathfrak{p} = \dim A$. Cùng với phần 1, đây chính là khẳng định.
3. Một iđêan nguyên tố $\mathfrak{p}$ với $\dim A/\mathfrak{p} = \dim A$ là tối tiểu, vì một iđêan nguyên tố nhỏ hơn sẽ tạo ra một xích dài hơn. Một iđêan nguyên tố tối tiểu là một iđêan nguyên tố liên kết của $A$ (@thm:pdec-ass-supp), nên mọi phần tử của nó đều là ước của không (@thm:pdec-zero-divisors). Vậy $f \notin \mathfrak{p}$, và phần 2 áp dụng được.
:::

::: lean prop:hsam-hypersurface
:::

Mệnh đề đảo của phần 3 sai. Cho $A$ là vành địa phương của $k[x, y]/(x^2, xy)$ tại gốc tọa độ. Iđêan nguyên tố tối tiểu duy nhất của nó là $(x)$, và $\dim A = 1$. Phần tử $y$ là một ước của không, vì $xy = 0$, nhưng nó không nằm trong $(x)$, và $\dim A/(y) = 0$. Giả thiết $f \in \mathfrak{m}$ cũng quan trọng. Với một phần tử khả nghịch $f$, thương là vành không, có số chiều $-\infty$.

::: check chk:hsam-dimension
1. Tìm số chiều của vành địa phương của $k[x, y, z]/(xy, xz)$ tại gốc tọa độ, và của các thương của nó theo $x$, theo $y$ và theo $x - y$.
2. Cho $f, g \in k[x, y, z]$ triệt tiêu tại gốc tọa độ. Chứng minh rằng vành địa phương của $k[x, y, z]/(f, g)$ tại gốc tọa độ có số chiều ít nhất là $1$.
3. Phát biểu @eq:hsam-embedding cho cận nào của $\dim A$ với đường cong nút, và ở đó có đẳng thức không?
:::

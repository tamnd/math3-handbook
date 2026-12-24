---
title: "Những nhóm nào là amenable?"
source: content/G17-geometric-group-theory/07-amenability/05-amen-closure.md
source_hash: "29a191aa"
translator: agent
reviewed_by: ""
---

Để kiểm tra một nhóm bằng các tập hữu hạn, ta cần một hình ảnh tốt về nhóm. Với các độ đo, ta có thể dựng các nhóm amenable mới từ các nhóm cũ mà không cần hình ảnh nào.

::: theorem thm:amen-closure (Các tính chất đóng)
Cho $G$ là một nhóm.

1. Nếu $G$ là amenable, thì mỗi nhóm con $H$ của $G$ là amenable.
2. Nếu $G$ là amenable và $N$ là một nhóm con chuẩn tắc, thì $G/N$ là amenable.
3. Nếu $N$ là một nhóm con chuẩn tắc, và $N$ cùng $G/N$ là amenable, thì $G$ là amenable.
4. Cho $G$ là hợp của các nhóm con amenable sao cho hai nhóm con bất kỳ trong số đó nằm trong một nhóm con thứ ba. Khi đó $G$ là amenable.
:::

::: proof
Trong các phần 1 và 2, cho $\mu$ là một độ đo bất biến trên $G$.

*1.* Chọn một tập $R$ có đúng một phần tử trong mỗi lớp kề $Hx$, nên mỗi phần tử của $G$ là $yr$ với $y \in H$ và $r \in R$ duy nhất. Với $A \subseteq H$, đặt $\nu(A) = \mu(AR)$. Nếu các tập $A, A' \subseteq H$ rời nhau, thì các tập $AR$ và $A'R$ rời nhau. Ta cũng có $HR = G$ và $(hA)R = h(AR)$. Vậy $\nu$ là một độ đo bất biến trên $H$.

*2.* Cho $\pi \colon G \to G/N$ là phép chiếu. Khi đó $\nu(B) = \mu(\pi^{-1}(B))$ là một độ đo bất biến trên $G/N$, vì $\pi^{-1}(\pi(g)B) = g\pi^{-1}(B)$.

*3.* Cho $\nu$ và $\lambda$ là các độ đo bất biến trên $N$ và $G/N$. Với $A \subseteq G$ và $g \in G$, đặt $f_A(g) = \nu(g^{-1}A \cap N)$, tức là phần của lớp kề $gN$ mà $A$ chiếm. Với $n \in N$ ta có $(gn)^{-1}A \cap N = n^{-1}(g^{-1}A \cap N)$, nên $f_A(gn) = f_A(g)$. Do đó $f_A$ là một hàm bị chặn xác định trên $G/N$, và ta định nghĩa
$$ \mu(A) = \int_{G/N} f_A \, d\lambda . $$ {#eq:amen-extension}
Nếu $A$ và $A'$ rời nhau, thì $f_{A \cup A'} = f_A + f_{A'}$, nên $\mu$ cộng tính, và $f_G = 1$ cho $\mu(G) = 1$. Với $u \in G$ ta có $f_{uA}(g) = \nu(g^{-1}uA \cap N) = f_A(u^{-1}g)$. Theo @lem:amen-integral, tích phân của hàm này trên $G/N$ bằng tích phân của $f_A$. Vậy $\mu(uA) = \mu(A)$.

*4.* Cho $K$ là một nhóm con hữu hạn sinh của $G$. Mỗi phần tử sinh của nó nằm trong một trong các nhóm con đã cho, nên tất cả chúng nằm trong một nhóm con chung. Theo phần 1, nhóm $K$ là amenable. Bây giờ dùng @prop:amen-local.
:::

::: corollary cor:amen-solvable (Các nhóm giải được)
Mỗi nhóm giải được là amenable. Tổng quát hơn, một nhóm là amenable nếu nó có một nhóm con giải được có chỉ số hữu hạn.
:::

::: proof
Một nhóm abel hữu hạn sinh có tăng trưởng đa thức, nên nó là amenable (@prop:amen-growth). Theo @prop:amen-local, mỗi nhóm abel là amenable. Một nhóm giải được có một dãy $G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = 1$ trong đó mỗi $G_{i+1}$ chuẩn tắc trong $G_i$ với nhóm thương abel (@def:solv-solvable). Đi từ $G_n$ lên $G_0$ bằng phần 3 của @thm:amen-closure.

Cho $H$ là một nhóm con giải được có chỉ số hữu hạn trong $G$. Giao $N$ của các liên hợp $gHg^{-1}$ là chuẩn tắc, và nó có chỉ số hữu hạn vì có hữu hạn liên hợp. Nó giải được, vì nó là một nhóm con của $H$ (@thm:solv-closure). Nhóm hữu hạn $G/N$ là amenable, nên $G$ là amenable.
:::

::: corollary cor:amen-free-subgroup (Các nhóm con tự do)
Một nhóm có một nhóm con tự do hạng $2$ thì không amenable.
:::

::: proof
Nếu không, $F_2$ sẽ là amenable theo phần 1 của @thm:amen-closure, nhưng $h = 2$ với $F_2$ (@ex:amen-first).
:::

::: example ex:amen-list (Các nhóm mà ta đã biết)
Nhóm người thắp đèn $L_2$ và $BS(1, 2)$ là các nhóm giải được, nên chúng là amenable. Với $L_2$ ta đã thấy các tập, và với $BS(1, 2)$ bạn tìm chúng trong @exr:amen-solvable-sets. Hai nhóm này có tăng trưởng theo hàm mũ. Nhóm $SL(2, \mathbb{Z})$ có một nhóm con tự do hạng $2$ (@ex:hypg-sanov), nên nó không amenable. Điều tương tự đúng cho mỗi nhóm hyperbolic vô hạn không chứa $\mathbb{Z}$ như một nhóm con có chỉ số hữu hạn (@thm:hypg-free-subgroup). Một ví dụ là nhóm cơ bản của một mặt đóng có giống ít nhất là $2$.
:::

## Các nhóm sơ cấp

Ta được những nhóm nào, nếu ta bắt đầu từ các nhóm amenable đơn giản nhất và chỉ dùng bốn phép dựng này?

::: definition def:amen-elementary (Nhóm amenable sơ cấp)
Ta gọi một lớp nhóm là đóng nếu nó thỏa mãn hai điều kiện sau. Lớp này chứa mọi nhóm đẳng cấu với các nhóm của nó, và mọi nhóm con, nhóm thương và mở rộng của các nhóm ấy. Nó cũng chứa mọi hợp của các nhóm ấy như trong phần 4 của @thm:amen-closure. Một **nhóm amenable sơ cấp** là một nhóm thuộc mỗi lớp đóng chứa mọi nhóm hữu hạn và mọi nhóm abel.
:::

Các nhóm amenable tạo thành một lớp như vậy, nên mỗi nhóm amenable sơ cấp là amenable. Các nhóm giải được là amenable sơ cấp. Có phải mỗi nhóm amenable đều là amenable sơ cấp không? Năm 1957, Day nhận xét rằng điều này chưa được biết [@day1957]. Câu trả lời là không: nhóm Grigorchuk $\mathfrak{G}$ là amenable do sự tăng trưởng của nó. Nhưng một nhóm amenable sơ cấp hữu hạn sinh mà mỗi phần tử có cấp hữu hạn thì hữu hạn, trong khi $\mathfrak{G}$ là một nhóm vô hạn thuộc loại này (@thm:grow-grigorchuk). Trong @exr:amen-chou có chứng minh. Trong @fig:amen-map, các lớp được xếp theo thứ tự.

::: figure fig:amen-map {fig=g17-amen-map width=1.0}
Các lớp nhóm hữu hạn sinh, mỗi lớp nằm trong lớp tiếp theo, với một ví dụ không thuộc lớp trước đó. Bên phải đường thẳng là các nhóm không amenable. Hầu hết các nhóm như vậy mà ta biết có một nhóm con tự do hạng $2$, và Mục 7.8 có một số nhóm không có nhóm con như thế. Nhóm $A_5 \wr \mathbb{Z}$ là nhóm người thắp đèn với các đèn trong $A_5$ thay cho $\mathbb{Z}/2$, và $B(2, 665)$ là một nhóm của Adian trong Mục 7.8.
:::

::: check chk:amen-closure
1. Nhóm mọi hoán vị của $\mathbb{N}$ chỉ dời chỗ hữu hạn số có amenable không? Nó có hữu hạn sinh không?
2. Cho $G$ là hợp của một dãy tăng các nhóm đều không amenable. Có phải $G$ luôn không amenable không?
3. Trong phần 3 của định lý, cho $G = \mathbb{Z}$ và $N = 2\mathbb{Z}$. Theo @eq:amen-extension, tập các bội của $4$ có độ đo bằng bao nhiêu?
:::

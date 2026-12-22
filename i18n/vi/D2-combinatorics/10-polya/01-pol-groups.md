---
title: Nhóm hoán vị
source: content/D2-combinatorics/10-polya/01-pol-groups.md
source_hash: "3184d60c"
translator: agent
reviewed_by: ""
---

Một phép đối xứng của một vật hoán vị các phần của nó. Một phép quay của hình lập phương hoán vị 6 mặt của nó, một lần xoay vòng cổ hoán vị các vị trí của các hạt, và một phép đánh nhãn lại các đỉnh của một đồ thị hoán vị các cặp đỉnh của nó. Các phép đối xứng của một vật có hai tính chất: hai phép đối xứng thực hiện nối tiếp nhau cho một phép đối xứng, và mỗi phép đối xứng đều có thể được hoàn tác. Mục này biến hai tính chất đó thành một định nghĩa, và chứng minh một sự kiện về các tập như vậy mà chương cần.

## Nhóm hoán vị

Như trong D1, một [[permutation|hoán vị]] của một tập hữu hạn $X$ là một song ánh $X \to X$. Ta viết $g h$ cho hợp thành $g \circ h$, áp dụng $h$ trước, và $e$ cho phép đồng nhất.

::: definition def:pol-permutation-group (Nhóm hoán vị)
Một **nhóm hoán vị** trên một tập hữu hạn $X$ là một tập khác rỗng $G$ gồm các hoán vị của $X$ sao cho $g h \in G$ và $g^{-1} \in G$ với mọi $g, h \in G$.
:::

::: lean def:pol-permutation-group
:::

Nếu $g \in G$, thì $e = g g^{-1} \in G$. Vậy mỗi nhóm hoán vị đều chứa phép đồng nhất. Số phần tử $\lvert G \rvert$ của nó là cấp của nó. Bốn ví dụ xuyên suốt chương.

1. [Nhóm cyclic]{.idx} $C_n$ trên các vị trí $\{0, 1, \dots, n - 1\}$ gồm $n$ phép xoay $\rho^r : i \mapsto i + r \pmod{n}$, với $0 \le r < n$. Vì $\rho^r \rho^s = \rho^{r+s}$ và $(\rho^r)^{-1} = \rho^{n-r}$, nó là một nhóm hoán vị cấp $n$.
2. [Nhóm nhị diện]{.idx} $D_n$ trên cùng các vị trí đó gồm $n$ phép xoay và $n$ phép phản xạ $\tau_r : i \mapsto r - i \pmod{n}$. Đặt các vị trí tại các đỉnh của một đa giác đều $n$ cạnh. Khi đó các phép xoay là các phép quay của nó và các $\tau_r$ là các ảnh đối xứng gương của nó. Bạn có thể kiểm tra rằng $\tau_r \tau_s = \rho^{r-s}$, $\tau_r \rho^s = \tau_{r-s}$ và $\rho^s \tau_r = \tau_{r+s}$, nên $D_n$ là một nhóm hoán vị cấp $2n$.
3. [Nhóm đối xứng]{.idx} $S_n$ gồm tất cả $n!$ hoán vị của $[n]$.
4. Các phép quay của một hình lập phương tạo thành một nhóm hoán vị trên 6 mặt của nó, trên 8 đỉnh của nó và trên 12 cạnh của nó. Ta tìm cấp của nhóm này ở dưới.

## Tác động, quỹ đạo và nhóm con ổn định

Một cách tô màu các mặt của một hình lập phương không phải là một mặt, nhưng một phép quay cũng di chuyển nó. Vậy ta cần một nhóm hoán vị một tập hợp và di chuyển các phần tử của một tập hợp thứ hai.

Cho $G$ là một nhóm hoán vị trên $X$, và cho $Y$ là một tập hữu hạn. Giả sử mỗi $g \in G$ cho một hoán vị $y \mapsto g \cdot y$ của $Y$, với $(g h) \cdot y = g \cdot (h \cdot y)$ với mọi $g, h \in G$ và $y \in Y$. Khi đó ta nói $G$ tác động lên $Y$. Vì $e \cdot y = e \cdot (e \cdot y)$ và $y \mapsto e \cdot y$ là một song ánh, $e \cdot y = y$. Khi đó $g^{-1} \cdot (g \cdot y) = e \cdot y = y$, nên $g^{-1}$ cũng hoàn tác $g$ trên $Y$.

Ví dụ đầu tiên là $Y = X$, với $g \cdot x = g(x)$. Ví dụ thứ hai là tập $Y$ các cách tô màu của $X$. Một cách tô màu là một ánh xạ $f : X \to K$ vào một tập hữu hạn $K$ các màu, và ta đặt
$$ g \cdot f = f \circ g^{-1} . $$ {#eq:pol-colouring-action}
Màu của $g \cdot f$ tại điểm $g(x)$ là màu của $f$ tại $x$, nên $g$ mang các màu đi cùng với các điểm. Quy tắc $(g h) \cdot f = f \circ h^{-1} \circ g^{-1} = g \cdot (h \cdot f)$ đúng, và phép lấy nghịch đảo trong @eq:pol-colouring-action có mặt để nó đúng.

Cho $G$ tác động lên $Y$. [Quỹ đạo]{.idx} của $y \in Y$ là tập $G \cdot y = \{ g \cdot y : g \in G \}$, và [nhóm con ổn định]{.idx} của nó là tập $G_y = \{ g \in G : g \cdot y = y \}$. Viết $y \sim y'$ khi $y' = g \cdot y$ với một $g \in G$ nào đó. Quan hệ này phản xạ, vì $e \cdot y = y$. Nó đối xứng, vì $y = g^{-1} \cdot y'$. Nó bắc cầu, vì $g' \cdot (g \cdot y) = (g' g) \cdot y$. Vậy nó là một quan hệ tương đương, và các quỹ đạo là các lớp của nó. Các quỹ đạo chia $Y$ thành các phần rời nhau, và đếm sai khác đối xứng nghĩa là đếm các quỹ đạo.

Với các cách tô màu hình lập phương, hai cách tô nằm trong cùng một quỹ đạo khi và chỉ khi có một phép quay đưa cách này thành cách kia. 10 hình lập phương của @fig:pol-opening là mỗi quỹ đạo một cách tô. Với các từ độ dài $n$ trên $k$ chữ cái, một phép xoay $\rho$ của các vị trí tác động theo @eq:pol-colouring-action và dời mỗi chữ đi một vị trí. Các quỹ đạo là các vòng cổ của D1 và Chương 7.

## Định lý quỹ đạo-nhóm con ổn định

@fig:pol-necklace-orbits cho thấy 16 từ nhị phân độ dài 4 dưới các phép xoay của $C_4$. Các quỹ đạo có 1, 4, 4, 2, 4 và 1 từ. Nhóm con ổn định của $0000$ là toàn bộ $C_4$. Nhóm con ổn định của $0101$ là $\{ e, \rho^2 \}$, và nhóm con ổn định của $0011$ là $\{ e \}$. Trong mỗi quỹ đạo, cỡ của quỹ đạo nhân với cỡ của một nhóm con ổn định bằng 4.

::: figure fig:pol-necklace-orbits {fig=d2-pol-necklace-orbits width=1.0}
16 từ nhị phân độ dài 4 trong 6 quỹ đạo của các phép xoay. Mỗi cột là một quỹ đạo, với số từ của nó ở trên cùng và các phép xoay giữ cố định một từ của nó ở dưới cùng. Các cột tô màu là các quỹ đạo có nhóm con ổn định 1 phần tử. Trong mỗi cột, tích của hai số bằng $\lvert C_4 \rvert = 4$.
:::

::: theorem thm:pol-orbit-stabilizer (Định lý quỹ đạo-nhóm con ổn định)
Cho một nhóm hoán vị $G$ tác động lên một tập hữu hạn $Y$, và cho $y \in Y$. Khi đó nhóm con ổn định $G_y$ là một nhóm hoán vị, và
$$ \lvert G \cdot y \rvert \cdot \lvert G_y \rvert = \lvert G \rvert . $$
:::

::: proof
Nếu $g \cdot y = y$ và $h \cdot y = y$, thì $(g h) \cdot y = g \cdot y = y$, và $g^{-1} \cdot y = g^{-1} \cdot (g \cdot y) = y$. Vậy $G_y$ đóng với phép nhân và phép lấy nghịch đảo, và nó chứa $e$.

Phân loại các phần tử của $G$ theo điểm $g \cdot y$ của quỹ đạo. Cố định $z = g_0 \cdot y$ trong quỹ đạo. Nếu $g \cdot y = z$, thì $(g_0^{-1} g) \cdot y = g_0^{-1} \cdot z = y$, nên $g_0^{-1} g \in G_y$ và $g = g_0 h$ với $h \in G_y$. Ngược lại, $(g_0 h) \cdot y = g_0 \cdot y = z$ với mọi $h \in G_y$. Ánh xạ $h \mapsto g_0 h$ là đơn ánh, nên có đúng $\lvert G_y \rvert$ phần tử của $G$ đưa $y$ đến $z$. Mỗi điểm trong $\lvert G \cdot y \rvert$ điểm của quỹ đạo nhận đúng số phần tử này, và mọi phần tử của $G$ đưa $y$ đến một trong các điểm đó.
:::

::: lean thm:pol-orbit-stabilizer
:::

Định lý tìm ra cấp của nhóm các phép quay của một hình lập phương. Một phép quay có thể đưa mặt trên đến mỗi mặt trong 6 mặt, nên quỹ đạo của mặt trên có 6 phần tử. Một phép quay giữ mặt trên tại chỗ thì cũng giữ mặt dưới, nên nó quay hình lập phương quanh trục thẳng đứng một góc $0$, $90$, $180$ hoặc $270$ độ. Nhóm con ổn định của mặt trên có 4 phần tử, và nhóm có $6 \cdot 4 = 24$ phần tử.

Định lý cũng giải thích vì sao phép chia thất bại trong D1. Nếu $G$ tác động lên $Y$ và mỗi nhóm con ổn định đều là $\{e\}$, thì mỗi quỹ đạo có $\lvert G \rvert$ phần tử, và có $\lvert Y \rvert / \lvert G \rvert$ quỹ đạo. Một cách xếp $n$ người quanh một bàn tròn chỉ được $e$ giữ cố định, nên phép chia đúng ở đó. Một từ như $0101$ có nhóm con ổn định lớn hơn và quỹ đạo nhỏ hơn, và phép chia thất bại.

::: check chk:pol-groups
1. Chứng tỏ rằng tập gồm các phép xoay $\rho^0$ và $\rho^3$ của các vị trí $\{0, \dots, 5\}$ là một nhóm hoán vị, và tìm quỹ đạo và nhóm con ổn định của từ $001001$ dưới toàn bộ $C_6$.
2. Tìm quỹ đạo và nhóm con ổn định của từ $0110$ dưới $D_4$, và kiểm tra @thm:pol-orbit-stabilizer.
3. Dùng @thm:pol-orbit-stabilizer để tìm số các phép quay của một tứ diện đều.
:::

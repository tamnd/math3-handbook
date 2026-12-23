---
title: "Mã đối ngẫu"
source: content/D5-coding-theory/02-linear-codes/04-lcod-dual.md
source_hash: "4984086d"
translator: agent
reviewed_by: ""
---

Các hàng của một ma trận kiểm tra cũng là các vectơ của $\mathbb{F}_q^n$, nên chúng sinh ra một mã tuyến tính.

## Mã của các phép kiểm tra chẵn lẻ

Với $x, y \in \mathbb{F}_q^n$, gọi $x \cdot y = x_1 y_1 + \dots + x_n y_n \in \mathbb{F}_q$ là [[dot-product|tích vô hướng]]. Nó là một [[bilinear-form|dạng song tuyến tính]] đối xứng, và nó [[nondegenerate-form|không suy biến]] (@def:form-nondegenerate): nếu $x \cdot y = 0$ với mọi $y$ thì $x_i = x \cdot e_i = 0$ với mỗi $i$, trong đó $e_i$ là từ có đúng một chữ số 1 ở vị trí $i$.

::: definition def:lcod-dual (Mã đối ngẫu)
**Mã đối ngẫu** của một mã tuyến tính $C \subseteq \mathbb{F}_q^n$ là tập $C^{\perp}$ gồm mọi $x \in \mathbb{F}_q^n$ có $x \cdot c = 0$ với mọi $c \in C$.
:::

::: lean def:lcod-dual
:::

Nó là một không gian con, vì $x \cdot c$ tuyến tính theo $x$. Do tính tuyến tính theo $c$, chỉ cần kiểm tra các hàng $g_1, \dots, g_k$ của một ma trận sinh. Vậy $C^{\perp}$ là không gian null của $G$: một ma trận sinh của $C$ là một danh sách các phép kiểm tra chẵn lẻ cho $C^{\perp}$.

::: theorem thm:lcod-dual-dimension (Số chiều của mã đối ngẫu)
Cho $C$ là một mã $[n, k]_q$. Khi đó $\dim C^{\perp} = n - k$. Với $1 \le k < n$, một ma trận sinh của $C$ là một ma trận kiểm tra chẵn lẻ của $C^{\perp}$, và một ma trận kiểm tra chẵn lẻ của $C$ là một ma trận sinh của $C^{\perp}$.
:::

::: proof
Cho $x \in \mathbb{F}_q^n$ ứng với phiếm hàm $\varphi_x$ có $\varphi_x(y) = x \cdot y$. Đây là một ánh xạ tuyến tính từ $\mathbb{F}_q^n$ đến [[dual-space|không gian đối ngẫu]] của nó. Ánh xạ này là đơn ánh, vì tích vô hướng không suy biến, và cả hai không gian có số chiều $n$, nên nó là một đẳng cấu. Từ $x$ thuộc $C^{\perp}$ khi và chỉ khi $\varphi_x$ bằng không trên $C$, tức là khi $\varphi_x$ thuộc [[annihilator|linh hóa tử]] $C^0$. Vậy $\dim C^{\perp} = \dim C^0 = n - k$ theo @thm:dual-annihilator-dimension.

Cho $G$ là một ma trận sinh của $C$. Nó có hạng $k = n - (n - k)$ và có không gian null $C^{\perp}$, nên nó là một ma trận kiểm tra chẵn lẻ của $C^{\perp}$. Cho $H$ là một ma trận kiểm tra chẵn lẻ của $C$. Mỗi hàng của nó trực giao với mọi từ mã, nên thuộc $C^{\perp}$. $n - k$ hàng này độc lập, và $\dim C^{\perp} = n - k$. Vậy chúng tạo thành một cơ sở.
:::

::: lean thm:lcod-dual-dimension
:::

::: proposition prop:lcod-double-dual (Đối ngẫu của đối ngẫu)
Cho $C$ là một mã tuyến tính. Khi đó $(C^{\perp})^{\perp} = C$.
:::

::: proof
Mỗi $c \in C$ trực giao với mọi từ của $C^{\perp}$, theo định nghĩa của $C^{\perp}$. Vậy $C \subseteq (C^{\perp})^{\perp}$. Theo @thm:lcod-dual-dimension, dùng hai lần, không gian ở vế phải có số chiều $n - (n - k) = k = \dim C$. Vậy hai không gian bằng nhau.
:::

::: lean prop:lcod-double-dual
:::

::: example ex:lcod-dual-pairs (Các cặp mã đối ngẫu)
1. Từ $11 \dots 1$ sinh ra mã lặp độ dài $n$. Vậy mã đối ngẫu của nó được cho bởi $x_1 + \dots + x_n = 0$. Với $q = 2$, đó là mã trọng số chẵn (@exr:lcod-repetition-dual).
2. Mã đối ngẫu của mã Hamming là mã $[7, 3]$ sinh bởi các hàng của @eq:hamming-matrix, tức là các từ $1010101$, $0110011$ và $0001111$. Mỗi từ trong 7 từ khác không của nó có trọng số 4, nên nó là một mã $[7, 3, 4]$.
:::

::: example ex:lcod-gl3 (168 tự đẳng cấu của mã Hamming)
Cho $C$ là mã Hamming với ma trận kiểm tra $H$ của @eq:hamming-matrix, và cho $B$ là một ma trận khả nghịch cỡ $3 \times 3$ trên $\mathbb{F}_2$. Ánh xạ $v \mapsto Bv$ hoán vị bảy vectơ khác không của $\mathbb{F}_2^3$, và đó là các cột của $H$. Vậy $BH$ là $H$ với các cột được hoán vị. Nhưng $BH$ và $H$ có cùng không gian null. Vậy hoán vị này của các vị trí đưa $C$ lên chính nó. Các $B$ khác nhau cho các hoán vị khác nhau, vì các cột của $H$ sinh ra $\mathbb{F}_2^3$.

Mọi tự đẳng cấu đều có được theo cách này. Nó đổi $H$ thành một ma trận kiểm tra khác $H'$ của $C$. Theo @thm:lcod-dual-dimension, các hàng của $H$ và của $H'$ là hai cơ sở của $C^{\perp}$, nên $H' = BH$ với một $B$ khả nghịch. Do đó $\operatorname{Aut}(C)$ có số phần tử bằng số phần tử của [[general-linear-group|nhóm tuyến tính tổng quát]] $\mathrm{GL}_3(\mathbb{F}_2)$, là $7 \cdot 6 \cdot 4 = 168$ theo @thm:qan-gl-order.
:::

## Một mã có thể giao với mã đối ngẫu của nó

Trong $\mathbb{R}^n$, một không gian con $W$ và [[orthogonal-complement|phần bù trực giao]] của nó chỉ giao nhau tại $0$, vì $x \cdot x = 0$ buộc $x = 0$. Trên một trường hữu hạn, điều này không còn đúng. Trong $\mathbb{F}_2^2$, ta có $11 \cdot 11 = 1 + 1 = 0$. Mã trọng số chẵn độ dài 2 là $C = \{00, 11\}$, và $C^{\perp} = \{00, 11\} = C$. Đây là trường hợp nhỏ nhất.

::: definition def:lcod-self-dual (Mã tự trực giao và mã tự đối ngẫu)
Một mã tuyến tính $C$ là một **mã tự trực giao** khi $C \subseteq C^{\perp}$, tức là khi $c \cdot c' = 0$ với mọi $c, c' \in C$. Nó là một **mã tự đối ngẫu** khi $C = C^{\perp}$.
:::

::: lean def:lcod-self-dual
:::

Theo @thm:lcod-dual-dimension, một mã $[n, k]_q$ tự trực giao có $k \le n - k$, nên $k \le n/2$. Nó tự đối ngẫu khi và chỉ khi $k = n/2$. Mã là tự trực giao khi và chỉ khi $G G^{\mathsf T} = 0$, vì các phần tử của tích này là các tích của các cặp hàng.

::: example ex:lcod-extended (Một mã tự đối ngẫu độ dài 8)
Cho $C$ là mã với các hàng $10000111$, $01001011$, $00101101$ và $00011110$ (@fig:lcod-dual). Mỗi hàng có trọng số 4, nên tích của nó với chính nó là $4 = 0$ trong $\mathbb{F}_2$. Hai hàng khác nhau có đúng hai vị trí mà cả hai có chữ số 1, nên tích của chúng là $2 = 0$. Vậy $G G^{\mathsf T} = 0$ và $k = 4 = n/2$, nên $C$ tự đối ngẫu. Theo @prop:lcod-even-weights dưới đây, mọi trọng số của nó chia hết cho 4. Từ $11111111$ là tổng của bốn hàng, và 14 từ khác không còn lại có trọng số 4. Vậy $C$ là một mã $[8, 4, 4]$, gọi là mã Hamming mở rộng. Một hoán vị của các vị trí biến nó thành mã của @exr:chan-weight-parity.
:::

::: figure fig:lcod-dual {fig=d5-lcod-dual width=1}
Ma trận sinh $G$ của mã $[8, 4, 4]$, chuyển vị của nó, và tích của chúng trên $\mathbb{F}_2$. Cả 16 phần tử bằng không, và số chiều là $4 = 8/2$, nên mã này là mã đối ngẫu của chính nó.
:::

Tetracode cũng tự đối ngẫu. Các tích của các hàng $(1, 0, 1, 1)$ và $(0, 1, 1, 2)$ của nó là $3$, $6$ và $3$, đều bằng 0 theo môđun 3.

## Trọng số của các mã tự trực giao

Với các từ nhị phân, gọi $x \wedge y$ là từ có chữ số 1 đúng ở những chỗ mà cả $x$ và $y$ có chữ số 1. Khi đó
$$ \operatorname{wt}(x + y) = \operatorname{wt}(x) + \operatorname{wt}(y) - 2 \operatorname{wt}(x \wedge y) , $$ {#eq:lcod-weight-sum}
theo @exr:chan-weight-parity. Ngoài ra $x \cdot y$ là $\operatorname{wt}(x \wedge y)$ theo môđun 2.

::: proposition prop:lcod-even-weights (Trọng số của các mã nhị phân tự trực giao)
Cho $C$ là một mã nhị phân tự trực giao.

1. Mọi từ mã có trọng số chẵn.
2. Nếu $C$ có một ma trận sinh với mọi hàng có trọng số chia hết cho 4, thì mọi từ mã có trọng số chia hết cho 4.
:::

::: proof
Với phần 1, một từ nhị phân có $c \cdot c = \operatorname{wt}(c)$ theo môđun 2, vì $c_i^2 = c_i$. Mã là tự trực giao, nên $c \cdot c = 0$ và trọng số là chẵn.

Với phần 2, mọi từ mã là một tổng các hàng của $G$. Ta quy nạp theo số hàng trong tổng. Tổng rỗng có trọng số 0. Cho $x$ là một tổng các hàng với $\operatorname{wt}(x)$ chia hết cho 4, và cho $g$ là một hàng tiếp theo. Khi đó $x \cdot g = 0$, nên $\operatorname{wt}(x \wedge g)$ chẵn, và $2 \operatorname{wt}(x \wedge g)$ chia hết cho 4. Theo @eq:lcod-weight-sum, $\operatorname{wt}(x + g)$ cũng vậy.
:::

::: lean prop:lcod-even-weights
:::

Một mã nhị phân có mọi trọng số chia hết cho 4 được gọi là chẵn kép. Một mã như vậy luôn tự trực giao, theo @eq:lcod-weight-sum. Chiều ngược lại sai, như $\{00, 11\}$ cho thấy.

::: pitfall pit:lcod-weight-four (Các từ sinh có trọng số 4 là chưa đủ)
Các từ $11110000$ và $10001110$ có trọng số 4, nhưng chúng có chung một vị trí, và tổng $01111110$ của chúng có trọng số 6. Phần 2 cũng cần đến các tích của các hàng.
:::

::: check chk:lcod-dual
1. Tìm mã đối ngẫu của mã $\{0000, 1100, 0011, 1111\}$.
2. Một mã $[9, 5]$ có thể tự trực giao không? Một mã $[9, 4]$ có thể tự đối ngẫu không?
3. Cho $C$ là mã sinh bởi $111100$ và $001111$. Nó có tự trực giao không? Những trọng số nào xuất hiện?
:::

---
title: Tổng trực tiếp của nhiều không gian con
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/01-inv-direct-sums.md
source_hash: "3edf7361"
translator: agent
reviewed_by: ""
---

A1, @sec:subspace-sums, đã ghép hai không gian con $U$ và $W$ thành tổng $U + W$, và gọi tổng là trực tiếp khi mỗi vectơ của nó tách được theo một cách duy nhất (@def:direct-sum-two). Phép thử là $U \cap W = \{0\}$ (@thm:direct-sum-criterion). Một toán tử có ba trị riêng chia không gian thành ba không gian riêng, và một dạng Jordan có thể cần nhiều mảnh hơn thế. Vậy ta cần tổng trực tiếp của một số hữu hạn bất kỳ các không gian con. Trong suốt mục này, $V$ là một không gian vectơ trên trường $F$.

::: definition def:inv-direct-sum-family (Tổng trực tiếp của các không gian con)
Cho $V_1, \dots, V_k$ là các không gian con của $V$. Tổng $V_1 + \dots + V_k$ của chúng là tập mọi vectơ $v_1 + \dots + v_k$ với $v_j$ thuộc $V_j$ với mỗi $j$. Tổng là một **tổng trực tiếp của các không gian con** khi mỗi vectơ của nó viết được thành $v_1 + \dots + v_k$, với $v_j$ thuộc $V_j$, theo đúng một cách. Khi đó ta viết tổng là $V_1 \oplus \dots \oplus V_k$, và gọi $v_j$ là phần của vectơ trong $V_j$.
:::

::: lean def:inv-direct-sum-family
:::

Tổng là một không gian con: nó chứa $0 = 0 + \dots + 0$, và tổng và bội của các vectơ có dạng này cũng có cùng dạng. Với $k = 2$, định nghĩa chính là tổng trực tiếp của A1. Định lý tiếp theo cho năm cách thử một tổng. Cách thứ ba là phép thử của A1, áp dụng cho từng không gian con một.

::: theorem thm:inv-direct-sum-many (Các phép thử tổng trực tiếp) {lean="none: thư viện này có các tiêu chuẩn 1 và 2 cho một họ và tiêu chuẩn số chiều chỉ cho hai không gian con, chưa có tiêu chuẩn thứ ba"}
Cho $V_1, \dots, V_k$ là các không gian con của $V$, và cho $S = V_1 + \dots + V_k$. Các mệnh đề sau là tương đương:

1. tổng là trực tiếp;
2. nếu $v_1 + \dots + v_k = 0$ với $v_j$ thuộc $V_j$ thì $v_j = 0$ với mỗi $j$;
3. $V_j \cap (V_1 + \dots + V_{j-1}) = \{0\}$ với $j = 2, \dots, k$.

Khi mỗi $V_j$ hữu hạn chiều, chúng còn tương đương với:

4. $\dim S = \dim V_1 + \dots + \dim V_k$;
5. nếu $\mathcal{B}_j$ là một cơ sở của $V_j$ với mỗi $j$, thì danh sách $\mathcal{B}_1, \dots, \mathcal{B}_k$ nối đuôi nhau là một cơ sở của $S$.
:::

::: proof
1 suy ra 2: vectơ không có cách tách $0 + \dots + 0$, và theo 1 nó không có cách nào khác. 2 suy ra 1: nếu $v_1 + \dots + v_k = w_1 + \dots + w_k$ với $v_j, w_j$ thuộc $V_j$, thì $(v_1 - w_1) + \dots + (v_k - w_k) = 0$, nên $v_j = w_j$ với mỗi $j$.

2 suy ra 3: cho $v$ thuộc $V_j$ và đồng thời $v = v_1 + \dots + v_{j-1}$ với $v_i$ thuộc $V_i$. Khi đó $v_1 + \dots + v_{j-1} + (-v) + 0 + \dots + 0 = 0$, nên mọi phần đều bằng $0$, và $v = 0$. 3 suy ra 2: giả sử $v_1 + \dots + v_k = 0$ và không phải mọi $v_j$ đều bằng $0$. Cho $j$ là chỉ số lớn nhất với $v_j \neq 0$. Khi đó $j \geq 2$, vì $v_1 = 0$ khi $j = 1$. Vectơ $v_j = -(v_1 + \dots + v_{j-1})$ là một vectơ khác không của $V_j \cap (V_1 + \dots + V_{j-1})$, trái với 3.

2 suy ra 5: danh sách nối sinh ra $S$, vì mỗi $v_j$ là một tổ hợp của $\mathcal{B}_j$. Lấy một tổ hợp của danh sách nối bằng $0$, và cho $w_j$ là phần của nó gồm các vectơ của $\mathcal{B}_j$. Khi đó $w_1 + \dots + w_k = 0$ với $w_j$ thuộc $V_j$, nên mỗi $w_j = 0$ theo 2. Danh sách $\mathcal{B}_j$ độc lập, nên các hệ số của $w_j$ bằng $0$. 5 suy ra 2: nếu $v_1 + \dots + v_k = 0$, viết mỗi $v_j$ trong cơ sở $\mathcal{B}_j$. Đây là một tổ hợp của danh sách nối bằng $0$, nên mọi hệ số của nó bằng $0$, và mỗi $v_j = 0$.

5 và 4: danh sách nối sinh ra $S$ và có $\dim V_1 + \dots + \dim V_k$ vectơ. Một danh sách sinh ra $S$ là một cơ sở đúng khi độ dài của nó là $\dim S$ (A1, @thm:basis-exists và @cor:n-vectors-basis). Vậy 5 đúng đúng khi 4 đúng.
:::

::: example ex:inv-three-lines-direct (Ba đường thẳng trong không gian)
Cho $V_1$, $V_2$ và $V_3$ là các đường thẳng của $\mathbb{R}^3$ đi qua $(1, 0, 0)$, $(1, 1, 0)$ và $(1, 1, 1)$. Ba vectơ là các cột của một ma trận tam giác trên có định thức $1$, nên chúng là một cơ sở. Theo phép thử 5, $\mathbb{R}^3 = V_1 \oplus V_2 \oplus V_3$. Để tách $v = (2, 3, 5)$, giải $a(1, 0, 0) + b(1, 1, 0) + c(1, 1, 1) = v$ từ dưới lên: $c = 5$, $b = -2$ và $a = -1$. Các phần là $(-1, 0, 0)$, $(-2, -2, 0)$ và $(5, 5, 5)$.
:::

::: pitfall pit:inv-pairwise (Từng cặp là không đủ)
Với nhiều hơn hai không gian con, việc $V_i \cap V_j = \{0\}$ với mỗi cặp $i \neq j$ không làm cho tổng trực tiếp. Ba đường thẳng khác nhau qua $0$ trong $\mathbb{R}^2$ cắt nhau từng đôi chỉ tại $0$, nhưng tổng của chúng là mặt phẳng, có số chiều $2 < 1 + 1 + 1$ (A1, @pit:three-lines). Phép thử 3 so sánh mỗi không gian con với tổng của tất cả các không gian con trước nó, không phải với từng không gian con một.
:::

@fig:inv-direct-sum-lines cho thấy trường hợp $k = 2$ trên mặt phẳng. Hai đường thẳng khác nhau $U$ và $W$ qua $0$ cho $\mathbb{R}^2 = U \oplus W$, và các phần của một vectơ là các cạnh của một hình bình hành.

::: figure fig:inv-direct-sum-lines {fig=a2-inv-direct-sum-lines width=0.6}
Mặt phẳng là tổng trực tiếp của các đường thẳng $U$ và $W$. Vectơ $v = (4, 3)$ tách theo đúng một cách thành $u + w$, với $u = (3, 1)$ trên $U$ và $w = (1, 2)$ trên $W$.
:::

Cho đến giờ các không gian con nằm trong cùng một không gian $V$. Ta cũng có thể bắt đầu với các không gian không có gì chung và xây dựng một không gian chứa một bản sao của mỗi không gian đó.

::: definition def:inv-external-direct-sum (Tổng trực tiếp ngoài)
Cho $V_1, \dots, V_k$ là các không gian vectơ trên $F$. **Tổng trực tiếp ngoài** $V_1 \oplus \dots \oplus V_k$ của chúng là tập các danh sách $(v_1, \dots, v_k)$ với $v_j$ thuộc $V_j$, với phép cộng và phép nhân với vô hướng lấy theo từng thành phần.
:::

::: lean def:inv-external-direct-sum
:::

Mỗi quy tắc của không gian vectơ đúng theo từng thành phần, nên tổng trực tiếp ngoài là một không gian vectơ, với phần tử không $(0, \dots, 0)$. Không gian $F^n$ là tổng trực tiếp ngoài của $n$ bản sao của $F$. Nếu $\mathcal{B}_j$ là một cơ sở của $V_j$, các danh sách có một thành phần lấy từ $\mathcal{B}_j$ và mọi thành phần khác bằng $0$ tạo thành một cơ sở. Vậy số chiều là $\dim V_1 + \dots + \dim V_k$.

::: proposition prop:inv-internal-external (Tổng trong và tổng ngoài)
Cho $V_1, \dots, V_k$ là các không gian con của $V$. Ánh xạ $\sigma(v_1, \dots, v_k) = v_1 + \dots + v_k$ từ tổng trực tiếp ngoài vào $V$ là tuyến tính, và ảnh của nó là $V_1 + \dots + V_k$. Nó là đơn ánh đúng khi tổng $V_1 + \dots + V_k$ là trực tiếp.
:::

::: proof
Ánh xạ là tuyến tính vì phép cộng trong $V$ là tuyến tính. Ảnh của nó là tập mọi tổng $v_1 + \dots + v_k$. Hạt nhân của nó là tập các danh sách với $v_1 + \dots + v_k = 0$. Một ánh xạ tuyến tính là đơn ánh đúng khi hạt nhân của nó là $\{0\}$, và hạt nhân là $\{0\}$ đúng khi phép thử 2 đúng.
:::

::: lean prop:inv-internal-external
:::

Vậy một tổng trực tiếp của các không gian con là một bản sao của tổng trực tiếp ngoài, qua ánh xạ $\sigma$. Đó là lý do cả hai được dùng cùng ký hiệu $\oplus$. Trong phần còn lại của sách, ngữ cảnh cho biết ta đang nói về cái nào.

::: example ex:inv-eigenspace-sum (Các không gian riêng)
Cho $T$ là một toán tử trên một không gian hữu hạn chiều $V$, với các trị riêng phân biệt $\lambda_1, \dots, \lambda_k$ và các không gian riêng $E_1, \dots, E_k$. Các cơ sở của các không gian riêng nối đuôi nhau thì độc lập tuyến tính (A1, @prop:eig-union-independent; chứng minh dùng được trên mọi trường). Theo phép thử 5, tổng $E_1 + \dots + E_k$ là trực tiếp. A1, @thm:diagonalizable-criterion, nói rằng $T$ chéo hóa được đúng khi $\dim E_1 + \dots + \dim E_k = \dim V$. Theo phép thử 4, điều này có nghĩa là
$$ V = E_1 \oplus E_2 \oplus \dots \oplus E_k . $$
:::

::: check chk:inv-direct-sums
$\mathbb{R}^3$ có phải là tổng trực tiếp của các đường thẳng qua $(1, 0, 0)$, $(0, 1, 0)$ và $(1, 1, 0)$ không? Phép thử nào của @thm:inv-direct-sum-many không thỏa mãn?
:::

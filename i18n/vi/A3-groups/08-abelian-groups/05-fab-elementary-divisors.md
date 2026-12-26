---
title: Các ước sơ cấp
source: content/A3-groups/08-abelian-groups/05-fab-elementary-divisors.md
source_hash: "c382eb51"
translator: agent
reviewed_by: ""
---

Các nhân tử bất biến viết một nhóm abel hữu hạn với ít thừa số cyclic nhất có thể. Có một dạng chuẩn thứ hai với nhiều thừa số nhất có thể. Nó đến từ định lý phần dư Trung Hoa dưới dạng @thm:sdp-crt: $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ khi $\gcd(m, n) = 1$. Hình bên trái của @fig:fab-crt-grid cho thấy $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$: các bội $k(1, 1)$ đi qua mọi ô của lưới. Trong hình bên phải, cùng phép đi đó trong $\mathbb{Z}/2 \times \mathbb{Z}/6$ trở về điểm xuất phát sau 6 bước, vì $\gcd(2, 6) = 2$, và nhóm này không cyclic.

::: figure fig:fab-crt-grid {fig=a3-fab-crt-grid width=0.85}
Các bội $k(1, 1)$ với $k = 0, 1, 2, \dots$, được ghi vào ô $(k \bmod m, k \bmod n)$. (a) Trong $\mathbb{Z}/4 \times \mathbb{Z}/3$ chúng lấp đầy cả 12 ô, nên nhóm là cyclic. (b) Trong $\mathbb{Z}/2 \times \mathbb{Z}/6$ chúng chỉ lấp đầy 6 ô.
:::

## Tách theo các số nguyên tố

Cho $d = p_1^{a_1} \cdots p_k^{a_k}$ là phân tích của $d \geq 2$ thành các số nguyên tố phân biệt (@thm:fundamental-theorem-arithmetic). Các lũy thừa nguyên tố $p_i^{a_i}$ đôi một nguyên tố cùng nhau, nên áp dụng @thm:sdp-crt $k - 1$ lần cho ta
$$ \mathbb{Z}/d \cong \mathbb{Z}/p_1^{a_1} \times \dots \times \mathbb{Z}/p_k^{a_k} . $$
Ví dụ, $\mathbb{Z}/360 \cong \mathbb{Z}/8 \times \mathbb{Z}/9 \times \mathbb{Z}/5$. Nếu ta tách mỗi nhân tử bất biến theo cách này, ta được dạng sau.

::: corollary cor:fab-elementary (Các thừa số lũy thừa nguyên tố)
Mọi nhóm abel hữu hạn đều đẳng cấu với một tích các nhóm cyclic có cấp là lũy thừa nguyên tố,
$$ G \cong \mathbb{Z}/p_1^{a_1} \times \dots \times \mathbb{Z}/p_k^{a_k} , $$
trong đó các số nguyên tố $p_i$ không nhất thiết phân biệt. Danh sách các lũy thừa nguyên tố $p_i^{a_i}$ được xác định bởi $G$, không kể thứ tự.
:::

::: proof
Tách mỗi thừa số $\mathbb{Z}/d_j$ của @thm:fab-structure như trên. Tính duy nhất là @thm:fab-uniqueness ở dưới.
:::

::: lean cor:fab-elementary
:::

::: definition def:fab-elementary-divisors (Các ước sơ cấp)
Các lũy thừa nguyên tố $p_1^{a_1}, \dots, p_k^{a_k}$ của @cor:fab-elementary, được liệt kê kèm theo số lần lặp lại, là **các ước sơ cấp** của $G$.
:::

Với một số nguyên tố $p$, các phần tử của $G$ có cấp là một lũy thừa của $p$ tạo thành tích các thừa số $\mathbb{Z}/p_i^{a_i}$ với $p_i = p$. Nhóm con này có cấp là lũy thừa lớn nhất của $p$ chia hết $|G|$, nên nó là $p$-nhóm con Sylow của $G$, và nó duy nhất vì $G$ abel. Vậy một nhóm abel hữu hạn là tích các nhóm con Sylow của nó, và chỉ cần nghiên cứu các nhóm abel có cấp là lũy thừa nguyên tố.

## Từ dạng này sang dạng kia

Để đi từ các nhân tử bất biến sang các ước sơ cấp, ta phân tích mỗi nhân tử bất biến thành các lũy thừa nguyên tố. Các nhân tử bất biến $2, 6, 12$ cho
$$ \mathbb{Z}/2 \times \mathbb{Z}/6 \times \mathbb{Z}/12 \cong \mathbb{Z}/2 \times (\mathbb{Z}/2 \times \mathbb{Z}/3) \times (\mathbb{Z}/4 \times \mathbb{Z}/3) , $$
với các ước sơ cấp $2, 2, 4, 3, 3$.

Để đi từ các ước sơ cấp sang các nhân tử bất biến, ta viết các lũy thừa của mỗi số nguyên tố trên một hàng, từ nhỏ nhất đến lớn nhất, và đẩy các hàng về bên phải. Tích của cột cuối là $d_t$, tích của cột trước nó là $d_{t-1}$, và cứ thế. Một chỗ trống được tính là $1$. Với các ước sơ cấp $2, 2, 4, 3, 3$ ta được

| số nguyên tố | | | |
| --- | --- | --- | --- |
| 2 | 2 | 2 | 4 |
| 3 | | 3 | 3 |
| tích | 2 | 6 | 12 |

và lại được các nhân tử bất biến $2, 6, 12$. Mỗi cột chia hết cột tiếp theo, vì mỗi hàng tăng dần về bên phải. @fig:fab-two-forms làm việc này cho sáu nhóm abel cấp 72.

::: figure fig:fab-two-forms {fig=a3-fab-two-forms width=1.0}
Sáu nhóm abel cấp $72 = 2^3 \cdot 3^2$. Trong mỗi bảng, hàng trên chứa các ước sơ cấp là lũy thừa của 2, và hàng giữa chứa các ước sơ cấp là lũy thừa của 3. Hàng dưới chứa tích của các cột, chính là các nhân tử bất biến $d_i$.
:::

## Các phần tử bị $p^j$ triệt tiêu

Bây giờ ta chứng minh rằng các ước sơ cấp được xác định bởi nhóm. Ý tưởng là đếm các phần tử. Với một nhóm abel $G$ và một số nguyên $m \geq 1$, đặt
$$ G[m] = \{ g \in G : mg = 0 \} . $$
Đây là một nhóm con, và một đẳng cấu $G \to H$ biến $G[m]$ lên $H[m]$. Vậy $|G[m]|$ chỉ phụ thuộc vào lớp đẳng cấu của $G$.

Trong $\mathbb{Z}/p^a$, một phần tử $x$ thỏa mãn $p^j x = 0$ khi và chỉ khi $p^a$ chia hết $p^j x$. Với $j \leq a$, điều này có nghĩa là $p^{a - j}$ chia hết $x$, và có $p^j$ lớp dư như vậy. Với $j \geq a$, mọi $x$ đều thỏa mãn. Vậy
$$ |(\mathbb{Z}/p^a)[p^j]| = p^{\min(a, j)} . $$ {#eq:fab-killed}
Trong $\mathbb{Z}/q^b$ với một số nguyên tố $q \neq p$, chỉ có $0$ bị $p^j$ triệt tiêu, vì $p^j$ là phần tử khả nghịch modulo $q^b$.

::: theorem thm:fab-uniqueness (Tính duy nhất của các ước sơ cấp)
Cho $G$ là một nhóm abel hữu hạn với các ước sơ cấp $p^{a_1}, \dots, p^{a_k}$ đối với một số nguyên tố $p$, cùng với các ước sơ cấp là lũy thừa của các số nguyên tố khác. Khi đó với mọi $j \geq 1$
$$ |G[p^j]| = p^{\min(a_1, j) + \dots + \min(a_k, j)} , $$
và số các chỉ số $i$ với $a_i \geq j$ là
$$ c_j = \log_p |G[p^j]| - \log_p |G[p^{j-1}]| . $$
Vậy các số mũ $a_1, \dots, a_k$ được xác định bởi $G$, và các ước sơ cấp cùng các nhân tử bất biến cũng vậy.
:::

::: proof
Trong một tích, $(g_1, \dots, g_l)$ bị $p^j$ triệt tiêu khi và chỉ khi mỗi $g_i$ bị triệt tiêu. Vậy $G[p^j]$ là tích các nhóm con $(\mathbb{Z}/q^b)[p^j]$ của các thừa số. Theo @eq:fab-killed và nhận xét sau nó, cấp của nó là $p^{\sum_i \min(a_i, j)}$. Bây giờ $\min(a_i, j) - \min(a_i, j - 1)$ bằng $1$ khi $a_i \geq j$ và bằng $0$ trong trường hợp còn lại, điều này cho công thức của $c_j$. Các số $c_1 \geq c_2 \geq \dots$ chỉ phụ thuộc vào $G$. Số mũ $j$ xuất hiện trong các $a_i$ đúng $c_j - c_{j+1}$ lần. Làm như vậy cho mỗi số nguyên tố, ta được tất cả các ước sơ cấp. Các nhân tử bất biến của @thm:fab-structure tách thành các ước sơ cấp này, và quy tắc của tiểu mục trước khôi phục chúng từ các ước sơ cấp. Vậy các nhân tử bất biến cũng được xác định.
:::

Ví dụ, ba nhóm abel cấp 8 được phân biệt bởi $|G[2]|$:

| $G$ | $\mathbb{Z}/8$ | $\mathbb{Z}/2 \times \mathbb{Z}/4$ | $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$ |
| --- | --- | --- | --- |
| $\lvert G[2] \rvert$ | 2 | 4 | 8 |
| $\lvert G[4] \rvert$ | 4 | 8 | 8 |

## Đếm các nhóm abel

Một *phân hoạch* của một số nguyên dương $n$ là một cách viết $n$ thành tổng $a_1 + \dots + a_k$ của các số nguyên dương với $a_1 \geq a_2 \geq \dots \geq a_k$. Viết $p(n)$ cho số các phân hoạch của $n$. Ví dụ, $p(4) = 5$, từ $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ và $1 + 1 + 1 + 1$.

::: proposition prop:fab-count-p-power (Các nhóm abel cấp $p^n$)
Cho $p$ là một số nguyên tố. Các nhóm abel cấp $p^n$, sai khác một đẳng cấu, tương ứng với các phân hoạch của $n$: phân hoạch $a_1 + \dots + a_k$ cho $\mathbb{Z}/p^{a_1} \times \dots \times \mathbb{Z}/p^{a_k}$. Vậy có $p(n)$ nhóm như thế. Nếu $n = p_1^{e_1} \cdots p_r^{e_r}$ với các số nguyên tố phân biệt $p_i$, thì số các nhóm abel cấp $n$ là $p(e_1) \cdots p(e_r)$.
:::

::: proof
Theo @cor:fab-elementary, một nhóm abel cấp $p^n$ là tích các nhóm $\mathbb{Z}/p^{a_i}$ với $a_1 + \dots + a_k = n$. Sắp xếp các $a_i$ để được một phân hoạch. Theo @thm:fab-uniqueness, các phân hoạch khác nhau cho các nhóm không đẳng cấu. Với $n$ tổng quát, nhóm là tích các nhóm con Sylow của nó, và các nhóm con này có thể được chọn độc lập, một nhóm abel cấp $p_i^{e_i}$ cho mỗi $i$.
:::

Chữ $p$ ở đây có hai nghĩa, một số nguyên tố và số các phân hoạch; đối số của $p(\cdot)$ giúp phân biệt chúng. @fig:fab-partitions cho thấy bảy phân hoạch của 5 và các nhóm cấp $p^5$. @fig:fab-count-orders cho thấy số nhóm với mọi cấp đến 100. Mọi nhóm abel có cấp không có ước chính phương (khác 1) đều cyclic, và các cột cao thuộc về các cấp có lũy thừa lớn của một số nguyên tố.

::: figure fig:fab-partitions {fig=a3-fab-partitions width=1.0}
Bảy nhóm abel cấp $p^5$. Một hàng gồm $a$ ô vuông biểu diễn một thừa số $\mathbb{Z}/p^a$, và dưới mỗi sơ đồ là cấp của các thừa số.
:::

::: figure fig:fab-count-orders {fig=a3-fab-count-orders width=1.0}
Số các nhóm abel cấp $n$ với $n = 1, \dots, 100$. Các cột cao 1, màu xám, là các $n$ mà mọi nhóm abel cấp $n$ đều cyclic. Cột cao nhất là $n = 64 = 2^6$, với $p(6) = 11$ nhóm.
:::

::: example ex:fab-order-72 (Các nhóm abel cấp 72)
Vì $72 = 2^3 \cdot 3^2$, nên có $p(3) \, p(2) = 3 \cdot 2 = 6$ nhóm abel cấp 72. Các phân hoạch $3$, $2 + 1$ và $1 + 1 + 1$ cho $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$ và $(\mathbb{Z}/2)^3$, và các phân hoạch $2$ và $1 + 1$ cho $\mathbb{Z}/9$ và $(\mathbb{Z}/3)^2$. Sáu nhóm và các nhân tử bất biến của chúng là:

| các ước sơ cấp | các nhân tử bất biến |
| --- | --- |
| $8, 9$ | $72$ |
| $8, 3, 3$ | $3, 24$ |
| $4, 2, 9$ | $2, 36$ |
| $4, 2, 3, 3$ | $6, 12$ |
| $2, 2, 2, 9$ | $2, 2, 18$ |
| $2, 2, 2, 3, 3$ | $2, 6, 6$ |

@fig:fab-two-forms cho thấy cùng sáu phép chuyển đổi đó.
:::

::: check chk:fab-elementary-divisors
1. Tìm các ước sơ cấp của $\mathbb{Z}/12 \times \mathbb{Z}/18$, và các nhân tử bất biến của nó.
2. Có bao nhiêu nhóm abel cấp 32? Liệt kê chúng.
3. $\mathbb{Z}/6 \times \mathbb{Z}/20$ có đẳng cấu với $\mathbb{Z}/10 \times \mathbb{Z}/12$ không? Nó có đẳng cấu với $\mathbb{Z}/2 \times \mathbb{Z}/60$ không?
:::

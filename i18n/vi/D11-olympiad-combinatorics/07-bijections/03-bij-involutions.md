---
title: "Phép đối hợp"
source: content/D11-olympiad-combinatorics/07-bijections/03-bij-involutions.md
source_hash: "d5122b6e"
translator: agent
reviewed_by: ""
---

Một song ánh chứng minh rằng hai số đếm bằng nhau. Một tổng đan dấu như $1 - 4 + 6$ là một hiệu của các số đếm, và một song ánh giữa các số hạng dương và các số hạng âm làm phần lớn tổng triệt tiêu. Phần còn lại là giá trị của tổng. D1 Chương 1 đã dùng ý tưởng này một lần: phép đảo phần tử 1 ghép các tập con chẵn và lẻ của $[n]$ thành cặp, nên $\sum_k (-1)^k \binom{n}{k} = 0$ (@prop:cnt-even-odd). Mục này biến ý tưởng đó thành một phương pháp tổng quát.

## Phép đối hợp đổi dấu

Cho $X$ là một tập hữu hạn, và gán cho mỗi $x \in X$ một dấu $\varepsilon(x)$, là $+1$ hoặc $-1$. Một phép đối hợp của $X$ là một ánh xạ $\varphi \colon X \to X$ với $\varphi(\varphi(x)) = x$ với mọi $x$. Một điểm bất động của $\varphi$ là một $x$ với $\varphi(x) = x$.

::: lemma lem:bij-involution (Phép đối hợp đổi dấu)
Cho $\varphi$ là một phép đối hợp của một tập có dấu hữu hạn $X$ sao cho $\varepsilon(\varphi(x)) = -\varepsilon(x)$ mỗi khi $\varphi(x) \ne x$. Khi đó
$$ \sum_{x \in X} \varepsilon(x) = \sum_{x \in X, \ \varphi(x) = x} \varepsilon(x) . $$ {#eq:bij-involution}
:::

::: proof
Cho $x$ là một phần tử với $\varphi(x) \ne x$, và đặt $y = \varphi(x)$. Khi đó $\varphi(y) = x \ne y$, nên $y$ cũng không phải là điểm bất động, và $\varphi$ ánh xạ tập $\{x, y\}$ vào chính nó. Vậy các phần tử không phải điểm bất động chia thành các cặp rời nhau $\{x, \varphi(x)\}$ gồm hai phần tử khác nhau. Hai phần tử của một cặp trái dấu, nên mỗi cặp góp 0 vào tổng. Chỉ còn lại các điểm bất động.
:::

::: lean lem:bij-involution
:::

Trong thực hành, phép đối hợp thay đổi một đặc điểm nhỏ của một đối tượng, và dấu ghi lại tính chẵn lẻ của một kích thước. Công việc là chọn đặc điểm sao cho phép thay đổi luôn làm được, trừ trên một tập nhỏ các đối tượng mà ta đếm được.

::: example ex:bij-partial-alternating (Tổng đan dấu bộ phận)
Ta chứng minh lại đẳng thức của D1 Chương 3 (@prop:bin-partial-alternating): với $n \ge 1$ và $m \ge 0$,
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n - 1}{m} . $$
Cho $X$ là tập các tập con $S$ của $[n]$ có nhiều nhất $m$ phần tử, với dấu $(-1)^{\lvert S \rvert}$. Khi đó vế trái là $\sum_{S \in X} \varepsilon(S)$. Cho $\varphi$ đảo phần tử 1, như trong D1, khi kết quả vẫn nằm trong $X$. Các tập duy nhất mà phép đảo đưa ra khỏi $X$ là các tập có $m$ phần tử không chứa 1, vì thêm 1 sẽ cho $m + 1$ phần tử. Trên các tập này đặt $\varphi(S) = S$. Phép đảo thay đổi kích thước đi một, nên nó đổi dấu. Có $\binom{n-1}{m}$ điểm bất động, mỗi điểm mang dấu $(-1)^m$, và @eq:bij-involution cho đẳng thức. @fig:bij-involution cho thấy trường hợp $n = 4$ và $m = 2$.
:::

::: figure fig:bij-involution {fig=d11-bij-involution}
Các tập con của $\{1, 2, 3, 4\}$ có nhiều nhất hai phần tử, xếp thành hàng theo kích thước, với các dấu $+$, $-$, $+$. Mỗi đường nối một tập với tập mà phép đảo 1 cho ra. Ba tập tô bóng không có bạn ghép, vì thêm 1 sẽ cho ba phần tử. Vậy $1 - 4 + 6 = 3 = \binom{3}{2}$.
:::

## Bao hàm và loại trừ

Nguyên lý bao hàm và loại trừ của D1 Chương 5 (@thm:inclusion-exclusion) là một tổng đan dấu, và một phép đối hợp chứng minh nó trong vài dòng. Nhắc lại ký hiệu: $A_1, \dots, A_n$ là các tập con của một tập hữu hạn $U$, và $A_J$ là tập các phần tử của $U$ nằm trong $A_j$ với mọi $j \in J$, với $A_\varnothing = U$.

::: proof (Chứng minh thứ hai của @thm:inclusion-exclusion)
Cho $X$ là tập các cặp $(u, J)$ với $J \subseteq [n]$ và $u \in A_J$, với dấu $(-1)^{\lvert J \rvert}$. Với một $J$ cố định có $\lvert A_J \rvert$ cặp, nên $\sum_{X} \varepsilon = \sum_J (-1)^{\lvert J \rvert} \lvert A_J \rvert$, vế phải của @eq:ie-general.

Bây giờ định nghĩa $\varphi$. Nếu $u$ nằm trong một số tập $A_i$, gọi $i$ là chỉ số nhỏ nhất như vậy, và đặt $\varphi(u, J) = (u, J \triangle \{i\})$, cặp có $i$ được thêm vào $J$ hoặc bỏ ra khỏi tập đó. Vì $u \in A_i$, phần tử $u$ vẫn nằm trong $A_{J \triangle \{i\}}$, và chỉ số nhỏ nhất $i$ vẫn như cũ với cặp mới, nên $\varphi$ là một phép đối hợp. Nó thay đổi $\lvert J \rvert$ đi một, nên nó đổi dấu. Nếu $u$ không nằm trong $A_i$ nào, đặt $\varphi(u, J) = (u, J)$; khi đó $J = \varnothing$, vì $u \in A_J$. Vậy các điểm bất động là các cặp $(u, \varnothing)$ với $u$ không nằm trong $A_i$ nào, mỗi cặp mang dấu $+1$. Theo @lem:bij-involution, tổng có dấu là số các phần tử này.
:::

Với các hoán vị không điểm bất động, cho $U$ là tập các hoán vị của $[n]$, và cho $A_i$ là tập các hoán vị giữ cố định $i$. Một hoán vị giữ cố định mọi phần tử của một tập $J$ gồm $k$ phần tử là một hoán vị của $n - k$ phần tử còn lại, nên $\lvert A_J \rvert = (n - k)!$. Chứng minh trở thành một khẳng định về các cặp $(\sigma, J)$, trong đó $J$ là một tập các điểm bất động của $\sigma$: phép đối hợp thêm điểm bất động nhỏ nhất của $\sigma$ vào $J$ hoặc bỏ nó ra. Các điểm bất động của phép đối hợp là các hoán vị không điểm bất động, và
$$ D_n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)! = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!} , $$
công thức của @thm:derangement-count.

## Một hệ thức truy hồi bằng song ánh

Các hoán vị không điểm bất động cũng thỏa một hệ thức truy hồi với hai số hạng trước, và hệ thức này có một chứng minh song ánh trực tiếp. Nhắc lại rằng $D_0 = 1$ và $D_1 = 0$.

::: proposition prop:bij-derangement-recurrence (Một hệ thức truy hồi cho hoán vị không điểm bất động)
Với $n \ge 2$,
$$ D_n = (n - 1) \bigl( D_{n-1} + D_{n-2} \bigr) . $$
:::

::: proof
Cho $\sigma$ là một hoán vị không điểm bất động của $[n]$, và đặt $j = \sigma(n)$. Khi đó $j \ne n$, nên có $n - 1$ cách chọn $j$. Ta chỉ ra rằng với mỗi $j$ có $D_{n-1} + D_{n-2}$ hoán vị không điểm bất động với $\sigma(n) = j$, chia thành hai loại theo giá trị $\sigma(j)$.

Loại thứ nhất: $\sigma(j) = n$. Khi đó $(j \, n)$ là một chu trình của $\sigma$, và $\sigma$ thu hẹp trên $n - 2$ phần tử còn lại là một hoán vị không điểm bất động của chúng. Ngược lại, một hoán vị không điểm bất động của $[n] \setminus \{j, n\}$ cùng với chu trình $(j \, n)$ là một hoán vị không điểm bất động loại này. Vậy có $D_{n-2}$ hoán vị như vậy.

Loại thứ hai: $\sigma(j) \ne n$. Lấy $n$ ra khỏi chu trình của nó: đặt $\tau(i) = \sigma(i)$ với $i \ne \sigma^{-1}(n)$, và $\tau(\sigma^{-1}(n)) = j$. Chu trình của $n$ có độ dài ít nhất 3, nên $\tau$ là một hoán vị không điểm bất động của $[n - 1]$. Ngược lại, từ một hoán vị không điểm bất động $\tau$ của $[n - 1]$ ta lấy lại $\sigma$ bằng cách chèn $n$ vào chu trình của $j$, ngay trước $j$: $\sigma(\tau^{-1}(j)) = n$, $\sigma(n) = j$, và $\sigma(i) = \tau(i)$ với các $i$ khác. Khi đó $\sigma(j) = \tau(j) \ne n$, nên $\sigma$ thuộc loại thứ hai, và hai ánh xạ là ngược của nhau. Vậy có $D_{n-1}$ hoán vị không điểm bất động loại này.
:::

::: lean prop:bij-derangement-recurrence
:::

Chẳng hạn, $D_2 = 1 \cdot (0 + 1) = 1$, $D_3 = 2 \cdot (1 + 0) = 2$ và $D_4 = 3 \cdot (2 + 1) = 9$. Hệ thức truy hồi của D1 suy ra từ hệ thức này. Trừ $n D_{n-1}$ khỏi cả hai vế:
$$ D_n - n D_{n-1} = -\bigl( D_{n-1} - (n - 1) D_{n-2} \bigr) . $$
Vậy hiệu $D_n - n D_{n-1}$ đổi dấu ở mỗi bước và giữ nguyên độ lớn. Nó bắt đầu tại $D_1 - D_0 = -1$, nên $D_n = n D_{n-1} + (-1)^n$, chính là @prop:ie-derangement-step. Song ánh này cũng theo dõi được dấu của một hoán vị, và @exr:bij-even-derangements dùng nó để so sánh số hoán vị chẵn và số hoán vị lẻ không có điểm bất động.

::: check chk:bij-involutions
1. Kiểm tra đẳng thức của @ex:bij-partial-alternating với $n = 5$ và $m = 2$, và chỉ ra các tập không có bạn ghép.
2. Trong phép đối hợp cho các hoán vị không điểm bất động với $n = 3$, bạn ghép của cặp (hoán vị đồng nhất, $\{2, 3\}$) là gì? Những cặp nào là điểm bất động?
3. Xếp 9 hoán vị không điểm bất động của $[4]$ theo hai loại trong chứng minh của @prop:bij-derangement-recurrence.
:::

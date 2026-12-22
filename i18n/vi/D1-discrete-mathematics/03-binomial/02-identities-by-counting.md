---
title: Chứng minh đẳng thức bằng phép đếm
source: content/D1-discrete-mathematics/03-binomial/02-identities-by-counting.md
source_hash: "cf474488"
translator: agent
reviewed_by: ""
---

Tam giác Pascal chứa đầy các quy luật, và @fig:pascal-identities đánh dấu hai trong số đó. Mỗi hàng đọc từ hai đầu đều như nhau. Một tổng dọc theo một đường chéo, dừng ở bất cứ đâu, bằng số nằm ở phía dưới và lệch sang bên của chỗ dừng. Mục này chứng minh các quy luật đó và thêm một quy luật nữa, đẳng thức Vandermonde, bằng phép đếm.

::: figure fig:pascal-identities {fig=d1-pascal-identities width=0.95}
Các hàng 0 đến 7 của tam giác Pascal. (a) Tính đối xứng: mỗi hàng đọc từ trái sang và từ phải sang đều như nhau, nên các số đối xứng nhau qua trục nét đứt. (b) Gậy khúc côn cầu: các số $1, 3, 6, 10, 15$ trên một đường chéo có tổng bằng số 35 ở bên dưới đầu cuối của đường chéo, $\binom{2}{2} + \binom{3}{2} + \dots + \binom{6}{2} = \binom{7}{3}$.
:::

## Tính đối xứng và đẳng thức hấp thụ

::: proposition prop:bin-symmetry (Tính đối xứng)
Với $0 \le k \le n$,
$$ \binom{n}{k} = \binom{n}{n-k} . $$
:::

::: proof
Cho $A$ là một tập $n$ phần tử. Ánh xạ lấy phần bù $S \mapsto A \setminus S$ biến một tập con $k$ phần tử thành một tập con $(n-k)$ phần tử. Nó là ánh xạ ngược của chính nó, nên nó là một song ánh giữa hai họ tập. Theo @thm:choose-counts-subsets, hai họ này có $\binom{n}{k}$ và $\binom{n}{n-k}$ phần tử.
:::

::: lean prop:bin-symmetry
:::

Chương 2 đã đếm theo hai cách các ủy ban có chủ tịch và tìm được $k \binom{n}{k} = n \binom{n-1}{k-1}$ (@exr:sel-chair-identity). Đẳng thức này được gọi là đẳng thức hấp thụ, vì thừa số $k$ được hấp thụ vào hệ số. Nó là công cụ để tính các tổng như $\sum_k k \binom{n}{k}$ ở mục sau.

## Đẳng thức gậy khúc côn cầu

::: theorem thm:hockey-stick (Đẳng thức gậy khúc côn cầu)
Với các số nguyên $0 \le k \le n$,
$$ \sum_{j=k}^{n} \binom{j}{k} = \binom{k}{k} + \binom{k+1}{k} + \dots + \binom{n}{k} = \binom{n+1}{k+1} . $$
:::

::: proof
Vế phải đếm các tập con $(k+1)$ phần tử $S$ của $[n+1]$. Phân loại chúng theo phần tử lớn nhất $m$. Vì $S$ có $k + 1$ phần tử nên $m$ nằm giữa $k + 1$ và $n + 1$. Khi phần tử lớn nhất là $m$, phần còn lại của $S$ là một tập con $k$ phần tử của $[m - 1]$, và mỗi tập con $k$ phần tử $T$ của $[m-1]$ cho tập $T \cup \{m\}$ có phần tử lớn nhất là $m$. Vậy có đúng $\binom{m-1}{k}$ tập có phần tử lớn nhất là $m$. Quy tắc cộng cho
$$ \binom{n+1}{k+1} = \sum_{m=k+1}^{n+1} \binom{m-1}{k} = \sum_{j=k}^{n} \binom{j}{k} . $$
:::

::: lean thm:hockey-stick
:::

Tên gọi này đến từ hình dạng của các số trong @fig:pascal-identities (b): một cán dài dọc theo một đường chéo và một lưỡi ngắn ở đầu cuối. Với $k = 1$, định lý nói rằng $1 + 2 + \dots + n = \binom{n+1}{2} = n(n+1)/2$, tổng của F1 Chương 7, với một chứng minh mới: một tập con 2 phần tử của $[n+1]$ có phần tử lớn nhất là $m$ thì có $m - 1$ lựa chọn cho phần tử nhỏ hơn. Ta gọi công thức của @thm:hockey-stick là **đẳng thức gậy khúc côn cầu**.

::: example ex:bin-cannonballs (Một đống đạn pháo)
Một đống đạn có $n$ tầng, và tầng $m$ là một tam giác gồm $\binom{m+1}{2}$ quả, với $m = 1, \dots, n$. Theo @thm:hockey-stick với $k = 2$, đống đạn có
$$ \binom{2}{2} + \binom{3}{2} + \dots + \binom{n+1}{2} = \binom{n+2}{3} = \frac{n(n+1)(n+2)}{6} $$
quả. Một đống 6 tầng có $\binom{8}{3} = 56$ quả.
:::

Tổng $1^2 + 2^2 + \dots + n^2$ cũng suy ra theo cách đó. Viết $j^2 = 2\binom{j}{2} + \binom{j}{1}$ và áp dụng đẳng thức gậy khúc côn cầu cho từng phần: tổng bằng $2\binom{n+1}{3} + \binom{n+1}{2} = \frac{n(n+1)(2n+1)}{6}$. Tương tự, mỗi lũy thừa $j^r$ là một tổ hợp tuyến tính của $\binom{j}{1}, \dots, \binom{j}{r}$, và đẳng thức gậy khúc côn cầu tính được tổng của nó. Các hệ số của những tổ hợp tuyến tính này là các số Stirling của Chương 8.

## Đẳng thức Vandermonde

::: theorem thm:vandermonde (Đẳng thức Vandermonde)
Với các số nguyên $m, n, k \ge 0$,
$$ \sum_{j=0}^{k} \binom{m}{j} \binom{n}{k-j} = \binom{m+n}{k} . $$ {#eq:bin-vandermonde}
:::

::: proof
Một câu lạc bộ có $m$ nữ và $n$ nam, tất cả $m + n$ thành viên, và vế phải đếm các ủy ban $k$ thành viên của câu lạc bộ. Phân loại các ủy ban theo số nữ $j$ trong ủy ban, từ 0 đến $k$. Một ủy ban có $j$ nữ gồm một tập con $j$ phần tử của nhóm nữ và một tập con $(k-j)$ phần tử của nhóm nam. Hai lựa chọn này độc lập với nhau, nên quy tắc nhân cho $\binom{m}{j}\binom{n}{k-j}$ ủy ban như thế. Quy tắc cộng cộng các lớp lại. Các số hạng có $j > m$ hoặc $k - j > n$ bằng 0, đúng như phải thế: không có ủy ban nào như vậy.
:::

::: lean thm:vandermonde
:::

@fig:vandermonde minh họa trường hợp 4 nữ, 3 nam và các ủy ban 3 người. Ta gọi @eq:bin-vandermonde là **đẳng thức Vandermonde**, và @exr:bin-vandermonde-two-ways chứng minh nó lần thứ hai bằng đại số.

::: figure fig:vandermonde {fig=d1-vandermonde width=0.95}
Đẳng thức Vandermonde với $m = 4$, $n = 3$, $k = 3$. (a) Một câu lạc bộ gồm 4 nữ và 3 nam, với một ủy ban gồm 2 nữ và 1 nam được đánh dấu. (b) 35 ủy ban 3 người, phân loại theo số nữ $j$: $\binom{4}{j}\binom{3}{3-j}$ bằng $1, 12, 18, 4$ với $j = 0, 1, 2, 3$.
:::

Có hai trường hợp riêng đáng biết. Với $n = 1$, đẳng thức chính là quy tắc Pascal, $\binom{m}{k} + \binom{m}{k-1} = \binom{m+1}{k}$. Với $m = n = k$ và tính đối xứng $\binom{n}{n-j} = \binom{n}{j}$, nó cho tổng các bình phương của hàng $n$:
$$ \sum_{j=0}^{n} \binom{n}{j}^2 = \binom{2n}{n} , $$ {#eq:bin-sum-squares}
chẳng hạn $1 + 16 + 36 + 16 + 1 = 70 = \binom{8}{4}$. @exr:bin-sum-squares yêu cầu một chứng minh trực tiếp bằng đường đi trên lưới.

::: example ex:bin-paths-midline (Đường đi qua một đường thẳng)
Mỗi đường đi trên lưới từ $(0,0)$ tới $(m, n)$ cắt đường thẳng $x + y = k$ tại đúng một điểm $(j, k - j)$, sau $k$ bước. Theo @prop:sel-lattice-paths, có $\binom{k}{j}$ cách đi tới điểm đó và $\binom{m+n-k}{m-j}$ cách đi tiếp. Vậy $\sum_j \binom{k}{j}\binom{m+n-k}{m-j} = \binom{m+n}{m}$, đây lại là đẳng thức Vandermonde, với các chữ cái khác.
:::

::: check chk:bin-counting
1. Tính $\binom{3}{3} + \binom{4}{3} + \binom{5}{3} + \binom{6}{3}$ bằng đẳng thức gậy khúc côn cầu, rồi kiểm tra bằng cách cộng trực tiếp.
2. Một cửa hàng có 5 loại trà và 4 loại cà phê. Có bao nhiêu cách chọn 3 đồ uống khác nhau? Viết đáp số thành một tổng theo số loại trà.
3. Theo tính đối xứng, số nào trong tam giác Pascal bằng $\binom{12}{9}$?
:::

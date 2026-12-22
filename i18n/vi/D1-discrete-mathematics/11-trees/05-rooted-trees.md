---
title: Cây có gốc và cây nhị phân
source: content/D1-discrete-mathematics/11-trees/05-rooted-trees.md
source_hash: "d5abd6b2"
translator: agent
reviewed_by: ""
---

Các cây tìm kiếm của Chương 10 có một đỉnh xuất phát, và mỗi đỉnh khác có một đỉnh cha. Một cây có một đỉnh được chọn đặt ở trên cùng là hình dạng của một cây gia phả, của các thư mục trên một ổ đĩa, và của phần lớn các cấu trúc dữ liệu. Mục này đặt tên cho các bộ phận của nó và đếm các cây nhị phân.

## Gốc, cha và con

::: definition def:rooted-tree (Cây có gốc)
Một **cây có gốc** là một cây $T$ cùng với một đỉnh được chọn $r$, gọi là gốc. Với một đỉnh $v \ne r$, [đỉnh cha]{.idx} của $v$ là đỉnh đứng sau $v$ trên đường đi từ $v$ tới $r$, và $v$ là một [đỉnh con]{.idx} của đỉnh cha của nó.
:::

::: lean def:rooted-tree
:::

Mỗi đỉnh khác gốc có đúng một đỉnh cha, còn gốc thì không có. [Độ sâu]{.idx} của $v$ là độ dài của đường đi từ $v$ tới $r$, và [chiều cao]{.idx} của cây là độ sâu lớn nhất. Các đỉnh trên đường đi từ $v$ tới $r$ là các [tổ tiên]{.idx} của $v$, và $v$ là một [hậu duệ]{.idx} của mỗi đỉnh trong số đó. Mỗi đỉnh $v$ là gốc của cây con gồm các hậu duệ của nó. Trong một cây có gốc, người ta thường gọi một đỉnh không có đỉnh con là một lá. Điều này chỉ khác @def:leaf ở gốc: một gốc có bậc 1 có một đỉnh con.

Đỉnh nào của một cây cũng có thể làm gốc, nên một cây có $n$ đỉnh cho $n$ cây có gốc. Hàm đỉnh cha xác định cây: các cạnh là các cặp $\{v, \mathrm{parent}(v)\}$. Đây là cách các chương trình lưu một cây có gốc, như trong cấu trúc union-find của @alg:union-find. Khi các đỉnh con của mỗi đỉnh được xếp theo một thứ tự, từ trái sang phải, cây là một [cây có thứ tự]{.idx}.

## Cây nhị phân

Một [cây nhị phân]{.idx} được định nghĩa bằng đệ quy: nó hoặc là rỗng, hoặc là một gốc cùng với một cây con trái và một cây con phải, mỗi cây con là một cây nhị phân. Gốc của một cây con khác rỗng là một đỉnh con của gốc, đỉnh con trái hoặc đỉnh con phải. Vậy mỗi đỉnh có nhiều nhất hai đỉnh con, và một đỉnh con đơn lẻ hoặc là đỉnh con trái, hoặc là đỉnh con phải. Hai cây nhị phân có hai đỉnh là một gốc có một đỉnh con trái và một gốc có một đỉnh con phải.

::: proposition prop:tree-binary-count (Đếm cây nhị phân)
Cho $b_n$ là số cây nhị phân có $n$ đỉnh. Khi đó $b_0 = 1$ và
$$ b_n = \sum_{k=0}^{n-1} b_k \, b_{n-1-k} \quad (n \ge 1) . $$ {#eq:tree-binary-recurrence}
Vậy $b_n = \frac{1}{n+1} \binom{2n}{n}$, là số Catalan $C_n$.
:::

::: proof
Cây nhị phân duy nhất không có đỉnh nào là cây rỗng. Một cây nhị phân có $n \ge 1$ đỉnh gồm gốc, một cây con trái có một số $k$ đỉnh, $0 \le k \le n - 1$, và một cây con phải có $n - 1 - k$ đỉnh. Hai cây con có thể được chọn độc lập với nhau, nên quy tắc nhân và quy tắc cộng cho @eq:tree-binary-recurrence. Các số Catalan thỏa mãn cùng hệ thức truy hồi với cùng giá trị ban đầu, theo @thm:catalan-formula, nên $b_n = C_n$ theo quy nạp.
:::

::: lean prop:tree-binary-count
:::

Các giá trị đầu tiên là $1, 1, 2, 5, 14, 42$. Một song ánh trực tiếp giải thích công thức này. Cho cây rỗng ứng với từ rỗng, và cây có cây con trái $L$ và cây con phải $R$ ứng với từ $U \, w(L) \, D \, w(R)$. Một cây có $n$ đỉnh cho một từ gồm $n$ chữ $U$ và $n$ chữ $D$, và không tiền tố nào của từ đó có nhiều chữ $D$ hơn chữ $U$. Đây là các đường đi của @cor:bin-paths-below, và có $\frac{1}{n+1}\binom{2n}{n}$ đường đi như vậy. @exr:tree-dyck yêu cầu bạn làm rõ các chi tiết.

## Chiều cao và cỡ

::: proposition prop:tree-binary-height (Chiều cao của một cây nhị phân)
Một cây nhị phân có chiều cao $h$ có nhiều nhất $2^{h+1} - 1$ đỉnh. Vậy một cây nhị phân có $n$ đỉnh có chiều cao ít nhất là $\log_2(n + 1) - 1$.
:::

::: proof
Ở độ sâu $d$ có nhiều nhất $2^d$ đỉnh, vì mỗi đỉnh có nhiều nhất hai đỉnh con. Vậy có nhiều nhất $1 + 2 + \dots + 2^h = 2^{h+1} - 1$ đỉnh.
:::

::: lean prop:tree-binary-height
:::

Cận này là lý do các cây tìm kiếm nhanh: một cây nhị phân lưu $n$ khóa có thể có chiều cao gần $\log_2 n$, và một lần tìm kiếm đi theo một đường đi từ gốc. Nó cũng là nền tảng của một cận cho việc sắp xếp. Một phương pháp sắp xếp so sánh hai khóa ở mỗi bước đi theo một cây nhị phân có các lá là $n!$ thứ tự có thể, nên có một thứ tự cần ít nhất $\log_2 n!$ phép so sánh, xấp xỉ $n \log_2 n$.

::: example ex:tree-full-binary (Cây nhị phân đầy đủ)
Một cây nhị phân là đầy đủ khi mỗi đỉnh có 0 hoặc 2 đỉnh con. Một cây nhị phân đầy đủ có $i$ đỉnh trong thì có $i + 1$ lá. Ta đếm các cạnh theo hai cách: mỗi đỉnh trong có hai cạnh đi xuống, nên $m = 2i$, và $m = n - 1 = i + \ell - 1$. Vậy $\ell = i + 1$. Một giải đấu loại trực tiếp có $\ell$ người chơi là một cây nhị phân đầy đủ với các người chơi là lá, và nó có $\ell - 1$ trận đấu.
:::

::: check chk:tree-rooted
1. Trong cây của tìm kiếm theo chiều rộng từ $s$ ở @fig:spanning-tree, những đỉnh nào có độ sâu 2? Chiều cao của cây là bao nhiêu?
2. Hãy vẽ năm cây nhị phân có ba đỉnh.
3. Một cây nhị phân có 100 đỉnh. Chiều cao nhỏ nhất mà nó có thể có là bao nhiêu?
:::

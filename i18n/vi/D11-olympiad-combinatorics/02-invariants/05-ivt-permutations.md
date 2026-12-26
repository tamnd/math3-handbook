---
title: "Tính chẵn lẻ của một hoán vị"
source: content/D11-olympiad-combinatorics/02-invariants/05-ivt-permutations.md
source_hash: "b450399a"
translator: agent
reviewed_by: ""
---

Nhiều quá trình di chuyển các đối tượng giữa các vị trí: các quân trong một hộp, các lá bài trong một bộ bài, người trong một hàng đợi. Khi đó một trạng thái là một [[permutation|hoán vị]], và một nước đi thay đổi hoán vị. Mục này tìm một bất biến dùng được cho mọi quá trình như vậy, tính chẵn lẻ của số nghịch thế, và dùng nó để giải quyết trò chơi mười lăm ô.

## Nghịch thế

Viết một hoán vị của $1, 2, \dots, n$ thành danh sách $p_1 p_2 \dots p_n$ các giá trị của nó. Một nghịch thế của $p$ là một cặp vị trí $i < j$ với $p_i > p_j$: hai phần tử đứng sai thứ tự. Ta viết $\operatorname{inv}(p)$ cho số nghịch thế. Hoán vị đồng nhất $1 2 \dots n$ không có nghịch thế nào, và danh sách đảo ngược $n \dots 2 1$ có cả $\binom{n}{2}$ cặp đều là nghịch thế.

Ví dụ, $p = 3\,6\,1\,5\,2\,4$ có các nghịch thế
$$ (3,1),\ (3,2),\ (6,1),\ (6,5),\ (6,2),\ (6,4),\ (5,2),\ (5,4) , $$
được viết ở đây dưới dạng các cặp giá trị, nên $\operatorname{inv}(p) = 8$. @fig:ivt-inversions vẽ $p$ thành các sợi dây, và mỗi nghịch thế là một chỗ cắt nhau của hai sợi dây. Nghịch thế được nghiên cứu vì chính nó trong D2. Ở đây ta chỉ cần tính chẵn lẻ của chúng.

::: figure fig:ivt-inversions {fig=d11-ivt-inversions}
Hoán vị $3\,6\,1\,5\,2\,4$ dưới dạng các sợi dây. Một sợi dây nối mỗi số ở hàng trên với vị trí của nó ở hàng dưới. Hai sợi dây cắt nhau khi và chỉ khi các số của chúng tạo thành một nghịch thế, và có 8 chỗ cắt nhau.
:::

## Một phép đổi chỗ thay đổi tính chẵn lẻ

Một phép đổi chỗ, hay phép chuyển vị, đổi chỗ hai phần tử của danh sách và để nguyên các phần tử khác. Hai phần tử đó không cần kề nhau.

::: theorem thm:ivt-swap-parity (Một phép đổi chỗ thay đổi tính chẵn lẻ của số nghịch thế)
Nếu $q$ được tạo ra từ hoán vị $p$ bằng cách đổi chỗ hai phần tử, thì $\operatorname{inv}(q) - \operatorname{inv}(p)$ là số lẻ.
:::

::: proof
Cho các phần tử được đổi chỗ đứng ở các vị trí $i < j$, với các giá trị $a = p_i$ và $b = p_j$. Một cặp vị trí không chứa $i$ cũng không chứa $j$ có cùng hai giá trị theo cùng thứ tự trong $p$ và trong $q$. Lấy một vị trí $k < i$. Trong cả hai danh sách, phần tử $p_k$ đứng trước cả $a$ và $b$, nên hai cặp $\{k, i\}$ và $\{k, j\}$ gộp lại chứa cùng số nghịch thế trong $p$ và trong $q$. Trường hợp $k > j$ cũng tương tự. Vậy chỉ có hai loại cặp có thể thay đổi số đếm.

Bản thân cặp $\{i, j\}$ chứa $a, b$ trong $p$ và $b, a$ trong $q$. Nó là một nghịch thế trong đúng một trong hai danh sách, nên nó thay đổi số đếm $\pm 1$.

Lấy một vị trí $k$ với $i < k < j$ và giá trị $c = p_k$. Trong $p$, các cặp $\{i, k\}$ và $\{k, j\}$ so sánh $a$ đứng trước $c$ và $c$ đứng trước $b$. Trong $q$, chúng so sánh $b$ đứng trước $c$ và $c$ đứng trước $a$. Nếu $c$ nằm giữa $a$ và $b$ về độ lớn, cả hai cặp đều là nghịch thế trong một danh sách và không cặp nào là nghịch thế trong danh sách kia, nên số đếm thay đổi $\pm 2$. Nếu $c$ nhỏ hơn cả hai hoặc lớn hơn cả hai, đúng một trong hai cặp là nghịch thế trong mỗi danh sách, và số đếm không thay đổi.

Tổng thay đổi là $\pm 1$ cộng với một tổng các số hạng trong $\{-2, 0, 2\}$, nên nó là số lẻ.
:::

::: lean thm:ivt-swap-parity
:::

@fig:ivt-swap cho thấy phép đếm của chứng minh với một phép đổi chỗ.

::: figure fig:ivt-swap {fig=d11-ivt-swap}
Đổi chỗ các phần tử 5 và 1 của $2\,5\,3\,6\,1\,4$ cho $2\,1\,3\,6\,5\,4$, và số nghịch thế giảm từ 7 xuống 4. Cặp được đổi chỗ mất 1 nghịch thế, phần tử ở giữa 3 mất 2, và phần tử ở giữa 6 không mất cũng không được thêm.
:::

Có hai điều suy ra từ đây. Mọi hoán vị đều có thể được sắp xếp thành hoán vị đồng nhất bằng các phép đổi chỗ, và mỗi phép đổi chỗ thay đổi $\operatorname{inv}$ một số lẻ. Vậy nếu $k$ phép đổi chỗ đưa $p$ tới hoán vị đồng nhất, thì $k \equiv \operatorname{inv}(p) \pmod 2$.

::: corollary cor:ivt-swap-count (Số phép đổi chỗ có tính chẵn lẻ cố định)
Nếu một hoán vị $p$ được viết thành tích của $k$ phép đổi chỗ theo một cách và của $l$ phép đổi chỗ theo một cách khác, thì $k \equiv l \equiv \operatorname{inv}(p) \pmod 2$.
:::

::: lean cor:ivt-swap-count
:::

Một hoán vị là chẵn nếu $\operatorname{inv}(p)$ chẵn và là lẻ trong trường hợp ngược lại. Dấu của một hoán vị trong đại số tuyến tính, $+1$ cho hoán vị chẵn và $-1$ cho hoán vị lẻ, dựa trên hệ quả này. Theo ngôn ngữ [[cycle-decomposition|phân tích chu trình]], một chu trình độ dài $m$ là tích của $m - 1$ phép đổi chỗ, nên một hoán vị của $n$ phần tử với $c$ chu trình, kể cả các điểm bất động, là tích của $n - c$ phép đổi chỗ.

## Trò chơi mười lăm ô

Đánh số các ô của hộp bốn nhân bốn từ 1 tới 16, theo từng hàng từ góc trên bên trái, và gọi ô trống là chỗ trống. Đọc một vị trí thành một danh sách 16 phần tử, các quân theo thứ tự của các ô, với chỗ trống là phần tử 16. Vị trí đã giải xong là hoán vị đồng nhất $1\,2 \dots 16$, với chỗ trống ở góc dưới bên phải.

Một nước đi trượt một quân vào chỗ trống. Trong danh sách, nó đổi chỗ phần tử 16 với phần tử của một ô kề bên. Đó là một phép đổi chỗ, nên theo @thm:ivt-swap-parity mọi nước đi đều thay đổi tính chẵn lẻ của $\operatorname{inv}$. Đồng thời chỗ trống di chuyển một ô lên, xuống, sang trái hoặc sang phải. Cho $d$ là số hàng cộng với số cột giữa chỗ trống và góc dưới bên phải. Mỗi nước đi thay đổi $d$ đúng 1, nên nó cũng thay đổi tính chẵn lẻ của $d$.

::: theorem thm:ivt-fifteen (Trò chơi mười lăm ô)
Với một vị trí của trò chơi mười lăm ô, cho $\operatorname{inv}$ là số nghịch thế của danh sách của nó và $d$ là khoảng cách từ chỗ trống tới góc dưới bên phải, như ở trên. Tính chẵn lẻ của $\operatorname{inv} + d$ là một bất biến. Một vị trí với $\operatorname{inv} + d$ lẻ không thể giải được.
:::

::: proof
Một nước đi thay đổi $\operatorname{inv}$ một số lẻ và $d$ một lượng $\pm 1$, nên nó thay đổi $\operatorname{inv} + d$ một số chẵn. Vị trí đã giải xong có $\operatorname{inv} = 0$ và $d = 0$. Theo phép thử bất biến, @prop:ivt-unreachable, một vị trí với $\operatorname{inv} + d$ lẻ không thể đạt tới nó.
:::

Vị trí của năm 1880, bên phải của @fig:ivt-opening, có hai quân 14 và 15 đổi chỗ và chỗ trống ở góc của nó. Danh sách của nó có một nghịch thế, cặp $(15, 14)$, và $d = 0$, nên $\operatorname{inv} + d = 1$ là số lẻ. Không có dãy nước đi nào giải được nó.

Định lý này là nửa đầu bài báo năm 1879 của W. W. Johnson và W. E. Story [@johnson1879]. Nửa sau chỉ ra rằng mọi vị trí với $\operatorname{inv} + d$ chẵn đều có thể giải được. Vậy bất biến chia $16!$ vị trí thành hai lớp có cùng kích thước, và bên trong mỗi lớp mọi vị trí đều đạt tới được mọi vị trí khác. Mục 6 chứng minh một mệnh đề như vậy cho trò chơi tám ô nhỏ hơn bằng một phép tìm kiếm trên máy tính, và @exr:ivt-fifteen-solvable đòi hỏi chứng minh cho trò chơi mười lăm ô.

::: check chk:ivt-permutations
1. Đếm số nghịch thế của $2\,4\,1\,3$ và của $4\,3\,2\,1$.
2. Một trò chơi mười lăm ô hiện các quân theo thứ tự 15, 14, $\dots$, 1, theo từng hàng, với chỗ trống ở góc dưới bên phải. Nó có thể giải được không?
3. Viết hoán vị $2\,3\,1$ thành tích của các phép đổi chỗ. Bạn cần bao nhiêu phép đổi chỗ, và tính chẵn lẻ của số nghịch thế của nó là gì?
:::

---
title: "Lời giải"
source: content/D3-graph-theory/09-directed-graphs/solutions.md
source_hash: "207c9141"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dig-basics
1. Đỉnh 1 phải đứng đầu và đỉnh 4 đứng cuối, nên các thứ tự là $1, 2, 3, 4$ và $1, 3, 2, 4$.
2. Vế trái của @eq:dig-degree-sum bằng 0 với mọi tập $X$, nên $a^{+}(X) = a^{-}(X)$.
3. Bắt đầu tại một đỉnh bất kỳ và đi theo các cung rời khỏi nó lâu nhất có thể. Không đỉnh nào lặp lại, vì đồ thị không có chu trình có hướng, nên hành trình dừng sau nhiều nhất $n$ bước, tại một đích. Đỉnh cuối cùng của một thứ tự tô pô cũng là một đích.
:::

::: answer chk:dig-strong
1. Các thành phần là $\{1, 2, 3\}$, $\{4, 5\}$ và $\{6\}$. Đồ thị co là đường đi $\{1, 2, 3\} \to \{4, 5\} \to \{6\}$, từ các cung $34$ và $56$.
2. Nếu $D$ mạnh, một đường đi từ một đỉnh của $X$ tới một đỉnh ngoài $X$ dùng một cung rời khỏi $X$. Ngược lại, cho $R$ là tập các đỉnh mà $v$ tới được. Không có cung nào rời khỏi $R$, nên $R = V$. Điều này đúng với mọi $v$, nên $D$ mạnh.
3. $K_4$ và $K_{2,3}$ liên thông và không có cầu, nên chúng có định hướng mạnh theo @thm:dig-robbins. Mọi cạnh của $P_4$ đều là cầu, nên $P_4$ không có định hướng mạnh nào.
:::

::: answer chk:dig-tournaments
1. Có $2^3 = 8$ giải đấu. Hai trong số đó là chu trình có hướng, và 6 giải đấu còn lại bắc cầu, mỗi giải đấu ứng với một thứ tự của $1, 2, 3$.
2. Phép chèn nhị phân thử 3 trước. Đỉnh $v$ thua 3, nên nó thử 4, và $v$ thắng 4. Vậy nó cho $1 \to 2 \to 3 \to v \to 4$. Chứng minh thấy $v \to 1$ và đặt $v$ lên đầu: $v \to 1 \to 2 \to 3 \to 4$.
3. Không. Một đỉnh thắng đỉnh kia, và đỉnh thua không thể tới được đỉnh thắng.
:::

::: answer chk:dig-kings-scores
1. Các tổng riêng của $(0, 2, 2, 2)$ là $0, 2, 4, 6 \ge 0, 1, 3, 6$, nên nó là một dãy điểm. Với $(0, 0, 3, 3)$, tổng của hai điểm nhỏ nhất là $0 < 1$, nên nó không phải.
2. Chỉ 1 là vua, vì không đỉnh nào khác tới được 1.
3. $\binom{5}{3} - 5 \binom{2}{2} = 10 - 5 = 5$.
:::

::: answer chk:dig-gallai-roy
1. Tô chu trình $v_1 \dots v_5$ bằng $1, 2, 1, 2, 3$ và định hướng mỗi cạnh từ màu nhỏ hơn tới màu lớn hơn. Một đường đi đi lên theo màu, nên $\ell(D) \le 2$, và $v_3 \to v_4 \to v_5$ có hai cung. Nếu $\ell(D) = 1$ thì @thm:dig-gallai-roy cho $\chi(C_5) \le 2$, điều này sai.
2. $P(C_4, -1) = (-2)^4 + (-2) = 14$, nên $C_4$ có 14 định hướng không chu trình. Thật vậy, chỉ 2 trong 16 định hướng là chu trình có hướng.
3. Không đường đi nào có hai cung, vì đỉnh giữa của nó sẽ không phải nguồn cũng không phải đích. Vậy $\ell(D) \le 1$, $\chi(G) \le 2$, và $G$ là hai phía.
:::

::: answer chk:dig-de-bruijn
1. Tám từ, đọc từ mỗi vị trí vòng qua điểm cuối, là $000$, $001$, $010$, $101$, $011$, $111$, $110$ và $100$. Đây là mọi từ nhị phân độ dài 3.
2. Nó có $3^1 = 3$ đỉnh và $3^2 = 9$ cung, ba trong số đó là khuyên.
3. Có. Đỉnh 1 có bậc vào và bậc ra bằng 2, các đỉnh khác có 1 và 1, và đồ thị nền liên thông. Một chu trình Euler là $1 \to 2 \to 3 \to 1 \to 4 \to 1$.
:::

::: answer chk:dig-kernels
1. Quyết định từ cuối theo @eq:dig-kernel-rule: 5 vào, 4 ra, 3 vào, 2 ra, 1 vào. Nhân là $\{1, 3, 5\}$.
2. Một nửa nhân là độc lập, nên nó có nhiều nhất một đỉnh, và tập rỗng không thỏa mãn. Tập $\{1\}$ thỏa mãn: $3 \to 1$ và $2 \to 3 \to 1$. Theo tính đối xứng, mỗi đỉnh trong ba đỉnh cho một nửa nhân, nên nó không duy nhất.
3. Đồ thị có một đích, như trong @chk:dig-basics, và mỗi đích nằm trong nhân.
:::

## Bài tập

::: solution exr:dig-topological-count
Nếu $D$ có một đường đi Hamilton $v_1 \to \dots \to v_n$, mọi thứ tự tô pô đặt $v_i$ trước $v_{i+1}$, nên nó là $v_1, \dots, v_n$. Ngược lại, cho $v_1, \dots, v_n$ là thứ tự tô pô duy nhất. Nếu $v_i v_{i+1}$ không phải là một cung với một $i$ nào đó, đổi chỗ $v_i$ và $v_{i+1}$. Không có cung nào đi từ $v_{i+1}$ tới $v_i$, nên danh sách mới lại là một thứ tự tô pô, điều này sai. Vậy mọi cung $v_i v_{i+1}$ đều có, và chúng tạo thành một đường đi Hamilton.
:::

::: solution exr:dig-strong-components
Các thành phần là $\{1, 2\}$, $\{3, 4, 5\}$ và $\{6, 7, 8\}$, với các chu trình $1 \to 2 \to 1$, $3 \to 4 \to 5 \to 3$ và $6 \to 7 \to 8 \to 6$. Đồ thị co là đường đi $\{1, 2\} \to \{3, 4, 5\} \to \{6, 7, 8\}$, từ các cung $23$ và $46$. Khi các đỉnh được đặt lại tên là $0, \dots, 7$, `Strong` cho thành phần đích $\{6, 7, 8\}$ số 0 và thành phần nguồn số 2.
:::

::: solution exr:dig-scores
Chín dãy thỏa mãn @eq:dig-landau là $(0, 1, 2, 3, 4)$, $(0, 1, 3, 3, 3)$, $(0, 2, 2, 2, 4)$, $(0, 2, 2, 3, 3)$, $(1, 1, 1, 3, 4)$, $(1, 1, 2, 2, 4)$, $(1, 1, 2, 3, 3)$, $(1, 2, 2, 2, 3)$ và $(2, 2, 2, 2, 2)$. Theo @exr:dig-strong-scores, các dãy mạnh là những dãy có các tổng riêng trước tổng cuối luôn lớn hơn $0, 1, 3, 6$: $(1, 1, 2, 3, 3)$, $(1, 2, 2, 2, 3)$ và $(2, 2, 2, 2, 2)$.
:::

::: solution exr:dig-transitive-triangle
Một giải đấu bắc cầu không có chu trình có hướng nào, theo @prop:dig-transitive. Ngược lại, cho $T$ không bắc cầu. Khi đó $u \to v$ và $v \to w$ với $u, v, w$ nào đó, nhưng không có $u \to w$. Các đỉnh $u$ và $w$ khác nhau, vì các cung $uv$ và $vu$ không thể cùng có mặt. Vậy $w \to u$, và $u \to v \to w \to u$ là một chu trình có hướng độ dài 3.
:::

::: solution exr:dig-count-n4
Các giải đấu bắc cầu cho $(0, 1, 2, 3)$, mỗi giải đấu ứng với một trong $4! = 24$ thứ tự. Với $(1, 1, 1, 3)$, chọn đỉnh thắng mọi đỉnh khác và một trong 2 chu trình có hướng trên phần còn lại: $4 \cdot 2 = 8$. Với $(0, 2, 2, 2)$, chọn đỉnh thua mọi đỉnh khác theo cùng cách: 8. Có $64 - 40 = 24$ giải đấu còn lại có $(1, 1, 2, 2)$, vì không có dãy điểm nào khác.
:::

::: solution exr:dig-unique-path
Theo @prop:dig-transitive, giải đấu đến từ một thứ tự $v_1, \dots, v_n$, với $v_i \to v_j$ khi $i < j$. Mọi cung đi về phía trước theo thứ tự này, nên một đường đi có hướng thăm các đỉnh của nó theo thứ tự tăng. Khi đó một đường đi qua mọi đỉnh là $v_1 \to v_2 \to \dots \to v_n$, và đây là một đường đi. Vậy có đúng một đường như vậy. @exr:dig-topological-count cho cùng kết quả, vì một đường đi Hamilton của một đồ thị không chu trình là một thứ tự tô pô.
:::

::: solution exr:dig-de-bruijn-3-2
Các đỉnh là các chữ $0, 1, 2$, và $a \to b$ là một cung với mọi $a$ và $b$, là khuyên khi $a = b$. Một chu trình Euler từ 0 là
$$ 0 \to 0 \to 1 \to 0 \to 2 \to 1 \to 1 \to 2 \to 2 \to 0 , $$
và các chữ cuối của nó cho dãy $0\,1\,0\,2\,1\,1\,2\,2\,0$. Chín từ của nó, đọc vòng qua điểm cuối, là $01, 10, 02, 21, 11, 12, 22, 20, 00$. `DeBruijn(3, 2)` trả về dãy này.
:::

::: solution exr:dig-three-kings
Trước hết ta chứng minh gợi ý. Cho $I$ là tập các đỉnh thắng $u$, với $I$ khác rỗng, và cho $w$ là một vua của giải đấu con trên $I$, theo @thm:dig-landau-king. Khi đó $w$ tới được mỗi đỉnh của $I$ sau nhiều nhất hai bước bên trong $I$. Nó thắng $u$, và nó tới được mỗi đỉnh mà $u$ thắng theo $w \to u \to x$. Vậy $w$ là một vua của $T$.

Bây giờ cho $v$ là một vua của $T$. Có một đỉnh thắng $v$, nên gợi ý cho một vua $w$ thắng $v$. Có một đỉnh thắng $w$, nên gợi ý cho một vua $x$ thắng $w$. Khi đó $x \ne w$, và $x \ne v$ vì $w$ thắng $v$. Vậy $v$, $w$ và $x$ là ba vua.
:::

::: solution exr:dig-robbins-dfs
Mọi cạnh cây hướng ra xa $r$, nên $r$ tới được mọi đỉnh. Theo @prop:conn-dfs-ancestor, mỗi cạnh không nằm trong cây nối một đỉnh với một tổ tiên của nó, nên nó hướng về tổ tiên đó. Cho $v \ne r$, cho $p$ là cha của nó, và cho $S$ là tập các hậu duệ của $v$, với $v$ thuộc $S$. Cạnh $vp$ không phải là cầu, nên có một cạnh khác nối $S$ với một đỉnh ngoài $S$. Cạnh cây duy nhất rời khỏi $S$ là $vp$, nên cạnh này nối một hậu duệ $x$ của $v$ với một tổ tiên thực sự $y$ của $v$. Khi đó $v$ tới được $x$ theo các cung cây rồi tới $y$. Vậy mọi đỉnh tới được một đỉnh gần gốc hơn, và theo quy nạp theo độ sâu, mọi đỉnh tới được $r$. Vậy định hướng là mạnh.
:::

::: solution exr:dig-camion-direct
Một giải đấu mạnh không có đỉnh nào thắng mọi đỉnh khác, vì không đỉnh nào khác có thể tới được nó. Vậy $T$ không bắc cầu, và theo @prop:dig-transitive nó có một chu trình có hướng. Cho $C = v_0 \to v_1 \to \dots \to v_{k-1} \to v_0$ là một chu trình dài nhất, và giả sử $k < n$. Trong một giải đấu, mọi chu trình có hướng có ít nhất 3 đỉnh, nên $k \ge 3$. Nếu một đỉnh $x$ ngoài $C$ thắng một đỉnh của $C$ và thua một đỉnh khác, thì $v_i \to x \to v_{i+1}$ với một $i$ nào đó, và ta có thể chèn $x$ vào $C$. Nếu không, cho $A$ là các đỉnh ngoài $C$ thắng mọi đỉnh của $C$, và $B$ là các đỉnh thua mọi đỉnh của $C$. Như trong chứng minh của @thm:dig-moon, $A$ và $B$ khác rỗng, và có một $b \in B$ thắng một $a \in A$. Khi đó $v_0 \to b \to a \to v_2 \to \dots \to v_{k-1} \to v_0$ là một chu trình độ dài $k + 1$. Cả hai trường hợp đều mâu thuẫn với cách chọn $C$, nên $k = n$.
:::

::: solution exr:dig-strong-scores
Cho $T$ không mạnh. Theo phần thảo luận sau @thm:dig-moon, các thành phần liên thông mạnh xếp thành một hàng $T_1, \dots, T_k$ với $k \ge 2$. Cho $T_k$ có $m < n$ đỉnh. Các đỉnh của nó chỉ thắng bên trong $T_k$, nên điểm của chúng nhiều nhất là $m - 1$ và có tổng bằng $\binom{m}{2}$. Mọi đỉnh khác thắng mọi đỉnh của $T_k$, nên điểm của nó ít nhất là $m$. Vậy $m$ điểm nhỏ nhất thuộc về $T_k$, và $s_1 + \dots + s_m = \binom{m}{2}$.

Ngược lại, cho $s_1 + \dots + s_k = \binom{k}{2}$ với một $k < n$ nào đó, và cho $X$ là $k$ đỉnh có các điểm này. Chúng thắng $\binom{k}{2}$ trận đấu giữa chúng với nhau, nên chúng không thắng trận nào với các đỉnh khác. Không có cung nào rời khỏi $X$, nên $T$ không mạnh.
:::

::: solution exr:dig-richardson-strong
Cho $W_1$ và $W_2$ là các hành trình từ $r$ tới $v$ có độ dài khác tính chẵn lẻ, và cho $P$ là một hành trình từ $v$ tới $r$. Khi đó $W_1 P$ và $W_2 P$ là các hành trình khép kín, và một trong hai có độ dài lẻ. Một hành trình khép kín độ dài lẻ chứa một chu trình có hướng độ dài lẻ: nếu một đỉnh lặp lại bên trong nó, nó tách thành hai hành trình khép kín ngắn hơn, và một trong hai là lẻ. Điều này mâu thuẫn với giả thiết.

Vậy mỗi đỉnh $v$ có một tính chẵn lẻ $p(v)$, là tính chẵn lẻ của mọi hành trình từ $r$ tới $v$, và $p(w) \ne p(v)$ với mỗi cung $vw$. Cho $K$ là tập các đỉnh có $p(v) = 0$, chính là các đỉnh có khoảng cách chẵn từ $r$. Không có cung nào có cả hai đầu mút trong $K$, nên $K$ độc lập. Nếu $D$ có một đỉnh thì $K = \{r\}$. Nếu không, mỗi đỉnh $v \notin K$ có một cung $vw$ rời khỏi nó, vì $D$ mạnh, và $p(w) = 0$, nên $w \in K$. Vậy $K$ là một nhân.
:::

::: solution exr:dig-insertion-count
Cố định thuật toán, và chạy nó trên $n!$ giải đấu bắc cầu trên $n$ đỉnh. Các câu hỏi của nó và các câu trả lời tạo thành một cây nhị phân, và mỗi đầu vào dẫn tới một lá. Trên một giải đấu bắc cầu, đường đi Hamilton duy nhất là thứ tự của giải đấu, theo @exr:dig-unique-path. Các thứ tự khác nhau cho các đường đi khác nhau, nên $n!$ đầu vào kết thúc tại $n!$ lá khác nhau. Một cây nhị phân độ sâu $d$ có nhiều nhất $2^d$ lá, nên $2^d \ge n!$ và $d \ge \log_2 n!$. Vì $\log_2 n! = n \log_2 n - O(n)$, phép chèn nhị phân là tốt nhất có thể, sai khác các số hạng bậc thấp.
:::

::: solution exr:dig-robbins-paper
Robbins hỏi khi nào mọi đường phố của một thị trấn có thể được biến thành đường một chiều sao cho người ta vẫn lái xe được từ bất kỳ nơi nào tới bất kỳ nơi nào khác. Câu trả lời của ông là @thm:dig-robbins: khi và chỉ khi không đường phố nào là cầu. Chứng minh của ông mở rộng dần một phần được định hướng mạnh của đồ thị bằng cách thêm các đường đi có cả hai đầu mút nằm trong phần đó, như chứng minh bằng tai ở đây.
:::

::: solution exr:dig-landau-paper
Landau nghiên cứu quan hệ thống trị giữa các thành viên của một bầy động vật, như thứ bậc mổ nhau của gà mái, và hỏi những danh sách số trận thắng nào có thể xảy ra. Chứng minh của ông cho định lý về điểm dài hơn chứng minh ở đây. Nhiều chứng minh ngắn đến sau, và chứng minh bằng định lý Hall là một trong số đó. Nó biến câu hỏi thành một bài toán ghép các trận đấu với các trận thắng.
:::

::: solution exr:dig-semi-kernel-paper
Chvátal và Lovász tìm một tập độc lập $S$ sao cho mọi đỉnh ngoài $S$ có thể được tới từ $S$ theo một đường đi độ dài nhiều nhất 2. Áp dụng cho đồ thị có mọi cung bị đảo chiều, đây là @thm:dig-semi-kernel. Phép quy nạp của họ bỏ một đỉnh cùng với các đầu của các cung rời khỏi nó, đây là chứng minh của ta với các cung bị đảo chiều.
:::

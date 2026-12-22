---
title: Lời giải
source: content/D3-graph-theory/03-factors/solutions.md
source_hash: "0954ce0c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fctr-factors
1. Vòng 2: các cạnh $5\,2$, $1\,3$ và $0\,4$.
2. Mỗi cạnh có một đầu mút trong $X$ và một đầu mút trong $Y$. Vậy $k \lvert X \rvert = m = k \lvert Y \rvert$, và $k \ge 1$ cho $\lvert X \rvert = \lvert Y \rvert$.
3. Một 1-nhân tử cần $n$ chẵn. Khi đó mọi $r$ với $1 \le r \le n - 1$ đều được: hợp của $r$ nhân tử của một phân tích 1-nhân tử của $K_n$ là $r$-chính quy và chứa một 1-nhân tử.
:::

::: answer chk:fctr-petersen
1. Cận $\lvert F \rvert \le r - 1$ cho $rq - 2 \lvert F \rvert \ge rq - 2(r - 1)$. Độ liên thông cạnh cho $\lvert [K, \overline{K}] \rvert \ge r - 1$ với mỗi thành phần lẻ $K$.
2. Chỉ với $z'$. Mọi cặp ghép hoàn hảo đều chứa cầu, theo @prop:fctr-bridge-no-matching.
3. Chẳng hạn $\{0\,1, 2\,3, 4\,9, 5\,7, 6\,8\}$.
:::

::: answer chk:fctr-two-factors
1. Các cung $0 \to 1 \to 2 \to 3 \to 4 \to 5 \to 0$ cho cặp ghép hoàn hảo $\{0^+ 1^-, 1^+ 2^-, \dots, 5^+ 0^-\}$ của $H$. 2-nhân tử của nó là lục giác $0\,1\,2\,3\,4\,5$.
2. Chu trình Euler của mỗi chu trình đi vòng quanh nó. Khi đó mỗi $u^+$ và mỗi $u^-$ có một cạnh trong $H$, nên bản thân $H$ là một cặp ghép hoàn hảo. Chứng minh trả về $G$.
3. $C_1 = 6, 1, 2, 0, 3, 5, 4, 6$. Đó là chu trình ở giữa của @fig:fctr-walecki, với các dây cung $1\,2$, $2\,0$, $0\,3$, $3\,5$ và $5\,4$.
:::

::: answer chk:fctr-claw-free
1. $K_{2,3}$ có chứa vuốt: một đỉnh ở phía có hai đỉnh có ba đỉnh kề, và chúng không kề nhau. Khối bát diện không chứa vuốt: bốn đỉnh kề của một đỉnh tạo thành một chu trình 4 đỉnh, và ba đỉnh bất kỳ của một chu trình 4 đỉnh chứa hai đỉnh kề nhau.
2. Thành phần mới có $1$ đỉnh là $s$, một số lẻ đỉnh từ mỗi thành phần trong $a$ thành phần lẻ, và một số chẵn đỉnh từ các thành phần khác. Vậy kích thước của nó có cùng tính chẵn lẻ với $1 + a$.
3. Đồ thị Petersen không có tam giác, nên ba đỉnh kề của một đỉnh đôi một không kề nhau và cùng với đỉnh đó tạo thành một vuốt. @fig:fctr-every-edge cho thấy một cặp ghép hoàn hảo.
:::

::: answer chk:fctr-f-factor
1. $4m - n = 60 - 10 = 50$: mỗi đỉnh cho ba đỉnh ngoài và hai đỉnh trong.
2. Không có đỉnh trong nào. $G_f$ là một tập gồm $m$ cạnh rời nhau, mỗi cạnh ứng với một cạnh của $G$, và nó là cặp ghép hoàn hảo của chính nó. $f$-nhân tử chính là $G$.
3. Không. Tổng 14 là chẵn, nhưng với $k = 2$ điều kiện trở thành $8 \le 2 + 2 + 1 + 1 = 6$.
:::

## Bài tập

::: solution exr:fctr-small
1. Với $K_4$: $\{01, 23\}$, $\{02, 13\}$, $\{03, 12\}$. Với $K_{3,3}$ có hai phía $a_0, a_1, a_2$ và $b_0, b_1, b_2$: nhân tử $F_t = \{a_i b_{i+t}\}$, với chỉ số lấy modulo 3, cho $t = 0, 1, 2$.
2. Một 2-nhân tử là một tập các chu trình độ dài ít nhất 3 đi qua cả 5 đỉnh, và $5$ không phải là tổng của hai độ dài như vậy. Vậy nó là một chu trình 5 đỉnh. Cách dựng của Walecki với $k = 2$ cho các chu trình $4\,0\,1\,3\,2$ và $4\,1\,2\,0\,3$.
3. Các cặp ghép hoàn hảo của $K_4$ là ba cặp ghép của phần 1. Tam giác $012$ chứa $01$, $02$ và $12$, mỗi cặp ghép một cạnh.
:::

::: solution exr:fctr-figures
1. `Walecki(3)` trả về $6\,0\,1\,5\,2\,4\,3$, $\ 6\,1\,2\,0\,3\,5\,4$ và $6\,2\,3\,1\,4\,0\,5$, ba chu trình của hình.
2. Kết quả phụ thuộc vào chu trình Euler và cặp ghép mà các chương trình tìm được, nên có thể khác với hình. Trong mọi trường hợp chương trình trả về hai nhân tử 2-chính quy phân hoạch 12 cạnh.
3. Với $f(v) = 1$, kết quả là một cặp ghép hoàn hảo có 5 cạnh. Với $f(v) = 2$, đó là một 2-nhân tử có 10 cạnh. Đồ thị Petersen không có chu trình Hamilton, nên 2-nhân tử là hai chu trình 5 đỉnh.
:::

::: solution exr:fctr-claw-check
Chu trình $C_n$, đồ thị đầy đủ $K_n$ và $K_{2,2} = C_4$ không chứa vuốt: trong một chu trình mỗi đỉnh chỉ có hai đỉnh kề, và trong $K_n$ mọi đỉnh kề đều kề nhau. Hình lập phương $Q_3$ thì có: nó là đồ thị hai phía, nên ba đỉnh kề của một đỉnh đôi một không kề nhau. Đồ thị đường của $K_4$ là khối bát diện, không chứa vuốt, như mọi đồ thị đường.
:::

::: solution exr:fctr-count-k6
Mỗi phân tích 1-nhân tử có đúng một nhân tử chứa $01$. Nhân tử này gồm $01$ cùng một cặp ghép hoàn hảo của $K_4$ trên $\{2, 3, 4, 5\}$, nên có ba lựa chọn. Do tính đối xứng, lấy $\{01, 23, 45\}$. Phần còn lại là khối bát diện với các cặp đối diện $\{0, 1\}$, $\{2, 3\}$ và $\{4, 5\}$.

Nhân tử của khối bát diện đi qua $02$ là $\{02, 14, 35\}$ hoặc $\{02, 15, 34\}$. Phép đổi chỗ 4 và 5 biến cái này thành cái kia, nên lấy cái thứ nhất. Nhân tử đi qua $03$ phải tránh $14$, nên nó là $\{03, 15, 24\}$. Nhân tử đi qua $04$ phải tránh $35$ và $15$, nên nó là $\{04, 13, 25\}$. Nhân tử cuối cùng là $\{05, 12, 34\}$. Vậy khối bát diện có đúng hai phân tích 1-nhân tử, và $K_6$ có $3 \cdot 2 = 6$. Một phép duyệt bằng máy tính xác nhận điều này.
:::

::: solution exr:fctr-hamiltonian-cubic
Một đồ thị bậc ba có $3n = 2m$, nên $n$ chẵn. Một chu trình Hamilton $C$ có $n$ cạnh, và các cạnh ở vị trí lẻ và ở vị trí chẵn của nó tạo thành hai cặp ghép hoàn hảo $M_1$ và $M_2$. Mỗi đỉnh có một cạnh nằm ngoài $C$, nên phần còn lại $M_3 = E(G) \setminus E(C)$ cũng là một cặp ghép hoàn hảo. Khi đó $\{M_1, M_2, M_3\}$ là một phân tích 1-nhân tử.
:::

::: solution exr:fctr-gadget-count
Cho $N$ là một cặp ghép hoàn hảo của $G_f$ cho $f$-nhân tử $H$. Với một cạnh của $H$, hai đỉnh ngoài của nó được ghép với nhau. Với một cạnh ngoài $H$, mỗi đỉnh ngoài được ghép với một đỉnh trong. Vậy $N$ được xác định, trừ song ánh giữa $\deg_G(v) - f(v)$ đỉnh ngoài tự do của $v$ và các đỉnh trong của $v$. Song ánh nào cũng được, nên có $\prod_v (\deg_G(v) - f(v))!$ cặp ghép như vậy. Với một đồ thị bậc ba và $f(v) = 1$, số này là $2^n$.
:::

::: solution exr:fctr-claw-critical
Cho $G$ là 2-liên thông và không chứa vuốt với $n$ lẻ, và cho $v$ là một đỉnh. Khi đó $G - v$ liên thông, không chứa vuốt vì là một đồ thị con cảm sinh của $G$, và có $n - 1$ đỉnh, một số chẵn. Theo @thm:fctr-sumner nó có một cặp ghép hoàn hảo. Vậy $G$ tới hạn nhân tử.
:::

::: solution exr:fctr-paths-two
Ta có thể giả sử $H$ có một cạnh. Cho $L$ là đồ thị đường của $H$. Hai cạnh của $H$ được nối bởi một đường đi của $H$ thì được nối bởi một đường đi của $L$, nên $L$ liên thông. Nó không chứa vuốt, như @sec:fctr-claw-free chỉ ra, và có số đỉnh chẵn. Theo @thm:fctr-sumner nó có một cặp ghép hoàn hảo. Mỗi cặp được ghép là hai cạnh $uv$ và $vw$ có chung một đầu mút, và $u \ne w$ trong một đồ thị đơn. Vậy cặp đó là một đường đi độ dài 2, và các đường đi này phân hoạch tập cạnh.
:::

::: solution exr:fctr-erdos-gallai-small
1. $3, 3, 2, 2, 2$: tổng là 12, và các điều kiện với $k = 1, \dots, 5$ là $3 \le 4$, $6 \le 8$, $8 \le 10$, $10 \le 14$ và $12 \le 20$. Một chu trình 5 đỉnh $v_1 \dots v_5$ với dây cung $v_1 v_3$ có các bậc này.
2. $5, 5, 4, 3, 2, 1$: với $k = 2$ điều kiện trở thành $10 \le 2 + 2 + 2 + 2 + 1 = 9$, điều này sai. Trực tiếp: hai đỉnh bậc 5 kề với mọi đỉnh khác, nên không đỉnh nào có bậc 1.
3. $3, 3, 3, 3, 3, 3$: tổng là 18 và mọi điều kiện đều thỏa. Đồ thị $K_{3,3}$ có các bậc này.

`FFactor` trên $K_5$ và $K_6$ với $f(v_i) = d_i$ trả về một nhân tử trong trường hợp 1 và 3, và `nil` trong trường hợp 2.
:::

::: solution exr:fctr-plesnik-sharp
Cho $S = \{s_1, \dots, s_{r-2}\}$. Lấy $r$ khối. Mỗi khối là $K_{r+2}$ bỏ đi hai đường đi rời nhau đi qua mọi đỉnh của nó: một đường đi $a_1 a_2 \dots a_r$ và một cạnh $b_1 b_2$. Khi đó các đỉnh $a_2, \dots, a_{r-1}$ có bậc $r - 1$ và các đỉnh khác có bậc $r$. Trong mỗi khối, nối $s_j$ với $a_{j+1}$. Bây giờ mọi đỉnh có bậc $r$, và $n = (r - 2) + r(r + 2)$ chẵn, vì $r$ lẻ. Đồ thị $G - S$ có $r$ thành phần, mỗi thành phần có $r + 2$ đỉnh, đều lẻ, và $r > \lvert S \rvert$. Vậy $G$ không có cặp ghép hoàn hảo. Với $r = 3$ đây là @fig:tutte-odd.

Cho $F$ là một tập gồm ít hơn $r - 2$ cạnh. Một khối có $r + 2$ đỉnh, mỗi đỉnh có bậc ít nhất $r - 1$ bên trong khối. Giả sử một lát cắt cạnh của một khối có $j$ đỉnh ở phía nhỏ hơn. Mỗi đỉnh đó có nhiều nhất $j - 1$ đỉnh kề ở phía đó, nên lát cắt có ít nhất $j(r - j)$ cạnh. Với $1 \le j \le (r + 1)/2$ số này ít nhất là $r - 1$. Vậy mỗi khối vẫn liên thông trong $G - F$. Co mỗi khối thành một điểm. Kết quả là $K_{r-2, r}$, có độ liên thông cạnh là $r - 2$. Vậy $G - F$ liên thông, và $G$ là $(r - 2)$-liên thông cạnh.
:::

::: solution exr:fctr-bipartite-coloring
1. Thêm các đỉnh cô lập để hai phía có cùng kích thước. Tổng các bậc ở mỗi phía bằng số cạnh. Vậy chừng nào còn một đỉnh $x$ có bậc nhỏ hơn $\Delta$, thì cũng có một đỉnh $y$ ở phía kia có bậc nhỏ hơn $\Delta$. Thêm một cạnh $xy$, có thể song song với một cạnh cũ. Quá trình kết thúc với một đa đồ thị hai phía $\Delta$-chính quy chứa $G$.
2. Theo @thm:fctr-regular-bipartite, vốn đúng cho đa đồ thị, đồ thị lớn hơn tách thành $\Delta$ cặp ghép hoàn hảo. Vết của chúng trên $G$ là $\Delta$ cặp ghép phân hoạch $E(G)$, một cách tô màu cạnh bằng $\Delta$ màu.
:::

::: solution exr:fctr-petersen-paper
Petersen trả lời một câu hỏi từ lý thuyết bất biến. Một đồ thị trên các đỉnh $1, \dots, n$ đại diện cho tích các dạng tuyến tính $x_i - x_j$ trên các cạnh $ij$ của nó. Trong một đồ thị chính quy bậc $r$, mỗi biến xuất hiện với bậc $r$. Câu hỏi là một tích như vậy có tách được thành các tích cùng loại có bậc nhỏ hơn hay không. Một tích loại đó là tích trên các cạnh của một đồ thị con bao trùm chính quy. Vậy một nhân tử của đa thức là một nhân tử của đồ thị, và đó là nguồn gốc của từ này. Petersen chỉ ra rằng một đồ thị chính quy bậc chẵn tách thành các 2-nhân tử (@cor:fctr-two-factorable), và rằng một đồ thị bậc ba cần một điều kiện như không có cầu để có một 1-nhân tử.
:::

::: solution exr:fctr-tutte-paper
Cho $R = V(G) \setminus (S \cup T)$, và cho $C$ là một thành phần của $G - S - T$. Các cạnh của $G$ rời khỏi $C$ đi tới $S$ hoặc tới $T$. Các bậc trong $H$ cho $f(C) = 2 e_H(C) + e_H(C, S) + e_H(C, T)$. Vì $e_G(C, T) + e_H(C, T) \equiv e_G(C, T) - e_H(C, T) \pmod 2$,
$$ f(C) + e_G(C, T) \equiv e_H(C, S) + e_{G - H}(C, T) \pmod 2 . $$
Vậy một thành phần lẻ có một cạnh của $H$ tới $S$ hoặc một cạnh của $G - H$ tới $T$. Cộng trên các thành phần lẻ:
$$ q(S, T) \le e_H(S, R) + e_{G - H}(T, R) . $$
Các đỉnh của $S$ có $f(S)$ cạnh của $H$, nên $e_H(S, R) \le f(S) - e_H(S, T)$. Một đỉnh $v \in T$ có $\deg_{G - S}(v)$ cạnh trong $G - S$, và $f(v) - e_H(v, S)$ cạnh trong số đó nằm trong $H$. Vậy $e_{G - H}(T, R) \le \sum_{v \in T} \deg_{G - S}(v) - f(T) + e_H(S, T)$. Tổng của hai cận chính là điều kiện. Bài báo của Tutte chứng minh chiều ngược lại từ khối ghép: nó áp dụng định lý Tutte cho $G_f$, và một cách chọn tập cẩn thận trong $G_f$ cho các tập $S$ và $T$.
:::

::: solution exr:fctr-sumner-square
1. Lấy một đỉnh $v$ với ba chân $v\,a_1\,a_2$, $v\,b_1\,b_2$ và $v\,c_1\,c_2$. Trong bình phương, $v$ kề với $a_2$, $b_2$ và $c_2$, các đỉnh này cách nhau 4 trong $G$. Vậy chúng cùng với $v$ tạo thành một vuốt.
2. Một cây bao trùm $T$ có $T^2 \subseteq G^2$, nên chỉ cần ghép cặp $T^2$. Quy nạp theo số chẵn $n$; trường hợp $n = 2$ là một cạnh. Chọn gốc của $T$ tại một đỉnh $r$, và cho $u$ là một đỉnh có độ sâu lớn nhất, với đỉnh cha $p$. Mọi con của $p$ đều là lá. Nếu $p$ có một con thứ hai $u'$, thì $u$ và $u'$ có khoảng cách 2: ghép chúng và bỏ cả hai đi. Ngược lại, $u$ là con duy nhất của $p$, và $p \ne r$ vì $n > 2$: ghép $u$ với $p$ và bỏ cả hai đi. Trong cả hai trường hợp phần còn lại là một cây có $n - 2$ đỉnh, và bình phương của một cây con là một đồ thị con của $T^2$. Quy nạp kết thúc chứng minh.
:::

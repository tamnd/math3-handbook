---
title: "Người đưa thư"
source: content/C7-combinatorial-optimization/05-weighted-matchings/08-wmat-t-join.md
source_hash: "535c9746"
translator: agent
reviewed_by: ""
---

Một người đưa thư xuất phát từ thị trấn A trên bản đồ của chúng ta. Người ấy phải đi qua mỗi con đường trong mười hai con đường ít nhất một lần và trở về A. Tất cả các con đường cộng lại dài 57 km. Có hành trình nào dài 57 km không? Nó sẽ dùng mỗi con đường đúng một lần.

Hãy đếm số con đường ở mỗi thị trấn. Mỗi khi hành trình qua một thị trấn, nó đi vào rồi đi ra. Vậy một hành trình dùng mỗi con đường một lần cần một số chẵn con đường ở mỗi thị trấn. Nhưng A, D, E và H mỗi nơi có ba con đường. Vậy người đưa thư phải dùng vài con đường hai lần. Đó là những con đường nào?

## T-nối

Gọi $J$ là tập các con đường mà người ấy dùng hai lần. Nếu ta vẽ mỗi con đường này thêm một lần nữa thì mọi thị trấn phải có bậc chẵn. Vậy $J$ phải có một số lẻ con đường ở A, D, E và H, và một số chẵn con đường ở mỗi thị trấn khác.

::: definition def:wmat-t-join (T-nối) {lean="none: Mathlib có công thức tổng các bậc, nhưng không có T-nối"}
Cho $G = (V, E)$ là một đồ thị và $T \subseteq V$. Một tập $J \subseteq E$ là một **T-nối** (T-join) nếu $T$ là tập mọi đỉnh có bậc lẻ trong đồ thị $(V, J)$.
:::

Ta đã biết vài ví dụ. Các cạnh của một đường đi từ $s$ tới $t \ne s$ là một $T$-nối với $T = \{s, t\}$. Một cặp ghép hoàn hảo là một $T$-nối với $T = V$. Tập rỗng là một $T$-nối với $T = \emptyset$, và mỗi chu trình cũng vậy. Một ví dụ lớn hơn nằm trong @fig:wmat-t-join.

::: figure fig:wmat-t-join {fig=c7-wmat-t-join width=0.8}
Một $T$-nối trong một lưới, vẽ đậm. Bốn hình vuông được tô là các đỉnh của $T$. $T$-nối này gồm một đường đi nét liền, một đường đi nét đứt và một chu trình nét chấm, không có cạnh chung.
:::

Ta viết $X \mathbin{\triangle} Y$ cho tập mọi phần tử nằm trong đúng một trong hai tập $X$ và $Y$. Ta dùng đi dùng lại một quy tắc:
$$ J \text{ là một } T\text{-nối và } J' \text{ là một } T'\text{-nối} \implies J \mathbin{\triangle} J' \text{ là một } (T \mathbin{\triangle} T')\text{-nối} . $$ {#eq:wmat-join-sum}
Thật vậy, tại mỗi đỉnh, bậc trong $J \mathbin{\triangle} J'$ bằng tổng hai bậc trừ đi 2 cho mỗi cạnh chung.

::: lemma lem:wmat-join-paths (Các đường đi trong một T-nối) {lean="none: Mathlib không có T-nối"}
Cho $J$ là một $T$-nối. Khi đó $\lvert T \rvert$ chẵn trong mỗi thành phần của $G$, và $J$ chứa $\lvert T \rvert / 2$ đường đi đôi một không có cạnh chung, và các đường đi này nối các đỉnh của $T$ thành từng cặp.
:::

::: proof
Trong mỗi thành phần $K$ của đồ thị $(V, J)$, tổng các bậc là chẵn. Vậy $K$ chứa một số chẵn đỉnh bậc lẻ. Một thành phần của $G$ là hợp của các thành phần như thế, và ta có khẳng định thứ nhất. Nếu $T$ khác rỗng, lấy $s \in T$. Thành phần của nó trong $(V, J)$ chứa thêm một đỉnh $t \in T$ nữa, và do đó chứa một đường đi $P$ từ $s$ tới $t$ trong $J$. Theo @eq:wmat-join-sum, tập $J \setminus P = J \mathbin{\triangle} P$ là một $T \setminus \{s, t\}$-nối có ít cạnh hơn. Tiếp tục với nó cho đến khi $T$ rỗng.
:::

Phần còn lại lúc cuối chỉ có các bậc chẵn. @fig:wmat-t-join cho thấy các đường đi và một phần còn lại như thế.

## T-nối rẻ nhất

Người đưa thư cần một $T$-nối rẻ nhất. Bổ đề cho ta biết phải làm gì. Các đường đi nối các đỉnh của $T$ thành từng cặp, và mỗi đường đi dài ít nhất bằng một đường đi ngắn nhất. Vậy ta tìm các cặp tốt nhất, và đó là một cặp ghép hoàn hảo rẻ nhất.

::: theorem thm:wmat-t-join (T-nối rẻ nhất) {lean="none: Mathlib không có T-nối"}
Cho $G$ là một đồ thị với các chi phí $c \ge 0$, và cho $T$ là một tập có số đỉnh chẵn trong mỗi thành phần của $G$. Gọi $d(s, t)$ là độ dài của một đường đi ngắn nhất giữa $s$ và $t$. Gọi $K$ là đồ thị trên $T$ có một cạnh $st$ với chi phí $d(s, t)$ cho hai đỉnh bất kỳ của $T$ nằm trong cùng một thành phần của $G$. Cho $N$ là một cặp ghép hoàn hảo rẻ nhất của $K$, và chọn một đường đi ngắn nhất $P_{st}$ cho mỗi $st \in N$. Khi đó hiệu đối xứng của các tập cạnh của mọi đường đi này là một $T$-nối rẻ nhất, và chi phí của nó là $d(N)$.
:::

::: proof
Đồ thị $K$ có một cặp ghép hoàn hảo, vì $T$ có một số chẵn đỉnh trong mỗi thành phần. Gọi $J$ là hiệu đối xứng của các đường đi. Theo @eq:wmat-join-sum, nó là một $T$-nối. Mỗi cạnh của $J$ nằm trong ít nhất một đường đi, và không có chi phí nào âm, nên $c(J) \le d(N)$.

Cho $J'$ là một $T$-nối bất kỳ. Theo @lem:wmat-join-paths, nó chứa các đường đi đôi một không có cạnh chung, và các đường đi này nối các đỉnh của $T$ thành từng cặp. Các cặp này tạo thành một cặp ghép hoàn hảo $N'$ của $K$, vì hai đầu mút của một đường đi nằm trong cùng một thành phần. Các cạnh khác của $J'$ có chi phí ít nhất là 0. Vậy $c(J') \ge d(N') \ge d(N) \ge c(J)$. Điều này chứng minh rằng $J$ là một $T$-nối rẻ nhất. Với $J' = J$, ta được $c(J) = d(N)$.
:::

Nếu hai trong các đường đi ngắn nhất có chung một cạnh có chi phí dương thì hiệu đối xứng rẻ hơn $d(N)$. Định lý nói rằng điều này không thể xảy ra với một cặp ghép rẻ nhất. Theo @thm:gra-floyd-warshall, việc tính các khoảng cách cần $O(n^3)$ bước. Theo @thm:wmat-edmonds-weighted, việc tìm cặp ghép cần $O(\lvert T \rvert^4)$ bước. Với $T = \{s, t\}$, định lý cho một đường đi ngắn nhất, và với $T = V$ trong một đồ thị đầy đủ có bất đẳng thức tam giác, nó cho một cặp ghép hoàn hảo rẻ nhất.

*Chi phí âm.* Bây giờ giả sử có một số chi phí âm. Gọi $E^-$ là tập mọi cạnh có chi phí âm, và gọi $T^-$ là tập các đỉnh có bậc lẻ trong $(V, E^-)$. Hãy bắt đầu với $E^-$ rồi sửa nó. Theo @eq:wmat-join-sum, tập $J$ là một $T$-nối khi và chỉ khi $J \mathbin{\triangle} E^-$ là một $(T \mathbin{\triangle} T^-)$-nối. Với các chi phí, ta có
$$ c(J) = c(E^-) + \sum_{e \in J \triangle E^-} \lvert c_e \rvert . $$ {#eq:wmat-join-negative}
Bạn có thể kiểm tra điều này cho từng cạnh: một cạnh âm không có trong $J$ được tính trong $c(E^-)$, và tổng bù lại phần đó. Vậy ta giải bài toán cho tập $T \mathbin{\triangle} T^-$ với các chi phí $\lvert c_e \rvert$, rồi lấy hiệu đối xứng của câu trả lời với $E^-$. Trong @exr:wmat-negative-join, bạn sẽ tìm một phép thử cho các $T$-nối tối ưu dùng được với chi phí có dấu bất kỳ.

::: pitfall pit:wmat-negative-path (Các cạnh vô hướng có chi phí âm)
Các khoảng cách của @thm:gra-floyd-warshall không dùng được cho các cạnh vô hướng có chi phí âm. Một chương trình có thể đi qua đi lại trên một cạnh như thế và làm chi phí nhỏ bao nhiêu tùy ý. Cách làm với $T \mathbin{\triangle} T^-$ tránh được điều này. Một đường đi ngắn nhất trong một đồ thị vô hướng có cạnh âm nhưng không có chu trình âm là một $T$-nối rẻ nhất.
:::

## Hành trình

::: theorem thm:wmat-postman (Hành trình của người đưa thư) {lean="none: Mathlib có hành trình Euler, nhưng không có T-nối"}
Cho $G = (V, E)$ là một đồ thị liên thông có ít nhất một cạnh, với các độ dài $c \ge 0$. Gọi $T$ là tập các đỉnh có bậc lẻ. Độ dài nhỏ nhất của một hành trình khép kín dùng mỗi cạnh ít nhất một lần là
$$ c(E) + \min \{ c(J) : J \text{ là một } T\text{-nối} \} . $$ {#eq:wmat-postman}
Nếu $J$ là một $T$-nối rẻ nhất thì có một hành trình khép kín dùng các cạnh của $J$ đúng hai lần và mọi cạnh khác đúng một lần, và nó có độ dài này.
:::

::: proof
Cho một hành trình khép kín dùng cạnh $e$ đúng $k_e \ge 1$ lần. Nó đi vào mỗi đỉnh bao nhiêu lần thì đi ra khỏi đỉnh ấy bấy nhiêu lần. Vậy tổng của $k_e$ trên các cạnh ở một đỉnh là chẵn. Gọi $J'$ là tập các cạnh có $k_e$ chẵn. Tại một đỉnh $v$, số cạnh của $J'$ có cùng tính chẵn lẻ với tổng của $k_e - 1$ trên các cạnh ở $v$. Tổng này có cùng tính chẵn lẻ với bậc của $v$. Vậy $J'$ là một $T$-nối. Mỗi cạnh của $J'$ được dùng ít nhất hai lần, và mỗi cạnh khác ít nhất một lần. Vậy độ dài ít nhất bằng $c(E) + c(J')$, và số này ít nhất bằng số trong @eq:wmat-postman.

Bây giờ cho $J$ là một $T$-nối rẻ nhất. Nó tồn tại, vì $\lvert T \rvert$ chẵn trong một đồ thị liên thông. Thêm vào $G$ một bản sao song song của mỗi cạnh của $J$. Trong đồ thị mới, mọi bậc đều chẵn, và đồ thị liên thông. Theo @thm:euler-trail, nó có một hành trình khép kín dùng mỗi cạnh một lần. Trong $G$, đó là một hành trình như đã khẳng định.
:::

Bài toán tìm một hành trình như thế là **bài toán người đưa thư Trung Hoa**. Tên này để ghi công Kwan Mei-Ko, người đặt ra câu hỏi vào năm 1960 [@kwan1962].

::: example ex:wmat-postman (Mười hai con đường)
Ở đây $T = \{A, D, E, H\}$. Các khoảng cách là $d(A, H) = 5$, $d(D, E) = 4$, $d(A, E) = 9$, $d(D, H) = 8$, $d(A, D) = 11$ và $d(E, H) = 4$. Ba cách ghép cặp có chi phí
$$ AH, DE: \ 5 + 4 = 9, \qquad AE, DH: \ 9 + 8 = 17, \qquad AD, EH: \ 11 + 4 = 15 . $$
Vậy người đưa thư dùng hai con đường AH và DE hai lần, và hành trình dài $57 + 9 = 66$ km. @fig:wmat-postman cho thấy một hành trình: A, H, A, C, D, E, H, B, C, F, G, D, E, B, A.
:::

::: figure fig:wmat-postman {fig=c7-wmat-postman width=0.85}
Một hành trình ngắn nhất qua cả mười hai con đường. Các con số cho thứ tự của 14 bước, và các mũi tên cho hướng đi. Hai con đường AH và DE có hai số mỗi đường và được vẽ thành hai nét song song, một nét liền và một nét đứt.
:::

::: check chk:wmat-t-join
1. Một đồ thị là một đường đi có bốn đỉnh, và $T$ gồm đỉnh thứ nhất và đỉnh thứ ba của nó. Hãy tìm mọi $T$-nối.
2. Người đưa thư có thể xuất phát từ A và kết thúc ở thị trấn bất kỳ. Bây giờ người ấy phải dùng những con đường nào hai lần, và hành trình dài bao nhiêu?
3. Chứng minh của @thm:wmat-t-join cần $c \ge 0$ ở đâu?
4. Vì sao đồ thị với các cạnh được nhân đôi là liên thông?
:::

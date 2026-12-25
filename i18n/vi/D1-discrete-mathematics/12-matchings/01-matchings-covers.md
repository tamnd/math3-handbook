---
title: Cặp ghép và phủ đỉnh
source: content/D1-discrete-mathematics/12-matchings/01-matchings-covers.md
source_hash: "0907d946"
translator: agent
reviewed_by: ""
---

## Cặp ghép

::: definition def:matching (Cặp ghép)
Một **cặp ghép** trong một đồ thị $G$ là một tập $M$ các cạnh của $G$ sao cho không có hai cạnh nào của $M$ có đầu mút chung. Một đỉnh [được phủ]{.idx} bởi $M$ khi nó là một đầu mút của một cạnh của $M$, và là đỉnh [tự do]{.idx} trong trường hợp ngược lại.
:::

::: lean def:matching
:::

Một cặp ghép có số cạnh lớn nhất là một [cặp ghép lớn nhất]{.idx}, và cỡ của nó được ký hiệu là $\nu(G)$. Một cặp ghép là [tối đại]{.idx} khi không thể thêm cạnh nào của $G$ vào nó. Mỗi cặp ghép lớn nhất là tối đại, nhưng điều ngược lại không đúng: trong đường đi $(a, b, c, d)$, cặp ghép $\{bc\}$ là tối đại, còn $\{ab, cd\}$ lớn hơn.

Trong @fig:matching, hai phía là $X = \{x_1, \dots, x_5\}$ và $Y = \{y_1, \dots, y_5\}$, và các lân cận là
$$ N(x_1) = \{y_1, y_2\}, \quad N(x_2) = \{y_1, y_3\}, \quad N(x_3) = \{y_2, y_4, y_5\}, \quad N(x_4) = \{y_1\}, \quad N(x_5) = \{y_1, y_3\} . $$
Cặp ghép $\{x_1 y_2, x_2 y_3, x_3 y_4, x_4 y_1\}$ có 4 cạnh. Ta sẽ sớm thấy vì sao không cặp ghép nào có 5 cạnh.

::: definition def:perfect-matching (Cặp ghép hoàn hảo)
Một cặp ghép $M$ trong một đồ thị $G$ là một **cặp ghép hoàn hảo** khi nó phủ mọi đỉnh của $G$.
:::

::: lean def:perfect-matching
:::

Một cặp ghép hoàn hảo của một đồ thị có $n$ đỉnh có $n/2$ cạnh, nên $n$ phải chẵn. Trong một đồ thị hai phía với hai phía $X$ và $Y$, ta thường đòi hỏi ít hơn: một cặp ghép phủ $X$. Nó có $\lvert X \rvert$ cạnh, và nó hoàn hảo khi $\lvert X \rvert = \lvert Y \rvert$.

::: example ex:match-count-perfect (Đếm cặp ghép hoàn hảo)
Đồ thị hai phía đầy đủ $K_{n,n}$ có $n!$ cặp ghép hoàn hảo: bạn ghép của $x_1$ có thể được chọn theo $n$ cách, sau đó bạn ghép của $x_2$ theo $n - 1$ cách, và cứ thế tiếp tục. Một cặp ghép hoàn hảo của $K_{n,n}$ chính là một song ánh từ $X$ tới $Y$. Đồ thị đầy đủ $K_{2n}$ có
$$ (2n - 1)(2n - 3) \cdots 3 \cdot 1 = \frac{(2n)!}{2^n \, n!} $$
cặp ghép hoàn hảo: đỉnh nhỏ nhất có $2n - 1$ cách chọn bạn ghép, và phần còn lại là một cặp ghép hoàn hảo của $K_{2n-2}$. Với $K_4$ có 3 cặp ghép hoàn hảo, là ba cách chia bốn người thành hai cặp.
:::

## Phủ đỉnh

Để chứng minh một cặp ghép là lớn nhất, một danh sách mọi cặp ghép là quá dài. Một đối tượng khác cho một chứng minh ngắn.

::: definition def:vertex-cover (Phủ đỉnh)
Một **phủ đỉnh** của một đồ thị $G$ là một tập $C$ các đỉnh của $G$ sao cho mỗi cạnh của $G$ có ít nhất một đầu mút trong $C$.
:::

::: lean def:vertex-cover
:::

Cỡ nhỏ nhất của một phủ đỉnh được ký hiệu là $\beta(G)$. Tập mọi đỉnh là một phủ đỉnh, và tập mọi đỉnh trừ một đỉnh cũng vậy. Trong @fig:matching, tập $\{x_1, x_3, y_1, y_3\}$ là một phủ đỉnh: các cạnh tại $x_1$ và $x_3$ có một đầu mút trong tập đó, và mỗi đỉnh $x_2$, $x_4$ và $x_5$ có mọi đỉnh kề nằm trong $y_1$ và $y_3$.

::: proposition prop:match-weak-duality (Cặp ghép không lớn hơn phủ đỉnh)
Cho $M$ là một cặp ghép và $C$ là một phủ đỉnh của một đồ thị $G$. Khi đó $\lvert M \rvert \le \lvert C \rvert$. Vậy $\nu(G) \le \beta(G)$.
:::

::: proof
Mỗi cạnh của $M$ có một đầu mút trong $C$. Với mỗi cạnh của $M$, chọn một đầu mút như vậy. Hai cạnh của $M$ không có đầu mút chung, nên các đỉnh được chọn khác nhau. Vậy $C$ có ít nhất $\lvert M \rvert$ phần tử.
:::

::: lean prop:match-weak-duality
:::

Mệnh đề này cho một chứng chỉ. Nếu một cặp ghép $M$ và một phủ đỉnh $C$ có cùng cỡ thì không cặp ghép nào lớn hơn $M$ và không phủ đỉnh nào nhỏ hơn $C$. Trong @fig:matching, cặp ghép cỡ 4 và phủ đỉnh cỡ 4 chứng minh lẫn nhau là tối ưu, nên $\nu(G) = \beta(G) = 4$, và không cặp ghép nào phủ toàn bộ $X$.

Với các đồ thị khác, hai số này có thể khác nhau. Trong chu trình $C_5$ một cặp ghép có nhiều nhất 2 cạnh, vì 3 cạnh sẽ cần 6 đầu mút. Một phủ đỉnh cần 3 đỉnh, vì 2 đỉnh chạm tới nhiều nhất 4 trong 5 cạnh. Vậy $\nu(C_5) = 2 < 3 = \beta(C_5)$. Trong đồ thị đầy đủ $K_n$, $\nu(K_n) = \lfloor n/2 \rfloor$, nhưng $\beta(K_n) = n - 1$: nếu hai đỉnh nằm ngoài một tập $C$ thì cạnh nối chúng không được phủ. @sec:konig-theorem chứng minh rằng khoảng chênh này không bao giờ xảy ra trong một đồ thị hai phía.

::: pitfall pit:match-greedy (Một cặp ghép tối đại chưa chắc là lớn nhất)
Quy tắc tham lam “lấy một cạnh bất kỳ có cả hai đầu mút tự do, cho tới khi không còn cạnh nào như vậy” cho một cặp ghép tối đại, nhưng không phải lúc nào cũng cho một cặp ghép lớn nhất. Trong @fig:matching, lựa chọn tham lam $x_1 y_1$, $x_2 y_3$, $x_3 y_2$ dừng lại với 3 cạnh: các đỉnh $x_4$ và $x_5$ có mọi đỉnh kề đều đã được phủ. @exr:match-greedy-half chứng minh rằng một cặp ghép tối đại có cỡ ít nhất bằng một nửa cỡ của một cặp ghép lớn nhất, và @sec:augmenting-paths chỉ ra cách cải thiện nó.
:::

::: check chk:match-basics
1. Tìm $\nu$ và $\beta$ của đường đi $P_5$ và chu trình $C_6$.
2. $K_{3,3}$ và $K_6$ có bao nhiêu cặp ghép hoàn hảo?
3. Chứng minh rằng $\nu(K_{1,n}) = \beta(K_{1,n}) = 1$ với hình sao. Tìm $\nu$ và $\beta$ của tam giác $K_3$.
:::

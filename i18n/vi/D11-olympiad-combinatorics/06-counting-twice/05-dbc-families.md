---
title: "Họ các tập"
source: content/D11-olympiad-combinatorics/06-counting-twice/05-dbc-families.md
source_hash: "5d0d6c32"
translator: agent
reviewed_by: ""
---

Hai phép đếm cuối cùng xét các họ tập con của $\{1, \dots, n\}$, tức là các tập điểm trong [[power-set|tập lũy thừa]]. Trong mỗi trường hợp, ta đếm các cặp gồm một tập của họ và một đối tượng phụ, một xích hoặc một vòng tròn. Mỗi đối tượng phụ chỉ chứa được ít tập của họ, và mỗi tập nằm trong nhiều đối tượng phụ. Cả hai định lý ở đây là bài toán; chỗ của chúng là D7 Chương 6, trong lý thuyết cực trị về các họ tập.

## Xích và cận Sperner

Một họ các tập con của $\{1, \dots, n\}$ là một phản xích nếu không tập nào của họ là tập con thực sự của một tập khác. $\binom{n}{k}$ tập con kích thước $k$ tạo thành một phản xích, vì hai tập khác nhau có cùng kích thước không thể chứa nhau. Một phản xích có thể lớn đến đâu? Câu trả lời là hệ số nhị thức lớn nhất, $\binom{n}{\lfloor n/2 \rfloor}$, và chứng minh dưới đây đếm các xích.

Một xích tối đại là một dãy các tập
$$ \varnothing = C_0 \subset C_1 \subset C_2 \subset \dots \subset C_n = \{1, \dots, n\} , $$
trong đó mỗi $C_i$ có $i$ phần tử. Mỗi bước thêm một phần tử, nên một xích tối đại cũng chính là một thứ tự của $n$ phần tử: phần tử được thêm đầu tiên, rồi phần tử thứ hai, và cứ thế. Vậy có $n!$ xích tối đại. @fig:dbc-chains vẽ 16 tập con của $\{1, 2, 3, 4\}$ và các xích đi qua một trong số chúng.

::: figure fig:dbc-chains {fig=d11-dbc-chains}
Các tập con của $\{1, 2, 3, 4\}$ trong năm tầng theo kích thước, với một đoạn nối giữa hai tập khi tập này là tập kia thêm một phần tử. Một xích tối đại leo từ $\varnothing$ lên $\{1, 2, 3, 4\}$ dọc theo các đoạn; có $4! = 24$ xích như vậy. Bốn xích đi qua $\{1, 2\}$ được vẽ đậm: hai bước đầu thêm 1 và 2 theo một thứ tự nào đó, và hai bước cuối thêm 3 và 4 theo một thứ tự nào đó, nên có $2! \cdot 2! = 4$.
:::

Một tập $A$ có $k$ phần tử nằm trong đúng $k! \, (n - k)!$ xích tối đại. Bên dưới $A$, xích thêm các phần tử của $A$ theo một thứ tự nào đó, theo $k!$ cách. Bên trên $A$, nó thêm $n - k$ phần tử còn lại theo một thứ tự nào đó, theo $(n - k)!$ cách.

::: theorem thm:dbc-lym (Bất đẳng thức LYM)
Cho $\mathcal{F}$ là một phản xích các tập con của $\{1, \dots, n\}$. Khi đó
$$ \sum_{A \in \mathcal{F}} \frac{1}{\binom{n}{\lvert A \rvert}} \le 1 . $$
:::

::: proof
Đếm các cặp $(\mathcal{C}, A)$ trong đó $\mathcal{C}$ là một xích tối đại và $A \in \mathcal{F}$ là một tập của $\mathcal{C}$.

Theo xích: hai tập của cùng một xích so sánh được, vì tập này chứa tập kia. Vậy một xích chứa nhiều nhất một tập của phản xích $\mathcal{F}$, và số cặp nhiều nhất là $n!$.

Theo tập: một tập $A$ kích thước $k$ nằm trong $k! \, (n - k)!$ xích. Vậy số cặp là $\sum_{A \in \mathcal{F}} \lvert A \rvert! \, (n - \lvert A \rvert)!$. Gộp lại,
$$ \sum_{A \in \mathcal{F}} \lvert A \rvert! \, (n - \lvert A \rvert)! \le n! . $$
Chia cho $n!$, và dùng $\frac{k! \, (n - k)!}{n!} = 1 / \binom{n}{k}$.
:::

::: lean thm:dbc-lym
:::

Mỗi số hạng ở vế trái ít nhất là $1 / \binom{n}{\lfloor n/2 \rfloor}$, vì hệ số nhị thức ở giữa là lớn nhất. Vậy định lý cho cận Sperner: một phản xích các tập con của $\{1, \dots, n\}$ có nhiều nhất $\binom{n}{\lfloor n/2 \rfloor}$ tập. @exr:dbc-sperner làm rõ các chi tiết và trường hợp dấu bằng.

Chứng minh là một phép đếm có trọng số trá hình. Hãy đọc nó như một kỳ vọng: chọn ngẫu nhiên một xích tối đại, và gọi $X$ là số tập của $\mathcal{F}$ nằm trên nó. Khi đó $X \le 1$, và theo tính tuyến tính, $\mathbb{E}[X]$ là tổng trên $A \in \mathcal{F}$ của xác suất để xích đi qua $A$, tức là $1 / \binom{n}{\lvert A \rvert}$. Vậy vế trái của định lý là $\mathbb{E}[X] \le 1$.

## Vòng tròn Katona

Một họ $\mathcal{F}$ các tập là giao nhau nếu hai tập bất kỳ của $\mathcal{F}$ có một phần tử chung. Tất cả các tập con $k$ phần tử của $\{1, \dots, n\}$ chứa phần tử 1 tạo thành một họ giao nhau, hình sao của 1, với $\binom{n - 1}{k - 1}$ tập. Khi $n < 2k$, hai tập $k$ phần tử bất kỳ đều gặp nhau, nên hình sao không phải là lớn nhất. Khi $n \ge 2k$ thì nó lớn nhất, và chứng minh dưới đây đếm các cung trên một vòng tròn.

Đặt các phần tử $1, \dots, n$ quanh một vòng tròn theo một thứ tự nào đó. Một thứ tự vòng là một cách đặt như vậy, sai khác một phép quay; có $(n - 1)!$ thứ tự vòng. Một cung của một thứ tự vòng là một tập gồm $k$ phần tử nằm cạnh nhau trên vòng tròn. Mỗi thứ tự vòng có đúng $n$ cung, mỗi vị trí bắt đầu một cung. @fig:dbc-katona cho thấy trường hợp $n = 7$ và $k = 3$.

::: figure fig:dbc-katona {fig=d11-dbc-katona}
Vòng tròn Katona với $n = 7$ và $k = 3$, với các vị trí $0, 1, \dots, 6$. Cung đậm là $A = \{0, 1, 2\}$. Mọi cung khác gặp $A$ đều bắt đầu tại 1 hoặc 2, hoặc kết thúc tại 0 hoặc 1. Chúng tạo thành hai cặp cung rời nhau, cung liền nét và cung nét đứt của mỗi màu. Một họ giao nhau các cung chứa $A$ có thể chứa một cung của mỗi cặp, nên nó có nhiều nhất $1 + 2 = 3$ cung.
:::

::: lemma lem:dbc-katona (Các cung của một vòng tròn)
Cho $n \ge 2k$, và cố định một thứ tự vòng của $\{1, \dots, n\}$. Một họ giao nhau chứa nhiều nhất $k$ cung của nó.
:::

::: proof
Giả sử họ chứa một cung $A$ nào đó; nếu không thì không có gì để chứng minh. Đánh số các vị trí của vòng tròn là $0, 1, \dots, n - 1$, sao cho $A$ chiếm các vị trí $0, 1, \dots, k - 1$. Mọi cung khác của họ đều gặp $A$, nên nó bắt đầu tại một trong các vị trí $1, \dots, k - 1$, hoặc kết thúc tại một trong các vị trí $0, \dots, k - 2$, như trong @fig:dbc-katona. Với $i = 1, \dots, k - 1$, ghép cung bắt đầu tại vị trí $i$ với cung kết thúc tại vị trí $i - 1$. Cung thứ nhất chiếm các vị trí $i, \dots, i + k - 1$, và cung thứ hai chiếm các vị trí $i - k, \dots, i - 1$ quanh vòng tròn. Hai cung này rời nhau, vì $n \ge 2k$ đủ chỗ cho $2k$ vị trí khác nhau. Vậy họ chứa nhiều nhất một cung của mỗi cặp trong $k - 1$ cặp, và tổng cộng nhiều nhất $1 + (k - 1) = k$ cung.
:::

::: theorem thm:dbc-ekr (Định lý Erdős-Ko-Rado)
Cho $n \ge 2k$, và cho $\mathcal{F}$ là một họ giao nhau các tập con $k$ phần tử của $\{1, \dots, n\}$. Khi đó $\lvert \mathcal{F} \rvert \le \binom{n - 1}{k - 1}$.
:::

::: proof
Đếm các cặp $(\pi, A)$ trong đó $\pi$ là một thứ tự vòng và $A \in \mathcal{F}$ là một cung của $\pi$.

Theo thứ tự vòng: có $(n - 1)!$ thứ tự vòng, và theo @lem:dbc-katona mỗi thứ tự có nhiều nhất $k$ cung thuộc $\mathcal{F}$. Vậy số cặp nhiều nhất là $k \, (n - 1)!$.

Theo tập: một tập $A$ gồm $k$ phần tử là một cung của một thứ tự vòng khi các phần tử của nó nằm liền nhau. Dán chúng thành một khối. Khối và $n - k$ phần tử còn lại, tổng cộng $n - k + 1$ đối tượng, có $(n - k)!$ thứ tự vòng, và bên trong khối, các phần tử của $A$ có $k!$ thứ tự. Vậy $A$ là một cung của đúng $k! \, (n - k)!$ thứ tự vòng. Gộp lại,
$$ \lvert \mathcal{F} \rvert \, k! \, (n - k)! \le k \, (n - 1)! , \qquad \text{nên} \qquad \lvert \mathcal{F} \rvert \le \frac{k \, (n - 1)!}{k! \, (n - k)!} = \frac{(n - 1)!}{(k - 1)! \, (n - k)!} = \binom{n - 1}{k - 1} . $$
:::

::: lean thm:dbc-ekr
:::

Chứng minh có cùng dáng với chứng minh của @thm:dbc-lym. Ở đó các đối tượng phụ là $n!$ thứ tự và các xích của chúng, còn ở đây là $(n - 1)!$ thứ tự vòng và các cung của chúng. Trong mỗi trường hợp, một họ đối xứng các đối tượng phủ mọi tập cùng kích thước với số lần như nhau, và một đối tượng chỉ chứa được ít tập của họ. Hình sao của 1 cho thấy cận là sắc, và @exr:dbc-ekr-star cho thấy điều kiện $n \ge 2k$ là cần thiết.

::: check chk:dbc-families
1. Trong @fig:dbc-chains, kiểm tra rằng mỗi tầng chứa các tập nằm trên tổng cộng 24 xích, nên mỗi tầng đạt cận của chứng minh với dấu bằng.
2. Liệt kê $(4 - 1)! = 6$ thứ tự vòng của $\{1, 2, 3, 4\}$, và với $k = 2$, tìm các thứ tự vòng trong đó $\{1, 2\}$ là một cung. So sánh với $k! \, (n - k)!$.
3. Với $n = 4$ và $k = 2$, tìm một họ giao nhau gồm ba tập 2 phần tử mà không phải là một hình sao.
:::

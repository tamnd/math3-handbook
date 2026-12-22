---
title: Lớp gán nhãn
source: content/D2-combinatorics/08-labelled-structures/01-lbl-classes.md
source_hash: "ad49b462"
translator: agent
reviewed_by: ""
---

Trong Chương 7, các nguyên tử của một đối tượng đều giống nhau: các nút của một cây không gán nhãn, các đơn vị của một số nguyên. Nhiều đối tượng của D1 có các nguyên tử mang tên. Các đỉnh của một đồ thị trên $[n]$, các điểm mà một hoán vị di chuyển và các phần tử mà một phân hoạch tập hợp chia ra đều khác nhau. Hai đối tượng cùng hình dạng nhưng khác tên được đếm hai lần. Mục này cố định ngôn ngữ cho các đối tượng như vậy.

## Đối tượng trên các nhãn

::: definition def:lbl-labelled-class (Lớp gán nhãn)
Một đối tượng gán nhãn cỡ $n$ là một đối tượng dựng trên tập $[n] = \{1, \dots, n\}$, với mỗi nhãn được dùng một lần. Một **lớp gán nhãn** là một lớp tổ hợp có các đối tượng cỡ $n$ là các đối tượng gán nhãn cỡ $n$. Hàm sinh mũ của nó là
$$ A(x) = \sum_{\alpha \in \mathcal{A}} \frac{x^{\lvert \alpha \rvert}}{\lvert \alpha \rvert !} = \sum_{n \ge 0} a_n \frac{x^n}{n!} . $$ {#eq:lbl-class-egf}
:::

::: lean def:lbl-labelled-class
:::

Ở đây “dựng trên $[n]$” có nghĩa như trong các ví dụ: một đồ thị với tập đỉnh $[n]$, một từ dùng mỗi số $1, \dots, n$ một lần, một phân hoạch của tập $[n]$. Trong chương này mỗi lớp đều gán nhãn và mỗi chuỗi đều là chuỗi mũ, nên ta viết $A(x)$ không có dấu mũ. [[exponential-generating-function|Hàm sinh mũ]] là hàm sinh mũ của D1, và chỉ có góc nhìn là mới. Như trong Chương 7, nó là một tổng trên các đối tượng, và mỗi đối tượng cỡ $n$ cho số hạng $x^n/n!$.

Các lớp gán nhãn đầu tiên là như sau.

1. Nguyên tử $\mathcal{Z}$ có một đối tượng, nhãn 1, cỡ 1. Vậy $Z(x) = x$.
2. Lớp $\mathcal{U}$ các [bình]{.idx} có một đối tượng ở mỗi cỡ $n \ge 0$, chính tập $[n]$. Vậy $U(x) = \sum_n x^n/n! = \exp x$.
3. Lớp $\mathcal{P}$ các hoán vị có $n!$ hoán vị của $[n]$ là các đối tượng cỡ $n$, nên $P(x) = \sum_n x^n = 1/(1 - x)$.
4. Lớp $\mathcal{K}$ các hoán vị vòng có các hoán vị của $[n]$ với một chu trình. Có $(n - 1)!$ hoán vị như vậy với $n \ge 1$, nên $K(x) = \sum_{n \ge 1} x^n/n = \log \frac{1}{1 - x}$.
5. Lớp $\mathcal{G}$ các đồ thị có $2^{\binom{n}{2}}$ đồ thị trên $[n]$ của @prop:graph-count-labelled, nên $G(x) = \sum_n 2^{\binom{n}{2}} x^n/n!$.
6. Lớp $\mathcal{S}$ các phân hoạch tập hợp có các phân hoạch của $[n]$ thành các khối khác rỗng, nên $S(x) = \sum_n B_n x^n/n!$ với [[bell-number|các số Bell]] $B_n$.

Các hàm $\exp$ và $\log$ là các chuỗi hình thức @eq:smb-exp-log của Chương 7. Chuỗi $G(x)$ chỉ là một chuỗi hình thức. Các số hạng của nó tăng nhanh đến mức nó không hội tụ tại bất kỳ $x \ne 0$ nào, và góc nhìn hình thức là góc nhìn đúng cho nó.

## Vì sao có giai thừa

Một đối tượng không gán nhãn cỡ $n$ có nhiều nhất $n!$ cách gán nhãn, mỗi cách ứng với một cách viết $1, \dots, n$ lên các nguyên tử của nó. Hai cách gán nhãn cho cùng một đối tượng gán nhãn khi một phép gán nhãn lại các nguyên tử mang cách này thành cách kia và giữ nguyên hình dạng. Vậy nếu một hình dạng có $s$ [đối xứng]{.idx} như vậy, nó cho $n!/s$ đối tượng gán nhãn, và
$$ \frac{a_n}{n!} = \sum_{\text{hình dạng cỡ } n} \frac{1}{s} . $$ {#eq:lbl-shapes}
Các đồ thị trên 3 đỉnh có bốn hình dạng: không có cạnh, một cạnh, một đường đi và một tam giác, với $s = 6, 2, 2, 6$. Vậy @eq:lbl-shapes cho $\frac16 + \frac12 + \frac12 + \frac16 = \frac{8}{6}$, và quả thật $2^3 = 8$. Hệ số của chuỗi mũ đếm các hình dạng, mỗi hình dạng với trọng số $1/s$. Trong Chương 7, một hình dạng được đếm một lần, bất kể các đối xứng của nó, và các phép dựng đa tập và vòng cần các chuỗi $B(x^k)$ để hiệu chỉnh cho chúng. Các nhãn loại bỏ các đối xứng, và các phép dựng gán nhãn của mục tiếp theo không cần hiệu chỉnh nào.

## Gán nhãn lại

Mỗi phép dựng của chương này đặt một đối tượng trên một tập nhãn khác $[n]$ rồi đưa nó trở lại. Cho $S$ là một tập gồm $n$ số nguyên dương, và cho $\iota_S \colon [n] \to S$ là song ánh giữ thứ tự, sao cho $\iota_S(1)$ là phần tử nhỏ nhất của $S$. Với một đối tượng $\alpha$ trên $[n]$, đối tượng $\iota_S(\alpha)$ trên $S$ có nhãn $\iota_S(i)$ thay cho mỗi nhãn $i$. Ngược lại, một đối tượng $\beta$ trên $S$ có đối tượng rút gọn $\iota_S^{-1}(\beta)$ trên $[n]$.

Chẳng hạn, lấy $S = \{2, 5, 7\}$ và hoán vị $\alpha = 3 1 2$ của $[3]$ theo ký hiệu một dòng. Khi đó $\iota_S$ gửi $1, 2, 3$ thành $2, 5, 7$, và $\iota_S(\alpha)$ là từ $7 2 5$. Phép rút gọn của nó lại là $3 1 2$. Gán nhãn lại và rút gọn là ngược của nhau, và cả hai giữ nguyên hình dạng của một đối tượng và thứ tự tương đối của các nhãn của nó.

Hai lớp gán nhãn là đẳng cấu nếu có một song ánh giữa chúng giữ nguyên kích thước. Như trong Chương 7, các lớp đẳng cấu có cùng chuỗi. Tổng $\mathcal{A} + \mathcal{B}$ của hai lớp gán nhãn là tổng của Chương 7. Các đối tượng của nó nằm trên cùng các nhãn như trước, nên nó là một lớp gán nhãn, với chuỗi $A(x) + B(x)$.

::: check chk:lbl-classes
1. Viết bốn số hạng đầu của hàm sinh mũ của lớp các phép đối hợp, các hoán vị $\sigma$ với $\sigma(\sigma(i)) = i$ với mọi $i$.
2. Các đồ thị trên 4 đỉnh có đúng một cạnh tạo thành một hình dạng. Số đối xứng $s$ của nó là bao nhiêu, và nó cho bao nhiêu đồ thị gán nhãn?
3. Cho $S = \{3, 4, 8, 9\}$. Gán nhãn lại hoán vị $2 4 1 3$ lên $S$, và rút gọn từ $9 3 8 4$.
:::

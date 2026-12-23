---
title: "Họ giao nhau"
source: content/D7-extremal-combinatorics/06-set-systems/04-sset-intersecting.md
source_hash: "32661c79"
translator: agent
reviewed_by: ""
---

Một **họ giao nhau** là một họ $\mathcal{F}$ sao cho $S \cap T \ne \emptyset$ với mọi $S, T \in \mathcal{F}$. Ta cũng cho phép $S = T$, nên $\emptyset$ không bao giờ là một thành viên. Nếu các thành viên có thể có kích thước tùy ý thì số thành viên lớn nhất là $2^{n-1}$ đối với các tập con của $[n]$. Đây là trường hợp $k = 1$ của @prop:corr-kleitman-union trong D4: một hợp của $k$ họ giao nhau có không quá $2^n - 2^{n-k}$ thành viên. @exr:sset-any-size yêu cầu một chứng minh ngắn cho trường hợp này.

Trong mục này, mọi thành viên có cùng kích thước $k$. Nếu $n < 2k$ thì hai tập $k$ phần tử bất kỳ trong $[n]$ giao nhau, và $\binom{[n]}{k}$ là một họ giao nhau. Với $n \ge 2k$ có một ứng viên đơn giản: cố định một phần tử $x$ và lấy tất cả các tập $k$ phần tử chứa phần tử này. Ta gọi họ này là *hình sao* của $x$. Nó có $\binom{n-1}{k-1}$ thành viên.

::: theorem thm:sset-ekr (Erdős, Ko và Rado)
Cho $k \ge 1$ và $n \ge 2k$, và cho $\mathcal{F}$ là một họ giao nhau gồm các tập $k$ phần tử trong $[n]$. Khi đó
$$ \lvert \mathcal{F} \rvert \le \binom{n-1}{k-1} . $$ {#eq:sset-ekr}
Với $n > 2k$, đẳng thức chỉ xảy ra với hình sao của một phần tử.
:::

Đây là **định lý Erdős-Ko-Rado**. G. O. H. Katona đã tìm ra một chứng minh bằng một đường tròn, và ta theo chứng minh đó. Kế hoạch: đặt các phần tử của $[n]$ lên một đường tròn, và chỉ xét những tập $k$ phần tử có các phần tử đứng liền nhau. Trên một đường tròn, có không quá $k$ tập trong số này thuộc $\mathcal{F}$. Sau đó phép lấy trung bình trên mọi đường tròn cho cận cần tìm. Với trường hợp đẳng thức, ta thay đổi đường tròn bằng các phép đổi chỗ hai phần tử đứng cạnh nhau.

## Các cung trên một đường tròn

Lấy một đường tròn có $n$ vị trí. Một *cung* là một tập gồm $k$ vị trí liên tiếp. Với $n > k$ có $n$ cung, một cung cho mỗi vị trí đầu.

::: lemma lem:sset-circle
Cho $k \ge 1$ và $n \ge 2k$, và cho $\mathcal{G}$ là một họ giao nhau gồm các cung có $k$ vị trí trên một đường tròn có $n$ vị trí. Khi đó $\lvert \mathcal{G} \rvert \le k$. Nếu $n > 2k$ và $\lvert \mathcal{G} \rvert = k$ thì $\mathcal{G}$ gồm tất cả các cung chứa một vị trí $p$ nào đó.
:::

::: proof
Cho $A \in \mathcal{G}$. Ta đánh số các vị trí sao cho $A$ có các vị trí $1, \dots, k$. Với $1 \le i \le k - 1$, gọi $L_i$ là cung có vị trí cuối là $i$, và gọi $R_i$ là cung có vị trí đầu là $i + 1$. Vì $n \ge 2k$, mỗi cung giao với $A$ và khác $A$ là một trong các cung này. Hai cung $L_i$ và $R_i$ gộp lại có $2k \le n$ vị trí liên tiếp, nên chúng rời nhau. Vậy với mỗi $i$, có không quá một cung trong hai cung này thuộc $\mathcal{G}$. Điều này cho $\lvert \mathcal{G} \rvert \le 1 + (k - 1) = k$.

Bây giờ cho $n > 2k$ và $\lvert \mathcal{G} \rvert = k$. Khi đó với mỗi $i$, đúng một trong hai cung $L_i$ và $R_i$ thuộc $\mathcal{G}$. Hai cung $L_i$ và $R_{i+1}$ nằm trong $2k + 1 \le n$ vị trí từ $i - k + 1$ đến $i + k + 1$ và rời nhau. Vậy từ $L_i \in \mathcal{G}$ ta được $R_{i+1} \notin \mathcal{G}$, rồi $L_{i+1} \in \mathcal{G}$. Do đó có một số $p$ với $1 \le p \le k$ sao cho $R_i \in \mathcal{G}$ với $i < p$ và $L_i \in \mathcal{G}$ với $i \ge p$. Các vị trí đầu của những cung này là $2, \dots, p$ và $p - k + 1, \dots, 0$. Cùng với $A$, ta được tất cả các cung có vị trí đầu nằm giữa $p - k + 1$ và $p$, kể cả hai đầu. Đây là các cung chứa $p$.
:::

@fig:sset-circle cho thấy các cặp cung của chứng minh với $n = 8$ và $k = 3$.

::: figure fig:sset-circle {fig=d7-sset-circle width=1}
Đường tròn có $n = 8$ vị trí và các cung có $k = 3$ vị trí, vẽ bằng nét đậm ở ngoài đường tròn. (a) Cung $A$ có các vị trí 1, 2, 3, và bốn cung giao với cung này. Bốn cung này tạo thành các cặp $L_1, R_1$ và $L_2, R_2$ gồm hai cung rời nhau, nên có không quá $1 + 2 = 3$ cung đôi một giao nhau. (b) Ba cung đạt được cận này. Chúng là tất cả các cung chứa vị trí 3.
:::

Với $n = 2k$, khẳng định thứ hai sai: hai cung $L_i$ và $R_i$ là phần bù của nhau, và mọi cách chọn một cung từ mỗi cặp phần bù đều được.

## Chứng minh định lý

::: proof {of=thm:sset-ekr}
*Cận.* Một *thứ tự vòng* là một cách đặt các phần tử của $[n]$ lên đường tròn, sai khác một phép quay. Có $(n-1)!$ thứ tự vòng. Một tập $S$ có $k$ phần tử là một cung của một thứ tự vòng nếu các phần tử của nó có các vị trí liên tiếp. Điều này xảy ra trong $k! \, (n-k)!$ thứ tự vòng: các phần tử của $S$ đứng theo một thứ tự nào đó, rồi đến các phần tử còn lại theo một thứ tự nào đó.

Ta đếm các cặp gồm một thứ tự vòng và một thành viên của $\mathcal{F}$ là một cung của thứ tự đó. Theo @lem:sset-circle, mỗi thứ tự xuất hiện trong không quá $k$ cặp. Vậy
$$ \lvert \mathcal{F} \rvert \cdot k! \, (n-k)! \le k \cdot (n-1)! , $$ {#eq:sset-circle-count}
và $\frac{k \, (n-1)!}{k! \, (n-k)!} = \binom{n-1}{k-1}$.

*Đẳng thức.* Cho $n > 2k$ và $\lvert \mathcal{F} \rvert = \binom{n-1}{k-1}$. Với $k = 1$, họ này có một thành viên, và đó là một hình sao. Cho $k \ge 2$. Bây giờ @eq:sset-circle-count là một đẳng thức, nên trong mọi thứ tự vòng có đúng $k$ cung thuộc $\mathcal{F}$. Theo bổ đề, chúng là các cung chứa một phần tử nào đó. Ta gọi phần tử này là *tâm* của thứ tự vòng. Tâm là duy nhất, vì các cung chứa $p$ chỉ có vị trí $p$ là chung.

*Tâm không thay đổi.* Lấy một thứ tự vòng, và đánh số các vị trí của nó là $0, 1, \dots, n - 1$ modulo $n$ sao cho tâm $x$ có vị trí 0. Gọi $T_s$ là cung có vị trí đầu là $s$. Vậy $T_s \in \mathcal{F}$ khi và chỉ khi $-k + 1 \le s \le 0$. Đổi chỗ hai phần tử ở các vị trí $i$ và $i + 1$, trong đó $1 \le i \le n - 2$. Ta khẳng định rằng $x$ cũng là tâm của thứ tự mới.

Chỉ có hai cung trở thành tập khác: cung $T_{i-k+1}$, kết thúc ở vị trí $i$, và cung $T_{i+1}$, bắt đầu ở vị trí $i + 1$. Cung thứ nhất chứa vị trí 0 chỉ khi $i \le k - 1$. Cung thứ hai chứa vị trí 0 chỉ khi $i + k \ge n$. Vì $k - 1 < n - k$, có không quá một cung trong hai cung này chứa $x$. Nếu không có cung nào như vậy thì $k$ cung chứa $x$ vẫn là những tập như trước, nên $x$ vẫn là tâm.

Trong trường hợp còn lại, ta có thể giả sử $i \le k - 1$, vì trường hợp kia là ảnh đối xứng gương của nó. Khi đó $k - 1$ cung trong số các cung chứa $x$ là những thành viên không đổi của $\mathcal{F}$. Các cung không chứa $x$, trừ $T_{i+1}$, là những tập không đổi nằm ngoài $\mathcal{F}$. Vậy còn đúng một cung nữa của thứ tự mới thuộc $\mathcal{F}$, và đó là $T_{i-k+1}$ hoặc $T_{i+1}$. Nếu đó là $T_{i-k+1}$ thì $x$ là tâm. Giả sử đó là $T_{i+1}$. Theo bổ đề, các vị trí đầu của $k \ge 2$ cung thuộc $\mathcal{F}$ đứng liền nhau, nên $i$ hoặc $i + 2$ là một trong các vị trí đó. Nhưng $1 \le i$ và $i + 2 \le k + 1 \le n - k$, và mọi vị trí đầu trừ $i + 1$ nằm từ $n - k + 1$ đến $n$ modulo $n$. Đây là một mâu thuẫn.

*Kết thúc.* Các phép đổi chỗ hai phần tử đứng cạnh nhau ở các vị trí $1, \dots, n-1$ dẫn từ một thứ tự vòng đến mọi thứ tự vòng khác. Vậy $x$ là tâm của mọi thứ tự vòng. Mỗi tập $k$ phần tử chứa $x$ là một cung của một thứ tự vòng nào đó, nên nó thuộc $\mathcal{F}$. Vậy $\mathcal{F}$ chứa hình sao của $x$, và hai họ này có cùng số thành viên.
:::

::: example ex:sset-seven-three (Các con số với $n = 7$ và $k = 3$)
Có 35 bộ ba trong $[7]$ và $6! = 720$ thứ tự vòng. Mỗi bộ ba là một cung trong $3! \cdot 4! = 144$ thứ tự trong số đó. Một họ giao nhau có không quá 3 cung trong mỗi thứ tự, nên có không quá $3 \cdot 720 / 144 = 15$ thành viên. Số này là ba phần bảy của tất cả các bộ ba. Nói chung, cận này là tỉ lệ $k/n$ của tất cả các tập $k$ phần tử, vì $\binom{n-1}{k-1} = \frac{k}{n} \binom{n}{k}$.
:::

::: pitfall pit:sset-small-n (Phạm vi của $n$)
Cận @eq:sset-ekr sai với $n < 2k$. Với $n = 5$ và $k = 3$, cả 10 bộ ba tạo thành một họ giao nhau, nhưng $\binom{4}{2} = 6$. Với $n = 2k$, cận này đúng, nhưng hình sao không phải là họ duy nhất đạt được nó. Với $n = 4$ và $k = 2$, tam giác $12, 13, 23$ có 3 thành viên, bằng số thành viên của một hình sao. @exr:sset-half đếm tất cả các họ có kích thước lớn nhất với $n = 2k$.
:::

## Các phép dịch

Chứng minh đầu tiên của định lý này dùng một công cụ khác, và ta cần công cụ đó trong các mục tiếp theo. Ta đẩy các thành viên của một họ về phía các phần tử nhỏ, mỗi lần một phép đổi.

::: definition def:sset-shift (Phép dịch)
Cho $\mathcal{F}$ là một họ các tập con của $[n]$ và cho $1 \le i < j \le n$. Với $A \in \mathcal{F}$, đặt
$$ S_{ij}(A) = \begin{cases} (A \setminus \{j\}) \cup \{i\} & \text{nếu } j \in A, \; i \notin A, \; (A \setminus \{j\}) \cup \{i\} \notin \mathcal{F}, \\ A & \text{trong các trường hợp còn lại.} \end{cases} $$
*Phép dịch* biến $\mathcal{F}$ thành họ $S_{ij}(\mathcal{F}) = \{ S_{ij}(A) : A \in \mathcal{F} \}$. Nếu $S_{ij}(\mathcal{F}) = \mathcal{F}$, ta nói $\mathcal{F}$ là *ổn định* dưới $S_{ij}$.
:::

Một phép toán kiểu này, thay một họ bằng một họ đơn giản hơn có cùng kích thước, được gọi là một **phép nén**. Sau đây là một cách đọc hữu ích của định nghĩa này. Với một tập $A$, gọi $A^*$ là tập mà ta được khi $i$ và $j$ đổi vai trò cho nhau. Vậy $A^* = A$ nếu $A$ chứa cả hai hoặc không chứa phần tử nào trong hai phần tử này, và $A^{**} = A$. Khi đó
$$ A \in S_{ij}(\mathcal{F}) \iff \begin{cases} A \in \mathcal{F} \text{ hoặc } A^* \in \mathcal{F} & \text{nếu } i \in A, \; j \notin A, \\ A \in \mathcal{F} \text{ và } A^* \in \mathcal{F} & \text{nếu } j \in A, \; i \notin A, \\ A \in \mathcal{F} & \text{trong các trường hợp còn lại.} \end{cases} $$ {#eq:sset-shift-rule}
Nếu ít nhất một trong hai tập $A$ và $A^*$ thuộc $\mathcal{F}$ thì tập chứa $i$ thuộc họ đã dịch. Tập chứa $j$ thuộc họ đã dịch chỉ khi cả hai tập đều thuộc $\mathcal{F}$.

::: proposition prop:sset-shift
Cho $\mathcal{F}$ là một họ các tập con của $[n]$.

1. Với mỗi kích thước, $S_{ij}(\mathcal{F})$ và $\mathcal{F}$ có cùng số thành viên có kích thước đó.
2. Nếu $\mathcal{F}$ là họ giao nhau thì $S_{ij}(\mathcal{F})$ là họ giao nhau.
3. Nếu ta áp dụng các phép dịch làm thay đổi họ đang xét thì quá trình dừng lại sau hữu hạn bước.
:::

::: proof
*Phần 1.* Theo @eq:sset-shift-rule, $S_{ij}(\mathcal{F})$ và $\mathcal{F}$ có cùng số thành viên trong mỗi cặp $\{A, A^*\}$, và $A$ và $A^*$ có cùng kích thước.

*Phần 2.* Giả sử $A, B \in S_{ij}(\mathcal{F})$ và $A \cap B = \emptyset$. Hai tập này không cùng thuộc $\mathcal{F}$, nên có thể coi $A \notin \mathcal{F}$. Theo @eq:sset-shift-rule, $A$ chứa $i$ và không chứa $j$, và $A^* \in \mathcal{F}$. Vì $B$ rời với $A$, ta có $i \notin B$. Nếu $j \in B$ thì $B^* \in \mathcal{F}$ theo dòng thứ hai của quy tắc. Nếu $j \notin B$ thì $B^* = B \in \mathcal{F}$ theo dòng thứ ba. Trong cả hai trường hợp, $A^*$ và $B^*$ là các thành viên của $\mathcal{F}$, và $A^* \cap B^* = (A \cap B)^* = \emptyset$. Đây là một mâu thuẫn.

*Phần 3.* Xét tổng của tất cả các phần tử của tất cả các thành viên. Mỗi thành viên thay đổi thì thay $j$ bằng $i$, một số nhỏ hơn, nên tổng này nhỏ đi. Tổng này là một số nguyên không âm, nên điều đó chỉ xảy ra hữu hạn lần.
:::

::: example ex:sset-shift (Một tam giác dịch xuống)
Lấy $\mathcal{F} = \{23, 24, 34\}$. Phép dịch $S_{12}$ thay $23$ bằng $13$ và thay $24$ bằng $14$. Sau đó $S_{23}$ thay $13$ bằng $12$ và thay $34$ bằng $24$, và ta được $\{12, 14, 24\}$. Phép dịch $S_{34}$ cho $\{12, 13, 23\}$. Họ này ổn định dưới mọi phép dịch. Tập $23$ đứng yên, mặc dù $S_{12}$ và $S_{13}$ có thể chuyển nó thành $13$ hoặc $12$, vì cả hai tập này đã có trong họ. Tổng của tất cả các phần tử giảm từ 18 xuống 16, 14 và 12.
:::

Họ cuối cùng có thể phụ thuộc vào thứ tự của các phép dịch. Từ $12, 14, 23$, phép dịch $S_{34}$ dẫn đến $12, 13, 23$, còn $S_{12}$ dẫn đến $12, 13, 14$, và cả hai họ đều ổn định. Nhưng họ cuối cùng luôn có tính chất này: nếu $j \in A \in \mathcal{F}$, $i \notin A$ và $i < j$ thì $(A \setminus \{j\}) \cup \{i\} \in \mathcal{F}$.

::: check chk:sset-intersecting
1. Có bao nhiêu họ giao nhau gồm 4 cặp trong $[5]$? Định lý nào cho đáp số?
2. Với $n = 8$ và $k = 3$, một bộ ba cho trước là một cung trong bao nhiêu thứ tự vòng? Kiểm tra rằng @eq:sset-circle-count cho cận 21.
3. Áp dụng $S_{12}$ cho họ $\{2\}, \{1, 3\}, \{2, 3\}$. Những thành viên nào đứng yên, và vì sao?
:::

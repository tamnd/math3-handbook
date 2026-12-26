---
title: "Cận dưới từ một sự sụp đổ"
source: content/D14-computational-complexity/06-circuits/06-ckts-kannan.md
source_hash: "662fead7"
translator: agent
reviewed_by: ""
---

Định lý Karp-Lipton nói về một trường hợp có lẽ không xảy ra. Nhưng ta có thể dùng định lý này để chứng minh những định lý không có điều kiện. Trước hết ta mở rộng ý tưởng của định lý này sang thời gian hàm mũ.

::: theorem thm:ckts-meyer (Meyer) {lean="none: Mathlib chưa có mạch Boole và chưa có các lớp thời gian"}
Nếu $\mathrm{EXP} \subseteq \mathrm{P/poly}$, thì $\mathrm{EXP} = \Sigma_2^p$.
:::

Bảng của một máy cho $\mathrm{EXP}$ có số phần tử cỡ hàm mũ. Nếu một mạch nhỏ tính được các phần tử này, thì ta có thể đoán mạch và kiểm tra mọi phần tử bằng một lượng từ “với mọi”. Karp và Lipton công bố định lý này của A. R. Meyer trong bài báo của họ.

::: proof
*Bảng.* Cho $A \in \mathrm{EXP}$. Theo @prop:tihi-one-tape, một máy một băng $M$ của F5 quyết định $A$ trong không quá $t = 2^{n^k + k}$ bước, với một số $k \geq 1$ nào đó. Gọi $R(i, j)$ là các phần tử của bảng của $M$ trên $x$, với $0 \leq i \leq t$ và $|j| \leq t$, được mã hóa bằng $w$ bit. Gọi $F$ là hàm cho một phần tử từ ba phần tử ở phía trên nó, như trong chứng minh của @lem:ckts-table.

*Tập của tất cả các bit.* Gọi $B$ là tập tất cả các từ $\langle x, i \, j \, v \rangle$ sao cho bit thứ $v$ của $R(i, j)$ là $1$. Ở đây $i$, $j + t$ và $v$ được viết với những số chữ số cố định, chỉ phụ thuộc vào $n$. Các từ này có một độ dài $m$ là đa thức theo $n$ và chỉ phụ thuộc vào $n$. Một máy chạy $M$ trong $i$ bước quyết định $B$ trong thời gian $2^{n^{k'} + k'}$ với một $k'$ nào đó, nên $B \in \mathrm{EXP}$. Theo giả thiết, có một đa thức $p$ sao cho một mạch có không quá $p(n)$ cổng quyết định $B$ cho độ dài $m$.

*Công thức.* Một mạch $C$ với $m$ đầu vào đưa ra một bảng: gọi $R_C(i, j)$ là từ gồm $w$ giá trị $C(\langle x, i \, j \, v \rangle)$. Khi đó $x \in A$ khi và chỉ khi có một mạch $C$ với không quá $p(n)$ cổng sao cho với mọi $i$ và $j$:

1. phần tử $R_C(0, j)$ là phần tử đúng của hàng $0$ cho đầu vào $x$;
2. ta có $R_C(i, j) = F \big( R_C(i - 1, j - 1), R_C(i - 1, j), R_C(i - 1, j + 1) \big)$ nếu $i \geq 1$, trong đó các phần tử nằm ngoài bảng là ký hiệu trống;
3. phần tử $R_C(t, j)$ không chứa đầu đọc cùng với một trạng thái hoặc một ký hiệu mang nghĩa “không”.

Nếu $x \in A$, thì một mạch cho $B$ qua được mọi phép kiểm tra. Ngược lại, cho $C$ là một mạch qua được các phép kiểm tra đó. Theo Điều kiện 1, Điều kiện 2 và quy nạp theo $i$, ta có $R_C = R$. Lần chạy đã dừng sau $t$ bước, nên hàng $t$ chứa đầu đọc ở một ô, và theo Điều kiện 3, câu trả lời là “có”. Với $C$, $i$ và $j$ cho trước, các phép kiểm tra tốn thời gian đa thức. Vậy $A \in \Sigma_2^p$.

Chiều bao hàm còn lại đúng mà không cần giả thiết: $\Sigma_2^p \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXP}$ (@exr:phie-ph-pspace, @thm:spcx-space-time).
:::

::: corollary cor:ckts-meyer (Một thuật toán cho ta một cận dưới) {lean="none: Mathlib chưa có mạch Boole và chưa có các lớp thời gian"}
Nếu $\mathrm{P} = \mathrm{NP}$, thì có một tập trong $\mathrm{EXP}$ không thuộc $\mathrm{P/poly}$.
:::

::: proof
Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{PH} = \mathrm{P}$ (@exr:phie-p-np). Nếu ngoài ra $\mathrm{EXP} \subseteq \mathrm{P/poly}$, thì $\mathrm{EXP} = \Sigma_2^p = \mathrm{P}$, trái với @cor:tihi-p-exp.
:::

Vậy một thuật toán nhanh cho một bài toán cho thấy rằng một bài toán khác không có mạch nhỏ. @exr:ckts-exp-hard cải tiến kết quả này lên cỡ hàm mũ.

## Một tập vượt qua một đa thức cố định

R. Kannan tìm ra một định lý không cần giả thiết nào [@kannan1982].

::: theorem thm:ckts-kannan (Kannan) {lean="none: Mathlib chưa có mạch Boole và chưa có hệ phân cấp đa thức"}
Với mỗi $k \geq 1$ có một tập $A \in \Sigma_2^p$ với tính chất sau. Không có hằng số $c$ nào sao cho $A$ được quyết định bởi một họ mạch có không quá $c \, n^k + c$ cổng.
:::

Với đủ nhiều lượng từ, ta có thể nêu tên hàm đầu tiên có một cỡ cho trước. Nếu $\mathrm{SAT}$ có mạch nhỏ, thì hệ phân cấp sụp đổ và hai lượng từ là đủ. Nếu $\mathrm{SAT}$ không có mạch nhỏ, thì chính $\mathrm{SAT}$ là khó.

::: proof
*Một tập khó với bốn lượng từ.* Cố định $k$. Với mỗi $n$, ta gọi một mạch với $n$ đầu vào là *mạch nhỏ* nếu mạch đó có không quá $n^{k+1}$ cổng, và là *mạch lớn* nếu mạch đó có không quá $n^{k+1} + n$ cổng. Mọi mã của các mạch lớn có cùng một độ dài, nên ta có thể sắp thứ tự chúng như các từ. Một mạch lớn là *khó* nếu không mạch nhỏ nào tính cùng một hàm với nó. Gọi $C^*_n$ là mạch lớn khó đầu tiên, nếu có mạch như vậy. Gọi $L_k$ là tập tất cả các từ $x$ sao cho $C^*_{|x|}$ tồn tại và có giá trị $1$ tại $x$.

Theo @thm:ckts-shannon, cỡ lớn nhất $S_n$ lớn hơn $2^n / (2n)$, và số này lớn hơn $n^{k+1}$ với mọi $n$ đủ lớn. Khi đó @thm:ckts-size-hierarchy với $s = n^{k+1}$ cho một mạch lớn khó. Vậy với mọi $n$ đủ lớn, các mạch cho $L_k$ cần nhiều hơn $n^{k+1}$ cổng. Với mỗi hằng số $c$, số này lớn hơn $c \, n^k + c$ nếu $n > 2c$ và $n \geq 1$.

Ta đếm các lượng từ. Từ $x$ thuộc $L_k$ khi và chỉ khi có một mạch lớn $C$ với $C(x) = 1$ và với hai tính chất. Mạch $C$ là khó: với mỗi mạch nhỏ $D$ có một $a$ với $D(a) \neq C(a)$. Và không mạch lớn $C'$ nào đứng trước $C$ là khó: có một mạch nhỏ $D'$ với $D'(a') = C'(a')$ với mọi $a'$. Kết hợp lại, ta được:
$$ \exists C \; \forall (D, C') \; \exists (a, D') \; \forall a' \; \bigl[ C(x) = 1 \wedge D(a) \neq C(a) \wedge ( C' \geq C \vee D'(a') = C'(a') ) \bigr] . $$ {#eq:ckts-kannan}
Mọi từ ở đây có độ dài là đa thức theo $n$, nên $L_k \in \Sigma_4^p$.

*Hai trường hợp.* Nếu $\mathrm{NP} \not\subseteq \mathrm{P/poly}$, lấy $A = \mathrm{SAT}$. Tập này thuộc $\mathrm{NP} \subseteq \Sigma_2^p$, và theo @prop:ckts-closure, nó hoàn toàn không có họ mạch nào có cỡ đa thức. Nếu $\mathrm{NP} \subseteq \mathrm{P/poly}$, thì $\mathrm{PH} = \Sigma_2^p$ theo @thm:ckts-karp-lipton. Vậy $L_k \in \Sigma_4^p = \Sigma_2^p$, và ta lấy $A = L_k$.
:::

Chứng minh cho hai tập và không nói tập nào dùng được. Chứng minh cũng không cho một tập vượt qua mọi đa thức, vì $L_k$ thay đổi theo $k$. Cuốn sách này không trả lời câu hỏi liệu có một tập nào trong $\mathrm{NEXP}$ nằm ngoài $\mathrm{P/poly}$ hay không.

::: check chk:ckts-kannan
1. Vì sao Điều kiện 1 trong chứng minh của @thm:ckts-meyer chỉ cần thời gian đa thức, mặc dù hàng $0$ có $2t + 1$ phần tử?
2. Trong @eq:ckts-kannan, mạch $D'$ được phép phụ thuộc vào $C'$. Thứ tự nào của các lượng từ làm cho điều này có thể xảy ra?
3. Trường hợp nào trong chứng minh của @thm:ckts-kannan là trường hợp đúng nếu $\mathrm{P} = \mathrm{NP}$?
:::

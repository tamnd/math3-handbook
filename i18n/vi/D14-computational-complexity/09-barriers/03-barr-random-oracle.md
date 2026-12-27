---
title: "Một lời sấm ngẫu nhiên"
source: content/D14-computational-complexity/09-barriers/03-barr-random-oracle.md
source_hash: "9aba7900"
translator: agent
reviewed_by: ""
---

Một lời sấm làm cho $\mathrm{P}$ và $\mathrm{NP}$ bằng nhau, và một lời sấm giữ chúng tách rời nhau. Một lời sấm mà không ai thiết kế thì làm gì? Trong mục này ta tung một đồng xu cân đối cho mỗi từ.

::: definition def:barr-random-oracle (Lời sấm ngẫu nhiên) {lean="none: Mathlib chưa có các lớp thời gian"}
Một [[random-oracle-set|**lời sấm ngẫu nhiên**]] là một tập ngẫu nhiên $A \subseteq \{0, 1\}^*$: mỗi từ thuộc $A$ với xác suất $\frac12$, độc lập với mọi từ khác.
:::

Ở đây một lời sấm ngẫu nhiên là một công cụ để so sánh các lớp độ phức tạp. Mô hình lời sấm ngẫu nhiên của mật mã học là một thứ khác: ở đó mọi bên của một giao thức dùng chung một hàm ngẫu nhiên.

## Một tập dễ đoán

Với $x \in \{0, 1\}^n$ và $n \geq 1$, đặt $W_x = \{ x \, 1^j \, 0^{n-j} : 1 \leq j \leq n \}$. Đó là $n$ từ có độ dài $2n$. Ta gọi $x$ là một *chứng cứ* trong $A$ nếu $W_x \subseteq A$, và đặt
$$ L_A = \{ 1^n : n \geq 1, \text{ có một } x \in \{0, 1\}^n \text{ là chứng cứ trong } A \} . $$
Một máy không tất định đoán $x$ và đặt $n$ câu hỏi. Vậy $L_A \in \mathrm{NP}^A$ với mỗi $A$.

Một từ $x$ là chứng cứ với xác suất $2^{-n}$, và có $2^n$ từ $x$ (@fig:barr-random). Các tập $W_x$ rời nhau, nên các biến cố này độc lập.

::: figure fig:barr-random {fig=d14-barr-random width=0.6}
Một lời sấm ngẫu nhiên trên các từ có độ dài $6$ quyết định $1^3 \in L_A$ có đúng hay không. Hàng $x$ và cột $j$ ứng với từ $x \, 1^j \, 0^{3-j}$. Một ô tô đặc thuộc $A$. Ở đây chỉ hàng $x = 100$ là đầy, nên $100$ là chứng cứ duy nhất.
:::

::: example ex:barr-no-witness (Không có chứng cứ nào trong 1024 từ)
Với $n = 10$ có $1024$ từ $x$, và mỗi từ là chứng cứ với xác suất $\frac{1}{1024}$. Vậy số chứng cứ trung bình là $1$. Không có chứng cứ nào với xác suất
$$ \left( 1 - 2^{-10} \right)^{1024} = 0.36770 \ldots , $$
gần với giới hạn $\frac1e = 0.36788 \ldots$ khi $n$ lớn. Vì vậy cả hai câu trả lời cho $1^n$ đều thường gặp, và một câu trả lời hằng thường sai.
:::

Gọi $Z_n$ là biến cố không có chứng cứ nào có độ dài $n$. Xác suất của nó là $(1 - \frac1N)^N$ với $N = 2^n$. Xác suất này tăng theo $N$, theo bất đẳng thức giữa trung bình cộng và trung bình nhân cho $N + 1$ số $1 - \frac1N, \dots, 1 - \frac1N, 1$. Vậy $\Pr[Z_n] \geq \frac14$ với mọi $n \geq 1$.

Ý tưởng của các chứng minh là giấu một chứng cứ. Lấy một lời sấm không có chứng cứ nào có độ dài $n$, chọn $x$ một cách ngẫu nhiên, và đưa toàn bộ $W_x$ vào $A$. Một máy nhanh không nhận ra điều đó. Nhưng ta phải chỉ ra rằng lời sấm mới không phải là một lời sấm hiếm.

::: lemma lem:barr-plant (Giấu một chứng cứ) {lean="none: một phép đếm các tập hữu hạn; Mathlib chưa có máy có lời sấm"}
Cho $n \geq 1$, và cố định, cho mọi từ nằm ngoài $\bigcup_x W_x$ với $|x| = n$, việc từ đó có thuộc $A$ hay không. Cho $x$ phân phối đều trên $\{0, 1\}^n$ và độc lập với $A$. Với mỗi tập $F$ gồm các lời sấm,
$$ \Pr[ A \in Z_n \text{ và } A \cup W_x \in F ] \leq \Pr[A \in F] . $$
:::

::: proof
Có $n 2^n$ từ không bị cố định, nên mỗi lời sấm $A$ có xác suất $q = 2^{- n 2^n}$. Một cặp $(A, x)$ có xác suất $2^{-n} q$. Cho $B$ là một lời sấm, và đếm các cặp với $A \in Z_n$ và $A \cup W_x = B$. Chứng cứ duy nhất có độ dài $n$ trong $B$ là $x$, nên $B$ xác định $x$. Tập $A$ bằng $B$ ở ngoài $W_x$, và nó chứa một tập con thực sự của $W_x$. Vậy có không quá $2^n - 1$ cặp, và $B$ xuất hiện với xác suất nhỏ hơn $q = \Pr[A = B]$. Lấy tổng trên mọi $B \in F$ ta được khẳng định.
:::

## P và NP

::: theorem thm:barr-random-oracle (Bennett và Gill) {lean="none: Mathlib chưa có các lớp thời gian"}
Với một lời sấm ngẫu nhiên $A$, ta có $\mathrm{P}^A \neq \mathrm{NP}^A$ với xác suất $1$.
:::

::: proof
Ta chỉ ra rằng mỗi máy quyết định $L_A$ với xác suất $0$. Như trong @sec:phie-two-oracles, có một danh sách $P_1, P_2, \dots$ gồm các máy tất định có lời sấm và có đồng hồ, quyết định mọi tập của $\mathrm{P}^A$, với mỗi $A$. Nếu $\mathrm{P}^A = \mathrm{NP}^A$, thì một máy $P_i$ nào đó với lời sấm $A$ quyết định $L_A$. Một hợp đếm được của các biến cố có xác suất $0$ có xác suất $0$, nên như vậy là đủ.

*Một độ dài.* Cho $P$ là một máy của danh sách với cận thời gian đa thức $p$, và cho $2 \, p(n) \leq 2^n$. Cố định các câu trả lời cho mọi từ nằm ngoài $\bigcup_x W_x$ với $|x| = n$. Xét hai biến cố:

- $E$: không có chứng cứ nào có độ dài $n$, và $P$ chấp nhận $1^n$;
- $E'$: có một chứng cứ có độ dài $n$, và $P$ bác bỏ $1^n$.

Trong cả hai trường hợp, $P$ sai trên $1^n$. Cho $A \in Z_n$, và cho $P$ bác bỏ $1^n$. Lần chạy hỏi không quá $p(n)$ từ, và mỗi từ nằm trong nhiều nhất một tập $W_x$. Vì vậy, với xác suất ít nhất $1 - p(n) 2^{-n} \geq \frac12$, một từ $x$ ngẫu nhiên có tính chất là không từ nào của $W_x$ được hỏi. Với một $x$ như vậy, lần chạy với lời sấm $A \cup W_x$ vẫn như cũ, và nó bác bỏ. Nhưng $x$ là một chứng cứ trong $A \cup W_x$, nên $A \cup W_x \in E'$. Theo @lem:barr-plant,
$$ \tfrac12 \Pr[Z_n \text{ và } P \text{ bác bỏ } 1^n] \leq \Pr[E'] . $$
Vậy $\frac14 \leq \Pr[Z_n] \leq \Pr[E] + 2 \Pr[E']$, và $P$ sai trên $1^n$ với xác suất $\Pr[E] + \Pr[E'] \geq \frac18$.

*Nhiều độ dài.* Chọn $n_1 < n_2 < \dots$ với $2 \, p(n_r) \leq 2^{n_r}$ với mọi $r$ và $2 n_r > p(n_s)$ với mọi $s < r$. Gọi $C_r$ là biến cố $P$ đúng trên $1^{n_r}$. Với $s < r$, biến cố $C_s$ chỉ phụ thuộc vào các từ có độ dài không quá $\max(p(n_s), 2 n_s) < 2 n_r$. Trong bước cho một độ dài với $n = n_r$, các từ này đã được cố định, và theo một cách tùy ý. Vì vậy cận này cũng đúng khi có điều kiện $C_1 \cap \dots \cap C_{r-1}$: xác suất có điều kiện của $C_r$ không quá $\frac78$. Phép nhân cho $\Pr[C_1 \cap \dots \cap C_r] \leq (\frac78)^r$ với mỗi $r$. Vậy $P$ đúng trên mọi đầu vào với xác suất $0$.
:::

Mọi biến cố ở đây đều có xác suất: một lần chạy trên một đầu vào chỉ phụ thuộc vào hữu hạn từ, và $\mathrm{P}^A = \mathrm{NP}^A$ được dựng từ các biến cố như vậy bằng các phép hợp và giao đếm được.

## NP và coNP

::: theorem thm:barr-np-conp (NP và coNP với một lời sấm ngẫu nhiên) {lean="none: Mathlib chưa có các lớp thời gian"}
Với một lời sấm ngẫu nhiên $A$, ta có $\mathrm{NP}^A \neq \mathrm{coNP}^A$ với xác suất $1$.
:::

::: proof
Phần bù của $L_A$ thuộc $\mathrm{coNP}^A$. Ta chỉ ra rằng một máy không tất định có lời sấm $N$ với cận thời gian đa thức $p$ quyết định phần bù này với xác suất $0$. Có đếm được máy như vậy có đồng hồ, nên như vậy là đủ.

Chỉ bước cho một độ dài thay đổi. Bây giờ $N$ phải chấp nhận $1^n$ khi và chỉ khi không có chứng cứ nào có độ dài $n$. Gọi $E$ là biến cố $A \in Z_n$ và $N$ bác bỏ $1^n$, và gọi $E'$ là biến cố có một chứng cứ và $N$ chấp nhận $1^n$. Trong cả hai trường hợp, $N$ sai.

Cho $A \in Z_n$, và cho $N$ chấp nhận $1^n$. Mọi nhánh gộp lại có thể hỏi số từ lớn theo hàm mũ. Nhưng một nhánh chấp nhận là đủ, và ta lấy nhánh đầu tiên theo thứ tự của các lựa chọn. Nhánh này hỏi không quá $p(n)$ từ. Vì vậy, với một $x$ ngẫu nhiên, nó không hỏi từ nào của $W_x$ với xác suất ít nhất $\frac12$. Khi đó nó cũng là một nhánh chấp nhận với lời sấm $A \cup W_x$, và $A \cup W_x \in E'$. @lem:barr-plant cho $\frac12 \Pr[Z_n \text{ và } N \text{ chấp nhận } 1^n] \leq \Pr[E']$, và phần còn lại như trước.
:::

Chứng minh này không dùng được cho một máy phải chấp nhận khi *có* một chứng cứ, và nó không thể dùng được, vì $L_A \in \mathrm{NP}^A$. Một nhánh bác bỏ không quyết định câu trả lời.

C. H. Bennett và J. Gill cũng chứng minh rằng $\mathrm{P}^A = \mathrm{BPP}^A$ với xác suất $1$ [@bennettgill1981].

::: pitfall pit:barr-random-oracle (Một lời sấm ngẫu nhiên không phải là một chứng minh)
Một phát biểu đúng với xác suất $1$ cho một lời sấm ngẫu nhiên có thể sai khi không có lời sấm. Lấy phát biểu “có một tập của $\mathrm{PSPACE}$ không quy dẫn được về $\mathrm{TQBF}$”. Khi không có lời sấm, nó sai (@thm:spcx-tqbf). Với một lời sấm ngẫu nhiên, nó đúng với xác suất $1$. Tập $A$ thuộc $\mathrm{PSPACE}^A$. Chỉ có đếm được tập quy dẫn được về $\mathrm{TQBF}$, và $A$ bằng một trong các tập đó với xác suất $0$.
:::

::: check chk:barr-random-oracle
1. Tính xác suất của $Z_1$ và của $Z_2$.
2. Trong @lem:barr-plant, vì sao $A$ phải không có chứng cứ nào? Điều gì có thể sai nếu $A$ đã có năm chứng cứ?
3. Trong chứng minh của @thm:barr-random-oracle, vì sao một độ dài là không đủ?
:::

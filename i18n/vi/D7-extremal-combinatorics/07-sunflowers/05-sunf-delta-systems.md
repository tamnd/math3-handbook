---
title: "Các họ có t phần tử chung"
source: content/D7-extremal-combinatorics/07-sunflowers/05-sunf-delta-systems.md
source_hash: "d148a6de"
translator: agent
reviewed_by: ""
---

## Thay hoa hướng dương bằng lõi

Hoa hướng dương cũng là một công cụ. Nếu một họ chứa một hoa hướng dương có nhiều cánh hoa, thì một tập nhỏ không thể giao với tất cả các cánh hoa. Vì vậy tập nhỏ đó chỉ nhìn thấy lõi, và ta có thể thay tất cả các cánh hoa bằng lõi.

::: lemma lem:sunf-kernel (Một tập nhỏ bỏ sót một cánh hoa)
Cho $B_1, \dots, B_s$ là một hoa hướng dương có $s \ge 2$ cánh hoa và lõi $K$, và cho $C$ là một tập có ít hơn $s$ điểm. Khi đó $C \cap B_i = C \cap K$ với $i$ nào đó.
:::

::: proof
Các cánh hoa $B_i \setminus K$ đôi một rời nhau, nên mỗi điểm của $C$ nằm trong không quá một cánh hoa. Vì $\lvert C \rvert < s$, có một cánh hoa không chứa điểm nào của $C$.
:::

Một họ là *$t$-giao nhau* nếu hai thành viên bất kỳ của nó có ít nhất $t$ điểm chung. Ta hỏi về các họ $t$-giao nhau lớn nhất gồm các tập $k$ phần tử trong $[n]$. Một ứng viên là một *hình sao*: tất cả các tập $k$ phần tử chứa một tập cố định có $t$ điểm. Nó có $\binom{n-t}{k-t}$ thành viên. Với $n$ lớn, không có họ nào lớn hơn. Trong định lý dưới đây, $n$ ít nhất bằng số tường minh
$$ n_0(k, t) = t + 1 + (k - t) \, S , \qquad S = \sum_{j=t+1}^{k} j! \, k^j . $$ {#eq:sunf-n-zero}

::: theorem thm:sunf-t-intersecting (Hai thành viên bất kỳ có chung t điểm)
Cho $1 \le t \le k$ và $n \ge n_0(k, t)$. Cho $\mathcal{F}$ là một họ $t$-giao nhau gồm các tập $k$ phần tử trong $[n]$. Khi đó
$$ \lvert \mathcal{F} \rvert \le \binom{n - t}{k - t} , $$
và đẳng thức chỉ xảy ra nếu $\mathcal{F}$ là họ gồm tất cả các tập $k$ phần tử trong $[n]$ chứa một tập cố định có $t$ điểm.
:::

::: proof
Kế hoạch: ta mô tả $\mathcal{F}$ bằng một họ nhỏ $\mathcal{B}$ gồm các tập sinh. Chừng nào $\mathcal{B}$ còn chứa một hoa hướng dương có $k + 1$ cánh hoa, ta thay các cánh hoa bằng lõi. Cuối cùng $\mathcal{B}$ bị chặn theo $k$, và ta đếm các thành viên của $\mathcal{F}$ chứa một tập trong $\mathcal{B}$.

Ta có thể giả sử $\mathcal{F}$ khác rỗng. Ta gọi một họ $\mathcal{B}$ gồm các tập có không quá $k$ điểm là một *cơ sở* nếu

- mỗi thành viên của $\mathcal{F}$ chứa một thành viên của $\mathcal{B}$, và
- ta có $\lvert B \cap B' \rvert \ge t$ với mọi $B, B' \in \mathcal{B}$, kể cả khi $B = B'$.

Với $B = B'$, điều kiện thứ hai nói rằng mỗi thành viên của một cơ sở có ít nhất $t$ điểm. Họ $\mathcal{F}$ là một cơ sở, vì $k \ge t$.

*Bước 1, phép thay.* Cho một cơ sở $\mathcal{B}$ chứa một hoa hướng dương $B_1, \dots, B_{k+1}$ có lõi $K$. Bỏ $k + 1$ tập này khỏi $\mathcal{B}$ và đưa $K$ vào. Họ mới cũng là một cơ sở. Một thành viên của $\mathcal{F}$ trước đó chứa $B_i$ thì chứa $K$. Ta có $\lvert K \rvert = \lvert B_1 \cap B_2 \rvert \ge t$. Cho $C$ là một thành viên khác. Nó có không quá $k$ điểm, nên $C \cap K = C \cap B_i$ với $i$ nào đó theo @lem:sunf-kernel. Do đó $\lvert C \cap K \rvert \ge t$.

Cơ sở mới có ít thành viên hơn, vì $k + 1 \ge 2$ tập được thay bằng không quá một tập. Vậy sau hữu hạn bước, ta đạt đến một cơ sở $\mathcal{B}$ không chứa hoa hướng dương có $k + 1$ cánh hoa. Theo @thm:kkc-erdos-rado với $r = k + 1$, nó có không quá $j! \, k^j$ thành viên có kích thước $j$, với mỗi $j$.

*Bước 2, một tập cơ sở có $t$ điểm.* Giả sử có một $D \in \mathcal{B}$ có $t$ điểm. Mọi $B \in \mathcal{B}$ thỏa mãn $\lvert B \cap D \rvert \ge t$, nên $D \subseteq B$. Khi đó mọi thành viên của $\mathcal{F}$ chứa $D$. Vậy $\mathcal{F}$ là một phần của hình sao của $D$, và định lý đúng, với đẳng thức chỉ khi đó là toàn bộ hình sao.

*Bước 3, mọi tập cơ sở đều lớn hơn.* Bây giờ giả sử mọi thành viên của $\mathcal{B}$ có ít nhất $t + 1$ điểm. Khi đó $k > t$, vì $\mathcal{B}$ khác rỗng. Một tập có $j$ điểm nằm trong $\binom{n-j}{k-j}$ tập $k$ phần tử trong $[n]$. Số này không tăng theo $j$, vì $\binom{n-j-1}{k-j-1} = \frac{k-j}{n-j} \binom{n-j}{k-j}$. Vậy
$$ \lvert \mathcal{F} \rvert \le \sum_{j=t+1}^{k} j! \, k^j \binom{n-j}{k-j} \le S \binom{n-t-1}{k-t-1} = \frac{(k-t) \, S}{n - t} \binom{n-t}{k-t} . $$
Theo @eq:sunf-n-zero, $n - t > (k-t) S$. Vậy $\lvert \mathcal{F} \rvert < \binom{n-t}{k-t}$.
:::

Phép thay các hoa hướng dương bằng lõi của chúng được gọi là **phương pháp hệ delta**, vì hoa hướng dương còn được gọi là hệ delta. Nó biến một họ trên một tập nền lớn thành một cơ sở có kích thước chỉ phụ thuộc vào $k$. @fig:sunf-kernel cho thấy hai trường hợp ở cuối chứng minh.

::: figure fig:sunf-kernel {fig=d7-sunf-kernel width=1}
Phần cuối của chứng minh với $k = 3$ và $t = 1$. (a) Cơ sở chứa tập $\{1\}$, và mọi thành viên của $\mathcal{F}$ đi qua điểm 1. Có thể có khoảng $\frac{n^2}{2}$ thành viên như vậy. (b) Cơ sở gồm các tập $12$, $13$, $23$. Mỗi thành viên chứa một trong các cặp này và thêm một điểm nữa, nên có không quá $3(n - 2)$ thành viên.
:::

Trường hợp $k = t$ cũng nằm trong định lý. Hai tập $k$ phần tử phân biệt không thể có chung $k$ điểm, nên $\mathcal{F}$ có không quá một thành viên, và đây là hình sao của một tập có $k$ điểm.

::: example ex:sunf-base (Hai kích thước)
Cho $k = 3$ và $t = 1$, và cho $\mathcal{F}$ là họ gồm tất cả các bộ ba trong $[n]$ có ít nhất hai điểm trong $\{1, 2, 3\}$. Hai thành viên bất kỳ có giao khác rỗng. Họ $\{12, 13, 23\}$ là một cơ sở, và nó không chứa hoa hướng dương có $4$ cánh hoa. Không có điểm nào nằm trong mọi thành viên. Số thành viên là $3(n - 3) + 1$. Số này tăng như $n$, còn hình sao của một điểm có $\binom{n-1}{2}$ thành viên, tăng như $\frac{n^2}{2}$. Với $n = 10$, hai số này là 22 và 36.
:::

::: pitfall pit:sunf-petals (Vì sao là k + 1 cánh hoa mà không phải k)
Với $k$ cánh hoa, phép thay có thể thất bại. Cho $k = 2$ và $t = 1$, và xét cơ sở gồm các tập $12$, $13$, $23$. Các tập $12$ và $13$ tạo thành một hoa hướng dương có hai cánh hoa và lõi $\{1\}$. Nếu ta thay chúng bằng $\{1\}$, họ mới chứa $\{1\}$ và $\{2, 3\}$, và hai tập này rời nhau. Tập $C = \{2, 3\}$ có $k$ điểm và giao với mỗi cánh hoa trong $k$ cánh hoa.
:::

## Số n phải lớn đến đâu?

Số $n_0(k, t)$ còn xa mới là tốt nhất có thể. Với $k = 2$ và $t = 1$, ta có $S = 2! \cdot 2^2 = 8$ và $n_0 = 1 + 1 + 1 \cdot 8 = 10$. Thật ra cận đúng từ $n = 4$ trở đi. Với $n = 3$, ba cạnh của một tam giác là quá nhiều, vì hình sao chỉ có hai cạnh. Với $n = 4$, tam giác và hình sao đều có ba cạnh, nên chỉ từ $n = 5$ trở đi thì các hình sao mới là những họ duy nhất đạt được cận. Với $k = 3$ và $t = 1$, ta có $S = 2! \cdot 3^2 + 3! \cdot 3^3 = 180$ và $n_0 = 2 + 2 \cdot 180 = 362$, trong khi định lý của Erdős, Ko và Rado (@thm:sset-ekr) chỉ cần $n \ge 6$ cho cận này. Tổng quát, @thm:sset-ahlswede-khachatrian cho giá trị lớn nhất với mọi $n$. Với $t < k < n$, hình sao là lớn nhất khi và chỉ khi $n \ge (t+1)(k-t+1)$.

Nhưng phương pháp này dùng được cho nhiều điều kiện khác, khi ta không biết định lý chính xác nào như vậy. P. Frankl và Z. Füredi dùng nó cho các họ trong đó một kích thước của giao bị cấm.

::: theorem thm:sunf-frankl-furedi (Frankl và Füredi, được phát biểu mà không chứng minh)
Cho $l \ge 0$ và $k \ge 2l + 2$. Có một số $n_1(k)$ với tính chất sau. Cho $n \ge n_1(k)$, và cho $\mathcal{F}$ là một họ các tập $k$ phần tử trong $[n]$ sao cho không có hai thành viên phân biệt nào có đúng $l$ điểm chung. Khi đó $\lvert \mathcal{F} \rvert \le \binom{n-l-1}{k-l-1}$ [@franklfuredi1985].
:::

Hình sao của một tập có $l + 1$ điểm cho thấy cận này là tốt nhất có thể. Hai thành viên của một họ như trong định lý có thể có chung ít hơn $l$ điểm. Vậy điều kiện này cho phép nhiều hơn hẳn so với các họ $(l+1)$-giao nhau, nhưng với $n$ lớn thì giá trị lớn nhất vẫn như nhau.

::: check chk:sunf-delta-systems
1. Tính $n_0(3, 2)$.
2. Cho $k = 2$, $t = 1$, và cho $\mathcal{F}$ là họ gồm các cặp $\{1, x\}$ với $2 \le x \le 10$. Hãy mô tả một phép thay đầu tiên. Chứng minh kết thúc ở Bước 2 hay ở Bước 3?
3. Chứng minh của @thm:sunf-t-intersecting dùng ở đâu việc các thành viên của một cơ sở có không quá $k$ điểm?
:::

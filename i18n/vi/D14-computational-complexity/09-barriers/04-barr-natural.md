---
title: "Các chứng minh tự nhiên"
source: content/D14-computational-complexity/09-barriers/04-barr-natural.md
source_hash: "5e868942"
translator: agent
reviewed_by: ""
---

Một cận dưới cho mạch là một phát biểu về một hàm $h$, nhưng chứng minh của nó thường chỉ ra nhiều hơn. Chứng minh nêu ra một tính chất mà $h$ có và không hàm nào có mạch nhỏ có. Trong mục này ta xét các tính chất như vậy. Ta coi một hàm $f \colon \{0, 1\}^n \to \{0, 1\}$ như *bảng chân trị* của nó, tức là từ gồm $N = 2^n$ giá trị của nó.

## Ba điều kiện

::: definition def:barr-natural (Tính chất tự nhiên) {lean="none: Mathlib chưa có mạch Boole"}
Một *tính chất* $\mathcal{P}$ cho, với mỗi $n \geq 1$, một tập $\mathcal{P}_n$ gồm các hàm Boole của $n$ biến.

1. $\mathcal{P}$ là *kiến thiết* nếu một máy tất định quyết định được, từ bảng chân trị của $f$, liệu $f \in \mathcal{P}_n$ có đúng hay không, trong thời gian $2^{O(n)}$. Đây là thời gian đa thức theo độ dài $2^n$ của đầu vào.
2. $\mathcal{P}$ là *lớn* nếu có một hằng số $c$ sao cho với mọi $n$ đủ lớn, có ít nhất $2^{-cn} \cdot 2^{2^n}$ hàm thuộc $\mathcal{P}_n$.
3. $\mathcal{P}$ là *hữu ích đối với* $\mathrm{P/poly}$ nếu với mỗi $k$ và với mọi $n \geq n_k$, mỗi hàm trong $\mathcal{P}_n$ có cỡ lớn hơn $n^k$.

Một tính chất có 1 và 2 được gọi là *tự nhiên*. Một [[natural-proof|**chứng minh tự nhiên**]] của một cận dưới là một chứng minh chỉ ra rằng mọi hàm có một tính chất tự nhiên nào đó đều khó.
:::

Giả sử $\mathcal{P}$ hữu ích và $h_n \in \mathcal{P}_n$ với mọi $n$ đủ lớn. Khi đó tập gồm các hàm này không thuộc $\mathrm{P/poly}$. Với một tập trong $\mathrm{NP}$, điều này cho $\mathrm{P} \neq \mathrm{NP}$ (@cor:ckts-lower-bound). Với các mạch yếu hơn, “hữu ích” có cùng nghĩa, với cỡ trong mô hình yếu hơn. @fig:barr-natural minh họa ba điều kiện.

::: figure fig:barr-natural {fig=d14-barr-natural width=0.75}
Mọi hàm Boole của $n$ biến. Một tính chất hữu ích $\mathcal{P}_n$ không giao với tập các hàm có mạch nhỏ. Nếu tính chất đó lớn, thì một hàm ngẫu nhiên có nó với xác suất ít nhất $2^{-cn}$.
:::

Vì sao một tính chất cho một hàm $h$ lại phải lớn? Đây là một lý do cho các chứng minh đo các hàm.

::: proposition prop:barr-half (Một hàm khó làm cho một nửa số hàm khó) {lean="none: một phép đếm ngắn; Mathlib chưa có mạch Boole"}
Cho $\mu$ gán cho mỗi hàm Boole của $n$ biến một số, với $\mu(f \oplus g) \leq \mu(f) + \mu(g) + 1$ với mọi $f, g$. Nếu $\mu(h) > 2s + 1$ với một $h \neq 0$ nào đó, thì ít nhất một nửa số hàm $f$ có $\mu(f) > s$.
:::

::: proof
Các hàm tạo thành các cặp $\{ f, f \oplus h \}$. Tổng của hai hàm trong một cặp là $h$. Vì vậy chúng không thể cùng có $\mu \leq s$.
:::

Cỡ là một số $\mu$ như vậy. Vì vậy một chứng minh tìm ra một giá trị lớn của $\mu$ cho một hàm $h$ thì tìm ra các giá trị lớn cho một nửa số hàm.

## Hai tính chất

::: example ex:barr-small (Không có mạch nhỏ, cho ba biến)
Cho $\mathcal{P}_3$ gồm các hàm của ba biến cần nhiều hơn hai cổng. Theo bảng của @sec:ckts-opening, đó là $80 + 24 = 104$ trong số $256$ hàm. Vậy một hàm ngẫu nhiên có tính chất này với xác suất $\frac{104}{256} = \frac{13}{32}$.
:::

Với $n$ tổng quát, lấy *tính chất đếm* $\mathcal{H}_n$: cỡ của $f$ lớn hơn $\frac{2^n}{2n}$. Theo @thm:ckts-shannon, tính chất này lớn, vì với $n \geq 6$ hơn một nửa số hàm có nó. Nó hữu ích, vì $\frac{2^n}{2n}$ tăng nhanh hơn mọi lũy thừa của $n$. Nó có kiến thiết không? Việc tìm trong mọi mạch có cỡ này cần nhiều hơn $2^{O(n)}$ bước rất nhiều. Dưới giả thiết của @thm:barr-razborov-rudich, không có phương pháp nào khác chạy trong thời gian $2^{O(n)}$.

Vậy chứng minh của Shannon không tự nhiên một cách hiển nhiên. Chứng minh tiếp theo thì tự nhiên.

::: example ex:barr-depth-two (Một tính chất tự nhiên cho độ sâu hai)
Xét các phép tuyển của các phép hội gồm các biến và các phủ định của biến. Một *khối lập phương con* có số chiều $d$ là tập mọi từ trong đó $n - d$ chữ cái có các giá trị cố định. Các từ thỏa mãn một phép hội tạo thành một khối lập phương con, hoặc không có từ nào thỏa mãn nó. Với $n \geq 2$, đặt $d = \lceil n/2 \rceil$, và cho $f \in \mathcal{D}_n$ nếu

- $f$ có giá trị $1$ trên ít nhất $2^{n-2}$ từ;
- không có khối lập phương con nào có số chiều $d$ mà trên đó $f$ là hằng với giá trị $1$.

*Hữu ích.* Cho $f \in \mathcal{D}_n$ là một phép tuyển của $s$ phép hội. Khối lập phương con của mỗi phép hội có không quá $2^{d-1}$ từ. Vậy $s \, 2^{d-1} \geq 2^{n-2}$, và $s \geq 2^{n - 1 - d} = 2^{\lfloor n/2 \rfloor - 1}$.

*Lớn.* Một hàm ngẫu nhiên có ít nhất $2^{n-1}$ giá trị $1$ với xác suất ít nhất $\frac12$. Có $3^n$ khối lập phương con, và trên một khối có số chiều $d$, hàm là hằng $1$ với xác suất $2^{-2^d}$. Với $n \geq 8$, tổng $3^n \, 2^{-2^d}$ nhỏ hơn $\frac18$. Vậy $f \in \mathcal{D}_n$ với xác suất lớn hơn $\frac38$.

*Kiến thiết.* Một máy xét lần lượt cả $3^n$ khối lập phương con và nhìn không quá $2^n$ ô của bảng cho mỗi khối. Việc này cần thời gian $2^{O(n)}$.
:::

A. A. Razborov và S. Rudich định nghĩa các chứng minh tự nhiên trong một bài báo năm 1997 [@razborovrudich1997]. Hai ông lập luận rằng mọi chứng minh của các cận dưới mà hai ông biết, trừ các chứng minh cho mạch không có phép phủ định, đều tự nhiên hoặc có thể viết lại thành các chứng minh tự nhiên.

::: check chk:barr-natural
1. Tính chất “$f$ là hàm chẵn lẻ” có kiến thiết không? Nó có lớn không?
2. Những hàm nào của $n = 2$ biến thuộc $\mathcal{D}_2$ của @ex:barr-depth-two?
3. Tính chất “$f$ có giá trị $1$ trên đúng một nửa số từ” có lớn không? Nó có hữu ích đối với $\mathrm{P/poly}$ không?
:::

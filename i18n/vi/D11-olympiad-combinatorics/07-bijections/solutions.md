---
title: Lời giải
source: content/D11-olympiad-combinatorics/07-bijections/solutions.md
source_hash: "107c33c7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bij-same-size
1. Có $\binom{4}{2} = 6$ hợp thành. Các hợp thành $3 + 1 + 1$, $1 + 3 + 1$, $1 + 1 + 3$, $2 + 2 + 1$, $2 + 1 + 2$ và $1 + 2 + 2$ cho các tập khe $\{3, 4\}$, $\{1, 4\}$, $\{1, 2\}$, $\{2, 4\}$, $\{2, 3\}$ và $\{1, 3\}$.
2. Với các đèn 1 và 2, các dãy được đếm bởi $N$ đổi trạng thái đèn 1 một số lẻ lần và đèn 2 một số chẵn lần: $1, 1, 1$ và $1, 2, 2$ và $2, 1, 2$ và $2, 2, 1$. Dãy duy nhất được đếm bởi $M$ là $1, 1, 1$. Vậy $N = 4 = 2^{3-1} M$.
3. Trong dãy $1, 1, 1, 2$, đèn 2 được đổi trạng thái một lần, ở bước 4. Một nghịch ảnh đổi trạng thái đèn 4 thay cho nó tại các bước của một tập con chẵn của $\{4\}$. Tập con chẵn duy nhất là tập rỗng, nên bước 4 đổi trạng thái đèn 2.
:::

::: answer chk:bij-catalan
1. Đường đi $UUDDUD$ cắt thành $U \, UD \, D$ và $UD$, nên cây của nó có một gốc với một nút lá làm cây con trái và một nút lá làm cây con phải. Tam giác nằm trên cạnh đáy là $0, 2, 4$, với các tam giác $0, 1, 2$ và $2, 3, 4$ trên các cạnh của nó. Đường chéo từ 0 đến 2 cắt ra các cạnh $a$ và $b$, nên nó mang $(ab)$, và cạnh đáy mang $((ab)(cd))$.
2. Tổng là 2. Từ điểm xuất phát 0, các tổng riêng là $1, 2, 1, 2, 1, 2$, và từ điểm xuất phát 5 chúng là $1, 2, 3, 2, 3, 2$. Mọi điểm xuất phát khác đều chạm 0 hoặc thấp hơn: các điểm xuất phát 2 và 4 bắt đầu bằng $-1$, điểm xuất phát 1 cho $1, 0$, và điểm xuất phát 3 cho $1, 0$. Vậy đúng 2 điểm xuất phát là tốt.
3. Theo @prop:bij-good-words có $\frac{2}{6} \binom{6}{4} = 5$ từ. Chúng là $1, 1, -1, 1, -1, 1$ và $1, 1, -1, 1, 1, -1$ và $1, 1, 1, -1, -1, 1$ và $1, 1, 1, -1, 1, -1$ và $1, 1, 1, 1, -1, -1$.
:::

::: answer chk:bij-involutions
1. Vế trái là $1 - 5 + 10 = 6$, và vế phải là $\binom{4}{2} = 6$. Các tập không có bạn ghép là sáu tập con 2 phần tử của $\{2, 3, 4, 5\}$.
2. Điểm bất động nhỏ nhất của hoán vị đồng nhất là 1, nên bạn ghép là (hoán vị đồng nhất, $\{1, 2, 3\}$). Các cặp cố định là (một hoán vị không điểm bất động, $\varnothing$), và có hai cặp như vậy: hai chu trình độ dài 3.
3. Loại thứ nhất, với $n = 4$ nằm trong một chu trình độ dài 2: $(1 \, 4)(2 \, 3)$, $(2 \, 4)(1 \, 3)$ và $(3 \, 4)(1 \, 2)$. Loại thứ hai, với 4 nằm trong một chu trình dài hơn: sáu chu trình độ dài 4. Vậy $9 = 3 \cdot (2 + 1)$, với $D_3 = 2$ hoán vị không điểm bất động loại thứ hai và $D_2 = 1$ loại thứ nhất cho mỗi giá trị $\sigma(4)$.
:::

::: answer chk:bij-partitions
1. Phần 4 xuất hiện $4 = 1 + 1 \cdot 3$ lần, nên nó trở thành một phần 4 và một phần 12. Phần 1 xuất hiện hai lần, nên nó giữ nguyên. Ảnh là $12 + 4 + 1 + 1$, với tổng 18, và không phần nào xuất hiện ba lần.
2. Đáy là $b = 3$. Phần thứ hai là $4 \ne 5$, nên sườn là $s = 1$. Vì $b > s$, nước đi lấy một ô từ hàng trên cùng và thêm một hàng mới gồm một ô: $5 + 4 + 3 + 1$.
3. Với $j = 3$, $j (3j - 1)/2 = 12$, và phân hoạch ngoại lệ là $5 + 4 + 3$, với $b = s = r = 3$. Nó có ba phần, nên dấu của nó là $-1$, và $e(12) - o(12) = -1$.
:::

::: answer chk:bij-many-to-one
1. Bạn của $x_1 = 1$ là $3 = x_3$, nên $f(x) = (2, 1, 3, 4)$. Các cặp kề nhau của nó là $2, 1$ và $1, 3$ và $3, 4$, và chỉ $1, 3$ là bạn của nhau.
2. Ở đây $B = \{1, 2\}$ và $t = 2$. Quỹ đạo là $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{4, 5\}$, $\{5, 1\}$, mỗi tập đi cùng $\{6, 7, 8\}$. Các tổng là $24, 26, 28, 30, 27$, với các số dư $4, 1, 3, 0, 2$ theo môđun 5. Chỉ $\{4, 5, 6, 7, 8\}$ là tốt.
3. $\frac15 \bigl( \binom{10}{5} - 2 \bigr) + 2 = \frac{250}{5} + 2 = 52$.
:::

## Bài tập

::: solution exr:bij-compositions-k
(a) $\binom{6}{2} = 15$. Các vạch sau chấm thứ hai và chấm thứ sáu cắt hàng 7 chấm thành các khối 2, 4 và 1, nên hợp thành là $2 + 4 + 1$. (b) Bớt 1 khỏi mỗi phần trong $k$ phần biến một hợp thành của $n$ thành các phần ít nhất là 2 thành một hợp thành của $n - k$ thành $k$ phần dương. Cộng 1 vào mỗi phần hoàn tác điều này. Vậy số đếm bằng số hợp thành của $n - k$ thành $k$ phần, $\binom{n - k - 1}{k - 1}$.
:::

::: solution exr:bij-ones-twos
(a) Phần $2j + 1$ và khối $1, 2, \dots, 2$ với $j$ phần 2 có cùng tổng, nên ảnh là một hợp thành của $n$ thành các số 1 và 2, và nó bắt đầu bằng 1. Để đi ngược lại, cắt một hợp thành gồm các số 1 và 2 bắt đầu bằng 1 ngay trước mỗi phần 1. Mỗi khối là một số 1 theo sau là một số số 2, và nó cho một phần lẻ. Vậy ánh xạ là một song ánh. Bỏ phần 1 đầu tiên là một song ánh đến các hợp thành của $n - 1$ thành các số 1 và 2, nên $f_n = g_{n-1}$. (b) Chia các hợp thành của $n$ thành các số 1 và 2 theo phần cuối cùng. Những hợp thành kết thúc bằng 1 cho các hợp thành của $n - 1$, và những hợp thành kết thúc bằng 2 cho các hợp thành của $n - 2$. Vậy $g_n = g_{n-1} + g_{n-2}$, và $g_0, g_1, \dots, g_4 = 1, 1, 2, 3, 5$. Các hợp thành của 5 thành các phần lẻ là $5$, $3 + 1 + 1$, $1 + 3 + 1$, $1 + 1 + 3$ và $1 + 1 + 1 + 1 + 1$, nên $f_5 = 5 = g_4$.
:::

::: solution exr:bij-catalan-read
Từ cắt thành $U \, D$ theo sau là $UUDD$, nên gốc có cây con trái rỗng. Cây con phải của nó đến từ $UUDD = U \, UD \, D$: một nút có cây con trái là một nút đơn. Cách đặt dấu ngoặc là $(a((bc)d))$. Cây con trái không có nút nào, nên tam giác nằm trên cạnh đáy có đỉnh thứ ba là 1: đó là $0, 1, 4$. Đa giác bên phải $1, 2, 3, 4$ có tam giác $1, 3, 4$ trên cạnh từ 1 đến 4 của nó, và tam giác $1, 2, 3$. Vậy các đường chéo là $1, 4$ và $1, 3$. Đây là cột thứ hai của @fig:bij-catalan-family.
:::

::: solution exr:bij-cycle-small
Tổng là 2. Từ điểm xuất phát 0, các tổng riêng là $1, 2, 1, 1, 2, 1, 2$, và từ điểm xuất phát 6 chúng là $1, 2, 3, 2, 2, 3, 2$. Vậy 0 và 6 là tốt. Các điểm xuất phát khác không tốt: các điểm xuất phát 2 và 5 bắt đầu bằng $-1$, điểm xuất phát 3 bắt đầu bằng 0, và các điểm xuất phát 1 và 4 cho $1, 0$. Vậy có đúng 2 điểm xuất phát tốt, như @thm:bij-cycle-lemma khẳng định. Trong bước đi $0, 1, 2, 1, 1, 2, 1, 2$, điểm xuất phát 6 là lần cuối cùng ở mức 1 và điểm xuất phát 0 là lần cuối cùng ở mức 0, trong vòng thứ nhất.
:::

::: solution exr:bij-glaisher-small
(a) Phần 7 xuất hiện một lần và giữ nguyên. Phần 3 xuất hiện hai lần, $2 = 0 + 1 \cdot 2$, nên nó trở thành một phần 6. Phần 1 xuất hiện bốn lần, $4 = 1 \cdot 2^2$, nên nó trở thành một phần 4. Ảnh là $7 + 6 + 4$. (b) Viết mỗi phần thành một số lẻ nhân một lũy thừa của 2: $8 = 1 \cdot 8$, $4 = 1 \cdot 4$, $3 = 3 \cdot 1$ và $2 = 1 \cdot 2$. Các phần có thừa số lẻ 1 cho $8 + 4 + 2 = 14$ phần 1, và phần 3 cho một phần 3. Vậy $\lambda = 3 + 1 + 1 + \dots + 1$, với mười bốn số 1, và tổng ở cả hai vế là 17.
:::

::: solution exr:bij-franklin-eight
Các phân hoạch của 8 thành các phần phân biệt là $8$, $7 + 1$, $6 + 2$, $5 + 3$, $5 + 2 + 1$ và $4 + 3 + 1$. Nước đi của Franklin ghép $8$ với $7 + 1$, $6 + 2$ với $5 + 2 + 1$, và $5 + 3$ với $4 + 3 + 1$. Chẳng hạn $6 + 2$ có $b = 2$ và $s = 1$, nên ô trên cùng chuyển xuống một hàng mới, cho $5 + 2 + 1$. Mỗi cặp có một phân hoạch với số phần chẵn và một phân hoạch với số phần lẻ, nên $e(8) = o(8) = 3$. Vì 8 không có dạng $j (3j \mp 1)/2$, không phân hoạch nào là ngoại lệ.
:::

::: solution exr:bij-rotation-three
(a) Quỹ đạo của $\{1, 2, 5\}$ là $\{1, 2, 5\}$, $\{2, 3, 5\}$, $\{1, 3, 5\}$, với các tổng $8, 10, 9$ và các số dư $2, 1, 0$. Quỹ đạo của $\{3, 4, 6\}$ là $\{3, 4, 6\}$, $\{1, 4, 6\}$, $\{2, 4, 6\}$, với các tổng $13, 11, 12$ và các số dư $1, 2, 0$. (b) Các tập tốt là $\{1, 2, 3\}$, $\{1, 2, 6\}$, $\{1, 3, 5\}$, $\{1, 5, 6\}$, $\{2, 3, 4\}$, $\{2, 4, 6\}$, $\{3, 4, 5\}$ và $\{4, 5, 6\}$.
:::

::: solution exr:bij-imo1989-small
8 hoán vị không có P và ảnh của chúng là: $(1, 2, 3, 4) \mapsto (2, 1, 3, 4)$, $(1, 4, 3, 2) \mapsto (4, 1, 3, 2)$, $(2, 1, 4, 3) \mapsto (1, 2, 4, 3)$, $(2, 3, 4, 1) \mapsto (3, 2, 4, 1)$, $(3, 2, 1, 4) \mapsto (2, 3, 1, 4)$, $(3, 4, 1, 2) \mapsto (4, 3, 1, 2)$, $(4, 1, 2, 3) \mapsto (1, 4, 2, 3)$ và $(4, 3, 2, 1) \mapsto (3, 4, 2, 1)$. Các ảnh đôi một khác nhau. Trong mỗi ảnh, cặp ở các vị trí 2 và 3 là bạn của nhau, còn các cặp ở các vị trí 1, 2 và 3, 4 thì không.
:::

::: solution exr:bij-ballot
(a) Viết $+1$ cho một phiếu bầu A và $-1$ cho một phiếu bầu B. Mỗi từ gồm $a$ chữ $+1$ và $b$ chữ $-1$ đến từ cùng một số $a! \, b!$ thứ tự của các phiếu, nên $\binom{a+b}{a}$ từ có khả năng như nhau. A dẫn trước ngặt trong suốt cuộc kiểm phiếu khi và chỉ khi mọi tổng riêng của từ đều dương. Theo @prop:bij-good-words, xác suất là $\frac{a - b}{a + b} \binom{a+b}{a} / \binom{a+b}{a} = \frac{a - b}{a + b}$. (b) Trong 10 thứ tự của $AAABB$, chỉ $AAABB$ và $AABAB$ giữ A dẫn trước, và $2/10 = 1/5$. (c) Chứng minh bằng phép phản xạ đếm các từ xấu và trừ chúng khỏi tất cả các từ. Chứng minh bằng bổ đề vòng đếm trực tiếp các từ tốt: mỗi lớp các phép xoay của một từ chứa cùng một tỉ lệ từ tốt.
:::

::: solution exr:bij-ternary
(a) Mỗi nút trừ gốc là một trong ba con của một nút trong, nên cây có $3n + 1$ nút, và $3n + 1 - n = 2n + 1$ nút trong số đó là lá. (b) Gọi $x(T)$ là từ theo thứ tự trước của $T$. Tổng của nó là $(2n + 1) - 2n = 1$. Ta chứng minh bằng quy nạp rằng mỗi đoạn đầu thực sự khác rỗng của $x(T)$ có tổng nhiều nhất là 0. Với một lá, không có đoạn đầu như vậy. Với một nút trong, $x(T) = -2 \, x(L) \, x(M) \, x(R)$, và một đoạn đầu thực sự là $-2$, theo sau là $i \le 2$ từ cây con trọn vẹn, mỗi từ có tổng 1. Tiếp theo là một đoạn đầu thực sự của từ cây con kế tiếp, với tổng nhiều nhất là 0. Tổng của nó nhiều nhất là $-2 + 2 = 0$. Các tổng riêng của từ đảo ngược là tổng của các đoạn cuối của $x(T)$, tức là $1$ trừ đi tổng của các đoạn đầu thực sự, nên chúng đều ít nhất là 1. Ngược lại, cho $x$ là một từ có tổng 1 mà các đoạn đầu thực sự có tổng nhiều nhất là 0. Nếu $x$ bắt đầu bằng 1, thì $x = 1$, một lá. Nếu nó bắt đầu bằng $-2$, cắt phần còn lại sau đoạn đầu đầu tiên có tổng 1, rồi sau mảnh tiếp theo như vậy, và phần còn lại là mảnh thứ ba. Mỗi mảnh có cùng tính chất, nên theo quy nạp nó là từ của đúng một cây, và $x$ là từ của đúng một cây. (c) Một từ gồm $2n + 1$ chữ 1 và $n$ chữ $-2$ có tổng 1, và mỗi chữ nhiều nhất là 1, nên theo @thm:bij-cycle-lemma nó có đúng một điểm xuất phát tốt. Số cặp (từ, điểm xuất phát tốt) là $\binom{3n+1}{n}$. Gửi một cặp đến phép xoay của từ bắt đầu tại điểm xuất phát tốt là một ánh xạ $(3n + 1)$ đối 1 lên các từ tốt, như trong chứng minh của @prop:bij-good-words. Vậy có
$$ \frac{1}{3n + 1} \binom{3n + 1}{n} = \frac{(3n)!}{n! \, (2n + 1)!} = \frac{1}{2n + 1} \binom{3n}{n} $$
cây. Với $n = 1$ số này là 1, gốc với ba lá. Với $n = 2$ nó là $\frac15 \binom{6}{2} = 3$: nút trong thứ hai là con trái, con giữa hoặc con phải của gốc.
:::

::: solution exr:bij-handshakes
Mỗi cặp cho một chữ $U$, cho người đến trước, và một chữ $D$, nên từ có $n$ chữ mỗi loại. Mỗi $D$ đến sau chữ $U$ của người bắt tay với nó, nên không đoạn đầu nào của từ có nhiều chữ $D$ hơn chữ $U$, và từ là một từ Dyck. Bây giờ cho các người $i < j$ bắt tay nhau. Hai cánh tay từ $i$ đến $j$ cắt bàn thành hai phần, và những người nằm ngặt giữa $i$ và $j$ không thể bắt tay qua cánh tay đó, nên họ ghép cặp với nhau. Vậy các chữ giữa $i$ và $j$ tạo thành một từ Dyck, và $j$ là chữ $D$ đóng dấu ngoặc mở tại $i$. Vậy các cặp có thể đọc ra từ từ như các dấu ngoặc khớp nhau, và ánh xạ là một đối một. Ngược lại, các dấu ngoặc khớp nhau của một từ Dyck cho các cặp lồng nhau hoặc rời nhau, và chúng không bao giờ bắt chéo. Vậy ánh xạ là một song ánh, và có $C_n$ cách. Với $n = 3$, năm từ Dyck cho các cách ghép cặp $\{12, 34, 56\}$, $\{12, 36, 45\}$, $\{14, 23, 56\}$, $\{16, 23, 45\}$ và $\{16, 25, 34\}$.
:::

::: solution exr:bij-staircase
(a) Cho $\lambda_1 > \lambda_2 > \dots > \lambda_k \ge 1$, và đặt $\mu_i = \lambda_i - (k - i)$. Khi đó $\mu_i - \mu_{i+1} = \lambda_i - \lambda_{i+1} - 1 \ge 0$ và $\mu_k = \lambda_k \ge 1$, nên $\mu$ là một phân hoạch thành đúng $k$ phần. Tổng của nó là $n - (0 + 1 + \dots + (k - 1)) = n - \binom{k}{2}$. Cộng trả $k - i$ vào phần $\mu_i$ lại cho các phần phân biệt, nên ánh xạ là một song ánh. (b) Các phân hoạch của 10 thành 3 phần phân biệt là $7 + 2 + 1$, $6 + 3 + 1$, $5 + 4 + 1$ và $5 + 3 + 2$. Chúng đi đến $5 + 1 + 1$, $4 + 2 + 1$, $3 + 3 + 1$ và $3 + 2 + 2$, bốn phân hoạch của 7 thành 3 phần.
:::

::: solution exr:bij-surjection-zero
(a) Với một $S$ cố định có $k$ phần tử, có $(n - k)^m$ ánh xạ $h$, và có $\binom{n}{k}$ tập $S$ như vậy. (b) Ánh xạ $\varphi$ không thay đổi $h$, nên phần tử nhỏ nhất $x$ không phải là giá trị của $h$ vẫn giữ nguyên, và $\varphi$ áp dụng hai lần cho lại cặp ban đầu. Cặp mới nằm trong $X$: nếu $x$ được thêm vào $S$, ánh xạ $h$ vẫn tránh $S \cup \{x\}$, vì $x$ không phải là giá trị của $h$. Kích thước của $S$ thay đổi một, nên dấu đổi. Ánh xạ không được định nghĩa, và ta cho nó giữ cố định cặp, khi mọi phần tử của $[n]$ đều là giá trị của $h$. Khi đó $S = \varnothing$, và $h$ ánh xạ $[m]$ lên $[n]$. Vậy các điểm bất động là các cặp $(\varnothing, h)$ với $h$ là toàn ánh lên $[n]$, đều mang dấu $+1$. (c) Theo @lem:bij-involution, tổng bằng số toàn ánh từ $[m]$ lên $[n]$. Với $m < n$ không có toàn ánh nào. Với $m = n$ chúng là $n!$ song ánh.
:::

::: solution exr:bij-subset-sums-p
Cho $g$ cộng 1 vào mỗi phần tử của một tập con $A$ của $\{1, \dots, p\}$, với $p + 1$ được đọc là 1. Như trong chứng minh của @prop:bij-imo1995, $g$ thay đổi tổng đi $\lvert A \rvert$ theo môđun $p$. Tập rỗng và toàn bộ tập được giữ cố định. Tổng của chúng là $0$ và $p (p + 1)/2$, và cả hai chia hết cho $p$ vì $p$ lẻ. Mọi tập khác có $0 < t < p$ phần tử, nên quỹ đạo của nó có $p$ tập với các tổng $\sigma, \sigma + t, \dots, \sigma + (p - 1) t$, đôi một khác nhau theo môđun $p$, và đúng một trong số đó là tốt. Vậy số tập tốt là $(2^p - 2)/p + 2$. Với $p = 3$ chúng là $\varnothing$, $\{3\}$, $\{1, 2\}$ và $\{1, 2, 3\}$. Với $p = 5$ chúng là $\varnothing$, $\{5\}$, $\{1, 4\}$, $\{2, 3\}$, $\{1, 4, 5\}$, $\{2, 3, 5\}$, $\{1, 2, 3, 4\}$ và $\{1, 2, 3, 4, 5\}$.
:::

::: solution exr:bij-binary-partitions
(a) Một phân hoạch của một số lẻ thành các lũy thừa của 2 có một phần 1, vì các phần khác đều chẵn. Bỏ một phần 1 cho một phân hoạch của $2m$, và thêm một phần 1 hoàn tác điều này. (b) Các phân hoạch của $2m$ có một phần 1 khớp với các phân hoạch của $2m - 1$, bằng cách bỏ một phần 1. Trong một phân hoạch của $2m$ không có phần 1, mọi phần đều chẵn, và chia đôi chúng cho một phân hoạch của $m$ thành các lũy thừa của 2. Nhân đôi hoàn tác điều này. (c) Với $n = 0, 1, \dots, 10$ các giá trị là $1, 1, 2, 2, 4, 4, 6, 6, 10, 10, 14$. Các phân hoạch của 6 là $4 + 2$, $4 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$ và $1 + 1 + 1 + 1 + 1 + 1$.
:::

::: solution exr:bij-compute
(a) Với $n = 2$, chương trình tìm được $(N, M) = (2, 2)$, $(32, 8)$ và $(512, 32)$ với $k = 2, 4, 6$. Với $n = 3$ nó tìm được $(6, 6)$, $(240, 60)$ và $(8736, 546)$ với $k = 3, 5, 7$. Mỗi tỉ số là $2^{k-n}$. (b) Các số đếm là 8, 52 và 492, các giá trị của công thức trong @prop:bij-imo1995. (c) Các số đếm là $1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796$ với $n = 1, \dots, 10$, các số Catalan.
:::

::: hint exr:bij-chung-feller
Thêm một chữ $U$ vào cuối từ, và đọc kết quả quanh một vòng tròn. $2n + 1$ phép xoay của vòng tròn đôi một khác nhau, vì tổng của nó là 1, và $n + 1$ phép xoay trong số đó kết thúc bằng $U$. Bỏ chữ $U$ đó cho $n + 1$ từ gồm $n$ chữ mỗi loại, một trong số đó là từ ban đầu. Chứng minh rằng $n + 1$ từ này có $0, 2, 4, \dots, 2n$ bước nằm dưới trục, mỗi số một từ. Khi đó mỗi lớp phép xoay chứa đúng một từ có $2j$ bước nằm dưới trục, và có $\binom{2n+1}{n}/(2n + 1) = C_n$ lớp. Kiểm tra khẳng định trên vòng tròn của $UDDU$ theo sau là $U$ trước khi chứng minh nó.
:::

::: solution exr:bij-imo2002
Gọi $c_h$ là số điểm xanh có thành phần thứ nhất $h$, và $r_k$ là số điểm xanh có thành phần thứ hai $k$, với $h, k = 0, \dots, n - 1$. Một tập loại 1 có $n$ thành phần thứ nhất khác nhau trong số $n$ giá trị, nên nó lấy đúng một điểm xanh từ mỗi cột, và có $c_0 c_1 \cdots c_{n-1}$ tập loại 1. Tương tự có $r_0 r_1 \cdots r_{n-1}$ tập loại 2. Ta chứng minh rằng các danh sách $c_0, \dots, c_{n-1}$ và $r_0, \dots, r_{n-1}$ giống nhau sai khác thứ tự, bằng quy nạp theo số điểm đỏ.

Khi không có điểm đỏ nào, $c_h = n - h$ và $r_k = n - k$, và cả hai danh sách đều là $n, n - 1, \dots, 1$. Ngược lại, chọn một điểm đỏ $(h, k)$ với $h + k$ lớn nhất có thể. Không có điểm đỏ nào nằm bên phải nó trong hàng của nó hoặc bên trên nó trong cột của nó, vì điểm đó sẽ có tổng lớn hơn. Vậy tô nó màu xanh cho một cách tô màu có cùng tính chất, với ít hơn một điểm đỏ. Trong cách tô màu đó, các điểm đỏ của cột $h$ là $(h, 0), \dots, (h, k - 1)$, và các điểm đỏ của hàng $k$ là $(0, k), \dots, (h - 1, k)$. Cột $h$ có $n - h$ điểm, nên $c_h = n - h - k$. Hàng $k$ có $n - k$ điểm, nên $r_k = n - k - h$. Theo quy nạp, hai danh sách giống nhau sai khác thứ tự. Tô lại $(h, k)$ màu đỏ làm $c_h$ và $r_k$ mỗi số giảm 1, từ cùng giá trị $n - h - k$, nên các danh sách vẫn giống nhau. Do đó hai tích bằng nhau [@imo2002].
:::

::: solution exr:bij-even-derangements
(a) Ở loại thứ nhất, $\sigma$ là $\tau$ cùng với chu trình $(j \, n)$, trong đó $\tau$ là một hoán vị không điểm bất động của $n - 2$ phần tử còn lại. Một chu trình độ dài 2 là lẻ, nên $\sigma$ và $\tau$ trái dấu. Ở loại thứ hai, $\sigma$ đến từ $\tau$ bằng cách chèn $n$ vào một chu trình, làm nó dài thêm một. Một chu trình độ dài $\ell$ có dấu $(-1)^{\ell - 1}$, nên một lần nữa $\sigma$ và $\tau$ trái dấu. Mỗi giá trị $j$ của $\sigma(n)$ cho hai song ánh, nên $d_n = -(n - 1)(d_{n-1} + d_{n-2})$. (b) Ta có $d_1 = 0$, và $d_2 = -(0 + 1) = -1$, vì hoán vị không điểm bất động duy nhất của $[2]$ là lẻ. Nếu $d_{n-1} = (-1)^{n-2}(n - 2)$ và $d_{n-2} = (-1)^{n-3}(n - 3)$ với $n \ge 3$, thì
$$ d_n = -(n - 1)(-1)^n \bigl( (n - 2) - (n - 3) \bigr) = (-1)^{n-1} (n - 1) . $$
(c) Ba tích của hai chu trình độ dài 2 là chẵn, và sáu chu trình độ dài 4 là lẻ, nên $d_4 = 3 - 6 = -3 = (-1)^3 \cdot 3$.
:::

::: solution exr:bij-imo1989-bonferroni
(a) Một hoán vị nằm trong đúng $t$ tập được đếm $t - \binom{t}{2}$ lần ở vế phải. Với $t = 0$ số này là 0. Với $t \ge 1$ nó nhiều nhất là 1, vì $1 - t + \binom{t}{2} = (t - 1)(t - 2)/2 \ge 0$. Một hoán vị trong hợp được đếm một lần ở vế trái, nên vế phải nhiều nhất bằng vế trái. (b) Dán $i$ và $i + n$ thành một khối, theo một trong 2 thứ tự, và sắp xếp khối với $2n - 2$ số còn lại: $\lvert A_i \rvert = 2 (2n - 1)!$. Tương tự $\lvert A_i \cap A_j \rvert = 4 (2n - 2)!$. Vậy số hoán vị có P ít nhất là
$$ 2n (2n - 1)! - \binom{n}{2} 4 (2n - 2)! = (2n - 2)! \bigl( 2n (2n - 1) - 2n (n - 1) \bigr) = 2n^2 (2n - 2)! . $$
Một nửa số hoán vị là $(2n)!/2 = n (2n - 1) (2n - 2)! = (2n^2 - n)(2n - 2)!$, nhỏ hơn.
:::

::: solution exr:bij-k-subsets-shift
(a) Cho $g$ cộng 1 theo môđun $n$ vào mọi phần tử của một tập $k$ phần tử. Khi đó $g$ là một song ánh của các tập này, và nó thay đổi tổng đi $k$ theo môđun $n$. Nếu $g^m(A) = A$ với $m \ge 1$, thì $mk \equiv 0$ theo môđun $n$, và vì $\gcd(k, n) = 1$, $n$ chia hết $m$. Vậy mỗi quỹ đạo có đúng $n$ tập, với các tổng $\sigma, \sigma + k, \dots, \sigma + (n - 1) k$. Chúng đôi một khác nhau theo môđun $n$, vì $k$ có nghịch đảo theo môđun $n$, nên chúng nhận mỗi số dư một lần. Có $\binom{n}{k}/n$ quỹ đạo, và mỗi quỹ đạo cho một tập ứng với mỗi số dư. (b) Sáu tập con 2 phần tử của $\{0, 1, 2, 3\}$ có các tổng $1, 2, 3, 3, 4, 5$, với các số dư $1, 2, 3, 3, 0, 1$ theo môđun 4. Các số dư 0 và 2 xuất hiện một lần, còn 1 và 3 xuất hiện hai lần. Ở đây $\gcd(2, 4) = 2$, và quỹ đạo của $\{0, 2\}$ chỉ có 2 tập.
:::

::: solution exr:bij-lamps-count
Với một dãy $s = (s_1, \dots, s_k)$ các đèn trong $[n]$, gọi $c_i$ là số lần đổi trạng thái đèn $i$. Tích $\prod_{i=1}^{n} \bigl( 1 - (-1)^{c_i} \bigr)$ bằng $2^n$ khi mọi $c_i$ lẻ, và bằng 0 trong các trường hợp còn lại. Vậy $2^n M$ là tổng của tích này trên mọi $n^k$ dãy. Khai triển tích: nó bằng $\sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \prod_{i \in J} (-1)^{c_i}$. Với một $J$ cố định, đặt $\varepsilon(i) = -1$ với $i \in J$ và $\varepsilon(i) = 1$ trong các trường hợp còn lại. Khi đó $\prod_{i \in J} (-1)^{c_i} = \varepsilon(s_1) \cdots \varepsilon(s_k)$, và tổng của biểu thức này trên mọi dãy là $\bigl( \sum_{i=1}^{n} \varepsilon(i) \bigr)^k = (n - 2 \lvert J \rvert)^k$. Nhóm các tập $J$ theo kích thước $j$ của chúng để được công thức. Với $n = 2$, $k = 4$ nó cho $\frac14 (16 - 0 + 16) = 8$, và với $n = 3$, $k = 5$ nó cho $\frac18 (243 - 3 - 3 + 243) = 60$.
:::

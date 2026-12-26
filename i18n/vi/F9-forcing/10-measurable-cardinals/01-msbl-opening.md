---
title: "Một độ đo trên mọi tập con"
source: content/F9-forcing/10-measurable-cardinals/01-msbl-opening.md
source_hash: "bee1eb79"
translator: agent
reviewed_by: ""
---

Độ đo Lebesgue gán một số cho nhiều tập số thực, nhưng không phải cho mọi tập số thực. Nếu muốn mọi tập con của $[0, 1]$ đều đo được, ta phải từ bỏ một tính chất của độ đo này. Người ta thường chọn từ bỏ tính bất biến đối với các phép tịnh tiến. Điều gì xảy ra nếu ta đi xa hơn và cho phép chọn cả tập nền một cách tùy ý? Stefan Banach đã đặt câu hỏi này, và Stanisław Ulam nghiên cứu nó trong một bài báo năm 1930 [@ulam1930].

## Câu hỏi của Ulam

Có hay không một tập $S$ với một hàm $m : \mathcal{P}(S) \to [0, 1]$ có ba tính chất sau?

1. Ta có $m(S) = 1$.
2. Ta có $m(\{s\}) = 0$ với mỗi điểm $s \in S$.
3. Ta có $m(\bigcup_n A_n) = \sum_n m(A_n)$ với mỗi dãy $(A_n)_{n \in \omega}$ các tập con đôi một rời nhau của $S$.

Tính chất 2 có mặt để loại trừ câu trả lời dễ dãi. Không có tính chất này, ta có thể chọn một điểm $a$ rồi đặt $m(A) = 1$ nếu $a \in A$, và $m(A) = 0$ nếu không. Tính chất 2 và tính chất 3 cùng cho thấy mỗi tập đếm được có độ đo $0$. Vậy $S$ phải không đếm được. Theo @thm:club-ulam, tập này không thể là $\omega_1$ nếu $m$ chỉ nhận các giá trị $0$ và $1$.

Có hai trường hợp. Ta gọi một tập $A$ là một *nguyên tử* của $m$ nếu $m(A) > 0$ và mỗi $B \subseteq A$ có $m(B) = 0$ hoặc $m(B) = m(A)$.

- *Có một nguyên tử* $A$. Khi đó $m'(B) = m(B \cap A) / m(A)$ lại là một hàm như vậy, và hàm này chỉ nhận các giá trị $0$ và $1$.
- *Không có nguyên tử nào.* Khi đó ta có thể cắt $S$ thành hai nửa có độ đo bằng nhau, rồi thành bốn phần tư, và cứ thế tiếp tục. Cách này cho một độ đo trên mọi tập con của $[0, 1]$, và độ đo này mở rộng độ đo Lebesgue. Vậy trong trường hợp này, chính $[0, 1]$ là một tập như trong câu hỏi của Ulam. @exr:msbl-real-valued chứng minh điều đó và nói điều đó có ý nghĩa gì đối với CH.

Chương này xét trường hợp thứ nhất. Một hàm $m$ chỉ có hai giá trị được xác định hoàn toàn khi ta biết họ $U = \{A \subseteq S : m(A) = 1\}$. Như trong Mục 9.7 của F3, ba tính chất của $m$ nói rằng $U$ là một [[set-ultrafilter|siêu lọc]] không chính trên $S$ đóng với các giao đếm được. Vậy câu hỏi của Ulam trở thành câu hỏi sau:

*Có hay không một tập mang một siêu lọc không chính đóng với các giao đếm được?*

## Tập vô hạn đầu tiên quá nhỏ

Trên $\omega$ có nhiều siêu lọc không chính (@thm:club-ultrafilter-exists). Không siêu lọc nào trong số đó đóng với các giao đếm được. Thật vậy, cho $U$ là một siêu lọc như vậy. Tập $A_n = \{k \in \omega : k > n\}$ có phần bù hữu hạn, nên tập này thuộc $U$ (@prop:club-finite-principal). Nhưng $\bigcap_n A_n = \emptyset$, và $\emptyset \notin U$.

Thất bại nhỏ này có một hệ quả mà về sau ta cần dùng theo chiều ngược lại. Cho $f_n : \omega \to \omega$ là hàm
$$ f_n(k) = \max(k - n, 0) . $$ {#eq:msbl-descending}
Với mọi $k > n$, ta có $f_{n + 1}(k) < f_n(k)$. Vậy $\{k : f_{n + 1}(k) < f_n(k)\} \in U$ với mỗi $n$.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | $\dots$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $f_0(k)$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | $\dots$ |
| $f_1(k)$ | 0 | 0 | 1 | 2 | 3 | 4 | 5 | $\dots$ |
| $f_2(k)$ | 0 | 0 | 0 | 1 | 2 | 3 | 4 | $\dots$ |
| $f_3(k)$ | 0 | 0 | 0 | 0 | 1 | 2 | 3 | $\dots$ |

Ta so sánh hai hàm theo giá trị của chúng trên một tập thuộc $U$. Khi đó $f_0 > f_1 > f_2 > \dots$ là một dãy hàm giảm vô hạn, mặc dù mỗi cột của bảng chỉ có thể giảm hữu hạn lần. Nói theo ngôn ngữ của siêu lũy thừa: siêu lũy thừa $(\omega, <)^\omega / U$ thỏa mãn đúng những câu mà $(\omega, <)$ thỏa mãn, nhưng thứ tự của nó không phải là một thứ tự tốt.

Bây giờ giả sử $U$ là một siêu lọc đóng với các giao đếm được trên một tập $S$ nào đó. Cho $f_0, f_1, \dots$ là các hàm từ $S$ vào các số thứ tự sao cho $B_n = \{s : f_{n + 1}(s) < f_n(s)\} \in U$ với mỗi $n$. Tập $\bigcap_n B_n$ thuộc $U$, nên tập này khác rỗng. Lấy một điểm $s$ của tập này. Khi đó $f_0(s) > f_1(s) > f_2(s) > \dots$ là một dãy số thứ tự giảm vô hạn, và điều này không thể xảy ra.

Vậy trên một tập như thế không có dãy hàm giảm vô hạn nào. Đối với ta, đây là tính chất chính, và ta sẽ dùng nó hai lần. Trong Mục 10.3, tính chất này cho một hàm nhỏ nhất. Trong Mục 10.4, tính chất này chỉ ra rằng siêu lũy thừa của vũ trụ bị chặn dưới tốt.

::: check chk:msbl-opening
1. Cho $m$ là một hàm có các tính chất từ 1 đến 3 trên $S$, và cho $f : S \to T$ là một ánh xạ sao cho $m(f^{-1}(\{t\})) = 0$ với mỗi $t \in T$. Tìm một hàm như vậy trên $T$.
2. Nếu $U$ là siêu lọc chính $\langle \{5\} \rangle$, thì lập luận cho $\omega$ không còn đúng ở chỗ nào? Những hàm nào trong @eq:msbl-descending bằng nhau trên một tập thuộc $U$ này?
3. Cho $U$ là một siêu lọc trên $S$ đóng với các giao đếm được, và cho $g : S \to \mathbb{N}$ là một hàm. Chỉ ra rằng $g$ là hàm hằng trên một tập thuộc $U$.
:::

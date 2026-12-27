---
title: "Hàm một chiều"
source: content/C9-cryptography/02-pseudorandomness/02-owfn-one-way.md
source_hash: "214ee19f"
translator: agent
reviewed_by: ""
---

Hãy nhân $1019$ với $1031$ bằng bút chì: việc này mất một phút và cho $1050589$. Bây giờ hãy tìm hai thừa số của $1050589$ với cùng cây bút chì đó. Với hai số nguyên tố ngẫu nhiên gồm 512 bit, việc thứ nhất tốn của máy tính khoảng $2^{18}$ phép toán bit. Chưa ai công khai làm được việc thứ hai. Nhiều bài toán có dạng này. Ta đặt tên cho dạng đó, với một kẻ tấn công và một phân phối trên các đầu vào.

::: definition def:owfn-one-way (Hàm một chiều)
Cho $f : \{0, 1\}^* \to \{0, 1\}^*$ được tính bởi một thuật toán tất định chạy trong thời gian đa thức. Trò chơi nghịch đảo diễn ra như sau. $\mathcal{C}$ rút $x \leftarrow \{0, 1\}^\lambda$ và gửi $1^\lambda$ và $y = f(x)$. Kẻ tấn công $\mathcal{A}$ biết $f$, thấy $1^\lambda$ và $y$, và gửi lại một xâu $x'$. Nó thắng nếu $f(x') = y$. Hàm $f$ là một **hàm một chiều** nếu
$$ \Pr[\mathcal{A} \text{ thắng}] = \Pr[f(\mathcal{A}(1^\lambda, f(x))) = f(x)] $$ {#eq:owfn-one-way}
không đáng kể với mỗi kẻ tấn công hiệu quả $\mathcal{A}$.

Một họ hàm được định nghĩa theo cùng cách. Một thuật toán hiệu quả $\mathrm{Gen}(1^\lambda)$ rút một chỉ số $i$, và một thuật toán thứ hai rút $x$ từ miền $D_i$. $\mathcal{A}$ thấy $1^\lambda$, $i$ và $f_i(x)$, và thắng với bất kỳ $x' \in D_i$ nào có $f_i(x') = f_i(x)$.
:::

Ba điểm của định nghĩa này là quan trọng. Đầu vào là ngẫu nhiên, nên hàm khó nghịch đảo trung bình, chứ không chỉ với một số đầu vào. Kẻ tấn công được phép tìm bất kỳ nghịch ảnh nào, nên một hàm hằng không phải là hàm một chiều, dù không ai tìm được *chính* đầu vào. Và người thách đấu rút đầu vào cùng với lời giải $x$ của nó. Cuối @sec:secd-link-d12 đã đòi hỏi các tính chất này.

Một họ cho một hàm duy nhất: lấy các bit ngẫu nhiên của hai thuật toán làm đầu vào, và cho đầu ra là $(i, f_i(x))$. Ai tìm được các bit như vậy cho một đầu ra đã cho thì cũng tìm được một nghịch ảnh $x'$. Vì vậy ta phát biểu các kết quả cho một hàm và dùng chúng cho các họ.

::: definition def:owfn-one-way-permutation (Hoán vị một chiều)
Một **hoán vị một chiều** là một hàm một chiều $f$ ánh xạ $\{0, 1\}^\lambda$ song ánh lên chính nó với mỗi $\lambda$. Một họ một chiều cũng có tên này nếu mỗi $f_i$ là một song ánh từ $D_i$ lên chính nó và $x$ phân phối đều trên $D_i$.
:::

Với một hoán vị một chiều, nghịch ảnh là duy nhất, và $f(x)$ phân phối đều khi $x$ phân phối đều. Hai sự kiện này làm cho các chứng minh của @sec:owfn-generators ngắn gọn. Các ứng viên đang được dùng đều đến từ lý thuyết số.

| Hàm | Chiều dễ | Chiều khó | Hoán vị |
| --- | --- | --- | --- |
| $(p, q) \mapsto pq$ với các số nguyên tố ngẫu nhiên gồm $\lambda$ bit | một phép nhân | phân tích ra thừa số | không |
| $x \mapsto x^2 \bmod N$ với $N = pq$ | một phép nhân | căn bậc hai modulo $N$ | có, trên các bình phương |
| $x \mapsto g^x \bmod p$ với một căn nguyên thủy $g$ | @alg:zn-power-mod | chỉ số của @def:ord-index | có, trên $\{1, \ldots, p - 1\}$ |

Dòng cuối là một hoán vị vì $g^x$ nhận mỗi giá trị trong $\{1, \ldots, p - 1\}$ đúng một lần với $1 \le x \le p - 1$ (@thm:ord-primitive-p). Dòng thứ hai cần một điều kiện trên các số nguyên tố.

::: proposition prop:owfn-squares (Phép bình phương hoán vị các bình phương)
Cho $N = pq$ với các số nguyên tố khác nhau $p \equiv q \equiv 3 \pmod 4$, và cho $Q_N$ là tập các bình phương của các phần tử khả nghịch modulo $N$. Mỗi phần tử của $Q_N$ có đúng bốn căn bậc hai modulo $N$, và đúng một trong số đó nằm trong $Q_N$. Vậy $x \mapsto x^2$ là một song ánh từ $Q_N$ lên chính nó.
:::

::: proof
Cho $d \in Q_N$. Theo @prop:qres-mod-n-count, nó có bốn căn. Modulo $p$ và $q$, các căn này là các cặp $(\pm a, \pm b)$, với cả bốn cách chọn dấu. Theo tiêu chuẩn Euler, $-1$ không phải là một bình phương modulo $p$, vì $(p - 1)/2$ là số lẻ. Vậy đúng một trong hai số $a$ và $-a$ là một bình phương modulo $p$, và tương tự, đúng một trong hai số $b$ và $-b$ là một bình phương modulo $q$. Theo định lý phần dư Trung Hoa, một phần tử khả nghịch là một bình phương modulo $N$ đúng khi nó là một bình phương modulo $p$ và modulo $q$. Vậy một căn trong bốn căn nằm trong $Q_N$. Khi đó ánh xạ là toàn ánh và đơn ánh.
:::

Khoảng cách giữa hai chiều lớn đến đâu? @fig:owfn-one-way so sánh chúng cho phép bình phương. Cách tốt nhất đã biết để tìm căn bậc hai modulo $N$ là phân tích $N$ ra thừa số, và Chương 5 chỉ ra rằng đây không phải là ngẫu nhiên: các căn cho các thừa số. Đường cong ở trên là một ước lượng cho phương pháp sàng trường số và không phải là một định lý [@katzlindell2020, Chương 10].

::: figure fig:owfn-one-way {fig=c9-owfn-one-way width=0.86}
Lôgarit cơ số 2 của số bước theo số bit $n$ của $N$. Đường cong ở dưới là $2n^2$, một phép nhân và một phép rút gọn theo cách làm ở trường phổ thông. Đường cong ở trên là chi phí kinh nghiệm $\exp\bigl((64/9)^{1/3} (\ln N)^{1/3} (\ln \ln N)^{2/3}\bigr)$ của việc phân tích ra thừa số, bỏ đi thừa số bậc thấp hơn.
:::

Từ 1024 bit lên 2048 bit, chiều dễ tốn gấp 4 lần. Chiều khó đi từ khoảng $2^{87}$ lên khoảng $2^{117}$ bước. Người dùng chọn $n$ sao cho một phía rẻ và phía kia nằm ngoài tầm với.

Chưa có ứng viên nào được chứng minh là một chiều, và đây là lý do. Cho $y$ và một xâu $u$, có $x \in \{0, 1\}^\lambda$ nào bắt đầu bằng $u$ và thỏa mãn $f(x) = y$ không? Câu hỏi này thuộc NP, với $x$ làm chứng chỉ. Nếu $\mathrm{P} = \mathrm{NP}$, một kẻ tấn công trả lời nó trong thời gian đa thức và tìm một nghịch ảnh từng bit một, với $\lambda$ câu hỏi. Vậy nếu $\mathrm{P} = \mathrm{NP}$ thì không có hàm một chiều nào. Chiều ngược lại vẫn còn bỏ ngỏ: $\mathrm{P} \ne \mathrm{NP}$ nói về trường hợp xấu nhất, còn hàm một chiều cần độ khó trung bình.

Định nghĩa đòi rằng mọi kẻ tấn công hiệu quả gần như luôn thất bại. Một đòi hỏi yếu hơn thường dễ tin hơn. Lấy tích của hai số ngẫu nhiên gồm $\lambda$ bit, không nhất thiết là số nguyên tố. Nhiều tích như vậy dễ phân tích ra thừa số. Nhưng cả hai số đều là số nguyên tố với xác suất cỡ $1/\lambda^2$, nên nếu tích của các số nguyên tố là khó, mỗi kẻ tấn công thất bại với xác suất ít nhất là khoảng con số này. Việc lặp lại biến điều này thành độ mạnh đầy đủ.

::: proposition prop:owfn-weak-strong (Hàm một chiều yếu cho hàm một chiều mạnh)
Cho $f$ được tính bởi một thuật toán tất định chạy trong thời gian đa thức, và cho $p$ là một đa thức nhận giá trị nguyên dương. Giả sử với mỗi $\mathcal{A}$ hiệu quả, xác suất @eq:owfn-one-way không quá $1 - 1/p(\lambda)$ với mọi $\lambda$ đủ lớn. Đặt $t = \lambda\, p(\lambda)$. Khi đó
$$ g(x_1, \ldots, x_t) = (f(x_1), \ldots, f(x_t)), \qquad x_i \in \{0, 1\}^\lambda \text{ độc lập}, $$
là một hàm một chiều.
:::

Ta không dùng kết quả này ở đâu cả, và văn bản phát biểu nó mà không chứng minh. Một kẻ tấn công chống lại $g$ không nhất thiết xử lý $t$ phần một cách độc lập, nên cận $(1 - 1/p)^t$ không suy ra ngay được. @exr:owfn-weak-strong yêu cầu chứng minh đầy đủ và có một gợi ý, và [@goldreich2001, Mục 2.3] cũng có chứng minh này.

::: pitfall pit:owfn-hides (Một chiều không có nghĩa là đầu vào bị che giấu)
Một hàm một chiều có thể để lộ một phần lớn đầu vào của nó. Nếu $h$ là một chiều, thì $f(x_1, x_2) = (x_1, h(x_2))$, với hai nửa có cùng độ dài, là một chiều, và nó in ra một nửa đầu vào. Vì vậy mã hóa $x$ thành $f(x)$ là không an toàn. Mục tiếp theo tìm một bit được che giấu.
:::

::: check chk:owfn-one-way
1. Hàm $f(x) = 0^{\lvert x \rvert}$, xâu toàn số 0 có độ dài bằng độ dài của $x$, có phải là một chiều không?
2. Hãy tìm bốn căn bậc hai của $4$ modulo $77 = 7 \cdot 11$, và căn nào trong số đó tự nó là một bình phương.
3. Một kẻ tấn công nghịch đảo $f$ với xác suất $2^{-20}$ với mỗi $\lambda$. Hàm $f$ có phải là một chiều không?
:::

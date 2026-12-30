---
title: Aryabhata và kuttaka
source: content/F12-history-of-mathematics/05-china-and-india/06-cnin-kuttaka.md
source_hash: "a1514892"
translator: agent
reviewed_by: ""
---

*Aryabhatiya* là một cuốn sách viết bằng các khổ thơ về thiên văn học. Ta đọc nó trong bản dịch của Clark, trong đó phần thứ hai, gồm 33 khổ thơ, “bàn về toán học” [@clark1930, p. xi]. Trong phần thứ ba, tác giả cho biết tuổi của mình (p. 54):

> “Khi ba yugapāda và sáu mươi lần sáu mươi năm đã trôi qua (từ đầu yuga) thì hai mươi ba năm của đời tôi đã qua.”

Clark đếm các năm từ đầu Kaliyuga và đi tới năm 499. Theo lời ông, “Lấy năm này làm niên đại soạn thảo của chuyên luận là điều tự nhiên” (p. 55).

## Một giá trị của hình tròn

Khổ thơ 10 của phần toán học cho một tỉ số (p. 28):

> “Cộng 4 vào 100, nhân với 8, và cộng 62000. Kết quả xấp xỉ là chu vi của một hình tròn có đường kính là 20000.”

Quy tắc cho $62832/20000 = 3.1416$. Khoảng cách của nó tới $\pi$ là $7.35 \cdot 10^{-6}$, và điều này đặt nó giữa $157/50$ của Liu Hui và $355/113$ của Zu trong @fig:cnin-pi-values. Từ “xấp xỉ” có trong bản dịch, và văn bản không nói giá trị này đã được tìm ra như thế nào.

## Quy tắc của các khổ thơ 32 và 33

Clark gọi quy tắc của các khổ thơ 32 và 33 là “phương pháp Ấn Độ nổi tiếng (kuttaka)”. Ông tìm thấy cùng các thuật ngữ ở Brahmagupta, XVIII, 3-5, và để ngỏ câu hỏi quy tắc nào có trước (p. xiv). Quy tắc **kuttaka** giải $ax - by = c$ trong các số nguyên. Nó chia $b$ cho $a$, rồi chia mỗi số chia cho số dư của nó (*phép chia qua lại*), và từ các thương dựng một cột, gọi là *xích*. Quá trình này “chỉ được trình bày sơ lược” (p. 42), và các khổ thơ kết thúc bằng mục đích của nó (p. 43):

> “Kết quả là số sẽ thỏa mãn cả hai số chia và cả hai agra.”

Một *agra* là một số dư, nên bài toán đòi một số có các số dư cho trước khi chia cho hai số chia. Mỗi điều kiện là một phương trình $ax - by = c$, và định lý bàn về phương trình này. Số dư cuối được nhân với một “số giả định” (*mati*) (p. 42), và $c$ được lấy “cộng hoặc trừ” (p. 45).

::: theorem thm:cnin-kuttaka (Kuttaka) {lean="none: a downward induction on the chain with one identity at each step, written out in full here"}
Cho $a, b \ge 1$ và $c$ là các số nguyên, và cho $g = \gcd(a, b)$. Đặt $r_{-1} = b$ và $r_0 = a$, và chia
$$ r_{i-1} = q_{i+1} r_i + r_{i+1}, \qquad 0 \le r_{i+1} < r_i, \qquad i = 0, 1, \dots, k-1, $$ {#eq:cnin-reciprocal}
trong đó $k \ge 1$ và $r_k \ge 1$.

1. Giả sử các số nguyên $t$ và $s$ thỏa mãn $r_k t - r_{k-1} s = (-1)^k c$. Đặt $u_k = t$, $u_{k+1} = s$, và $u_i = q_{i+1} u_{i+1} + u_{i+2}$ với $i = k-1, \dots, 0$. Khi đó $a u_0 - b u_1 = c$.
2. Các số $t$ và $s$ như vậy tồn tại khi và chỉ khi $g$ chia hết $c$.
3. Nếu $g$ chia hết $c$, các nghiệm của $ax - by = c$ là $x = u_0 + nb/g$, $y = u_1 + na/g$ với các số nguyên $n$.
:::

::: proof
Với 1, ta chứng minh $r_i u_i - r_{i-1} u_{i+1} = (-1)^i c$ bằng quy nạp đi xuống từ $i = k$, nơi đẳng thức này là giả thiết. Nếu nó đúng với $i + 1$, thì theo @eq:cnin-reciprocal
$$ \begin{aligned} r_i u_i - r_{i-1} u_{i+1} &= r_i (q_{i+1} u_{i+1} + u_{i+2}) - (q_{i+1} r_i + r_{i+1}) u_{i+1} \\ &= -(r_{i+1} u_{i+1} - r_i u_{i+2}), \end{aligned} $$
và biểu thức này là $(-1)^i c$. Tại $i = 0$ đẳng thức thành $a u_0 - b u_1 = c$.

Với 2, mỗi bước của @eq:cnin-reciprocal giữ nguyên các ước chung của cặp số, nên $\gcd(r_{k-1}, r_k) = g$. Theo @prop:div-linear-solvable, $r_k t - r_{k-1} s = \pm c$ có nghiệm khi và chỉ khi $g$ chia hết $c$.

Với 3, cho $(x, y)$ là một nghiệm. Khi đó $a(x - u_0) = b(y - u_1)$, nên $(a/g)(x - u_0) = (b/g)(y - u_1)$. Vì $a/g$ và $b/g$ nguyên tố cùng nhau, $b/g$ chia hết $x - u_0$ (@lem:div-coprime-divides). Viết $x - u_0 = nb/g$, và khi đó $y - u_1 = na/g$. Mỗi cặp như vậy là một nghiệm, vì $a \cdot nb/g = b \cdot na/g$.
:::

Xích dùng các thương từ cuối lên đầu, như phép thế ngược của thuật toán Euclid mở rộng (@alg:extended-euclid, @thm:bezout). Dấu $(-1)^k$ là “cộng hoặc trừ” của văn bản.

::: example ex:cnin-paramesvara (Ví dụ của Paramesvara)
Clark lấy ví dụ này từ nhà chú giải Paramesvara (pp. 44-47): tìm $x$ với $8x - 29y = 4$ và $17x - 45z = 7$.

*Phương trình thứ nhất.* Chia 29 cho 8 cho các thương 3, 1, 1, 1 và dừng ở số dư 1, với số chia 2. Số giả định là 6, vì $(6 - 4)/2 = 1$ (p. 45). Vậy $k = 4$, $t = 6$ và $s = 1$. @fig:cnin-kuttaka cho thấy xích. Số đỉnh 73 của nó cho số dư 15 khi chia cho 29, và $8 \cdot 15 - 29 \cdot 4 = 4$.

*Phương trình thứ hai.* Ở đây lấy 3 vì $(3 + 7)/5 = 2$ (p. 45). Vì $1 \cdot 3 - 5 \cdot 2 = -7$, xích giải $17x - 45z = -7$ với số đỉnh 34, và Paramesvara lấy $45 - 34 = 11$ (p. 46).

*Cả hai cùng nhau.* Bây giờ $x = 15 + 29w$ phải cho số dư 11 khi chia cho 45, nên $29w - 45v = -4$. Xích cho $w = 34$ và $x = 1001$, “số nhỏ nhất sẽ thỏa mãn cả hai phương trình” (p. 47). Các nghiệm còn lại khác 1001 một bội của $29 \cdot 45 = 1305$.
:::

::: figure fig:cnin-kuttaka {fig=f12-cnin-kuttaka width=0.8}
Phương trình thứ nhất của ví dụ của Paramesvara, $8x - 29y = 4$. Bên trái: phép chia qua lại và số giả định 6. Bên phải: xích, được dựng từ dưới lên theo quy tắc của @thm:cnin-kuttaka. Số đỉnh 73 cho số dư 15.
:::

*Phát biểu lại mất đi những gì.* Định lý cố định chỗ phép chia dừng và dấu cần dùng, nhưng các câu thơ thì không. Clark hỏi: “Có nhất thiết phải tiếp tục tới chỗ số dư cuối là 1 không? Số các thương lấy để làm xích có nhất thiết phải là số chẵn không?” (p. 47). Ông cũng ghi rằng, nói chặt chẽ, quy tắc chỉ bao gồm quá trình thứ ba, và coi phương trình đơn là điều đã biết (p. 47). Từ *matigunam* khó đọc, và Clark bác bỏ một cách dịch của nó (pp. 43-44). Vậy định lý là một cách đọc các khổ thơ, cách đọc theo Paramesvara và Brahmagupta.

::: check chk:cnin-kuttaka

1. Chạy kuttaka trên $8x - 29y = 4$ với số giả định 2 thay cho 6. $s$ là bao nhiêu, và số đỉnh của xích là bao nhiêu?
2. Kiểm tra rằng $8 \cdot 1001$ chia cho 29 có số dư 4, và $17 \cdot 1001$ chia cho 45 có số dư 7.
3. Vì sao định lý cần $(-1)^k$, và phương trình thứ hai của @ex:cnin-paramesvara xử lý điều đó như thế nào?

:::

---
title: "Cam kết một đa thức"
source: content/C9-cryptography/09-zero-knowledge/08-zkpf-kzg.md
source_hash: "1de05112"
translator: agent
reviewed_by: ""
---

Mục 9.7 kiểm tra một đồng nhất thức giữa các đa thức tại một điểm ngẫu nhiên. Một bên kiểm chứng muốn dùng ý tưởng này cần các giá trị của các đa thức tại điểm đó, và một bảo đảm rằng bên chứng minh đã chọn các đa thức trước khi có điểm. Một cam kết cho một đa thức đem lại cả hai điều này. Kate, Zaverucha và Goldberg [@kate2010] tìm ra một cam kết như vậy, với một phần tử nhóm cho cam kết và một phần tử nhóm cho mỗi giá trị được mở, dù bậc là bao nhiêu.

## Cặp ghép

Lược đồ cần thêm một công cụ. Cho $\mathbb{G}$ và $\mathbb{G}_T$ là các nhóm có cấp nguyên tố $n$, với $\mathbb{G}$ được viết theo lối cộng và sinh bởi $P$. Một cặp ghép là một ánh xạ $\hat{e} : \mathbb{G} \times \mathbb{G} \to \mathbb{G}_T$ với
$$ \hat{e}(aP, bP) = \hat{e}(P, P)^{ab} \quad \text{với mọi } a, b \in \mathbb{Z}/n\mathbb{Z}, \qquad \hat{e}(P, P) \ne 1 . $$ {#eq:zkpf-pairing}
Vậy $\hat{e}(P, P)$ sinh ra $\mathbb{G}_T$, và từ $\hat{e}(A, B) = \hat{e}(A', B')$ với $A = aP$, $B = bP$, $A' = a'P$, $B' = b'P$, ta có $ab = a'b'$ modulo $n$. Một cặp ghép cho phép ta kiểm tra một tích của hai số mũ bị che giấu. Chương 7 cho cặp ghép đồ chơi của chương này (@prop:eccp-modified-pairing). Cặp ghép này làm việc trên nhóm cấp $n = 17$ sinh bởi $P = (568, 136)$ trên đường cong $y^2 = x^3 + x$ trên $\mathbb{F}_{1019}$, và nhận giá trị trong các căn bậc 17 của 1 trong $\mathbb{F}_{1019^2}$.

## Lược đồ của Kate, Zaverucha và Goldberg

Cố định một cận bậc $d$. Một **cam kết đa thức** cho phép một bên chứng minh cam kết một đa thức $f \in (\mathbb{Z}/n\mathbb{Z})[X]$ có bậc không vượt quá $d$, và sau đó mở giá trị $f(z)$ tại một điểm $z$ do bên kiểm chứng chọn, kèm một chứng minh.

1. Thiết lập: rút một bí mật $s \in \mathbb{Z}/n\mathbb{Z}$ có phân phối đều, công bố danh sách $(P, sP, s^2 P, \dots, s^d P)$, và hủy $s$.
2. Cam kết: với $f = \sum_{i=0}^{d} f_i X^i$, tính $C = \sum_{i} f_i \, (s^i P) = f(s) P$ từ danh sách.
3. Mở tại $z$: đặt $y = f(z)$. Khi đó $z$ là một nghiệm của $f - y$, nên phép chia cho $X - z$ không có dư, và $f - y = (X - z)\, q$ với một đa thức $q$ có bậc nhỏ hơn $d$. Chứng minh là $\pi = q(s) P$, được tính từ danh sách.
4. Kiểm tra: chấp nhận $(z, y, \pi)$ nếu
$$ \hat{e}(C - yP, \, P) = \hat{e}(\pi, \, sP - zP) . $$ {#eq:zkpf-kzg}

Một giá trị mở trung thực qua được: theo @eq:zkpf-pairing, cả hai vế bằng $\hat{e}(P, P)^{q(s)(s - z)}$, vì $f(s) - y = (s - z) q(s)$. Cam kết và chứng minh mỗi thứ là một phần tử nhóm, với mọi $d$. Phép kiểm tra tốn hai cặp ghép.

Sự an toàn dựa trên một giả thiết của Boneh và Boyen [@bonehboyen2008]. Giả thiết Diffie-Hellman mạnh bậc $d$ nói rằng: với mọi thuật toán hiệu quả nhận danh sách $(P, sP, \dots, s^d P)$ với một $s$ có phân phối đều, xác suất để thuật toán xuất ra một cặp $(c, \frac{1}{s + c} P)$ với $c \ne -s$ là không đáng kể. Giống như các giả thiết khác của tập sách này, giả thiết này chưa được chứng minh.

::: proposition prop:zkpf-kzg (Tính ràng buộc của cam kết đa thức)
Giả sử $\mathcal{A}$ nhận danh sách của bước thiết lập và xuất ra $C$, một điểm $z$ và hai giá trị mở $(y, \pi)$ và $(y', \pi')$ với $y \ne y'$, cả hai đều qua được @eq:zkpf-kzg. Giả sử thuật toán này thành công với xác suất $\varepsilon$. Khi đó có một thuật toán chạy trong thời gian của $\mathcal{A}$ cộng thêm $O(\log n)$ phép toán nhóm và, với xác suất $\varepsilon$, xuất ra một cặp $(c, \frac{1}{s + c} P)$ trong đó $c \ne -s$.
:::

::: proof
Thuật toán $\mathcal{B}$ nhận danh sách và chạy $\mathcal{A}$ trên danh sách đó. Giả sử $\mathcal{A}$ thành công. Nếu $zP = sP$ thì $\mathcal{B}$ biết $s = z$, và nó xuất ra $(1 - z, P)$; thật vậy, $s + (1 - z) = 1$. Trái lại, $s - z \ne 0$. Viết $\pi = uP$ và $\pi' = u'P$. Theo @eq:zkpf-pairing, hai phép kiểm tra cho
$$ t - y = u (s - z) , \qquad t - y' = u' (s - z) \qquad \text{modulo } n , $$
trong đó $C = tP$. Trừ hai đẳng thức: $y' - y = (u - u')(s - z)$. Vậy $\frac{1}{s - z} P = (y' - y)^{-1} (\pi - \pi')$, và $\mathcal{B}$ xuất ra $(-z, (y' - y)^{-1}(\pi - \pi'))$. Ở đây $-z \ne -s$. Ngoài lần chạy $\mathcal{A}$, cả hai trường hợp đều tốn một số cố định phép nhân điểm với số, tức là $O(\log n)$ phép toán nhóm.
:::

Cam kết cũng ràng buộc chính đa thức. Giả sử $C$ được mở thành $f$ và thành $f' \ne f$, cả hai có bậc không vượt quá $d < n$. Theo @prop:idom-roots, $f - f'$ có nhiều nhất là $d$ nghiệm, nên có một $z$ với $f(z) \ne f'(z)$. Các giá trị mở trung thực của $f$ và $f'$ tại $z$ đều qua được, và @prop:zkpf-kzg áp dụng được.

Bí mật $s$ phải bị hủy. Ai biết bí mật này thì mở được $C = f(s)P$ tại $z \ne s$ thành bất kỳ giá trị $y'$ nào, với chứng minh $\pi' = \frac{f(s) - y'}{s - z} P$. Cam kết cũng không che giấu $f$: cam kết là một hàm cố định của $f$, nên một phép đoán $f$ có thể được kiểm tra. Bài báo [@kate2010] thêm một phần tử sinh thứ hai, như trong cam kết Pedersen, và khi đó cam kết che giấu $f$ một cách hoàn hảo.

::: example ex:zkpf-kzg (Một cam kết trong nhóm cấp 17)
Lấy $n = 17$, $P = (568, 136)$, $d = 2$ và bí mật $s = 6$. Danh sách là $(P, 6P, 36P) = ((568, 136), (824, 862), (48, 155))$, vì $36 \equiv 2 \pmod{17}$. Cam kết $f = X^2 + 3X + 2$: $C = 2P + 3 \cdot (6P) + (36P) = f(6)P = 56P = 5P = (969, 555)$.

Mở tại $z = 4$. Khi đó $y = f(4) = 30 \equiv 13$, và $f - 13 = X^2 + 3X - 11 = (X - 4)(X + 7)$ modulo 17. Vậy $q = X + 7$ và $\pi = q(6)P = 13P = (493, 398)$. Trong phép kiểm tra, $C - yP = (5 - 13)P = 9P$ và $sP - zP = 2P = (48, 155)$. Vế trái là $\hat{e}(P, P)^{9}$, và vế phải là $\hat{e}(P, P)^{13 \cdot 2} = \hat{e}(P, P)^{9}$, vì $26 \equiv 9 \pmod{17}$. Một chương trình đã tính các điểm bằng luật nhóm của đường cong, và nhân tiện đã kiểm tra $11P = (824, 157)$ của Chương 7.
:::

## Chứng minh ngắn cho các phép tính

Bây giờ các phần khớp lại với nhau. Giả sử một bên chứng minh khẳng định một đồng nhất thức giữa các đa thức, chẳng hạn $f g = h$ với các đa thức có bậc không vượt quá $d$. Bên chứng minh cam kết $f$, $g$ và $h$. Bên kiểm chứng chọn một $z$ có phân phối đều, hoặc lấy $z$ là một giá trị băm của các cam kết theo Mục 9.6. Bên chứng minh mở ba giá trị tại $z$, và bên kiểm chứng kiểm tra $f(z) g(z) = h(z)$. Nếu $fg \ne h$ thì đa thức $fg - h$ khác $0$ và có bậc không vượt quá $2d$, nên theo @lem:zkpf-schwartz-zippel, đa thức này bằng 0 tại $z$ với xác suất không vượt quá $2d/n$. Tính ràng buộc của @prop:zkpf-kzg ngăn bên chứng minh đổi các giá trị sau khi thấy $z$. Đây chưa phải là một chứng minh đầy đủ. Lập luận còn cần rằng bên chứng minh biết các đa thức có bậc không vượt quá $d$ đứng sau các cam kết của nó, và @prop:zkpf-kzg không chỉ ra điều này. Lập luận cần một giả thiết mạnh hơn. Một khung như vậy là mô hình nhóm đại số của Fuchsbauer, Kiltz và Loss [@fuchsbauerkiltzloss2018]. Trong mô hình đó, mỗi phần tử nhóm mà kẻ tấn công xuất ra đi kèm một cách viết nó từ các phần tử mà kẻ tấn công đã nhận, nên $C$ đi kèm các hệ số của một đa thức.

Một phép tính có kích thước cố định có thể được viết dưới dạng này. Các bước của phép tính trở thành một danh sách các đồng nhất thức đa thức trên các giá trị mà phép tính đi qua. Khi đó chứng minh có vài phần tử nhóm, và phép kiểm tra tốn vài cặp ghép, ít công sức hơn nhiều so với chính phép tính. Các chứng minh loại này được gọi là các lập luận cô đọng. Chúng là lập luận chứ không phải chứng minh, vì tính đúng đắn của chúng chỉ đúng đối với các bên chứng minh hiệu quả và dưới một giả thiết. Với một bước che, như với Bulletproofs ở Mục 9.7, chúng cũng không tiết lộ tri thức.

::: check chk:zkpf-kzg
1. Trong @ex:zkpf-kzg, hãy mở $f$ tại $z = 1$. Nêu $y$, đa thức $q$, số mũ của $\pi$, và hai số mũ trong @eq:zkpf-kzg.
2. Hãy chỉ ra cách một bên chứng minh biết $s = 6$ mở cam kết $C = 5P$ của @ex:zkpf-kzg tại $z = 4$ thành giá trị $y' = 0$.
3. Một đa thức bậc 1000 được cam kết. Cam kết và một giá trị mở chiếm bao nhiêu phần tử nhóm, và chính đa thức sẽ chiếm bao nhiêu số modulo $n$?
:::

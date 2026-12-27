---
title: "Ba bài toán"
source: content/C9-cryptography/06-discrete-logarithms/02-dlgc-assumptions.md
source_hash: "5b90c3f1"
translator: agent
reviewed_by: ""
---

Một kẻ nghe lén cuộc trao đổi của @sec:dlgc-opening thấy $g$, $g^a$ và $g^b$, và muốn có giá trị chung $g^{ab}$. Có ba cách phát biểu yêu cầu rằng kẻ nghe lén không làm được điều gì. Kẻ nghe lén không được tìm ra $a$. Kẻ nghe lén không được tìm ra $g^{ab}$. Và, đòi hỏi mạnh nhất, kẻ nghe lén thậm chí không được phân biệt $g^{ab}$ với một phần tử ngẫu nhiên. Mục này phát biểu ba bài toán, sắp thứ tự ba bài toán này, và chỉ ra một nhóm trong đó bài toán thứ ba dễ.

Để nói về các kẻ tấn công hiệu quả, ta cần một họ các nhóm. Một thuật toán sinh nhóm là một thuật toán hiệu quả $\mathrm{Gen}$, nhận đầu vào $1^\lambda$ và trả về một bộ mô tả của một nhóm cyclic $\mathbb{G}$, cấp $q$ của nhóm và một phần tử sinh $g$. Ở đây $q$ là một số nguyên tố $\lambda$ bit, và các phép nhân, phép lấy nghịch đảo và phép kiểm tra bằng nhau trong $\mathbb{G}$ tốn thời gian đa thức theo $\lambda$. Các bình phương modulo một số nguyên tố an toàn $p = 2q + 1$ tạo thành một họ như vậy, nếu với mỗi kích thước đều có số nguyên tố an toàn và tìm được nhanh các số này. Chưa ai chứng minh rằng có vô hạn số nguyên tố an toàn, dù trong thực tế một phép tìm kiếm tìm ra các số nguyên tố an toàn nhanh chóng. Các nhóm điểm của T4 cũng là một họ như vậy khi số điểm là số nguyên tố. Vì $q$ nguyên tố, mọi phần tử khác $1$ đều sinh ra $\mathbb{G}$ (@cor:cos-prime-order), và ánh xạ $a \mapsto g^a$ là một song ánh từ $\mathbb{Z}/q\mathbb{Z}$ lên $\mathbb{G}$. Vậy một số mũ phân phối đều cho một phần tử phân phối đều.

Bài toán thứ nhất là [[discrete-logarithm|bài toán lôgarit rời rạc]] của T1 và T4 (@def:ord-index, @def:eccr-dlp). Trong bài toán này, một thuật toán $\mathcal{A}$ nhận $(\mathbb{G}, q, g, h)$, trong đó $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}(1^\lambda)$ và $h \leftarrow \mathbb{G}$, và $\mathcal{A}$ phải tìm $a \in \mathbb{Z}/q\mathbb{Z}$ với $g^a = h$. Đây là một trò chơi trong đó $\mathcal{A}$ phải tìm một xâu, nên theo @def:secd-advantage, lợi thế $\mathrm{Adv}_{\mathrm{DL}}(\mathcal{A})$ của $\mathcal{A}$ là xác suất để câu trả lời của $\mathcal{A}$ đúng, lấy trên các lựa chọn ngẫu nhiên của $\mathrm{Gen}$, của $h$ và của $\mathcal{A}$. Giả thiết lôgarit rời rạc cho $\mathrm{Gen}$ nói rằng mọi $\mathcal{A}$ hiệu quả đều có lợi thế không đáng kể. Vì ánh xạ $a \mapsto g^a$ là một song ánh, ta cũng có thể rút một $a$ phân phối đều và đưa ra $h = g^a$.

::: definition def:dlgc-cdh (Bài toán Diffie-Hellman tính toán)
Cho $\mathrm{Gen}$ là một thuật toán sinh nhóm. Trong **bài toán Diffie-Hellman tính toán**, một thuật toán $\mathcal{A}$ nhận $(\mathbb{G}, q, g, g^a, g^b)$, trong đó $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}(1^\lambda)$ và $a, b \leftarrow \mathbb{Z}/q\mathbb{Z}$ độc lập, và $\mathcal{A}$ phải tìm $g^{ab}$. Lợi thế của $\mathcal{A}$ là xác suất để câu trả lời của $\mathcal{A}$ đúng, lấy trên các lựa chọn ngẫu nhiên của $\mathrm{Gen}$, của $a$ và $b$ và của $\mathcal{A}$:
$$ \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{A}) = \Pr[\mathcal{A}(\mathbb{G}, q, g, g^a, g^b) = g^{ab}] . $$ {#eq:dlgc-cdh}
Giả thiết Diffie-Hellman tính toán cho $\mathrm{Gen}$ nói rằng mọi $\mathcal{A}$ hiệu quả đều có lợi thế không đáng kể (@def:secd-negligible).
:::

::: definition def:dlgc-ddh (Bài toán Diffie-Hellman quyết định)
Cho $\mathrm{Gen}$ là một thuật toán sinh nhóm. Một bộ ba $(X, Y, Z) \in \mathbb{G}^3$ là một bộ ba Diffie-Hellman nếu $X = g^a$, $Y = g^b$ và $Z = g^{ab}$ với một cặp $a$, $b$ nào đó. Trong **bài toán Diffie-Hellman quyết định**, một bộ phân biệt $\mathcal{D}$ nhận $(\mathbb{G}, q, g)$ từ $\mathrm{Gen}(1^\lambda)$ cùng một bộ ba, và trả về một bit. Giả sử $a$, $b$ và $c$ độc lập và phân phối đều trên $\mathbb{Z}/q\mathbb{Z}$. Lợi thế của $\mathcal{D}$ là
$$ \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}(g^a, g^b, g^{ab}) = 1] - \Pr[\mathcal{D}(g^a, g^b, g^c) = 1] \bigr\rvert , $$ {#eq:dlgc-ddh}
trong đó ta bỏ qua các đối số $\mathbb{G}$, $q$ và $g$, và các xác suất lấy trên các lựa chọn ngẫu nhiên của $\mathrm{Gen}$, của $a$, $b$ và $c$ và của $\mathcal{D}$. Giả thiết Diffie-Hellman quyết định cho $\mathrm{Gen}$ nói rằng mọi bộ phân biệt hiệu quả đều có lợi thế không đáng kể.
:::

Bài toán quyết định là một trò chơi có hai thế giới, như trong @def:secd-distinguisher: thế giới thật cho một bộ ba phân phối đều trong số các bộ ba Diffie-Hellman, và thế giới ngẫu nhiên cho một bộ ba phân phối đều trong số mọi bộ ba. Lợi thế là hiệu của hai xác suất, không có hệ số $\frac12$ (@prop:secd-two-forms). Nếu giả thiết quyết định đúng, khóa chung $g^{ab}$ trông như một phần tử phân phối đều đối với mọi người chỉ thấy $g^a$ và $g^b$. Đó là tính chất mà phép mã hóa cần trong @sec:dlgc-elgamal.

::: proposition prop:dlgc-order (Mỗi bài toán dễ ít nhất bằng bài toán đứng trước)
Cho $\mathrm{Gen}$ là một thuật toán sinh nhóm, và gọi $n$ là số bit của $q$.

1. Từ một kẻ tấn công $\mathcal{A}$ cho bài toán lôgarit rời rạc với thời gian $t$, ta có một kẻ tấn công cho bài toán tính toán với thời gian $t + O(n)$ phép toán nhóm và lợi thế ít nhất là bằng lợi thế của $\mathcal{A}$.
2. Từ một kẻ tấn công $\mathcal{A}$ cho bài toán tính toán với thời gian $t$ và lợi thế $\varepsilon$, ta có một bộ phân biệt cho bài toán quyết định với thời gian $t$ cộng một phép kiểm tra bằng nhau và lợi thế ít nhất là $\varepsilon - 1/q$.

Vậy giả thiết quyết định kéo theo giả thiết tính toán, và giả thiết tính toán kéo theo việc bài toán lôgarit rời rạc là khó.
:::

Hai phép quy dẫn này ngắn, và @fig:dlgc-problems minh họa cả hai. Với phép quy dẫn thứ nhất, chạy $\mathcal{A}$ trên $g^a$ để lấy $a$, và trả về $(g^b)^a$. Với phép quy dẫn thứ hai, chạy $\mathcal{A}$ trên $(X, Y)$ để lấy $Z'$, và trả về 1 khi $Z' = Z$. Trong thế giới thật, việc này xảy ra với xác suất $\varepsilon$, và trong thế giới ngẫu nhiên, phần tử $Z = g^c$ phân phối đều và độc lập với $Z'$. Các chi tiết, cùng chi phí của phép lũy thừa bằng phép bình phương lặp, là nội dung của @exr:dlgc-order.

::: figure fig:dlgc-problems {fig=c9-dlgc-problems width=1.0}
Ba bài toán. Mỗi khung cho đầu vào và câu hỏi. Một mũi tên nói rằng một thuật toán giải bài toán ở bên trái mũi tên cho ta một thuật toán giải bài toán ở bên phải. Một lôgarit $a$ cho $g^{ab} = Y^a$, và một giá trị $Z'$ đã tính được so sánh với phần tử thứ ba $Z$. Bài toán quyết định dễ trong nhóm đầy đủ modulo $p$, theo @prop:dlgc-ddh-fails.
:::

Chương này không có phép quy dẫn nào theo chiều ngược lại. Mệnh đề sau cho thấy khoảng cách giữa hai bài toán cuối có thể là thật: có một nhóm trong đó bài toán quyết định dễ, trong khi chưa ai biết một thuật toán hiệu quả cho bài toán tính toán. Chương 7 đưa ra một ví dụ thứ hai, trên các đường cong có một cặp ghép.

Cho $p$ là một số nguyên tố lẻ và $r$ là một căn nguyên thủy modulo $p$ (@def:ord-primitive-root). Khi đó $(\mathbb{Z}/p\mathbb{Z})^\times$ là nhóm cyclic cấp $p - 1$ với phần tử sinh $r$, nhưng cấp của nhóm này là số chẵn. Ký hiệu Legendre (@def:qres-legendre) của một phần tử cho biết tính chẵn lẻ của lôgarit của phần tử đó.

::: proposition prop:dlgc-ddh-fails (Bài toán quyết định trong nhóm đầy đủ)
Cho $p$ là một số nguyên tố lẻ và $r$ là một căn nguyên thủy modulo $p$. Với mọi $e \in \mathbb{Z}$,
$$ \Bigl( \frac{r^e}{p} \Bigr) = (-1)^e . $$ {#eq:dlgc-legendre-parity}
Gọi $\mathcal{D}$ là bộ phân biệt nhận $(X, Y, Z)$, trả về 1 nếu $\bigl(\frac{Z}{p}\bigr) = -1$ khi và chỉ khi $\bigl(\frac{X}{p}\bigr) = \bigl(\frac{Y}{p}\bigr) = -1$, và trả về 0 trong trường hợp còn lại. Trong nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ với phần tử sinh $r$, bộ phân biệt $\mathcal{D}$ dùng $O(\log p)$ phép nhân modulo $p$ và có lợi thế $\frac12$.
:::

::: proof
Đặt $s = r^{(p-1)/2}$. Khi đó $s^2 = r^{p-1} = 1$, nên $s = \pm 1$, và $s \ne 1$ vì $r$ có cấp $p - 1$. Vậy $s = -1$. Tiêu chuẩn Euler (@thm:qres-euler-criterion) cho
$$ \Bigl( \frac{r^e}{p} \Bigr) \equiv (r^e)^{(p-1)/2} = s^e = (-1)^e \pmod p , $$
và cả hai đầu của dãy này đều bằng $\pm 1$, trong khi $1 \not\equiv -1$ modulo một số nguyên tố lẻ. Vậy ta có @eq:dlgc-legendre-parity.

Trong thế giới thật, $X = r^a$, $Y = r^b$ và $Z = r^{ab}$. Theo @eq:dlgc-legendre-parity, ký hiệu của $Z$ là $(-1)^{ab}$. Ký hiệu này bằng $-1$ khi và chỉ khi $ab$ lẻ, tức là khi $a$ và $b$ đều lẻ, tức là khi các ký hiệu của $X$ và $Y$ đều bằng $-1$. Vậy $\mathcal{D}$ trả về 1 với xác suất 1.

Trong thế giới ngẫu nhiên, $Z = r^c$ với $c$ phân phối đều trên $\{0, 1, \ldots, p - 2\}$ và độc lập với $a$ và $b$. Vì $p - 1$ chẵn, tập này có số các số chẵn bằng số các số lẻ, nên tính chẵn lẻ của $c$ phân phối đều và độc lập với $a$ và $b$. Dù các ký hiệu của $X$ và $Y$ là gì, ký hiệu của $Z$ nhận giá trị mà $\mathcal{D}$ cần với xác suất $\frac12$. Vậy $\mathcal{D}$ trả về 1 với xác suất $\frac12$, và lợi thế của $\mathcal{D}$ là $1 - \frac12 = \frac12$.

Mỗi ký hiệu là một phép lũy thừa với số mũ $(p-1)/2$, và phép bình phương lặp tính phép lũy thừa này bằng $O(\log p)$ phép nhân. Có ba ký hiệu như vậy.
:::

::: example ex:dlgc-legendre (Phép thử Legendre modulo 2039)
Lấy $p = 2039$. Cấp của $7$ modulo $2039$ là $2038$, nên $7$ là một căn nguyên thủy, và đó là căn nguyên thủy nhỏ nhất. Với $a = 123$ và $b = 456$ ta có $X = 7^{123} \bmod 2039 = 176$ và $Y = 7^{456} \bmod 2039 = 809$. Tiêu chuẩn Euler cho các ký hiệu $-1$ và $+1$, đúng như @eq:dlgc-legendre-parity dự đoán cho một số mũ lẻ và một số mũ chẵn. Phần tử thứ ba thật là $7^{ab} \bmod 2039 = 1420$, có ký hiệu $+1$, và $\mathcal{D}$ trả về 1. Một phần tử thứ ba ngẫu nhiên, $7^{1000} \bmod 2039 = 318$, cũng có ký hiệu $+1$ và cũng qua được phép thử. Nhưng phần tử $7^{1001} \bmod 2039 = 187$ có ký hiệu $-1$, và $\mathcal{D}$ nói ngay rằng $(176, 809, 187)$ không phải là một bộ ba Diffie-Hellman. @fig:dlgc-legendre cho thấy cả bốn trường hợp chẵn lẻ.
:::

::: figure fig:dlgc-legendre {fig=c9-dlgc-legendre width=0.85}
Các ký hiệu Legendre của $g^a$, $g^b$ và $g^{ab}$ modulo $p = 2039$ với căn nguyên thủy $g = 7$, cho bốn cặp tính chẵn lẻ của $a$ và $b$. Ký hiệu thứ ba bằng $-1$ chỉ khi hai ký hiệu đầu đều bằng $-1$. Cột cuối là ký hiệu của một phần tử phân phối đều, bằng $+1$ hoặc $-1$, mỗi giá trị với xác suất $\frac12$. Hàng được đánh dấu là ví dụ $a = 123$, $b = 456$.
:::

Phép thử này dùng được vì $p - 1$ có ước nhỏ 2. Cùng ý tưởng đó dùng được cho mọi ước nguyên tố nhỏ $\ell$ của cấp $n$ của một nhóm cyclic. Ánh xạ $x \mapsto x^{n/\ell}$ đưa $g^a$ tới $(g^{n/\ell})^a$, một lũy thừa của một phần tử cấp $\ell$, và một phép tìm kiếm qua $\ell$ giá trị cho $a \bmod \ell$. @prop:eccr-pohlig-hellman của T4 dùng điều này để tìm toàn bộ lôgarit khi mọi ước nguyên tố của $n$ đều nhỏ. Trong một nhóm cấp nguyên tố $q$, ước nguyên tố duy nhất là chính $q$, và ánh xạ $x \mapsto x^{q/q} = x$ không cho biết gì mới. Vì vậy chương này làm việc trong các nhóm cấp nguyên tố. Nhóm mẫu là nhóm các bình phương modulo $2039$. Mọi phần tử của nhóm mẫu có ký hiệu $+1$, nên phép thử của @prop:dlgc-ddh-fails không thấy gì trong nhóm này.

Bài toán quyết định có khó trong các nhóm cấp nguyên tố không? Chưa ai chứng minh điều này cho bất kỳ thuật toán sinh nhóm nào, vì một chứng minh như vậy sẽ chỉ ra rằng $\mathrm{P} \ne \mathrm{NP}$. Tính đến năm 2026, chưa có thuật toán hiệu quả nào được biết cho bài toán này trong nhóm các bình phương modulo một số nguyên tố an toàn lớn, hay trong một nhóm điểm cấp nguyên tố trên các đường cong mà Chương 7 khuyên dùng. Đây là một giả thiết, và phần còn lại của chương phát biểu mọi kết quả dưới dạng một phép quy dẫn về giả thiết này.

::: check chk:dlgc-assumptions
Bộ $(572, 1777, 348)$ có phải là một bộ ba Diffie-Hellman trong nhóm mẫu không? Bộ phân biệt của @prop:dlgc-ddh-fails trả về gì trên bộ ba này, và trên mọi bộ ba khác của nhóm này?
:::

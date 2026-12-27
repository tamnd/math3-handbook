---
title: "RSA với một hàm băm đầy đủ"
source: content/C9-cryptography/08-digital-signatures/03-dsig-fdh.md
source_hash: "1a21dab7"
translator: agent
reviewed_by: ""
---

Mục 8.1 còn để ngỏ một câu hỏi. Lược đồ RSA sách giáo khoa không an toàn, và việc băm thông điệp trước bằng một hàm kháng va chạm không sửa được lược đồ này. Vậy điều gì sửa được? Bellare và Rogaway chứng minh rằng chữ ký $H(m)^d \bmod N$ an toàn khi $H$ là một tiên tri ngẫu nhiên có các giá trị phủ toàn bộ $\mathbb{Z}/N$, và hai tác giả đã tính phần mất mát chính xác của chứng minh [@bellarerogaway1996]. Chứng minh coi $H$ là một tiên tri ngẫu nhiên (@def:hmsg-random-oracle) và đặt trước câu trả lời của máy tiên tri: phép quy dẫn chọn các câu trả lời, và các câu trả lời này có đúng phân phối.

## Các giá trị băm theo môđun $N$

Tiên tri ngẫu nhiên của Chương 4 cho các xâu $\ell$ bit. Ta đọc một xâu như vậy là một số $u$ với $0 \le u < 2^\ell$ và lấy $u \bmod N$. Viết $2^\ell = aN + b$ với $0 \le b < N$. Khi đó $b$ thặng dư theo môđun $N$ có $a + 1$ nghịch ảnh và $N - b$ thặng dư còn lại có $a$ nghịch ảnh. Vậy phân phối của $u \bmod N$ với $u$ phân phối đều có khoảng cách thống kê
$$ b \left( \frac{a+1}{2^\ell} - \frac{1}{N} \right) = \frac{b\,(N - b)}{N \, 2^\ell} < \frac{N}{2^\ell} $$
đến phân phối đều trên $\mathbb{Z}/N$. Với $\ell \ge \log_2 N + \lambda$, khoảng cách này không vượt quá $2^{-\lambda}$ với mỗi giá trị. Một đầu ra của SHA-256 có 256 bit, và $N$ có 2048 bit hoặc nhiều hơn. Vì vậy một lược đồ thực tế nối các đầu ra $H(m \,\|\, 0), H(m \,\|\, 1), \ldots$ với một bộ đếm 4 byte ở cuối. Hàm sinh mặt nạ MGF1 của tiêu chuẩn RSA cũng làm như vậy [@rfc8017, Phụ lục B.2.1]. Các đầu vào của những truy vấn này khác nhau, nên trong mô hình, các câu trả lời của chúng độc lập với nhau; đây là quy tắc của @pit:hmsg-domains. Từ đây trở đi, $H$ là một tiên tri ngẫu nhiên với các giá trị phân phối đều trong $\mathbb{Z}/N$.

::: definition def:dsig-fdh (Băm toàn miền)
Cho $\mathrm{GenRSA}$ trả về $(N, e, d)$ với $ed \equiv 1 \pmod{\lambda_C(N)}$, và cho $H$ là một hàm từ $\{0,1\}^*$ vào $\mathbb{Z}/N$. Lược đồ chữ ký **băm toàn miền** có các thuật toán sau.

1. Thuật toán $\mathrm{Gen}(1^\lambda)$ chạy $\mathrm{GenRSA}(1^\lambda)$ và trả về $pk = (N, e)$ và $sk = (N, d)$.
2. Thuật toán ký là $\mathrm{Sign}_{sk}(m) = H(m)^d \bmod N$.
3. Thuật toán kiểm tra cho $\mathrm{Vrfy}_{pk}(m, \sigma) = 1$ khi và chỉ khi $\sigma^e \equiv H(m) \pmod N$.
:::

Theo @lem:rsac-carmichael, lược đồ là đúng, vì $(H(m)^d)^e \equiv H(m)$. Lược đồ không dùng lựa chọn ngẫu nhiên nào: mỗi thông điệp có đúng một chữ ký. Hai tấn công của @prop:dsig-textbook-rsa không còn hoạt động một cách hiển nhiên. Tấn công thứ nhất cho một cặp $(\sigma^e, \sigma)$, nhưng một kẻ giả mạo cần một thông điệp $m$ với $H(m) = \sigma^e$, tức là một nghịch ảnh của một hàm ngẫu nhiên. Tấn công thứ hai cần các thông điệp với $H(m_1) H(m_2) \equiv H(m)$, và các giá trị của $H$ độc lập với nhau. Định lý cho thấy mọi tấn công đều thất bại nếu bài toán RSA là khó.

## Chứng minh bằng cách đặt trước câu trả lời

Trong chứng minh, phép quy dẫn nhận một đầu vào $y$ của bài toán RSA. Phép quy dẫn đoán xem truy vấn băm nào của kẻ tấn công sẽ mang chữ ký giả mạo, và trả lời truy vấn đó bằng $y$. Phép quy dẫn trả lời mỗi truy vấn khác $m_i$ bằng $r_i^e$ với một $r_i$ ngẫu nhiên mà phép quy dẫn giữ lại. Khi đó phép quy dẫn biết chữ ký $r_i$ trên mỗi thông điệp này, và một chữ ký giả mạo trên thông điệp được chọn là một căn của $y$. @fig:dsig-fdh trình bày kế hoạch này.

::: figure fig:dsig-fdh {fig=c9-dsig-fdh width=0.86}
Các truy vấn băm trong chứng minh của @thm:dsig-fdh. Phép quy dẫn trả lời truy vấn $j$ bằng giá trị thách đấu $y$ và trả lời mỗi truy vấn khác $m_i$ bằng $r_i^e$. Các truy vấn ký trên các thông điệp khác nhận các câu trả lời $r_i$. Một chữ ký giả mạo $\sigma^*$ trên $m_j$ thỏa mãn $(\sigma^*)^e = y$.
:::

::: theorem thm:dsig-fdh (Băm toàn miền là không thể giả mạo)
Cho $H$ là một tiên tri ngẫu nhiên với các giá trị phân phối đều trong $\mathbb{Z}/N$, trong đó $N = pq$ đến từ $\mathrm{GenRSA}$. Cho $\mathcal{A}$ là một kẻ tấn công chống lại lược đồ của @def:dsig-fdh, hỏi nhiều nhất là $q_H$ truy vấn băm và $q_S$ truy vấn ký, và đặt $Q = q_H + q_S + 1$. Khi đó có một thuật toán $\mathcal{B}$ cho bài toán RSA (@def:rsac-rsa-problem) chạy $\mathcal{A}$ một lần và tính nhiều nhất là $Q$ lũy thừa theo môđun $N$, với
$$ \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) + \frac{Q\,(p + q - 1)}{N} . $$ {#eq:dsig-fdh}
:::

::: proof
Trước hết ta đưa $\mathcal{A}$ về một dạng chuẩn. Gọi $\mathcal{A}'$ là thuật toán chạy $\mathcal{A}$ và giữ một bảng các câu trả lời băm. Thuật toán $\mathcal{A}'$ không hỏi truy vấn băm nào hai lần. Trước khi chuyển một truy vấn ký trên $m$, thuật toán $\mathcal{A}'$ hỏi $H(m)$, và trước khi trả về $(m^*, \sigma^*)$, thuật toán $\mathcal{A}'$ hỏi $H(m^*)$. Khi đó $\mathcal{A}'$ thắng đúng khi $\mathcal{A}$ thắng, và $\mathcal{A}'$ hỏi nhiều nhất là $Q$ truy vấn băm khác nhau. Ta đánh số các truy vấn này là $m_1, m_2, \ldots$ theo thứ tự của chúng.

Bước thứ hai, ta lấy các giá trị băm từ các phần tử khả nghịch. Gọi $G_0$ là trò chơi $\mathsf{Forge}$ cho $\mathcal{A}'$, và gọi $G_1$ là cùng trò chơi đó nhưng mỗi giá trị băm được lấy theo phân phối đều từ $(\mathbb{Z}/N)^\times$. Chạy hai trò chơi với một phép ghép cặp: lấy $u$ theo phân phối đều từ $\mathbb{Z}/N$, và dùng $u$ trong cả hai trò chơi nếu $u$ là phần tử khả nghịch; trong trường hợp ngược lại, lấy một phần tử khả nghịch mới cho $G_1$. Một $u$ phân phối đều mà là phần tử khả nghịch thì là một phần tử khả nghịch phân phối đều, nên $G_1$ có đúng phân phối. Hai trò chơi chỉ khác nhau nếu có một giá trị $u$ không khả nghịch. Các phần tử không khả nghịch trong $\mathbb{Z}/N$ là $0$ và các bội của $p$ hoặc của $q$, nên có $p + q - 1$ phần tử như vậy. Theo bổ đề về hiệu (@lem:secd-difference) và cận hợp (@thm:union-bound) trên nhiều nhất là $Q$ giá trị,
$$ \Pr_{G_1}[\mathcal{A}' \text{ thắng}] \ge \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) - \frac{Q\,(p+q-1)}{N} . $$

Bước thứ ba là phép quy dẫn. Thuật toán $\mathcal{B}$ nhận $(N, e, y)$ với $y$ là một phần tử khả nghịch phân phối đều. Thuật toán này lấy $j$ theo phân phối đều từ $\{1, \ldots, Q\}$ và chạy $\mathcal{A}'$ trên $pk = (N, e)$.

1. Với truy vấn băm $m_i$ với $i \ne j$, thuật toán $\mathcal{B}$ lấy một phần tử khả nghịch phân phối đều $r_i$, giữ lại $r_i$, và trả lời $r_i^e \bmod N$. Với truy vấn $m_j$, thuật toán $\mathcal{B}$ trả lời $y$.
2. Với một truy vấn ký trên $m_i$ với $i \ne j$, thuật toán $\mathcal{B}$ trả lời $r_i$. Với một truy vấn ký trên $m_j$, thuật toán $\mathcal{B}$ dừng lại và thất bại.
3. Nếu $\mathcal{A}'$ trả về $(m^*, \sigma^*)$ với $m^* = m_j$, thì $\mathcal{B}$ trả về $\sigma^*$.

Theo @lem:rsac-carmichael, ánh xạ $x \mapsto x^e$ là một hoán vị của các phần tử khả nghịch, nên mỗi $r_i^e$ là một phần tử khả nghịch phân phối đều. Vậy mọi giá trị băm là các phần tử khả nghịch độc lập phân phối đều, như trong $G_1$. Mỗi câu trả lời ký đều đúng, vì $r_i = (r_i^e)^d$. Do đó, cho đến khi $\mathcal{B}$ dừng lại, $\mathcal{A}'$ thấy trò chơi $G_1$, và không điều gì mà $\mathcal{A}'$ thấy phụ thuộc vào $j$.

Gọi $W$ là biến cố $\mathcal{A}'$ thắng. Trên biến cố $W$, thông điệp $m^*$ là một trong các truy vấn băm, chẳng hạn $m_I$, và thông điệp này chưa bao giờ là một truy vấn ký. Nếu thêm vào đó $I = j$, thì $\mathcal{B}$ đã không dừng lại, và $(\sigma^*)^e \equiv H(m_j) = y$, nên $\sigma^*$ là lời giải của bài toán RSA với đầu vào $(N, e, y)$. Chỉ số $j$ phân phối đều và độc lập với những gì $\mathcal{A}'$ thấy, nên $\Pr[I = j \mid W] = 1/Q$. Do đó
$$ \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) \ge \frac{1}{Q} \Pr_{G_1}[W] \ge \frac{1}{Q} \left( \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) - \frac{Q\,(p+q-1)}{N} \right) , $$
và nhân với $Q$ ta được @eq:dsig-fdh. Thuật toán $\mathcal{B}$ tính một lũy thừa cho mỗi truy vấn băm.
:::

Số hạng cuối của @eq:dsig-fdh nhỏ: ta có $(p + q - 1)/N < 1/p + 1/q$, và cả hai số nguyên tố đều có khoảng $\lambda$ bit hoặc nhiều hơn. Vậy nếu giả thiết RSA đúng, thì băm toàn miền là không thể giả mạo trong mô hình tiên tri ngẫu nhiên.

## Cái giá của phép đoán

Phép quy dẫn mất hệ số $Q$, vì phép quy dẫn đoán một truy vấn trong $Q$ truy vấn. Một kẻ tấn công có thể hỏi $2^{60}$ truy vấn băm, vì kẻ tấn công tự tính các giá trị băm trên máy của mình. Khi đó định lý chỉ cho thấy bài toán RSA được giải với một lợi thế nhỏ hơn lợi thế của kẻ giả mạo $2^{60}$ lần. Để chứng minh nói được điều gì đó, $N$ phải đủ lớn để bài toán RSA khó hơn khoảng $2^{60}$ lần so với độ an toàn mà ta muốn. Các truy vấn ký thì khác: người ký phải trả lời các truy vấn này, nên số truy vấn ký nhỏ hơn nhiều, có lẽ là $2^{30}$. Coron đã giảm phần mất mát của băm toàn miền xuống khoảng số truy vấn ký [@coron2000]. Phép quy dẫn của Coron trả lời mỗi truy vấn băm bằng $r^e$ hoặc bằng $y \, r^e$, một cách ngẫu nhiên với các xác suất cố định; @exr:dsig-fdh-coron tính cận này.

Bellare và Rogaway cũng đề xuất một lược đồ ngẫu nhiên hóa, là lược đồ chữ ký xác suất PSS [@bellarerogaway1996]. Người ký lấy một giá trị muối ngẫu nhiên mới cho mỗi chữ ký và băm giá trị này cùng với thông điệp. Sau đó một hàm sinh mặt nạ biến giá trị băm và giá trị muối thành một giá trị theo môđun $N$, và người ký nâng giá trị này lên lũy thừa $d$. Kẻ tấn công không biết trước các giá trị muối của người ký. Vì vậy phép quy dẫn có thể giữ cho riêng mình các giá trị băm của các truy vấn ký, với dạng $r^e$, và đặt $y$ vào mọi giá trị khác, với dạng $y \, r^e$. Khi đó mọi chữ ký giả mạo đều cho một căn của $y$, và phần mất mát là một hằng số nhỏ thay vì $Q$. Các chứng minh loại này được gọi là chứng minh chặt.

Tiêu chuẩn FIPS 186-5 tháng 2 năm 2023 chấp thuận hai lược đồ chữ ký RSA: RSASSA-PSS, và lược đồ cũ hơn RSASSA-PKCS1-v1.5 [@fips1865, Mục 5.4]. Lược đồ cũ hơn là tất định. Lược đồ này đệm giá trị băm bằng các byte cố định, nên các giá trị của lược đồ chỉ phủ một phần nhỏ của $\mathbb{Z}/N$, và @thm:dsig-fdh không áp dụng được cho lược đồ này. TLS 1.3 chỉ dùng lược đồ cũ hơn cho các chữ ký bên trong chứng chỉ; một chữ ký RSA trên quá trình bắt tay phải dùng PSS [@rfc8446, Mục 4.2.3 và 4.4.3].

::: check chk:dsig-fdh
1. Trong dạng chuẩn, vì sao $\mathcal{A}'$ hỏi $H(m^*)$ trước khi trả về chữ ký giả mạo của mình?
2. Một kẻ tấn công hỏi $2^{40}$ truy vấn băm và $2^{20}$ truy vấn ký và giả mạo được với xác suất $1/2$. Nếu ta bỏ qua số hạng cuối, thì @thm:dsig-fdh cho một lợi thế bao nhiêu đối với bài toán RSA?
3. Cho $N$ có 2048 bit, và cho $H$ là SHA-256 được đọc như một số, sao cho $H(m) < 2^{256}$. Vì sao chứng minh của @thm:dsig-fdh thất bại với $\sigma = H(m)^d \bmod N$?
:::

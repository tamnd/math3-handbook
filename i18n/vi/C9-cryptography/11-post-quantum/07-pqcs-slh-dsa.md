---
title: "SLH-DSA"
source: content/C9-cryptography/11-post-quantum/07-pqcs-slh-dsa.md
source_hash: "1022a978"
translator: agent
reviewed_by: ""
---

Chương 8 đã xây dựng chữ ký chỉ từ một hàm băm: lược đồ của Lamport cho một thông điệp (@def:dsig-lamport), các dây Winternitz làm cho chữ ký ngắn hơn (@alg:dsig-winternitz), và một cây Merkle gồm các khóa dùng một lần cho nhiều thông điệp (@thm:dsig-merkle-many). Cây có một điểm yếu. Người ký phải giữ một bộ đếm và không bao giờ dùng một khóa hai lần. FIPS 205 bỏ bộ đếm [@fips205]. Lược đồ của tiêu chuẩn chọn khóa từ giá trị băm của thông điệp, trong số rất nhiều khóa, nhiều đến mức hiếm khi có một khóa bị lặp lại, và đặt ở tầng dưới cùng một lược đồ chịu được một vài lần lặp lại. NIST tuyên bố rằng độ an toàn của lược đồ “dựa vào độ khó được giả định của việc tìm nghịch ảnh của các hàm băm cũng như một số tính chất liên quan của chính các hàm băm đó”. Phép tìm kiếm lượng tử tổng quát của @sec:pqcs-opening áp dụng được cho các bài toán này, như cho mọi bài toán tìm kiếm.

## Dây và cây

FIPS 205 dùng các dây Winternitz với cơ số $w = 16$ và các giá trị băm dài $n$ byte, trong đó $n = 16$, $24$ hoặc $32$. Trong @alg:dsig-winternitz, điều này cho $L_1 = 8n/4 = 2n$ chữ số cho thông điệp và $L_2 = 3$ chữ số cho tổng kiểm tra, vì $2n \cdot 15 \le 960 < 16^3$. Vậy một khóa dùng một lần có
$$ \mathrm{len} = 2n + 3 $$ {#eq:pqcs-len}
dây, và một chữ ký dùng một lần có $\mathrm{len} \cdot n$ byte. Mỗi bước của mỗi dây là hàm băm với một hạt giống công khai và một địa chỉ cho biết đó là dây nào và bước nào, nên các bước là các hàm khác nhau, như Chương 8 yêu cầu.

Một cây có chiều cao $h'$ băm các khóa công khai của $2^{h'}$ khóa dùng một lần như vậy thành một cây Merkle (@def:hmsg-merkle-tree). Một chữ ký bằng một lá của cây gồm một chữ ký dùng một lần và đường đi gồm $h'$ giá trị băm lên tới gốc. Chữ ký này có $(\mathrm{len} + h') \, n$ byte. FIPS 205 gọi cây này là XMSS.

::: definition def:pqcs-hypertree (Siêu cây)
Cho $d \ge 1$ và $h' \ge 1$, và đặt $h = d h'$. Một siêu cây gồm $d$ tầng là một họ các cây có chiều cao $h'$ như ở trên. Tầng $d - 1$ có một cây, và gốc của cây đó là khóa công khai. Tầng $j < d - 1$ có $2^{(d - 1 - j) h'}$ cây. Gốc của cây $i$ ở tầng $j$ được ký bằng khóa dùng một lần ở lá $i \bmod 2^{h'}$ của cây $\lfloor i / 2^{h'} \rfloor$ ở tầng $j + 1$. Tầng 0 có $2^h$ lá, và các lá này ký các giá trị của lược đồ. Giả sử một giá trị được ký ở lá $\ell$ của cây $i$ ở tầng 0. Chữ ký siêu cây của giá trị đó là danh sách $d$ chữ ký cây trên đường đi từ lá đó lên tới khóa công khai.
:::

Một chữ ký siêu cây có $(h + d \cdot \mathrm{len}) \, n$ byte: $d$ chữ ký dùng một lần và $d$ đường đi, mỗi đường đi gồm $h'$ giá trị băm. Các cây không bao giờ được lưu lại. Mọi giá trị bí mật đều đến từ một hạt giống, và mỗi lần ký, người ký tính $d$ cây trên đường đi. Việc đó tốn $d \cdot 2^{h'}$ khóa công khai dùng một lần cho mỗi chữ ký. Các bộ có chữ s, viết tắt của small (nhỏ), có $d = 7$ hoặc $8$ và các cây lớn, và các bộ có chữ f, viết tắt của fast (nhanh), có nhiều cây nhỏ. Với bộ 128s, số này là $7 \cdot 2^9 = 3584$ khóa dùng một lần, với bộ 128f là $22 \cdot 2^3 = 176$. @fig:pqcs-hypertree minh họa một siêu cây nhỏ.

::: figure fig:pqcs-hypertree {fig=c9-pqcs-hypertree width=1.0}
Một siêu cây với $d = 3$ tầng gồm các cây có chiều cao $h' = 2$, nên có 1, 4 và 16 cây và $2^6 = 64$ lá ở tầng dưới cùng. Đường đi được đánh dấu đi qua lá 1 của cây trên cùng, lá 2 của cây 1 ở tầng 1, và lá 1 của cây $1 \cdot 4 + 2 = 6$ ở tầng 0. Lá đó ký khóa công khai của một khóa FORS, ở đây có ba cây. Tiêu chuẩn dùng $d$ từ 7 đến 22.
:::

## Một khóa cho vài thông điệp

Các lá của tầng 0 không ký thông điệp. Mỗi lá ký khóa công khai của một lược đồ có thể ký một vài thông điệp với một khóa.

::: definition def:pqcs-fors (FORS)
Cho $k$, $a$ và $n$ là các số nguyên dương và $t = 2^a$. Một khóa FORS (viết tắt của forest of random subsets, rừng các tập con ngẫu nhiên) có $k t$ giá trị bí mật $x_{i,j}$ dài $n$ byte, với $0 \le i < k$ và $0 \le j < t$. Các giá trị băm của $x_{i,0}, \dots, x_{i,t-1}$ là các lá của một cây Merkle $T_i$ có gốc $r_i$, và khóa công khai là giá trị băm của $(r_0, \dots, r_{k-1})$. Một thông điệp là một xâu gồm $k a$ bit, được đọc như $k$ số $b_0, \dots, b_{k-1}$, mỗi số có $a$ bit.
:::

::: algorithm alg:pqcs-fors (Ký và kiểm tra với FORS)
1. ký các số $b_0, \dots, b_{k-1}$: với mỗi $i$, trả về $x_{i, b_i}$ và đường đi gồm $a$ giá trị băm từ lá $b_i$ của $T_i$ lên tới gốc của $T_i$
2. kiểm tra: với mỗi $i$, băm giá trị $x_{i, b_i}$ và đi lên theo đường đi tới một gốc $r'_i$
3. $\quad$ băm $(r'_0, \dots, r'_{k-1})$ và so sánh kết quả với khóa công khai
:::

Một chữ ký FORS có $k(1 + a) \, n$ byte. Bên trong SLH-DSA, bước cuối cùng không so sánh: khóa tính được là giá trị mà chữ ký siêu cây phải ký, và phép kiểm tra chữ ký đó cho kết quả cuối cùng. Một khóa FORS là một lược đồ **chữ ký dùng vài lần**: một chữ ký thứ hai với cùng khóa không phá vỡ lược đồ ngay lập tức, và mối nguy tăng lên sau mỗi chữ ký. FIPS 205 nói rằng độ an toàn của lược đồ “giảm dần khi số chữ ký tăng lên”.

Một phép đếm thô cho thấy lý do. Sau $r$ chữ ký trên các thông điệp phân phối đều, một cây $T_i$ đã để lộ nhiều nhất là $r$ trong $t$ giá trị bí mật của cây. Một kẻ giả mạo chỉ dùng các giá trị đã lộ chỉ có thể ký một thông điệp mới phân phối đều khi mỗi $b_i$ trúng một giá trị đã lộ, và việc này có xác suất không vượt quá $(r/t)^k$. Với bộ 128s, với $k = 14$ và $a = 12$, xác suất này là $2^{-168}$ khi $r = 1$ và $2^{-126}$ khi $r = 8$. Một kẻ giả mạo cũng có thể thử nhiều thông điệp, hoặc tìm một giá trị thứ hai có cùng giá trị băm. @exr:pqcs-fors-count yêu cầu tìm phân phối chính xác.

## Lược đồ

Lược đồ chữ ký của FIPS 205 là **SLH-DSA**. Một chữ ký gồm một chữ ký FORS trên một phần của một giá trị băm đã ngẫu nhiên hóa của thông điệp và một chữ ký siêu cây trên khóa công khai FORS, và phần còn lại của giá trị băm chọn khóa FORS. Một khóa bí mật có bốn giá trị dài $n$ byte: hạt giống của mọi giá trị bí mật, một khóa cho một hàm giả ngẫu nhiên, một hạt giống công khai và gốc của cây trên cùng. Khóa công khai gồm hạt giống công khai và gốc, tức là $2n$ byte. Để ký một thông điệp $M$:

1. tính một giá trị ngẫu nhiên hóa $R$ dài $n$ byte từ khóa của hàm giả ngẫu nhiên, các byte ngẫu nhiên mới và $M$;
2. băm $R$, khóa công khai và $M$ thành một giá trị băm, và cắt giá trị đó thành một thông điệp $k a$ bit cho FORS, một chỉ số cây $h - h'$ bit và một chỉ số lá $h'$ bit;
3. ký thông điệp $k a$ bit bằng khóa FORS ở lá đó của tầng 0;
4. tính khóa công khai của khóa FORS này từ chữ ký của nó, và ký khóa công khai đó bằng siêu cây;
5. trả về $R$, chữ ký FORS và chữ ký siêu cây.

Bên kiểm tra tính lại giá trị băm từ $R$, khóa công khai FORS từ chữ ký FORS, và gốc từ chữ ký siêu cây, rồi so sánh gốc với khóa công khai. Người ký không giữ trạng thái: lá đến từ giá trị băm, và cùng một thông điệp với cùng $R$ luôn rơi vào cùng một lá. Một cặp khóa có $2^h$ khóa FORS, từ $2^{63}$ đến $2^{68}$. NIST thiết kế các bộ tham số cho nhiều nhất là $2^{64}$ chữ ký với mỗi khóa [@fips205]. Với $2^{64}$ chữ ký và $2^{63}$ khóa FORS, trung bình mỗi khóa FORS được dùng hai lần. Đây là lý do của lược đồ dùng vài lần ở tầng dưới cùng.

::: proposition prop:pqcs-slh-sizes (Kích thước của một chữ ký)
Một chữ ký của SLH-DSA với các tham số $n$, $h$, $d$, $a$, $k$ và $w = 16$ có
$$ \big(1 + k(1 + a) + h + d \cdot \mathrm{len}\big) \, n \quad \text{byte, với } \mathrm{len} = 2n + 3 . $$ {#eq:pqcs-slh-size}
Với sáu bộ tham số của FIPS 205, công thức này cho các kích thước trong cột cuối của bảng dưới đây.
:::

Chứng minh là @exr:pqcs-slh-sizes.

| bộ | $n$ | $h$ | $d$ | $h'$ | $a$ | $k$ | khóa công khai | chữ ký |
|---|---|---|---|---|---|---|---|---|
| 128s | 16 | 63 | 7 | 9 | 12 | 14 | 32 | 7856 |
| 128f | 16 | 66 | 22 | 3 | 6 | 33 | 32 | 17088 |
| 192s | 24 | 63 | 7 | 9 | 14 | 17 | 48 | 16224 |
| 192f | 24 | 66 | 22 | 3 | 8 | 33 | 48 | 35664 |
| 256s | 32 | 64 | 8 | 8 | 14 | 22 | 64 | 29792 |
| 256f | 32 | 68 | 17 | 4 | 9 | 35 | 64 | 49856 |

Các tham số và kích thước là các giá trị của Bảng 2 trong FIPS 205, tính bằng byte. Các bộ 128, 192 và 256 bit thuộc các hạng 1, 3 và 5 của @sec:pqcs-opening. Mỗi bộ có một dạng với SHA-2 và một dạng với SHAKE, nên tổng cộng có 12 bộ.

::: example ex:pqcs-slh-128s (Một chữ ký của SLH-DSA-128s, từng số hạng một)
Với bộ 128s, $n = 16$, nên $\mathrm{len} = 35$ theo @eq:pqcs-len. Giá trị ngẫu nhiên hóa $R$ có 16 byte. Chữ ký FORS có $k = 14$ giá trị bí mật và 14 đường đi, mỗi đường đi gồm $a = 12$ giá trị băm, nên chữ ký có $14 \cdot 13 \cdot 16 = 2912$ byte. Chữ ký siêu cây có $d = 7$ chữ ký dùng một lần, mỗi chữ ký dài $35 \cdot 16 = 560$ byte, và 7 đường đi, mỗi đường đi gồm 9 giá trị băm, tổng cộng là $(63 + 7 \cdot 35) \cdot 16 = 4928$ byte. Tổng là $16 + 2912 + 4928 = 7856$ byte. Khóa công khai có 32 byte. Giá trị băm chứa $14 \cdot 12 = 168$ bit cho FORS, $63 - 9 = 54$ bit cho cây và 9 bit cho lá.
:::

Các chữ ký này có kích thước lớn. Một chữ ký Schnorr (@def:dsig-schnorr) gửi dưới dạng cặp $(e, s)$ gồm hai số theo môđun một số nguyên tố 256 bit có 64 byte, còn bộ nhỏ nhất của SLH-DSA cần 7856 byte. Các khóa công khai từ 32 đến 64 byte là nhỏ nhất trong ba tiêu chuẩn. Lược đồ chỉ dựa vào hàm băm, không dựa vào dàn. Khi NIST chọn SPHINCS+, lược đồ làm nền cho FIPS 205, NIST gọi lược đồ này là “có giá trị như một phương án dự phòng” vì lý do này: lược đồ dựa trên một cách tiếp cận toán học khác với các lựa chọn còn lại [@nistpqc2022].

::: check chk:pqcs-slh
1. Một khóa dùng một lần của bộ 256s có bao nhiêu dây, và chữ ký của khóa đó có bao nhiêu byte?
2. Trong @fig:pqcs-hypertree, lá 3 của cây 2 ở tầng 1 ký cây nào của tầng 0?
3. Vì sao một khóa FORS có thể được dùng nhiều hơn một lần, còn một khóa Winternitz thì không?
:::

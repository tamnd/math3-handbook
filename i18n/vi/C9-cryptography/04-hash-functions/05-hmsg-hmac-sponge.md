---
title: "HMAC và bọt biển"
source: content/C9-cryptography/04-hash-functions/05-hmsg-hmac-sponge.md
source_hash: "1da38c2e"
translator: agent
reviewed_by: ""
---

Mục 4.4 đã chỉ ra rằng mã xác thực $H(k \| m)$ thất bại với một hàm Merkle-Damgård $H$, vì chuỗi tiếp tục được sau thẻ. Có hai cách giải quyết. HMAC giữ nguyên hàm băm và thay đổi cách khóa đi vào: HMAC băm hai lần. Bọt biển thay đổi hàm băm: bọt biển giữ kín một phần trạng thái của mình, nên chuỗi không thể tiếp tục từ đầu ra. SHA-3 là một bọt biển.

## HMAC

Bellare, Canetti và Krawczyk đề xuất HMAC vào năm 1996 cùng với một chứng minh độ an toàn của nó, và RFC 2104 ấn định các chi tiết vào năm 1997 [@bellarecanettikrawczyk1996; @rfc2104]. HMAC dùng hàm băm như một hộp đen, nên HMAC làm việc được với mọi bản cài đặt của SHA-256.

::: definition def:hmsg-hmac (HMAC)
Cho $H$ là một hàm băm làm việc trên các khối $B$ byte, chẳng hạn SHA-256 với $B = 64$. Gọi $\mathrm{ipad}$ là byte $\mathtt{36}$ lặp lại $B$ lần và $\mathrm{opad}$ là byte $\mathtt{5c}$ lặp lại $B$ lần, cả hai viết ở hệ thập lục phân. Một khóa $k$ có không quá $B$ byte được thêm các byte 0 cho đủ $B$ byte; một khóa dài hơn trước hết được thay bằng $H(k)$. Khi đó
$$ \mathrm{HMAC}_k(m) = H\bigl( (k \oplus \mathrm{opad}) \,\|\, H((k \oplus \mathrm{ipad}) \,\|\, m) \bigr) . $$ {#eq:hmsg-hmac}
Mã xác thực này là **HMAC**. Bên kiểm tra tính lại thẻ rồi so sánh.
:::

Hàm băm bên trong $H((k \oplus \mathrm{ipad}) \| m)$ là mã xác thực của @pit:hmsg-secret-prefix với khối khóa $k \oplus \mathrm{ipad}$, và mã xác thực này có điểm yếu mở rộng độ dài. Nhưng kẻ tấn công không bao giờ thấy giá trị bên trong: kẻ tấn công chỉ thấy hàm băm bên ngoài. Một phép mở rộng độ dài của hàm băm bên ngoài cho giá trị của $H$ trên một xâu $(k \oplus \mathrm{opad}) \| v \| \mathrm{pad} \| y$ dài hơn một khối nối với một giá trị băm. Xâu này không phải là đầu vào bên ngoài của bất kỳ thông điệp nào, nên phép mở rộng không cho thẻ nào.

::: example ex:hmsg-hmac (HMAC với SHA-256)
Lấy khóa `key` và thông điệp `The quick brown fox jumps over the lazy dog`, cả hai đều là văn bản ASCII. Khóa có các byte `6b 65 79` và được thêm 61 byte 0. Vậy $k \oplus \mathrm{ipad}$ bắt đầu bằng `5d 53 4f 36 36`, và $k \oplus \mathrm{opad}$ bắt đầu bằng `37 39 25 5c 5c`. Giá trị băm bên trong của 64 byte khóa và 43 byte của thông điệp là
$$ \mathtt{7ad04e5a\ a19eee72\ 182c9a75\ ac71ba13\ 833c53fc\ 4dc8c815\ ceb7946d\ 562e3631} . $$
Giá trị băm bên ngoài của 64 byte của $k \oplus \mathrm{opad}$ và 32 byte này cho thẻ
$$ \mathtt{f7bc83f4\ 30538424\ b13298e6\ aa6fb143\ ef4d59a1\ 49461759\ 97479dbc\ 2d1a3cd8} . $$
Gói `crypto/hmac` của Go và mô-đun `hmac` của Python cho cùng giá trị này. Nếu không có hai xâu $\mathrm{ipad}$ và $\mathrm{opad}$, SHA-256 của văn bản `keyThe quick brown fox jumps over the lazy dog` lại bắt đầu bằng `51729876`, và tấn công mở rộng độ dài áp dụng được cho giá trị đó.
:::

Chứng minh làm việc với một biến thể có hai khóa. Với một giá trị chuỗi $\kappa$ gồm $n$ bit, gọi $F_\kappa$ là cấu trúc Merkle-Damgård của @def:hmsg-merkle-damgard với hai thay đổi. Giá trị bắt đầu của cấu trúc là $\kappa$ thay cho $\mathrm{IV}$, nên giá trị bắt đầu đóng vai trò một khóa. Khối độ dài của cấu trúc cho một đầu vào $L$ bit là $L + b$ thay cho $L$, như thể có một khối khóa đứng trước đầu vào. Với hai khóa $\kappa_1$ và $\kappa_2$, mã xác thực lồng nhau là
$$ \mathrm{NMAC}_{\kappa_1, \kappa_2}(m) = F_{\kappa_1}\bigl( F_{\kappa_2}(m) \bigr) . $$
Khối đầu tiên của mỗi hàm băm trong @eq:hmsg-hmac là một khối khóa, và bước đầu tiên của chuỗi biến khối này thành một giá trị chuỗi. Vậy HMAC chính là NMAC với các khóa dẫn xuất $\kappa_1 = h(\mathrm{IV} \| k \oplus \mathrm{opad})$ và $\kappa_2 = h(\mathrm{IV} \| k \oplus \mathrm{ipad})$.

Chứng minh cần một dạng yếu của tính kháng va chạm. Chuỗi có khóa $F$ là kháng va chạm yếu nếu không kẻ tấn công hiệu quả nào tìm ra được $m \ne m'$ với $F_\kappa(m) = F_\kappa(m')$ cho một khóa bí mật phân phối đều $\kappa$, khi kẻ tấn công được phép hỏi các giá trị $F_\kappa(m_i)$ trên những thông điệp do mình chọn [@bellarecanettikrawczyk1996, Định nghĩa 3.1]. Điều kiện này yếu hơn tính kháng va chạm của $H$: giá trị bắt đầu là bí mật, nên kẻ tấn công không thể tự tìm kiếm ngoại tuyến.

::: proposition prop:hmsg-hmac (Bellare, Canetti và Krawczyk)
Giả sử bước bên ngoài $y \mapsto F_{\kappa}(y)$ trên các đầu vào $n$ bit, với khóa $\kappa$, là một mã xác thực không thể giả mạo, và chuỗi có khóa $F$ là kháng va chạm yếu. Gọi $\varepsilon_f$ và $\varepsilon_F$ là các cận trên cho xác suất thành công của những kẻ tấn công hỏi $q + 1$ truy vấn đối với hai tính chất này. Khi đó mọi kẻ tấn công hỏi $q$ truy vấn đều giả mạo được một thẻ của NMAC với xác suất không vượt quá $\varepsilon_f + \varepsilon_F$. Nếu thêm vào đó các khóa dẫn xuất $\kappa_1$ và $\kappa_2$ của một khóa phân phối đều $k$ không thể phân biệt được với hai khóa phân phối đều và độc lập, thì HMAC cũng không thể giả mạo.
:::

Với SHA-256, bước bên ngoài là một lần gọi hàm nén với khóa làm giá trị chuỗi, vì một giá trị 256 bit cùng với phần đệm của nó vừa trong một khối. Vậy giả thiết thứ nhất chỉ nói về hàm nén, như trong bài báo [@bellarecanettikrawczyk1996, Định lý 4.1]. Giả thiết cuối cùng, về các khóa dẫn xuất, nói về $h$ với khóa nằm ở đầu vào khối. Giả thiết này mạnh hơn giả thiết thông thường về một hàm giả ngẫu nhiên, vì hai khóa $k \oplus \mathrm{opad}$ và $k \oplus \mathrm{ipad}$ có liên hệ với nhau: xor của chúng là một hằng đã biết.

::: proof
Giả sử $\mathcal{A}$ hỏi các thẻ $t_i = F_{\kappa_1}(y_i)$ của các thông điệp $m_1, \ldots, m_q$, trong đó $y_i = F_{\kappa_2}(m_i)$, và cho ra một thông điệp mới $m^*$ với một thẻ $t^*$. Đặt $y^* = F_{\kappa_2}(m^*)$, và gọi $C$ là biến cố $y^* = y_i$ với một $i$ nào đó.

Kẻ tấn công $\mathcal{C}$ đối với tính kháng va chạm yếu nhận các giá trị của $F_{\kappa_2}$ theo yêu cầu. Kẻ tấn công $\mathcal{C}$ tự lấy $\kappa_1$, trả lời mỗi truy vấn $m_i$ của $\mathcal{A}$ bằng $F_{\kappa_1}(y_i)$, trong đó $\mathcal{C}$ hỏi $y_i$, và cuối cùng $\mathcal{C}$ hỏi $y^*$. Nếu $C$ xảy ra, $\mathcal{C}$ cho ra cặp $m^*$ và $m_i$. Hai thông điệp này khác nhau, vì $m^*$ là mới, và chúng có cùng giá trị dưới $F_{\kappa_2}$. Vậy $\Pr[C] \le \varepsilon_F$.

Kẻ tấn công $\mathcal{B}$ đối với bước bên ngoài nhận các thẻ dưới $\kappa_1$ theo yêu cầu. Kẻ tấn công $\mathcal{B}$ tự lấy $\kappa_2$, tính mỗi $y_i$, và hỏi thẻ của $y_i$. Cuối cùng $\mathcal{B}$ cho ra $y^*$ với thẻ $t^*$. Nếu $\mathcal{A}$ thắng và $C$ không xảy ra thì $y^*$ chưa bao giờ được hỏi và $t^* = F_{\kappa_1}(y^*)$, nên $\mathcal{B}$ thắng. Vậy xác suất để $\mathcal{A}$ thắng và $C$ không xảy ra không vượt quá $\varepsilon_f$, và $\mathcal{A}$ thắng với xác suất không vượt quá $\varepsilon_f + \varepsilon_F$.

Với HMAC, hãy chạy cùng những kẻ tấn công đó với các khóa dẫn xuất thay cho $\kappa_1$ và $\kappa_2$. Nếu xác suất của một sự giả mạo thay đổi nhiều hơn một lượng không đáng kể, thì trò chơi của HMAC sẽ phân biệt được các khóa dẫn xuất với các khóa phân phối đều, trái với giả thiết cuối cùng.
:::

Một va chạm của SHA-256 được tìm ngoại tuyến từ giá trị công khai $\mathrm{IV}$ không phá ngay được HMAC, vì chuỗi bên trong bắt đầu từ khóa bí mật $\kappa_2$. Một cách đơn giản hơn để tạo mã xác thực cho các thông điệp dài, là băm trước rồi áp dụng một mã xác thực cho đầu vào ngắn, cần tính kháng va chạm đầy đủ; @exr:hmsg-hash-then-prf chứng minh rằng cách này đúng.

## Bọt biển

Bọt biển của Bertoni, Daemen, Peeters và Van Assche là cấu trúc của SHA-3 [@fips202, Mục 4]. Bọt biển thay hàm nén bằng một hoán vị $f$ của $b$ bit. Trạng thái gồm $b$ bit có hai phần. Phần tốc độ, gồm $r$ bit đầu tiên, tiếp nhận đầu vào và cho ra đầu ra. Phần dung lượng, gồm $c = b - r$ bit còn lại, không bị đầu vào hay đầu ra chạm đến trực tiếp.

::: definition def:hmsg-sponge (Cấu trúc bọt biển)
Cho $f$ là một hoán vị của $\{0,1\}^b$, và cho $b = r + c$. Để băm một xâu $M$ thành $d$ bit, hãy thêm vào sau $M$ một bit 1, rồi số bit 0 ít nhất, rồi một bit 1, sao cho độ dài trở thành một bội của $r$. Chia kết quả thành các khối $P_0, \ldots, P_{N-1}$ gồm $r$ bit. Bắt đầu từ trạng thái $S = 0^b$.

1. Hấp thụ: với $i = 0, \ldots, N - 1$, thay $S$ bằng $f(S \oplus (P_i \| 0^c))$.
2. Vắt: cho ra $r$ bit đầu tiên của $S$; khi số bit đã cho ra còn ít hơn $d$, thay $S$ bằng $f(S)$ và lại cho ra $r$ bit đầu tiên của $S$.

Đầu ra là $d$ bit đầu tiên của xâu các đầu ra. Đây là **cấu trúc bọt biển** với tốc độ $r$ và dung lượng $c$.
:::

@fig:hmsg-sponge cho thấy ba khối đi vào và hai khối đầu ra đi ra. Phần đệm là quy tắc $\mathrm{pad10^{*}1}$ của FIPS 202 [@fips202, Thuật toán 9].

::: figure fig:hmsg-sponge {fig=c9-hmsg-sponge width=0.95}
Cấu trúc bọt biển. Trạng thái được vẽ thành hai làn: phần tốc độ gồm $r$ bit ở trên và phần dung lượng gồm $c$ bit ở dưới, cả hai đều bằng không lúc bắt đầu. Trong giai đoạn hấp thụ, mỗi khối $P_i$ được cộng vào phần tốc độ bằng phép xor, rồi hoán vị $f$ tác động lên toàn bộ trạng thái. Trong giai đoạn vắt, phần tốc độ được đọc ra thành $Z_0, Z_1, \ldots$, với một lần gọi $f$ giữa các lần đọc. Phần dung lượng không bao giờ tiếp xúc trực tiếp với đầu vào hay đầu ra.
:::

SHA-3 dùng hoán vị Keccak-p của $b = 1600$ bit với 24 vòng. Trước khi thêm phần đệm, SHA3-256 thêm hai bit $01$ vào sau thông điệp và dùng $c = 512$, nên $r = 1088$ bit, tức là 136 byte, và $d = 256$. Hàm có đầu ra mở rộng được SHAKE128 thêm bốn bit $1111$, dùng $c = 256$, và cho số bit đầu ra $d$ tùy ý [@fips202, Mục 5.2, 6.1 và 6.2]. Các hậu tố này giữ cho đầu vào của các hàm khác nhau tách biệt nhau. Với SHA3-256, dung lượng bằng hai lần độ dài đầu ra.

::: example ex:hmsg-sha3-padding (Phần đệm của SHA3-256)
Với thông điệp rỗng, hậu tố $01$ và phần đệm lấp đầy một khối 136 byte. Ở dạng byte của FIPS 202, khối này là byte `06`, rồi 134 byte 0, rồi byte `80` [@fips202, Phụ lục B.2]. Byte đầu tiên chứa hậu tố và bit 1 đầu tiên của phần đệm, đọc từ bit thấp lên, và byte cuối cùng chứa bit 1 sau cùng. Một lần gọi Keccak-p hấp thụ khối này, và 256 bit đầu tiên của trạng thái là giá trị
$$ \mathtt{a7ffc6f8\ bf1ed766\ 51c14756\ a061d662\ f580ff4d\ e43b49fa\ 82d80a4b\ 80f8434a} . $$
Với SHAKE128, byte đệm đầu tiên lại là `1f`, vì hậu tố có bốn bit.
:::

Vì sao lại là hai lần độ dài đầu ra? Giả sử hai đầu vào gồm những khối nguyên dẫn đến các trạng thái $S$ và $S'$ có cùng phần dung lượng, tức là một va chạm bên trong. Hãy thêm một khối $P$ vào sau đầu vào thứ nhất và khối $P' = P \oplus S_r \oplus S'_r$ vào sau đầu vào thứ hai, trong đó $S_r$ và $S'_r$ là các phần tốc độ. Khi đó hai trạng thái trước lần gọi $f$ tiếp theo bằng nhau, và với cùng những khối tiếp theo, hai đầu vào nhận cùng một đầu ra. Một tấn công ngày sinh trên phần dung lượng tìm ra một va chạm bên trong với khoảng $2^{c/2}$ lần gọi $f$. Vậy $c = 2d$ làm cho tấn công này không rẻ hơn tấn công ngày sinh trên đầu ra, và SHA3-256 có 128 bit an toàn trước va chạm và 256 bit an toàn trước nghịch ảnh [@fips202, Bảng 4].

Đầu ra là 256 bit đầu tiên của một trạng thái 1600 bit, và 1344 bit còn lại được giữ kín. Để tiếp tục từ một giá trị của SHA3-256, một kẻ tấn công sẽ cần phần bị giữ kín của trạng thái, nên phép mở rộng độ dài của Mục 4.4 không có hiệu lực. FIPS 202 nêu khả năng chống mở rộng độ dài trong số các mục tiêu thiết kế [@fips202, Phụ lục A]. Vì vậy với SHA-3, mã xác thực $H(k \| m)$ là một lựa chọn hợp lý, và trong mô hình tiên tri ngẫu nhiên của Mục 4.7, mã xác thực này là một hàm giả ngẫu nhiên (@ex:hmsg-ro-prf).

## Hai thiết kế đã bị phá

MD5, với 128 bit, và SHA-1, với 160 bit, là những hàm Merkle-Damgård giống như SHA-256. @thm:hmsg-merkle-damgard chuyển tính kháng va chạm từ hàm nén sang hàm băm, nhưng định lý không thể tạo ra tính chất này, và cả hai hàm nén đều đã bị phá bởi các tấn công vi sai. Wang và các đồng tác giả công bố các va chạm của MD5 vào tháng 8 năm 2004 và công bố phương pháp vào năm 2005 [@wang2005]. Năm 2017, Stevens và các đồng tác giả công bố va chạm đầu tiên của SHA-1, gồm hai tệp PDF có cùng giá trị băm và có nội dung hiển thị khác nhau [@stevens2017]. Phép tìm kiếm tốn tương đương $2^{63.1}$ lần gọi hàm nén, khoảng 6500 năm của một bộ xử lý và 100 năm của một card đồ họa. Phép tìm kiếm này vẫn nhanh gấp hơn 100000 lần so với một phép tìm kiếm vét cạn, tức là tấn công ngày sinh.

SHA-256 có cùng cấu trúc chung như SHA-1 nhưng có trạng thái lớn hơn và các vòng phức tạp hơn, và chưa ai biết một va chạm nào của SHA-256. SHA-3 là một lựa chọn thay thế cho các hàm SHA-2 [@fips202, Phụ lục A]. Cấu trúc của SHA-3 khác, nên việc phá một họ không nhất thiết phá được họ kia. Ngày nay không được dùng MD5 và SHA-1 ở những nơi va chạm có ảnh hưởng, như trong chữ ký và chứng chỉ.

::: check chk:hmsg-hmac-sponge
1. Trong @ex:hmsg-hmac, vì sao phép mở rộng độ dài của hàm băm bên trong không cho kẻ tấn công một sự giả mạo?
2. SHA3-256 gọi Keccak-p bao nhiêu lần trên một thông điệp 200 byte?
3. Một bọt biển có dung lượng $c = 128$ và đầu ra 256 bit. Một va chạm cần khoảng bao nhiêu lần gọi $f$?
:::

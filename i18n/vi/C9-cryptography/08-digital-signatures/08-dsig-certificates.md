---
title: "Tên và khóa"
source: content/C9-cryptography/08-digital-signatures/08-dsig-certificates.md
source_hash: "986f0c4e"
translator: agent
reviewed_by: ""
---

Một chữ ký chứng minh rằng người giữ một khóa bí mật đã ký. Chữ ký không nói người giữ khóa đó là ai. Ngân hàng của phần mở đầu công bố khóa công khai của mình, nhưng một khách hàng nhận khóa qua mạng thì nhận khóa từ chính mạng mà một kẻ tấn công kiểm soát. Chương 6 đã chỉ ra một kẻ tấn công như vậy có thể làm gì với cuộc trao đổi của Diffie và Hellman (@prop:dlgc-man-in-the-middle). Mục này gắn tên với khóa, rồi dùng sự gắn kết đó để sửa cuộc trao đổi.

## Chứng chỉ

::: definition def:dsig-certificate (Chứng chỉ khóa công khai)
Giả sử một cơ quan chứng thực có một cặp khóa $(pk_{CA}, sk_{CA})$ của một lược đồ chữ ký. Một **chứng chỉ khóa công khai** cho một tên $\mathit{id}$ và một khóa công khai $pk$ là một cặp
$$ \mathit{cert} = \big( (\mathit{id}, pk, \mathit{info}), \; \mathrm{Sign}_{sk_{CA}}(\mathit{id}, pk, \mathit{info}) \big) , $$
trong đó $\mathit{info}$ chứa các dữ liệu như thời hạn hiệu lực và việc bản thân khóa $pk$ có được phép dùng để ký chứng chỉ hay không. Một chuỗi là một danh sách $\mathit{cert}_1, \dots, \mathit{cert}_n$, trong đó $\mathit{cert}_1$ được ký bằng một khóa gốc, và $\mathit{cert}_{i+1}$ được ký bằng khóa nằm trong $\mathit{cert}_i$. Một bên kiểm tra đã tin tưởng khóa gốc thì chấp nhận chuỗi nếu mọi chữ ký đều hợp lệ, mọi chứng chỉ đều còn trong thời hạn hiệu lực, và mọi khóa trừ khóa cuối cùng đều được phép ký chứng chỉ. Khi đó bên kiểm tra coi khóa cuối cùng là khóa của tên cuối cùng.
:::

Bên kiểm tra phải biết trước một khóa, là khóa gốc, và phải tin rằng người giữ khóa gốc kiểm tra các tên trước khi ký. Các hệ điều hành và các trình duyệt mang theo một danh sách các khóa gốc như vậy. Một chứng chỉ chỉ nói rằng cơ quan chứng thực đã gắn tên với khóa. Chứng chỉ không nói gì về sự trung thực của người giữ khóa. Trong TLS 1.3, các chứng chỉ có định dạng X.509 phiên bản 3, trừ khi hai bên thỏa thuận một định dạng khác [@rfc8446, Mục 4.4.2.2].

Độ an toàn của một chuỗi là độ an toàn của chữ ký yếu nhất trong chuỗi. Giả sử lược đồ của cơ quan chứng thực là không thể giả mạo. Giả sử một kẻ tấn công làm cho một chuỗi được chấp nhận cho một tên và một khóa mà không cơ quan chứng thực nào đã chứng thực. Khi đó kẻ tấn công đã giả mạo một chữ ký dưới một khóa nào đó của chuỗi. Nếu mọi khóa này đều thuộc về các cơ quan chứng thực trung thực, thì đây là một chữ ký giả mạo theo nghĩa của @def:dsig-unforgeable.

## Một cuộc trao đổi được ký

Hai bên $A$ và $B$ có các chứng chỉ cho các khóa ký. Hai bên muốn có một khóa chung mới. Kẻ tấn công kiểm soát mạng. Mỗi bên lấy một số mũ mới cho lần chạy, là $a$ và $b$, trong một nhóm cấp nguyên tố $q$ sinh bởi $g$, như trong cuộc trao đổi của Diffie và Hellman. Khóa phiên là $K = H(g^{ab})$ với một hàm băm $H$. Các chữ ký cần chặn người đứng giữa, là kẻ đã thay $g^a$ và $g^b$ bằng các giá trị của riêng mình.

Đây là một cách ký bất cẩn.

1. Bên $A$ gửi $g^a$.
2. Bên $B$ gửi $g^b$, chứng chỉ $\mathit{cert}_B$ của mình, và $\mathrm{Sign}_B(g^a, g^b)$.
3. Bên $A$ kiểm tra chứng chỉ và chữ ký. Bên $A$ gửi $\mathit{cert}_A$ và $\mathrm{Sign}_A(g^a, g^b)$.
4. Bên $B$ kiểm tra hai giá trị này. Mỗi bên coi $K$ là khóa mà mình có chung với tên nằm trong chứng chỉ mà mình đã nhận.

Người đứng giữa của @prop:dlgc-man-in-the-middle thất bại ở đây: nếu người này thay $g^b$, thì người này không thể ký cặp mới dưới khóa của $B$. Nhưng các chữ ký không nói chúng dành cho ai, và điều đó đủ cho một tấn công. Đây là tấn công gắn sai danh tính của Boneh và Shoup [@bonehshoup2023, Mục 21.4.2], ở đây trên một cuộc trao đổi được ký như trong Bài tập 21.1 của hai tác giả.

::: proposition prop:dsig-identity-attack (Một chữ ký không có tên của bên đối tác)
Trong giao thức bất cẩn, cho $E$ là một kẻ tấn công có một chứng chỉ hợp lệ $\mathit{cert}_E$ cho một cặp khóa của riêng mình. Khi đó $E$ có thể làm cho $A$ kết thúc với khóa $K$ mà $A$ tin rằng mình có chung với $B$, trong khi $B$ kết thúc với cùng khóa $K$ đó và tin rằng mình có chung khóa này với $E$. Kẻ tấn công không biết được $K$.
:::

::: proof
Giả sử $E$ chuyển nguyên vẹn hai thông điệp đầu tiên. Khi đó $A$ nhận $g^b$, $\mathit{cert}_B$ và một chữ ký hợp lệ của $B$ trên $(g^a, g^b)$, nên $A$ chấp nhận $B$ là bên đối tác của mình. Khi $A$ gửi $\mathit{cert}_A$ và $\mathrm{Sign}_A(g^a, g^b)$, kẻ tấn công loại bỏ hai giá trị này và gửi thay vào đó $\mathit{cert}_E$ và $\mathrm{Sign}_E(g^a, g^b)$, là chữ ký mà kẻ tấn công tính được bằng khóa của chính mình. Thông điệp được ký là cùng một cặp, nên $B$ thấy một chứng chỉ hợp lệ và một chữ ký hợp lệ, và $B$ chấp nhận $E$ là bên đối tác của mình. Cả hai bên tính $K = H(g^{ab})$ từ các giá trị không bị thay đổi $g^a$ và $g^b$. Kẻ tấn công chỉ biết $g^a$ và $g^b$, như trong một tấn công thụ động trên cuộc trao đổi.
:::

Kẻ tấn công không đọc được gì, nhưng $B$ nhầm về việc ai ở phía bên kia. Nếu $B$ là một ngân hàng và $A$ chuyển tiền vào tài khoản của bên ở phía bên kia, thì tiền đến tay $E$. Cách sửa là ký tên của bên đối tác. Bên $A$ gửi tên của mình cùng với $g^a$. Khi đó $B$ ký $(g^a, g^b, \mathit{id}_A)$ và $A$ ký $(g^a, g^b, \mathit{id}_B)$, và mỗi bên coi $K$ là khóa có chung với tên nằm trong chứng chỉ mà mình đã nhận. Các phép kiểm tra bây giờ như sau. Bên $A$ kiểm tra chữ ký trên $(g^a, g^b, \mathit{id}_A)$, có tên của chính mình, dưới khóa nằm trong $\mathit{cert}_B$. Bên $B$ kiểm tra rằng $\mathit{cert}_A$ mang tên mà $B$ đã ký, và kiểm tra chữ ký trên $(g^a, g^b, \mathit{id}_B)$ dưới khóa nằm trong chứng chỉ này. Trong tấn công ở trên, $B$ đã ký tên $\mathit{id}_A$ nhưng nhận được $\mathit{cert}_E$, nên $B$ dừng lại. Nếu thay vào đó $E$ gửi tên của chính mình trong thông điệp đầu tiên, thì chữ ký của $B$ nằm trên $\mathit{id}_E$ chứ không nằm trên $\mathit{id}_A$, và $A$ dừng lại. Boneh và Shoup đưa ra đầy đủ các định nghĩa và chứng minh cho các giao thức loại này [@bonehshoup2023, Mục 21.9].

## Bí mật chuyển tiếp

Khóa của các máy chủ bị lộ: một máy bị xâm nhập, hoặc một ổ đĩa cũ bị bán đi. Một kẻ tấn công có thể đã ghi lại lưu lượng của nhiều năm trước đó. Khóa bị lộ có thể mở được những gì?

::: definition def:dsig-forward-secrecy (Bí mật chuyển tiếp)
Trong trò chơi cho một giao thức trao đổi khóa, kẻ tấn công kiểm soát mạng và bắt đầu các lần chạy giữa các bên trung thực theo ý mình. Kẻ tấn công chọn một lần chạy giữa hai bên trung thực mà cả hai đều đã kết thúc, với cùng các thông điệp, và với một khóa phiên $K$. Sau khi lần chạy đó đã kết thúc, kẻ tấn công nhận các khóa bí mật dài hạn của mọi bên. Sau đó một đồng xu cân đối $b$ được tung, và kẻ tấn công nhận $K$ nếu $b = 1$ và một khóa phân phối đều có cùng độ dài nếu $b = 0$. Kẻ tấn công trả về một phỏng đoán $b'$. Giao thức có **bí mật chuyển tiếp** nếu mọi kẻ tấn công hiệu quả đều có lợi thế không đáng kể $|\Pr[b' = b] - 1/2|$.
:::

Cuộc trao đổi được ký có tính chất này khi các số mũ $a$ và $b$ được xóa khi kết thúc lần chạy. Các khóa dài hạn chỉ dùng để ký. Các khóa này không tham gia vào việc tính $K$, nên một khi lần chạy đã kết thúc, các khóa dài hạn không cho biết gì về $K$. Những gì còn lại là cặp $(g^a, g^b)$. Khi $H$ được mô hình hóa như một tiên tri ngẫu nhiên, khóa $K = H(g^{ab})$ trông như phân phối đều đối với mọi người chưa hỏi giá trị của $H$ tại $g^{ab}$. Một kẻ tấn công hỏi giá trị đó đã giải được bài toán tính toán của @def:dlgc-cdh. Đây là một phác thảo chứ không phải một chứng minh đầy đủ, vì kẻ tấn công cũng có thể tham gia vào các lần chạy khác. Boneh và Shoup đưa ra các định nghĩa và một chứng minh cho một giao thức loại này [@bonehshoup2023, Mục 21.9.3]. Hãy so sánh với một giao thức trong đó $A$ mã hóa một khóa dưới khóa công khai dài hạn của $B$. Bất kỳ ai về sau có được khóa bí mật của $B$ đều giải mã được mọi lần chạy đã được ghi lại. TLS 1.3 đã loại bỏ các phép trao đổi khóa RSA tĩnh và Diffie-Hellman tĩnh như vậy; mọi phép trao đổi khóa dựa trên khóa công khai của TLS 1.3 đều có bí mật chuyển tiếp [@rfc8446, Mục 1.2].

## Hình dạng của TLS 1.3

@fig:dsig-tls cho thấy quá trình bắt tay đầy đủ của TLS 1.3 khi chỉ máy chủ có chứng chỉ, như trên phần lớn các trang web [@rfc8446, Mục 2]. Máy khách gửi phần chia sẻ $g^a$ của mình, và máy chủ trả lời bằng $g^b$. Từ đó trở đi cả hai bên mã hóa quá trình bắt tay bằng các khóa được dẫn xuất từ $g^{ab}$. Máy chủ gửi chuỗi chứng chỉ của mình và một chữ ký, là thông điệp CertificateVerify, trên giá trị băm của toàn bộ bản ghi cho đến lúc đó, bao gồm cả hai phần chia sẻ và chứng chỉ của chính máy chủ. Mỗi bên kết thúc bằng một thông điệp Finished, là một mã xác thực thông điệp của bản ghi dưới một khóa được dẫn xuất từ $g^{ab}$ (@def:hmsg-mac). Chữ ký gắn máy chủ với lần chạy này. Các thông điệp Finished cho thấy hai bên đã thấy cùng các thông điệp.

::: figure fig:dsig-tls {fig=c9-dsig-tls width=0.86}
Quá trình bắt tay đầy đủ của TLS 1.3 khi chỉ máy chủ có chứng chỉ. Các phần chia sẻ $g^a$ và $g^b$ được gửi ở dạng rõ. Các thông điệp trong dấu ngoặc nhọn được mã hóa dưới các khóa được dẫn xuất từ $g^{ab}$. Máy chủ ký giá trị băm của bản ghi cho đến hết chứng chỉ của mình, và mỗi thông điệp Finished là một mã xác thực thông điệp của bản ghi.
:::

Nội dung được ký không chỉ là giá trị băm. Nội dung này gồm 64 byte có giá trị 32, tiếp theo là văn bản “TLS 1.3, server CertificateVerify”, một byte có giá trị 0, và giá trị băm [@rfc8446, Mục 4.4.3]. Văn bản này tách các chữ ký đó khỏi những chữ ký mà cùng khóa đó tạo ra ở những nơi khác, như trong @pit:hmsg-domains. Dãy 64 byte ở đầu chặn một tấn công trên các phiên bản cũ hơn của TLS, trong đó một kẻ tấn công có thể nhận được một chữ ký trên một thông điệp bắt đầu bằng 32 byte do kẻ tấn công chọn.

::: check chk:dsig-certificates
1. Một chuỗi có ba chứng chỉ. Bên kiểm tra phải thử bao nhiêu chữ ký, và phải biết trước khóa nào?
2. Trong tấn công của @prop:dsig-identity-attack, vì sao $E$ cũng không thể biết $K$?
3. Một máy chủ ký bằng RSA và cũng dùng cùng cặp khóa đó để giải mã một khóa phiên mà các máy khách gửi đến dưới khóa công khai của máy chủ. Giao thức này có bí mật chuyển tiếp không?
:::

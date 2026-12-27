---
title: "Hàm băm và xác thực thông điệp"
source: content/C9-cryptography/04-hash-functions/index.md
source_hash: "5df5e692"
translator: agent
reviewed_by: ""
---

Một ngân hàng nhận được dòng `PAY 100 EUR TO BOB`, được mã hóa trong chế độ bộ đếm bằng một khóa mà chỉ ngân hàng và khách hàng của ngân hàng biết. Kẻ tấn công không biết khóa và không đọc được dòng này. Nhưng kẻ tấn công biết định dạng, và cộng $\texttt{31} \oplus \texttt{39} = \texttt{08}$, là xor của mã của hai chữ số 1 và 9, vào byte của chữ số 1 trong bản mã. Ngân hàng giải mã và đọc được `PAY 900 EUR TO BOB`. Chương 3 đã chỉ ra tấn công này trên chế độ bộ đếm. Ngân hàng cần một phép kiểm tra thứ hai: một thẻ ngắn, được tính từ thông điệp bằng một khóa bí mật, mà kẻ tấn công không thể tạo ra cho một thông điệp đã bị sửa.

Chương này dựng các thẻ như vậy. Các thẻ đầu tiên đến từ các hàm giả ngẫu nhiên và từ các đa thức trên một trường hữu hạn, và các chứng minh đều ngắn. Các thông điệp dài cần một công cụ thứ hai, là hàm băm: một hàm công khai biến một văn bản có độ dài bất kỳ thành 256 bit, sao cho không ai tìm được hai văn bản có cùng giá trị. Chương định nghĩa tính chất này, chỉ ra rằng khoảng $2^{128}$ bước là đủ để phá tính chất này với mọi hàm 256 bit, và dựng các hàm băm từ một hàm cố định trên các khối ngắn. Sau đó chương bàn về các cây băm, về mô hình tiên tri ngẫu nhiên, là mô hình được dùng trong nhiều chứng minh về sau, và về công cụ kết hợp mã hóa với xác thực mà các giao thức hiện đại dùng cho mỗi bản ghi được gửi đi (@fig:hmsg-aead).

::: figure fig:hmsg-aead {fig=c9-hmsg-aead width=0.95}
Mã hóa có xác thực, mục tiêu của chương này. Bên gửi đưa một khóa bí mật $k$, một số $N$ mà bên gửi không bao giờ dùng hai lần, một phần đầu $A$ được truyền ở dạng rõ, và thông điệp $m$ vào một thuật toán $\mathrm{Enc}$. Bên gửi gửi $N$, $A$, bản mã $c$ và một thẻ ngắn $t$ qua một kênh mở. Bên nhận đưa các giá trị này và cùng khóa đó vào $\mathrm{Dec}$ và nhận lại $m$. Nếu có ai đã thay đổi $N$, $A$, $c$ hoặc $t$ trên đường truyền, thì bên nhận nhận được ký hiệu từ chối $\bot$ thay cho $m$, trừ một khả năng có xác suất không đáng kể. Mục 4.8 dựng các lược đồ như vậy.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa mã xác thực thông điệp và tính không thể giả mạo dưới thông điệp được chọn, và chứng minh tính chất này cho một hàm giả ngẫu nhiên trên các thông điệp ngắn;
- giả mạo một thẻ của phép xích các khối mã trên các thông điệp có độ dài khác nhau;
- tính một mã xác thực đa thức trên một trường hữu hạn, tìm một cận trên cho xác suất sai của mã xác thực qua số nghiệm của đa thức, và tìm khóa của mã xác thực khi một số dùng một lần bị lặp lại;
- định nghĩa tính kháng va chạm, và tính chi phí của tấn công ngày sinh khi có và khi không có bộ nhớ;
- chứng minh rằng cấu trúc của Merkle và Damgård giữ được tính kháng va chạm, và giải thích tấn công mở rộng độ dài;
- mô tả HMAC và cấu trúc bọt biển của SHA-3, và nói những hàm băm nào đã bị phá;
- dựng một cây Merkle, kiểm tra một bằng chứng thuộc tập, và biến một bằng chứng sai thành một va chạm;
- nói một chứng minh trong mô hình tiên tri ngẫu nhiên cho thấy điều gì và không cho thấy điều gì;
- ghép một hệ mã và một mã xác thực thành mã hóa có xác thực, và chứng minh rằng encrypt-then-MAC cho độ an toàn trước tấn công chọn bản mã.

## Kiến thức cần có

Từ Chương 1 bạn cần các trò chơi an toàn và lợi thế (@def:secd-game, @def:secd-advantage), các kẻ tấn công hiệu quả và các hàm không đáng kể (@def:secd-efficient, @def:secd-negligible), các phép quy dẫn (@def:secd-reduction) và bổ đề về hiệu (@lem:secd-difference). Từ Chương 2 bạn cần các hàm giả ngẫu nhiên (@def:owfn-prf), và Mục 4.1 nhắc lại định nghĩa của các hàm này. Từ Chương 3 bạn cần độ an toàn trước tấn công chọn bản rõ và trước tấn công chọn bản mã, các mã khối, chế độ bộ đếm và chế độ xích các khối mã. Từ A4 bạn cần cận trên cho số nghiệm của một đa thức (@prop:idom-roots), và từ A5 là các [[finite-field|trường hữu hạn]] (@def:ffld-finite-field). Từ D1 bạn cần bài toán ngày sinh (@prop:birthday), và từ T1 là phương pháp rho (@alg:prt-pollard-rho).

---
title: "Tóm tắt"
source: content/C9-cryptography/04-hash-functions/summary.md
source_hash: "44046041"
translator: agent
reviewed_by: ""
---

- Một mã xác thực thông điệp dùng một khóa bí mật để tạo ra một thẻ (@def:hmsg-mac). Mã xác thực là không thể giả mạo nếu không có kẻ tấn công hiệu quả nào, sau khi xin các thẻ, tìm được một thẻ hợp lệ của một thông điệp mới; dạng mạnh còn tính cả một thẻ mới của một thông điệp cũ (@def:hmsg-unforgeable). Một thông điệp được phát lại cùng với thẻ cũ không phải là một lần giả mạo (@pit:hmsg-replay).
- Một hàm giả ngẫu nhiên là một mã xác thực cho các thông điệp gồm một khối, với mức mất mát $2^{-\ell}$ cho thẻ $\ell$ bit (@thm:hmsg-prf-mac). Chuỗi của CBC-MAC thất bại với các thông điệp có độ dài khác nhau (@prop:hmsg-cbc-mac-fails, @ex:hmsg-cbc-forgery).
- Mã xác thực đa thức đọc thông điệp như một đa thức có thêm một khối độ dài, rồi tính giá trị của đa thức đó tại một điểm bí mật. Với một thông điệp, mọi kẻ tấn công giả mạo với xác suất không vượt quá $l/\lvert F \rvert$, bất kể thời gian chạy của kẻ tấn công (@thm:hmsg-carter-wegman). Hai thẻ có cùng một phần tử đệm làm lộ điểm (@prop:hmsg-nonce-reuse).
- Một hàm băm có tính kháng va chạm nếu không có kẻ tấn công hiệu quả nào tìm được hai đầu vào có cùng một giá trị (@def:hmsg-collision-resistant). Tấn công ngày sinh tìm được một va chạm $\ell$ bit sau khoảng $1.25 \cdot 2^{\ell/2}$ lần tính giá trị (@prop:hmsg-birthday-attack), và phương pháp rho làm việc này gần như không cần bộ nhớ (@alg:hmsg-rho-collision).
- Cấu trúc Merkle-Damgård dùng một hàm nén để băm các văn bản có độ dài bất kỳ, và cấu trúc này giữ được tính kháng va chạm (@thm:hmsg-merkle-damgard). SHA-256 được xây dựng theo cách này (@alg:hmsg-sha256). Chuỗi của SHA-256 có thể đi tiếp từ đầu ra, nên $H(k \,\|\, m)$ không phải là một mã xác thực (@prop:hmsg-length-extension, @pit:hmsg-secret-prefix).
- HMAC băm hai lần với hai khóa được dẫn xuất từ một khóa (@def:hmsg-hmac). HMAC là không thể giả mạo nếu hàm nén là một mã xác thực tốt và chuỗi có khóa có tính kháng va chạm yếu (@prop:hmsg-hmac). Cấu trúc bọt biển của SHA-3 giữ kín phần dung lượng của trạng thái, nên cấu trúc này không bị tấn công mở rộng độ dài (@def:hmsg-sponge).
- Một cây Merkle ràng buộc $2^D$ bản ghi bằng một gốc, và một bằng chứng cho một bản ghi gồm $D$ giá trị (@def:hmsg-merkle-tree, @alg:hmsg-merkle-tree). Hai bằng chứng được chấp nhận cho hai dữ liệu khác nhau tại cùng một chỉ số cho một va chạm (@thm:hmsg-merkle-tree).
- Trong mô hình tiên tri ngẫu nhiên, hàm băm là một hàm ngẫu nhiên mà mọi bên đều truy vấn (@def:hmsg-random-oracle). Một chứng minh có thể dùng các giá trị chưa biết, quan sát các truy vấn và đặt trước các câu trả lời. Một tiên tri ngẫu nhiên có khóa là một hàm giả ngẫu nhiên (@ex:hmsg-ro-prf), nhưng SHA-256 với khóa đặt ở phía trước không phải là một mã xác thực, nên mô hình này là một lập luận kinh nghiệm.
- Mã hóa có xác thực có độ an toàn trước tấn công chọn bản rõ và có bản mã không thể giả mạo (@def:hmsg-authenticated). Encrypt-then-MAC với các khóa độc lập cho tính chất này, và tính chất này cho độ an toàn trước tấn công chọn bản mã (@thm:hmsg-encrypt-then-mac). GCM là chế độ bộ đếm cùng với một mã xác thực đa thức trên trường có $2^{128}$ phần tử (@alg:hmsg-gcm), và ChaCha20-Poly1305 ghép một mã dòng với một mã xác thực đa thức modulo số nguyên tố $2^{130} - 5$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{Mac}_k(m)$ | thẻ của thông điệp $m$ dưới khóa $k$ | @sec:hmsg-opening |
| $\mathrm{Vrfy}_k(m, t)$ | phép kiểm tra của một mã xác thực: 1 nếu $t$ là một thẻ hợp lệ của $m$, nếu không thì 0 | @sec:hmsg-opening |
| $\mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D})$ | lợi thế của bộ phân biệt $\mathcal{D}$ đối với hàm có khóa $F$ | @sec:hmsg-opening |
| $P_m(x)$ | đa thức thông điệp của $m$, có thêm khối độ dài | @sec:hmsg-carter-wegman |
| $(k, r)$ | điểm và phần tử đệm của mã xác thực đa thức | @sec:hmsg-carter-wegman |
| $H^s$ | hàm băm với khóa công khai $s$ | @sec:hmsg-collisions |
| $h^s$ | một hàm nén với khóa công khai $s$ | @sec:hmsg-merkle-damgard |
| $\mathrm{IV}$ | giá trị chuỗi đầu tiên, cố định | @sec:hmsg-merkle-damgard |
| $z_i$ | giá trị chuỗi sau $i$ bước | @sec:hmsg-merkle-damgard |
| $\mathrm{pad}(L)$ | các bit mà cấu trúc nối thêm vào một đầu vào $L$ bit | @sec:hmsg-merkle-damgard |
| $\mathrm{ipad}$ | byte 36 lặp lại cho đủ một khối, trong HMAC | @sec:hmsg-hmac-sponge |
| $\mathrm{opad}$ | byte 5c lặp lại cho đủ một khối, trong HMAC | @sec:hmsg-hmac-sponge |
| $r$ | tốc độ của một cấu trúc bọt biển | @sec:hmsg-hmac-sponge |
| $c$ | dung lượng của một cấu trúc bọt biển | @sec:hmsg-hmac-sponge |
| $v_{j,k}$ | giá trị của nút $k$ ở mức $j$ của một cây Merkle | @sec:hmsg-merkle-tree |
| $\pi_j$ | giá trị ở mức $j$ trong bằng chứng cho một lá | @sec:hmsg-merkle-tree |
| $J_0$ | khối bộ đếm đầu tiên của GCM, được tạo từ số dùng một lần | @sec:hmsg-authenticated |
| $H$ | điểm $E_K(0^{128})$ của mã xác thực của GCM | @sec:hmsg-authenticated |

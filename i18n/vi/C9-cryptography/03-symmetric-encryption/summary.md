---
title: "Tóm tắt"
source: content/C9-cryptography/03-symmetric-encryption/summary.md
source_hash: "6f21510d"
translator: agent
reviewed_by: ""
---

- Một mã dòng cộng một dãy đệm $G(k)$ được tính từ một khóa ngắn. Mã dòng an toàn cho một thông điệp nếu $G$ là một bộ sinh giả ngẫu nhiên an toàn (@prop:symc-stream-secure). Một thông điệp thứ hai dùng cùng dãy đệm cho $m \oplus m'$ (@eq:symc-two-time), nên mỗi thông điệp cần một số dùng một lần mới. ChaCha20 trộn trạng thái của nó bằng các phép cộng, các phép xor và các phép quay (@alg:symc-chacha20).
- Trong trò chơi chọn bản rõ, kẻ tấn công đặt lấy bản mã (@def:symc-cpa). Phép mã hóa không có lựa chọn ngẫu nhiên thất bại trong trò chơi đó (@prop:symc-deterministic). Một cặp cũng tốt như $q$ cặp, sai khác thừa số $q$ (@prop:symc-many).
- Một hàm giả ngẫu nhiên tại một đầu vào ngẫu nhiên cho độ an toàn CPA, với độ hao hụt $q(q-1)/2^{n+1}$ (@thm:symc-prf-encryption). Có một tấn công đến gần độ hao hụt này (@ex:symc-collision).
- AES có mười vòng, mỗi vòng bốn bước, với một khóa 128 bit (@alg:symc-aes). Hộp S của AES trải rộng mỗi hiệu, và không có phần tử nào lớn hơn 4 (@prop:symc-sbox). Ma trận của AES có số nhánh 5 (@prop:symc-mixcolumns).
- Mã hóa riêng từng khối sẽ để lộ các khối bằng nhau (@ex:symc-ecb). Chế độ bộ đếm và chế độ CBC có độ an toàn CPA với độ hao hụt cấp $\sigma^2/2^n$ (@thm:symc-ctr, @thm:symc-cbc). Vậy một khối 64 bit là quá ngắn (@ex:symc-sizes).
- Với các bản mã được chọn, kẻ tấn công còn yêu cầu các phép giải mã (@def:symc-cca). Không hệ mã nào chỉ cộng một dãy đệm vượt qua được trò chơi này (@prop:symc-malleable). Một bit câu trả lời về phần đệm giải mã được một khối CBC trong khoảng 2056 truy vấn (@alg:symc-padding-oracle).
- DES không còn được dùng vì khóa của DES chỉ có 56 bit. Mã hóa bằng hai khóa khiến kẻ tấn công tốn $2^{\kappa+1}$ lần gọi và một bảng lớn, chứ không phải $2^{2\kappa}$ lần gọi (@prop:symc-double). Tìm kiếm lượng tử làm giảm một nửa số mũ, nên một khóa 256 bit là lựa chọn thận trọng.
- Thám mã vi sai theo dõi một hiệu qua các vòng, vì các khóa vòng biến mất khỏi hiệu (@alg:symc-differential). Phương pháp này cần khoảng $1/p$ cặp với một vết có xác suất $p$.
- Mọi vết qua bốn vòng của AES đều có ít nhất là 25 hộp S hoạt động, nên xác suất của vết không vượt quá $2^{-150}$ (@prop:symc-active-boxes).
- Một cột và ảnh của nó qua MixColumns tạo thành một từ mã của một mã MDS độ dài 8. Khoảng cách tối thiểu 5 của mã này là số nhánh (@prop:symc-branch-code).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x \lll s$ | phép quay một xâu 32 bit đi $s$ vị trí | @sec:symc-opening |
| $F_k$ | một hàm có khóa, ở đây là một hàm giả ngẫu nhiên với khóa $k$ | @sec:symc-cpa |
| $n$, $\kappa$ | độ dài khối và độ dài khóa của một mã khối | @sec:symc-aes |
| $E_k$ | hoán vị của các khối mà một mã khối $E$ cho ứng với khóa $k$ | @sec:symc-aes |
| $M$ | ma trận của MixColumns trong AES | @sec:symc-aes |
| $S$ | một hộp S | @sec:symc-aes |
| $\operatorname{wt}(u)$ | số phần tử khác 0 của $u$ | @sec:symc-aes |
| $c_1 \,\|\, c_2$ | hai xâu viết nối tiếp nhau | @sec:symc-modes |
| $\nu$ | độ dài của số dùng một lần trong chế độ bộ đếm | @sec:symc-modes |
| $\sigma$ | số khối của mọi thông điệp cộng lại | @sec:symc-modes |
| $\bot$ | câu trả lời của $\mathrm{Dec}$ cho một xâu không phải là bản mã đúng | @sec:symc-cca |
| $D_S(a, b)$ | số các $x$ với $S(x \oplus a) \oplus S(x) = b$ | @sec:symc-differential |

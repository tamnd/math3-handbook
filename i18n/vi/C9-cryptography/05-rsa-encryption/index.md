---
title: "RSA"
source: content/C9-cryptography/05-rsa-encryption/index.md
source_hash: "396d0df3"
translator: agent
reviewed_by: ""
---

Hai người chưa bao giờ gặp nhau muốn có chung một bí mật, và mọi thông điệp giữa họ đều đi qua một đường truyền công khai. Mọi hệ mã của Chương 1 đến Chương 4 đều bắt đầu bằng một khóa mà hai bên đã có sẵn. Khóa đầu tiên đó từ đâu ra? Năm 1976, Diffie và Hellman đề xuất một câu trả lời: tách khóa thành hai phần [@diffie1976]. Một phần dùng để khóa, phần kia dùng để mở. Ai cũng có thể nhận cái khóa, và chỉ chủ của cái khóa mới mở được nó. Một năm sau, Rivest, Shamir và Adleman tìm ra một cái khóa như vậy trong các số nguyên [@rivest1978]. Nâng một số lên lũy thừa $e$ theo môđun $N = pq$, và chỉ người biết $p$ và $q$ mới đảo ngược được phép lũy thừa này.

::: figure fig:rsac-hybrid {fig=c9-rsac-hybrid width=0.9}
Cách một thông điệp đi dưới một khóa công khai. Bên gửi rút một khóa mới $k$ cho một hệ mã đối xứng và khóa $k$ bằng khóa công khai $pk$ của bên nhận. Thông điệp được mã hóa dưới $k$. Bên nhận mở phần thứ nhất bằng khóa bí mật $sk$, rồi mở phần thứ hai bằng $k$. @sec:rsac-hybrid chứng minh rằng cặp này an toàn như hai phần của nó.
:::

Các phép toán với khóa công khai chạy chậm, nên cái khóa chỉ giữ một khóa ngắn, và một hệ mã đối xứng của Chương 3 mang thông điệp, như @fig:rsac-hybrid cho thấy.

F1 chỉ ra rằng cái khóa hoạt động: phép giải mã trả lại thông điệp. Chương này hỏi cái khóa có an toàn không, và “an toàn” ở đây có nghĩa là gì. Câu trả lời có hai phần. Phần thứ nhất là một định nghĩa: các trò chơi của Chương 3, chơi với một khóa công khai. Phần thứ hai là một giả thiết: khó đảo ngược ánh xạ lũy thừa nếu không biết các nhân tử. Ánh xạ lũy thừa thuần túy, gọi là RSA dạng sách giáo khoa, không thỏa mãn định nghĩa. Ba cách dựng trong chương có kèm chứng minh. Hệ mã hóa lai an toàn như hai phần của nó. Một cơ chế băm một điểm ngẫu nhiên nằm dưới phép lũy thừa RSA thì an toàn khi bài toán RSA khó. Hệ mật Goldwasser-Micali an toàn khi khó nhận ra các bình phương. Ta chỉ ra điều này bằng các cuộc tấn công trên những số nhỏ dùng làm ví dụ, và mỗi cuộc tấn công cho thấy vì sao cần một định nghĩa hay một tham số.

Mọi ví dụ của chương dùng một khóa mẫu. Môđun là $N = 1019 \cdot 1013 = 1032247$, và khóa này cùng thông điệp của nó trở lại trong mọi mục. Các số này nhỏ, để bạn có thể kiểm tra từng bước bằng tay hoặc bằng vài dòng mã. Các môđun thực tế có ít nhất là 2048 bit.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa một hệ mã hóa khóa công khai và độ an toàn của nó trước tấn công chọn bản rõ và chọn bản mã, và chứng minh rằng một thông điệp thách đấu là đủ;
- dựng một hệ mã hóa lai từ một cơ chế đóng gói khóa và một hệ mã đối xứng, và chứng minh độ an toàn của hệ mã hóa này từ độ an toàn của hai phần;
- phát biểu bài toán RSA, và tính các nhân tử của $N$ từ một cặp số mũ $e$ và $d$;
- giải thích vì sao RSA sách giáo khoa không an toàn, và khôi phục một thông điệp được gửi cho ba người dùng với $e = 3$;
- tìm một số mũ bí mật nhỏ từ liên phân số của $e/N$, và chứng minh rằng phương pháp này đúng;
- chứng minh rằng RSA cùng với một tiên tri ngẫu nhiên cho một cơ chế đóng gói khóa an toàn trước tấn công chọn bản mã, và phát biểu OAEP cùng kết quả về nó;
- chứng minh rằng việc đảo ngược phép bình phương theo môđun $N$ khó ít nhất bằng việc phân tích $N$, và chứng minh độ an toàn của hệ mật Goldwasser-Micali;
- phân tích một số nhỏ bằng sàng bậc hai, và tìm một ước của $N$ từ cấp của một phần tử khả nghịch.

## Kiến thức cần có

Từ F1 bạn cần [[rsa|RSA]] và chứng minh tính đúng của nó (@prop:pc-rsa-correct), [[euler-phi|hàm Euler]] và [[chinese-remainder-theorem|định lý phần dư Trung Hoa]]. Từ T1 bạn cần ánh xạ phần dư Trung Hoa (@thm:zn-crt-map), [[modular-exponentiation|phép lũy thừa nhanh]] theo môđun $N$ (@alg:zn-power-mod), cấp của một phần tử khả nghịch và [[carmichael-function|hàm Carmichael]] $\lambda_C(N)$ (@def:ord-order, @def:ord-carmichael), các [[quadratic-residue|thặng dư bậc hai]] theo môđun $N$ (@prop:qres-mod-n-count) và [[jacobi-symbol|ký hiệu Jacobi]] (@def:rcp-jacobi). Bạn cũng cần các [[cf-convergent|phân số hội tụ]] của liên phân số (@def:cfr-convergent, @thm:cfr-recurrence), và các [[smooth-number|số trơn]] cùng các phương pháp phân tích ra thừa số của T1 (@alg:prt-pollard-rho). Từ Chương 1 của tập này bạn cần các [[security-game|trò chơi an toàn]] (@def:secd-game), [[adversary-advantage|lợi thế]] (@def:secd-advantage, @prop:secd-two-forms), các [[negligible-function|hàm không đáng kể]] (@def:secd-negligible) và các [[security-reduction|phép quy dẫn]] (@def:secd-reduction). Từ Chương 3 bạn cần độ an toàn trước tấn công chọn bản rõ và trước tấn công chọn bản mã của một hệ mã đối xứng. Từ Chương 4 bạn cần [[random-oracle-model|mô hình tiên tri ngẫu nhiên]] (@def:hmsg-random-oracle), chỉ cho @sec:rsac-padding.

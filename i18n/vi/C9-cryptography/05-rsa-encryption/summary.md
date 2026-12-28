---
title: "Tóm tắt"
source: content/C9-cryptography/05-rsa-encryption/summary.md
source_hash: "f0f24b8a"
translator: agent
reviewed_by: ""
---

- Một hệ mã hóa khóa công khai có một khóa công khai $pk$ để mã hóa và một khóa bí mật $sk$ để giải mã (@def:rsac-public-key-encryption). Độ an toàn của hệ được định nghĩa bằng các trò chơi chọn bản rõ và chọn bản mã (@def:rsac-pke-security). Kẻ tấn công có $pk$, nên có thể tự mã hóa, và một hệ mã không có lựa chọn ngẫu nhiên sẽ thất bại (@prop:rsac-deterministic). Một bản mã thách đấu cũng tốt như $t$ bản mã thách đấu, sai khác một thừa số $t$ (@prop:rsac-one-message).
- Một cơ chế đóng gói khóa gửi đi một khóa mới, và một hệ mã đối xứng mang thông điệp dưới khóa đó (@def:rsac-kem). Cặp này có độ an toàn CCA khi cả hai nửa đều có độ an toàn CCA, với mức mất mát của @eq:rsac-hybrid-bound (@thm:rsac-hybrid).
- Nếu $ed \equiv 1 \pmod{\lambda_C(N)}$, thì $x \mapsto x^e$ là một hoán vị của $\mathbb{Z}/N\mathbb{Z}$ với ánh xạ ngược $y \mapsto y^d$ (@lem:rsac-carmichael). Giả thiết RSA nói rằng khó đảo ngược hoán vị này tại một phần tử khả nghịch phân phối đều nếu không có $d$ (@def:rsac-rsa-problem). Việc tìm $d$ khó ít nhất bằng việc phân tích $N$: cặp $e, d$ cho các nhân tử sau trung bình nhiều nhất là hai vòng lặp của @alg:rsac-factor-from-d (@thm:rsac-factor-from-d).
- RSA sách giáo khoa, $c = m^e \bmod N$, thất bại trong cả hai trò chơi: hệ mã này không có lựa chọn ngẫu nhiên, để lộ ký hiệu Jacobi của $m$, và dễ bị biến đổi (@prop:rsac-textbook-fails). Với $e = 3$, một thông điệp được gửi cho ba người dùng sẽ bị tìm ra bằng định lý phần dư Trung Hoa và một phép lấy căn bậc ba (@prop:rsac-broadcast).
- Nếu $q < p < 2q$ và $d < N^{1/4}/3$, thì $k/d$ là một phân số hội tụ của $e/N$, trong đó $ed = 1 + k\varphi(N)$ (@thm:rsac-wiener), nên khóa công khai cho $d$ và các nhân tử (@alg:rsac-wiener). Phương pháp của Coppersmith tìm các nghiệm nhỏ của một đa thức theo môđun $N$ (@prop:rsac-coppersmith), nên với $e = 3$, một thông điệp có dạng đã biết và có ít hơn một phần ba số bit chưa biết thì không được bảo vệ.
- Cơ chế RSA mã hóa một phần tử khả nghịch phân phối đều $x$ thành $c = x^e \bmod N$ và lấy khóa $H(x)$. Với một tiên tri ngẫu nhiên $H$, cơ chế này có độ an toàn CCA, không mất mát: một kẻ tấn công cho một thuật toán giải bài toán RSA có lợi thế ít nhất bằng lợi thế của kẻ tấn công (@thm:rsac-rsa-kem). OAEP đệm một thông điệp bằng $k_1$ số 0 và $k_0$ bit ngẫu nhiên qua hai vòng với các máy tiên tri $G$ và $H$ (@eq:rsac-oaep). RSA-OAEP có độ an toàn CCA trong mô hình tiên tri ngẫu nhiên dưới giả thiết RSA, với một cận mất một bình phương (@prop:rsac-oaep).
- Phần đệm của PKCS #1 v1.5 không an toàn trước tấn công chọn bản mã. Một máy tiên tri chỉ cho biết một bản mã có giải mã thành một khối $\texttt{00 02} \ldots$ đúng khuôn dạng hay không sẽ cho toàn bộ khối đó, bằng @alg:rsac-bleichenbacher. Bên nhận không được đưa ra câu trả lời như vậy; OAEP và cơ chế RSA của @thm:rsac-rsa-kem được xây dựng với các chứng minh bao quát mọi truy vấn.
- Với phép bình phương theo môđun $N = pq$, một căn bậc hai của một bình phương phân phối đều cho một nhân tử với xác suất ít nhất là $\frac12$ (@thm:rsac-rabin). Cùng phép quy dẫn đó phá được hệ mật Rabin bằng các truy vấn giải mã: mỗi truy vấn cho các nhân tử với xác suất ít nhất là $\frac12$ (@pit:rsac-rabin-cca).
- Hệ mật Goldwasser-Micali mã hóa một bit thành $z^b x^2 \bmod N$ (@def:rsac-goldwasser-micali). Hệ này có độ an toàn CPA dưới giả thiết thặng dư bậc hai: một kẻ tấn công cho một bộ phân biệt có lợi thế bằng một nửa lợi thế của kẻ tấn công (@thm:rsac-goldwasser-micali).
- Sàng bậc hai thu thập các giá trị trơn $Q(x) = x^2 - N$ và ghép chúng thành một đồng dư thức $X^2 \equiv Y^2 \pmod N$ bằng đại số tuyến tính theo môđun 2 (@alg:rsac-quadratic-sieve). Thời gian theo lập luận kinh nghiệm của sàng bậc hai là $L(N)^{1 + o(1)}$. Sàng trường số nhanh hơn, với số mũ $(\ln N)^{1/3} (\ln \ln N)^{2/3}$ của @eq:rsac-nfs-cost.
- Cấp của một phần tử khả nghịch phân phối đều cho một nhân tử của $N$ với xác suất ít nhất là $\frac12$ (@prop:rsac-order-factoring). Thuật toán của Shor tìm cấp trên một máy tính lượng tử trong thời gian đa thức, nên một máy tính như vậy sẽ phân tích được $N$ và phá được RSA.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ | một hệ mã hóa khóa công khai, với các thuật toán sinh khóa, mã hóa và giải mã | @sec:rsac-opening |
| $pk$ | khóa công khai của một hệ mã hóa khóa công khai | @sec:rsac-opening |
| $sk$ | khóa bí mật của một hệ mã hóa khóa công khai | @sec:rsac-opening |
| $\mathcal{M}_{pk}$ | tập hữu hạn các thông điệp mà khóa công khai $pk$ xác định | @sec:rsac-opening |
| $(\mathrm{Gen}, \mathrm{Encaps}, \mathrm{Decaps})$ | một cơ chế đóng gói khóa, với các thuật toán sinh khóa, đóng gói và mở gói | @sec:rsac-hybrid |
| $\mathrm{GenRSA}$ | bộ sinh khóa của RSA, trả về một môđun $N = pq$ và các số mũ $e$ và $d$ | @sec:rsac-assumption |
| $G, H$ | hai tiên tri ngẫu nhiên của OAEP, với $k_0$ và $k - k_0$ bit đầu vào, trong đó $k_0$ là số bit ngẫu nhiên | @sec:rsac-padding |
| $B$ | số $256^{k-2}$ với một môđun $k$ byte, trong cuộc tấn công lên phần đệm của PKCS #1 v1.5 | @sec:rsac-padding |
| $J_N$ | tập các phần tử khả nghịch theo môđun $N$ có ký hiệu Jacobi bằng $1$ | @sec:rsac-rabin |
| $QR_N$ | tập các bình phương trong các phần tử khả nghịch theo môđun $N$ | @sec:rsac-rabin |
| $Q(x)$ | giá trị $x^2 - N$ của sàng bậc hai tại $x$ | @sec:rsac-factoring |
| $L(N)$ | hàm $\exp(\sqrt{\ln N \, \ln \ln N})$ trong chi phí phân tích $N$ ra thừa số | @sec:rsac-factoring |

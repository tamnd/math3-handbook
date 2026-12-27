---
title: "Tóm tắt"
source: content/C9-cryptography/11-post-quantum/summary.md
source_hash: "737b606f"
translator: agent
reviewed_by: ""
---

- Một kẻ tấn công có thể ghi lại các bản mã ngay bây giờ và đọc chúng khi có máy tính lượng tử, nên trao đổi khóa phải thay đổi trước tiên. Các tiêu chuẩn FIPS 203, 204 và 205 ngày 13 tháng 8 năm 2024 đưa ra ML-KEM, ML-DSA và SLH-DSA, mỗi lược đồ ở một vài hạng trong năm hạng an toàn.
- Vành $R_q = \mathbb{Z}_q[X]/(X^n + 1)$ với $n$ là một lũy thừa của 2 có một phép nhân đổi dấu các số hạng vòng lại (@def:pqcs-ring, @eq:pqcs-negacyclic). Một tích là một ma trận phản vòng nhân với một vectơ, nhưng chỉ cần lưu $n$ số. Đa thức $X^n + 1$ là đa thức chia đường tròn $\Phi_{2n}$.
- Module-LWE yêu cầu phân biệt $b = sA + e$ trên $R_q$ với một vectơ phân phối đều (@def:pqcs-module-lwe). Đó là LWE với một khuôn mẫu trong ma trận, và với các tham số thích hợp, giải được bài toán này thì giải được các bài toán trên dàn môđun trong trường hợp xấu nhất (@prop:pqcs-module-worst-case).
- Nếu $q \equiv 1 \pmod{2n}$ thì phép lấy giá trị tại các nghiệm của $X^n + 1$ là một đẳng cấu từ $R_q$ lên $\mathbb{Z}_q^n$ (@thm:pqcs-ntt). Các phép bướm tính đẳng cấu này với $(n/2) \log_2 n$ phép nhân (@alg:pqcs-ntt).
- Theo môđun 3329, số 17 có cấp 256 và không có phần tử nào có cấp 512, nên $X^{256} + 1$ là tích của 128 nhân tử bất khả quy bậc 2 (@prop:pqcs-kyber-split). Theo môđun 8380417, đa thức này phân tích được thành các nhân tử bậc nhất.
- K-PKE là lược đồ của Regev trên $R_q$, với các bí mật nhỏ và các bản mã được làm tròn (@def:pqcs-k-pke). Lược đồ giải mã đúng khi mỗi hệ số của nhiễu có $\lvert N_i \rvert \le 831$, và với ML-KEM-768 lược đồ thất bại với xác suất $2^{-164.8}$ (@prop:pqcs-correctness). Module-LWE làm cho lược đồ an toàn trước tấn công chọn bản rõ (@thm:pqcs-pke-secure).
- ML-KEM đặt K-PKE vào bên trong phép biến đổi nêu ở gạch đầu dòng tiếp theo (@alg:pqcs-ml-kem). Với ML-KEM-768, khóa có 1184 byte và bản mã có 1088 byte.
- Phép biến đổi của Fujisaki và Okamoto suy ra các đồng xu từ thông điệp, mã hóa lại khi mở gói, và bác bỏ ngầm bằng một khóa giả ngẫu nhiên bí mật (@def:pqcs-fo). Trong mô hình tiên tri ngẫu nhiên, phép biến đổi này biến độ an toàn trước tấn công chọn bản rõ thành độ an toàn trước tấn công chọn bản mã, với phần mất mát của @eq:pqcs-fo-bound (@thm:pqcs-fujisaki-okamoto).
- Khi không có lần mã hóa thứ hai, một bản mã ElGamal bị sửa đổi làm cho phép mở gói để lộ khóa thách đấu (@prop:pqcs-reaction-attack).
- Một câu trả lời $y + c s$ với các hệ số nguyên nhỏ làm lộ khóa. Nếu người ký chỉ giữ các câu trả lời trong một tập $S$ với $S - v \subseteq Y$ với mọi độ dời $v$, thì câu trả lời được giữ có phân phối đều trên $S$ và số lần thử có phân phối hình học, bất kể khóa là gì (@thm:pqcs-aborts). Cách làm này là Fiat-Shamir có hủy.
- ML-DSA ký theo cách này trên $R_q$ (@alg:pqcs-ml-dsa). Khóa công khai chỉ chứa các bit cao $t_1$ của $t$, và các gợi ý cho phép bên kiểm tra dựng lại các bit cao của $w$ (@prop:pqcs-rounding, @prop:pqcs-ml-dsa-correct). Với ba bộ, một chữ ký cần trung bình khoảng 4.25, 5.1 và 3.85 lần thử. ML-DSA-44 có khóa công khai 1312 byte và chữ ký 2420 byte.
- SLH-DSA chỉ dựa vào một hàm băm. Một siêu cây gồm các cây Merkle ký một khóa FORS, một lược đồ dùng vài lần được chọn theo giá trị băm của thông điệp (@def:pqcs-hypertree, @def:pqcs-fors, @alg:pqcs-fors). Một chữ ký có $(1 + k(1 + a) + h + d(2n + 3)) n$ byte, từ 7856 đến 49856 byte (@prop:pqcs-slh-sizes).
- Vào tháng 12 năm 2026, phép trao đổi khóa lai X25519MLKEM768 gửi 1216 byte theo một chiều và 1120 byte theo chiều kia. FN-DSA, xuất phát từ Falcon, đang được phát triển thành FIPS 206, và HQC, dựa trên mã, đã được chọn vào tháng 3 năm 2025.
- Giải mã một mã tuyến tính ngẫu nhiên là một bài toán khó thứ hai. McEliece giấu một mã Goppa sau một cơ sở ngẫu nhiên, và lược đồ của ông cần một phép biến đổi thuộc loại của @def:pqcs-fo. Một mẫu của LWE là một từ của mã $C_A$ cộng thêm một lỗi nhỏ, và một nghiệm của SIS là một từ ngắn của mã đối ngẫu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_q$ | vành $\mathbb{Z}_q[X]/(X^n + 1)$, với $n$ là một lũy thừa của 2 và $q \ge 2$ | @sec:pqcs-module-lwe |
| $\psi$ | một phần tử cấp $2n$ trong $\mathbb{Z}_q$ | @sec:pqcs-ntt |
| $\mathrm{NTT}(a)$ | các giá trị của $a \in R_q$ tại các nghiệm $\psi, \psi^3, \dots, \psi^{2n-1}$ | @sec:pqcs-ntt |
| $\mathrm{BitRev}_L(i)$ | số có $L$ chữ số nhị phân là các chữ số của $i$ theo thứ tự ngược lại | @sec:pqcs-ntt |
| $B_\eta$ | phân phối nhị thức căn giữa trên $\{-\eta, \dots, \eta\}$, tức là phân phối của một tổng gồm $\eta$ hiệu của hai bit phân phối đều | @sec:pqcs-ml-kem |
| $\mathrm{Compress}_d(x)$ | phép làm tròn $x \in \mathbb{Z}_q$ về $d$ bit, cho bởi $\lceil 2^d x/q \rfloor \bmod 2^d$ | @sec:pqcs-ml-kem |
| $\mathrm{Decompress}_d(y)$ | ánh xạ ngược từ $d$ bit về $\mathbb{Z}_q$, cho bởi $y \mapsto \lceil q y/2^d \rfloor$ | @sec:pqcs-ml-kem |
| $d_u$, $d_v$ | số bit của một hệ số của $u$ và của $v$ trong một bản mã của ML-KEM | @sec:pqcs-ml-kem |
| $\delta$ | xác suất thất bại của một hệ mã hóa | @sec:pqcs-fo |
| $\mathrm{FO}[\mathrm{PKE}]$ | cơ chế đóng gói khóa mà phép biến đổi tạo ra từ $\mathrm{PKE}$ | @sec:pqcs-fo |
| $\gamma$, $\beta$ | cận của số dùng một lần và cận của độ dời $c s$ trong bước loại bỏ của ML-DSA | @sec:pqcs-ml-dsa |
| $\gamma_1$ | cận của các hệ số của số dùng một lần $y$ của ML-DSA | @sec:pqcs-ml-dsa |
| $\gamma_2$ | một nửa bước của các bit cao của ML-DSA | @sec:pqcs-ml-dsa |
| $\mathrm{HighBits}(r)$ | phần cao $r_1$ của $r \in \mathbb{Z}_q$ trong $r = 2\gamma_2 r_1 + r_0$ theo môđun $q$ với $-\gamma_2 \le r_0 \le \gamma_2$, trong ML-DSA | @sec:pqcs-ml-dsa |
| $\mathrm{len}$ | số dây của một khóa dùng một lần của SLH-DSA, bằng $2n + 3$ | @sec:pqcs-slh-dsa |
| $n$, $h$, $d$, $h'$, $a$, $k$ | số byte của một giá trị băm, chiều cao của siêu cây, số tầng, chiều cao của một cây, chiều cao của một cây FORS và số cây FORS của SLH-DSA | @sec:pqcs-slh-dsa |

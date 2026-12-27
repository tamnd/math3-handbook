---
title: "Tóm tắt"
source: content/C9-cryptography/02-pseudorandomness/summary.md
source_hash: "8f6da939"
translator: agent
reviewed_by: ""
---

- Các bộ sinh tuyến tính dự đoán được: $2n$ số hạng của một hệ thức truy hồi tuyến tính cấp $n$ cho mọi số hạng về sau (@prop:owfn-linear-fails). Một bộ sinh giả ngẫu nhiên an toàn là một bộ sinh mà không bộ phân biệt hiệu quả nào tách được khỏi phân phối đều (@def:owfn-prg).
- Một hàm một chiều dễ tính và khó nghịch đảo trên các đầu vào ngẫu nhiên (@def:owfn-one-way). Phép bình phương hoán vị các bình phương modulo $N = pq$ với $p \equiv q \equiv 3 \pmod 4$ (@prop:owfn-squares).
- Bit $\langle x, r \rangle$ là lõi cứng của $(f(x), r)$ khi $f$ là một chiều (@thm:owfn-goldreich-levin). Bộ giải mã đoán $\ell$ tích và dùng $2^\ell - 1$ xâu độc lập từng đôi (@alg:owfn-goldreich-levin).
- Một hoán vị một chiều cùng với một bit lõi cứng cho một bộ sinh thêm được một bit (@thm:owfn-prg-permutation), và một chuỗi $\ell$ bước cho thêm $\ell$ bit với độ hao hụt $\ell$ (@prop:owfn-stretch).
- Một bộ sinh là an toàn đúng khi không bộ dự đoán hiệu quả nào tìm được bit kế tiếp, với độ hao hụt $\ell$ (@thm:owfn-next-bit).
- Bộ sinh Blum-Blum-Shub đưa ra các bit thấp của các lần bình phương lặp lại modulo $N$ (@def:owfn-bbs), và một bộ dự đoán sẽ quyết định được các bình phương trong $J_N$ (@prop:owfn-bbs).
- Cây GGM biến một bộ sinh nhân đôi đầu vào của nó thành một hàm giả ngẫu nhiên trên các xâu $n$ bit, với độ hao hụt $qn$ (@thm:owfn-ggm). Mọi đầu vào cần có cùng độ dài.
- Một hoán vị ngẫu nhiên và một hàm ngẫu nhiên trên $N$ điểm khác nhau không quá $q(q-1)/(2N)$ sau $q$ truy vấn (@lem:owfn-switching).
- Một vòng Feistel là một song ánh với mọi hàm vòng (@prop:owfn-feistel). Một vòng và hai vòng đều thất bại (@prop:owfn-two-rounds), còn ba vòng với các hàm giả ngẫu nhiên độc lập cho một hoán vị giả ngẫu nhiên (@thm:owfn-luby-rackoff).
- Hàm một chiều, bộ sinh an toàn, hàm giả ngẫu nhiên và hoán vị giả ngẫu nhiên là tương đương với nhau khi làm giả thiết (@sec:owfn-luby-rackoff). Một mũi tên, @prop:owfn-hill, được phát biểu mà không chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G$ | một bộ sinh giả ngẫu nhiên, giãn một hạt giống $\lambda$ bit thành $\ell(\lambda)$ bit | @sec:owfn-opening |
| $\ell$ | độ giãn của một bộ sinh, độ dài đầu ra của nó với một hạt giống $\lambda$ bit | @sec:owfn-opening |
| $\mathcal{D}$ | một bộ phân biệt, một thuật toán thấy một mẫu và trả về một bit | @sec:owfn-opening |
| $Q_N$ | tập các bình phương của các phần tử khả nghịch modulo $N$ | @sec:owfn-one-way |
| $\langle x, r \rangle$ | tích trong modulo 2 của hai xâu $n$ bit | @sec:owfn-hard-core |
| $\mathcal{P}$ | một bộ dự đoán, kẻ tấn công của phép thử bit kế tiếp | @sec:owfn-next-bit |
| $J_N$ | tập các phần tử khả nghịch modulo $N$ có ký hiệu Jacobi bằng 1 | @sec:owfn-next-bit |
| $F_k$ | hàm có khóa $F$ với khóa $k$, một ánh xạ từ các xâu $n$ bit tới các xâu $m$ bit | @sec:owfn-functions |
| $\Phi_f$ | vòng Feistel $(L, R) \mapsto (R, L \oplus f(R))$ với hàm vòng $f$ | @sec:owfn-permutations |

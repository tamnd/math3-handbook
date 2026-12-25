---
title: Tóm tắt
source: content/T4-elliptic-curves/07-cryptography/summary.md
source_hash: "c7ad42d0"
translator: agent
reviewed_by: ""
---

- Bài toán lôgarit rời rạc trong $E(\mathbb{F}_p)$ hỏi $k$ sao cho $Q = kG$ (@def:eccr-dlp). Diffie-Hellman trên một đường cong chia sẻ điểm $abG$ (@def:eccr-ecdh).
- Phương pháp nhân đôi và cộng tính $nP$ với nhiều nhất $2 \log_2 n$ phép toán nhóm (@alg:eccr-double-add, @prop:eccr-double-add-cost). Các chữ số có dấu (@eq:eccr-naf) làm cho trung bình cứ ba chữ số có một chữ số khác không. Tọa độ Jacobi tránh được các phép nghịch đảo (@eq:eccr-jacobian-double). Thang Montgomery thực hiện một phép cộng và một phép nhân đôi cho mỗi chữ số (@alg:eccr-ladder, @prop:eccr-ladder-correct).
- Phương pháp bước nhỏ bước lớn và phương pháp rho giải bài toán lôgarit rời rạc trong khoảng $\sqrt{n}$ bước (@thm:eccr-rho-bound). Pohlig-Hellman quy nó về các ước nguyên tố của $n$ (@prop:eccr-pohlig-hellman), nên $n$ nên là số nguyên tố. Các đường cong 256 bit tương đương các môđun RSA 3072 bit.
- Phương pháp của Lenstra tính $B!P$ trên các đường cong ngẫu nhiên modulo $n$ (@alg:eccr-ecm). Nó dừng với một phép nghịch đảo thất bại, và do đó hầu như luôn cho một ước thực sự, khi cấp của $P$ modulo $p$ chia hết $B!$ (@thm:eccr-ecm-works). Nó tách $455839 = 599 \cdot 761$ tại $8!P$. Một giai đoạn thứ hai (@eq:eccr-stage-two) cho phép một số nguyên tố lớn hơn trong cấp. Thời gian của nó là $L_p[1/2, \sqrt{2}]$ (@eq:eccr-subexp).
- Cho $\gcd(N, 6) = 1$, cho $4a^3 + 27b^2$ nguyên tố cùng nhau với $N$, và cho $q > (N^{1/4} + 1)^2$ là số nguyên tố. Nếu $P' = (m/q)P$ là điểm afin và $qP' = O$, với mọi phép nghịch đảo đều tồn tại, thì $N$ là số nguyên tố (@thm:eccr-ecpp). Một chuỗi các bước như vậy là một chứng chỉ tính nguyên tố.
- ECDSA ký với $r = x(kG)$ và $s = k^{-1}(h + rd)$ (@def:eccr-ecdsa, @prop:eccr-ecdsa-correct). Một số dùng một lần bị lặp lại làm lộ khóa (@prop:eccr-nonce-reuse). P-256 và Curve25519 là các đường cong đang được dùng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L_x[\alpha, c]$ | hàm dưới mũ $\exp\bigl((c + o(1)) (\ln x)^\alpha (\ln \ln x)^{1 - \alpha}\bigr)$ | @sec:eccr-ecm |

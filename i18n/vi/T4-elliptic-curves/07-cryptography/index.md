---
title: Mật mã đường cong eliptic và thuật toán phân tích thừa số của Lenstra
source: content/T4-elliptic-curves/07-cryptography/index.md
source_hash: "56ba5a01"
translator: agent
reviewed_by: ""
---

Lấy điểm $G = (8, 4)$ trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$ và cộng nó với chính nó hết lần này đến lần khác. Các bội $2G = (91, 1)$, $3G = (89, 33)$, $4G = (21, 30)$ nhảy khắp lưới mà không theo một quy luật nào nhìn thấy được (@fig:eccr-opening). Bảy phép toán nhóm đưa $G$ tới $66G = (32, 28)$. Đi ngược từ $(32, 28)$ về số 66 thì có vẻ phải tìm kiếm.

::: figure fig:eccr-opening {fig=t4-eccr-opening width=0.95}
104 điểm afin của $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$, với mười bội đầu tiên $G, 2G, \dots, 10G$ của $G = (8, 4)$ được nối theo thứ tự và đánh số. Điểm $G$ có cấp 105, nên các bội của nó đi qua cả 105 điểm của nhóm, kể cả $O$.
:::

Khoảng cách giữa chiều thuận nhanh và chiều ngược chậm này là nền tảng của mật mã đường cong eliptic. Hai người có thể thỏa thuận công khai một điểm bí mật, và một người có thể ký một thông điệp mà ai cũng kiểm tra được. Các nhóm $E(\mathbb{F}_p)$ làm được điều này với khóa 256 bit, trong khi RSA cần 3072 bit.

Cũng luật nhóm ấy còn có công dụng thứ hai. Khi tính modulo một hợp số $n$, nó đổ vỡ đúng lúc gặp một ước của $n$. Lenstra biến sự đổ vỡ này thành một phương pháp phân tích thừa số, có tốc độ phụ thuộc vào ước nguyên tố nhỏ nhất của $n$. Công dụng thứ ba đi theo chiều ngược lại: một đường cong có một điểm cấp nguyên tố lớn chứng minh rằng một số là số nguyên tố.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu bài toán logarit rời rạc trên một đường cong, và chạy tay phép trao đổi Diffie-Hellman trên một đường cong trên một trường nhỏ;
- tính $nP$ bằng khoảng $2 \log_2 n$ phép toán nhóm, bằng phương pháp nhân đôi và cộng hoặc bằng thang Montgomery, và trong tọa độ Jacobi mà không cần phép nghịch đảo;
- giải các bài toán logarit rời rạc nhỏ bằng các bước nhỏ và bước lớn, bằng phương pháp rho và bằng Pohlig-Hellman, và giải thích các cỡ khóa;
- phân tích thừa số một số bằng phương pháp của Lenstra, và giải thích vì sao ước xuất hiện;
- kiểm tra một chứng chỉ tính nguyên tố gồm các đường cong eliptic;
- ký và xác minh bằng ECDSA, và khôi phục khóa bí mật từ hai chữ ký dùng cùng một số dùng một lần.

## Kiến thức cần có

Từ Chương 2, bạn cần luật nhóm (@def:glaw-group, @thm:glaw-group-law) với các công thức của nó (@prop:glaw-formulas) và nhóm $E(\mathbb{F}_5)$ của @prop:glaw-f5-cyclic. Từ Chương 6, bạn cần chặn Hasse (@thm:ecff-hasse), cấu trúc của $E(\mathbb{F}_p)$ (@thm:ecff-structure) và cách tìm cấp của điểm bằng các bước nhỏ và bước lớn (@alg:ecff-order). Từ T1, bạn cần [[modular-exponentiation|phép bình phương lặp]] (@alg:zn-power-mod, @prop:zn-power-cost), [[diffie-hellman|trao đổi khóa Diffie-Hellman]], [[baby-step-giant-step|phương pháp bước nhỏ bước lớn]] (@alg:ord-bsgs), các phương pháp $p - 1$ và rho của Pollard (@prop:prt-pollard-p-1, @prop:prt-rho-birthday) và phép thử Pocklington (@thm:prt-pocklington). Từ F1, bạn cần [[rsa|RSA]] (@prop:pc-rsa-correct).

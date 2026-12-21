---
title: Ghi chú
source: content/T4-elliptic-curves/07-cryptography/notes.md
source_hash: "b98e370b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Diffie và Hellman đề xuất việc trao đổi khóa công khai vào năm 1976, trong nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ [@diffie1976]. Miller [@miller1986] và Koblitz [@koblitz1987] độc lập đề xuất dùng các nhóm đường cong thay cho nó vào năm 1985. Miller chỉ ra rằng phương pháp tính chỉ số không có tương tự nào đã biết trên một đường cong.

Năm 1985 Lenstra tìm ra phương pháp đường cong eliptic để phân tích thừa số, và công bố nó vào năm 1987 [@lenstra1987]. Nó xuất phát từ phương pháp $p - 1$ của Pollard, với nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ được thay bằng một nhóm đường cong có cấp thay đổi. Montgomery làm cho nó thực dụng [@montgomery1987]. Ông đưa vào các đường cong $By^2 = x^3 + Ax^2 + x$ và thang trên các tọa độ $x$, cùng một giai đoạn thứ hai cho phép một số nguyên tố lớn trong cấp. Brent cũng đưa ra một giai đoạn thứ hai cho ECM, và phương pháp $p - 1$ của Pollard đã có sẵn một giai đoạn như vậy.

Goldwasser và Kilian công bố các chứng minh tính nguyên tố của họ vào năm 1986, và bài báo đầy đủ ra đời năm 1999 [@goldwasser1999]. Atkin và Morain thay việc đếm điểm bằng các đường cong có phép nhân phức, và phương pháp của họ chứng minh tính nguyên tố của những số có hàng nghìn chữ số [@atkin1993]. Bernstein thiết kế Curve25519 năm 2006 cho việc trao đổi khóa nhanh và an toàn [@bernstein2006]. Các đường cong NIST và ECDSA được quy định trong FIPS 186 [@fips1864]. FIPS 186-4 bị rút lại năm 2024 và được thay bằng FIPS 186-5, vẫn giữ P-256 và ECDSA.

## Đi tiếp từ đây

Chương 10 xây dựng các đường cong có phép nhân phức mà Atkin và Morain dùng, từ các đa thức lớp. Chương 12 quay lại các hàm $L$, vốn không liên quan gì tới $L_x[\alpha, c]$ của chương này. C9 phát triển mật mã học một cách đầy đủ: các chứng minh an toàn, các cặp ghép, và các tấn công bằng máy tính lượng tử. Thuật toán Shor giải bài toán logarit rời rạc trên một đường cong trong thời gian đa thức trên máy tính lượng tử, nên các đường cong, cũng như RSA, đang được thay bằng các lược đồ dựa trên lưới.

## Sách khác

[@washington2008, Chapters 5 to 7] trình bày logarit rời rạc trên đường cong, các tấn công vào nó bằng cặp ghép Weil, ECM và ECPP, ở mức độ của chương này. [@crandall2005, Chapter 7] trình bày ECM, ECPP và số học nhanh từ phía tính toán, với nhiều chi tiết cài đặt. [@knuth1997, Section 3.1] phân tích các ánh xạ ngẫu nhiên, và do đó phương pháp rho.

Trong Mathlib [@mathlib2026], các điểm của một đường cong tạo thành `WeierstrassCurve.Affine.Point`, một `AddCommGroup`, nên $nP$ là `n • P` với `nsmul`. Tọa độ Jacobi là `WeierstrassCurve.Jacobian.Point`. Các định lý về ECM và ECPP của chương này chưa có trong Mathlib.

## Liên kết

T1, Chương 1 cho phép bình phương lặp (@alg:zn-power-mod). T1, Chương 2 cho Diffie-Hellman trong $(\mathbb{Z}/p\mathbb{Z})^\times$ và phương pháp bước nhỏ bước lớn (@alg:ord-bsgs). T1, Chương 11 cho các phương pháp $p - 1$ và rho của Pollard (@alg:prt-pollard-p-1, @alg:prt-pollard-rho) và phép thử Pocklington (@thm:prt-pocklington). F1, Chương 9 cho RSA (@prop:pc-rsa-correct). D12 đo thời gian chạy trên máy RAM theo từ, như Mục 7.7 sử dụng. C9 là tập sau về mật mã học.

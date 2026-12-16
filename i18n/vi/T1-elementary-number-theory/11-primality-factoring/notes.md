---
title: Ghi chú
source: content/T1-elementary-number-theory/11-primality-factoring/notes.md
source_hash: "2e93a04c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1820, Sarrus tìm ra rằng 341 là một số giả nguyên tố cơ sở 2, trái với niềm tin cũ rằng $2^{n-1} \equiv 1 \pmod n$ đánh dấu các số nguyên tố [@sarrus1820]. Korselt phát biểu tiêu chuẩn của ông năm 1899 [@korselt1899], và Carmichael tìm ra 561 cùng các ví dụ khác năm 1910 [@carmichael1910]. Năm 1994, Alford, Granville và Pomerance chứng minh rằng có vô hạn số Carmichael [@alford1994].

Năm 1876, Lucas chứng minh bằng tay rằng $M_{127}$ là số nguyên tố, và công trình năm 1878 của ông chứa phép thử cho $n$ khi đã phân tích $n - 1$ và phép thử cho các số Mersenne [@lucas1878]. Pépin đưa ra phép thử của ông cho các số Fermat năm 1877 [@pepin1877]. Lehmer đưa phép thử Mersenne về dạng cuối cùng năm 1930 [@lehmer1930], và Robinson chạy nó trên máy tính năm 1952. Phép thử Pocklington ra đời năm 1914 [@pocklington1914].

Các phép thử dùng cơ sở ngẫu nhiên xuất hiện vào những năm 1970. Phép thử của Miller năm 1976 là tất định nếu giả thuyết Riemann tổng quát đúng [@miller1976]. Solovay và Strassen công bố phép thử của họ năm 1977 [@solovay1977], và Rabin và Monier chứng minh chặn một phần tư năm 1980 [@rabin1980; @monier1980]. Jaeschke, và sau đó Sorenson và Webster, tìm ra các số giả nguyên tố mạnh nhỏ nhất theo các cơ sở nguyên tố đầu tiên [@jaeschke1993; @sorenson2017]. Năm 2002, Agrawal, Kayal và Saxena tìm ra một phép thử tất định trong thời gian đa thức [@agrawal2004].

Pollard đưa ra phương pháp $p - 1$ năm 1974 và phương pháp rho năm 1975 [@pollard1974; @pollard1975]. Sàng bậc hai của Pomerance và sàng trường số của những năm 1990 theo sau, như Pomerance kể lại trong [@pomerance1996]. Rivest, Shamir và Adleman công bố RSA năm 1978 [@rivest1978], và các số thử thách của nó được phân tích từ 1991 đến 2020, cho đến RSA-250 [@boudot2020]. Thuật toán lượng tử của Shor xuất hiện năm 1994 [@shor1997], và NIST công bố tiêu chuẩn FIPS 203 vào tháng 8 năm 2024 [@fips203].

## Đi tiếp từ đây

Cấp của các phần tử khả nghịch và định lý phần dư Trung Hoa là nền của mọi phép thử trong chương này. T4 đưa vào các đường cong elliptic, cho một phương pháp phân tích thừa số tìm một ước nguyên tố $p$ trong thời gian chỉ phụ thuộc vào $p$, và các chứng minh tính nguyên tố cho những số mà $n \pm 1$ không có ước hữu ích nào. C9 bàn về mật mã học: cách độn cho RSA, chữ ký số, lôgarit rời rạc, và các lưới đằng sau FIPS 203. Vành $X$ của phép thử Lucas-Lehmer là một ví dụ đầu tiên về một trường hữu hạn có $q^2$ phần tử, mà A3 xây dựng trong trường hợp tổng quát.

## Sách khác

[@crandall2005] trình bày mọi phép thử và phương pháp phân tích thừa số của chương này, cùng với sàng bậc hai và sàng trường số, và với chứng minh đầy đủ của chặn Rabin và Monier. [@knuth1997] phân tích chi phí của các phép tính số học, phép thử Miller-Rabin và phương pháp rho của Pollard. [@irelandrosen1990] và [@hardy2008] bàn về các số Fermat và số Mersenne.

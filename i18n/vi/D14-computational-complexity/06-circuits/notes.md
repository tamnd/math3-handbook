---
title: "Ghi chú"
source: content/D14-computational-complexity/06-circuits/notes.md
source_hash: "99ecdd1d"
translator: agent
reviewed_by: ""
---

## Lịch sử

C. E. Shannon đếm các mạch gồm những công tắc vào năm 1949 [@shannon1949a], và O. B. Lupanov tìm ra hằng số chính xác vào năm 1958 [@lupanov1958]. Năm 1975, R. E. Ladner chứng minh rằng bài toán giá trị của mạch là đầy đủ cho $\mathrm{P}$ [@ladner1975a]. Năm 1977, A. Borodin so sánh độ sâu với không gian [@borodin1977], và năm 1979, N. Pippenger và M. J. Fischer chứng minh @thm:ckts-from-machines [@pippengerfischer1979].

Định lý của L. Adleman có từ năm 1978 [@adleman1978]. R. M. Karp và R. J. Lipton đưa ra khái niệm lời khuyên vào năm 1980, và bài báo của họ chứa định lý của A. R. Meyer [@karplipton1980]. Năm 1982, R. Kannan dùng sự sụp đổ cho cận dưới của mình [@kannan1982]. Các cận dưới cho hàm chẵn lẻ là của M. Ajtai [@ajtai1983], của M. Furst, J. Saxe và M. Sipser [@furstsaxesipser1984], và ở dạng mạnh là của J. Håstad [@hastad1986]. Năm 1985, A. A. Razborov xét các mạch không có phép phủ định [@razborov1985]. D. A. Barrington tìm ra các chương trình có bề rộng $5$ vào năm 1986, và bài báo đầy đủ có từ năm 1989 [@barrington1989].

N. Nisan và A. Wigderson dựng bộ sinh của mình vào năm 1988, và bài báo đầy đủ có từ năm 1994 [@nisanwigderson1994]. R. Impagliazzo và Wigderson làm yếu giả thiết vào năm 1997 [@impagliazzowigderson1997]. Hằng số $3.1$ là của J. Li và T. Yang, năm 2022 [@liyang2022].

Năm 2019, H. Huang chứng minh rằng hai số đo của một hàm Boole, độ nhạy và độ nhạy khối, liên hệ với nhau bằng đa thức: mỗi số đo bị chặn bởi một đa thức theo số đo kia [@huang2019]. Chứng minh ngắn đó thuộc về cuốn sách về hàm Boole (D9).

## Đi tiếp từ đây

Chương 8 dựng các máy tính lượng tử từ các mạch. Chương 9 đặt câu hỏi: một chứng minh của một cận dưới cho mạch không thể có dạng nào? Trong Chương 10, nếu $\mathrm{PSPACE}$ có các mạch nhỏ, thì ta được một sự sụp đổ như trong @sec:ckts-karp-lipton. Chương 11 dùng ít câu hỏi để kiểm tra xem một từ có ở gần một từ được một mạch nhỏ chấp nhận hay không. Cuốn sách về mạch và chứng minh (D24) chứng minh các cận dưới cho độ sâu nhỏ và cho các mạch không có phép phủ định.

## Sách khác

[@arora2009, Chương 6, 14 và 23] trình bày các mạch, các cận dưới cho mạch và những hạn chế của các phương pháp đã biết, và Chương 20 của cuốn sách đó chứng minh định lý của Nisan và Wigderson. [@sipser2013, Chương 9 và 10] giới thiệu các mạch và các họ mạch đều có độ sâu nhỏ.

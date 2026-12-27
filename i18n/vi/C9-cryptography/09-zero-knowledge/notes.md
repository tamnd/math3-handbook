---
title: "Ghi chú"
source: content/C9-cryptography/09-zero-knowledge/notes.md
source_hash: "76a547f2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Goldwasser, Micali và Rackoff định nghĩa chứng minh tương tác, tri thức mà một chứng minh đem lại, và bộ mô phỏng, với một phiên bản đầu tiên vào năm 1985 [@goldwassermicalirackoff1989]. Ví dụ của họ là chứng minh rằng một số là số chính phương modulo $N$, và đó là @exr:zkpf-squares. Goldreich, Micali và Wigderson đưa ra các chứng minh cho đẳng cấu đồ thị và cho hai đồ thị không đẳng cấu, cùng chứng minh cho một cách tô 3 màu từ các cam kết, do đó cho mọi mệnh đề có một phép kiểm tra hiệu quả [@gmw1991]. Naor dựng một cam kết từ một bộ sinh giả ngẫu nhiên bất kỳ [@naor1991], và Pedersen làm ra chiếc hộp $g^m h^r$ cho việc chia sẻ bí mật [@pedersen1992].

Fiat và Shamir thay câu thách đấu của bên kiểm chứng bằng một hàm băm, trước hết cho một chứng minh với các căn bậc hai modulo $N$ [@fiatshamir1987]. Schnorr đưa ra giao thức trong một nhóm có cấp nguyên tố, và chữ ký đến từ giao thức đó [@schnorr1991]. Chaum và Pedersen chứng minh các lôgarit bằng nhau [@chaumpedersen1993], và Cramer, Damgård và Schoenmakers tách câu thách đấu để chứng minh rằng một trong nhiều mệnh đề là đúng [@cramer1994]. Năm 2012, Bernhard, Pereira và Warinschi chỉ ra rằng việc không đưa mệnh đề vào hàm băm đã làm hỏng các chứng minh của một hệ thống bỏ phiếu thật [@bernhard2012].

@lem:zkpf-schwartz-zippel được Schwartz [@schwartz1980] và Zippel [@zippel1979] tìm ra. Bootle, Cerulli, Chaidos, Groth và Petit đưa ra lập luận gập đầu tiên có kích thước lôgarit [@bootle2016], và Bünz cùng các đồng tác giả đưa lập luận này về $2 \log_2 n$ phần tử nhóm trong Bulletproofs [@bunz2018]. Kate, Zaverucha và Goldberg làm ra cam kết cho một đa thức của Mục 9.8 [@kate2010].

## Đi tiếp từ đây

Các chứng minh của Mục 9.1 và Mục 9.2 không cần giả thiết nào, và chứng minh của Mục 9.4 với các chiếc hộp của Naor chỉ cần một bộ sinh giả ngẫu nhiên. Các mục sau làm việc trong các nhóm mà bài toán lôgarit rời rạc là khó. Một máy tính lượng tử tìm được lôgarit rời rạc trong thời gian đa thức, như Chương 6 đã nêu. Chương 11 chuyển sang các lược đồ mà chưa ai biết một phép tấn công như vậy. Phép biến đổi Fiat-Shamir không cần một nhóm: phép biến đổi áp dụng được cho mọi giao thức Sigma, và @thm:zkpf-fiat-shamir chỉ dùng ba tính chất của @def:zkpf-sigma và một thông điệp đầu khó đoán. Các chứng minh ngắn cho các phép tính kết hợp @lem:zkpf-schwartz-zippel với một cam kết cho các đa thức, như ở Mục 9.8.

## Sách khác

[@goldreich2001, Chương 4] chứng minh các kết quả của Mục 9.1 đến Mục 9.4 một cách đầy đủ và cẩn thận, và trình bày chứng minh tri thức cùng các vòng song song. [@bonehshoup2023, Chương 19 và 20] trình bày giao thức Sigma, phép biến đổi Fiat-Shamir và các chứng minh cho các quan hệ trong nhóm, với các cận chính xác. [@arora2009, Chương 8] đặt chứng minh tương tác vào lý thuyết độ phức tạp.

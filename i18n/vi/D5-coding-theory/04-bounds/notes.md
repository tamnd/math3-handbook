---
title: "Ghi chú"
source: content/D5-coding-theory/04-bounds/notes.md
source_hash: "039fe17d"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. C. Singleton nghiên cứu các mã có khoảng cách lớn nhất có thể vào năm 1964 [@singleton1964], và cận này mang tên ông. Nhưng nó có từ trước đó: Y. Komamiya đã có nó năm 1953 và D. D. Joshi năm 1958. Bài báo năm 1952 của E. N. Gilbert [@gilbert1952] có hai cận cho các mã nhị phân trong cùng một định lý. Ông ghi công cận trên cho R. W. Hamming. Cận dưới thì ông chứng minh bằng cách chọn các từ lần lượt từng từ một. Bài báo của R. R. Varshamov về các mã tuyến tính ra đời năm 1957 [@varshamov1957]. Cận của M. Plotkin có trong một báo cáo của Đại học Pennsylvania năm 1951, và ông công bố nó năm 1960 [@plotkin1960].

P. Elias tìm ra cận của @prop:cbd-elias vào khoảng năm 1960 nhưng không công bố, và L. A. Bassalygo công bố nó năm 1965. R. J. McEliece, E. R. Rodemich, H. Rumsey và L. R. Welch chứng minh @eq:cbd-mrrw năm 1977, cùng với một cận thứ hai tốt hơn khi $\delta < 0.273$ [@mceliece1977]. Trong gần năm mươi năm, đây là những cận trên tốt nhất đã biết cho các mã nhị phân dài. Tháng 8 năm 2026, chúng được cải thiện một lượng nhỏ, với mọi $\delta$ giữa 0 và $1/2$ [@barg2026].

B. Segre đặt câu hỏi năm 1955 rằng một mã MDS có thể dài đến đâu, bằng ngôn ngữ của các cung trong không gian xạ ảnh. S. Ball chứng minh giả thuyết cho các trường nguyên tố năm 2012 [@ball2012]. Các bản thảo năm 2026 công bố chứng minh cho mọi $q$ chẵn và cho mọi lũy thừa của các số nguyên tố $p \ge 5$. Ta chưa kiểm tra các chứng minh này.

Các mã của J. Justesen có từ năm 1972 [@justesen1972], và các mã của Tsfasman, Vlăduţ và Zink từ năm 1982 [@tsfasman1982]. T. Jiang và A. Vardy cải thiện cận Gilbert-Varshamov cho các mã nhị phân thêm một thừa số tỉ lệ với $\log_2 V_2(n, d - 1)$, khi $d \le 0.499 n$ [@jiang2004]. Điều này không làm thay đổi đường cong $1 - h(\delta)$.

## Đi tiếp từ đây

Chương 7 dựng các mã Reed-Solomon, là các mã MDS, và Mục 7.6 dựng các mã Justesen. Chương 9 tìm các mã có dấu bằng trong cận Plotkin. Chương 10 có cận quy hoạch tuyến tính, và Chương 13 chứng minh cận Elias-Bassalygo.

## Sách khác

[@macwilliams1977, Chapter 17] viết về các cận, và một phụ lục có bảng các mã tốt nhất đã biết. [@roth2006, Chapter 4] trình bày các cận Singleton, Hamming và Gilbert-Varshamov cùng với định lý Shannon. [@vanlint1999, Chapter 5] bắt đầu với cận Gilbert rồi trình bày các cận trên. [@huffmanpless2003, Chapter 2] là một chương dài về các cận, với các cận tiệm cận ở cuối chương.

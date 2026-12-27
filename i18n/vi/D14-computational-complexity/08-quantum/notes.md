---
title: "Ghi chú"
source: content/D14-computational-complexity/08-quantum/notes.md
source_hash: "c8b2b566"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo của R. P. Feynman về việc mô phỏng vật lý bằng máy tính có từ năm 1982 [@feynman1982]. Định lý không sao chép có từ cùng năm đó [@wootterszurek1982]. D. Deutsch mô tả một máy tính lượng tử phổ dụng vào năm 1985 [@deutsch1985]. Thuật toán của L. K. Grover có từ năm 1996 [@grover1996].

Một số của tạp chí SIAM Journal on Computing năm 1997 chứa năm bài báo làm nền cho chương này: E. Bernstein và U. Vazirani về lý thuyết độ phức tạp lượng tử [@bernsteinvazirani1997], Simon [@simon1997], Shor [@shor1997], C. H. Bennett, Bernstein, G. Brassard và Vazirani [@bennett1997a], và Adleman, DeMarrais và Huang [@adlemandemarrais1997]. Bernstein và Vazirani chứng minh $\mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{P}^{\mathrm{\#P}}$. Năm 1999, L. Fortnow và J. Rogers chứng minh rằng một lời sấm trong $\mathrm{BQP}$ không làm $\mathrm{PP}$ lớn thêm, và rằng với một lời sấm nào đó, $\mathrm{P} = \mathrm{BQP}$ dù hệ phân cấp đa thức là vô hạn [@fortnowrogers1999].

Trong một bản thảo ngày 24 tháng 9 năm 2026 chưa qua phản biện, OpenAI khẳng định một cận dưới cho các mạch lượng tử có độ sâu hằng số [@openai2026at]. Các mạch có số qubit đa thức, mọi cổng trên một qubit, và các cổng Toffoli với số đầu vào bất kỳ. Khẳng định là các mạch này không tính được tính chẵn lẻ, với bất kỳ lợi thế dương cố định nào. Không chứng minh nào trong cuốn sách này dùng khẳng định đó.

## Đi tiếp từ đây

Chương 9 hỏi những chứng minh nào đúng với mọi lời sấm. Hai lời sấm của @cor:bqpc-simon-oracle và @cor:bqpc-np-oracle và các đường đi của @thm:bqpc-pp là những ví dụ cho câu hỏi đó. Các thuật toán của Shor và Grover, và các mạch sửa lỗi, thuộc về C38 Tính toán lượng tử.

## Sách khác

[@arora2009, Chương 10] viết về tính toán lượng tử. Trong [@nielsenchuang2010], Chương 4 trình bày các mạch lượng tử, với phép đo ở Mục 4.4, và Chương 6 trình bày phép tìm kiếm và cận dưới của nó. Cuốn sách [@kitaev2002] trình bày tính toán cổ điển và tính toán lượng tử cùng nhau. Cả ba cuốn đều dùng biên độ phức.

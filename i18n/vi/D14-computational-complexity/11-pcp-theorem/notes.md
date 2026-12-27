---
title: "Ghi chú"
source: content/D14-computational-complexity/11-pcp-theorem/notes.md
source_hash: "ebe418f9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1991, L. Babai, L. Fortnow, L. Levin và M. Szegedy viết về việc kiểm tra các phép tính trong thời gian đa lôgarit [@babaietal1991]. S. Arora và S. Safra đặc trưng $\mathrm{NP}$ bằng những chứng minh được kiểm tra với một số đồng xu cỡ lôgarit và một số bit tăng chậm hơn lôgarit [@arorasafra1998]. Dựa trên kết quả này, Arora, C. Lund, R. Motwani, M. Sudan và Szegedy đi tới số bit là hằng số [@aroraetal1998]. Hai bài báo đăng tạp chí này đều ghi năm 1998. Mối liên hệ giữa những chứng minh như vậy và tính khó xấp xỉ là của U. Feige, S. Goldwasser, L. Lovász, Safra và Szegedy [@feigeetal1996]. Phép kiểm tra tính tuyến tính là của M. Blum, M. Luby và R. Rubinfeld [@blumlubyrubinfeld1993]. M. Bellare, D. Coppersmith, J. Håstad, M. Kiwi và Sudan dùng các hệ số Fourier để liên hệ xác suất bác bỏ của phép kiểm tra này với khoảng cách tới các hàm tuyến tính [@bellareetal1996].

Năm 2007, I. Dinur công bố chứng minh bằng khuếch đại khoảng cách [@dinur2007]. Bài báo của bà còn đưa ra những chứng minh ngắn: một bộ kiểm chứng cho $3$-SAT với $\log_2(n \cdot \mathrm{polylog}(n))$ đồng xu và số câu hỏi là hằng số. Những chứng minh có độ dài $n \cdot \mathrm{polylog}(n)$ cho các mạch có kích thước $n$, được kiểm tra với $\mathrm{polylog}(n)$ câu hỏi, nằm trong một bài báo của E. Ben-Sasson và Sudan [@bensassonsudan2008]. Các bộ kiểm tra phép gán là của I. Dinur và O. Reingold [@dinurreingold2006].

## Đi tiếp từ đây

Chương 12 bắt đầu từ @cor:pcpg-max-three-sat và hỏi có thể xấp xỉ một nghiệm tốt đến mức nào.

## Sách khác

Sách [@arora2009, Chương 11] giới thiệu định lý PCP và tính khó xấp xỉ, và Chương 22 của cùng cuốn sách trình bày các chứng minh dùng biến đổi Fourier. J. Radhakrishnan và Sudan viết một bài tổng quan về chứng minh của Dinur [@radhakrishnansudan2007].

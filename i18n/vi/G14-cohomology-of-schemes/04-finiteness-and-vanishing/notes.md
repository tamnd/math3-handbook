---
title: "Ghi chú"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/notes.md
source_hash: "afa11a46"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1955, Serre đã chứng minh cả hai phần của @thm:sfin-serre, cho các đa tạp xạ ảnh trên một trường đóng đại số [@serre1955]. Đó là các Định lý 1 và 2 ở No. 66 trong bài báo của ông. Ở đó ông nói thêm rằng việc phỏng đoán tính hữu hạn cho mọi đa tạp đầy đủ là tự nhiên. Ở No. 79 và No. 80, ông đưa vào đặc trưng Euler của một bó mạch lạc, và ông gọi $\chi(V, \mathcal{O}_V)$ là giống số học của $V$. Ông lưu ý rằng số cổ điển $p_a$ thì khác, với $\chi(V, \mathcal{O}_V) = 1 + (-1)^pp_a(V)$ đối với một đa tạp $V$ có số chiều $p$. Số trong @def:sfin-arithmetic-genus là số cổ điển.

Năm 1961, Grothendieck đã chứng minh tính hữu hạn cho các cấu xạ riêng. Trong [@grothendieck1961], phép tháo gỡ là Định lý 3.1.2, và @thm:sfin-proper là Định lý 3.2.1. Hệ quả 3.1.3 ở đó là một dạng cho các lớp đóng với phép lấy hạng tử trực tiếp. Tiêu chuẩn cho các bó dồi dào là Mệnh đề 2.6.1.

Mumford đã đưa vào tính chính quy trong Bài giảng 14 và 15 của cuốn sách của ông về các đường cong trên một mặt [@mumford1966]. Nhờ khái niệm này, ông đã đưa ra một chứng minh trực tiếp đơn giản rằng các đa tạp con có bậc cho trước trong một không gian xạ ảnh lập thành một họ bị chặn. Kleiman kể lại điều này trong bài viết của ông về lược đồ Picard [@kleiman2005]. Nitsure viết rằng bổ đề làm cơ sở cho @thm:sfin-mumford là của Castelnuovo, theo lời Mumford [@nitsure2005].

Cận $d - 1$ của @exr:sfin-low-degree đúng với mọi đường cong nguyên bậc $d$ trong $\mathbb{P}^3$ không nằm trong một mặt phẳng nào, trên một trường đóng đại số. Gruson, Lazarsfeld và Peskine đã chứng minh điều đó [@grusonlazarsfeldpeskine1983]. Giaimo đã mở rộng kết quả của họ cho các đường cong liên thông rút gọn [@giaimo2006].

## Đi tiếp từ đây

Chương 5 dùng @thm:sfin-serre để bắt đầu chứng minh đối ngẫu, và Chương 6 xuất phát từ đặc trưng Euler của một phân thớ đường trên một đường cong. Chương 8 chỉ ra rằng $\chi$ là hằng số trong các họ phẳng. Chương 9 chứng minh rằng $\chi(\mathcal{F}(m))$ là một đa thức theo $m$, và dùng đa thức này để chặn chỉ số chính quy của một bó iđêan. Trên các đa tạp phức compact có các định lý giải tích của Cartan và Serre có cùng dáng dấp. Các định lý đó thuộc về N15.

Mathlib [@mathlib2026] chứng minh trong `AlgebraicGeometry.finite_appTop_of_universallyClosed` rằng các hàm toàn cục trên một lược đồ nguyên và riêng trên một trường lập thành một mở rộng hữu hạn của trường đó. Đây là một phần của @cor:sfin-functions, và chứng minh trong Mathlib không dùng đối đồng điều. Mathlib cũng có đặc trưng Euler của một phức, `HomologicalComplex.eulerChar`. Trong phiên bản tháng 11 năm 2026, ta không tìm thấy các bó mạch lạc trên các lược đồ, các bó dồi dào hay các định lý của chương này.

## Sách khác

Dự án Stacks trình bày chỉ số chính quy trong Mục 33.35 trên mọi trường [@stacksproject2026]. Dự án này chuyển sang một trường vô hạn và dùng các siêu phẳng, thay cho phức Koszul. Về các cách tiếp cận khác đối với các định lý của Serre, hãy đọc Hartshorne [@hartshorne1977] và Vakil [@vakil2025]. Về chỉ số chính quy của các môđun phân bậc, hãy đọc Eisenbud [@eisenbud1995].

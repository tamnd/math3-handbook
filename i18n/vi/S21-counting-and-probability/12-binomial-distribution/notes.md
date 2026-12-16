---
title: "Ghi chú"
source: content/S21-counting-and-probability/12-binomial-distribution/notes.md
source_hash: "c8c96030"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jacob Bernoulli nghiên cứu các phép thử lặp lại với một khả năng thành công cố định trong cuốn sách *Ars conjectandi* của ông, được in năm 1713, tám năm sau khi ông mất [@bernoulli1713]. Phân phối của số lần thành công bắt nguồn từ cuốn sách này, và các phép thử ngày nay mang tên ông [@miller2026b]. Trong Phần IV, Bernoulli chứng minh rằng tỉ lệ thành công tiến gần đến khả năng thành công với một xác suất gần 1, khi số phép thử lớn. Đây là luật số lớn đầu tiên [@bernoulli1713], sự thật đứng sau @fig:bdi-grow và @exr:bdi-how-many.

Abraham de Moivre phát hiện rằng với một số lớn phép thử, các cột của phân phối nhị thức đi theo một đường cong hình chuông. Ông in kết quả này bằng tiếng Latin năm 1733 và bằng tiếng Anh trong lần xuất bản thứ hai của cuốn sách của ông năm 1738 [@demoivre1738]. Đường cong này là đường cong chuẩn của S22.

Các tên gọi đến muộn hơn. Jeff Miller tìm thấy “Bernoullian trials” trong một cuốn sách của J. V. Uspensky năm 1937. Tên cũ hơn của phân phối này là “binomial law”. Karl Pearson dùng tên “binomial distribution” trong một bài báo năm 1895, và Ronald Fisher dùng nó trong cuốn sách của ông năm 1925 [@miller2026b].

Lập luận của @ex:bdi-arbuthnot đến từ một bài báo ngắn của John Arbuthnot gửi Hội Hoàng gia năm 1710 [@arbuthnot1710]. Ông so sánh số bé trai và bé gái được sinh ra ở London trong 82 năm. Bài báo của ông có lẽ là lần đầu tiên xác suất được dùng cho thống kê xã hội, và là phép kiểm định ý nghĩa chính thức đầu tiên [@oconnor2005ar]. Câu hỏi của @ex:bdi-pepys đến với Isaac Newton từ người viết nhật ký Samuel Pepys [@mosteller1965].

## Đi tiếp đến đâu

S22 Thống kê biến @sec:bdi-decide thành các phép kiểm định ý nghĩa với các quy tắc được cố định trước. S22 cũng dùng đường cong chuẩn làm một xấp xỉ cho phân phối nhị thức khi $n$ lớn. Tập P1 Xác suất chứng minh luật số lớn cho mọi biến ngẫu nhiên có phương sai hữu hạn. Tập này cũng nghiên cứu giới hạn của $\operatorname{Bin}(n, p)$ khi $n$ tăng và $np$ giữ cố định, giới hạn này cho phân phối Poisson.

## Các sách khác

Grinstead và Snell [@grinstead1997, chapters 3 and 5] trình bày các phép thử Bernoulli và phân phối nhị thức, với các mô phỏng việc tung đồng xu, và cuốn sách này miễn phí. Blitzstein và Hwang [@blitzstein2019] suy ra phân phối nhị thức bằng các câu chuyện và các biến chỉ thị. Feller [@feller1968, chapter VI] là sách kinh điển về phân phối nhị thức và hình dạng của nó. Mosteller [@mosteller1965] có câu hỏi của Pepys và các bài toán ngắn khác về các phép thử lặp lại.

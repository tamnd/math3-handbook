---
title: Ghi chú
source: content/G2-classical-geometry/01-hilbert-axioms/notes.md
source_hash: "0b72e967"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euclid viết bộ Cơ sở ở Alexandria vào khoảng năm 300 trước Công nguyên, và bản mà ta trích dẫn là bản dịch tiếng Anh của Thomas Heath [@heath1908]. Trong hai nghìn năm, người đọc đã cố chứng minh định đề thứ năm từ bốn định đề kia. Girolamo Saccheri nghiên cứu tứ giác của ông vào năm 1733 [@saccheri1733]. Ông chứng minh rằng hai góc trên cùng vuông, cùng nhọn hoặc cùng tù, loại bỏ trường hợp tù, rồi khẳng định có một mâu thuẫn trong trường hợp nhọn, nhưng mâu thuẫn đó không có. Năm 1794, Adrien-Marie Legendre chứng minh rằng tổng các góc của một tam giác nhiều nhất là hai góc vuông [@legendre1794], đó là @thm:hax-saccheri-legendre. John Playfair đưa định đề song song về dạng của @def:hax-playfair trong bản Euclid năm 1795 của ông [@playfair1795].

Năm 1882, Moritz Pasch nhận ra rằng Euclid dùng những sự kiện về thứ tự mà không định đề nào phát biểu, và ông viết các tiên đề thứ tự đầu tiên, cùng với tiên đề nay mang tên ông [@pasch1882]. Năm 1892, Gino Fano mô tả một hình học có hữu hạn điểm, mặt phẳng bảy điểm của @fig:hax-fano [@fano1892]. David Hilbert xuất bản cuốn Grundlagen der Geometrie năm 1899, được dịch sang tiếng Anh năm 1902 [@hilbert1902]. Các tiên đề của ông chia thành năm nhóm, và ông dựng các mô hình để chỉ ra mỗi định lý cần những tiên đề nào, như ta làm trong @sec:hax-incidence và @sec:hax-cartesian. Năm 1975, Eugene Krause viết một cuốn sách cho sinh viên về mặt phẳng taxi của @fig:hax-taxicab [@krause1975].

## Đi tiếp từ đây

Chương 2 tìm mọi phép đẳng cự của mặt phẳng Descartes và chỉ ra rằng mỗi phép là tích của nhiều nhất ba phép phản xạ. Chương 5 bỏ các tiên đề về sự bằng nhau và nghiên cứu hình học afin, trong đó mặt phẳng trên mỗi trường là một mô hình. Chương 7 nghiên cứu mặt cầu, nơi tiên đề Playfair không đúng vì hai đường tròn lớn luôn gặp nhau. Chương 8 thêm các điểm ở vô cực vào mặt phẳng afin, và ở đó mặt phẳng Fano là mặt phẳng xạ ảnh trên $\mathbb{F}_{2}$. Chương 10 và 11 dựng các mô hình của một mặt phẳng Hilbert trong đó tổng các góc của mỗi tam giác nhỏ hơn $180$, nên tiên đề Playfair không đúng ở đó. Chương 12 nối các hình học này qua các nhóm chuyển động của chúng.

## Sách khác

[@hartshorne2000, Chapters 1, 2 and 7] trình bày Euclid, các tiên đề Hilbert và định đề song song ở mức của chương này, với nhiều bài tập hơn. [@greenberg2010] tổng quan các kết quả về nền tảng của hình học phẳng Euclid và phi Euclid từ Hilbert đến nay. Mathlib không phát biểu các tiên đề Hilbert. Nó làm việc trong một không gian afin Euclid trên các số thực, nên mỗi định lý của chương này là một mệnh đề về mô hình Descartes [@mathlib2026]. Quan hệ nằm giữa là `Wbtw` và quan hệ nằm giữa ngặt là `Sbtw`. Các định lý về sự bằng nhau là `EuclideanGeometry.side_angle_side`, `EuclideanGeometry.angle_side_angle`, `EuclideanGeometry.angle_angle_side` và `EuclideanGeometry.side_side_side`, và sự bằng nhau của hai họ điểm là `Congruent`. Tổng các góc là `EuclideanGeometry.angle_add_angle_add_angle_eq_pi`, và định lý côsin là `EuclideanGeometry.law_cos`.

---
title: "Ghi chú"
source: content/N9-partial-differential-equations/08-energy-methods/notes.md
source_hash: "181548b1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo của Hilbert nêu tên Gauss (1839), Thomson (1847) và Dirichlet (1856). Theo Hilbert, đây là những nhà toán học đã suy ra từ giá trị nhỏ nhất của một tích phân rằng tồn tại một hàm đạt giá trị đó. George Green đã lấy sự tồn tại của hàm mang tên ông từ vật lý, trong tiểu luận năm 1828 của ông [@green1828]. Bernhard Riemann biến suy luận này thành một nền tảng cho luận án của ông về hàm biến phức [@riemann1851]. Karl Weierstrass trình bày phản bác của ông trước Viện hàn lâm Berlin vào năm 1870 [@weierstrass1870]. Jacques Hadamard chỉ ra trong bốn trang rằng với giá trị biên liên tục, chính tích phân có thể vô hạn [@hadamard1906b].

David Hilbert sửa chữa nguyên lý này vào khoảng chuyển giao thế kỷ. Bài báo của ông được in lần đầu năm 1901 trong một tuyển tập kỷ niệm của hội khoa học Göttingen. Bài báo xét các mặt Riemann và xây dựng giới hạn của một dãy cực tiểu hóa [@hilbert1904b]. Trong @thm:pne-weak, thứ tự được đảo ngược: trước hết là một không gian đầy đủ, sau đó mới đến các tính chất của nghiệm. Cuốn sách [@courant1950] viết về nguyên lý này và các ứng dụng của nó.

Năm 1928, Kurt Friedrichs và Hans Lewy chứng minh rằng năng lượng cho tính duy nhất và miền phụ thuộc, với giá trị ban đầu trên một đường cong [@friedrichslewy1928]. Trong một chú thích, họ nói rằng A. Rubinowicz đã dùng cùng ý tưởng này cho các phương trình Maxwell. Bài báo của họ cùng Richard Courant về phương trình sai phân cũng ra đời năm đó [@courant1928]. John Crank và Phyllis Nicolson công bố lược đồ của họ vào năm 1947, cho các phương trình thuộc loại dẫn nhiệt [@cranknicolson1947].

## Đi tiếp từ đây

Chương 9 rời khỏi các phương trình tuyến tính, và ở đó hiệu của hai nghiệm không thỏa mãn phương trình đơn giản nào. Chương 10 tìm một thứ thay thế cho năng lượng, đó là điều kiện entropy. Chương 11 trở lại các phương trình tuyến tính với biến đổi Fourier. N11 xây dựng lý thuyết về các không gian đằng sau @thm:pne-weak. Trong C15, nón của @thm:pne-cone giới hạn miền mà từ đó một tín hiệu có thể được nhận.

## Sách khác

[@evans2010, Sections 2.2.5, 2.3.4 and 2.4.3] có các chứng minh bằng năng lượng cho ba phương trình, tính duy nhất ngược thời gian và nón. [@john1982, Chapter 5] xét các phương trình hyperbolic trong số chiều cao hơn. [@strauss2008, Sections 2.2 and 7.1] có năng lượng của một dây và nguyên lý Dirichlet, với nhiều bài tập.

Mathlib có định lý Riesz-Fréchet dưới tên `InnerProductSpace.toDual` và định lý Lax-Milgram dưới tên `IsCoercive.continuousLinearEquivOfBilin` [@mathlib2026]. Phương pháp năng lượng cho phương trình truyền nhiệt và phương trình sóng chưa có trong Mathlib.

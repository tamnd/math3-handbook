---
title: "Ghi chú"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/notes.md
source_hash: "f288b7e0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Với các mặt, hình học đằng sau định lý có trước Hadamard. Bài báo của ông viết trong một chú thích cuối trang rằng Jacobi đã phát biểu rằng các đường trắc địa gần nhau trên một mặt với $K < 0$ không gặp nhau hai lần. Chú thích này nêu tên von Mangoldt [@vonmangoldt1881]. Dựa theo Thomson và Tait, von Mangoldt đưa ra một chứng minh rằng trên một mặt đơn liên, hai đường trắc địa đã gặp nhau thì không gặp lại nhau. Hadamard [@hadamard1898] nghiên cứu các mặt với $K < 0$ không nhất thiết đơn liên. Ông chứng minh rằng mỗi lớp đồng luân các đường cong giữa hai điểm chứa đúng một đường trắc địa. Ông cũng nghiên cứu các đường trắc địa đóng và các đường trắc địa tiệm cận. Trường hợp mọi số chiều có trong cuốn sách của Cartan [@cartan1928].

Bài tổng quan [@bridson1999] cho biết rằng Cartan đã tìm ra điểm bất động của một nhóm compact, và ông dùng một tâm khác với tâm của hình cầu nhỏ nhất. Về sau, Bruhat và Tits dùng hình cầu nhỏ nhất. Preissmann [@preissmann1943] nghiên cứu các nhóm cơ bản của các đa tạp đóng với $K < 0$ và chứng minh @thm:chad-preissmann. Phần mở rộng ra các nhóm giải được trong @exr:chad-byers là của Byers [@byers1970], và sự tăng trưởng mũ trong @exr:chad-milnor là của Milnor [@milnor1968].

Với $K \le 0$, nhóm cơ bản của một đa tạp compact có thể chứa $\mathbb{Z}^k$. Gromoll và Wolf [@gromollwolf1971] và Lawson và Yau [@lawsonyau1972] chứng minh rằng khi đó đa tạp chứa một xuyến phẳng có số chiều $k$, dưới dạng một ảnh hoàn toàn trắc địa.

## Đi tiếp từ đây

Chương 9 so sánh các tam giác khi $K \ge k$, ở đó các bất đẳng thức có chiều ngược lại, và nó dùng các tia. Chương 10 xây dựng các đa tạp với $K = -1$ dưới dạng các thương của $\mathbb{H}^n$. Chương 11 chứng minh rằng các ma trận xác định dương có định thức $1$ tạo thành một đa tạp Hadamard. Nó dùng @thm:chad-cartan-fixed-point để tìm các nhóm con compact tối đại của $\mathrm{SL}(n, \mathbb{R})$, và nó tính điểm có trung bình cộng của các bình phương khoảng cách nhỏ nhất.

## Sách khác

[@docarmo1992, Chapter 7] chứng minh định lý của Cartan và Hadamard, và Chương 12 của cuốn sách đó bàn về các nhóm cơ bản của các đa tạp với $K < 0$. [@petersen2016, Chapter 6] và [@lee2018, Chapter 12] trình bày cả hai chủ đề. [@bridsonhaefliger1999, Part II] làm việc với các không gian mêtric ngay từ đầu. Trong đó, Chương II.2 có tâm của một tập bị chặn, II.6 có các trục, II.7 có định lý xuyến phẳng, và II.8 có các điểm ở vô cực.

Mathlib có các ánh xạ phủ dưới dạng `IsCoveringMap` và có đẳng thức hình bình hành, chính là trường hợp $\mathbb{R}^n$ của @eq:chad-cat0 với $t = \frac{1}{2}$. Nó chưa có độ cong thiết diện hay định lý của Cartan và Hadamard [@mathlib2026].

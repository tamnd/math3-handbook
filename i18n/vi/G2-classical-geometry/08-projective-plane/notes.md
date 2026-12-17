---
title: Ghi chú
source: content/G2-classical-geometry/08-projective-plane/notes.md
source_hash: "be58f145"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các họa sĩ thời Phục hưng Ý học cách vẽ một sàn nhà sao cho các mép song song của nó gặp nhau trên đường chân trời. Girard Desargues, một kiến trúc sư ở Lyon và Paris, biến thực hành này thành hình học. Năm 1639, ông xem các đường thẳng song song là những đường thẳng gặp nhau tại một điểm ở vô cực, và ông nghiên cứu các đường cônic như ảnh của một đường tròn qua phép chiếu xuyên tâm. Định lý của ông về hai tam giác xuất hiện năm 1648 trong một cuốn sách về phối cảnh của Abraham Bosse. Các bài viết của Desargues gần như bị thất lạc, và Field và Gray đưa chúng ra bằng tiếng Anh kèm lời bình [@field1987]. Pappus thành Alexandria chứng minh định lý của @thm:rpp-pappus trong bộ Collection của ông, vào khoảng năm 320, như một bổ đề trong mặt phẳng thực [@heath1921].

Gino Fano viết các tiên đề cho hình học xạ ảnh năm 1892 và kiểm tra chúng bằng các mô hình, trong đó có mặt phẳng bảy điểm của @fig:rpp-fano [@fano1892]. David Hilbert chứng tỏ năm 1899 rằng định lý Desargues cho phép dựng tọa độ từ mặt phẳng, và các tọa độ giao hoán khi và chỉ khi định lý Pappus đúng [@hilbert1902]. Forest Ray Moulton đưa ra mặt phẳng của ông năm 1902 [@moulton1902], và Gerhard Hessenberg chứng minh năm 1905 rằng định lý Pappus kéo theo định lý Desargues [@hessenberg1905]. Cũng trong năm đó, Joseph Wedderburn chứng minh rằng một vành chia hữu hạn là một trường [@wedderburn1905]. William Rowan Hamilton đã tìm ra các quaternion năm 1844 [@hamilton1844], và August Ferdinand Möbius mô tả dải của ông năm 1865 [@mobius1865].

## Đi tiếp từ đây

Chương 9 nghiên cứu các ánh xạ của $\mathbf{P}^2(F)$ biến đường thẳng thành đường thẳng, và tỉ số kép mà chúng giữ nguyên. Chương đó mở rộng gói examples/G2/projective với các ánh xạ này và với định lý Pascal cho các đường cônic. Chương 7 gặp lại $\mathbb{RP}^2$ như mặt cầu với các điểm xuyên tâm đối được dán, và cho nó một khoảng cách, đó là mặt phẳng eliptic. Chương 12 dựng mô hình Klein của mặt phẳng hyperbolic bên trong một đường cônic của $\mathbb{RP}^2$, với các dây cung làm đường thẳng và một khoảng cách lấy từ tỉ số kép của Chương 9. Các mặt phẳng hữu hạn dẫn tới các thiết kế tổ hợp và các mã, và ma trận liên thuộc của @exr:rpp-incidence-matrix là điểm khởi đầu của lý thuyết đó.

## Sách khác

Hartshorne đọc Euclid với các tiên đề Hilbert, và ông dựng một trường tọa độ từ các đoạn thẳng của một mặt phẳng Hilbert [@hartshorne2000]. Đây là một họ hàng của các tọa độ trong @rem:rpp-coordinatization. Stillwell dựng mặt phẳng xạ ảnh từ phối cảnh và chứng minh Pappus và Desargues bằng tọa độ và bằng không gian trong Chương 5 và 6 [@stillwell2005]. Coxeter và Greitzer trình bày các định lý cổ điển của mặt phẳng thực với nhiều hình vẽ, trong Chương 3 [@coxeter1967].

Mathlib có các không gian xạ ảnh dưới tên `Projectivization`, với các điểm dựng bằng `Projectivization.mk` và phép kiểm tra `Projectivization.mk_eq_mk_iff` cho hai vectơ cho cùng một điểm. Các không gian con của nó là `Projectivization.Subspace`. Ở số chiều $3$, tích có hướng cho đường nối, dưới tên `Projectivization.cross`, và phép kiểm tra của @thm:rpp-join-meet là `Projectivization.mk_eq_mk_iff_crossProduct_eq_zero`. Số điểm trên một trường hữu hạn là `Projectivization.card`. Mathlib không có phát biểu của các định lý Desargues và Pappus [@mathlib2026].

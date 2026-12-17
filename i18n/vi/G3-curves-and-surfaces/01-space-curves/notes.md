---
title: Ghi chú
source: content/G3-curves-and-surfaces/01-space-curves/notes.md
source_hash: "4eab213c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Vào thế kỷ mười tám, các đường cong trong không gian được gọi là đường cong có độ cong kép, vì chúng uốn khỏi hai mặt phẳng cùng một lúc. Michel-Ange Lancret đọc một tiểu luận về chúng vào năm 1802, in năm 1806 [@lancret1806]. Trong đó ông mô tả các đường cong có tiếp tuyến tạo một góc không đổi với một phương cố định, tức là các đường đinh ốc tổng quát của @thm:scv-lancret.

Hệ khung động ra đời nửa thế kỷ sau. Jean Frédéric Frenet viết đạo hàm của các côsin của tiếp tuyến, pháp tuyến chính và trùng pháp tuyến trong luận án năm 1847 của ông, và công bố một bản tóm tắt vào năm 1852 [@frenet1852]. Joseph Alfred Serret tìm ra cùng các công thức đó một cách độc lập và công bố chúng vào năm 1851 [@serret1851] (@exr:scv-frenet-paper, @exr:scv-serret-paper). Bài báo của Frenet cũng chứa tâm của mặt cầu mật tiếp trong @thm:scv-spherical. Năm 1850 Joseph Bertrand đặt câu hỏi những đường cong nào có chung các pháp tuyến chính với một đường cong thứ hai, và tìm ra hệ thức tuyến tính giữa các độ cong trong @exr:scv-bertrand [@bertrand1850].

Trong các bài báo này, độ cong và độ xoắn xác định một đường cong vì các phương trình Frenet xác định hệ khung từng bước một. Một chứng minh cho điều này cần một định lý về sự tồn tại và duy nhất nghiệm của phương trình vi phân. Émile Picard đưa ra phương pháp xấp xỉ liên tiếp vào năm 1890 [@picard1890]. Ernst Lindelöf mở rộng khoảng mà trên đó nó hội tụ vào năm 1894 [@lindelof1894]. Chứng minh của chúng ta cho @thm:scv-linear-ode là của họ, áp dụng cho một hệ tuyến tính.

## Hướng phát triển

Chương 2 vẫn ở trong mặt phẳng, nơi độ cong có dấu và một đường cong đóng có chỉ số quay. Chương 5 đo mức uốn của một mặt bằng độ cong pháp tuyến của các đường cong trên nó. Chương 7 chứng minh phần duy nhất của một định lý cơ bản cho mặt, định lý Bonnet, tương tự của @thm:scv-fundamental, với các phương trình Gauss và Codazzi làm điều kiện trên dữ liệu. Chương 8 tách độ cong của một đường cong trên mặt thành một phần trắc địa và một phần pháp tuyến, $\kappa^2 = \kappa_g^2 + \kappa_n^2$, và giải các phương trình đường trắc địa bằng phương pháp của @sec:scv-numeric. Cuốn N4 trình bày các hệ tuyến tính và cách giải số của chúng một cách tổng quát, và cuốn G8 dùng hệ khung động trong hình học Riemann.

## Sách khác

[@docarmo2016, Sections 1-5 and 1-6] phát biểu định lý cơ bản và đưa ra dạng chính tắc, với các bài tập về đường cong Bertrand, đường thân khai và đường cong cầu. [@pressley2010, Chapter 2] trình bày các đường cong trong không gian với nhiều ví dụ có lời giải. [@montiel2009, Chapter 1] trình bày các đường cong phẳng và đường cong trong không gian với nhịp độ nhanh hơn, dành cho người đọc muốn nhiều định lý hơn. Mathlib có tích có hướng `crossProduct` của các vectơ `Fin 3 → R` cùng các hằng đẳng thức của nó, và nhóm trực giao cùng nhóm trực giao đặc biệt `Matrix.orthogonalGroup` và `Matrix.specialOrthogonalGroup` [@mathlib2026].

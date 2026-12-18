---
title: Ghi chú
source: content/N10-dynamical-systems/04-structural-stability/notes.md
source_hash: "aaa32e81"
translator: agent
reviewed_by: ""
---

## Lịch sử

Andronov và Pontryagin đưa ra khái niệm ổn định cấu trúc năm 1937 dưới tên gọi các hệ thô [@andronov1937]. Andronov làm việc về các bộ dao động trong kỹ thuật vô tuyến, và ông muốn có các mô hình mà chân dung pha của chúng một nhà vật lý có thể tin được. Ghi chú của họ phát biểu các điều kiện cho một dòng trên một hình tròn: các điểm cân bằng và các chu trình hyperbolic, và không có quỹ đạo nào đi từ điểm yên ngựa tới điểm yên ngựa. Peixoto chứng minh định lý trên các mặt compact định hướng được năm 1962 [@peixoto1962], cùng với tính trù mật của các trường ổn định, đó là nội dung của @thm:sst-peixoto.

Lúc đầu Smale hy vọng rằng các hệ Morse-Smale trù mật trong mọi số chiều, như trên các mặt. Móng ngựa của ông cho thấy một vi phôi ổn định có thể có vô hạn điểm tuần hoàn, và ánh xạ con mèo cho một ví dụ ổn định với các điểm tuần hoàn trù mật. Năm 1967 Anosov chứng minh rằng mọi vi phôi và dòng hyperbolic tại mọi điểm đều ổn định cấu trúc, và rằng các dòng trắc địa trong độ cong âm thuộc loại này [@anosov1967]. Arnold và Avez biến tự đẳng cấu của xuyến thành ví dụ chuẩn, với hình con mèo của họ [@arnoldavez1968]. Bài tổng quan năm 1967 của Smale [@smale1967] đặt ra chương trình của động lực hyperbolic. Palis và Smale chứng minh tính ổn định của các hệ Morse-Smale năm 1970 [@palis1970], và Shub chứng minh rằng các ánh xạ giãn là ổn định năm 1969 [@shub1969].

## Đi tiếp đến đâu

Chương 5 nghiên cứu điều xảy ra ở nơi tính ổn định không còn. Trong một họ ánh xạ hoặc dòng, các tham số tại đó hệ không ổn định là các giá trị rẽ nhánh, và nếp gấp của @fig:sst-persistence là rẽ nhánh yên-nút. Các ánh xạ giãn của @sec:sst-expanding được mã hóa bằng các chữ số nhị phân của chúng, điều mà Chương 8 phát triển thành động lực ký hiệu. Chương 9 chỉ ra rằng một móng ngựa gần một điểm đồng luân hoành là ổn định cấu trúc, mặc dù hệ bao quanh nó không phải là Morse-Smale. Tính trù mật của các điểm tuần hoàn của ánh xạ con mèo và tính giãn cách của nó trở lại trong Chương 10 như các dấu hiệu của hỗn loạn.

## Sách khác

[@palis1982, Chapter 4] chứng minh rằng các hệ Morse-Smale là ổn định cấu trúc, và rằng trên các mặt chúng trù mật, điều này cho định lý Peixoto. [@guckenheimer1983, Section 1.7] thảo luận về ổn định cấu trúc và tính điển hình cho các dòng trong mặt phẳng, cùng với định lý Peixoto.

Mathlib không có ổn định cấu trúc, không có các hệ Morse-Smale và không có các ánh xạ giãn [@mathlib2026]. Nó có các ma trận nguyên và định thức của chúng, mà @exr:sst-lean dùng cho ma trận con mèo, và đường tròn cộng tính `AddCircle`, nơi các ánh xạ của @sec:sst-expanding sống.

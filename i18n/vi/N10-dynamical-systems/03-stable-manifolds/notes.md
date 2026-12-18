---
title: Ghi chú
source: content/N10-dynamical-systems/03-stable-manifolds/notes.md
source_hash: "ca8fbf34"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré gặp đa tạp ổn định và đa tạp không ổn định trong bài báo đoạt giải của ông về bài toán ba vật [@poincare1890]. Ông gọi chúng là các mặt tiệm cận, chứng minh bằng chuỗi lũy thừa rằng chúng tồn tại với một quỹ đạo tuần hoàn hyperbolic của một hệ giải tích, và gọi các nghiệm nằm trên cả hai mặt là tiệm cận kép. Phragmén tìm ra một lỗi trong phiên bản đoạt giải, và Poincaré viết lại bài báo. Phiên bản được in cho thấy rằng trong bài toán ba vật hạn chế các mặt này cắt nhau, và sự cắt nhau đó làm cho động lực phức tạp hơn rất nhiều so với những gì bất kỳ chuỗi nào có thể mô tả. Đây là mớ rối đồng luân của @sec:stm-homoclinic.

Jacques Hadamard đưa ra chứng minh hình học năm 1901 [@hadamard1901]. Ông đẩy một đường cong về phía trước bằng ánh xạ và chứng minh rằng các ảnh hội tụ tới một đường cong bất biến, đó là biến đổi đồ thị của @sec:stm-graph-transform. Oskar Perron đưa ra chứng minh giải tích năm 1929 [@perron1929]: các nghiệm dần tới một điểm cân bằng là nghiệm của một phương trình tích phân, và phương pháp xấp xỉ liên tiếp giải được phương trình đó, như trong @sec:stm-perron. Hai phương pháp trở thành hai chứng minh chuẩn. Chuyên khảo của Hirsch, Pugh và Shub [@hirsch1977] phát triển biến đổi đồ thị thành một lý thuyết tổng quát về đa tạp bất biến, với các nón và ánh xạ co theo thớ của @sec:stm-smoothness.

V. K. Melnikov đưa ra tích phân của ông năm 1963 để đo khoảng cách giữa đa tạp ổn định và đa tạp không ổn định của một điểm yên ngựa bị nhiễu tuần hoàn [@melnikov1963]. Đa tạp tâm được Pliss và Kelley [@kelley1967] tìm ra vào những năm 1960, và sách của Carr [@carr1981] biến phép quy về đa tạp tâm thành một công cụ chuẩn của động lực học ứng dụng.

## Đi tiếp đến đâu

Chương 4 dùng đa tạp ổn định và đa tạp không ổn định để phát biểu tính ổn định cấu trúc: một hệ Morse-Smale, có đa tạp ổn định và đa tạp không ổn định cắt nhau một cách hoành, giữ nguyên chân dung pha của nó dưới các nhiễu nhỏ. Chương 5 quy mỗi rẽ nhánh địa phương về đa tạp tâm của nó. Điểm đồng luân hoành của @sec:stm-homoclinic là điểm khởi đầu của Chương 9, nơi móng ngựa Smale nằm gần nó, và của Chương 10, chương chỉ ra rằng động lực ở đó là hỗn loạn. Đa tạp không ổn định của ánh xạ Hénon trong @fig:stm-opening quay lại ở Chương 9 và 10 như bộ khung của tập hút lạ của nó.

## Sách khác

[@palis1982, Chapter 2] chứng minh định lý đa tạp ổn định cho ánh xạ và dòng bằng biến đổi đồ thị và thảo luận về các giao hoành. [@guckenheimer1983, Chapters 3 and 4] trình bày đa tạp tâm và phương pháp Melnikov, với nhiều ví dụ từ cơ học. [@carr1981] là trình bày ngắn chuẩn về đa tạp tâm và cách dùng chúng cho tính ổn định. [@hirsch1977] chứng minh các định lý tổng quát về đa tạp bất biến và tập hyperbolic chuẩn tắc.

Mathlib không có định lý đa tạp ổn định, không có đa tạp tâm và không có hàm Melnikov [@mathlib2026]. Nó có các công cụ của chương này: định lý ánh xạ co `ContractingWith.fixedPoint`, không gian `BoundedContinuousFunction`, định lý hàm ngược `HasStrictFDerivAt.toOpenPartialHomeomorph`, và các phép lặp `Function.iterate` được dùng trong @exr:stm-lean.

---
title: Ghi chú
source: content/P4-stochastic-processes/05-poisson-processes/notes.md
source_hash: "a3b935cd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ladislaus von Bortkiewicz đã khớp phân phối Poisson với các số đếm của những biến cố hiếm, trong đó có các vụ bị ngựa đá, trong cuốn sách năm 1898 của ông [@bortkiewicz1898]. Filip Lundberg mô hình hóa thặng dư của một công ty bảo hiểm vào năm 1903, trước khi có lý thuyết tổng quát về các quá trình [@lundberg1903]. Agner Krarup Erlang chứng tỏ vào năm 1909 rằng các cuộc gọi điện thoại đến theo một dòng Poisson [@erlang1909]. Cuốn sách năm 1937 của Paul Lévy nghiên cứu tổng của các biến ngẫu nhiên [@levy1937]. R. D. Clarke công bố số đếm bom bay của ông vào năm 1946, trên một trang giấy [@clarke1946]. R. G. Jarrett đã sửa và bổ sung danh sách các thảm họa mỏ than vào năm 1979 [@jarrett1979]. Cuốn sách ngắn năm 1993 của J. F. C. Kingman trình bày các quá trình Poisson trên những không gian tổng quát [@kingman1993].

## Đi tiếp từ đây

Chương 6 cho một xích Markov chờ những khoảng thời gian mũ giữa các bước nhảy của nó, và Chương 7 thay các khoảng cách mũ bằng các khoảng cách có phân phối bất kỳ.

## Sách khác

Günter Last và Mathew Penrose (2017) trình bày lý thuyết trên các không gian đo được [@lastpenrose2017, Chapters 2, 3, 5 and 6]. David Applebaum (2009) trình bày các quá trình Lévy [@applebaum2009].

## Lean

Mathlib có phân phối Poisson dưới tên `ProbabilityTheory.poissonMeasure`. @lem:ppp-poisson-sum cho hai biến là `ProbabilityTheory.poissonMeasure_conv_poissonMeasure` và `ProbabilityTheory.IndepFun.hasLaw_add_poissonMeasure`, và @exr:ppp-lean-sum dùng kết quả thứ nhất. Hàm đặc trưng là `ProbabilityTheory.charFun_map_cast_poissonMeasure`. Giới hạn Poisson của các phân phối nhị thức là `tendsto_choose_mul_pow_of_tendsto_mul_atTop`. Các phân phối mũ và gamma là `ProbabilityTheory.expMeasure`, với mật độ `ProbabilityTheory.exponentialPDF`, và `ProbabilityTheory.gammaMeasure`. Tính chất số gia độc lập là `ProbabilityTheory.HasIndepIncrements`. Mathlib chưa có @def:ppp-point-process, @thm:ppp-existence, @thm:ppp-mapping, @thm:ppp-marking hay @thm:ppp-campbell.

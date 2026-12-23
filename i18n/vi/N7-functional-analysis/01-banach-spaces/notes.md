---
title: Ghi chú
source: content/N7-functional-analysis/01-banach-spaces/notes.md
source_hash: "fdc80d48"
translator: agent
reviewed_by: ""
---

## Lịch sử

Luận án năm 1906 của Maurice Fréchet định nghĩa một khoảng cách trên một tập trừu tượng qua các tính chất của nó, và nghiên cứu các không gian hàm với những khoảng cách như vậy [@frechet1906]. Năm 1910, Frigyes Riesz đưa vào các không gian $L^p$ [@riesz1910].

Luận án năm 1922 của Stefan Banach lấy các tiên đề của một không gian định chuẩn đầy đủ làm điểm xuất phát [@banach1922]. Hans Hahn và Norbert Wiener đưa ra các định nghĩa tương tự vào khoảng cùng thời gian đó [@pietsch2007]. Cuốn sách năm 1932 của Banach [@banach1932] tập hợp các không gian dãy và không gian hàm của chương này. Cuốn sách hỏi liệu mỗi không gian Banach khả li có một cơ sở hay không, và những không gian nào đẳng cấu với nhau.

Năm 1927, Juliusz Schauder định nghĩa các cơ sở, và chứng minh rằng các hàm lều của @sec:bsp-bases tạo thành một cơ sở của $C[0, 1]$ [@schauder1927]. Năm 1936, James Clarkson định nghĩa các không gian lồi đều và chứng minh các bất đẳng thức mang tên ông cho $L^p$ [@clarkson1936]. Năm 1935, Pascual Jordan và John von Neumann chứng minh rằng một chuẩn đến từ một tích trong khi và chỉ khi nó thỏa mãn đẳng thức hình bình hành [@jordanvonneumann1935]; Chương 2 dùng kết quả này. Năm 1973, Per Enflo xây dựng một không gian Banach khả li không có tính chất xấp xỉ, và do đó không có cơ sở [@enflo1973]. Cuốn sách của Pietsch kể toàn bộ câu chuyện [@pietsch2007].

## Đi tiếp từ đây

Chương 2 nghiên cứu các không gian có chuẩn đến từ một tích trong, trong đó @thm:bsp-nearest-point trở thành định lý hình chiếu. Chương 3 nghiên cứu các toán tử bị chặn giữa các không gian của chương này và các không gian đối ngẫu của chúng, và Chương 4 mở rộng các phiếm hàm bằng định lý Hahn-Banach. Chương 5 áp dụng định lý phạm trù Baire cho các không gian Banach, và Mục 5.6 quay lại các không gian con có bù. Mục 7.7 nghiên cứu các điểm cực biên, và chỉ ra rằng $c_0$ không đẳng cự với một không gian đối ngẫu nào.

## Sách khác

[@folland1999, Chapter 5] là một nhập môn ngắn về không gian định chuẩn và toán tử bị chặn. [@brezis2011, Chapters 3 and 4] chứng minh tính lồi đều của $L^p$ và dùng nó cho tính phản xạ. [@albiackalton2016, Chapters 1 and 2] nghiên cứu các cơ sở Schauder, rồi các không gian $c_0$ và $\ell^p$ qua các cơ sở của chúng.

Trong Mathlib [@mathlib2026], không gian $\ell^p$ là `lp`, đầy đủ theo `lp.completeSpace`, và $c_0$ là không gian `ZeroAtInftyContinuousMap` trên $\mathbb{N}$. Chuẩn thương là `Submodule.Quotient.normedAddCommGroup`, với `quotient_norm_mk_eq` cho chuẩn của một lớp, và `Submodule.Quotient.completeSpace` cho @thm:bsp-quotient-banach. Bổ sung đầy đủ là `UniformSpace.Completion`, với thể hiện `NormedSpace` của nó. Các không gian lồi ngặt và lồi đều là `StrictConvexSpace` và `UniformConvexSpace`, các không gian con có bù là `Submodule.ClosedComplemented`, các cơ sở Schauder là `SchauderBasis`, và các đẳng cấu là `ContinuousLinearEquiv`. Mathlib chưa có hệ Faber-Schauder.

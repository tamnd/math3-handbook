---
title: Ghi chú
source: content/A3-groups/11-free-groups/notes.md
source_hash: "4c86300e"
translator: agent
reviewed_by: ""
---

## Lịch sử

[William Rowan Hamilton]{.idx} đã đưa ra một trong những phép trình bày nhóm đầu tiên vào năm 1856. Phép tính icosian của ông mô tả nhóm các phép quay của hình hai mươi mặt bằng hai phần tử sinh và các hệ thức kiểu $a^2 = b^3 = (ab)^5 = e$, tức nhóm $G_5$ của @exr:pres-von-dyck.

[Walther von Dyck]{.idx}, một học trò của Felix Klein, đã đưa ra nghiên cứu có hệ thống đầu tiên về các nhóm được định nghĩa bởi phần tử sinh và hệ thức vào năm 1882 [@dyck1882]. Ông định nghĩa nhóm của một phép trình bày như một nhóm thương của một nhóm không có hệ thức, và chứng minh định lý mang tên ông.

[Max Dehn]{.idx} đặt ra bài toán từ vào năm 1911, cùng với bài toán liên hợp và bài toán đẳng cấu, cho các nhóm của các mặt và của các không gian khác trong tô pô [@dehn1911]. [Emil Artin]{.idx} đưa ra các nhóm bện vào năm 1925 [@artin1925].

[Jakob Nielsen]{.idx} chứng minh năm 1921 rằng mọi nhóm con hữu hạn sinh của một nhóm tự do đều tự do. [Otto Schreier]{.idx} chứng minh năm 1927 rằng mọi nhóm con của một nhóm tự do đều tự do, bằng phương pháp của @sec:pres-nielsen-schreier và công thức chỉ số [@schreier1927].

[J. A. Todd]{.idx} và [H. S. M. Coxeter]{.idx} công bố phương pháp liệt kê lớp kề của họ vào năm 1936 [@toddcoxeter1936].

[Pyotr Novikov]{.idx} năm 1955 và [William Boone]{.idx} một cách độc lập [@boone1959] đã tìm ra các nhóm được trình bày hữu hạn có bài toán từ không giải được. Sergei Adian năm 1955 và Michael Rabin năm 1958 đã chỉ ra rằng không có thuật toán nào quyết định được một phép trình bày hữu hạn có cho nhóm tầm thường hay không.

## Đi tiếp từ đây

Kệ tô pô gặp lại các phép trình bày dưới dạng các nhóm cơ bản. Nhóm cơ bản của một đồ thị là tự do, và định lý Seifert-van Kampen tính nhóm cơ bản của một không gian từ phép trình bày của các mảnh của nó. Ở đó đồ thị Schreier trở thành một không gian phủ của một bó đường tròn, và định lý Nielsen-Schreier có thêm một chứng minh thứ hai. Các nhóm bện của @sec:pres-word-problem trở lại dưới dạng các nhóm cơ bản của các không gian cấu hình.

Kệ tính toán phát triển phương pháp liệt kê lớp kề và các phương pháp khác của lý thuyết nhóm tính toán. Chương 12 dùng các phép trình bày để mô tả các nhóm có cấp nhỏ, và thư viện Lean Mathlib định nghĩa nhóm tự do là `FreeGroup` và nhóm được trình bày là `PresentedGroup`.

## Sách khác

[@dummitfoote2004, Section 6.3] trình bày nhóm tự do và phép trình bày nhóm. [@rotman1995, Chapters 11 and 12] trình bày nhóm tự do và tích tự do, định lý Nielsen-Schreier, và bài toán từ cùng với định lý của Novikov và Boone.

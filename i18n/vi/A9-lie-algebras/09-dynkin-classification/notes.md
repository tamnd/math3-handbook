---
title: "Ghi chú"
source: content/A9-lie-algebras/09-dynkin-classification/notes.md
source_hash: "2bf50fd0"
translator: agent
reviewed_by: ""
---


## Lịch sử

Killing tìm ra danh sách các đại số Lie đơn. Loạt bài báo của ông bắt đầu năm 1888 [@killing1888]. Bài thứ hai [@killing1888b] làm việc với các số nguyên của một cơ sở nghiệm, mà nay ta gọi là các số nguyên Cartan, và nó có đại số $G_2$. Các chứng minh của ông có những chỗ hổng, và danh sách của ông chứa hai đại số ngoại lệ có hạng $4$ thực ra là cùng một đại số. Trong luận án năm 1894 Cartan đưa ra các chứng minh đầy đủ, và ông thấy rằng hai đại số ấy đẳng cấu với nhau [@cartan1894]. Hawkins kể chi tiết câu chuyện này [@hawkins2000], và Coleman mô tả bài báo chứa phép phân loại [@coleman1989].

Các đồ thị xuất hiện bốn mươi năm sau. Coxeter dùng chúng cho các nhóm được sinh bởi các phép phản xạ [@coxeter1934]. Van der Waerden phân loại các hệ nghiệm bằng hình học năm 1933 [@waerden1933]. Dynkin đưa ra các nghiệm đơn và vẽ sơ đồ của một cơ sở nghiệm [@dynkin1947]. Nhờ chúng phép phân loại trở nên ngắn, và chứng minh của @thm:dynk-diagrams theo phương pháp của ông.

Killing và Cartan phải xét riêng từng đại số ngoại lệ. Năm 1966 Serre chứng tỏ rằng các hệ thức của @def:dynk-serre-relations định nghĩa đại số cho mọi ma trận Cartan [@serre1966]. Geck đưa ra một cách dựng ngắn bằng ma trận năm 2017 [@geck2017]. Gabriel gặp lại các sơ đồ A, D và E trong định lý của ông về các quiver [@gabriel1972]. Baez giải thích các octonion có liên hệ với cả năm đại số ngoại lệ như thế nào [@baez2002].

## Đi tiếp từ đây

Chương 11 tìm các môđun của các đại số trong danh sách, và Chương 12 tính các đặc trưng và số chiều của chúng. Cả hai dùng ma trận Cartan. Với những ma trận số nguyên tổng quát hơn, các hệ thức tương tự dẫn đến các đại số có số chiều vô hạn, là các đại số Kac-Moody của A20. A19 chứng minh định lý Gabriel.

Trong Mathlib [@mathlib2026] ma trận của @def:dynk-cartan-matrix là `RootPairing.Base.cartanMatrix`, với cùng thứ tự của các chỉ số. Mathlib phát biểu @thm:dynk-cartan-determines là `RootPairing.Base.equivOfCartanMatrixEq`. Các ma trận `CartanMatrix.A`, `CartanMatrix.B`, `CartanMatrix.C`, `CartanMatrix.D`, `CartanMatrix.E` và `CartanMatrix.F₄` khớp với các ma trận của chúng tôi, với các số dịch đi $1$ vì Lean bắt đầu từ $0$. Ma trận `CartanMatrix.G₂` là chuyển vị của ma trận của chúng tôi, nên nghiệm thứ nhất của nó là nghiệm dài.

`Matrix.ToLieAlgebra` định nghĩa một đại số Lie bằng các hệ thức Serre của một ma trận $A$, nhưng với $[H_i, E_j] = A_{ij}E_j$. Theo ký hiệu của chúng tôi đó là $L(C)$ với chuyển vị $C$ của $A$. Vậy `CartanMatrix.B` với $n \geq 3$ cho ở đó các hệ thức của kiểu $C_n$ của chúng tôi. `RootPairing.GeckConstruction.lieAlgebra` là cách dựng của Geck. Trong phiên bản mà chúng tôi dùng, phép phân loại các sơ đồ, định lý Serre và phép phân loại các đại số đơn không có trong Mathlib. Một phiên bản sau này chứa phép phân loại các sơ đồ, là `Matrix.IsFiniteCartan.hasDynkinType`.

## Sách khác

[@humphreys1972, Chapter III] có cùng chứng minh của phép phân loại các sơ đồ, và Mục 18 của sách đó chứng minh định lý Serre. [@erdmannwildon2006] trình bày phép phân loại các sơ đồ với nhiều chi tiết và phát biểu định lý Serre mà không chứng minh. [@serre1966] là nguồn của các hệ thức. [@fultonharris1991] có phép phân loại các sơ đồ và các cách dựng những đại số ngoại lệ. Các bảng của [@bourbaki1968] liệt kê cho mỗi kiểu các nghiệm, nghiệm cao nhất và ma trận Cartan.

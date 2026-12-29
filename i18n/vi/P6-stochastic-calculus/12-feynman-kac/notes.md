---
title: Ghi chú
source: content/P6-stochastic-calculus/12-feynman-kac/notes.md
source_hash: "8780b465"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931, Kolmogorov viết ra các phương trình lùi và tiến cho các quá trình Markov kiểu khuếch tán [@kolmogorov1931b]. Năm 1944, Kakutani giải bài toán Dirichlet bằng chuyển động Brown [@kakutani1944]. Năm 1948, Feynman viết nghiệm của phương trình Schrödinger thành một tích phân trên các quỹ đạo [@feynman1948]. Phương trình truyền nhiệt là phương trình Schrödinger với thời gian $it$ được thay bằng $t$. Kac nhận ra rằng với phương trình truyền nhiệt, cùng ý tưởng đó cho một trung bình thực sự trên các quỹ đạo Brown, và năm 1949, ông dùng nó cho phân phối của $\int_0^t V(B_s) \, ds$ và cho luật arcsin [@kac1949]. Năm 1952, Feller mô tả các nửa nhóm của các quá trình khuếch tán trên một khoảng và các điều kiện biên của chúng [@feller1952]. Cuốn sách năm 1961 của Dynkin trình bày nền tảng của lý thuyết các quá trình Markov [@dynkin1961]. Cuốn sách năm 1975 của Friedman chứng minh tính trơn của $P_t f$ mà các Mục 12.3 và 12.8 dùng [@friedman1975b]. Năm 1982, Anderson tìm ra phương trình đảo ngược [@anderson1982], và năm 1986, Haussmann và Pardoux chứng minh nó dưới các giả thiết yếu [@haussmannpardoux1986]. Các mô hình sinh của Ho, Jain và Abbeel [@hojainabbeel2020] và của Song và các đồng tác giả [@song2021] ra đời vào các năm 2020 và 2021.

## Đi tiếp từ đây

Chương 11 dùng công thức Feynman-Kac với một thế hằng số làm phương trình định giá của Black và Scholes. N9 Chương 5 xét phương trình truyền nhiệt bằng các phương pháp Fourier, và hạch nhiệt của @exr:fkac-lean là nghiệm cơ bản của phương trình đó. P4 Chương 6 có phương trình tiến cho các xích. Quyển dự kiến N22 Phương trình tiến hóa chứng minh định lý Hille-Yosida, và quyển dự kiến P11 Phương trình đạo hàm riêng ngẫu nhiên thêm nhiễu vào các phương trình của chương này.

## Sách khác

Karatzas và Shreve [@karatzasshreve1991, Sections 4.2, 4.4 and 5.7] giải bài toán Dirichlet với các điểm chính quy, và chứng minh công thức Feynman-Kac, cùng với chứng minh của Kac cho luật arcsin. Họ cũng trình bày mối liên hệ giữa các quá trình khuếch tán và các phương trình đạo hàm riêng. Øksendal [@oksendal2003, Chapters 7 to 9] trình bày khuếch tán Itô, toán tử sinh, công thức Feynman-Kac và các bài toán giá trị biên với một nhịp độ dễ theo. Le Gall [@legall2016, Chapter 7] trình bày chuyển động Brown cùng bài toán Dirichlet và phương trình truyền nhiệt. Revuz và Yor [@revuzyor1999, Chapter VII] trình bày toán tử sinh và các quá trình Feller. Pavliotis [@pavliotis2014, Chapter 4] trình bày phương trình Fokker-Planck, động lực học Langevin và sự hội tụ tới phân phối Gibbs.

Mathlib có chuyển động Brown trên đường thẳng `ProbabilityTheory.IsBrownianReal`, phân phối Gauss `ProbabilityTheory.gaussianReal` cùng với `integral_gaussian`, các thời điểm dừng `MeasureTheory.IsStoppingTime`, và các thời điểm chạm `MeasureTheory.hittingBtwn` và `MeasureTheory.hittingAfter`, loại thời điểm mà thời điểm thoát thuộc về. Không có `MeasureTheory.hitting` tại commit được dùng cho quyển này. Ở đó Mathlib không có toán tử sinh của các quá trình khuếch tán, không có nửa nhóm Feller và không có công thức Feynman-Kac [@mathlib2026]. Bên ngoài Mathlib, Degenne, Ledvinka, Marion và Pfaffelhuber dựng chuyển động Brown trong Lean [@degenneledvinkamarionpfaffelhuber2025], và Coelho dựng tích phân Itô đối với chuyển động Brown dựa trên công trình của họ [@coelho2026]. Vào ngày 2026-12-24, cả hai là bản thảo chưa qua phản biện. @exr:fkac-lean chứng minh trong Lean rằng hạch nhiệt là nghiệm của phương trình truyền nhiệt.

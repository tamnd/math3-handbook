---
title: Ghi chú
source: content/A17-matrix-analysis/06-spectral-perturbation/notes.md
source_hash: "e856f746"
translator: agent
reviewed_by: ""
---

## Lịch sử

Việc nghiên cứu các phân tích phổ phụ thuộc vào một tham số bắt đầu với một bài báo năm 1937 của F. Rellich [@parusinskirainer2023, Section 1]. Parusiński và Rainer phát biểu định lý của ông về các đường cong giải tích gồm các ma trận Hermite theo dạng của @thm:pert-rellich [@parusinskirainer2023, Theorem 2.1]. Họ cũng đưa ra ví dụ của ông với hai tham số [@parusinskirainer2023, Section 2.3].

A. J. Hoffman và H. W. Wielandt chứng minh @thm:pert-hoffman-wielandt năm 1953 [@tang2026, Section 1 and reference 9]. L. Mirsky hỏi liệu hằng số $1$ có dùng được trong chuẩn toán tử cho các ma trận chuẩn tắc hay không. J. A. R. Holbrook tìm ra một phản ví dụ cỡ $3$ bằng máy tính, và G. Krause đưa ra một ví dụ tường minh với cùng hai số như @ex:pert-krause. R. Bhatia, C. Davis và A. McIntosh chứng minh rằng có một hằng số không phụ thuộc vào $n$ dùng được, như trong @thm:pert-normal-operator-norm. Q. Tang thuật lại tất cả những điều này trong Mục 1 của bài báo của ông [@tang2026, Section 1]. Với các ma trận cỡ $3 \times 3$, hằng số $\sqrt 2$ được công bố nhưng chưa phản biện trong bản thảo năm 2026 của ông (phiên bản 2 trên arXiv) [@tang2026, Theorem 1.1].

F. L. Bauer và C. T. Fike công bố cận của họ năm 1960 [@muellerhermesszehr2015, reference 1]. Müller-Hermes và Szehr phát biểu nó ở dạng $1/\lVert X - Y \rVert \le \lVert (zI - X)^{-1} \rVert$ với mỗi trị riêng $z$ của $Y$ không phải là trị riêng của $X$ [@muellerhermesszehr2015, Section 2.1]. Chứng minh của @thm:pert-bauer-fike dùng cùng nghịch đảo đó. L. Elsner chứng minh năm 1985 rằng $|\det(zI - X)| \le \lVert X - Y \rVert \, (\lVert X \rVert + \lVert Y \rVert)^{n - 1}$ với mỗi trị riêng $z$ của $Y$ [@muellerhermesszehr2015, Section 2.1]. Bất đẳng thức này là cốt lõi của @thm:pert-elsner. Cận tinh tế hơn sau @cor:pert-matching đến từ một lập luận của R. Bhatia, L. Elsner, G. Krause và D. Phillips [@muellerhermesszehr2015, Section 2.1].

C. Davis và W. M. Kahan công bố định lý “$\sin\theta$” của họ năm 1970 [@yuwangsamworth2015]. Yu, Wang và Samworth phát biểu nó cho các ma trận đối xứng thực theo dạng mà các nhà thống kê dùng [@yuwangsamworth2015, Theorem 1]. Với phương trình $AX - XB = Y$ trong đó $A$ và $B$ Hermite có các phổ cách nhau $\delta$, Albeverio và Motovilov thuật lại rằng hằng số $\pi/2$ của @thm:pert-sylvester-pi-half bắt nguồn từ B. Sz.-Nagy và A. Strausz, và rằng R. McEachin đã chứng minh hằng số này là chặt với các toán tử trên không gian Hilbert [@albeveriomotovilov2013, Remark 3.3].

Chúng tôi không mở được 7 bài báo khác, nên chỉ nêu tên của chúng:

- F. Rellich, *Störungstheorie der Spektralzerlegung. I. Mitteilung: Analytische Störung der isolierten Punkteigenwerte eines beschränkten Operators* [@rellich1937];
- A. J. Hoffman và H. W. Wielandt, *The variation of the spectrum of a normal matrix* [@hoffman1953];
- F. L. Bauer và C. T. Fike, *Norms and exclusion theorems* [@bauerfike1960];
- C. Davis và W. M. Kahan, *The rotation of eigenvectors by a perturbation. III* [@daviskahan1970];
- R. Bhatia, C. Davis và A. McIntosh, *Perturbation of spectral subspaces and solution of linear operator equations* [@bhatiadavismcintosh1983];
- L. Elsner, *An optimal bound for the spectral variation of two matrices* [@elsner1985];
- J. A. R. Holbrook, *Spectral variation of normal matrices* [@holbrook1992].

## Đi tiếp từ đây

Trong thống kê, định lý của Davis và Kahan so sánh các vectơ riêng của một ma trận hiệp phương sai với các vectơ riêng của phiên bản mẫu của nó. Yu, Wang và Samworth chứng minh một biến thể trong đó điều kiện về khoảng cách giữa các trị riêng chỉ liên quan đến các trị riêng của ma trận thứ nhất [@yuwangsamworth2015, Section 2]. Tập P8 bàn về những ứng dụng như vậy. Tập C1 đo độ nhạy của một trị riêng bằng số điều kiện của nó, và C3 có các góc chính và giả phổ cho công việc tính toán số. Với một toán tử trên một không gian Hilbert, phép chiếu lên một phần của phổ đến từ một tích phân chu tuyến của giải thức. Giải thức là nghịch đảo của $zI - A$ xem như một hàm của $z$, và N12 đi theo hướng đó. Với các đường cong ma trận không giải tích, có nhiều tham số, hoặc chỉ trơn, các nghiệm và các trị riêng có thể hành xử tệ hơn nhiều. Parusiński và Rainer tổng quan những gì đã biết [@parusinskirainer2023].

## Sách khác

Tang chỉ đến cuốn sách *Perturbation Bounds for Matrix Eigenvalues* của Bhatia cho ví dụ tường minh của G. Krause [@tang2026, Section 1]. Müller-Hermes và Szehr chỉ đến Chương VIII của cuốn *Matrix Analysis* của Bhatia [@bhatia1997] cho lập luận dọc theo đoạn thẳng từ $A$ đến $B$ [@muellerhermesszehr2015, Section 2.1]. Bài tổng quan của Parusiński và Rainer [@parusinskirainer2023] là một hướng dẫn dài về tính chính quy của các nghiệm và các trị riêng, từ các đường cong giải tích đến các đường cong chỉ có hữu hạn đạo hàm.

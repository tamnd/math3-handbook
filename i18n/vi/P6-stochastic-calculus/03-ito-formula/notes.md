---
title: Ghi chú
source: content/P6-stochastic-calculus/03-ito-formula/notes.md
source_hash: "558ce30f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1951, Itô chứng minh công thức của ông cho các quá trình có dạng $X_t = X_0 + \int_0^t a_s \, dB_s + \int_0^t b_s \, ds$ và các hàm $f(t, x)$ có đạo hàm liên tục [@ito1951]. Năm 1967, Kunita và Watanabe chứng minh nó cho các martingale liên tục bình phương khả tích cộng với các quá trình có biến phân hữu hạn, với biến phân bậc hai chéo thay cho $dt$; đó là dạng của @thm:itof-ito [@kunitawatanabe1967]. Cuốn sách năm 1969 của McKean trình bày phép tính này cùng các ứng dụng cho chuyển động Brown nhiều chiều [@mckean1969]. Năm 1970, Doléans-Dade đưa ra hàm mũ $\mathcal{E}(X)$ của một semimartingale, kể cả khi có bước nhảy, và chứng minh rằng nó là nghiệm duy nhất của $Z = 1 + \int Z \, dX$ [@doleansdade1970]; với $X$ liên tục, đây là @thm:itof-exponential.

## Đi tiếp từ đây

Chương 4 dùng công thức Itô cùng các martingale mũ của Mục 3.5 để chứng minh đặc trưng Lévy: một martingale địa phương liên tục $M$ với $\langle M \rangle_t = t$ là một chuyển động Brown. Điều này chứng minh rằng quá trình $W$ của @eq:itof-bessel là một chuyển động Brown. Cũng trong chương đó, công thức Itô được áp dụng cho $\lvert M \rvert^p$ để có các bất đẳng thức của Burkholder, Davis và Gundy. Chương 5 giải các phương trình $dX = \sigma(X) \, dB + b(X) \, dt$, và công thức Itô là công cụ cho mọi phép tính với nghiệm của chúng, như trong Mục 3.7. Chương 7 dùng $\mathcal{E}(L)$ làm mật độ của một phép đổi độ đo; đẳng thức $\mathbb{E} \mathcal{E}(L)_t = 1$ có đúng hay không, tức câu hỏi của phần 2 trong @thm:itof-exponential, quyết định phép đổi đó có thực hiện được hay không. Chương 9 mở rộng công thức cho $f(x) = \lvert x \rvert$, khi đó đạo hàm bậc hai là một khối lượng điểm, và số hạng thêm là thời gian địa phương. Chương 11 áp dụng @cor:itof-time cho giá của một quyền chọn, và Chương 12 biến @prop:itof-heat thành công thức Feynman-Kac. Phương trình truyền nhiệt ngược của @prop:itof-heat là phương trình truyền nhiệt của N9 Chương 5 với thời gian đảo ngược.

## Sách khác

[@karatzasshreve1991, Section 3.3] chứng minh công thức cho các semimartingale liên tục bằng công thức Taylor và phép địa phương hóa, và cũng xét các quá trình Bessel trong Section 3.3. [@revuzyor1999, Chapter IV] chứng minh nó bằng quy tắc tích và phép xấp xỉ đa thức, như chương này, và [@revuzyor1999, Chapter XI] nghiên cứu sâu các quá trình Bessel và các quá trình Bessel bình phương. [@legall2016, Chapter 5] trình bày một chứng minh ngắn gọn rồi đi tiếp tới các martingale mũ và đặc trưng Lévy.

Mathlib có các đa thức Hermite của xác suất dưới tên `Polynomial.hermite`, cùng với `Polynomial.hermite_eq_deriv_gaussian`, biểu diễn chúng bằng các đạo hàm của mật độ Gauss. Nó không có tích phân ngẫu nhiên và không có công thức Itô tại commit dùng cho cuốn sách này [@mathlib2026]. Ngoài Mathlib, Degenne, Ledvinka, Marion và Pfaffelhuber dựng chuyển động Brown trong Lean [@degenneledvinkamarionpfaffelhuber2025], và Coelho dựng tích phân Itô theo chuyển động Brown trên nền công trình của họ [@coelho2026]. Vào ngày 2026-12-24, cả hai đều là bản thảo chưa qua phản biện. @exr:itof-discrete-product chứng minh trong Lean đẳng thức đại số đứng sau @thm:itof-product.

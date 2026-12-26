---
title: Ghi chú
source: content/P6-stochastic-calculus/02-ito-integral/notes.md
source_hash: "d969c0c4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Wiener dựng độ đo trên các quỹ đạo liên tục vào năm 1923 [@wiener1923]. Năm 1933, Paley, Wiener và Zygmund định nghĩa $\int f \, dB$ với $f$ tất định, bằng tích phân từng phần với $f$ trơn và một giới hạn trong $L^2$ [@paley1933b]; đây là tích phân Wiener của Mục 2.6. Năm 1944, Itô định nghĩa tích phân của một hàm dưới dấu tích phân ngẫu nhiên không nhìn trước tương lai, với các tổng trái của Mục 2.1 và phép đẳng cự của Mục 2.2 [@ito1944]. Cuốn sách năm 1953 của Doob mở rộng tích phân cho các martingale bình phương khả tích $M$ mà $\mathbb{E}[(M_t - M_s)^2 \mid \mathcal{F}_s]$ là tất định [@doob1953]. Kunita và Watanabe xét mọi martingale bình phương khả tích vào năm 1967. Họ nghiên cứu không gian các martingale này như một không gian Hilbert, đưa ra biến phân bậc hai chéo và bất đẳng thức của @thm:qvs-kunita-watanabe, và đặc trưng tích phân bằng @eq:itoi-characterization [@kunitawatanabe1967]. Chứng minh của @thm:itoi-integral bằng định lý Riesz và Fréchet đi theo ý tưởng của họ.

Năm 1965, Wong và Zakai chứng minh rằng các tích phân thông thường và các phương trình vi phân thường chạy theo các xấp xỉ gấp khúc của $B$ hội tụ tới các giới hạn có một số hạng hiệu chỉnh [@wongzakai1965]. Stratonovich định nghĩa tích phân đối xứng của ông vào năm 1966 [@stratonovich1966]. Với tích phân đó, các giới hạn của Wong và Zakai không cần số hạng hiệu chỉnh nào, và quy tắc dây chuyền là quy tắc thông thường.

## Đi tiếp từ đây

Chương 3 chứng minh công thức Itô, tức là quy tắc dây chuyền của tích phân Itô, và cùng với nó là quy tắc dây chuyền Stratonovich và sự hội tụ $\int F'(B^n) \, dB^n \to \int F'(B) \circ dB$ của Mục 2.7. Chương 4 dùng móc $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$ cho đặc trưng Lévy và cho các bất đẳng thức Burkholder-Davis-Gundy. Chương 5 cho ý nghĩa của các phương trình như @eq:itoi-wong-zakai và giải chúng, và cho thấy quá trình của @ex:itoi-ou là nghiệm của $dX = -X \, dt + dB$. Chương 8 chứng minh chiều ngược lại của kết quả trong chương này: mọi martingale bình phương khả tích của bộ lọc Brown là một hằng số cộng với $\int H \, dB$ với một $H$ nào đó. Với N7, tích phân là một ví dụ về phép đẳng cự giữa các không gian Hilbert được định nghĩa trước trên một không gian con trù mật rồi mở rộng ra, và @prop:itoi-wiener-gaussian đồng nhất $L^2([0, \infty))$ với không gian Gauss của $B$.

Chương 9 lấy tích phân các quá trình như $\mathbf{1}_{\{B > 0\}}$ của @ex:itoi-sign trong công thức Tanaka. Ở đó hiệu giữa $|B|$ và $\int \operatorname{sgn}(B) \, dB$ là thời gian địa phương của $B$ tại $0$. Chương 11 viết khoản lãi của một chiến lược giao dịch thành một tích phân Itô, như trong Mục 2.1. Chọn đầu trái chính là theo quy tắc rằng nhà giao dịch không thấy trước tương lai. Cuốn P11, Phương trình đạo hàm riêng ngẫu nhiên, đang được lên kế hoạch, lấy tích phân theo một nhiễu trong không gian và thời gian. Các quỹ đạo thô (rough path) của nó cho $\int B \, dB$ một ý nghĩa trên từng quỹ đạo, sau khi chọn một số hạng bậc hai. Hai cách chọn tự nhiên của số hạng đó cho tích phân Itô và tích phân Stratonovich của chương này.

## Sách khác

[@karatzasshreve1991, Section 3.2] dựng tích phân trên $L^2(M)$ qua các quá trình đơn giản và phép đẳng cự, và chứng minh đặc trưng bằng các biến phân bậc hai chéo như một mệnh đề. [@revuzyor1999, Chapter IV] lấy đặc trưng của @thm:itoi-integral làm định nghĩa, như chương này. [@legall2016, Chapter 5] chứng minh cùng đặc trưng đó và mở rộng tích phân cho các semimartingale liên tục, dưới dạng ngắn hơn.

Mathlib có các phân phối Gauss trên $\mathbb{R}$ (`ProbabilityTheory.gaussianReal`), các quá trình Gauss (`ProbabilityTheory.IsGaussianProcess`) và σ-đại số khả đoán của một bộ lọc (`MeasureTheory.Filtration.predictable`), nhưng không có tích phân ngẫu nhiên và không có phép đẳng cự Itô tại commit dùng cho cuốn sách này [@mathlib2026]. Ngoài Mathlib, Degenne, Ledvinka, Marion và Pfaffelhuber dựng chuyển động Brown trong Lean [@degenneledvinkamarionpfaffelhuber2025], và Coelho dựng tích phân Itô theo chuyển động Brown trên $[0, T]$ như một phép đẳng cự, trong một dự án dựa trên dự án của họ [@coelho2026]. Vào ngày 2026-12-24, cả hai đều là bản thảo chưa qua phản biện. @exr:itoi-discrete-ito chứng minh trong Lean đẳng thức đại số đứng sau @eq:itoi-left-identity.

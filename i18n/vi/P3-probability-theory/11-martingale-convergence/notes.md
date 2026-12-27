---
title: Ghi chú
source: content/P3-probability-theory/11-martingale-convergence/notes.md
source_hash: "8b30d456"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1923, Florian Eggenberger và George Pólya đề xuất cái bình như một mô hình của sự lây nhiễm, trong đó mỗi ca bệnh làm cho ca tiếp theo dễ xảy ra hơn [@eggenbergerpolya1923]. Họ tìm ra phân phối beta-nhị thức của @eq:mconv-beta-binomial. Paul Lévy chứng minh định lý đi lên và luật 0-1 trong cuốn sách năm 1937 của ông về tổng các biến phụ thuộc [@levy1937]. Năm 1931, Bruno de Finetti đã chứng minh rằng các đồng xu hoán đổi được là hỗn hợp của các đồng xu độc lập, và các bài giảng năm 1937 của ông cho định lý này dạng kinh điển của nó [@definetti1937].

Năm 1940, Joseph Doob chứng minh các định lý hội tụ [@doob1940], và cuốn sách năm 1953 của ông đưa ra bất đẳng thức lần vượt lên và các định lý cho mọi thời điểm nguyên ở dạng của chương này [@doob1953]. Năm 1948, Shizuo Kakutani chứng minh lưỡng phân cho các độ đo tích vô hạn [@kakutani1948], không dùng martingale. Năm 1955, Edwin Hewitt và Leonard Savage chứng minh luật 0-1 của họ [@hewittsavage1955], và chứng minh luật mạnh bằng martingale ngược mang cùng tinh thần đó.

## Đi tiếp từ đây

Chương 12 dùng định lý hội tụ cho các xích Markov: một hàm điều hòa bị chặn của một xích tối giản hồi quy là hằng, vì $f(X_n)$ là một martingale bị chặn. Chương 13 chứng minh rằng $B_t$ và $B_t^2 - t$ là các martingale, và các định lý của chương này đúng cho chúng trong thời gian liên tục. P4 xây dựng các martingale trong thời gian liên tục, và P6 xây dựng tích phân ngẫu nhiên theo chúng. N16 chứng minh định lý ergodic, định lý nói rằng các trung bình $S_n / n$ hội tụ với các dãy dừng không nhất thiết độc lập. Nó là họ hàng của @prop:mconv-slln.

## Sách khác

David Williams (1991) xây dựng chương này quanh bình Pólya, các quá trình phân nhánh và định lý Kakutani, với nhiều bài tập [@williams1991, Chapters 11 to 14]. Rick Durrett (2019) trình bày các định lý hội tụ với nhiều ứng dụng hơn, trong đó có bổ đề Borel-Cantelli của Lévy và các dãy hoán đổi được [@durrett2019, Chapter 4].

## Lean

Mathlib đếm các lần vượt lên bằng `MeasureTheory.upcrossings` và `MeasureTheory.upcrossingsBefore`. Bất đẳng thức lần vượt lên của @thm:mconv-upcrossing là `MeasureTheory.Submartingale.mul_integral_upcrossingsBefore_le_integral_pos_part`, ở một dạng yếu hơn không có số hạng $Y_0$. @thm:mconv-doob là `MeasureTheory.Submartingale.ae_tendsto_limitProcess`, với tính hữu hạn của số lần vượt lên trong `Submartingale.upcrossings_ae_lt_top`, và @exr:mconv-lean-convergence dùng nó. Với @thm:mconv-ui, Mathlib có `Submartingale.ae_tendsto_limitProcess_of_uniformIntegrable`, `Submartingale.tendsto_eLpNorm_one_limitProcess` và `Martingale.ae_eq_condExp_limitProcess`. Định lý đi lên của Lévy là `MeasureTheory.tendsto_ae_condExp`, và `MeasureTheory.Integrable.tendsto_ae_condExp` cùng `MeasureTheory.Integrable.tendsto_eLpNorm_condExp` cho trường hợp một $X$ đo được đối với $\mathcal{F}_\infty$. Mathlib chứng minh luật 0-1 của Kolmogorov không dùng martingale, dưới tên `ProbabilityTheory.measure_zero_or_one_of_measurableSet_limsup_atTop` (xem phần ghi chú của Chương 3). Martingale ngược, lưỡng phân Kakutani và định lý de Finetti chưa có trong Mathlib.

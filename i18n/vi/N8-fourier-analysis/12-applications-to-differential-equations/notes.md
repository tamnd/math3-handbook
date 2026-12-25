---
title: "Ghi chú"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/notes.md
source_hash: "96961723"
translator: agent
reviewed_by: ""
---

## Lịch sử

D’Alembert tìm ra nghiệm của sợi dây dưới dạng hai sóng năm 1747 [@dalembert1747]. Cuốn sách của Fourier giải phương trình truyền nhiệt trên một vòng bằng chuỗi và trên đường thẳng bằng tích phân [@fourier1822]. @exr:fpde-fourier-line là một trong các công thức của ông. Poisson nghiên cứu cùng các tích phân ấy và công thức tổng [@poisson1823]. Kirchhoff chứng minh công thức của mình trong một lý thuyết về ánh sáng, nơi mặt sóng sắc là nguyên lý Huygens [@kirchhoff1883]. Poisson đã giải bài toán trong không gian với các giá trị ban đầu cho trước từ lâu trước đó.

Tychonoff chứng minh tính duy nhất dưới cận $C e^{a x^2}$, và cho một ví dụ không có tính duy nhất, năm 1935 [@tychonoff1935b]. Schrödinger viết ra phương trình có thời gian trong phần thứ tư của công trình năm 1926 của ông [@schrodinger1926].

## Đi tiếp từ đây

Đây là chương cuối của tập này. N9 đến tiếp theo về các phương trình vi phân. Nó chứng minh những gì ở đây ta chỉ phát biểu: ví dụ của Tychonoff, công thức Kirchhoff và tốc độ hữu hạn trong mọi số chiều. Nó cũng xét các miền có biên, nơi phép biến đổi trên $\mathbb{R}^n$ không áp dụng trực tiếp được. N11 nghiên cứu các phương trình eliptic với hệ số biến thiên. N12 xét $\Delta$ và $i\Delta$ như các toán tử không bị chặn. N13 hỏi những nhân tử nào tác động trên $L^p$ với $p \ne 2$. N23 xét các hàm đặc biệt như các hàm Bessel, và N24 nghiên cứu các phương trình tích phân như @ex:fpde-integral-equation. Hàm theta của Chương 7 và phép biến đổi trên các nhóm hữu hạn dẫn đến lý thuyết số trong T3, và C6 dùng cùng các nhân tử ấy làm bộ lọc tín hiệu.

## Sách khác

[@evans2010, Chapter 2] xét phương trình truyền nhiệt và phương trình sóng bằng các nhân của chúng, và Mục 4.3 của sách ấy bằng phép biến đổi. [@folland1999, Chapter 8] áp dụng phép biến đổi cho cùng các phương trình ấy. [@steinshakarchi2003a, Chapters 5 and 6] làm điều đó cho các hàm giảm vừa phải, với sóng trong không gian ba chiều. [@hormander1983] xét phép biến đổi của các phân bố ôn hòa và cách dùng nó cho các phương trình vi phân.

Mathlib có các toán tử của @def:fpde-multiplier dưới tên `SchwartzMap.fourierMultiplierCLM` và `TemperedDistribution.fourierMultiplierCLM` [@mathlib2026]. Phần đầu của @prop:fpde-laplacian-multiplier là `TemperedDistribution.laplacian_eq_fourierMultiplierCLM`. Vị từ `TemperedDistribution.MemSobolev` và toán tử `TemperedDistribution.besselPotential` cho các không gian của @thm:fpde-elliptic. Chúng tôi không tìm thấy ở đó định lý nào về phương trình truyền nhiệt, phương trình sóng hay phương trình Schrödinger.

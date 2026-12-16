---
title: Ghi chú
source: content/N5-complex-analysis/06-residues/notes.md
source_hash: "51a83c7f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonhard Euler tìm ra tổng $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$ trong một bài báo in năm 1740 [@euler1740b]. Ông so sánh các nghiệm của $\sin x$ với các nghiệm của một đa thức và nhân các nhân tử $1 - \frac{x^2}{n^2 \pi^2}$ mà không chứng minh rằng tích hội tụ. @prop:res-basel cho cùng giá trị từ các thặng dư của $\frac{\pi \cot \pi z}{z^2}$, và Chương 11 chứng minh tích của hàm sin.

Augustin-Louis Cauchy đưa ra từ thặng dư và phép tính thặng dư trong tập đầu tiên của bộ Exercices de mathématiques của ông năm 1826 [@cauchy1826]. Ông dùng nó để tính các tích phân thực và tổng của các chuỗi, và để tách các hàm hữu tỉ thành phân thức đơn giản. Thặng dư của ông là hệ số của $\frac{1}{\varepsilon}$ trong khai triển của $f(a + \varepsilon)$, chính là @def:res-residue.

Camille Jordan chứng minh ước lượng @thm:res-jordan-lemma trong lần xuất bản thứ hai của cuốn Cours d'analyse của ông [@jordan1894], và từ đó bổ đề mang tên ông. Cuốn sách của Dragoslav Mitrinović và Jovan Kečkić [@mitrinovic1984] tập hợp các phương pháp của chương này và nhiều phương pháp khác nữa, với lịch sử của từng phương pháp và một danh sách lớn các tích phân và tổng được tính bằng thặng dư.

## Đi tiếp từ đây

Chương 7 áp dụng định lý thặng dư cho đạo hàm logarit $\frac{f'}{f}$, và thu được nguyên lý acgumen và định lý Rouché. Chương 11 viết $\pi \cot \pi z$ thành một tổng các phân thức đơn giản. Chương 12 dùng tích phân lỗ khóa của @prop:res-keyhole cho công thức phản xạ của hàm Gamma, và các tổng của @sec:res-sums cho các giá trị của hàm zeta. Các tích phân Fourier của @sec:res-fourier quay lại trong N8, nơi biến đổi Fourier được nghiên cứu một cách tổng quát. Trong P1, tích phân của @ex:res-cauchy-fourier là hàm đặc trưng của phân phối Cauchy.

## Sách khác

[@ahlfors1979, Chapter 4] chứng minh định lý thặng dư cho các chu trình và tính cùng các lớp tích phân, với chu tuyến lỗ khóa cho lũy thừa và logarit. [@steinshakarchi2003, Chapter 3] chứng minh định lý bằng các chu tuyến “đồ chơi”, tính $\frac{\pi}{\sin \pi a}$ bằng một hình chữ nhật, và suy ra công thức phản xạ của hàm Gamma từ đó. [@needham2023] giải thích thặng dư bằng các hình vẽ trường vectơ của $\bar f$. Trong Mathlib, @prop:cint-circle-powers với $n = -1$ là `circleIntegral.integral_sub_inv_of_mem_ball`, tích phân Gauss và biến đổi Fourier của nó là `integral_gaussian` và `fourierIntegral_gaussian`, tổng Basel là `hasSum_zeta_two` và `riemannZeta_two`, và phân thức đơn giản của $\pi \cot \pi z$ là `cot_series_rep` [@mathlib2026]. Bản thân định lý thặng dư chưa có trong Mathlib ở dạng của @thm:res-residue-theorem.

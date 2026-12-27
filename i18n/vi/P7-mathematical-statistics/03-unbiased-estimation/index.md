---
title: "Ước lượng không chệch và cận Cramér-Rao"
source: content/P7-mathematical-statistics/03-unbiased-estimation/index.md
source_hash: "b6e7f37e"
translator: agent
reviewed_by: ""
---

Một máy dò đếm được $36$ hạt trong mười giây, và mỗi giây có ít nhất một hạt. Xác suất để giây tiếp theo không có hạt nào lớn bao nhiêu? Đến nay tỉ lệ các giây im lặng là $0$. Phân phối Poisson với cường độ $3.6$ cho $e^{-3.6} = 0.0273$. Một ước lượng thứ ba, $0.9^{36} = 0.0225$, không có độ chệch. @fig:unbi-silent-second cho thấy ba ước lượng thay đổi thế nào khi thí nghiệm được lặp lại.

::: figure fig:unbi-silent-second {fig=p7-unbi-silent-second width=1.0 panels=2}
Phân phối của ba ước lượng của xác suất $e^{-3.6}$ (đường nét đứt) để một giây im lặng, với mười số đếm Poisson có cường độ $3.6$. (a) Tỉ lệ các giây im lặng. Nó bằng $0$ với xác suất $0.758$. (b) Các ước lượng $e^{-S/10}$ (màu xám, chấm rỗng) và $0.9^S$ (chấm đen) với tổng $S$ của các số đếm.
:::

Chương này tìm các ước lượng tốt nhất trong số các ước lượng không chệch, và hỏi phương sai có thể nhỏ đến mức nào.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm một ước lượng không chệch tốt nhất, hoặc chứng minh rằng không có ước lượng nào như vậy;
- tính thông tin trong một mô hình và trong một thống kê;
- chứng minh cận Cramér-Rao cho nhiều tham số, và tính cái giá của một tham số phiền nhiễu;
- chặn dưới một phương sai mà không cần đạo hàm, và chặn dưới sai số của mọi ước lượng nhờ một phân phối tiên nghiệm;
- tính phương sai của một thống kê U;
- ước lượng phương sai giữa các lô.

## Kiến thức cần có

Chương 1: @eq:smod-counts, @thm:smod-factorization, @def:smod-exponential, @thm:smod-cumulants, @thm:smod-full-rank-complete, @eq:smod-power-family, @thm:smod-order-complete. Chương 2: @def:dcsn-risk, @lem:dcsn-jensen, @thm:dcsn-rao-blackwell, @sec:dcsn-computing. P2: @thm:pest-lehmann-scheffe, @thm:mle-cramer-rao, @thm:sdist-normal-sample, @thm:boot-jackknife-bias. P1: @thm:cauchy-schwarz-expectation. P3: @thm:cexp-properties. N6: @thm:fub-tonelli, @thm:fub-fubini, @thm:ldiff-ftc, @thm:lsp-projection. N1: @cor:ps-uniqueness. D1: @thm:hockey-stick.

Các vectơ là vectơ cột, và $a^{\mathsf T}$ là chuyển vị của $a$. Với các ma trận đối xứng, $A \ge B$ nghĩa là $A - B$ nửa xác định dương. Ma trận các đạo hàm riêng của một ánh xạ $\psi$ là $\dot\psi$, với một hàng cho mỗi thành phần của $\psi$. Trong chương này $\pi$ là số $3.14159\ldots$, còn một mật độ tiên nghiệm là $w$.

Các chương trình nằm trong `examples/P7/bounds/`.

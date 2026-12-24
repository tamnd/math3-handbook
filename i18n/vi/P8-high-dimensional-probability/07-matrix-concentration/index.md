---
title: "Các bất đẳng thức tập trung cho ma trận"
source: content/P8-high-dimensional-probability/07-matrix-concentration/index.md
source_hash: "28743e8d"
translator: agent
reviewed_by: ""
---

Chương 1 chặn một tổng các số ngẫu nhiên độc lập nhờ kỳ vọng của hàm mũ của tổng đó. Trong chương này, các số hạng là các ma trận đối xứng độc lập, và ta muốn biết chuẩn của tổng. Với các số, ta có $e^{a+b} = e^a e^b$, nhưng với các ma trận thì quy tắc này không còn đúng.

@fig:mci-opening cho thấy quy tắc này sai với hai ma trận $A = \operatorname{diag}(1, -1)$ và $B$ có các hàng $(0, 1)$ và $(1, 0)$.

::: figure fig:mci-opening {fig=p8-mci-opening width=1.0 panels=2}
Các ảnh của đường tròn đơn vị. Đường tròn này được vẽ bằng nét chấm. (a) Ảnh qua $e^A$, nét liền, và qua $e^B$, nét đứt. (b) Ảnh qua $e^{A+B}$, nét liền, và qua ma trận đối xứng $e^{A/2} e^B e^{A/2}$, nét đứt. Các bán trục của mỗi elip là các giá trị riêng. Trong (b), tổng của chúng là $4.356$ đối với elip nét liền và $4.762$ đối với elip nét đứt.
:::

Vết của $e^{A+B}$ không vượt quá vết của $e^A e^B$, với mọi ma trận đối xứng $A$ và $B$. Nhờ bất đẳng thức này và một bất đẳng thức mạnh hơn của Lieb, các chứng minh của Hoeffding và Bernstein dùng được cho ma trận. Cái giá phải trả là một nhân tử $n$, tức là số chiều, đứng trước hàm mũ. Các phần tử của cùng một số hạng có thể phụ thuộc lẫn nhau. Vì vậy, các cận này áp dụng được cho đồ thị ngẫu nhiên, cho mẫu gồm các cột và cho các bảng không đầy đủ.

## Mục tiêu

Sau chương này bạn có thể:

- so sánh các ma trận đối xứng, và nói được những hàm số nào giữ nguyên thứ tự;
- chứng minh bất đẳng thức Golden-Thompson và định lý Lieb về tính lõm;
- chặn chuẩn của một tổng các ma trận độc lập bằng phương sai của tổng;
- nói được khi nào cần đến lôgarit của số chiều;
- áp dụng các cận cho đồ thị, cho tích ma trận và cho bảng thiếu một số phần tử;
- tính các hàm của một ma trận đối xứng bằng các phép quay.

## Kiến thức cần có

Chương 1: @thm:sgv-bernstein-bounded, @prop:sgv-gaussian-maximum, @prop:sgv-degrees. Chương 5: @thm:lsi-variational. Chương 6: @thm:rmn-upper. P1: @thm:markov-inequality, @thm:chebyshev-inequality, @thm:union-bound. A1: @thm:spectral-real, @thm:exp-diagonal, @thm:norm-sigma, @thm:eckart-young. A2: @cor:man-weyl. N6: @thm:fub-tonelli, @prop:lsp-jensen, @thm:lsp-holder, @thm:mct-dominated.

Mọi ma trận trong chương này đều là ma trận thực. Chữ $n$ chỉ số chiều, và $N$ là số lượng các số hạng. Chuẩn $\lVert A \rVert$ là giá trị kỳ dị lớn nhất (@thm:norm-sigma). Nếu $A$ đối xứng thì đây là giá trị tuyệt đối lớn nhất của các giá trị riêng. Ký hiệu $\lVert A \rVert_F$ chỉ chuẩn Frobenius. Giá trị riêng lớn nhất và giá trị riêng nhỏ nhất là $\lambda_{\max}(A)$ và $\lambda_{\min}(A)$. Các dấu $\varepsilon_1, \varepsilon_2, \ldots$ độc lập và nhận mỗi giá trị $1$ và $-1$ với xác suất $\frac12$. Kỳ vọng của một ma trận ngẫu nhiên là ma trận gồm các kỳ vọng của các phần tử.

Các chương trình nằm trong `examples/P8/matrixsums/`.

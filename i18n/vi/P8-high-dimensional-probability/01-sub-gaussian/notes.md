---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/01-sub-gaussian/notes.md
source_hash: "098990c6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1924, Sergei Bernstein dùng các mômen mũ để cải tiến bất đẳng thức Chebyshev cho tổng của các biến độc lập [@bernstein1924]. Năm 1962, George Bennett so sánh các cận đã biết và chứng minh bất đẳng thức với hàm $h$ [@bennett1962]. Một năm sau, Wassily Hoeffding đưa ra cận cho các biến nằm trong những khoảng cố định [@hoeffding1963]. Cả ba đều dùng @thm:chernoff-bound.

Năm 1923, Aleksandr Khinchin chứng minh bất đẳng thức của ông cho các dấu ngẫu nhiên trong một bài báo về các chữ số nhị phân của một số [@khinchin1923]. Năm 1960, Jean-Pierre Kahane nghiên cứu các chuỗi Fourier ngẫu nhiên [@kahane1960]. Ở đó ông dùng các biến thỏa mãn $\mathbb{E}[e^{\lambda X}] \le e^{\lambda^2/2}$ với mọi $\lambda$, và gọi chúng là dưới Gauss (tiếng Pháp là sous-gaussiennes). Năm 1976, Stanisław Szarek chứng minh rằng hằng số tốt nhất cho $p = 1$ là $\frac{1}{\sqrt{2}}$ [@szarek1976]. Năm 1981, Uffe Haagerup tìm ra các hằng số tốt nhất trong bất đẳng thức Khinchin cho mọi $p$ [@haagerup1981]. Năm 1994, Rafał Latała và Krzysztof Oleszkiewicz đưa ra cho trường hợp $p = 1$ chứng minh ngắn trong @exr:sgv-best-constant [@latalaoleszkiewicz1994]. Hằng số trong @exr:sgv-kearns-saul lấy từ một bài báo của Michael Kearns và Lawrence Saul về các mạng xác suất [@kearnssaul1998].

## Đi tiếp từ đây

Chương 2 dùng bất đẳng thức Bernstein để cho thấy độ dài của một vectơ ngẫu nhiên gần như hằng số. Chương 6 chặn chuẩn của một ma trận ngẫu nhiên, và Chương 7 chứng minh bất đẳng thức Bernstein cho ma trận. Các Chương 9 và 10 thay $N$ biến của @prop:sgv-maximum bằng vô số biến.

## Sách khác

Roman Vershynin xây dựng hai chuẩn này cùng nhiều ứng dụng [@vershynin2018, Chương 2]. Stéphane Boucheron, Gábor Lugosi và Pascal Massart trình bày các cận của Hoeffding, Bennett và Bernstein [@boucheron2013, Chương 2].

## Lean

Mathlib làm việc với phát biểu (4) của @thm:sgv-equivalence. Vị từ `ProbabilityTheory.HasSubgaussianMGF X c μ` nói rằng hàm sinh mômen của `X` không vượt quá $e^{c\lambda^2/2}$, nên `c` là một phương sai đại diện. Bổ đề `ProbabilityTheory.HasSubgaussianMGF.measure_ge_le` là cận cho một đuôi, và `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun` là @thm:sgv-hoeffding cho các tổng độc lập. Bổ đề Hoeffding là `ProbabilityTheory.hasSubgaussianMGF_of_mem_Icc` [@mathlib2026]. Mathlib không có chuẩn $\lVert \cdot \rVert_{\psi_2}$ và không có bất đẳng thức Bennett hay Bernstein cho tổng.

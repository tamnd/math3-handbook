---
title: Các phương pháp lặp cổ điển
source: content/C3-numerical-linear-algebra/09-classical-iteration/index.md
source_hash: "a9306361"
translator: agent
reviewed_by: ""
---

Trên lưới $31 \times 31$, phép lặp Jacobi cần 2,825 bước để giảm phần dư của hệ 5 điểm đi $10^{6}$ lần. Gauss-Seidel cần 1,414 bước. SOR với tham số tốt nhất cần 94 bước, và tăng tốc Chebyshev cho Jacobi cần 147 bước. @fig:cit-opening cho thấy bốn lịch sử hội tụ đó.

::: figure fig:cit-opening {fig=c3-cit-opening width=0.85}
Phần dư tương đối $\lVert b - A x_k \rVert / \lVert b \rVert$ của bốn phương pháp cho ma trận 5 điểm của lưới $31 \times 31$, $n = 961$, với $b$ là vectơ toàn số một và $x_0 = 0$, trên các thang lôgarit. Mỗi đường cong dừng tại $10^{-6}$: SOR với $\omega = 1.8215$ sau 94 bước, tăng tốc Chebyshev sau 147, Gauss-Seidel sau 1,414 và Jacobi sau 2,825.
:::

C1 đã giới thiệu các phương pháp này và tìm tốc độ của chúng trên bài toán mẫu bằng một phép tính trực tiếp. Chương này cho lý thuyết tổng quát đằng sau các con số đó. Ma trận M và phép tách chính quy giải thích vì sao Jacobi và Gauss-Seidel hội tụ, và vì sao Gauss-Seidel nhanh hơn. Lý thuyết của Young tìm tham số SOR tốt nhất cho mọi ma trận sắp thứ tự nhất quán. Các đa thức Chebyshev tăng tốc mọi phép lặp có phổ thực. Các chương trình nằm trong `examples/C3/classical/`.

## Mục tiêu

Sau chương này bạn có thể:

- nhận ra một ma trận M và chứng minh rằng nghịch đảo của nó không âm;
- chứng minh rằng một phép tách chính quy hội tụ đúng khi $A^{-1} \ge 0$, và so sánh hai phép tách;
- phát biểu và chứng minh định lý Stein-Rosenberg;
- chứng minh hệ thức của Young giữa các trị riêng của SOR và của Jacobi, và tìm $\omega$ tốt nhất;
- tăng tốc một phép lặp bằng các đa thức Chebyshev và tìm tốc độ của nó;
- dùng SSOR, Jacobi theo dòng và Gauss-Seidel theo dòng, và nói được vì sao các phương pháp cổ điển để lại một sai số trơn.

## Kiến thức cần có

Từ C1: [[matrix-splitting|phép tách]] (@def:itm-splitting) và sự hội tụ của chúng (@thm:itm-splitting-converges), [[jacobi-iteration|Jacobi]], [[gauss-seidel-iteration|Gauss-Seidel]] và [[successive-over-relaxation|SOR]] (@def:itm-sor), [[discrete-laplacian|toán tử Laplace rời rạc]] và các trị riêng của nó (@prop:itm-laplacian-eigen), và các đa thức Chebyshev (@def:bap-chebyshev-t). Từ A2: [[spectral-radius|bán kính phổ]], công thức Gelfand (@thm:man-gelfand) và định lý Perron-Frobenius (@thm:man-perron-frobenius).
